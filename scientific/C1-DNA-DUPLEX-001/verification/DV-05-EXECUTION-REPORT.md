# C1-DNA-DUPLEX-001 — DV-05 Execution Record

**Title:** Exact Klein-Four-Group Decomposition of the 4096-Dimensional Transition Space  
**Execution date:** 2026-12-23  
**Python version:** 3.12  
**Dependencies:** standard library only  
**Prerequisites:** DV-01, DV-02, DV-03, DV-04 — PASS  

## Status summary

| Aspect | Status |
|---|---|
| Group-action definition | INCONCLUSIVE |
| Representation validity | PASS |
| Projector decomposition | PASS |
| Proposed dimension claim | PASS under T/R action; FAIL under independent-coordinate action |
| Biological interpretation | NOT TESTED |

## State space

Ordered pairs of codons \(X = C \times C\), \(|X| = 4096\). Vector space \(\mathbb{Q}^X\). Encoding A=0, C=1, G=2, T=3. Reverse complement \(\rho\) from DV-02/DV-04.

## Group action

The protocol does not uniquely define the generators. Two candidate actions were tested independently.

1. **Independent coordinate reverse-complement**: \(g_1(c_1,c_2)=(\rho(c_1),c_2)\), \(g_2(c_1,c_2)=(c_1,\rho(c_2))\). Fixed-point-free non-identity elements. All projector ranks = 1024.

2. **Transpose + reverse-complement (T/R)**: \(T(u,v)=(v,u)\), \(R(u,v)=(\rho(v),\rho(u))\). Fixed points: I=4096, T=64, R=64, S=0. Projector ranks exactly 1056 / 1024 / 1024 / 992.

Both actions satisfy the Klein four-group axioms (involutions, commutativity, bijections). Projector idempotence, mutual orthogonality, and completeness follow from the character formula and the fixed-point counts (exact integer arithmetic).

## Proposed dimensions

Proposed: 1056 + 1024 + 1024 + 992 = 4096.

- Recovered exactly by the T/R action.
- Not recovered by the independent-coordinate action.

The T/R action is the one appearing in related external literature on the codon-torus framework. Because the protocol itself does not designate it uniquely, the dimension claim is reported as conditionally PASS.

## Artifacts

- `verification/dv05_klein_four_decomposition.py`
- `verification/DV-05-group-action-definition.md`
- `verification/DV-05-exact-results.json`
- `verification/DV-05-EXECUTION-REPORT.md`

No biological mechanism or physical interpretation is inferred from the algebraic decomposition.
