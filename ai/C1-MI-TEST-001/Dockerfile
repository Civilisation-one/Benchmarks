# GPU-capable runtime base; host must provide NVIDIA Container Toolkit.
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates git tini && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /opt/c1-mi

# CUDA 12.4 wheel. GPU access still depends on a compatible host driver/runtime.
RUN python -m pip install --upgrade pip && \
    python -m pip install torch==2.6.0 --index-url https://download.pytorch.org/whl/cu124

COPY pyproject.toml README.md ./
COPY src ./src
RUN python -m pip install --no-deps -e . && \
    python -m pip install transformers==4.51.3 safetensors==0.5.3 \
      numpy==2.2.4 PyYAML jsonschema==4.23.0

COPY . .
ENTRYPOINT ["/usr/bin/tini", "--"]
CMD ["python", "-m", "c1_mi_test.cli", "preflight", "--config", "preregistration.yaml"]
