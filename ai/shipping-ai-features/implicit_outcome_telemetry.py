"""Four-outcome implicit telemetry classifier from Chapter 9 of Shipping AI Features."""

from __future__ import annotations


def normalized_levenshtein(a: str, b: str) -> float:
    """Return normalized Levenshtein edit distance in [0.0, 1.0]."""
    if a == b:
        return 0.0
    max_len = max(len(a), len(b))
    if max_len == 0:
        return 0.0
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        curr = [i]
        for j, cb in enumerate(b, start=1):
            cost = 0 if ca == cb else 1
            curr.append(min(curr[-1] + 1, prev[j] + 1, prev[j - 1] + cost))
        prev = curr
    return prev[-1] / max_len


def classify_ai_outcome(
    draft_text: str,
    final_text: str | None,
    regenerated: bool,
    dwell_seconds: float,
    edit_threshold: float = 0.15,
    min_dwell_seconds: float = 3.0,
) -> str:
    """Classify an AI draft interaction into mutually exclusive outcome states."""
    if regenerated:
        return "regenerated"
    if final_text is None:
        return "abandoned"
    if dwell_seconds < min_dwell_seconds:
        return "blind_accept"
    dist = normalized_levenshtein(draft_text, final_text)
    return "kept_clean" if dist <= edit_threshold else "heavy_edit"
