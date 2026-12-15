"""Full-jitter backoff, per-model RetryBudget, and prompt-cache break-even helpers from Chapters 4 and 11 of Running LLM Apps in Production."""

from __future__ import annotations

import random
import threading
import time
from collections import defaultdict
from dataclasses import dataclass


@dataclass(frozen=True)
class RetryPolicy:
    max_attempts: int = 3
    base_s: float = 0.5
    cap_s: float = 8.0


def full_jitter_backoff(policy: RetryPolicy, attempt: int, rng: random.Random | None = None) -> float:
    """Compute uniform full-jitter sleep in [0, min(cap_s, base_s * 2**(attempt-1))]."""
    generator = rng or random
    ceiling = min(policy.cap_s, policy.base_s * (2 ** (attempt - 1)))
    return generator.uniform(0.0, ceiling)


class RetryBudget:
    """Enforce a per-model retry ceiling (default 10% of clock-minute requests) to stop retry storms."""

    def __init__(self, *, ratio: float = 0.10, now_fn=time.monotonic) -> None:
        self._ratio = ratio
        self._now = now_fn
        self._lock = threading.Lock()
        self._minute: dict[str, int] = {}
        self._requests: dict[str, int] = defaultdict(int)
        self._retries: dict[str, int] = defaultdict(int)

    def _roll(self, model: str) -> None:
        minute = int(self._now() // 60)
        if self._minute.get(model) != minute:
            self._minute[model] = minute
            self._requests[model] = 0
            self._retries[model] = 0

    def note_request(self, model: str) -> None:
        with self._lock:
            self._roll(model)
            self._requests[model] += 1

    def can_retry(self, model: str) -> bool:
        """Consume one retry slot if within the model's per-minute ratio budget."""
        with self._lock:
            self._roll(model)
            allowance = int(self._requests[model] * self._ratio)
            if self._retries[model] >= allowance:
                return False
            self._retries[model] += 1
            return True


def cache_break_even_hit_rate(read_multiplier: float = 0.10, write_multiplier: float = 1.25) -> float:
    """Return minimum hit rate h where cached prefix cost equals uncached cost."""
    savings_per_hit = 1.0 - read_multiplier
    write_premium = write_multiplier - 1.0
    return write_premium / (savings_per_hit + write_premium)
