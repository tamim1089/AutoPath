---
sidebar_position: 4
---

# Week 18 — Fine-tuning: LoRA, QLoRA, DPO, Alignment

**Difficulty:** ★★★☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build deliverable: take an open base model (Llama 3.1 8B or Qwen 2.5 7B)
- Do (1) full SFT on an instruction dataset (Alpaca-cleaned, UltraChat, or OpenHermes)
- Do (2) LoRA fine-tuning on same data; see equivalent quality at ~1% of trainable params
- Do (3) QLoRA on 7B with 4-bit quantized base; runs on a single 24GB GPU
- Do (4) DPO on a preference dataset to align tone or style
- Evaluate each fine-tuned model against held-out instruction set with judge-graded responses
- SFT (Supervised Fine-Tuning): train on (prompt, completion) pairs; loss only on completion tokens (important detail — losing on prompt tokens hurts)
- LoRA (Low-Rank Adaptation): train low-rank delta matrices instead of full weights; W' = W + BA where B, A are low rank (8-64 typical); adapters compose and can be swapped at inference
- QLoRA: LoRA on a 4-bit quantized base using NF4 (NormalFloat 4) quantization; 70B fine-tuning on a single A100
- PEFT (Parameter-Efficient Fine-Tuning): HuggingFace library; LoRA + prefix tuning + prompt tuning + IA3 + others
- DPO (Direct Preference Optimization): replaced RLHF for most use cases; simpler, more stable, no reward model needed
- KTO (Kahneman-Tversky Optimization): variant of DPO using a different objective from prospect theory
- IPO, ORPO, GRPO: more variants; the field is still settling
- RLHF (Reinforcement Learning from Human Feedback): the original (InstructGPT); reward model + PPO; still used at frontier labs but more complex
- Reward hacking: model finds way to score high on reward without doing what you want; real concern, not academic — Anthropic 'sleeper agents' paper
- Catastrophic forgetting: fine-tuning on narrow domain degrades general capability; mix in general data, or use LoRA with low rank
- Alignment ≠ safety: alignment is making model do what you instruct; safety is making it refuse harmful instructions; different objectives, often conflated
- TRL library (HuggingFace): RLHF, DPO, KTO, GRPO trainers; production-grade
- axolotl, LLaMA-Factory: fine-tuning frameworks with YAML configs; community standards for quick fine-tunes
- unsloth: 2x faster fine-tuning on single GPU via custom Triton kernels
- lm-evaluation-harness (EleutherAI): standard academic eval suite — run it, don't roll your own benchmarks
- MT-Bench, Arena-Hard, IFEval: modern instruction-following evals
- Mergekit: merge fine-tuned models — model surgery the community uses; SLERP, TIES, DARE-TIES merges
