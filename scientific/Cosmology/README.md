# Cosmology benchmark track

**Track:** BENCH-COSMO-001  
**Status:** PLANNED

## Objective

Evaluate symbolic models against documented cosmological observations and established reference equations. The benchmark must distinguish interpolation, out-of-sample prediction, parameter estimation, and physical interpretation.

## Required specification

For each task, record:

- dataset and release, source, licence, checksum, and acquisition date;
- observable, units, covariance information, calibration and systematic uncertainties;
- redshift/range and sample selection;
- likelihood or loss function and its assumptions;
- baseline cosmological model and exact implementation;
- candidate model family and parameter constraints;
- fixed train/validation/test partitions or a justified cross-validation design;
- complexity penalty and computational budget;
- treatment of nuisance parameters and correlated errors.

## Metrics

Use metrics appropriate to the dataset and likelihood. Where meaningful, report held-out likelihood or chi-square with degrees of freedom, residual diagnostics, predictive error, parameter uncertainty, model complexity, and runtime. Do not compare raw scores from incompatible likelihoods or datasets.

## Scientific boundary

A lower training error does not establish a better cosmological model. A credible comparison must account for uncertainty, systematics, model flexibility, complexity, and out-of-sample performance. A fitted expression is not automatically a physical law.
