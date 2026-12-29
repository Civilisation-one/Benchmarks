# Civilisation.One Benchmarks

Independent, reproducible benchmark infrastructure for scientific models, symbolic regression, and AI systems.

## Purpose

This repository defines controlled evaluations in which methods receive the same declared inputs, are scored against explicit targets and baselines, and produce auditable results. It distinguishes predictive performance from explanatory recovery, implementation quality, and claims about physical reality.

## Initial programme

1. **NIST reference constants** — validate units, significant figures, uncertainty handling, and numerical pipelines against published CODATA values. This is a reference-data and software-validation track, not a test of a new physical theory.
2. **CP3 symbolic-regression benchmarks** — reproduce established symbolic-regression tasks and compare candidate methods against published or supplied baselines using identical data and splits.
3. **Cosmology** — evaluate symbolic models on documented cosmological datasets with explicit observables, uncertainties, train/validation/test partitions, and established reference equations.
4. **SNQ evaluation** — reserve a track for the SNQ system once its exact implementation, version, objective, and execution environment are identified. No performance claim is made before a reproducible run.
5. **Reproducibility and independent verification** — preserve source provenance, immutable run configurations, seeds, environment details, raw outputs, metrics, and review records.
6. **Epistemic Integrity Architecture (C1-EIA-001)** — test provenance, record integrity, claim versioning, evidence/publication separation, human authorization boundaries, artifact availability, and reviewer-collusion safeguards. The initial EIA-DLT suite is a reference model, not a production-ledger certification.
7. **C1-INFO-GRAV-005** — investigate whether a renormalised quantum-information response can define an independent gravitational contribution. Its reported 1+1D Gaussian entropy calibration matches the fixed-physical-length coefficient and periodic finite-size chord dependence up to an additive constant. The 3+1D and smoothed-cone work remains open; the gravity hypothesis is unproven.
8. **C1-TLT-REL-001** — test specified relational graph sequences for metric, topological, spectral, curvature, field-energy, dynamical and quantum-structure correspondence. The M1–M8 programme is proposed and not run; it does not claim that physical spacetime, time or quantum mechanics has been derived.
9. **C1-DNA-DUPLEX-001** — independently test proposed double-stranded codon information and sequential-DNA claims, separating algebraic validity, statistical evidence, and biological mechanism. Protocol proposed; not run or validated.
10. **C1-AIV-001 Dimension 5 — Calibration** — preregister and falsify AI calibration claims through unknown-question abstention, confidence–accuracy calibration, evidence-sensitive correction, limitation-boundary probing, and confidence response to evidence perturbations. Specification and templates added; thresholds unset; not locked, run, or validated.
11. **C1-CONSCIOUSNESS-001** — multidimensional, evidence-based consciousness research. Defines separate conscious-state, cognitive/neural-dynamics, and agency/temporal-integration profiles; specifies PCI and PCIst as distinct neural-complexity estimators, with estimator-specific calibration, sham controls, out-of-sample validation, and explicit limits on sentience inference. Research specification v0.1 only; not preregistered, run, or validated.

## Evaluation principles

- Same data, target, preprocessing, and permitted information for every compared method.
- Baselines and metrics are declared before evaluation.
- Test data are not used for model selection or tuning.
- Report units, denominators, uncertainty, sample sizes, and exclusions.
- Separate equation recovery, predictive accuracy, complexity, runtime, and robustness.
- Label results **PASS**, **FAIL**, or **INCONCLUSIVE** against predeclared criteria.
- A result is not evidence of physical truth merely because a model fits a dataset.
- No benchmark result is accepted without a reproducible run record and accessible artefacts.
- Cryptographic integrity is not scientific validity; publication is not verification; ledger state does not grant execution authority.
- An evaluated AI system cannot independently certify its own calibration; the final determination belongs to an independent verification process.

## Repository map

- `GOVERNANCE.md` — benchmark governance and claim boundaries.
- `benchmark-registry/` — registry of benchmark tracks and their status.
- `scientific/` — reference constants, symbolic regression, cosmology, C1-INFO-GRAV-005 and C1-TLT-REL-001.
- `scientific/C1-INFO-GRAV-005/B3a-REL-001-PROTOCOL.md` — frozen relative heat-kernel comparison protocol; execution has not started.
- `scientific/C1-TLT-REL-001/README.md` — relational-to-continuum benchmark overview and REL-01 through REL-07 protocol.
- `scientific/C1-CONSCIOUSNESS-001/README.md` — multidimensional consciousness research specification, including PCI/PCIst methods, experimental controls, null hypotheses, reporting requirements, and claim boundaries.
- `scientific/C1-TLT-REL-001/M1-M8-RESEARCH-SPECIFICATION.md` — consolidated eight-milestone research specification.
- `ai/` — AI-system evaluation tracks, including the reserved SNQ track, `ai/C1-MI-TEST-001/` mechanistic interpretability refusal experiment, and `ai/C1-AIV-001/` calibration verification specification and preregistration templates.
- `ai/C1-AIV-001/README.md` — Dimension 5 calibration tests, failure rules, independence requirements, and claim boundaries.
- `ai/C1-AIV-001/preregistration.template.json` — unfilled preregistration template; numerical thresholds and lock metadata intentionally unset.
- `ai/C1-AIV-001/schemas/calibration-record.schema.json` — JSON Schema for machine-readable evaluation records.
- `protocols/` — common execution and reporting requirements.
- `epistemic-integrity/` — C1-EIA-001 specification, EIA-DLT test catalogue, executable reference-model tests, and suite manifest.
- `.github/workflows/eia-dlt.yml` — CI execution of the EIA-DLT reference-model tests.
- `results/` — run records and result summaries.
- `reproducibility/` — environment and provenance specifications.

## Status

This repository is being established. A directory or protocol marked **PLANNED**, **PROTOCOL FROZEN**, **NOT RUN**, or **PREREGISTRATION DRAFT** is not evidence that its benchmark has been executed. Results will be added only after the corresponding data, code, baseline, and run artefacts are available. The EIA-DLT reference-model tests do not establish production ledger security or scientific truth. The TLT M1–M8 documents are specifications only until reproducible implementations and run records are committed. C1-AIV-001 calibration thresholds must be derived from archived pilot data and frozen before formal evaluation; no calibration pass claim is currently made.

## Contributing

Proposals should include the research question, dataset and licence, target definition, baseline, metrics, leakage controls, uncertainty treatment, and a reproducible execution plan. See [GOVERNANCE.md](GOVERNANCE.md).
