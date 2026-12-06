# Production Agent Readiness Checklist

- [ ] Every `while` loop has an explicit `max_steps`, wall-clock timeout, and cost budget.
- [ ] Every write/payment/external-mutation tool requires an `idempotency_key`.
- [ ] Human-in-the-loop approvals persist state to durable storage (DB/queue), never process memory.
- [ ] Retries are safe across partial tool execution.
- [ ] Unrecoverable or over-budget runs escalate cleanly to a human queue.
