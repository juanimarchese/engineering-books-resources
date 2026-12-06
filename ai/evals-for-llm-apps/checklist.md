# LLM Eval Pipeline Checklist

- [ ] Golden dataset reflects real production traffic (including edge cases and stale-doc traps).
- [ ] Graders are layered: deterministic code checks first, LLM-as-judge or human review only where needed.
- [ ] Non-deterministic features are measured as a pass rate over `N` trials against an explicit threshold.
- [ ] Eval suite runs on prompt changes, model upgrades, and knowledge-base updates.
