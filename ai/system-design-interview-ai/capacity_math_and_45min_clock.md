# System Design Interview for AI-Era Engineers — Companion Reference

Standalone pacing, capacity estimation, and L4/L5/L6 trade-off templates from [*System Design Interview for AI-Era Engineers*](https://www.amazon.com/dp/B0HW2K1LLJ).

## 1. The 45-Minute Interview Clock

| Window | Phase | Concrete Output |
|---|---|---|
| `0:00 – 5:00` | Clarify & Scope | Lock 3 core user flows + 4 NFR targets (traffic, latency, consistency, cost ceiling) |
| `5:00 – 11:00` | Capacity Math | Peak QPS (`3x` avg), RAM, vector index memory (`float32` vs `int8`), daily token COGS |
| `11:00 – 18:00` | API & Data Model | Core endpoints, idempotency keys, partition/shard keys |
| `18:00 – 33:00` | High-Level Design | Trace write, read, and SSE/streaming paths end-to-end |
| `33:00 – 45:00` | Deep Dives & Wrap-Up | Hot keys, circuit breakers, and explicit L4/L5/L6 trade-offs |

## 2. Minute-7 AI Capacity & Vector RAM Cheat Sheet

- **Raw vector memory:** `N_chunks × dims × 4 bytes` (`float32`). Scalar `int8` quantization cuts raw vector RAM **4x** (`1 byte/dim`), and HNSW graph overhead adds ~`1.3x–1.5x` on top.
  - *Example (200M chunks, 1,536 dims):* `1.23 TB` raw `float32` (`~1.6 TB` with HNSW) → `307.2 GB` raw `int8` (`~400 GB` total).
- **Daily LLM inference COGS:** `queries/day × ((input_tokens × $/1M_in) + (output_tokens × $/1M_out)) / 1,000,000`.
  - Pair **semantic caching** (20–30% hit rate) with **tiered model routing** (70% fast tier, 30% flagship) to cut daily spend by ~65–70% without hurting P95 quality.
- **Streaming TTFT budget (`< 1.0s P95`):** Keep auth + hybrid retrieval + rerank inside `100 ms` so the first SSE token reaches the client before `1,000 ms`.
- **Agent loop guardrails:** Enforce `max_steps=12`, per-run cost ceiling (e.g., `$0.30/run`), and isolated egress sandboxes for untrusted tool calls.
