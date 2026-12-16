#!/usr/bin/env python3
"""TLT-TIME-003B: reversible free streaming with declared spatial coarse-graining.

Standard-library-only reference model. This is a pedagogical Hamiltonian
reference, not a TLT-specific prediction and not a model of an interacting gas.
"""
from __future__ import annotations

import json
import math
import random
from typing import Iterable

SEED = 20261216
PARTICLES = 50_000
SPATIAL_BINS = 32
OBSERVATION_STEPS = (0, 1, 2, 4, 8, 16, 32)
REVERSAL_STEPS = 32


def periodic_distance(a: float, b: float) -> float:
    """Shortest distance on a unit-periodic coordinate."""
    return abs((a - b + 0.5) % 1.0 - 0.5)


def spatial_entropy(values: Iterable[float], bins: int, count: int) -> tuple[float, int]:
    """Shannon entropy of the declared binned spatial marginal, in nats."""
    histogram = [0] * bins
    for value in values:
        index = min(bins - 1, int((value % 1.0) * bins))
        histogram[index] += 1
    occupied = sum(number > 0 for number in histogram)
    entropy = 0.0
    for number in histogram:
        if number:
            probability = number / count
            entropy -= probability * math.log(probability)
    return entropy, occupied


def evolve(x: list[float], velocity: list[float], steps: int) -> list[float]:
    """Exact free-streaming update on a unit ring: x <- (x + v) mod 1."""
    return [(position + steps * speed) % 1.0
            for position, speed in zip(x, velocity)]


def run() -> dict:
    rng = random.Random(SEED)
    # Initially all particles occupy the left quarter; velocities are uniform
    # over [-1/2, 1/2). The ensemble is a reproducible Monte Carlo sample.
    x_initial = [0.25 * rng.random() for _ in range(PARTICLES)]
    velocity = [rng.random() - 0.5 for _ in range(PARTICLES)]

    observations = []
    for step in OBSERVATION_STEPS:
        positions = evolve(x_initial, velocity, step)
        entropy, occupied = spatial_entropy(positions, SPATIAL_BINS, PARTICLES)
        observations.append({
            "steps": step,
            "spatial_coarse_entropy_nats": entropy,
            "occupied_spatial_bins": occupied,
        })

    # Loschmidt-style reversal: reverse every velocity and evolve for the
    # same duration. The recovered state is (x_initial, -velocity).
    forward_positions = evolve(x_initial, velocity, REVERSAL_STEPS)
    reversed_velocity = [-speed for speed in velocity]
    recovered_positions = evolve(forward_positions, reversed_velocity, REVERSAL_STEPS)
    max_position_return_error = max(
        periodic_distance(a, b) for a, b in zip(recovered_positions, x_initial)
    )
    max_velocity_reversal_error = max(
        abs(a - b) for a, b in zip(reversed_velocity, [-v for v in velocity])
    )

    # Equal-weight particle identities are preserved by the bijective update.
    # ln(N) is the discrete label-ensemble entropy, NOT continuum Gibbs entropy.
    return {
        "benchmark_id": "TLT-TIME-003B",
        "status": "REFERENCE_EXECUTION_PENDING",
        "model": "one-dimensional free streaming on a unit-periodic ring",
        "seed": SEED,
        "particle_count": PARTICLES,
        "initial_position_support": [0.0, 0.25],
        "velocity_support": [-0.5, 0.5],
        "spatial_coarse_graining": {
            "bins": SPATIAL_BINS,
            "partition": "equal-width bins on [0, 1)",
            "entropy_definition": "H = -sum_i p_i ln(p_i), in nats",
        },
        "observations": observations,
        "reversal": {
            "steps_forward": REVERSAL_STEPS,
            "steps_after_velocity_reversal": REVERSAL_STEPS,
            "max_periodic_position_return_error": max_position_return_error,
            "max_velocity_reversal_error": max_velocity_reversal_error,
        },
        "information_accounting": {
            "equal_weight_particle_label_entropy_nats": math.log(PARTICLES),
            "interpretation": "Particle identities and exact sampled microstate are retained by the bijective map; this discrete bookkeeping quantity is not continuum Gibbs entropy.",
            "continuum_statement": "The corresponding incompressible Hamiltonian flow preserves fine-grained phase-space density and fine-grained Gibbs entropy under Liouville evolution.",
        },
        "interpretation_limits": [
            "Spatial marginal entropy is resolution-dependent and is not the full phase-space entropy.",
            "The rise is an outcome for this declared initial ensemble, seed, partition, and observation window; it is not a universal monotonicity theorem.",
            "The model is non-interacting free streaming, not an interacting gas or a derivation of TLT.",
            "A coarse observer loses access to correlations; the underlying reversible dynamics do not destroy them.",
            "No PASS/FAIL threshold has been preregistered; formal acceptance remains INCONCLUSIVE.",
        ],
        "acceptance": "INCONCLUSIVE",
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
