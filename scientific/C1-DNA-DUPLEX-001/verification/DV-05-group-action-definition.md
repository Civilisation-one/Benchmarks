# DV-05 — Group Action Definition

## State space

\[
X = C \times C, \qquad |C| = 64, \qquad |X| = 4096
\]

A state is an **ordered pair** of codons (a directed transition). The vector space is \(\mathbb{Q}^X\) with dimension 4096.

Encoding: A=0, C=1, G=2, T=3. Reverse complement \(\rho\) is the verified map from DV-02/DV-04 (fixed-point-free involution, 32 orbits of size 2).

## Protocol ambiguity

The protocol requires a Klein four-group action on this space but does not uniquely define the two generators. Two mathematically valid actions consistent with the available material were tested.

### Candidate 1 — Independent coordinate reverse-complement

\[
\begin{align*}
g_1(c_1, c_2) &= (\rho(c_1), c_2) \\
g_2(c_1, c_2) &= (c_1, \rho(c_2))
\end{align*}
\]

Both are involutions and they commute. All non-identity elements are fixed-point-free. Projector ranks are all 1024.

### Candidate 2 — Transpose + reverse-complement (T/R)

\[
\begin{align*}
T(u, v) &= (v, u) \\
R(u, v) &= (\rho(v), \rho(u)) \\
S &= T \circ R
\end{align*}
\]

Both T and R are involutions and they commute. Fixed-point counts: I=4096, T=64, R=64, S=0. Projector ranks are exactly 1056, 1024, 1024, 992.

This action appears in related external literature on the codon-torus framework and recovers the proposed dimensions.

## Conclusion on definition

Group-action definition status: **INCONCLUSIVE** (protocol does not uniquely specify the generators). Both candidates are algebraically valid. The proposed dimension claim holds precisely for the T/R action.
