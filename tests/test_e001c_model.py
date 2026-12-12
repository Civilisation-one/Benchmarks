import argparse
import pathlib
import sys
import unittest
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from e001c_model import run


class E001CTest(unittest.TestCase):
    def setUp(self):
        self.args = argparse.Namespace(
            initial_state=[-1.0, 0.25, 1.5], alpha=0.2, beta=0.7,
            c0=1.0, max_steps=200, tolerance=1e-12, perturbation=0.8,
        )

    def test_all_numerical_acceptance_checks_pass(self):
        result = run(self.args)
        self.assertEqual(result["overall_numerical_status"], "PASS")
        self.assertTrue(all(result["checks"].values()))

    def test_consensus_metric_is_non_degenerate(self):
        result = run(self.args)
        self.assertAlmostEqual(
            result["consensus"]["metric"]["minimum_distance"],
            np.sqrt(2.0 / 3.0), places=10
        )

    def test_perturbation_changes_metric_and_recovers(self):
        result = run(self.args)
        self.assertTrue(result["checks"]["perturbation_changes_metric"])
        self.assertTrue(result["checks"]["recovery_returns_to_consensus_metric"])


if __name__ == "__main__":
    unittest.main()
