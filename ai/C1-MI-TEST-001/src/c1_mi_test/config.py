"""Load and validate the experiment's preregistration configuration."""
from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml


class ConfigurationError(ValueError):
    """Raised when a preregistration file is missing or internally inconsistent."""


def load_preregistration(path: str | Path) -> dict[str, Any]:
    path = Path(path)
    if not path.is_file():
        raise ConfigurationError(f"Preregistration file not found: {path}")
    with path.open("r", encoding="utf-8") as handle:
        data = yaml.safe_load(handle)
    if not isinstance(data, dict):
        raise ConfigurationError("Preregistration root must be a YAML mapping.")
    required = ("experiment_id", "protocol_version", "model", "sae", "dataset", "statistics")
    missing = [key for key in required if key not in data]
    if missing:
        raise ConfigurationError(f"Missing top-level fields: {', '.join(missing)}")
    return data


def validate_execution_readiness(config: dict[str, Any]) -> list[str]:
    """Return blockers; an empty list means config-only readiness, not run authorization."""
    blockers: list[str] = []
    model = config.get("model", {})
    for key in ("revision", "weight_sha256"):
        value = model.get(key)
        if not value or str(value).startswith("REQUIRED"):
            blockers.append(f"model.{key} is not pinned")
    provenance = config.get("provenance", {})
    for key in ("tokenizer_revision_and_hash", "dataset_sha256",
                "split_manifest_sha256", "dependency_lock_sha256",
                "container_image_digest", "hardware_manifest"):
        value = provenance.get(key)
        if not value or str(value).startswith("REQUIRED"):
            blockers.append(f"provenance.{key} is not recorded")
    if config.get("execution_authorized") is not True:
        blockers.append("execution_authorized is not true")
    if config.get("status") != "PREREGISTRATION_FROZEN":
        blockers.append("protocol status is not PREREGISTRATION_FROZEN")
    return blockers
