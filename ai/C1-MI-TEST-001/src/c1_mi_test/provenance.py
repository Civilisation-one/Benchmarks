"""Content hashing and machine-readable run provenance."""
from __future__ import annotations

import hashlib
import json
import platform
import subprocess
from pathlib import Path
from typing import Any

import torch


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def git_commit(cwd: str | Path = ".") -> str | None:
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=cwd, text=True, stderr=subprocess.DEVNULL
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def runtime_manifest(config_path: str | Path) -> dict[str, Any]:
    cuda = torch.cuda.is_available()
    return {
        "experiment_id": "C1-MI-TEST-001",
        "runtime": {
            "python": platform.python_version(),
            "platform": platform.platform(),
            "torch": torch.__version__,
            "cuda_available": cuda,
            "cuda_version": torch.version.cuda,
            "gpu_name": torch.cuda.get_device_name(0) if cuda else None,
            "gpu_vram_bytes": torch.cuda.get_device_properties(0).total_memory if cuda else None,
        },
        "source_commit": git_commit(),
        "preregistration_path": str(config_path),
        "preregistration_sha256": sha256_file(config_path),
        "status": "ENVIRONMENT_INSPECTED_NOT_EXPERIMENTALLY_VALIDATED",
    }


def write_manifest(manifest: dict[str, Any], output: str | Path) -> None:
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
