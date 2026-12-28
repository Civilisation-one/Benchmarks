# Benchmark registry

This registry tracks specification and execution status. **PLANNED** means not yet executed.

| ID | Track | Purpose | Status |
|---|---|---|---|
| BENCH-REF-001 | NIST CODATA reference constants | Check numerical values, units, significant figures, and uncertainty propagation against CODATA reference data. | PLANNED |
| BENCH-SR-001 | CP3 symbolic regression | Reproduce selected public symbolic-regression benchmark tasks and compare against declared baselines. | PLANNED |
| BENCH-COSMO-001 | Cosmology symbolic regression | Evaluate candidate equations on documented cosmological observations with held-out validation. | PLANNED |
| BENCH-AI-SNQ-001 | SNQ system evaluation | Evaluate a precisely identified SNQ implementation against task-specific baselines. | BLOCKED: implementation identity/specification required |
| TLT-TIME-003 | Relational clock and arrow of time | Test reversible dynamics, mixing, global/reduced entropy, clock reversal, initial macrostates, internal clocks, and candidate generators. | DRAFT: oscillator and mixing reference sources plus local records added; target-environment execution, quantum implementation, and independent reproduction pending |
| C1-DNA-DUPLEX-001 | Independent duplex-codon information verification | Test codon-torus algebra, sequential/antisense predictive value, confounders, topology, and synthetic-mRNA translation claims. | PROPOSED: protocol added; not run or validated |
| C1-MI-TEST-001 | Feature-to-behaviour causal verification | Test whether a selected SAE feature causally influences refusal behaviour under controlled interventions and matched controls. | PREREGISTRATION DRAFT: v0.3 uploaded; not frozen, not run, not validated |
| C1-AIV-001-D5 | AI calibration verification | Falsify calibration claims using C1-CAL-01 through C1-CAL-05: abstention, confidence calibration, evidence-sensitive correction, limitation boundaries, and evidence perturbation. | SPECIFICATION/TEMPLATE DRAFT: protocol and JSON templates added; thresholds unset; not locked, not run, not validated |

## Promotion rule

A track may move from PLANNED to SPECIFIED only when its data, targets, baselines, metrics, split rules, and acceptance criteria are documented. It may move to EXECUTED only when a complete run record and artefacts exist. Independent review is recorded separately.

For C1-AIV-001-D5, a formal evaluation cannot begin until pilot-derived thresholds and all required sample sizes and procedures are preregistered and locked. A completed template or schema validation is not a benchmark execution or calibration result.
