# CP3 symbolic-regression benchmark

**Track:** BENCH-SR-001  
**Status:** PLANNED

## Intended source material

- CP3-Origins cp3-bench: https://github.com/CP3-Origins/cp3-bench
- Things-to-bench: https://github.com/CP3-Origins/Things-to-bench

These upstream resources must be inspected and pinned to exact commit identifiers before a reproduction is declared.

## Objective

Run candidate symbolic-regression methods and established baselines on identical benchmark tasks, with identical permitted inputs and fixed data partitions. Record both predictive quality and whether the intended symbolic expression is recovered.

## Minimum protocol

- Pin upstream repository commit(s), dataset files, and licences.
- Document each task's generating/reference equation, input variables, target, units, noise model, and sample count where known.
- Freeze train/validation/test splits and random seeds.
- Run the published baseline implementation where available.
- Run the candidate method with disclosed hyperparameters and compute budget.
- Report test RMSE and MAE, equation-recovery status, expression complexity, runtime, memory, and run failures.
- Repeat stochastic methods across predeclared seeds and report dispersion/uncertainty.

## Fairness rule

The phrase “same data in, number out” is insufficient by itself. A fair comparison also requires the same target definition, preprocessing, split, information access, scoring implementation, and comparable resource constraints. Any deviation must be disclosed.

## Acceptance

Acceptance thresholds must be specified before candidate results are inspected. A candidate that does not beat the reference baseline must still be reported honestly; no post-hoc threshold changes or selective task reporting.
