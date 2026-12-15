# The Sustainable Engineer — Companion Templates

Standalone workload audit, deep-work schedule, and capacity-arithmetic boundary scripts from [*The Sustainable Engineer*](https://www.amazon.com/dp/B0HV1PKNBW).

## 1. Five-Day Workload & Fragmentation Audit

Track five consecutive workdays across four buckets:

| Metric | Healthy Target | Warning Threshold |
|---|---|---|
| Total hours / week | `40.0 hr` | `> 48.0 hr` |
| Deep build blocks (`>= 90 min` uninterrupted) | `20.0 hr/wk` | `< 10.0 hr/wk` |
| Recurring syncs + ad-hoc meetings | `<= 7.0 hr/wk` | `> 14.0 hr/wk` |
| Context switches / day (pings, PRs, tabs) | `<= 10/day` | `> 25/day` |
| Weekly sleep debt | `0 hr` | `> 5 hr/wk` |

## 2. The 40-Hour Deep-Work Allocation

- **20 hr:** Morning deep-build blocks (`3 hr` uninterrupted, `WIP <= 2`).
- **10 hr:** PR reviews and async communication in **two daily batch windows** (e.g., `11:30` and `16:00`).
- **7 hr:** Clustered syncs and 1:1s.
- **3 hr:** Fixed weekly AI & fundamentals learning budget (e.g., Friday `09:00–12:00`: `90 min` codebase spike, `60 min` 10-year half-life fundamentals, `30 min` synthesis + feed pruning).

## 3. Capacity-Arithmetic Boundary Script (Mid-Sprint Scope)

When an urgent mid-sprint request lands, replace a blunt "no" or silent "yes" with an A-or-B capacity trade:

> "A 40-hour week holds 20 hours of deep build, 7 hours of syncs, 10 hours of PRs/async, and 3 hours of learning. Adding a 12-hour endpoint by Friday means choosing between two trades:
> **A)** Defer the ledger cleanup to next sprint and ship the endpoint Friday, or
> **B)** Keep the ledger cleanup in scope and deliver the endpoint next Wednesday."
