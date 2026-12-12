#!/usr/bin/env python3
"""E001-C: state-dependent interaction-network metric demonstration.

Requires Python 3.10+ and NumPy. This is a numerical model, not a physical
spacetime simulation and not a derivation from canonical Thin Line Theory.
"""
from __future__ import annotations
import argparse
import json
import math
import platform
from pathlib import Path
import numpy as np


def conductance_laplacian(x: np.ndarray, beta: float, c0: float):
    n = len(x)
    C = np.zeros((n, n), dtype=float)
    for i in range(n):
        for j in range(i + 1, n):
            value = c0 * math.exp(-beta * float(x[i] - x[j]) ** 2)
            C[i, j] = C[j, i] = value
    L = np.diag(C.sum(axis=1)) - C
    return C, L


def resistance_metric(x: np.ndarray, beta: float, c0: float):
    C, L = conductance_laplacian(x, beta, c0)
    eigenvalues = np.linalg.eigvalsh(L)
    if np.count_nonzero(eigenvalues > 1e-10) != len(x) - 1:
        raise ValueError("Interaction graph is disconnected; resistance metric undefined.")
    L_plus = np.linalg.pinv(L, hermitian=True)
    D = np.zeros_like(C)
    for i in range(len(x)):
        for j in range(i + 1, len(x)):
            e = np.zeros(len(x))
            e[i], e[j] = 1.0, -1.0
            resistance = float(e @ L_plus @ e)
            if resistance <= 0 or not math.isfinite(resistance):
                raise ValueError("Non-positive or non-finite effective resistance.")
            D[i, j] = D[j, i] = math.sqrt(resistance)
    return C, L, eigenvalues, D


def consensus_trajectory(x0, alpha, max_steps, tolerance):
    x = np.array(x0, dtype=float)
    history = [x.copy()]
    for _ in range(max_steps):
        x = x + alpha * (np.sum(x) - len(x) * x)
        history.append(x.copy())
        if np.max(np.abs(x - np.mean(x))) < tolerance:
            break
    return np.asarray(history)


def metric_summary(D):
    pairs = [float(D[0, 1]), float(D[0, 2]), float(D[1, 2])]
    a, b, c = pairs
    return {
        "distances_01_02_12": pairs,
        "minimum_distance": min(pairs),
        "maximum_distance": max(pairs),
        "minimum_triangle_slack": min(a+b-c, a+c-b, b+c-a),
        "symmetric": bool(np.allclose(D, D.T, atol=1e-10)),
        "zero_diagonal": bool(np.allclose(np.diag(D), 0.0, atol=1e-10)),
        "strictly_positive_off_diagonal": bool(min(pairs) > 0.0),
    }


def state_summary(x, beta, c0):
    C, L, eig, D = resistance_metric(x, beta, c0)
    n = len(x)
    conductances = [float(C[i, j]) for i in range(n) for j in range(i+1, n)]
    return {
        "state": [float(v) for v in x],
        "conductances_upper_triangle": conductances,
        "laplacian_eigenvalues": [float(v) for v in eig],
        "metric": metric_summary(D),
    }


def run(args):
    x0 = np.asarray(args.initial_state, dtype=float)
    if len(x0) != 3:
        raise ValueError("The first E001-C implementation is restricted to exactly 3 nodes.")
    if not (0.0 < args.alpha < 2.0/3.0):
        raise ValueError("For three-node complete-graph consensus require 0 < alpha < 2/3.")
    if args.beta <= 0 or args.c0 <= 0:
        raise ValueError("beta and c0 must be positive.")

    history = consensus_trajectory(x0, args.alpha, args.max_steps, args.tolerance)
    x_star = history[-1]
    initial = state_summary(x0, args.beta, args.c0)
    consensus = state_summary(x_star, args.beta, args.c0)
    fixed = state_summary(np.zeros(3), 0.0, args.c0)
    shuffled = state_summary(x0[[1, 2, 0]], args.beta, args.c0)

    perturbed = x_star.copy()
    perturbed[0] += args.perturbation
    perturb_summary = state_summary(perturbed, args.beta, args.c0)
    recovery = consensus_trajectory(perturbed, args.alpha, args.max_steps, args.tolerance)
    recovered = state_summary(recovery[-1], args.beta, args.c0)

    D_consensus = np.asarray(consensus["metric"]["distances_01_02_12"])
    D_perturbed = np.asarray(perturb_summary["metric"]["distances_01_02_12"])
    D_recovered = np.asarray(recovered["metric"]["distances_01_02_12"])
    checks = {
        "initial_graph_connected": bool(np.count_nonzero(np.asarray(initial["laplacian_eigenvalues"]) > 1e-10) == 2),
        "consensus_graph_connected": bool(np.count_nonzero(np.asarray(consensus["laplacian_eigenvalues"]) > 1e-10) == 2),
        "initial_metric_axioms_numerically_pass": bool(initial["metric"]["strictly_positive_off_diagonal"] and initial["metric"]["symmetric"] and initial["metric"]["zero_diagonal"] and initial["metric"]["minimum_triangle_slack"] >= -1e-10),
        "consensus_metric_axioms_numerically_pass": bool(consensus["metric"]["strictly_positive_off_diagonal"] and consensus["metric"]["symmetric"] and consensus["metric"]["zero_diagonal"] and consensus["metric"]["minimum_triangle_slack"] >= -1e-10),
        "nondegenerate_at_consensus": bool(consensus["metric"]["minimum_distance"] > 0),
        "perturbation_changes_metric": bool(not np.allclose(D_consensus, D_perturbed, atol=1e-9)),
        "recovery_returns_to_consensus_metric": bool(np.allclose(D_consensus, D_recovered, atol=1e-9)),
        "state_dependent_metric_differs_from_initial_metric": bool(not np.allclose(np.asarray(initial["metric"]["distances_01_02_12"]), D_consensus, atol=1e-9)),
    }
    return {
        "experiment": "TLT-BENCH-E001-C",
        "model": "three-node state-dependent interaction-network metric",
        "status": "EXECUTED_LOCAL_NUMERICAL_DEMONSTRATION",
        "interpretation_limit": "A pass validates this chosen graph model and numerical implementation only; it does not establish physical space-time emergence or derive the model from Thin Line Theory.",
        "environment": {"python": platform.python_version(), "numpy": np.__version__, "platform": platform.platform()},
        "parameters": {"alpha": args.alpha, "beta": args.beta, "c0": args.c0, "initial_state": x0.tolist(), "max_steps": args.max_steps, "convergence_tolerance": args.tolerance, "perturbation_amplitude": args.perturbation},
        "consensus": {"iterations": len(history)-1, **consensus},
        "initial": initial,
        "fixed_conductance_control": fixed,
        "shuffled_state_control": shuffled,
        "perturbation": {"state": perturbed.tolist(), "summary": perturb_summary, "recovery_iterations": len(recovery)-1, "recovered": recovered},
        "checks": checks,
        "overall_numerical_status": "PASS" if all(checks.values()) else "FAIL",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--alpha", type=float, default=0.2)
    parser.add_argument("--beta", type=float, default=0.7)
    parser.add_argument("--c0", type=float, default=1.0)
    parser.add_argument("--initial-state", type=float, nargs=3, default=[-1.0, 0.25, 1.5])
    parser.add_argument("--max-steps", type=int, default=200)
    parser.add_argument("--tolerance", type=float, default=1e-12)
    parser.add_argument("--perturbation", type=float, default=0.8)
    parser.add_argument("--output", type=Path, default=Path("results/E001-C-run-001.json"))
    args = parser.parse_args()
    result = run(args)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["overall_numerical_status"], "output": str(args.output), "checks": result["checks"]}, indent=2))


if __name__ == "__main__":
    main()
