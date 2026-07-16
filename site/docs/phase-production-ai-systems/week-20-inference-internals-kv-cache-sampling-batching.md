---
sidebar_position: 1
---

# Week 20 — Inference Internals: KV Cache, Sampling, Batching

**Difficulty:** ★★★☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build deliverable: take nanoGPT or small open-weights model (Llama 3 1B, Qwen 2.5 0.5B); implement every inference optimization from scratch
- (1) KV cache — measure speedup vs no-cache; the single most important inference optimization
- (2) All sampling techniques: greedy, top-k, top-p (nucleus), min-p, temperature, repetition penalty, frequency penalty
- (3) Batched inference with padding masks; understand why padding wastes compute
- (4) Early stopping on EOS token
- (5) Basic continuous batching where new sequences join while others generate
- Measure tokens/sec at batch 1, 4, 16, 64 — feel the throughput-vs-latency curve
- Without KV cache, generation is O(n²) per token; with cache, O(n); cache stores K/V projections for prior tokens
- KV cache often DOMINATES inference memory: Llama 3 70B at 32K context ≈ 20GB KV cache per sequence — memory management of KV cache is most of inference engineering
- Prefill (processing prompt) is compute-bound; decode (one token at a time) is memory-bound; different optimization targets — disaggregating them is the 2024-2026 architectural pattern
- Disaggregation in production: Mooncake (Moonshot — separate prefill cluster + decode cluster + KV transfer layer), DistServe (UCSD academic paper that proved the design), NVIDIA Dynamo (NVIDIA's open framework for dynamic prefill/decode disaggregation, scheduler-aware); the operational handbook is Baseten's *Inference Engineering* book
- Sampling temperature: 0 = greedy, 1.0 = unchanged distribution, >1 = more random; min-p (HuggingFace) is the underrated modern default
- Repetition penalty (Keskar et al.): divide logits of recently-generated tokens; hack but works
- Beam search mostly dead for LLMs; sampling won (beam produces robotic deterministic text)
- Continuous batching: vs static (waits for all to finish); processes mixed-length sequences, ejecting finished, inserting new — 3-5x throughput
- PagedAttention (vLLM): treat KV cache as virtual memory pages with paging; avoids fragmentation; LITERALLY Week 8's virtual memory applied to ML
- vAttention (Microsoft Research 2024): alternative using OS-level VM directly; cleaner; possibly the future
- Speculative decoding: small draft model proposes K tokens, big model verifies in parallel, accept matches; 2-3x speedup when draft quality high — covered in detail next week
