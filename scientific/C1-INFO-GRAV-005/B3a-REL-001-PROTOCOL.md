# B3a-REL-001 — Relative heat-kernel coefficient comparison

**Programme:** C1-INFO-GRAV-005  
**Status:** PROTOCOL FROZEN / EXECUTION NOT STARTED  
**Record date:** 2026-12-20  
**Evidence status:** No numerical results are reported in this document.

## 1. Objective

Determine the complete first and second replica derivatives of the relative integrated four-dimensional Seeley–DeWitt coefficient on a smoothly regulated product cone, including bulk, outer-boundary, total-derivative and defect/localised contributions.

The experiment compares three smoothing profiles and two outer-boundary conditions. It is a heat-kernel calculation; it does not by itself establish an information-response tensor or an independent gravitational source.

## 2. Geometry and operator

Use the product geometry
```
M = D^2_{R_IR} x Sigma
ds^2 = dr^2 + f_n(r;ell)^2 d tau^2 + h_ab(y)dy^a dy^b
tau in [0,2 pi), 0 <= r <= R_IR
```
with replica opening angle (2\pi n), (delta=n-1), and
[
f_n(r;\ell)=r[1+\delta F(r/\ell)].
]
The common origin conditions are (f_n(0)=0), (f_n'(0)=1). The outer coordinate radius (R_{\rm IR}) is identical for every (n), profile and boundary-condition run. The induced outer-boundary geometry is allowed to follow from (f_n(R_{\rm IR})) and must be included in the boundary coefficients; it must not be silently held fixed or discarded.

For the conformal scalar:
[
\mathcal O_n=-\nabla_n^2+\frac16 R_n,
\qquad R_n=R_\perp+R_\Sigma,
\qquad R_\perp=-2\frac{f_n''}{f_n}.
]
The curvature potential is retained throughout smoothing and replica differentiation. The product branch has vanishing extrinsic curvature of (Sigma).

## 3. Smoothing profiles

Let (x=r/\ell\). Use:

1. **Gaussian**
[
F_G(x)=1-e^{-x^2}.
]

2. **Exponential-tail, smooth at the origin**
[
F_E(x)=1-(1+x^2)e^{-x^2}.
]
This has (F_E(x)=O(x^4)) near the origin and approaches one with an exponential tail.

3. **Compact-support smooth transition**
[
F_C(x)=
\begin{cases}
0,&x\leq1,\\
\dfrac{\eta(x-1)}{\eta(x-1)+\eta(2-x)},&1<x<2,\\
1,&x\geq2,
\end{cases}
\qquad
\eta(t)=
\begin{cases}
e^{-1/t},&t>0,\\
0,&t\leq0.
\end{cases}
]
This is smooth and becomes exactly conical for (r\geq2\ell).

All profiles share (F(0)=F'(0)=0) and (F(\infty)=1), hence the same smooth-origin and asymptotic-cone conditions.

## 4. Finite-domain spectral boundary conditions

Run both:
- Dirichlet: scalar field vanishes at (r=R_{\rm IR}).
- Neumann: outward normal derivative vanishes at (r=R_{\rm IR}).

Use the same finite domain, coordinate cutoff, surface geometry (\Sigma), operator, regulator and numerical resolution for paired replica/subtraction runs. State the boundary condition on every component where it is required. Include the appropriate boundary heat-kernel invariants separately for Dirichlet and Neumann.

These are controls for boundary sensitivity; equality between the two answers is not presumed. Do not identify heat-kernel spectral boundary terms with the gravitational Gibbons–Hawking–York term.

## 5. Relative coefficients and derivatives

For each profile, boundary condition and finite (R_{\rm IR}), define
[
\Delta a_k(n,\ell;R_{\rm IR})
=a_k(n,\ell;R_{\rm IR})
-n a_k(1,\ell;R_{\rm IR}).
]
The (n=1) reference uses the same coordinate domain and the same boundary-condition type. The subtraction is performed before replica differentiation.

Extract
[
D_2(\ell;R_{\rm IR})
=\left.\partial_n\Delta a_2\right|_{n=1},
\qquad
Q_2(\ell;R_{\rm IR})
=\left.\partial_n^2\Delta a_2\right|_{n=1}.
]
Since the second derivative of (n a_2(1,\ell)) is zero, (Q_2) is the second derivative of the unsubtracted coefficient, but it must still be reported using the same relative bookkeeping.

Use analytic differentiation wherever possible. Validate with symmetric finite differences at multiple step sizes and demonstrate a stable step-size window. Record truncation and floating-point errors.

## 6. Required decomposition

Report, without double counting,
[
\Delta a_2=
\Delta a_2^{\rm bulk}
+\Delta a_2^{\rm outer}
+\Delta a_2^{\rm total\ derivative}
+\Delta a_2^{\Sigma/defect}.
]
Clarify the convention used to assign total derivatives and defect-localised terms. For a smooth regulated geometry, (Sigma) is not an actual boundary: any surface-localised term must be derived from the smooth geometry or a stated limiting defect expansion, not added independently a second time.

The local smooth conformal bulk density, up to total derivatives, is
[
a_2^{\rm local}=\frac1{360}(R_\perp^2+R_\Sigma^2).
]
Because (R_\perp=O(n-1)), the local (R_\perp^2) term has zero first replica derivative at (n=1). This is a component-level analytic result only; it does not set the complete relative (D_2) to zero. Retain measure variations, boundary terms, total derivatives and all remaining surface terms.

## 7. Numerical design and convergence

Predeclare and archive:
- a sequence of smoothing scales (\ell);
- a sequence of infrared radii (R_{\rm IR}\gg\ell);
- radial and angular/surface resolutions as applicable;
- replica step sizes used for finite-difference checks;
- precision and eigensolver/quadrature tolerances;
- all boundary and surface conventions.

Vary one control at a time where feasible. Report separately:
1. (R_{\rm IR}) dependence at fixed (\ell), profile and boundary condition;
2. (\ell) dependence at controlled large (R_{\rm IR}/\ell);
3. resolution dependence at fixed geometry;
4. profile dependence at matched (R_{\rm IR},\ell) and resolution;
5. Dirichlet-versus-Neumann dependence at matched parameters.

Demonstrate infrared stabilisation as (R_{\rm IR}\to\infty), and numerical-resolution convergence. Do not infer cancellation merely because two large terms are individually cutoff dependent.

## 8. B3c order-of-limits test

After the relative coefficients are computed, compare
[
\lim_{\ell\to0}\left.\partial_n\Delta a_2(n,\ell)\right|_{n=1}
\quad\text{and}\quad
\left.\partial_n\lim_{\ell\to0}\Delta a_2(n,\ell)\right|_{n=1}.
]
The limits require documented extrapolation models and uncertainties. Do not interchange differentiation and the sharp-cone limit without evidence. A discrepancy is first a limit/prescription issue to diagnose, not evidence of new physics.

## 9. Acceptance criteria

A result may be marked **PASS** only if:
- the complete relative coefficients and all decomposed contributions are reported;
- analytic and numerical replica derivatives agree within declared uncertainty where analytic derivatives exist;
- infrared and resolution convergence are quantified;
- profile effects are distinguished from boundary-condition effects;
- the relative subtraction and boundary prescription are fully reproducible;
- raw data, code revision, environment, dependencies and run configuration are archived.

Mark **FAIL** if a predeclared mathematical or numerical consistency test is violated. Mark **INCONCLUSIVE** if convergence, precision, provenance or decomposition is insufficient. Until execution, the package status is **PROTOCOL FROZEN / NOT RUN**, not PASS.

## 10. Required artefacts

- derivation and convention sheet;
- source code and environment lockfile;
- automated unit/regression tests;
- raw per-run outputs;
- convergence and comparison tables;
- derivative cross-check report;
- machine-readable run manifest with hashes and provenance;
- final PASS/FAIL/INCONCLUSIVE assessment.

## 11. Scientific boundary

This package tests relative heat-kernel coefficients on the specified regulated product geometry. It does not calculate the displacement response, establish a finite replica stress tensor, prove a renormalised independent information tensor, or demonstrate a modification of gravitational dynamics.
