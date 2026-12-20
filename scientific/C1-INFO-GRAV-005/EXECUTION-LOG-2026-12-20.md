# C1-INFO-GRAV-005 — Case A execution log

**Record date:** 2026-12-20  
**Evidence provenance:** researcher-reported results supplied in the research conversation  
**Independent reproduction:** not performed as part of this repository update

## 1. A1 — smooth heat-kernel coefficients

For \(\xi=1/6\), the reported analytical result is

\[
a_0=1,\qquad a_1=0,
\]

\[
a_2=\frac1{180}
\left(R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}
-R_{\mu\nu}R^{\mu\nu}\right)
\]

up to total derivatives.

**Status:** CONFIRMED ANALYTICALLY for the smooth-background coefficients. Conical surface contributions are not included and remain part of A2.

## 2. A3 — 1+1D Gaussian covariance prototype

The researcher reports that a controlled lattice construction with a small-mass infrared regulator produced stable symplectic spectra. The uncertainty condition \(\nu_j\geq1/2\) and positive-definiteness of the restricted covariance matrices were reported as satisfied.

### Initial half-chain resolution scan

| N | Reported entropy | Minimum reported \(\nu\) |
|---:|---:|---:|
| 32 | 4.0866 | 0.500000 |
| 64 | 3.9712 | 0.500000 |
| 128 | 3.8559 | 0.500000 |
| 256 | 3.7410 | 0.500000 |

This scan was reported at fixed lattice spacing and was identified as IR/finite-size sensitive. Its negative fitted slope is diagnostic and is not accepted as the universal CFT coefficient.

### Fixed physical interval, decreasing lattice spacing (B1b)

The researcher reports fixed physical interval length \(L_A=32\):

| \(n_A\) | \(a\) | \(N\) | Reported \(S\) |
|---:|---:|---:|---:|
| 16 | 2.000 | 32 | 6.0424 |
| 32 | 1.000 | 64 | 6.2734 |
| 64 | 0.500 | 128 | 6.5045 |
| 128 | 0.250 | 256 | 6.7355 |

The reported linear fit is

\[
S=\alpha\ln(1/a)+\beta,
\qquad \alpha\approx0.3334,
\]

consistent at the displayed precision with the \(c=1\) interval prediction \(\alpha=1/3\).

### IR-mass scan

| Reported \(m\) | Reported \(\alpha\) |
|---:|---:|
| \(10^{-4}\) | 0.3333 |
| \(10^{-5}\) | 0.3333 |
| \(10^{-6}\) | 0.3333 |

The coefficient is reported stable to the displayed precision while the absolute entropy depends on \(m\).

**Status:** 1+1D prototype STABILISED; B1b coefficient CALIBRATED AT REPORTED PRECISION. Full systematic validation remains conditional on total-system-size, boundary-condition, numerical-precision, fit-residual, and raw-spectrum checks. B1c finite-size chord-formula test remains OPEN.

The canonical periodic-chain expression to test in B1c is

\[
S_A=\frac{c}{3}\ln\left[
\frac{L_{\rm sys}}{\pi a}
\sin\left(\frac{\pi L_A}{L_{\rm sys}}\right)
\right]+s_0+\cdots.
\]

The exact boundary conditions and subsystem geometry must match the formula used.

## 3. A2 — smoothed-cone expansion

The statistical-entropy versus geometric-replica distinction and the possibility of a non-minimal-coupling contact term have been identified analytically.

**Status:** OPEN. Explicit smoothed-cone coefficients, smoothing-profile dependence, replica derivatives, and controlled sharp-cone limit have not been supplied.

## 4. A4–A9

| Work package | Status |
|---|---|
| A4 statistical/geometric entropy difference | OPEN |
| A5 3+1D spherical logarithmic coefficient \(-1/90\) | OPEN |
| A6 displacement one- and two-point functions | OPEN |
| A7 replica stress tensor, bulk plus defect | OPEN |
| A8 modular Hamiltonian and first-law comparison | OPEN |
| A9 finite renormalised response tensor | OPEN |

## 5. Current conclusion

The reported 1+1D Gaussian prototype is stable and its fixed-physical-length coefficient agrees with the expected \(1/3\) value at the precision shown. This validates an entropy-calculation component only, subject to the remaining systematic controls.

It does not establish the 3+1D spherical entropy coefficient, the displacement response, the replica stress tensor, or an independent gravitational source.

No value of \(\lambda\) is justified. The information-gravity hypothesis remains UNPROVEN.
