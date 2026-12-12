# Benchmark governance

## 1. Scope

The repository hosts reproducible evaluations of computational methods and scientific models. It does not certify a theory as physically true. Benchmark outcomes support only the claims directly measured by the benchmark.

## 2. Required declaration before a run

Every benchmark specification must declare:

- research question and intended claim;
- dataset name, version, source URL, licence, checksum, and acquisition date;
- target variable(s), units, transformations, exclusions, and missing-data policy;
- train, validation, and test split rules, including fixed split identifiers;
- baseline method(s), implementation version, and configuration;
- candidate method(s), code revision, dependencies, and compute environment;
- metrics, metric units, aggregation method, and acceptance thresholds;
- random seeds and number of independent repetitions;
- uncertainty estimation and statistical comparison method;
- known limitations and possible leakage paths.

## 3. Evaluation separation

Keep these dimensions separate:

1. **Data validity** — provenance, quality, units, and licence.
2. **Implementation validity** — whether the declared method ran as specified.
3. **Predictive performance** — performance on held-out data.
4. **Equation recovery** — recovery of a known generating or reference expression where applicable.
5. **Model complexity** — declared complexity measure, such as expression-tree size.
6. **Robustness** — sensitivity to noise, perturbations, seeds, and distribution shift.
7. **Scientific interpretation** — whether the result supports the stated scientific claim.

A high score in one dimension does not imply success in another.

## 4. Leakage and fair comparison

- Freeze test partitions before tuning.
- Do not expose test targets, test-derived statistics, or test feedback to model selection.
- Apply equivalent preprocessing and information access to all methods.
- Record any external data or pretrained knowledge available to a method.
- Report failed runs and exclusions; do not silently discard inconvenient outcomes.
- If a benchmark is modified after results are seen, assign a new specification version.

## 5. Outcome labels

- **PASS** — all predeclared primary criteria are met and required artefacts are available.
- **FAIL** — at least one predeclared decisive criterion is not met.
- **INCONCLUSIVE** — evidence is insufficient, invalid, underpowered, or affected by unresolved implementation/data issues.

Do not convert an inconclusive result into a pass by changing thresholds after the run.

## 6. Claim boundaries

A numerical fit is not, by itself, evidence that an equation is a fundamental law. Recovery of a known equation on synthetic data demonstrates capability under that data-generating process, not universal discovery. Agreement with reference constants validates numerical handling only to the extent tested. Cosmological model comparison is conditional on the selected data, likelihood, assumptions, and systematics.

## 7. Review and publication

A result should be reviewed by someone other than the primary implementer where feasible. Preserve review comments and corrections. Any benchmark result must link to its specification, code revision, dataset manifest, run configuration, raw outputs, and analysis. Mark unverified claims explicitly.
