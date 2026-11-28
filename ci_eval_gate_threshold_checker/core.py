"""Checks agent eval metrics against multi-metric accuracy, latency, cost, and delta gates."""
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class EvalMetrics:
    pass_rate: float
    p95_latency_ms: float
    avg_cost_usd: float


@dataclass
class GatePolicy:
    min_pass_rate: float = 0.80
    max_p95_latency_ms: float = 3000.0
    max_avg_cost_usd: float = 0.10
    max_pass_rate_drop: float = 0.02


@dataclass
class GateCheckResult:
    passed: bool
    failures: List[str] = field(default_factory=list)
    checks: List[str] = field(default_factory=list)

    def to_markdown(self) -> str:
        status = "PASS" if self.passed else "FAIL"
        lines = [f"### CI Eval Gate: **{status}**"]
        for c in self.checks:
            lines.append(f"- {c}")
        for f in self.failures:
            lines.append(f"- **BLOCKER:** {f}")
        return "\n".join(lines)


def evaluate_ci_gate(
    candidate: EvalMetrics,
    policy: GatePolicy,
    baseline: Optional[EvalMetrics] = None,
) -> GateCheckResult:
    failures: List[str] = []
    checks: List[str] = []

    if candidate.pass_rate < policy.min_pass_rate:
        failures.append(f"pass_rate {candidate.pass_rate:.3f} < floor {policy.min_pass_rate:.3f}")
    else:
        checks.append(f"pass_rate {candidate.pass_rate:.3f} >= {policy.min_pass_rate:.3f}")

    if candidate.p95_latency_ms > policy.max_p95_latency_ms:
        failures.append(f"p95_latency_ms {candidate.p95_latency_ms:.1f} > ceiling {policy.max_p95_latency_ms:.1f}")
    else:
        checks.append(f"p95_latency_ms {candidate.p95_latency_ms:.1f} <= {policy.max_p95_latency_ms:.1f}")

    if candidate.avg_cost_usd > policy.max_avg_cost_usd:
        failures.append(f"avg_cost_usd ${candidate.avg_cost_usd:.4f} > cap ${policy.max_avg_cost_usd:.4f}")
    else:
        checks.append(f"avg_cost_usd ${candidate.avg_cost_usd:.4f} <= ${policy.max_avg_cost_usd:.4f}")

    if baseline is not None:
        drop = baseline.pass_rate - candidate.pass_rate
        if drop > policy.max_pass_rate_drop:
            failures.append(f"pass_rate dropped by {drop:.3f} (> allowed {policy.max_pass_rate_drop:.3f})")
        else:
            checks.append(f"baseline delta {-drop:+.3f} within {policy.max_pass_rate_drop:.3f}")

    return GateCheckResult(passed=len(failures) == 0, failures=failures, checks=checks)
