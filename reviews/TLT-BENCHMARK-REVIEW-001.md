# Thin Line Theory — Benchmark Review 001

**Review date:** 2026-12-12  
**Benchmark repository:** https://github.com/Civilisation-one/Benchmarks  
**Review status:** PRELIMINARY / INCONCLUSIVE  
**Evidence class:** analytical review; no computational benchmark execution performed.

## 1. Executive finding

The current evidence does not establish Thin Line Theory (TLT) as a validated physical theory. The benchmark programme is suitable in principle, but all relevant tracks remain PLANNED and SNQ remains BLOCKED. No TLT-specific executable, frozen benchmark specification, dataset manifest, run manifest, or measured result was found in the inspected benchmark materials.

The three-node scalar consensus baseline converges in a known parameter range, but the proposed pairwise distance collapses to zero. It therefore does not demonstrate a non-degenerate emergent geometry.

**Overall TLT benchmark verdict: INCONCLUSIVE.**  
**Claim that E001-A demonstrates non-degenerate emergent geometry: FAIL under the stated distance definition.**

## 2. Sources and scope

Inspected Civilisation.One benchmark branch files: README, GOVERNANCE, benchmark registry, NIST, CP3, Cosmology, SNQ, reproducibility protocol and results README.

External references inspected:
- NIST CODATA: https://physics.nist.gov/constants
- NIST 2022 CODATA publication: https://www.nist.gov/publications/codata-recommended-values-fundamental-physical-constants-2022
- CP3 implementation: https://github.com/CP3-Origins/cp3-bench
- CP3 example datasets: https://github.com/CP3-Origins/Things-to-bench
- CP3 paper: https://arxiv.org/abs/2406.15531

The CP3 paper describes 12 symbolic-regression algorithms and 28 datasets across six astrophysical setups. The Things-to-bench README lists synthetic functions F1–F8; its example script enumerates cosmology datasets C1a–C6c. These are candidate benchmark materials, not evidence that TLT has been evaluated on them. Exact upstream commit IDs, dataset checksums, licences and local copies remain to be pinned.

NIST's latest published reference set inspected here is the 2022 CODATA adjustment (web version 9.0). CODATA is a metrology/reference-data track, not by itself a theory-discovery benchmark.

## 3. Track-by-track assessment

| Track | What it can test | TLT evidence currently available | Verdict |
|---|---|---|---|
| BENCH-REF-001 — NIST CODATA | Constants, units, precision, uncertainty; independently derived TLT predictions | No TLT-derived numerical predictions or uncertainty model | INCONCLUSIVE / NOT YET APPLICABLE |
| BENCH-SR-001 — CP3 | Equation recovery and held-out prediction by a specified algorithm | No identified TLT symbolic-regression executable/configuration; no tasks run | INCONCLUSIVE |
| BENCH-COSMO-001 — cosmology | Out-of-sample prediction and likelihood comparison | No TLT cosmological observable, parameterisation, likelihood, data split or prediction | INCONCLUSIVE |
| BENCH-AI-SNQ-001 — SNQ | SNQ performance against known methods | Implementation identity and task unspecified | BLOCKED |
| TLT-E001 — three-line geometry | Stable, non-degenerate relational geometry | Analytic review of scalar consensus only; no simulation or replication | PARTIAL ANALYTICAL REVIEW |

### 3.1 NIST CODATA

A match to CODATA is meaningful only if TLT derives a numerical value independently, before the reference value is used for calibration or tuning. Inserting CODATA values into a model, reproducing them from a data file, or fitting free parameters to them is not a prediction.

Before a TLT–NIST test can be specified, TLT must provide:
1. A derivation from explicitly defined axioms and equations.
2. A numerical prediction with units.
3. A declared uncertainty or error bound.
4. A rule fixing all free parameters without using the target constant.
5. A preregistered comparison tolerance.

Until then, NIST can validate the benchmark software and unit/uncertainty pipeline, but cannot validate TLT.

### 3.2 CP3 symbolic-regression benchmark

CP3 accepts CSV datasets with a \`target\` column and input-feature columns, and compares symbolic-regression methods. This is suitable for testing a defined algorithm such as SNQ or a TLT-derived equation-search procedure.

It does not automatically test a conceptual physical framework. TLT needs a reproducible candidate implementation and a precise claim: for example, recover a known generating equation from training data and predict held-out targets better than a declared reference method.

The first reproduction must pin both upstream repositories to immutable commit SHAs and record exact dataset files, preprocessing, target definitions, split IDs, licences, seeds, baseline methods and resource limits. “Same data in, number out” also requires equal information access and scoring, not just identical CSV files.

No CP3 benchmark score is reported.

### 3.3 Cosmology

No TLT cosmological prediction is specified in the reviewed benchmark artefacts. A test requires a map from TLT variables to observables, parameter set, likelihood, uncertainty/covariance treatment, nuisance parameters, standard cosmological baseline and frozen out-of-sample evaluation.

A fitted expression alone would not establish a physical law. A credible result must account for uncertainty, systematics, model flexibility and held-out performance.

No cosmological fit or likelihood evaluation is reported.

### 3.4 SNQ

The benchmark repository correctly blocks this track until SNQ is unambiguously identified. Do not assign SNQ a meaning or claim performance until its canonical repository, version/commit, executable entry point, task, input/output schema, dependencies, prior knowledge, compute budget and baseline are declared.

## 4. Mathematical review: TLT-E001-A scalar consensus baseline

The proposed baseline is:

\[
x_i(n+1)=x_i(n)+\alpha\sum_{j\ne i}(x_j(n)-x_i(n)),
\qquad i\in\{1,2,3\}.
\]

For three fully connected nodes with equal weights:

\[
\mathbf{x}_{n+1}=W\mathbf{x}_n,\qquad
W=(1-3\alpha)I+\alpha\mathbf{1}\mathbf{1}^{T}.
\]

The eigenvalue along the uniform/mean direction is 1. The two independent transverse modes have eigenvalue \(1-3\alpha\). The mean is conserved, and deviations from the mean decay asymptotically exactly when:

\[
|1-3\alpha|<1
\quad\Longleftrightarrow\quad
0<\alpha<\frac{2}{3}.
\]

For any pair:

\[
x_i(n)-x_j(n)=(1-3\alpha)^n[x_i(0)-x_j(0)].
\]

Therefore, for the proposed pairwise distance:

\[
d_{ij}(n)=|x_i(n)-x_j(n)|
=|1-3\alpha|^n d_{ij}(0)\to0.
\]

**Interpretation:** the update converges to consensus. If the three nodes are distinct entities, the proposed distance ceases to satisfy identity of indiscernibles in the limit: distinct nodes have zero distance. At finite n it may define a metric on the three labels if all initial values are distinct, but the limiting geometry is degenerate. At \(\alpha=1/3\), all states coincide in one step. At \(\alpha=2/3\), the transverse mode has magnitude one and does not decay; outside the open interval the consensus mode is not asymptotically stable.

This is a standard consensus result. It is a useful control baseline, not a novel TLT result and not evidence of emergent space.

### Required repair to the E001 claim

Do not describe scalar consensus as demonstrating emergent non-degenerate geometry. Either:
- change the claim to “consensus dynamics on a pre-existing labelled node set”; or
- define an independent relational/geometric construction whose distances remain non-zero for distinct nodes, prove the intended metric or geometric axioms, and compare against controls that do not contain the claimed TLT mechanism.

If geometry is intended to emerge, specify the primitive entities, observables, operational distance measurement, why the metric is not inserted by hand, and which result would falsify the emergence claim.

## 5. Review of the proposed E001-B potential model

The candidate potential previously proposed was:

\[
U(X)=\frac{\kappa}{2}\sum_i|x_i-\bar{x}|^2
+\sum_{i<j}\frac{A}{|x_i-x_j|^p},
\qquad
\dot{x}_i=-\mu\nabla_{x_i}U.
\]

For three points in a Euclidean plane, equal pair interactions and the stated isotropic confinement, the symmetric equilibrium is equilateral. Its side length follows from minimising \(U(r)=\kappa r^2/2+3Ar^{-p}\):

\[
r_* = \left(\frac{3Ap}{\kappa}\right)^{1/(p+2)}.
\]

This follows from the chosen Euclidean configuration space and potential. It does not show that Euclidean geometry or spacetime emerges from TLT. The model assumes a 2D Euclidean embedding, a centre, quadratic confinement, inverse-power repulsion and parameters with appropriate dimensions. It is a candidate phenomenological model, not a derived canonical TLT law. Stability, basin of attraction, parameter sensitivity and numerical behaviour still require explicit analysis and computation.

## 6. Required next steps

1. Freeze one falsifiable TLT proposition and state what observation would count against it.
2. Separate theory from algorithm: physical equation, dynamical simulator and symbolic-regression algorithm are different benchmark subjects.
3. Complete E001: define state space, update/flow, observables, distance construction, metric axioms, controls, initial-condition distribution, parameter ranges, convergence criteria and failure criteria.
4. Retain scalar consensus as a baseline and add a control with matched dimensionality, parameter budget and compute.
5. Pin CP3 sources: immutable commits, dataset hashes, licences and exact task files.
6. Identify SNQ; otherwise leave the track BLOCKED.
7. Register NIST predictions before lookup/fitting; predictions must be independently derived and parameter-fixed.
8. Run cosmology only after a prediction exists; freeze likelihood, covariance, nuisance treatment, splits and baseline first.
9. Publish all outcomes, including failed runs, raw predictions, per-case residuals, seeds, environment, scorer revision and uncertainty.

## 7. Final verdict

- **TLT as a physical theory:** NOT ESTABLISHED by the evidence reviewed.
- **TLT-E001-A as a demonstration of non-degenerate emergent geometry:** FAIL under \(d_{ij}=|x_i-x_j|\), because the stable regime collapses pairwise distances.
- **TLT-E001-B as evidence of emergent geometry:** NOT ESTABLISHED; it assumes Euclidean geometry and a selected potential.
- **NIST/CODATA validation:** NOT YET APPLICABLE to TLT without independent numerical predictions.
- **CP3 symbolic-regression comparison:** NOT RUN; no identified candidate implementation.
- **Cosmology comparison:** NOT RUN; no TLT prediction/likelihood specification.
- **SNQ:** BLOCKED pending identification.
- **Overall:** INCONCLUSIVE. This is not a blanket falsification of every possible TLT formulation. It is a finding that the current mathematical proposal and benchmark artefacts do not yet support the stronger physical claims.

No simulations, CP3 runs, NIST numerical validation, cosmological fits or independent replications were performed in preparing this review.
