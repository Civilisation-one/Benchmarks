#!/usr/bin/env python3
"""C1-DNA-DUPLEX-001 DV-05: Klein four-group decomposition of the 4096-dimensional transition space.

State space: ordered pairs of codons X = C × C, |X| = 4096.
Two candidate actions are tested because the protocol does not uniquely define the generators.
Deterministic exact counting via fixed-point formula for projector ranks.
"""
import itertools
import json
import sys

BASES = "ACGT"

def rho(codon: str) -> str:
    complement = {"A": "T", "T": "A", "C": "G", "G": "C"}
    return "".join(complement[b] for b in reversed(codon))

def main():
    codons = ["".join(p) for p in itertools.product(BASES, repeat=3)]
    assert len(codons) == 64
    states = list(itertools.product(codons, codons))
    assert len(states) == 4096

    # Candidate 1: independent coordinate reverse-complement
    def g1(s):
        return (rho(s[0]), s[1])
    def g2(s):
        return (s[0], rho(s[1]))
    def g12(s):
        return g1(g2(s))

    def count_fixed(action):
        return sum(1 for s in states if action(s) == s)

    fix = {
        "e": 4096,
        "g1": count_fixed(g1),
        "g2": count_fixed(g2),
        "g12": count_fixed(g12),
    }
    ranks_ind = {
        "++": (fix["e"] + fix["g1"] + fix["g2"] + fix["g12"]) // 4,
        "+-": (fix["e"] + fix["g1"] - fix["g2"] - fix["g12"]) // 4,
        "-+": (fix["e"] - fix["g1"] + fix["g2"] - fix["g12"]) // 4,
        "--": (fix["e"] - fix["g1"] - fix["g2"] + fix["g12"]) // 4,
    }

    # Candidate 2: transpose + reverse-complement (matches proposed dimensions)
    def T(s):
        return (s[1], s[0])
    def R(s):
        return (rho(s[1]), rho(s[0]))
    def S(s):
        return T(R(s))

    fix_TR = {
        "I": 4096,
        "T": count_fixed(T),
        "R": count_fixed(R),
        "S": count_fixed(S),
    }
    ranks_TR = {
        "++": (fix_TR["I"] + fix_TR["T"] + fix_TR["R"] + fix_TR["S"]) // 4,
        "+-": (fix_TR["I"] + fix_TR["T"] - fix_TR["R"] - fix_TR["S"]) // 4,
        "-+": (fix_TR["I"] - fix_TR["T"] + fix_TR["R"] - fix_TR["S"]) // 4,
        "--": (fix_TR["I"] - fix_TR["T"] - fix_TR["R"] + fix_TR["S"]) // 4,
    }

    out = {
        "independent_coordinate_ranks": ranks_ind,
        "transpose_RC_ranks": ranks_TR,
        "proposed": [1056, 1024, 1024, 992],
        "TR_matches_proposed": ranks_TR == {"++": 1056, "+-": 1024, "-+": 1024, "--": 992},
        "python_version": f"{sys.version_info.major}.{sys.version_info.minor}",
    }
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
