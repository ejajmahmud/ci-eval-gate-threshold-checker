"""CLI for CI Eval Gate Threshold Checker."""
import argparse
import json
import sys
from .core import EvalMetrics, GatePolicy, evaluate_ci_gate


def main():
    parser = argparse.ArgumentParser(description="Check agent eval metrics against CI release gates")
    parser.add_argument("--pass-rate", type=float, default=0.90)
    parser.add_argument("--p95-ms", type=float, default=1200.0)
    parser.add_argument("--cost", type=float, default=0.03)
    args = parser.parse_args()

    res = evaluate_ci_gate(EvalMetrics(args.pass_rate, args.p95_ms, args.cost), GatePolicy())
    print(json.dumps({"passed": res.passed, "failures": res.failures}, indent=2))
    if not res.passed:
        sys.exit(1)


if __name__ == "__main__":
    main()
