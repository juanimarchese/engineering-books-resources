# Blameless: On-Call, Incident Management and Postmortems for Engineering Teams

Companion checklists from *Blameless* ([Amazon](https://www.amazon.com/dp/B0HTKBR77L)).

## 4-Tier Alert Hygiene Filter (Chapter 3)

Sort every monitor into one of four tiers:

1. **Page now:** Urgent, actionable, user-facing symptom requiring immediate human intervention. Must link to a verified 5-part runbook (symptom, impact, quick triage, safe mitigation, escalation path).
2. **Ticket:** Needs fixing during business hours; never wakes on-call at 02:00.
3. **Daily digest:** Trend worth watching at standup; zero live interrupt.
4. **Delete:** Self-healing noise or redundant check with no runbook owner.

## Four Incident Command Roles (Chapter 6)

Cap the active voice room at **6 responders** and assign four explicit roles:

- **Incident Commander (IC):** Owns severity, safety, and decisions. Never touches a terminal.
- **Operations Lead (Ops):** Directs live technical triage and rollback with `<= 4` SMEs.
- **Communications Lead (Comms):** Posts 15-minute internal heartbeats, 3-line exec briefs, and status-page updates.
- **Scribe:** Logs timestamps, ruled-out hypotheses, and action owners in real time.

## Action-Item Closure Rules (Chapter 10)

1. Cap every postmortem at `<= 4` priority action items.
2. Separate 24-hour mitigations from 14-day/30-day structural guardrails.
3. Require one human owner and a concrete verification test (CI check, unit test, or game-day assertion) before closing.
4. Run a 20-minute closure audit on the first Tuesday of every month.
