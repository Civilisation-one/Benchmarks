# C1-INFO-GRAV-005 — Quantum-information response in semiclassical gravity

**Status:** RESEARCH / OPEN  
**Current phase:** Case A calibration; 1+1D Gaussian finite-size checks reported matched  
**Last updated:** 2026-12-20  
**Claim status:** The proposed information-gravity contribution is unproven.

## 1. Research question

Determine whether a metric response derived from quantum-field entanglement can define a finite, covariant, consistently conserved (or explicitly defect-balanced) tensor that is independent of ordinary quantum-field and gravitational counterterms.

The candidate equation is

\[
G_{\mu\nu}+\Lambda g_{\mu\nu}
=\frac{8\pi G}{c^4}\left(T_{\mu\nu}+\lambda\mathcal I_{\mu\nu}\right).
\]

No value of \(\lambda\) is introduced or justified at this stage.

## 2. Formal candidate

Using the Euclidean convention

\[
\delta W_n=-\frac12\int d^4x\sqrt g\,
\langle T_{\mu\nu}\rangle_n\delta g^{\mu\nu},
\]

the formal entropy response is

\[
\mathcal I_{\mu\nu}
=-\frac{2}{\sqrt g}\frac{\delta S_{\rm EE}}{\delta g^{\mu\nu}}
=\left.(n\partial_n-1)\langle T_{\mu\nu}\rangle_n\right|_{n=1}.
\]

This is a formal identity. Finiteness, state-transport prescription, replica continuation, defect terms, covariance, and renormalisation remain to be established.

## 3. Evidence boundary

Prior TFIM results supplied to this programme indicate that selected states with equal energy expectation can have different information descriptors. They support only the limited statement that a single energy expectation does not determine all tested information descriptors. They do not establish equality of the complete stress-energy tensor, emergent geometry, or an additional gravitational source.

All numerical results in the execution log are researcher-reported results. Unless explicitly stated otherwise, they have not been independently reproduced by this repository update.

## 4. Case A reference configuration

- Field: one real scalar.
- Spacetime: four-dimensional Minkowski background.
- State: Minkowski vacuum.
- Region: spatial ball \(B_R\) at \(t=0\).
- Entangling surface: \(\Sigma=S_R^2\).
- Mass: \(m=0\).
- Curvature coupling: \(\xi=1/6\).
- Euclidean operator: \(\mathcal O_n=-\nabla_n^2+R_n/6\).
- Regulator: proper-time cutoff, cross-checked against a regulated replica construction.

The universal spherical logarithmic coefficient \(c_{\log}=-1/90\) is an external validation target, not a fitting constraint.

## 5. Statistical and geometric entropy must remain distinct

**Statistical entropy** is the von Neumann entropy of the Minkowski vacuum reduced to the chosen region. Its leading area divergence is regulator dependent.

**Geometric replica entropy** is obtained from the effective action on a replica geometry. For non-minimal coupling, curvature concentrated near the conical defect generates contact contributions. The two prescriptions must be calculated and compared explicitly; they must not be silently identified.

For the massive case, retain the decomposition

\[
S_{\rm EE}=S_{\rm UV}+S_{\rm local,finite}+S_{\rm nonlocal,finite}.
\]

The mass-dependent ultraviolet terms must not be mistaken for exponentially suppressed infrared contributions.

## 6. Work packages

| ID | Calculation | Acceptance target | Status |
|---|---|---|---|
| A1 | Smooth heat-kernel coefficients | Correct \(a_0,a_1,a_2\) for \(\xi=1/6\) | Confirmed analytically |
| A2 | Smoothed-cone heat kernel | Bulk/defect coefficients and controlled limits | Open |
| A3 | Gaussian covariance entropy | Stable spectrum and controlled continuum limits | 1+1D B1b/B1c calibrated at reported precision; 3+1D open |
| A4 | Statistical/geometric entropy comparison | Explicit contact contribution and scheme accounting | Open |
| A5 | Spherical universal logarithm | Recover \(-1/90\) without tuning | Open |
| A6 | Displacement response | One- and two-point functions, including contact terms | Open |
| A7 | Replica stress tensor | Bulk and defect contributions | Open |
| A8 | Modular Hamiltonian/first-law comparison | State-variation calibration at fixed geometry | Open |
| A9 | Renormalised response | Finite, covariant, non-absorbable result or a documented null result | Open |

## 7. Core mathematical controls

For the smooth scalar operator \(-\nabla^2+\xi R\),

\[
a_0=1,\qquad a_1=(1/6-\xi)R,
\]

and, up to total derivatives,

\[
a_2=\frac1{180}(R_{\mu\nu\rho\sigma}^2-R_{\mu\nu}^2)
+\frac12(1/6-\xi)^2R^2.
\]

At \(\xi=1/6\), \(a_1=0\) and the displayed \(R^2\) term vanishes. These are smooth-background coefficients only; they are not the complete conical coefficients.

For the conformal vacuum on a ball,

\[
K_0=2\pi\int_{r<R}d^3x\,
\frac{R^2-r^2}{2R}T_{00}(x)+\text{constant}.
\]

The entanglement first law \(\delta S=\delta\langle K_0\rangle\) calibrates infinitesimal state variations at fixed geometry. It does not settle metric variation.

For the replica defect, define the displacement operator through a convention-fixed Ward identity, schematically,

\[
\nabla_\mu\langle T^{\mu a}\rangle_n
=\delta_\Sigma\langle D^a\rangle_n.
\]

Bulk conservation and distributional defect response must be reported separately.

## 8. Required evidence for a gravitational claim

A candidate \(\mathcal I_{\mu\nu}\) must demonstrate:

1. Correct tensor character and dimensions.
2. Diffeomorphism covariance under a stated state/region transport prescription.
3. A valid bulk Ward identity and explicit defect balance where applicable.
4. A controlled continuum and renormalisation limit.
5. Independence from regulator and renormalisation scheme, modulo allowed local redefinitions.
6. A finite contribution not absorbable into \(G\), \(\Lambda\), or allowed higher-curvature and defect couplings.
7. An independent observable prediction.

Nonlocality alone is insufficient: ordinary QFT response functions can be nonlocal.

## 9. Reporting rule

Every run must include code revision, environment, dependencies, regulator and boundary conditions, raw outputs, fit model, residuals, uncertainty (including systematic effects), and independent review where feasible. Label outcomes PASS, FAIL, or INCONCLUSIVE against criteria declared before evaluation.

**Current conclusion:** the reported 1+1D Gaussian method matches both the \(c/3=1/3\) fixed-physical-length coefficient and the periodic finite-size chord dependence up to an additive constant. This is a calibration of the 1+1D entropy calculation only. No displacement response, replica stress tensor, or finite independent information-gravity tensor has been evaluated. No additional gravitational source is claimed.


## 10. B3a — product-cone and relative heat-kernel work

The product-cone branch uses
\[
K_4(s)=K_\perp(s)K_\Sigma(s),
\qquad
 a_2^{\rm local}=\frac1{360}(R_\perp^2+R_\Sigma^2)
\]
for the smooth conformal product geometry, up to total derivatives. Since (R_\perp=O(n-1)), the local normal-plane curvature-squared term has zero first replica derivative at (n=1). This is a bulk component result, not a proof that the complete relative (D_2) vanishes.

For the stated smooth product-cone prescription, the conformal first coefficient has (D_1^\Sigma=0) through cancellation of the Laplacian and curvature-potential/contact contributions. The complete result still requires the stated outer-boundary and defect bookkeeping.

Because the normal plane is non-compact, use
\[
\Delta a_k(n,\ell)=a_k(n,\ell)-n a_k(1,\ell)
\]
with matched finite infrared domain and boundary-condition type. The complete calculation must retain bulk, outer-boundary, total-derivative and defect/localised contributions without double counting.

**B3a-REL-001:** the protocol is frozen in [B3a-REL-001-PROTOCOL.md](B3a-REL-001-PROTOCOL.md). It specifies Gaussian, smooth exponential-tail and compact-support profiles; identical finite domains with Dirichlet and Neumann controls; analytic/numerical derivative checks; separate extraction of (D_2(\ell)) and (Q_2(\ell)); and infrared/resolution/profile comparisons.

**Status: PROTOCOL FROZEN / NOT RUN.** No complete relative coefficient, numerical convergence result, or PASS/FAIL outcome is claimed. B3c order-of-limits analysis and B3b squashed-cone extrinsic-curvature coefficients remain open. No information-response tensor or independent gravitational effect is established.
