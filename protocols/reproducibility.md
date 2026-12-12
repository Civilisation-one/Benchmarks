# Reproducibility protocol

Every executed benchmark run must have a durable, machine-readable record.

## Required run identity

- benchmark ID and specification version;
- unique run ID and UTC timestamp;
- repository URL, code commit SHA, and working-tree status;
- dataset source, release, checksum, and split identifiers;
- model/method name, version, configuration, and prompt where relevant;
- evaluator/scorer version and metric implementation;
- dependency lockfile and runtime versions;
- operating system, hardware, accelerator, and relevant driver versions;
- random seeds and repetition count;
- command line or exact invocation;
- resource limits and observed runtime/memory;
- raw outputs, logs, errors, and exclusions;
- analysis script revision and generated report checksum.

## Result integrity

Preserve raw predictions and per-case outputs, not only aggregate scores. Store metric units, denominators, sample counts, confidence intervals or other uncertainty summaries, and the exact method used to calculate them. Record all failed or interrupted runs.

## Minimum result status

Each run is classified as PASS, FAIL, or INCONCLUSIVE against criteria fixed in the benchmark specification. Implementation/CI status and scientific-performance status are separate fields.
