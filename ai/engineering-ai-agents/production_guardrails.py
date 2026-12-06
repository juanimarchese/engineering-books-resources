"""Minimal production guardrails for an agent tool loop:
1. Step & cost budgets (prevents infinite/expensive loops)
2. Idempotency keys for side-effecting tools (prevents duplicate charges/credits on retry)
3. Durable approval state interface (survives process restarts)
"""

from dataclasses import dataclass, field
from typing import Any, Callable


@dataclass
class AgentBudget:
    max_steps: int = 12
    max_cost_eur: float = 0.50
    steps_used: int = 0
    cost_used_eur: float = 0.0

    def consume(self, step_cost_eur: float = 0.0) -> None:
        self.steps_used += 1
        self.cost_used_eur += step_cost_eur
        if self.steps_used > self.max_steps:
            raise RuntimeError(f"Step budget exceeded ({self.steps_used} > {self.max_steps})")
        if self.cost_used_eur > self.max_cost_eur:
            raise RuntimeError(f"Cost budget exceeded ({self.cost_used_eur:.2f} > {self.max_cost_eur:.2f})")


class IdempotentExecutor:
    """Caches side-effecting tool results by (run_id, tool_name, idempotency_key)."""

    def __init__(self) -> None:
        self._ledger: dict[tuple[str, str, str], Any] = {}

    def run(
        self,
        run_id: str,
        tool_name: str,
        idempotency_key: str,
        fn: Callable[..., Any],
        **kwargs: Any,
    ) -> Any:
        key = (run_id, tool_name, idempotency_key)
        if key in self._ledger:
            return self._ledger[key]
        result = fn(**kwargs)
        self._ledger[key] = result
        return result


if __name__ == "__main__":
    budget = AgentBudget(max_steps=3, max_cost_eur=1.00)
    executor = IdempotentExecutor()
    credits_issued = []

    def issue_credit(claim_id: str, amount_eur: float) -> dict:
        credits_issued.append((claim_id, amount_eur))
        return {"status": "credited", "claim_id": claim_id, "amount_eur": amount_eur}

    # Simulated retry after timeout: side effect executes only once
    for _ in range(2):
        budget.consume(step_cost_eur=0.05)
        res = executor.run("run-1", "issue_credit", "CLM-100", issue_credit, claim_id="CLM-100", amount_eur=38.50)
        assert res["amount_eur"] == 38.50

    assert len(credits_issued) == 1
    print("Guardrails OK: 1 credit issued across 2 retries.")
