# TLT-TIME-003 — Relational time and thermodynamic-arrow references

This directory contains conventional reference models for separating reversible microscopic dynamics, coarse-grained observables, and relational-clock questions. These are benchmark infrastructure, not validated TLT predictions.

## TLT-TIME-003A — Harmonic oscillator

**Implementation status:** source added; local reference calculations recorded; target-environment execution and independent reproduction pending.  
**Scientific status:** conventional classical-mechanics reference, not a TLT prediction.

Run:

```bash
python scientific/tlt-time-003/oscillator_reference.py
```

The program emits JSON containing oscillator energy, analytic-versus-numerical state error, momentum-reversal and return errors, and a convergence sweep.

The implementation uses velocity-Verlet integration for

```
dx/dt = p/m
dp/dt = -m omega^2 x
```

A local calculation over 100 model-time units used step sizes 0.04, 0.02, 0.01, and 0.005. Halving the step reduced position error by approximately four, consistent with second-order convergence. Relative energy error also decreased by approximately four. Time-reversal return errors were at floating-point roundoff scale.

Record: [TLT-TIME-003A local result](../../results/TLT-TIME-003A-local-reference-2026-12-16.json).

## TLT-TIME-003B — Particle mixing and spatial coarse-graining

**Implementation status:** source added; local reference result recorded; target-environment execution and independent reproduction pending.  
**Scientific status:** conventional free-streaming Hamiltonian reference, not an interacting-gas model or a TLT prediction.

Run:

```bash
python scientific/tlt-time-003/mixing_reference.py
```

The model places 50,000 equal-weight particles in the left quarter of a unit-periodic ring, assigns velocities uniformly on [-0.5, 0.5), and evolves by the reversible map

```
x_n = (x_0 + n v) mod 1
```

A fixed 32-bin spatial partition measures the marginal Shannon entropy

```
H_x = -sum_i p_i ln(p_i)
```

The local reference calculation gives:

| Steps | Spatial coarse entropy (nats) | Occupied bins |
|---:|---:|---:|
| 0 | 2.079424 | 8 |
| 1 | 3.465348 | 32 |
| 2 | 3.465565 | 32 |
| 4 | 3.465321 | 32 |
| 8 | 3.465464 | 32 |
| 16 | 3.465397 | 32 |
| 32 | 3.465339 | 32 |

The spatial marginal entropy rises sharply as the initially confined ensemble spreads across the ring, then fluctuates near the finite-partition maximum. It is not strictly monotonic at every observation and must not be presented as a universal entropy law.

After 32 forward steps, reversing every velocity and evolving for 32 further steps recovered the original positions with maximum periodic error approximately 2.66e-15. The underlying map is bijective. The continuum Hamiltonian counterpart preserves fine-grained phase-space density under Liouville evolution.

Important distinction: the reported spatial entropy is a coarse-grained marginal, not the full phase-space entropy. The discrete particle-label entropy ln(N) is bookkeeping for the sampled ensemble and is not continuum Gibbs entropy. Coarse-graining limits what the observer resolves; it does not physically erase the microscopic correlations.

Record: [TLT-TIME-003B local result](../../results/TLT-TIME-003B-local-reference-2026-12-16.json).

## Acceptance and limitations

- Both local records are **INCONCLUSIVE** for formal benchmark acceptance.
- No acceptance thresholds have yet been preregistered.
- Local calculations are not GitHub Actions/CI runs and are not independent reproductions.
- The models demonstrate conventional numerical/reference behaviour only. They do not derive a TLT clock, action, generator, or novel physical prediction.
- A coarse-grained entropy increase is dependent on the selected observable, partition, initial ensemble, and observation window.
- Preserve source commit, runtime, configuration, raw output, and independent reproduction before promoting status.

## Next stages

1. Execute both committed scripts in the target environment and preserve raw outputs.
2. Add TLT-TIME-003C: quantum subsystem, global/reduced entropy, mutual information, and relational clock.
3. Add clock operational tests and a separately derived Noether-generator test.
4. Arrange independent reproduction and preregister acceptance tolerances.
