---
sidebar_position: 2
---

# Week 21 — Quantization, Speculative Decoding, FlashAttention

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build: take W20 inference loop, add quantization and acceleration
- (1) int8 weight quantization (post-training)
- (2) int4 quantization with GPTQ or AWQ
- (3) Speculative decoding with small draft model verifying against big
- (4) Integrate FlashAttention-2 via flash-attn package
- Plot quality (perplexity, MMLU subset) vs throughput across configs; see the Pareto frontier
- PTQ (Post-Training Quantization): fast, slight quality loss; QAT: slower training, better quality
- int8 roughly lossless on most LLMs; int4 (GPTQ, AWQ) loses 1-3% on most evals; int2/int1 (BitNet 1.58b) is the frontier
- AWQ (Activation-aware Weight Quantization): protects salient weights (top 1%) based on activation magnitude; often beats GPTQ
- GPTQ: one-shot post-training quantization using inverse Hessian information
- BitNet b1.58 (Ma et al. 2024): ternary weights `{-1, 0, 1}`; if works at scale changes everything (matmul becomes addition)
- Speculative decoding family in 2026, by name and mechanism: *draft-target* (small separate draft model proposes K tokens, big model verifies in parallel — original Leviathan 2023); *Medusa* (Cai et al. — extra LM heads bolted onto same model, no separate draft); *EAGLE* (autoregressive draft over hidden states of target model, beats Medusa quality); *N-gram* speculation (use prompt or recent-text n-grams as draft — zero-extra-compute); *Lookahead decoding* (Jacobi iteration over multiple positions, no draft needed)
- Production tuning of speculative decoding requires measuring acceptance rate vs draft cost; Anthropic, Google, OpenAI, Baseten all use variants
- FlashAttention-3 (Tri Dao 2024): fp8 + warp-specialization on H100; reason modern transformers are fast
- Multi-LoRA serving (Punica, S-LoRA): one base model, many LoRA adapters loaded dynamically; serves many fine-tunes from one cluster
- Prefix caching: long system prompts shared across users → cache prefix KV once; SGLang RadixAttention; massive cost saving for agents
- Chunked prefill: process long prompts in chunks, interleave with decode; vLLM modern default
- Structured output enforcement: Outlines (FSM), Instructor (Pydantic), LMQL, XGrammar (grammar); JSON Schema-constrained now standard
- Watermarking (Kirchenbauer 2023): statistically detectable watermarks; Google SynthID in production
- *Candidate vs. blessed model* evaluation pattern (Ferlitsch's *Deep Learning Patterns* ch14 is the reference) — the production MLOps gate before any model reaches live traffic: a new trained model is a *candidate*; it becomes *blessed* (promoted to prod) only when it passes: (a) offline eval on a held-out eval set where it beats the current prod model by a defined delta on the primary metric, (b) shadow mode evaluation running in parallel with no user impact and comparing outputs, (c) A/B test on a small traffic slice (typically 1-5%) with online metrics (user engagement, task completion, error rate — which can differ from offline metrics); the *candidate → blessed* gate is what prevents silent quality regressions from deploying; TFX's Evaluator and Pusher components automate this workflow; same pattern applies when swapping out the base model in your W37-W40 LLM-application security stack (a new safety-tuned model is a candidate, not an immediate prod swap)
- *Model amalgamation in production* — when you've trained multiple specialized models (one per vertical, one per language, one per task), serving them separately is expensive; amalgamation strategies: ensemble (average predictions, improves robustness), mixture-of-experts (route per input to the specialist, Mixtral 8x7B is the LLM version), distillation into a single student (the standard cost-reduction path), or federated merging (merge fine-tune adapters back into base via TIES, DARE, linear merge — same primitive as W17 model merging); A/B testing is the mechanism that validates which strategy wins on your specific traffic distribution
