---
sidebar_position: 1
---

# Week 15 — Build a Transformer from Scratch

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build deliverable: follow Karpathy's 'Let's build GPT' video; implement a GPT-style decoder from scratch in PyTorch; ~800 lines
- Train on Shakespeare or TinyStories until you get coherent generation
- Then ablate to learn: remove attention (becomes bag-of-words and falls apart), remove positional encoding (loses word order), change head count, change depth, change context length
- Each ablation teaches what a component contributes; don't skip this
- Self-attention is matrix multiplication, TWICE: softmax((Q @ K.T) / sqrt(d_k)) @ V; multi-head = do this h times with different projections, concat
- Q (query), K (key), V (value): all are linear projections of the input residual stream; QK^T is similarity matrix between every position
- Causal masking (lower-triangular mask) makes a decoder autoregressive — each token attends only to previous tokens
- Why sqrt(d_k) scaling: keeps dot-product variance ~1 regardless of head dimension; without it, softmax saturates and gradients vanish
- The residual stream (Anthropic framing): every transformer layer reads from and writes to a shared residual stream; the right mental model — much better than 'layer transforms input to output'
- Each attention head and MLP block is making an additive contribution to a running sum; the residual stream is the central object of interpretability
- Embedding tying: input and output embeddings share weights; saves parameters; almost always done
- MLP block: two linear layers with nonlinearity (ReLU/GELU/SiLU) between; typically 4× expansion (d_model → 4*d_model → d_model)
- Layer norm before vs after the block: 'pre-norm' (modern, more stable training) vs 'post-norm' (original transformer, deeper models needed warmup)
- Why d_model // n_heads is per-head dim: heads divide the channel dimension; each sees a slice of the residual stream
- Common shape gotchas: batch × seq × d_model → batch × n_heads × seq × d_head via reshape and transpose; einops makes this readable
- Use einops: rearrange(x, 'b s (h d) -> b h s d') instead of cryptic reshapes
- Reading other GPT implementations: nanoGPT, modded-nanoGPT (community-optimized with Muon, FlashAttention), MinGPT — read them; they're all variations on the same theme
