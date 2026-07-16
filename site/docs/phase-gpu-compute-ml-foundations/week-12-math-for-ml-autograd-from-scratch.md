---
sidebar_position: 2
---

# Week 12 — Math for ML + Autograd from Scratch

**Difficulty:** ★★★☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build deliverable: Karpathy's micrograd — a 100-line autograd engine in pure Python
- Extend micrograd to support: broadcasting, matrix operations, common activations (ReLU, GELU, SiLU, tanh), common losses (MSE, cross-entropy, KL divergence)
- Derive backpropagation for a 2-layer network ON PAPER and verify against micrograd's computed gradients — this single exercise demystifies the whole field
- Then port micrograd to use NumPy arrays — get 100x speedup, see why frameworks exist
- Forward pass = function composition; backward pass = chain rule applied across the composition graph
- Autograd builds the computation graph dynamically (PyTorch eager) or statically (JAX, TF1, ONNX); same idea, different timing
- Jacobian-Vector Product (JVP): each layer has a Jacobian; backward = chained JVPs; JAX exposes jax.vjp and jax.jvp directly
- Reverse-mode AD (what backprop is) vs forward-mode AD (for one input, many outputs); reverse mode wins when output dim `<<` input dim, true for losses
- Optimizers in lineage: SGD → SGD+momentum → Nesterov → Adagrad → RMSProp → Adam → AdamW → LAMB → Shampoo/SOAP/Muon
- Each optimizer addresses a specific failure of the previous; AdamW is the modern transformer default; Muon (Keller Jordan, 2024) is the new contender
- The classical optimization lineage that gradient descent sits in (Snyman): line search methods (golden section, Powell quadratic), conjugate gradient, Newton/quasi-Newton (BFGS, DFP) for unconstrained problems; for constrained: Lagrangian, KKT conditions, duality, sequential quadratic programming (SQP); simplex method for LP; surrogate models (radial basis) for derivative-free
- Why care about the classical lineage: every modern ML optimizer is a re-derivation of an idea from this toolbox; reading Adam after reading Snyman's quasi-Newton chapter makes Adam stop feeling like magic
- Initialization is not optional: Xavier/Glorot for sigmoid/tanh, He/Kaiming for ReLU; bad init = vanishing/exploding gradients = training won't start
- Normalization: BatchNorm (CV), LayerNorm (NLP, transformers), GroupNorm (small batches), RMSNorm (LLMs in 2024+, cheaper)
- Floating-point types: fp32 → fp16 → bf16 → fp8 → int8 → int4; bf16 has fp32 range with fp16 storage (invented at Google for TPUs); mixed precision standard
- Mixed precision training: master weights in fp32, compute in bf16, loss scaling for fp16 to avoid underflow
- Why this matters: when training fails (loss explodes, NaN, plateau), you have a checklist — init, LR, normalization, mixed precision config, data; you'll diagnose in seconds, not days
- After this week: you can read any ML paper's math without freezing; you understand what a 'gradient flow problem' actually means
