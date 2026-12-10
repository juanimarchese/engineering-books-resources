# RAG That Actually Works

Companion diagnosis and evaluation checklists from *RAG That Actually Works* ([Amazon](https://www.amazon.com/dp/B0HR13XGY3)).

## 9-Stage Failure Diagnosis Checklist (Appendix A)

Write down the exact evidence quote in the source document, then stop at the first failing stage:
1. Parsed blocks (reading order, tables intact)
2. Passage boundaries (quote + caption/header together)
3. Lane ranks (dense, keyword, identifiers)
4. Fused rank (inside reranker shortlist)
5. Reranked top 5
6. Rewritten query (identifiers + language preserved)
7. Version and access (not superseded; user ACL matches)
8. Context window (evidence not crowded out)
9. Citations (each claim supported by its cited passage)

## Per-Document ACL Leak Test (Chapter 14)

- Enforce **default deny** (unmapped source permissions -> empty ACL -> matches nobody).
- Require `groups` on every retrieval function across all lanes (dense + keyword).
- Test every persona against canary documents (`CANARY-<TIER>-`) and fail CI on any leak.
