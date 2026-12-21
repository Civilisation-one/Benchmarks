# C1-MI-TEST-001 runtime implementation status

**Implementation tranche:** 0.1.0  
**Branch:** `feat/c1-mi-test-001-runtime`  
**Status:** source scaffold added; not executed in a cloud environment; not scientifically validated.

## Implemented in this tranche

- Python package and CLI entry point.
- Preregistration loader and explicit execution-readiness blockers.
- Strict 40-character model commit requirement in the model loader.
- Architecture verification against configured layer count and hidden dimension.
- Hook-path resolver and final-non-padding-token residual capture.
- ReLU sparse autoencoder and MSE + L1 training loop.
- Runtime/preregistration SHA-256 manifest.
- JSONL schema validation and semantic-family split leakage check.
- CPU unit tests for architecture gating, activation indexing, SAE loss, and authorization blockers.

## Not implemented yet

- Dataset creation, annotation workflow, test-set sealing and access control.
- Full model weight/tokenizer hash verification and immutable artifact storage.
- Resolved dependency lockfile and container image.
- SAE calibration-corpus ingestion, checkpoint selection, dead-feature policy and feature normalisation.
- Feature discovery/classifier, intervention runner, restoration patching and matched-control orchestration.
- Frozen output scorer, human adjudication interface, statistical analysis, Holm correction and family-clustered bootstrap.
- Independent replication and audit report.

## Safety and execution boundary

The CLI does not authorize an experiment. The checked-in preregistration remains a draft with `execution_authorized: false`. No model download, activation capture, SAE training, test-set access, or model-behaviour evaluation is performed by the unit tests. Do not change authorization or status fields merely to bypass readiness checks.
