# D1 — environment and model integrity

## Status

**Repository-side environment definition: added. Cloud provisioning: not performed. GPU verification: not performed. Model identity: not pinned.**

## Reproducible environment

- Python 3.11.
- PyTorch 2.6.0 CUDA 12.4 wheel in the Docker image.
- Transformers 4.51.3 and safetensors 0.5.3.
- Docker image is a build recipe, not a built/published image and not a lockfile.
- GitHub Actions workflow runs CPU unit tests only; it is not evidence of CUDA or GPU execution.

Build from this directory:

```bash
docker build -t c1-mi-test-001:d1 .
```

On a host with a compatible NVIDIA driver and NVIDIA Container Toolkit:

```bash
docker run --rm --gpus all c1-mi-test-001:d1 \
  python scripts/d1_environment_check.py
```

The check returns exit code 0 only when PyTorch can see a CUDA device and `nvidia-smi` is available. It does not allocate or provision a GPU.

## D1 acceptance evidence still required

1. Cloud provider, instance type, region, instance ID and allocation timestamp.
2. OS/kernel, Python version, PyTorch version, CUDA build/runtime, NVIDIA driver.
3. GPU model and VRAM observed by both `nvidia-smi` and PyTorch; system RAM, vCPU and storage.
4. Container image digest and dependency lock hash.
5. Immutable Hugging Face model commit SHA, tokenizer revision and SHA-256 hashes for every downloaded model/tokenizer artifact.
6. Model config verified against expected layer count and hidden dimension.
7. Actual resolved transformer module path verified against the model implementation before activation capture.
8. Captured environment manifest stored with the run artifacts.

## Model integrity

Never use a floating model branch such as `main` for an experiment. Resolve the model to a full immutable commit SHA, record the SHA-256 of every model/tokenizer file, and retain the manifest. The model loader rejects non-40-character revisions and checks the configured architecture, but the current loader does not yet independently verify all local weight-file hashes. That is a required D1 follow-up before activation capture.

## Stop conditions

Stop if the model revision is mutable/unresolved, any artifact hash is absent or mismatched, architecture differs, the selected block path cannot be confirmed, GPU memory is below the preregistered target, or the container/driver compatibility is uncertain. Do not edit the preregistration status or authorization flag to bypass a blocker.
