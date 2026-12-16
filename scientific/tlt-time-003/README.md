# TLT-TIME-003A — Harmonic oscillator reference

**Implementation status:** source added; execution and independent reproduction pending.  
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

## Next stages

1. Execute and preserve a baseline run.
2. Add convergence checks across multiple time steps.
3. Add the mixing/coarse-graining reference.
4. Add the quantum subsystem and relational-clock reference.
