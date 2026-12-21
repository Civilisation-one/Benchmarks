"""D1 host capability check; reports facts and never provisions infrastructure."""
from __future__ import annotations

import json
import os
import platform
import shutil
import subprocess
import sys

import torch


def command_output(command: list[str]) -> tuple[int, str]:
    if not shutil.which(command[0]):
        return 127, f"{command[0]} not found"
    proc = subprocess.run(command, text=True, capture_output=True, check=False)
    return proc.returncode, (proc.stdout + proc.stderr).strip()


def main() -> int:
    cuda_available = torch.cuda.is_available()
    gpu = None
    vram = None
    if cuda_available:
        props = torch.cuda.get_device_properties(0)
        gpu = props.name
        vram = props.total_memory
    nvidia_status, nvidia_output = command_output(["nvidia-smi", "-L"])
    report = {
        "python": sys.version,
        "platform": platform.platform(),
        "torch": torch.__version__,
        "torch_cuda_build": torch.version.cuda,
        "cuda_available_to_torch": cuda_available,
        "cuda_device_count": torch.cuda.device_count(),
        "gpu_name": gpu,
        "gpu_vram_bytes": vram,
        "nvidia_smi_exit_code": nvidia_status,
        "nvidia_smi": nvidia_output,
        "container": bool(os.path.exists("/.dockerenv")),
        "status": "GPU_VISIBLE" if cuda_available and nvidia_status == 0 else "GPU_NOT_VERIFIED",
    }
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "GPU_VISIBLE" else 2


if __name__ == "__main__":
    raise SystemExit(main())
