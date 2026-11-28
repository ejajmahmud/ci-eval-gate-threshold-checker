import unittest
from ci_eval_gate_threshold_checker import EvalMetrics, GatePolicy, evaluate_ci_gate


class TestCiEvalGateThresholdChecker(unittest.TestCase):
    def test_gate_passes_and_catches_multi_metric_failures(self):
        pol = GatePolicy(min_pass_rate=0.85, max_p95_latency_ms=2000.0, max_avg_cost_usd=0.05, max_pass_rate_drop=0.03)
        base = EvalMetrics(0.92, 1500.0, 0.04)
        ok = evaluate_ci_gate(EvalMetrics(0.90, 1800.0, 0.045), pol, baseline=base)
        self.assertTrue(ok.passed)
        self.assertIn("PASS", ok.to_markdown())

        bad = evaluate_ci_gate(EvalMetrics(0.86, 2500.0, 0.08), pol, baseline=base)
        self.assertFalse(bad.passed)
        self.assertEqual(len(bad.failures), 3)


if __name__ == "__main__":
    unittest.main()
