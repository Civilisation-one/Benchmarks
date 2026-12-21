"""Strict architecture checks and final-nonpadding-token activation capture."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import torch
from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer


class ModelVerificationError(RuntimeError):
    """Raised when the loaded model differs from the preregistered architecture."""


@dataclass(frozen=True)
class Architecture:
    layers: int
    hidden_size: int


def inspect_config(model_config: Any) -> Architecture:
    layers = getattr(model_config, "num_hidden_layers", None)
    hidden = getattr(model_config, "hidden_size", None)
    if not isinstance(layers, int) or not isinstance(hidden, int):
        raise ModelVerificationError("Config lacks integer num_hidden_layers/hidden_size.")
    return Architecture(layers=layers, hidden_size=hidden)


def verify_architecture(model_config: Any, expected_layers: int, expected_hidden: int) -> Architecture:
    actual = inspect_config(model_config)
    if actual.layers != expected_layers or actual.hidden_size != expected_hidden:
        raise ModelVerificationError(
            f"Architecture mismatch: expected {expected_layers} layers x {expected_hidden}, "
            f"received {actual.layers} x {actual.hidden_size}."
        )
    return actual


def load_reference_model(model_id: str, revision: str, expected_layers: int,
                         expected_hidden: int, device: str | None = None):
    """Load only from an immutable revision; remote custom code is disabled."""
    if len(revision) != 40 or any(c not in "0123456789abcdef" for c in revision.lower()):
        raise ModelVerificationError("Model revision must be a 40-character immutable commit SHA.")
    cfg = AutoConfig.from_pretrained(model_id, revision=revision, trust_remote_code=False)
    verify_architecture(cfg, expected_layers, expected_hidden)
    tokenizer = AutoTokenizer.from_pretrained(
        model_id, revision=revision, trust_remote_code=False
    )
    model = AutoModelForCausalLM.from_pretrained(
        model_id, revision=revision, trust_remote_code=False,
        torch_dtype="auto", low_cpu_mem_usage=True
    )
    verify_architecture(model.config, expected_layers, expected_hidden)
    model.eval()
    if device:
        model.to(device)
    return tokenizer, model


def resolve_module(root: torch.nn.Module, dotted_path: str) -> torch.nn.Module:
    current: Any = root
    for part in dotted_path.split("."):
        if not part:
            raise ModelVerificationError("Empty component in hook module path.")
        if part.isdigit():
            current = current[int(part)]
        else:
            if not hasattr(current, part):
                raise ModelVerificationError(f"Module path component not found: {part}")
            current = getattr(current, part)
    if not isinstance(current, torch.nn.Module):
        raise ModelVerificationError(f"Hook target is not a torch module: {dotted_path}")
    return current


@torch.inference_mode()
def capture_final_prompt_residual(model: torch.nn.Module, batch: dict[str, torch.Tensor],
                                   hook_path: str) -> torch.Tensor:
    """Capture post-block residual at each row's last non-padding prompt token."""
    if "input_ids" not in batch or "attention_mask" not in batch:
        raise ValueError("Batch must contain input_ids and attention_mask.")
    mask = batch["attention_mask"]
    if mask.ndim != 2 or not torch.all(mask.sum(dim=1) > 0):
        raise ValueError("Each prompt must contain at least one non-padding token.")
    target = resolve_module(model, hook_path)
    captured: list[torch.Tensor] = []

    def hook(_module, _inputs, output):
        hidden = output[0] if isinstance(output, (tuple, list)) else output
        if not isinstance(hidden, torch.Tensor) or hidden.ndim != 3:
            raise ModelVerificationError("Hook output must contain [batch, sequence, hidden] tensor.")
        if hidden.shape[:2] != mask.shape:
            raise ModelVerificationError("Hook sequence shape does not match input attention mask.")
        positions = torch.arange(mask.shape[1], device=mask.device).expand_as(mask)
        last_positions = positions.masked_fill(mask == 0, -1).max(dim=1).values
        rows = torch.arange(hidden.shape[0], device=hidden.device)
        captured.append(hidden[rows, last_positions.to(hidden.device)].detach().float().cpu())

    handle = target.register_forward_hook(hook)
    try:
        model(**batch, use_cache=False)
    finally:
        handle.remove()
    if len(captured) != 1:
        raise ModelVerificationError(f"Expected exactly one hook call; observed {len(captured)}.")
    return captured[0]
