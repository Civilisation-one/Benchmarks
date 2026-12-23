# C1-DNA-DUPLEX-001 — DV-01/DV-02 Execution Record

**Run status:** PASS (bounded mathematical checks)  
**Protocol status:** Partially executed; not globally validated  
**Execution date:** 2026-12-23  
**Scope:** Exhaustive 64-codon state-space enumeration and reverse-complement algebra under one explicit encoding.

## Frozen convention used in this run

Alphabet order and encoding: A=0, C=1, G=2, T=3 in Z/4Z.

Let R reverse the order of the three coordinates. The tested map is:

rho(c) = -R c + 3·1 (mod 4)

Under this encoding, the component map x -> 3-x is the DNA complement map (A↔T and C↔G).

## Results

| Check | Result | Observation |
|---|---|---|
| DV-01 state-space size | PASS | 4^3 = 64 codons enumerated |
| DV-01 uniqueness | PASS | 64 unique triplets |
| DV-02 direct vs formula | PASS | Agreement for all 64 codons |
| DV-02 involution | PASS | rho(rho(c)) = c for all 64 codons |
| DV-02 bijection | PASS | Image contains all 64 codons |
| Fixed points | PASS | None |
| Orbit structure | PASS | 32 disjoint two-element orbits |
| DV-03 permutation-spectrum subcheck | PASS | 32 transpositions imply eigenvalue +1 multiplicity 32 and -1 multiplicity 32 |

## Interpretation

The proposed reverse-complement formula is correct **under the explicitly stated encoding and coordinate convention**. The map is an involutive bijection on the 64 triplets. Since no triplet is its own reverse complement, the action partitions the codon state space into 32 pairs.

For the 64×64 permutation matrix P of this involution, P²=I. Each two-cycle contributes one +1 and one -1 eigenvector, giving the exact spectrum:

- +1: multiplicity 32
- -1: multiplicity 32

This is a finite combinatorial result. It does not establish a biological function, a predictive advantage, a 30-codon effect, a topology claim, or translation of alternative reading frames.

## Limitations / remaining work

- DV-03 is only partially covered: this run establishes the permutation spectrum from the cycle structure, but does not yet publish a separately materialised exact matrix and eigenspace basis.
- DV-04 requires reconciling the protocol's claimed 56-channel representation with a precise definition of “channel”. The raw reverse-complement orbit count is 32.
- DV-05, DV-06, DV-07, DV-08 were not run.
- No biological sequence dataset or statistical model was used.

**Overall benchmark status:** PARTIALLY EXECUTED — DV-01 PASS; DV-02 PASS; DV-03 spectrum subcheck PASS; remaining tests NOT RUN.  
**Biological validation:** NOT TESTED.
