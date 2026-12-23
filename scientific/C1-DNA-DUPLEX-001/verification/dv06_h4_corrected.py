#!/usr/bin/env python3
"""Matched-population H4 block-shuffle analysis; Python standard library only."""
from __future__ import annotations
import argparse
import json
import math
import random
from typing import Mapping, Sequence

def validate_inputs(sequences, logp, lengths, reps):
    if len(logp) != 64 or any(len(row) != 64 for row in logp):
        raise ValueError("logp must be a 64x64 matrix")
    if not lengths or any(not isinstance(L, int) or L < 1 for L in lengths):
        raise ValueError("lengths must contain positive integers")
    if reps < 1:
        raise ValueError("reps must be >= 1")
    for name, seq in sequences.items():
        if not name or any(not isinstance(c, int) or c < 0 or c >= 64 for c in seq):
            raise ValueError(f"{name}: codon labels must be integers in [0,63]")
    if any(not math.isfinite(float(x)) for row in logp for x in row):
        raise ValueError("logp entries must be finite")

def block_shuffle_codons(codons: Sequence[int], L: int, rng: random.Random):
    """Shuffle complete L-codon blocks; retain terminal remainder unchanged."""
    if L < 1:
        raise ValueError("L must be >= 1")
    full = len(codons) // L
    if full < 2:
        return list(codons)
    blocks = [list(codons[i*L:(i+1)*L]) for i in range(full)]
    tail = list(codons[full*L:])
    rng.shuffle(blocks)
    return [c for block in blocks for c in block] + tail

def transition_log_likelihood(codons, logp):
    return sum(float(logp[a][b]) for a, b in zip(codons[:-1], codons[1:]))

def eligible_ids(sequences: Mapping[str, Sequence[int]], L: int):
    return sorted(name for name, seq in sequences.items() if len(seq) >= 2*L)

def h4_for_length(sequences, logp, L, reps, seed):
    ids = eligible_ids(sequences, L)
    excluded = len(sequences) - len(ids)
    denominator = sum(len(sequences[name])-1 for name in ids)
    if not ids or denominator <= 0:
        return {"L":L, "status":"INCONCLUSIVE", "eligible_sequences":0,
                "excluded_sequences":excluded, "transitions":0,
                "shuffle_replicates":reps, "seed":seed,
                "reason":"No eligible sequences; requires at least two L-codon blocks."}
    real_by_id = {name: transition_log_likelihood(sequences[name], logp) /
                  (len(sequences[name])-1) for name in ids}
    real_score = sum(transition_log_likelihood(sequences[name], logp)
                     for name in ids) / denominator
    rng = random.Random(seed)
    shuffled_scores = []
    for _ in range(reps):
        total = sum(transition_log_likelihood(
            block_shuffle_codons(sequences[name], L, rng), logp) for name in ids)
        shuffled_scores.append(total / denominator)
    mean_shuffled = sum(shuffled_scores) / reps
    per_sequence_delta = {}
    for j, name in enumerate(ids):
        vals = []
        for r in range(reps):
            local_rng = random.Random(seed + 100000*(j+1) + r)
            shuffled = block_shuffle_codons(sequences[name], L, local_rng)
            vals.append(transition_log_likelihood(shuffled, logp) /
                        (len(sequences[name])-1))
        per_sequence_delta[name] = real_by_id[name] - sum(vals)/reps
    return {"L":L, "status":"COMPUTED", "eligible_sequences":len(ids),
            "eligible_ids":ids, "excluded_sequences":excluded,
            "transitions":denominator, "shuffle_replicates":reps, "seed":seed,
            "ll_real":real_score, "ll_shuffled_mean":mean_shuffled,
            "delta_H4":real_score-mean_shuffled,
            "shuffle_scores":shuffled_scores,
            "per_sequence_delta":per_sequence_delta,
            "weighting":"pooled_by_transition"}

def bootstrap_gene_weighted_ci(per_sequence_delta, reps, seed, alpha=0.05):
    names = sorted(per_sequence_delta)
    if len(names) < 2:
        return {"status":"INCONCLUSIVE",
                "reason":"At least two independent resampling units required."}
    if reps < 1 or not 0 < alpha < 1:
        raise ValueError("invalid bootstrap parameters")
    rng = random.Random(seed)
    n = len(names)
    samples = []
    for _ in range(reps):
        draw = [per_sequence_delta[names[rng.randrange(n)]] for _ in range(n)]
        samples.append(sum(draw)/n)
    samples.sort()
    lo = samples[max(0, int((alpha/2)*reps))]
    hi = samples[min(reps-1, int((1-alpha/2)*reps))]
    return {"status":"COMPUTED", "unit":"independent_sequence_or_gene",
            "replicates":reps, "seed":seed, "alpha":alpha,
            "gene_weighted_mean_delta":sum(per_sequence_delta.values())/n,
            "percentile_ci":[lo,hi]}

def analyse(sequences, logp, lengths, reps, seed, bootstrap_reps=2000):
    validate_inputs(sequences, logp, lengths, reps)
    results = []
    for offset, L in enumerate(lengths):
        result = h4_for_length(sequences, logp, L, reps, seed+offset)
        if result["status"] == "COMPUTED":
            result["gene_weighted_sensitivity"] = bootstrap_gene_weighted_ci(
                result["per_sequence_delta"], bootstrap_reps, seed+10000+offset)
        results.append(result)
    return {"analysis":"DV-06 corrected H4",
            "status":"COMPUTED" if any(x["status"]=="COMPUTED" for x in results)
                     else "INCONCLUSIVE",
            "lengths":list(lengths), "results":results,
            "warning":"H4 is a block-boundary statistic, not proof of a biological interaction length."}

def self_test():
    from collections import Counter
    logp = [[-math.log(64.0) for _ in range(64)] for _ in range(64)]
    seqs = {"gene_A":[i%64 for i in range(90)],
            "gene_B":[(3*i+7)%64 for i in range(75)],
            "short":[1,2,3,4,5]}
    assert eligible_ids(seqs,30) == ["gene_A","gene_B"]
    result = h4_for_length(seqs,logp,30,5,123)
    assert result["eligible_ids"] == ["gene_A","gene_B"]
    assert result["transitions"] == 89+74
    assert result["excluded_sequences"] == 1
    assert len(result["shuffle_scores"]) == 5
    original = list(range(24))+[90,91]
    shuffled = block_shuffle_codons(original,6,random.Random(7))
    internal = Counter((b[i],b[i+1]) for b in
        [original[j:j+6] for j in range(0,24,6)] for i in range(5))
    shuffled_internal = Counter((b[i],b[i+1]) for b in
        [shuffled[j:j+6] for j in range(0,24,6)] for i in range(5))
    assert internal == shuffled_internal
    assert shuffled[-2:] == [90,91]
    a = h4_for_length(seqs,logp,10,7,987)
    b = h4_for_length(seqs,logp,10,7,987)
    assert a["shuffle_scores"] == b["shuffle_scores"]
    assert a["delta_H4"] == b["delta_H4"]
    none = h4_for_length({"tiny":[0]*5},logp,3,2,1)
    assert none["status"] == "INCONCLUSIVE" and none["transitions"] == 0
    both = analyse(seqs,logp,[29,30],3,55,bootstrap_reps=100)
    assert [x["L"] for x in both["results"]] == [29,30]
    return {"status":"PASS","tests":[
        "matched eligible population","fixed transition denominator",
        "within-block transition preservation","terminal remainder preservation",
        "fixed-seed determinism","short-sequence exclusion",
        "gene-level bootstrap availability","joint L=29 and L=30 reporting"],
        "scope":"synthetic software checks only; no biological inference"}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        print(json.dumps(self_test(),indent=2,sort_keys=True))
    else:
        parser.error("Use --self-test; biological input pipeline is intentionally not implicit.")

if __name__ == "__main__":
    main()
