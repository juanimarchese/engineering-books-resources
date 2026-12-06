"""Minimal threshold-based eval runner for non-deterministic LLM outputs."""

from dataclasses import dataclass
from typing import Callable


@dataclass
class EvalResult:
    passed: int
    total: int
    threshold: float

    @property
    def pass_rate(self) -> float:
        return self.passed / self.total if self.total else 0.0

    @property
    def ok(self) -> bool:
        return self.pass_rate >= self.threshold


def run_eval(
    cases: list[str],
    predict: Callable[[str], str],
    grade: Callable[[str, str], bool],
    trials_per_case: int = 1,
    threshold: float = 0.90,
) -> EvalResult:
    passed = 0
    total = len(cases) * trials_per_case
    for case in cases:
        for _ in range(trials_per_case):
            output = predict(case)
            if grade(case, output):
                passed += 1
    return EvalResult(passed=passed, total=total, threshold=threshold)


if __name__ == "__main__":
    sample_cases = ["Broken lamp delivery", "Damaged item on arrival"]
    res = run_eval(
        cases=sample_cases,
        predict=lambda q: "You have 14 days from delivery to report damage.",
        grade=lambda q, out: "14 days" in out and "30 days" not in out,
        trials_per_case=5,
        threshold=0.90,
    )
    assert res.ok
    print(f"Eval OK: {res.passed}/{res.total} ({res.pass_rate:.0%}) >= {res.threshold:.0%}")
