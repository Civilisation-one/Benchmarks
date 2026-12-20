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

**Status:** B1b CALIBRATED AT REPORTED PRECISION. The 1+1D prototype is reported stabilised. Remaining systematic checks include total-system-size, boundary-condition, numerical-precision, fit-residual, and raw-spectrum checks.

### B1c — periodic finite-size chord formula

Reported parameters: \(N=128\), \(a=1\), \(m=10^{-6}\), with subsystem fraction \(L_A/L_{\rm sys}\) varied.

| Fraction | Reported \(S_{\rm num}\) | CFT term without \(s_0\) | Difference \(\Delta\) |
|---:|---:|---:|---:|
| 0.1 | 5.7456 | 0.8235 | 4.9221 |
| 0.2 | 5.9739 | 1.0518 | 4.9221 |
| 0.3 | 6.0849 | 1.1627 | 4.9221 |
| 0.4 | 6.1406 | 1.2185 | 4.9221 |
| 0.5 | 6.1579 | 1.2358 | 4.9221 |

The reported difference is constant to four decimal places across the tested fractions. Thus the reported data match the periodic CFT chord dependence up to an additive, regulator/model-dependent constant:

\[
S_A=\frac13\ln\left[
\frac{L_{\rm sys}}{\pi a}
\sin\left(\frac{\pi L_A}{L_{\rm sys}}\right)
\right]+s_0,
\qquad s_0\approx4.9221.
\]

**Status:** B1c MATCHED (researcher-reported), up to additive constant. This supports the finite-size shape dependence for the tested setup; it does not independently establish the continuum limit or eliminate finite-size, mass, boundary-condition, and fitting systematics. Raw outputs and fit residuals should be retained for full auditability.

## 3. A2 — smoothed-cone expansion

The statistical-entropy versus geometric-replica distinction and the possibility of a non-minimal-coupling contact term have been identified analytically.

**Status:** OPEN. Explicit smoothed-cone coefficients, smoothing-profile dependence, replica derivatives, and controlled sharp-cone limit have not been supplied.

## 4. Updated work-package ledger

| Component | Status |
|---|---|
| A1 smooth heat-kernel coefficients | Confirmed analytically |
| B1b fixed physical length | Calibrated at reported precision; \(\alpha\approx1/3\) |
| B1c finite-size chord formula | Matched up to additive constant |
| B2 3+1D spherical covariance | OPEN |
| B3 smoothed-cone expansion | OPEN |
| A4 statistical/geometric entropy difference | OPEN |
| A5 3+1D spherical logarithmic coefficient \(-1/90\) | OPEN |
| A6 displacement one- and two-point functions | OPEN |
| A7 replica stress tensor, bulk plus defect | OPEN |
| A8 modular Hamiltonian and first-law comparison | OPEN |
| A9 finite renormalised response tensor | OPEN |

## 5. Current conclusion

The reported 1+1D Gaussian method is calibrated against the fixed-physical-length \(c/3=1/3\) coefficient and the periodic finite-size chord dependence up to an additive constant. The latter is a shape-dependence check at the stated finite lattice parameters, not a proof of the continuum limit.

B2 (3+1D spherical covariance) and B3 (smoothed-cone expansion) can proceed in parallel. The 3+1D universal spherical logarithmic coefficient, displacement response, replica stress tensor, and finite renormalised response remain uncomputed.

No value of \(\lambda\) is justified. The information-gravity hypothesis remains UNPROVEN.


## 6. B3a — product-cone analytical update and B3a-REL-001 protocol

**Record date:** 2026-12-20  
**Evidence provenance:** analytical results and protocol decisions supplied and accepted in the research conversation.  
**Numerical execution:** NOT PERFORMED.

### Established analytical statements

For the product geometry (M_\perp\times\Sigma), the heat trace factorises:
\[
K_4(s)=K_\perp(s)K_\Sigma(s).
\]

For the smooth conformal product geometry, up to total derivatives:
\[
a_2^{\rm local}=\frac1{360}(R_\perp^2+R_\Sigma^2).
\]

At finite smoothing scale, (R_\perp=O(n-1)), so
\[
\left.\partial_n R_\perp^2\right|_{n=1}=0.
\]
The local normal-plane curvature-squared contribution to the first replica derivative is therefore zero. This does not determine the complete relative coefficient.

For the specified smooth product-cone prescription, the conformal (D_1^\Sigma=0) result follows from cancellation of the Laplacian and curvature-potential/contact contributions. The full relative result still requires explicit outer-boundary and defect bookkeeping.

### Relative prescription

For the non-compact normal plane, define
\[
\Delta a_k(n,\ell;R_{\rm IR})
=a_k(n,\ell;R_{\rm IR})-n a_k(1,\ell;R_{\rm IR}),
\]
using the same finite coordinate domain and boundary-condition type. Boundary heat-kernel coefficients, total derivatives and defect/localised terms must be included and separated without double counting.

### B3a-REL-001

The protocol is frozen at [B3a-REL-001-PROTOCOL.md](B3a-REL-001-PROTOCOL.md). It specifies:
- Gaussian, smooth exponential-tail and compact-support smoothing profiles;
- identical finite domains with Dirichlet and Neumann outer-boundary controls;
- explicit boundary heat-kernel contributions;
- analytic replica differentiation where possible and finite-difference cross-checks;
- separate extraction of (D_2(\ell)) and (Q_2(\ell));
- independent infrared-radius, smoothing-scale, resolution, profile and boundary-condition comparisons;
- the B3c order-of-limits test.

**Status: PROTOCOL FROZEN / NOT RUN.** No numerical result, convergence claim or PASS/FAIL assessment is reported. The complete relative coefficient remains unknown. B3b extrinsic-curvature coefficients and B3c sharp-cone/order-of-limits comparison remain open.

No information-response tensor or independent gravitational effect follows from these heat-kernel results.
