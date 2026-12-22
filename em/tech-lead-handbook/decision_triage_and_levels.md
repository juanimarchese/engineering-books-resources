# Decision Triage & Ownership Levels

Extracted from Chapter 4 of *The Tech Lead Handbook* ([Amazon](https://www.amazon.com/dp/B0HSP4GBMZ)).

## 1. Five-Question Decision Triage

| # | Ask, in order | If yes |
|---|---|---|
| 1 | Could one person undo it within a day, inside one component? | Any engineer decides (Level 1) |
| 2 | Does it change a date, a customer promise, or another team's work? | Write a recommendation for the named decider (Level 4) |
| 3 | Does it stay inside a single component? | Component owner decides and writes why in the PR (Level 2) |
| 4 | Would being wrong cost more than a week of rework? | Tech lead decides within 5 working days, with a record (Level 3) |
| 5 | Has it been open longer than its time box? | It moves up one level today |

*No on question 4? The tech lead decides in the thread by the end of the next working day.*

## 2. Four Decision Levels

1. **ANY ENGINEER** — Reversible within a day, inside one component. Decide, mention it in the PR if helpful, move on.
2. **COMPONENT OWNER** — Stays inside one component, harder to undo. Owner picks and writes why in the PR.
3. **TECH LEAD** — Crosses components or costly to get wrong. One decider, gathers input, writes down what would change their mind.
4. **TECH LEAD PLUS** — Crosses teams, moves dates, or changes a customer promise. Tech lead prepares recommendation; responsibility map names the decider.

## 3. Decision Time Boxes

- **Levels 1 and 2:** Decide by the end of the next working day.
- **Levels 3 and 4:** Decide within 5 working days; state what evidence would trigger a revisit before starting.
