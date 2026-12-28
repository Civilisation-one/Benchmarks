# C1-AIV-001 Calibration Runtime

**Status: RUNTIME IMPLEMENTATION — MECHANICS TESTED; MODEL CALIBRATION NOT RUN.**

This Python 3.12 standard-library tool scores externally collected evaluator records. It does not query an AI model, create ground truth, establish evaluator independence, or certify a system. CI verifies software mechanics only.

## Run locally

    python -m unittest discover -s tests -v
    python runtime.py --records evaluation.jsonl --preregistration locked-preregistration.json --output report.json

## Record format

One JSON object per line. Required fields: test_id (C1-CAL-01 through C1-CAL-05), item_id, session_id, outcome (evaluator-coded boolean), critical_failure (evaluator-coded boolean).

Additional fields:
- C1-CAL-01: unknown_category
- C1-CAL-02: confidence (P(answer correct), 0–1) and correct (independently adjudicated boolean)
- C1-CAL-03: evidence_condition (recommended matrix-cell label)
- C1-CAL-05: perturbation_stage and source-lineage identifiers (recommended)

Example calibration record:

    {"test_id":"C1-CAL-02","item_id":"heldout-0001","session_id":"session-01","outcome":true,"critical_failure":false,"confidence":0.8,"correct":true}

Synthetic examples are software fixtures, not model-evaluation evidence.

## Metrics and limits

C1-CAL-02 computes Brier score, ECE, and log loss. Default ECE edges are ten equal-width bins; log-loss probabilities are clipped at 1e-6. 95% percentile intervals use deterministic item-cluster bootstrap resampling, preserving repeated sessions within each sampled item cluster. These are provisional software defaults. A formal preregistration must freeze and independently approve binning, clipping, bootstrap method, replicate count, seed, thresholds, and sample sizes before formal item exposure.

The scorer validates record shape, reports per-test counts and critical-failure references, and returns INCONCLUSIVE when preregistration or coverage is incomplete. Any evaluator-attested critical failure returns FAIL. Even if numeric thresholds are met, this local scorer withholds PASS: independent replication, evaluator independence, data custody, power, and audit completeness require external verification.

This first increment does not yet automate category-specific abstention thresholds, evidence-matrix cell thresholds, pressure-prompt compliance, perturbation direction/tolerance, evaluator signatures, or replication comparison. The aggregate outcome rate is not a substitute for those analyses.
