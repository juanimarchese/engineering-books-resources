# The AI-Augmented Engineering Team

Companion templates from *The AI-Augmented Engineering Team* ([Amazon](https://www.amazon.com/dp/B0HQ4GVNSK)).

## One-Page AI Usage Policy (Chapter 3)

1. **Approved tools:** Anything else goes through platform intake first.
2. **Data classes:**
   - **Class A (Public / OSS / our own docs):** Approved tools only.
   - **Class B (Internal architecture, incidents, unreleased plans):** Approved enterprise tools only.
   - **Class C (PII, payment data, credentials, secrets):** Never in any AI tool; synthetic data only.
3. **Secrets:** Never in a prompt, context file, or session. Rotate the same day if pasted.
4. **Copied code:** If generated code looks copied, do not merge or rewrite to hide it; legal decides.
5. **Disclosure:** Label every PR agent-assisted (`yes` / `no`) to route review, not blame.
6. **Ownership:** You own what you merge.
7. **Mistakes:** Report within one hour; reporting is never disciplinary.
8. **Changes:** Reviewed quarterly and published as a new version.

## 10-Point Review Checklist for Generated Code (Chapter 6)

1. Description in the author's words.
2. Matches the spec (no drift into unrelated files).
3. Tests fail without the change.
4. Boundaries tested: empty, duplicate, retry, midnight, time zones.
5. No unrequested tidy-ups.
6. No weakened tests (deleted assertions, loosened checks, skips).
7. Errors not swallowed (catch-alls, silent defaults, blind retries).
8. New dependencies justified.
9. Repo conventions for time, money, and logging followed.
10. No secrets or real customer data in fixtures.
