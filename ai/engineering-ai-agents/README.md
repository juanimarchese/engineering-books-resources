# Engineering AI Agents — Companion Patterns

Companion code and production readiness checklist for [**Engineering AI Agents**](https://www.amazon.com/dp/B0HN1JP3YM).

## Core Principle
> **Most agent failures in production are distributed-systems failures with a language model inside.**

## Included Patterns
- `production_guardrails.py`: Idempotency keys for side-effecting tools, step/cost budgets (`max_steps`, `max_cost_eur`), and durable approval state instead of in-memory dictionaries.
- `checklist.md`: Pre-production checklist for agent loops.
