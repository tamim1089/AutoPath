---
sidebar_position: 3
---

# Week 13 — Neural Networks from Scratch

**Difficulty:** ★★★☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build deliverable: Karpathy Zero to Hero videos 4-6; build MLP from scratch, train on MNIST, get >95% accuracy
- Then build the lineage: bigram character model → MLP language model → tiny transformer (one head, one layer)
- By end of week you have written, by hand, the chain from 'no model' to 'small transformer'
- Re-implement everything in PyTorch and verify identical loss curves — proves your understanding matches the standard library
- Loss landscape topology matters; SGD on cross-entropy is robust; rare-class losses (focal, contrastive) have different geometries
- Regularization techniques: dropout (random unit masking), weight decay (L2 on weights), label smoothing (soften targets), mixup (interpolate examples)
- Each regularization fights a different overfitting mode — know which mode each addresses
- Gradient clipping is what keeps RNNs and big transformers from blowing up; clip by global norm, value commonly 1.0
- Mixed precision training in practice: torch.autocast or bfloat16 directly; 2x speedup on modern GPUs; nobody questions it anymore
- Learning rate schedules: warmup (linear ramp first few thousand steps) + cosine decay; the modern LLM default; not magic, just a hyperparameter that works
- Effective batch size = batch_size × grad_accumulation_steps × num_GPUs; scaling laws care about effective batch size, not micro-batch
- Gradient accumulation: simulate large batch on small GPU by accumulating gradients over multiple forward/backward before optimizer.step()
- Activation checkpointing / gradient checkpointing: recompute activations in backward to save memory; cost 33% more compute, 4-8x less memory
- PyTorch ecosystem to live in: nn.Module, DataLoader, Optimizer, lr_scheduler; understand the patterns
- torch.compile (PyTorch 2.x) — graph capture + compile; real speedups; the boundary of 'Python is fast enough for ML'
- HuggingFace ecosystem to live in: transformers (model implementations), datasets (data loading), tokenizers (BPE etc); read the transformers source for one model end-to-end
- Tokenizers: BPE (Byte-Pair Encoding) is the universal modern choice; tiktoken (OpenAI), SentencePiece, tokenizers (HF); tokenizer quality affects model quality more than people realize
- Datasets you should know exist: FineWeb (HF, modern), RedPajama, The Pile, C4 (legacy), DataComp-LM; modern progress is data-bound, not arch-bound
- Automated hyperparameter search — *KerasTuner* is the pragmatic production tool (grid search, random search, Bayesian optimization, Hyperband pruner all in one; define the search space, let it run, get the best config); same principle applies in PyTorch via Optuna; relevant in W14's mobile-architecture width/resolution multipliers and in W17's transformer hyperparameter sweeps; manual tuning is only defensible when you can't afford the compute budget
- *Lottery ticket hypothesis* (Frankle & Carlin, ICLR 2019) — a large randomly-initialized network contains a small sub-network ('winning ticket') that, if trained in isolation with its original initialization, matches the full network's performance; implications: (a) iterative magnitude pruning finds these sub-networks for deployment, (b) the initialization matters — not all inits are equally trainable, (c) connects to why large models train better than small ones (more tickets); relevant in W21 when you optimize models for serving latency
