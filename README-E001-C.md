# E001-C — Working model (three-node prototype)

**Status:** implemented and executed as a local numerical demonstration.  
**Scientific status:** model-level numerical pass; no evidence yet for physical spacetime emergence or for a derivation from canonical Thin Line Theory.

## Run

Requires Python 3.10+ and NumPy.

```bash
python -m pip install numpy
python src/e001c_model.py --output results/E001-C-run-001.json
python -m unittest discover -s tests -v
```

## Equations

Three scalar node states evolve on the complete graph:

```
x_i(n+1) = x_i(n) + alpha * sum_{j != i}(x_j(n) - x_i(n))
```

For three nodes, consensus is stable for (0 < alpha < 2/3).

The state-dependent edge conductance is:

```
c_ij = c0 * exp(-beta * (x_i - x_j)^2)
```

Construct the weighted Laplacian (L), its Moore-Penrose pseudoinverse (L^+), and effective resistance:

```
R_ij = (e_i - e_j)^T L^+ (e_i - e_j)
d_ij = sqrt(R_ij)
```

For a connected weighted graph, square-root effective resistance is a metric. At consensus in K3, every edge conductance is (c0), so (R_{ij}=2/(3c0)) and (d_{ij}=sqrt(2/(3c0))), which remains positive.

## First run

Parameters: alpha=0.2, beta=0.7, c0=1, initial state=(-1, 0.25, 1.5), tolerance=1e-12, perturbation=0.8.

- Consensus reached numerically in 31 iterations.
- Consensus state approximately (0.25, 0.25, 0.25).
- Consensus metric distances: approximately (0.8164965809, 0.8164965809, 0.8164965809).
- Initial metric distances: approximately (1.6973788951, 2.3565829871, 1.6973788951).
- Perturbation changed the metric; the dynamics returned to consensus in 30 iterations.
- All eight numerical acceptance checks passed.
- Three unit tests passed.

See [the machine-readable run record](../results/E001-C-run-001.json).

## Interpretation and limitations

This is a deliberately small implementation test. It shows that the selected conductance rule and effective-resistance construction produce a non-degenerate graph metric for this connected three-node example, and that the metric responds to a state perturbation and returns when consensus is restored.

It does **not** show that physical space or spacetime emerges, that this metric is the metric of nature, or that the conductance law follows from TLT. The rule (c_{ij}=c0 exp[-beta(x_i-x_j)^2]) and the metric choice are modelling assumptions. The fixed-conductance control also shows that a non-degenerate metric exists without state dynamics; the distinctive claim to test is the state-dependent mapping, not mere metric existence.

## Next falsifiable stage

1. Sweep preregistered beta, alpha and initial conditions.
2. Extend to larger node counts and multiple graph families.
3. Test held-out topologies and disconnected-graph failure handling.
4. Compare state-dependent conductance against fixed, shuffled and alternative kernels.
5. Require a derivation from TLT primitives before treating E001-C as a TLT-specific prediction.
6. Only after these checks, define observables and compare against physical datasets.

A numerical PASS is not a physical-theory PASS.
