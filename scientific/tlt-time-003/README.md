# TLT-TIME-003A — Harmonic oscillator reference

**Implementation status:** source added; local reference calculations recorded; target-environment execution and independent reproduction pending.  
**Scientific status:** conventional classical-mechanics reference, not a TLT prediction.

## Run

Requires Python 3.10+ and the standard library only.

```bash
python scientific/tlt-time-003/oscillator_reference.py
```

The program emits JSON containing:
- initial and final oscillator energy;
- relative energy error;
- numerical versus analytic final state;
- momentum-reversal and return-to-initial-position errors;
- configuration and interpretation boundary.

## Numerical method

The implementation uses velocity-Verlet integration for

```
dx/dt = p/m
dp/dt = -m omega^2 x
```

with positive mass, angular frequency, and step size. The analytic solution is evaluated independently for the same elapsed time.

The reversal check evolves forward, reverses momentum, and evolves forward again. For the time-reversal-invariant oscillator, it should return to the initial position and the negative of the initial momentum, up to numerical error.

## Important limits

- This is a deterministic reference implementation, not a completed benchmark campaign.
- Default tolerances are deliberately not encoded as PASS/FAIL thresholds. They must be preregistered for a declared platform, precision, step size, and run configuration.
- Energy error and trajectory return error are numerical diagnostics, not thermodynamic entropy measurements.
- This test does not derive a TLT clock, a TLT action, or a new conserved generator.
- No numerical result should be promoted to a scientific claim without preserving the emitted JSON, source commit, runtime version, and independent reproduction.

## Local reference calculation (2026-12-16)

A local calculation of the same velocity-Verlet equations was performed over a fixed elapsed interval of 100 model-time units. The step sizes were 0.04, 0.02, 0.01, and 0.005. Halving the step reduced position error by approximately a factor of four, consistent with second-order convergence. Relative energy error also decreased by approximately a factor of four. Time-reversal return errors were at floating-point roundoff scale for this symmetric integrator.

The numerical record is [`results/TLT-TIME-003A-local-reference-2026-12-16.json`](../../results/TLT-TIME-003A-local-reference-2026-12-16.json). This was a local reference calculation, not a GitHub Actions/CI run or independent reproduction. Formal acceptance remains **INCONCLUSIVE** until tolerances are preregistered and the committed script is executed in the target environment.

## Next stages

1. Execute the committed source in the target environment and preserve its raw output.
2. Add the mixing/coarse-graining reference.
3. Add the quantum subsystem and relational-clock reference.
4. Arrange independent reproduction.
