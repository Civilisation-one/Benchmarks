#!/usr/bin/env python3
"""Deterministic harmonic-oscillator reference for TLT-TIME-003.

Uses velocity-Verlet integration and compares against the analytic solution.
No TLT-specific dynamics are introduced. Run:
    python scientific/tlt-time-003/oscillator_reference.py
"""
from __future__ import annotations

import json
import math
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class Config:
    mass: float = 1.0
    omega: float = 1.0
    x0: float = 1.0
    p0: float = 0.0
    dt: float = 0.01
    steps: int = 10000


def energy(x: float, p: float, cfg: Config) -> float:
    return p * p / (2.0 * cfg.mass) + 0.5 * cfg.mass * cfg.omega**2 * x * x


def acceleration(x: float, cfg: Config) -> float:
    return -(cfg.omega**2) * x


def verlet_step(x: float, p: float, cfg: Config) -> tuple[float, float]:
    half_p = p + 0.5 * cfg.mass * acceleration(x, cfg) * cfg.dt
    next_x = x + (half_p / cfg.mass) * cfg.dt
    next_p = half_p + 0.5 * cfg.mass * acceleration(next_x, cfg) * cfg.dt
    return next_x, next_p


def integrate(x: float, p: float, cfg: Config, steps: int) -> tuple[float, float]:
    for _ in range(steps):
        x, p = verlet_step(x, p, cfg)
    return x, p


def analytic(t: float, cfg: Config) -> tuple[float, float]:
    amplitude = math.sqrt(
        cfg.x0**2 + (cfg.p0 / (cfg.mass * cfg.omega)) ** 2
    )
    phase = math.atan2(
        -cfg.p0 / (cfg.mass * cfg.omega), cfg.x0
    )
    angle = cfg.omega * t + phase
    x = amplitude * math.cos(angle)
    p = -cfg.mass * cfg.omega * amplitude * math.sin(angle)
    return x, p


def run(cfg: Config = Config()) -> dict:
    if cfg.mass <= 0 or cfg.omega <= 0 or cfg.dt <= 0 or cfg.steps <= 0:
        raise ValueError("mass, omega, dt, and steps must be positive")

    e0 = energy(cfg.x0, cfg.p0, cfg)
    x, p = integrate(cfg.x0, cfg.p0, cfg, cfg.steps)
    final_time = cfg.dt * cfg.steps
    xa, pa = analytic(final_time, cfg)
    e_final = energy(x, p, cfg)

    # Time-reversal check: reverse momentum at the endpoint, then evolve
    # forward for the same duration. The recovered state is (x0, -p0).
    xr, pr = integrate(x, -p, cfg, cfg.steps)
    position_return_error = abs(xr - cfg.x0)
    momentum_return_error = abs(pr + cfg.p0)

    return {
        "benchmark": "TLT-TIME-003A",
        "model": "one-dimensional harmonic oscillator",
        "status": "REFERENCE_RUN_OUTPUT",
        "config": asdict(cfg),
        "initial_energy": e0,
        "final_energy": e_final,
        "relative_energy_error": abs(e_final - e0) / max(abs(e0), 1e-300),
        "analytic_final_state": {"x": xa, "p": pa},
        "numerical_final_state": {"x": x, "p": p},
        "final_state_absolute_error": {
            "x": abs(x - xa),
            "p": abs(p - pa),
        },
        "time_reversal_return_error": {
            "x_vs_initial_x": position_return_error,
            "p_vs_negative_initial_p": momentum_return_error,
        },
        "interpretation": (
            "Classical reference calculation only; not evidence for TLT. "
            "Compare errors against preregistered tolerances."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
