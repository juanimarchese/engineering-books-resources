# Evals for LLM Apps — Companion Patterns

Companion code and eval design checklist for [**Evals for LLM Apps**](https://www.amazon.com/dp/B0HN1JP9ZS).

## Core Principle
> **Unit tests test your plumbing; evals measure the water.**

## Included Patterns
- `pass_rate_eval.py`: Repeatable multi-trial eval harness comparing pass rate against a threshold (handling non-determinism and open outputs).
- `checklist.md`: Policy & regression eval checklist.
