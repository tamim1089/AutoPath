---
sidebar_position: 2
---

# Week 16 — Architecture Variants: RoPE, MoE, Sliding Window, Mamba

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build deliverable: take your W15 nanoGPT; add (1) Rotary Position Embeddings (RoPE) instead of sinusoidal — see better extrapolation; (2) Grouped-Query Attention (GQA) — reduce KV cache size by 4-8x; (3) Mixture of Experts (MoE) with simple top-2 routing — see per-token sparsity; (4) sliding window attention; (5) RMSNorm instead of LayerNorm
- Train each variant on the same data; compare loss curves and inference speed
- RoPE (Rotary Position Embedding, Su et al. 2021): rotates Q and K by position-dependent angles in pairs of dimensions; extrapolates to longer contexts; LLaMA, Mistral, Qwen, GPT-NeoX, DeepSeek all use it
- GQA (Grouped-Query Attention): share K/V across groups of query heads; LLaMA 2 70B uses 8-group GQA; cuts KV cache by 4-8x for inference (huge cost saving)
- MQA (Multi-Query Attention): extreme of GQA, one K/V head shared by all query heads
- MoE (Mixture of Experts): only K of N experts fire per token (typically 2 of 8 or 8 of 64); routing via gating network; sub-linear compute scaling with parameters — THE frontier scaling lever in 2024-2026
- Mixtral, DeepSeek-V3, GPT-4 (rumored), Qwen2.5-MoE, Grok-1 — all MoE
- MoE load balancing: auxiliary loss to prevent collapse to one expert; aux-loss-free MoE (DeepSeek-V3) is the new approach
- Sliding window attention (Mistral): attend only to local window (e.g., 4K of 32K context); O(n*w) instead of O(n²); combined with attention sinks for stability
- Attention sinks: keep first few tokens always attended to globally; prevents distribution shift at boundary
- State-space models (Mamba, Mamba-2): linear-time alternative to attention via selective state-spaces; AI21 Jamba in production; different paradigm — RNN-like but parallelizable
- Hybrid architectures (Jamba, Zamba): mix Mamba and attention blocks; best of both worlds
- Linear/sub-quadratic attention (RWKV, Hyena, StripedHyena): mostly research; informative
- FlashAttention-2 / FlashAttention-3 (Tri Dao): memory-IO-aware attention implementation; the reason modern transformers are fast on H100/H200; uses fp8 + warp-specialization on H100
- xFormers (Meta) — memory-efficient attention blocks; preceded FlashAttention
- Liger Kernels (LinkedIn): fused Triton kernels for transformer training; 20%+ throughput, 60% less memory; drop-in for HF Trainer
- TransformerEngine (NVIDIA): fp8 training/inference primitives; half memory, 2x throughput on H100+
- Megablocks: efficient MoE training kernels
- By end of week: read any 2024-2026 model release card and parse its architecture in 5 minutes
