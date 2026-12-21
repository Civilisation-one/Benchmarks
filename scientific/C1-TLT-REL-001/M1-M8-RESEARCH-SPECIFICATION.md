# C1-TLT-REL-001 — M1–M8 Research Specification

**Version:** 0.1  
**Status:** PROPOSED / NOT RUN  
**Track:** Relational foundations, discrete-to-continuum structure, dynamics and quantum correspondence  
**Owner:** Civilisation.One Benchmarks

## 1. Purpose and epistemic boundary

This document consolidates the first eight milestones of the Thin Line Theory (TLT) relational-foundations programme into a staged research specification.

**Primary question:** Can specified relational structures, under explicit transformations and scaling limits, recover mathematical structures used in physical theories and ultimately produce independently testable physical predictions?

Proposed research chain:

\[
\mathcal R\rightarrow d\rightarrow\mathcal T\rightarrow\mathcal K
\rightarrow\mathcal D\rightarrow\mathcal P\rightarrow\mathcal Q\rightarrow\mathcal O
\]

Here \(\mathcal R\) is relational structure, \(d\) a candidate metric, \(\mathcal T\) topology, \(\mathcal K\) curvature, \(\mathcal D\) dynamics and temporal structure, \(\mathcal P\) candidate physical laws, \(\mathcal Q\) quantum structure, and \(\mathcal O\) observable predictions.

This sequence is a research architecture, not a proven derivation. Every transition requires explicit assumptions and tests. A mathematical object being definable does not establish that it describes nature.

### Competing hypotheses

- **H1 — Fundamental continuum:** continuous spacetime or geometry is primitive; relational/discrete models approximate it.
- **H2 — Relational emergence:** a specified family of relational structures recovers continuum geometry and dynamics under controlled limits.
- **H3 — Hybrid:** some structures are primitive and others emerge.
- **H0 — No demonstrated emergence:** the tested construction fails its predeclared criteria or remains underdetermined.

A pass supports only the construction and regime tested. It does not establish that all reality is relational, that TLT is a theory of everything, or that a mathematical model describes nature.

### Evidence labels

- **ESTABLISHED MATHEMATICS:** theorem or result valid under stated assumptions.
- **ESTABLISHED PHYSICS:** experimentally supported physical framework or prediction.
- **MODEL CONSTRUCTION:** defined mathematical example, not a claim about nature.
- **TLT HYPOTHESIS:** proposed physical interpretation or emergence claim.
- **NOT TESTED:** no reproducible execution artefacts exist.
- **PASS / FAIL / INCONCLUSIVE:** outcome assigned only against pre-registered criteria.

## 2. M1 — Relational primitives and admissible transformations

**Objective:** Define the primitive relational object without assuming metric, coordinates, topology, curvature, physical time or dimensionality.

Let:

\[
\mathcal R=(V,\mathscr R,\tau,\alpha)
\]

where \(V\) is a set of elements, \(\mathscr R\) a collection of relations, \(\tau\) a type assignment, and \(\alpha\) optional typed relation attributes. A relation of arity \(k_a\) is \(R_a\subseteq V^{k_a}\).

The initial executable profile should use finite systems with binary relations:

\[
\mathcal R_N=(V_N,E_N,\tau_N,\alpha_N).
\]

Directed and undirected relations must be represented distinctly. Attribute types, units, missing-value rules, self-relations and duplicate handling must be declared.

**Axioms**
- M1-A1 Identity: elements have stable identities within a representation.
- M1-A2 Arity: every relation has declared arity and valid endpoints.
- M1-A3 Type consistency: relations and attributes satisfy declared constraints.
- M1-A4 No primitive geometry: no metric, coordinates, angle, curvature or dimension is assumed.
- M1-A5 No primitive time: no physical time coordinate is assumed.
- M1-A6 Attribute transparency: every attribute has declared type and interpretation.
- M1-A7 Representation invariance: admissible relabelling does not change structural claims.

Separate representation-preserving transformations (e.g. vertex relabelling) from structure-changing transformations (e.g. relation addition, deletion, reconnection or attribute modification). Every claimed invariant must state which transformations preserve it.

**Tests:** M1-01 schema/arity; M1-02 endpoint validity; M1-03 directed/undirected semantics; M1-04 type/attribute validation; M1-05 relabelling invariance; M1-06 serialization round-trip; M1-07 duplicate/self-relation policy; M1-08 mutation detection.

**Acceptance:** complete schema, deterministic canonical representation, explicit transformation semantics and independent tests. A data structure alone does not establish physical ontology.

## 3. M2 — Metric emergence from relations

**Objective:** Construct candidate distances from relational structure without assuming physical coordinates.

For a finite connected undirected graph with positive edge lengths \(\ell_e>0\), define:

\[
d_G(x,y)=\inf_{\gamma:x\to y}\sum_{e\in\gamma}\ell_e.
\]

This shortest-path construction is a metric under the stated assumptions. Disconnected components require extended-distance or component-wise treatment.

For an unweighted connected graph, unit edge lengths give hop distance. A four-neighbour square lattice produces Manhattan distance, not Euclidean distance; this is a required negative control.

**Required distinctions**
- Edge strength/conductance \(W_{ij}\) is not automatically edge length \(\ell_{ij}\).
- Directed shortest-path distance can be asymmetric and is not automatically a metric.
- Effective resistance is a different network metric based on global connectivity.
- A graph metric is not automatically physical spatial distance.

A candidate construction must declare \(d=F(\mathcal R;\theta)\), including parameters, units, assumptions, uniqueness or non-uniqueness, and identifiability. Multiplying a metric by a positive constant produces another metric, so scale is not determined without further structure.

**Tests:** M2-01 connected unweighted graph; M2-02 positive weighted graph; M2-03 directed asymmetry; M2-04 disconnected components; M2-05 graph-isomorphism invariance; M2-06 alternate-path consistency; M2-07 effective-resistance comparison; M2-08 scale/non-uniqueness; M2-09 perturbation sensitivity; M2-10 independent implementation.

**Acceptance:** prove metric properties for the declared construction and recover analytical controls. Physical-distance interpretation remains a separate hypothesis.

## 4. M3 — Topology and continuity

**Objective:** Determine what topology follows from a relational metric and what additional limit assumptions are required for a continuum.

A metric induces open balls:

\[
B_\epsilon(x)=\{y:d(x,y)<\epsilon\}
\]

and a metric topology. This is established mathematics. Every finite metric space is discrete, so a finite graph is not itself a continuum.

A continuum claim requires a sequence \(X_n=(V_n,d_n)\), with a declared convergence notion. For compact metric spaces, Gromov–Hausdorff convergence is a candidate. For measured spaces or fields, specify the corresponding measured or variational convergence notion and its assumptions.

An interval-grid example is:

\[
V_n=\{k/n:k=0,\ldots,n\},\qquad d_n(i,j)=|i-j|/n.
\]

This converges to the unit interval under an appropriate correspondence. It is an existence example, not evidence that arbitrary relational structures produce a continuum.

For fields \(f_n:V_n\to\mathbb R\), define interpolation/reconstruction and regularity conditions. A uniform Lipschitz bound,

\[
|f_n(x)-f_n(y)|\le Ld_n(x,y),
\]

is one useful control. The alternating field \(f_n(k)=(-1)^k\) on a grid with spacing \(1/n\) is a negative control because neighbouring field differences remain 2 as distances shrink.

Higher-order topology may be investigated using a declared simplicial-complex construction and homology \(H_k\). A clique complex is one option, not uniquely implied by a graph.

**Tests:** M3-01 metric-topology axioms; M3-02 finite-space discreteness; M3-03 interval-grid convergence; M3-04 field reconstruction/convergence; M3-05 oscillatory negative control; M3-06 higher-order topology/stability.

**Acceptance:** specify convergence, correspondence, coverage, reconstruction and regularity. A smooth visual embedding is not proof of mathematical continuity.

## 5. M4 — Curvature emergence

**Objective:** Test whether a declared discrete relational geometry supports curvature estimators that recover known continuum curvature under refinement.

For a smooth metric \(g_{\mu\nu}\), the Levi-Civita connection and Riemann tensor are:

\[
\Gamma^\rho_{\mu\nu}
=\frac12g^{\rho\sigma}
(\partial_\mu g_{\nu\sigma}+\partial_\nu g_{\mu\sigma}-\partial_\sigma g_{\mu\nu}),
\]

\[
R^\rho{}_{\sigma\mu\nu}
=\partial_\mu\Gamma^\rho_{\nu\sigma}
-\partial_\nu\Gamma^\rho_{\mu\sigma}
+\Gamma^\rho_{\mu\lambda}\Gamma^\lambda_{\nu\sigma}
-\Gamma^\rho_{\nu\lambda}\Gamma^\lambda_{\mu\sigma}.
\]

Discrete curvature is not uniquely defined on an arbitrary graph. Every estimator must be named with its measure, normalisation and domain of validity.

Candidate approaches:

1. **Regge/angle deficit** on a triangulated piecewise-flat 2D surface:
   \[
   \delta_v=2\pi-\sum_{t\ni v}\theta_{v,t}.
   \]
   The deficit represents integrated Gaussian curvature at a vertex under the Regge construction. A local density estimate requires a declared dual-area convention.
2. **Ollivier–Ricci curvature:**
   \[
   \kappa(x,y)=1-\frac{W_1(m_x,m_y)}{d(x,y)}
   \]
   with probability measures \(m_x,m_y\) fixed in advance.
3. **Forman–Ricci curvature:** declare the weighted or unweighted convention; do not treat it as interchangeable with Gaussian or Riemannian Ricci curvature.

For a closed triangulated surface, the Gauss–Bonnet control is:

\[
\sum_v\delta_v=2\pi\chi.
\]

Reference geometries include flat \(K=0\), sphere \(K=+1/r^2\), and hyperbolic geometry \(K=-1/r^2\). Boundary corrections must be specified.

**Tests:** M4-01 flat reference; M4-02 sphere; M4-03 negative curvature; M4-04 Gauss–Bonnet; M4-05 controlled relational perturbations; M4-06 estimator comparison and refinement convergence.

Report \(L_1\), \(L_\infty\), bias, variance and measured convergence order. Do not infer convergence from one resolution.

**Acceptance:** recover analytical controls and demonstrate estimator convergence under declared mesh regularity/refinement. This does not establish physical spacetime curvature as relationally emergent.

## 6. M5 — Dynamics, event order and time

**Objective:** Separate state change, event ordering, duration, clock time and physical time.

Let \(\mathcal R_\lambda\) denote a family of relational states. Initially \(\lambda\) is a mathematical evolution parameter, not physical time. A discrete process can be written \(\mathcal R_0\to\mathcal R_1\to\cdots\).

An event-precedence relation \(e_i\prec e_j\) may define a strict partial order if irreflexive and transitive. Physical causal order need not be total: spacelike-separated events in relativity are not causally ordered.

An operational clock is a physical system with a calibrated observable \(T_C\). Its reading difference defines duration within its valid regime:

\[
\Delta T_C=T_C(\mathcal R_2)-T_C(\mathcal R_1).
\]

Structural difference is not duration. An ordering is not a clock.

**Reversible and irreversible controls**

A harmonic oscillator, \(\ddot q+\omega^2q=0\), is a reversible control under the appropriate time-reversal transformation.

For fixed undirected graph Laplacian \(L\), graph diffusion,

\[
\dot{\boldsymbol\psi}=-L\boldsymbol\psi,
\]

has the monotonic functional:

\[
E=\frac12\boldsymbol\psi^TL\boldsymbol\psi,\qquad
\dot E=-\boldsymbol\psi^TL^2\boldsymbol\psi\le0.
\]

This demonstrates dissipation in the specified model; it does not derive the universal thermodynamic arrow. The thermodynamic arrow also involves statistical mechanics, coarse-graining and a low-entropy past boundary condition.

**Relational clocks**

A quantum relational-clock construction may use a clock subsystem \(C\) and system \(S\):

\[
|\psi_S(t)\rangle\propto {}_C\langle t|\Psi\rangle_{CS}.
\]

This is related to Page–Wootters-type approaches under specific assumptions. It is not proof that all physical time emerges this way.

**Relativistic correspondence**

For timelike motion:

\[
d\tau=\frac1c\sqrt{-g_{\mu\nu}dx^\mu dx^\nu}
\]

using signature \((-+++)\). A physical-time theory must eventually recover proper-time and causal predictions. A directed graph is not automatically a relativistic causal structure.

**Tests:** M5-01 structural change modulo relabelling; M5-02 partial-order consistency/cycle rejection; M5-03 multiple-clock calibration and drift; M5-04 reversible oscillator; M5-05 dissipative graph diffusion; M5-06 conditional quantum-clock evolution; M5-07 clock substitution; M5-08 proper-time and causal correspondence.

**Acceptance:** distinguish parameter, ordering, duration and physical time; demonstrate controls; recover relativistic predictions in a specified limit.

## 7. M6 — Physical correspondence gate

**Objective:** Establish whether M1–M5 constructions reproduce established physical structures without circularly inserting the desired answers.

M6 is a correspondence and recovery gate, not permission to claim a unified theory.

Required targets:
- Recover suitable Riemannian or Lorentzian geometry under stated assumptions.
- Recover a declared classical field or dynamical equation in a controlled continuum limit.
- Recover relativistic causal structure and proper-time predictions where claimed.
- State the regime, scale, parameters and error bounds of every correspondence.
- Compare with an established baseline using identical inputs.

A recovered equation is a consistency result if it was assumed in the construction. It is a derivation only if it follows from independently stated primitives and assumptions.

**Tests:** M6-01 dimensional/signature consistency; M6-02 metric/causal recovery; M6-03 known field-equation limit; M6-04 symmetry/invariance; M6-05 numerical convergence; M6-06 comparison with established predictions.

**Acceptance:** documented derivations, explicit assumption ledger, quantitative recovery errors and independent review. No physical correspondence is asserted by this specification alone.

## 8. M7 — Actions, symmetries, conservation and predictions

**Objective:** Determine whether relational dynamics generate candidate physical laws, conservation quantities and discriminating observables.

For state \(X\) with dynamics \(\dot X=F(X)\), a candidate quantity \(Q(X)\) is conserved if:

\[
\frac{dQ}{d\lambda}=\nabla Q\cdot F(X)=0
\]

along every admissible trajectory.

For a weighted graph with field \(\phi_i\), one candidate relational action is:

\[
S_{\mathcal R}[\phi]=\int d\lambda
\left[
\frac12\sum_i m_i\dot\phi_i^2
-\frac12\sum_{(i,j)\in E}w_{ij}(\phi_i-\phi_j)^2
-\sum_iU_i(\phi_i)
\right].
\]

Its Euler–Lagrange equations are:

\[
M\ddot{\boldsymbol\phi}+L_w\boldsymbol\phi+\nabla U(\boldsymbol\phi)=0.
\]

For fixed couplings and a parameter-independent potential, the corresponding Hamiltonian is conserved along solutions. This is a model construction, not a derivation of physical energy conservation.

Noether's theorems connect continuous symmetries of an action to conserved currents or identities under their assumptions. Graph automorphisms are not automatically spacetime symmetries.

In general relativity, local covariant conservation is:

\[
\nabla_\mu T^{\mu\nu}=0.
\]

A global conserved energy generally requires additional spacetime structure, such as a suitable time-translation symmetry.

**Observable prediction standard**

For data vector \(d\), prediction \(\hat d(\theta)\), and covariance \(C\):

\[
\chi^2=(d-\hat d)^TC^{-1}(d-\hat d).
\]

Declare likelihood assumptions, parameter provenance, uncertainty, baselines, held-out data and model-selection penalties. A fitted parameter cannot later be described as an independent prediction.

**Tests:** M7-01 relational action/assumptions; M7-02 independent Euler–Lagrange derivation; M7-03 conservation under numerical integration; M7-04 symmetry/invariance; M7-05 continuum-limit recovery; M7-06 dimensional consistency; M7-07 established physical correspondence; M7-08 out-of-sample predictive discrimination.

**Acceptance:** at least one independently testable prediction that distinguishes the model from a competing theory, with pre-registered tolerances and reproducible evidence. No such TLT prediction is established by this document.

## 9. M8 — Quantum structure and measurement

**Objective:** Investigate whether Hilbert-space structure, complex amplitudes, superposition, entanglement, Born probabilities and quantum measurement can be reconstructed from relational principles.

Standard quantum mechanics represents pure states by unit vectors in a complex Hilbert space \(\mathcal H\). For alternatives with amplitudes \(a_1,a_2\), interference follows from:

\[
|a_1+a_2|^2
=|a_1|^2+|a_2|^2+2\operatorname{Re}(a_1^*a_2).
\]

The phase-sensitive cross term is essential.

For a bipartite system, \(\mathcal H_{AB}=\mathcal H_A\otimes\mathcal H_B\). A Bell state is:

\[
|\Phi^+\rangle=\frac{|00\rangle+|11\rangle}{\sqrt2}.
\]

Its global density matrix is pure, while either reduced state is maximally mixed: \(\rho_A=\rho_B=I/2\).

For CHSH correlations:

\[
S=E_{00}+E_{01}+E_{10}-E_{11}.
\]

Local hidden-variable models satisfying the theorem's assumptions obey \(|S|\le2\); quantum theory permits up to \(2\sqrt2\). Bell violations reject broad classes of local hidden-variable models under the relevant assumptions. They do not prove TLT or permit controllable faster-than-light signalling.

The Born rule for projectors \(P_i\) is:

\[
p_i=\operatorname{Tr}(\rho P_i).
\]

This is established quantum formalism. TLT must derive it or explicitly label it as an assumed input.

A system-apparatus interaction can create entanglement, and environmental decoherence can suppress accessible interference. Decoherence alone does not generally explain why one unique outcome is observed.

**Required distinctions:** complex amplitudes versus classical probabilities; superposition versus classical ignorance; entanglement versus generic correlation; Bell correlations versus controllable signalling; decoherence versus outcome selection; reproducing quantum formalism versus deriving it.

**Tests:** M8-01 amplitude normalisation/phase; M8-02 two-path interference; M8-03 Hilbert inner product/orthogonality; M8-04 Bell-state reduced density matrices; M8-05 CHSH violation/Tsirelson bound; M8-06 no-signalling marginals; M8-07 Born probabilities; M8-08 decoherence control; M8-09 unitary Schrödinger/von Neumann evolution; M8-10 relational-clock conditional evolution; M8-11 representation invariance; M8-12 independent reconstruction.

For every density matrix require Hermiticity, unit trace and positive semidefiniteness. For every unitary require \(U^\dagger U=I\). Fix conventions and numerical tolerances before execution.

**Acceptance:** recover specified quantum controls and demonstrate a non-circular reconstruction of any structure claimed to emerge. Quantum mechanics itself is established; its derivation from TLT is unproven.

## 10. Cross-milestone dependency and gate policy

| Milestone | Main output | Required prior gate |
|---|---|---|
| M1 | Typed relational primitives | None |
| M2 | Declared relational metric | M1 |
| M3 | Induced topology and continuum-limit protocol | M2 |
| M4 | Discrete curvature estimators | M2–M3 |
| M5 | Relational transitions, order and clock models | M1; geometric correspondence where used |
| M6 | Recovery of established physical structures | M1–M5 |
| M7 | Actions, symmetries, conservation and predictions | M1–M6 |
| M8 | Quantum reconstruction and measurement tests | M1–M7 |

Dependencies are logical gates, not a claim that every possible research route must be strictly linear. Any skipped dependency must be justified.

## 11. Global test and evidence policy

Before execution, freeze:
- repository commit SHA and source files;
- model version, configuration and parameter values;
- datasets, licences, preprocessing and splits;
- random seeds and repetition counts;
- numerical methods, precision and dependency versions;
- reference solution and competing baselines;
- metrics, units, uncertainty and tolerances;
- exclusions, failure handling and stopping rules.

Every run must preserve:
- immutable run ID and timestamp;
- source commit and environment metadata;
- input data or cryptographic data identifiers;
- raw outputs and derived metrics;
- scripts and configurations;
- plots generated from recorded data;
- numerical stability and convergence analysis;
- deviations from protocol;
- independent review record.

Decision rules:
- **PASS:** every required criterion for that test is met within pre-registered tolerances and artefacts are reproducible.
- **FAIL:** a required criterion is violated or a known analytical control is not recovered.
- **INCONCLUSIVE:** missing artefacts, inadequate resolution, instability or underdetermined assumptions prevent a decision.

Do not combine unrelated metrics into one score without predeclared scientific justification. Do not infer physical truth from mathematical consistency, code execution, a good fit or a successful benchmark control.

## 12. Current status and implementation order

**Current status for M1–M8: SPECIFIED AT RESEARCH-PROTOCOL LEVEL / IMPLEMENTATION NOT VERIFIED / NO MILESTONE PASS CLAIMED.**

The parent protocol in this directory remains the discrete-to-continuum benchmark protocol. This document consolidates the broader programme; it does not retroactively execute or validate that protocol.

Recommended implementation order:
1. M1 schema, canonical representation and relabelling tests.
2. M2 shortest-path metric and Manhattan-versus-Euclidean negative control.
3. M3 interval-grid convergence and oscillatory-field negative control.
4. M4 flat and curved Regge controls with Gauss–Bonnet.
5. M5 reversible oscillator versus dissipative graph diffusion.
6. M6 a narrowly scoped recovery test against one established physical model.
7. M7 graph-field action, independent symbolic derivation and conservation benchmark.
8. M8 two-qubit product/Bell states, interference, reduced states, CHSH and no-signalling.

Do not begin with a grand unified simulation. First establish small, exact, independently reproducible controls.

## 13. Scope exclusions

This specification does not claim to derive Einstein's field equations, the Standard Model, quantum gravity, the Born rule, the thermodynamic arrow from first principles, physical spacetime or time universally, or consciousness. These remain future research targets only after the relevant mathematical and empirical gates are passed.

## 14. Change control

Changes to definitions, assumptions, datasets, estimators, tolerances or acceptance criteria after seeing results must be versioned and justified. Preserve prior protocols and run records. A post-hoc change creates a new protocol version; it must not overwrite the historical meaning of a result.
