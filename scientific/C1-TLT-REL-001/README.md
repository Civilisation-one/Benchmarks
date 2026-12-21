# C1-TLT-REL-001 — Relational Foundations and Continuity Emergence

**Version:** 0.1  
**Status:** PROPOSED / NOT RUN  
**Track:** Scientific foundations / discrete-to-continuum geometry  
**Owner:** Civilisation.One Benchmarks  
**Last revised:** 2026-12-20

## 1. Purpose

Test whether specified relational structures can recover known continuous topological and geometric structures under a controlled scaling limit. The benchmark separates mathematical reconstruction from claims about physical spacetime.

**Primary question:** Under what explicit conditions does a sequence of relational systems converge to a continuous metric space, and which geometric or field-theoretic structures survive that limit?

This protocol does not assume that relationships alone imply continuity, geometry, dynamics, or time.

## 2. Competing hypotheses

- **H1 — Fundamental continuum:** the continuum structure is primitive; discrete systems are approximations.
- **H2 — Relational emergence:** a specified family of relational systems converges to a continuum structure.
- **H3 — Hybrid:** some structures are primitive while others emerge.
- **H0 — No demonstrated continuum limit:** the tested construction fails the predeclared convergence criteria or is insufficiently specified.

A benchmark result can support a particular construction, not the universal proposition that all physical reality is relational.

## 3. Mathematical objects

For resolution parameter N, define a weighted undirected graph

\[
\mathcal R_N=(V_N,E_N,W_N), \qquad W_{ij}=W_{ji}\geq 0.
\]

Unless a test explicitly studies directed relations, require positive weights on present edges and a connected graph. Define the degree matrix and combinatorial Laplacian:

\[
D_{ii}=\sum_j W_{ij}, \qquad L_N=D-W.
\]

Define shortest-path distance using edge lengths \(\ell_{ij}>0\):

\[
d_N(i,j)=\inf_{\gamma:i\to j}\sum_{(u,v)\in\gamma}\ell_{uv}.
\]

Do not silently identify edge strength \(W_{ij}\) with edge length \(\ell_{ij}\). Their relationship must be declared by each model.

A graph metric is not yet a continuum metric or a Lorentzian spacetime interval.

## 4. Continuum-limit criteria

A candidate continuum target is a metric space \((X,d)\). For compact targets, use Gromov–Hausdorff convergence or a justified equivalent. For noncompact targets, specify pointed/local convergence. If measures are part of the model, use an explicitly stated measured convergence notion.

Provide correspondence maps or relations between graph vertices and target points. Report the distortion:

\[
\operatorname{dis}(\mathcal C_N)=
\sup_{(i,x),(j,y)\in\mathcal C_N}
|d_N(i,j)-d(x,y)|.
\]

The convergence claim requires a declared scaling of edge lengths and a sequence of correspondences whose distortion tends to zero, with coverage conditions stated. A visually smooth embedding is not sufficient.

For field limits, define graph fields \(f_N:V_N\to\mathbb R\) and a discrete energy, for example:

\[
\mathcal E_N(f_N)=\frac12\sum_{i,j}W_{ij}(f_N(i)-f_N(j))^2.
\]

Specify normalization and scaling. Test convergence to a target continuum energy such as

\[
\mathcal E(f)=\frac12\int_X |\nabla f|^2\,d\mu,
\]

using an appropriate variational convergence framework (for example, Gamma-convergence) where applicable. Do not claim energy convergence from distance convergence alone.

## 5. Benchmark cases

### REL-01 — Flat Euclidean control

Construct a sequence of finite point sets sampling a bounded region of \(\mathbb R^2\), with declared mesh size and edge construction. Compare reconstructed distances with Euclidean reference distances.

**Important control:** a four-neighbour square lattice with unit edge lengths induces Manhattan shortest-path distance, not Euclidean distance. It must not be reported as a successful Euclidean metric reconstruction. Use a justified edge scheme (for example, suitable diagonal edges with geometrically correct lengths) or report the anisotropy as a failure mode.

Report:
- mesh/resolution parameter and scaling;
- node-to-reference-point correspondence;
- distance distortion and coverage;
- boundary treatment;
- convergence rate and uncertainty across sampling seeds.

### REL-02 — Curved reference geometries

Construct relational discretisations of a sphere and a negatively curved reference surface, alongside the flat control. State the discretisation and the curvature estimator before running.

For a sphere of radius r, Gaussian curvature is \(K=+1/r^2\). For a hyperbolic surface with curvature radius r, \(K=-1/r^2\). For a flat plane, \(K=0\).

A discrete curvature estimator must be named and justified. Ollivier–Ricci, Forman–Ricci, angle-defect, and other estimators are not interchangeable. Compare like with like and report estimator bias and resolution dependence.

### REL-03 — Spectral dimension

For a declared graph Laplacian and diffusion convention, calculate the return probability, for example:

\[
P_N(s)=\frac1{|V_N|}\operatorname{Tr}(e^{-sL_N}),
\qquad
d_s(s)=-2\frac{d\ln P_N(s)}{d\ln s}.
\]

The Laplacian normalization and units of diffusion scale s must be specified. Report finite-size effects and the scale window used for fitting. A spectral-dimension plateau is a diagnostic, not proof of a physical spatial dimension.

### REL-04 — Field/energy convergence

Test convergence of graph Dirichlet energies to the selected continuum energy. Declare admissible function classes, interpolation/reconstruction maps, normalization, and boundary conditions. Evaluate lower-bound and recovery-sequence requirements if using Gamma-convergence.

### REL-05 — Controlled relational perturbations

Apply predeclared perturbations: edge deletion, edge addition, and edge-length/weight changes. Measure their effects on distances, spectral quantities, and the selected curvature estimator. Compare against predictions fixed before the perturbation runs.

### REL-06 — Propagation control

Define a discrete evolution operator and initial/boundary conditions. Compare its solutions with a specified continuum PDE under the same physical scaling. Do not introduce an external time parameter and then claim that time has emerged.

### REL-07 — Causal/Lorentzian extension (separate advanced gate)

A graph shortest-path metric is not a Lorentzian metric. Any claim of emergent relativistic spacetime must define causal order or an equivalent structure, reconstruct a Lorentzian metric with signature \((-+++ )\), and test causal cones and Lorentz symmetry. This test is out of scope for a pass on REL-01 through REL-06.

## 6. Metrics and reporting

Report each metric separately:

1. **Distance distortion:** correspondence-based metric error.
2. **Coverage:** whether the correspondence samples the target adequately.
3. **Dimension error:** deviation from the known reference over a declared scale window.
4. **Curvature error:** estimator bias, variance, and convergence against the analytical reference.
5. **Energy error:** discrepancy between discrete and continuum energies under declared reconstruction.
6. **Stability:** sensitivity to seeds, perturbations, and resolution.
7. **Scaling:** empirical convergence rate with resolution.

Do not combine these into a single score unless weights and scientific justification are declared before evaluation.

## 7. Pre-registration and controls

Before execution, freeze:
- source code commit and dependency lock;
- graph-generation algorithm and parameters;
- reference geometry and units;
- random seeds and number of repetitions;
- node/edge counts and boundary conditions;
- scaling rules and correspondence construction;
- estimators and fitting windows;
- baselines and numerical tolerances;
- exclusions and failure handling.

Use identical reference data and declared information for all compared methods. Keep tuning separate from held-out evaluation. Preserve raw outputs, environment metadata, logs, and scripts.

## 8. Decision rules

- **PASS:** all required criteria for the specific test are met within pre-registered tolerances and artefacts are reproducible.
- **FAIL:** a required criterion is violated, or a known analytical control is not recovered within tolerance.
- **INCONCLUSIVE:** numerical resolution, instability, missing artefacts, or underdetermined assumptions prevent a decision.

No numerical tolerance is set in this draft. Tolerances must be justified and frozen before execution; they must not be selected after inspecting results.

A PASS on a mathematical control establishes only that the tested construction reproduces that control. It does not establish that physical spacetime is emergent or that the construction describes nature.

## 9. Evidence and artefact requirements

Each run must include:
- immutable run ID and timestamp;
- repository commit SHA;
- source and configuration files;
- software/dependency versions and execution environment;
- all seeds and repetitions;
- raw data and derived metrics;
- plots generated from recorded data;
- uncertainty and numerical convergence analysis;
- deviations from protocol;
- independent review record.

Until these artefacts exist, status remains **NOT RUN**.

## 10. Scope boundary and next steps

This benchmark tests discrete-to-continuum mathematical constructions. It does not yet derive Einstein's field equations, quantum mechanics, physical time, or a theory of consciousness.

Recommended sequence:
1. Implement REL-01 with a Euclidean reference and explicit anisotropy controls.
2. Validate distance convergence and report scaling.
3. Add curved reference cases and curvature estimator validation.
4. Add spectral and energy convergence tests.
5. Only then specify propagation and causal/Lorentzian extensions.

**Current status:** PROPOSED / NOT RUN. No numerical results, physical conclusions, or PASS claims are asserted.

## M1–M8 research programme

The broader TLT relational-foundations programme is consolidated in [M1–M8 Research Specification](M1-M8-RESEARCH-SPECIFICATION.md).

The eight milestones are:

1. **M1 — Relational primitives:** typed elements, relations, attributes, admissible transformations and representation invariance.
2. **M2 — Metric emergence:** declared graph-distance constructions, metric proofs, scale ambiguity and directed/disconnected controls.
3. **M3 — Topology and continuity:** metric-induced topology, finite-space discreteness, continuum convergence and field regularity.
4. **M4 — Curvature:** declared discrete estimators, flat/spherical/negative-curvature controls, Gauss–Bonnet and refinement convergence.
5. **M5 — Dynamics and time:** state change, event ordering, operational clocks, reversibility, irreversibility and relativistic proper time.
6. **M6 — Physical correspondence:** recovery of established geometric, dynamical and causal structures without circular assumptions.
7. **M7 — Physical laws:** relational actions, symmetries, conservation quantities and independently testable predictions.
8. **M8 — Quantum structure:** Hilbert spaces, complex amplitudes, interference, entanglement, Bell correlations, Born probabilities and measurement.

**Programme status:** PROPOSED / NOT RUN. The milestone descriptions are research specifications, not evidence of implementation, execution, independent verification or physical validation. The existing REL-01 through REL-07 protocol remains the detailed discrete-to-continuum benchmark scope; M1–M8 broadens the research register and does not change the status of its tests.
