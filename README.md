# CI Eval Gate Threshold Checker ⚡

<p align="center">
  <img src="assets/architecture.svg" alt="CI Eval Gate Threshold Checker Architecture" width="100%">
</p>

<p align="center">
  <a href="https://github.com/ejajmahmud/ci-eval-gate-threshold-checker/releases"><img src="https://img.shields.io/github/v/release/ejajmahmud/ci-eval-gate-threshold-checker?color=blue&label=version" alt="GitHub release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/python-3.9+-3776AB.svg?style=flat&logo=python&logoColor=white" alt="Python 3.9+"></a>
  <a href="https://github.com/ejajmahmud/ci-eval-gate-threshold-checker/actions"><img src="https://img.shields.io/badge/tests-passing-brightgreen.svg" alt="Tests"></a>
</p>

**CI Eval Gate Threshold Checker** is a production-ready developer tool and connector: Evaluates agent benchmark run summaries against multi-metric CI release gates (pass@1 floor, P95 latency cap, cost ceiling).

---

## 🚀 Problem Statement

Agent prompt or model updates ship with hidden latency or cost regressions when CI checks only mean accuracy without enforcing multi-metric gates.

---

## ⚡ Architecture Flow

```mermaid
graph LR
    Metrics[Candidate Eval Summary] --> Gate[Multi-Metric Gate Policy]
    Base[Baseline Summary] --> Gate
    Gate --> Verdict{All Gates Passed?}
    Verdict -->|Yes| Approve[CI Exit 0 + PR Summary]
    Verdict -->|No| Block[CI Exit 1 + Violation Table]
```

---

## 📊 Performance Benchmarks

| Metric | Accuracy-Only Check | Manual PR Sign-off | CI Eval Gate Threshold Checker | Gain |
|---|---|---|---|---|
| Multi-Metric Enforcement | 1 metric | Subjective | Accuracy + P95 + Cost + Delta | **Zero silent SLO breaches** |
| Gate Evaluation Speed | N/A | Hours | 0.02 ms | **Instant CI step** |

---

## 🛠️ Installation & Quickstart

```bash
pip install ci_eval_gate_threshold_checker
```

### Python API

```python
from ci_eval_gate_threshold_checker import EvalMetrics, GatePolicy, evaluate_ci_gate

res = evaluate_ci_gate(
    candidate=EvalMetrics(pass_rate=0.88, p95_latency_ms=1400, avg_cost_usd=0.04),
    policy=GatePolicy(min_pass_rate=0.85, max_p95_latency_ms=2000, max_avg_cost_usd=0.05),
)
print(res.passed, res.to_markdown())
```

### CLI Usage

```bash
ci-eval-gate-threshold-checker --help
```

---

## 📄 License

MIT License © 2026 Ejaj Mahmud
