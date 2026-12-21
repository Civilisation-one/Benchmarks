import json

import pytest
import torch

from c1_mi_test.config import validate_execution_readiness
from c1_mi_test.model import ModelVerificationError, capture_final_prompt_residual, verify_architecture
from c1_mi_test.sae import ReLUSAE, SAEConfig, sae_loss


def test_architecture_gate_accepts_exact_shape():
    cfg = type("Config", (), {"num_hidden_layers": 28, "hidden_size": 1536})()
    assert verify_architecture(cfg, 28, 1536).hidden_size == 1536


def test_architecture_gate_rejects_mismatch():
    cfg = type("Config", (), {"num_hidden_layers": 24, "hidden_size": 1536})()
    with pytest.raises(ModelVerificationError):
        verify_architecture(cfg, 28, 1536)


class TinyModel(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.block = torch.nn.Identity()

    def forward(self, input_ids, attention_mask, use_cache=False):
        x = torch.stack([input_ids.float(), input_ids.float() + 1], dim=-1)
        return self.block(x)


def test_capture_uses_last_non_padding_token_for_each_row():
    model = TinyModel()
    batch = {
        "input_ids": torch.tensor([[0, 3, 4], [5, 6, 0]]),
        "attention_mask": torch.tensor([[0, 1, 1], [1, 1, 0]]),
    }
    result = capture_final_prompt_residual(model, batch, "block")
    assert result.tolist() == [[4.0, 5.0], [6.0, 7.0]]


def test_sae_forward_and_loss_are_finite():
    model = ReLUSAE(4, 8)
    x = torch.randn(3, 4)
    reconstruction, features = model(x)
    loss, mse, sparsity = sae_loss(x, reconstruction, features, 1e-3)
    assert reconstruction.shape == x.shape
    assert features.shape == (3, 8)
    assert torch.isfinite(loss) and torch.isfinite(mse) and torch.isfinite(sparsity)


def test_execution_readiness_stays_blocked_for_draft():
    config = {
        "status": "PREREGISTRATION_DRAFT",
        "execution_authorized": False,
        "model": {"revision": "REQUIRED", "weight_sha256": "REQUIRED"},
        "provenance": {},
    }
    blockers = validate_execution_readiness(config)
    assert blockers
    assert any("execution_authorized" in item for item in blockers)
