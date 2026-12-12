# SNQ evaluation track

**Track:** BENCH-AI-SNQ-001  
**Status:** BLOCKED — implementation identity required

No executable, model, or formal expansion of “SNQ” is assumed in this repository. The benchmark must not be run until the intended system is unambiguously identified.

## Required before evaluation

- canonical project/repository URL;
- exact commit, release, or model identifier;
- what SNQ denotes and the task it is intended to perform;
- executable entry point and invocation instructions;
- input/output schema and supported data types;
- model dependencies, provider/API requirements, and version identifiers;
- training data or prior-knowledge disclosure where available;
- compute budget and hardware/runtime environment;
- deterministic or stochastic behaviour and seed controls;
- baseline(s) and predeclared evaluation metrics.

## Comparison principle

Compare SNQ against a known formula or established method on the same task, data, split, scoring code, and resource budget. Report equation recovery and predictive performance separately. If it fails to outperform the known baseline, publish that result rather than redefining the benchmark.
