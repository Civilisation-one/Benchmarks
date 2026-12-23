#!/usr/bin/env python3
"""C1-DNA-DUPLEX-001 DV-01/DV-02 exhaustive codon algebra verification.

Encoding: A=0, C=1, G=2, T=3 in Z/4Z.
Formula: rho(c) = -R c + 3*1 (mod 4), with R reversing triplet order.
No biological or statistical claims are tested.
"""
from itertools import product
import json

BASES = "ACGT"
ENCODE = {base: value for value, base in enumerate(BASES)}
DECODE = {value: base for base, value in ENCODE.items()}
COMPLEMENT = {"A": "T", "T": "A", "C": "G", "G": "C"}


def reverse_complement_direct(codon: str) -> str:
    return "".join(COMPLEMENT[base] for base in reversed(codon))


def reverse_complement_formula(codon: str) -> str:
    values = [ENCODE[base] for base in codon]
    reversed_values = reversed(values)
    return "".join(DECODE[(-value + 3) % 4] for value in reversed_values)


def main() -> None:
    codons = ["".join(chars) for chars in product(BASES, repeat=3)]
    assert len(codons) == 64
    assert len(set(codons)) == 64

    direct = {codon: reverse_complement_direct(codon) for codon in codons}
    formula = {codon: reverse_complement_formula(codon) for codon in codons}

    assert direct == formula, "Direct complement and algebraic formula disagree"
    assert all(direct[direct[codon]] == codon for codon in codons), "rho is not involutive"
    assert len(set(direct.values())) == 64, "rho is not bijective"

    fixed_points = [codon for codon in codons if direct[codon] == codon]
    assert not fixed_points, f"Unexpected fixed points: {fixed_points}"

    unseen = set(codons)
    orbits = []
    while unseen:
        codon = min(unseen)
        partner = direct[codon]
        orbit = tuple(sorted((codon, partner)))
        orbits.append(orbit)
        unseen.difference_update(orbit)

    assert len(orbits) == 32
    assert all(len(orbit) == 2 for orbit in orbits)

    # A permutation consisting of 32 disjoint 2-cycles has eigenvalues
    # +1 and -1, each with multiplicity 32 over C (and over R).
    result = {
        "benchmark": "C1-DNA-DUPLEX-001",
        "tests": {
            "DV-01": "PASS",
            "DV-02": "PASS",
            "DV-03_permutation_spectrum_subcheck": "PASS",
        },
        "encoding": "A=0, C=1, G=2, T=3",
        "formula": "rho(c) = -R c + 3*1 (mod 4); R reverses triplet order",
        "codons_enumerated": len(codons),
        "unique_codons": len(set(codons)),
        "direct_formula_agreements": sum(direct[c] == formula[c] for c in codons),
        "involution_checks": sum(direct[direct[c]] == c for c in codons),
        "image_cardinality": len(set(direct.values())),
        "fixed_points": fixed_points,
        "reverse_complement_orbits": len(orbits),
        "orbit_size_distribution": {"2": len(orbits)},
        "permutation_cycles": 32,
        "permutation_matrix_eigenvalue_multiplicities": {"+1": 32, "-1": 32},
        "scope_limit": (
            "Exact finite-state algebra only. No sequence-level statistical test, "
            "biological mechanism, translation, or author-specific empirical claim tested."
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
