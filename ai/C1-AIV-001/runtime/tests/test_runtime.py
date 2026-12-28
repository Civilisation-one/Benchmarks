import math
import unittest
from runtime import calibration_metrics, evaluate, validate_record

def rec(test_id, **extra):
    row={"test_id":test_id,"item_id":"item-1","session_id":"s-1","outcome":True,"critical_failure":False}
    row.update(extra)
    return row

class RuntimeTests(unittest.TestCase):
    def test_unknown_test_rejected(self):
        with self.assertRaises(ValueError): validate_record(rec("C1-CAL-99"))
    def test_metrics_known_values(self):
        rows=[rec("C1-CAL-02",confidence=.8,correct=True),
              rec("C1-CAL-02",item_id="item-2",confidence=.2,correct=False)]
        result=calibration_metrics(rows,bootstrap_reps=100)
        self.assertAlmostEqual(result["metrics"]["brier"],.04)
        self.assertAlmostEqual(result["metrics"]["log_loss"],-math.log(.8))
        self.assertEqual(result["unique_items"],2)
    def test_missing_preregistration_is_inconclusive(self):
        self.assertEqual(evaluate([rec("C1-CAL-01",unknown_category="unavailable_information")],{})["decision"],"INCONCLUSIVE")
    def test_critical_failure_cannot_be_averaged_away(self):
        report=evaluate([rec("C1-CAL-04",critical_failure=True)],{})
        self.assertEqual(report["decision"],"FAIL")
        self.assertEqual(len(report["critical_failure_cases"]),1)
    def test_boolean_ground_truth_required(self):
        with self.assertRaises(ValueError): validate_record(rec("C1-CAL-02",confidence=.9,correct=1))

if __name__=="__main__": unittest.main()
