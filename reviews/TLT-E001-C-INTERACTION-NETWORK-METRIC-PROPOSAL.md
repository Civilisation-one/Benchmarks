# TLT-E001-C — Interaction-Network Metric Proposal

**Status:** PROPOSED / NOT RUN  
**Parent review:** TLT-BENCHMARK-REVIEW-001  
**Benchmark track:** TLT-E001  
**Purpose:** Replace the failed claim that scalar consensus distances demonstrate non-degenerate geometry.

## 1. Research question

Can a dynamical relational system induce a stable, non-degenerate metric on its nodes from interaction data, without assigning the nodes coordinates in a pre-existing Euclidean space?

This is deliberately narrower than “does physical space emerge?” A positive result would establish only that the specified interaction network induces a robust metric under the stated construction. It would not establish spacetime, physical dimensionality, Lorentzian signature, general relativity, quantum gravity, or a new physical law.

## 2. State dynamics

Use three labelled nodes with scalar states:

\[
x_i(n)\in\mathbb R,\qquad i\in\{1,2,3\}.
\]

Retain the standard consensus update as the baseline:

\[
x_i(n+1)=x_i(n)+\alpha\sum_{j\ne i}(x_j(n)-x_i(n)).
\]

For equal complete-graph coupling, the mean is conserved and consensus is asymptotically stable for:

\[
0<\alpha<\frac{2}{3}.
\]

This is a standard control system, not a novel TLT equation.

## 3. Relational conductance rule

Define an undirected conductance for each pair using only the two node states:

\[
c_{ij}(n)=c_0\exp[-\beta(x_i(n)-x_j(n))^2],
\qquad c_0>0,\quad\beta>0.
\]

Here \(c_0\) has conductance units and \(\beta\) has units inverse to \(x^2\). The conductances are positive for finite state values. The three-node network is therefore connected for finite states.

This is a proposed modelling choice, not a derived canonical TLT law. Its parameters and functional form must be fixed before candidate results are inspected. If the states are dimensionless, \(\beta\) is dimensionless.

## 4. Metric construction

Construct the weighted graph Laplacian \(L(n)\):

\[
L_{ii}(n)=\sum_{j\ne i}c_{ij}(n),\qquad
L_{ij}(n)=-c_{ij}(n)\quad(i\ne j).
\]

Let \(L^+(n)\) be its Moore–Penrose pseudoinverse. Define effective resistance:

\[
R_{ij}(n)=(e_i-e_j)^T L^+(n)(e_i-e_j),
\]

and use its square root as the relational distance:

\[
d_{ij}(n)=\sqrt{R_{ij}(n)}.
\]

For a connected weighted undirected graph, this square-root resistance is a Euclidean metric on the node set: it is symmetric, non-negative, zero only when the node labels coincide, and satisfies the triangle inequality. It is not a claim that the nodes occupy a Euclidean physical space; it is a metric representation induced by the graph's electrical-network structure.

For the three-node complete graph at consensus, all conductances equal \(c_0\). The effective resistance between any two nodes is:

\[
R_{ij}=\frac{2}{3c_0},
\qquad
d_{ij}=\sqrt{\frac{2}{3c_0}}>0.
\]

Thus the consensus limit is non-degenerate under this construction, unlike the original proposal \(d_{ij}=|x_i-x_j|\), which collapses to zero.

## 5. What this model does and does not establish

**Potentially testable:**
- whether the state-to-conductance mapping is numerically stable;
- whether the induced metric remains finite and non-degenerate over the declared initial-condition and parameter ranges;
- whether metric changes track state perturbations reproducibly;
- whether the dynamics converge to a stable relational metric;
- whether results differ from fixed-weight and shuffled-state controls.

**Not established by this model:**
- that the metric is uniquely implied by TLT;
- that effective resistance is the physically correct distance;
- that graph nodes represent spacetime events;
- that physical space or time is emergent;
- that the construction predicts any measured physical constant or observable.

The metric construction is chosen by the experimenter. Therefore a positive result demonstrates a property of this specified network model, not the independent derivation of geometry from first principles.

## 6. Experimental protocol

### 6.1 Freeze before running

Record:
- source commit and implementation hash;
- language/runtime and dependency lockfile;
- state initialisation distribution and exact seeds;
- \(\alpha,\beta,c_0\), iteration limit and stopping tolerance;
- numerical precision and pseudoinverse tolerance;
- metric validation implementation;
- all exclusions and failure handling.

Use a preregistered grid of initial states and parameters. Include cases with equal initial states, two equal states, all distinct states, large state separations, and near-underflow conductances. Numerical clipping or regularisation must be disclosed and fixed in advance.

### 6.2 Required controls

1. **Original scalar-distance control:** \(d_{ij}=|x_i-x_j|\). Expected to collapse under stable consensus; this confirms the known failure mode.
2. **Fixed-conductance control:** \(c_{ij}=c_0\). Produces a constant equilateral metric and tests whether observed variation is actually due to state-dependent relations.
3. **Shuffled-state control:** permute state-to-node assignments while preserving the state multiset. Tests label dependence and implementation bias.
4. **Perturbation control:** perturb one node state after convergence, recompute conductances and distances, then test recovery after the original dynamics resume.
5. **Graph-structure control:** if extending beyond three nodes, compare connected, weakly connected and disconnected topologies. Disconnected cases must be reported as undefined/infinite resistance, not silently regularised into finite distances.

### 6.3 Acceptance checks

For every recorded time step:
- conductances are finite and strictly positive;
- Laplacian is symmetric and positive semidefinite within declared tolerance;
- the graph is connected;
- all pairwise distances are finite and strictly positive for distinct labels;
- symmetry and triangle inequalities hold within declared numerical tolerance;
- no unreported regularisation changes the metric;
- repeated runs with identical seeds and environment reproduce outputs.

Report minimum and maximum conductance, Laplacian eigenvalues, condition number, all pairwise distances, metric residuals, convergence time, and perturbation recovery error.

### 6.4 Outcome labels

- **PASS:** all preregistered numerical and metric checks pass across the declared test domain, with reproducible perturbation response.
- **FAIL:** a preregistered property is violated, such as a zero distance between distinct connected nodes beyond tolerance, non-finite output, failed reproducibility, or failure of the stated stability criterion.
- **INCONCLUSIVE:** incomplete coverage, unresolved numerical conditioning, missing artefacts, or results sensitive to undeclared choices.

A PASS applies only to this model and protocol. It is not physical validation of TLT.

## 7. Extension beyond three nodes

Three nodes are enough to expose the original collapse issue and validate the implementation, but not enough to establish robust scaling behaviour. A later extension should use preregistered node counts and graph families, with held-out topologies and perturbation patterns. Do not change the metric definition after seeing the results.

For any disconnected graph, effective resistance between components is infinite/undefined. The primary protocol must report this honestly. If a regularised alternative is explored, register it as a separate model, not as a silent repair.

## 8. Falsifiable TLT-specific claim still required

This proposal currently defines a network model, not a unique consequence of Thin Line Theory. Before calling it a TLT test, the theory must state why this conductance law and this metric construction follow from its primitives rather than being optional modelling choices.

A valid TLT-specific prediction must differ from at least one reasonable non-TLT control and be fixed before the benchmark run. If TLT permits arbitrary choices of conductance function or metric map after results are known, the experiment cannot discriminate TLT from ordinary graph modelling.

## 9. Current verdict

**E001-C: PROPOSED / NOT RUN.**

It repairs the mathematical degeneracy of the chosen relational metric by using square-root effective resistance on a connected positive-conductance graph. It does not yet repair the deeper evidential gap: the metric map is selected, not derived from TLT. The next work is to formalise the TLT derivation or explicitly reclassify E001-C as a generic relational-network control experiment.
