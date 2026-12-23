# DV-03 — Exact permutation-matrix and eigenspace verification

**Status: PASS — finite algebra under the declared encoding only.**

## Definition

Codons are ordered lexicographically over `A,C,G,T`, with `A=0, C=1, G=2, T=3`. Let `rho` be direct reverse complementation. The exact integer permutation matrix is defined by `P[row, column] = 1` iff `row_codon = rho(column_codon)`, and is zero otherwise.

## Exact checks

- Matrix dimension: 64 × 64.
- Every row and column sums to one.
- `P² = I` exactly.
- `Pᵀ = P` exactly.
- There are no fixed codons and 32 disjoint transposition pairs.
- For each pair `(a,b)`, `e_a + e_b` is a +1 eigenvector and `e_a - e_b` is a −1 eigenvector.
- The 32 vectors in each family are linearly independent; their supports are disjoint across pairs.
- Therefore the +1 and −1 eigenspaces each have dimension 32 and together span Q⁶⁴.

## Exact spectral results

- Eigenvalues: +1 (multiplicity 32), −1 (multiplicity 32).
- Rank over Q: 64.
- Trace: 0.
- Determinant: +1 (32 negative eigenvalues).
- Minimal polynomial over Q: `x² − 1`.
- Characteristic polynomial over Q: `(x − 1)³²(x + 1)³²`.

## Scope

This proves the stated properties of the finite reverse-complement permutation matrix under the declared encoding. It does not establish a biological mechanism, sequence-level predictive effect, or any wider biological interpretation.

Machine-readable results and the exact 64 × 64 matrix are supplied alongside this report.
