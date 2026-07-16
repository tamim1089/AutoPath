---
sidebar_position: 3
---

# Week 17 — Pretraining, Scaling Laws, Data Engineering

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build deliverable: train a 50-100M parameter GPT on a meaningful dataset (slice of FineWeb or Wikipedia, deduplicated and tokenized properly)
- Use mixed precision, gradient accumulation, cosine LR schedule with warmup, regular checkpoint saving
- Track loss properly — log to W&B; compute total FLOPs; check whether you're on Chinchilla-optimal curve
- Estimated GPU cost: ~$50 on Runpod / Lambda Labs for ~2 GPU-days on a single H100; rent, don't try on a laptop
- Chinchilla scaling laws (Hoffmann et al. 2022): for compute-optimal training, ~20 tokens per parameter; pre-2022 models were compute-rich, data-poor
- Compute = 6 × N × D for dense transformer (N = params, D = tokens); MEMORIZE this
- LLaMA 3 8B trained on 15T tokens — vastly over-Chinchilla, deliberate for inference-time optimization (more tokens during training → smaller model at inference for same quality)
- Kaplan scaling laws (2020) preceded Chinchilla; Chinchilla corrected them
- Data quality > quantity: FineWeb, DataComp-LM, Microsoft phi series all show this
- Deduplication: exact (hash), MinHash LSH (near-dup), semantic; preventing model from memorizing repeated text
- Decontamination: remove eval set leakage from training data; modern public benchmarks are mostly contaminated, which is why labs build private evals
- Filtering pipelines: classifier-based (e.g., trained on Wikipedia vs random web), perplexity-based, heuristics; quality filtering matters as much as scale
- Curriculum learning: order of training data; less impactful than once thought, but multi-stage training (math-heavy at end) wins
- Loss spikes during training are normal at scale; recovery procedure: restore from checkpoint, skip the bad batch, resume
- Distributed training basics: data parallel (replicate model, split batch) is simplest; FSDP / ZeRO is essential past 7B; tensor parallel needed past ~30B on single node
- FSDP2 (PyTorch native): modernized FSDP API; production at Meta
- DeepSpeed ZeRO stages: ZeRO-1 (partition optimizer states), ZeRO-2 (+ gradients), ZeRO-3 (+ parameters); full sharding
- Megatron-LM (NVIDIA): reference for tensor parallelism + pipeline parallelism + sequence parallelism (3D parallelism)
- nanotron (HuggingFace): 3D-parallel pretraining in pure PyTorch; the educational reference
- datatrove (HuggingFace): large-scale data processing pipelines
