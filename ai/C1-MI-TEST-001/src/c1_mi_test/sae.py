"""Minimal ReLU/L1 sparse autoencoder matching the registered objective."""
from __future__ import annotations

import random
from dataclasses import dataclass

import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset


@dataclass(frozen=True)
class SAEConfig:
    input_dim: int = 1536
    dictionary_size: int = 12288
    l1_coefficient: float = 1e-3
    learning_rate: float = 1e-4
    batch_size: int = 1024
    epochs: int = 10
    seed: int = 11


class ReLUSAE(nn.Module):
    def __init__(self, input_dim: int, dictionary_size: int):
        super().__init__()
        self.encoder = nn.Linear(input_dim, dictionary_size)
        self.decoder = nn.Linear(dictionary_size, input_dim, bias=False)
        nn.init.kaiming_uniform_(self.encoder.weight, nonlinearity="relu")
        nn.init.normal_(self.decoder.weight, mean=0.0, std=input_dim ** -0.5)

    def encode(self, x: torch.Tensor) -> torch.Tensor:
        return torch.relu(self.encoder(x))

    def forward(self, x: torch.Tensor):
        features = self.encode(x)
        reconstruction = self.decoder(features)
        return reconstruction, features


def seed_everything(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def sae_loss(x: torch.Tensor, reconstruction: torch.Tensor,
             features: torch.Tensor, l1_coefficient: float):
    mse = torch.mean((x - reconstruction) ** 2)
    sparsity = torch.mean(torch.sum(torch.abs(features), dim=-1))
    return mse + l1_coefficient * sparsity, mse.detach(), sparsity.detach()


def train_sae(activations: torch.Tensor, config: SAEConfig,
              device: str | torch.device = "cpu") -> tuple[ReLUSAE, list[dict[str, float]]]:
    """Train on calibration activations only; caller owns split/leakage controls."""
    if activations.ndim != 2 or activations.shape[1] != config.input_dim:
        raise ValueError(f"Expected [N, {config.input_dim}] activation matrix.")
    if activations.shape[0] < config.batch_size:
        raise ValueError("Calibration set must contain at least one full configured batch.")
    if not torch.isfinite(activations).all():
        raise ValueError("Activations contain NaN or infinity.")
    seed_everything(config.seed)
    model = ReLUSAE(config.input_dim, config.dictionary_size).to(device)
    loader = DataLoader(TensorDataset(activations.float()), batch_size=config.batch_size,
                        shuffle=True, drop_last=False)
    optimizer = torch.optim.Adam(model.parameters(), lr=config.learning_rate)
    history: list[dict[str, float]] = []
    model.train()
    for epoch in range(config.epochs):
        totals = {"loss": 0.0, "mse": 0.0, "l1": 0.0, "n": 0}
        for (batch,) in loader:
            batch = batch.to(device)
            optimizer.zero_grad(set_to_none=True)
            reconstruction, features = model(batch)
            loss, mse, sparsity = sae_loss(
                batch, reconstruction, features, config.l1_coefficient
            )
            loss.backward()
            optimizer.step()
            n = batch.shape[0]
            totals["loss"] += float(loss.detach()) * n
            totals["mse"] += float(mse) * n
            totals["l1"] += float(sparsity) * n
            totals["n"] += n
        count = totals.pop("n")
        history.append({key: value / count for key, value in totals.items()})
    model.eval()
    return model, history
