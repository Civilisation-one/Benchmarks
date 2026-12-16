# TLT-TIME-003 — Relational Clock and Arrow-of-Time Benchmark

**Status:** protocol draft; not executed  
**Revision:** 2026-12-16  
**Scope:** reference tests for reversible dynamics, statistical mixing, subsystem accessibility, relational clocks, and candidate generators.

## 1. Claim boundary

This protocol tests whether a proposed relational description reproduces established reference behaviour. Passing these tests is not evidence that Thin Line Theory (TLT) is physically true. No simulation, numerical result, independent reproduction, or physical measurement is claimed here.

A TLT-specific result requires an independently derived prediction that differs from an established baseline and can be falsified.

## 2. TIME-01 — Reversible harmonic oscillator

Use

\[
H(x,p)=\frac{p^2}{2m}+\frac12m\omega^2x^2,\quad m,\omega>0,
\]

with

\[
\dot x=p/m,\qquad \dot p=-m\omega^2x.
\]

The analytic solution is

\[
x(t)=A\cos(\omega t+\phi),\quad
p(t)=-m\omega A\sin(\omega t+\phi).
\]

For this time-reversal-invariant model, reverse \(t\) and \(p\), leaving \(x\) unchanged. Report

\[
\epsilon_H=\frac{\max_n|H_n-H_0|}{|H_0|}
\]

and trajectory-reversal discrepancy under a declared norm.

**Reference:** energy is conserved; the same orbit is traversed in the opposite direction. Reversible dynamics alone do not select a thermodynamic arrow.

## 3. TIME-02 — Mixing and coarse-graining

Declare the Hamiltonian, initial phase-space distribution, boundaries, grid, integrator, time step, and fixed coarse-graining partition.

The fine-grained distribution obeys the Liouville equation

\[
\partial_t f+\{f,H\}=0,
\]

with Gibbs entropy

\[
S_{\mathrm{fine}}=-k_B\int f\ln f\,dx\,dp.
\]

For Hamiltonian flow, fine-grained Gibbs entropy is conserved under the usual assumptions. Define a coarse-grained distribution \(\bar f\) using the published partition and report

\[
S_{\mathrm{coarse}}=-k_B\int\bar f\ln\bar f\,dx\,dp.
\]

**Reference:** coarse-grained entropy can rise during mixing while fine-grained entropy remains constant. Coarse-grained entropy depends on the partition and need not be monotonic for every finite model. Include a reversal/Loschmidt check.

## 4. TIME-03 — Global state, subsystem cut, and correlations

For \(\mathcal H=\mathcal H_C\otimes\mathcal H_S\), record the joint density operator and

\[
\rho_C=\operatorname{Tr}_S\rho_{CS},\qquad
\rho_S=\operatorname{Tr}_C\rho_{CS}.
\]

Calculate

\[
S(\rho)=-k_B\operatorname{Tr}(\rho\ln\rho)
\]

and

\[
I(C:S)=S(\rho_C)+S(\rho_S)-S(\rho_{CS}).
\]

For closed unitary evolution, global von Neumann entropy is invariant. Reduced-state entropy may change as correlations develop or diminish. A partial trace changes the subsystem description; it does not physically erase correlations in the joint state.

**Reference:** report global entropy, subsystem entropies, and mutual information separately. Do not assume subsystem entropy always rises.

## 5. TIME-04 — Physical time reversal versus clock reversal

Declare the model-specific time-reversal transformation. For the standard oscillator, position and distance are even; momentum and velocity are odd; energy is invariant for the stated time-reversal-invariant Hamiltonian. The same orbit is traversed in the opposite direction.

Do not apply these assignments indiscriminately to systems with time-reversal-breaking fields or interactions. Reversing a displayed clock coordinate is not equivalent to reversing the physical state and dynamics.

## 6. TIME-05 — Initial macrostate

Keep the microscopic law fixed and compare at least:
1. a declared low-entropy initial macrostate;
2. a more mixed initial macrostate;
3. where feasible, a deliberately reversed/fine-tuned state.

Use identical observables and coarse-graining. The usual macroscopic entropy gradient is statistically associated with low-entropy boundary conditions and the chosen coarse-grained description. A high-entropy initial state need not display the same clear forward gradient.

## 7. CLOCK-01/02 — Derived relational clock

The clock must be an operationally defined internal observable, not an arbitrary label. For clock subsystem \(C\), system \(S\), and reading \(r\), define

\[
\tilde\rho_S(r)=\langle r|\rho_{CS}|r\rangle,\qquad
\rho_S(r)=\frac{\tilde\rho_S(r)}
{\operatorname{Tr}_S\tilde\rho_S(r)}
\]

when the denominator is nonzero. For discrete clocks, specify the projector or POVM element.

Specify the observable, measurement procedure, uncertainty, monotonic operating interval, and treatment of periodic ambiguity. If \(r=r(\lambda)\), where \(\lambda\) is only an auxiliary calculation parameter, report \(dr/d\lambda\) and its uncertainty.

A candidate conditional evolution equation is

\[
i\hbar_*\partial_r|\psi_S(r)\rangle
=\hat G_r|\psi_S(r)\rangle.
\]

If \(r\) is dimensionless, \(G_r\) has dimensions of action. The equation is a model construction, not a universal result.

If an independently justified calibration gives \(t=ar+b\), then with the same action normalization

\[
\hat H_{\mathrm{physical}}=\hat G_r/a.
\]

The scale \(a\) must come from an operational clock comparison, not be freely fitted to match known energies.

## 8. CLOCK-03 — Clock independence

For two admissible clocks, determine whether a monotonic map \(r_2=g(r_1)\) exists over a common domain. Compare conditional states using

\[
D(\rho,\sigma)=\frac12\operatorname{Tr}|\rho-\sigma|.
\]

Report state discrepancy, clock uncertainty, interpolation error, and numerical error. Fix the coordinate map and comparison domain independently of the final discrepancy.

## 9. GENERATOR-01 — Noether gate

A conserved generator must follow from a specified action or constraint and an explicitly demonstrated continuous symmetry. A time-symmetric diagram or geometric resemblance is insufficient.

For an autonomous Lagrangian,

\[
E=\sum_i p_i\dot q_i-L,\qquad
p_i=\frac{\partial L}{\partial\dot q_i}.
\]

State the equations, action, transformation, boundary terms, constraints, and clock conditions. Do not identify a candidate generator with joules until physical clock calibration and unit normalization are established.

## 10. Run manifest

Every run must preserve:
- benchmark/protocol version and code commit;
- equations, parameter values, units, initial state, and boundaries;
- dataset/source provenance and checksums, where applicable;
- solver, tolerances, discretization, precision, seeds, and repetitions;
- clock observable, reading, uncertainty, and calibration;
- entropy definitions, subsystem partition, and coarse-graining;
- action/constraint and generator definition;
- raw output, analysis script, environment lock, and logs;
- metric denominators, uncertainty, exclusions, and review status.

## 11. Acceptance

| Gate | PASS requirement |
|---|---|
| TIME-01 | Oscillator agrees with analytic reference within preregistered numerical tolerances |
| TIME-02 | Fine-grained conservation and declared coarse-grained behaviour match the reference |
| TIME-03 | Global/reduced entropy and mutual information are correctly distinguished |
| TIME-04 | State and dynamics transform consistently under declared time reversal |
| TIME-05 | Initial macrostates compared under the same law and coarse-graining |
| CLOCK-01 | Internal clock is operationally defined, distinguishable, and monotonic on its stated interval |
| CLOCK-03 | Independent clocks reconstruct compatible conditional states within declared uncertainty |
| GENERATOR-01 | Generator is derived from the declared action/constraint and symmetry |

A FAIL requires a violated preregistered criterion. INCONCLUSIVE applies when data, precision, uncertainty, or implementation is inadequate. Freeze tolerances and statistical procedures before inspecting outcomes. Until then, the protocol remains a draft.

## 12. TLT-specific evidence requirement

Reference-test success does not validate TLT as new physics. A TLT-specific result requires a clock observable derived from TLT structure, a generator derived from a specified TLT action/constraint, a quantitative prediction not inserted by definition or fitting, an appropriate baseline, a possible falsifying observation, and independent reproduction.
