---
sidebar_position: 4
---

# Week 28 — Evals and Prompt Engineering as Code

**Difficulty:** ★★★☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build: serious eval system, ~1500 lines
- (1) Test set curation with versioning (you'll add tests forever)
- (2) Automated grading: LLM-as-judge with rubrics, programmatic checks, regex/JSON validators
- (3) Regression detection on every change — fail PR if eval score drops
- (4) Per-tier evals: smoke (fast, every commit), unit (per-PR), integration (nightly), end-to-end (weekly)
- (5) Human review loop for hard cases
- (6) Cost tracking per eval run
- (7) Connect to CI so every PR runs evals
- Use it on your W26 RAG and W27 agent
- Vibes-based eval doesn't scale; you need curated test set + automated grading + regression detection; without this, flying blind
- LLM-as-judge: use stronger model to grade outputs against rubric; cheap, scalable, biased toward judge style; pair with programmatic checks
- Pairwise comparison evals (A vs B) often more reliable than absolute scoring
- Eval contamination: training data leaks into eval data; modern public benchmarks mostly contaminated — build your own
- Test set design: minimum 100 examples to detect 10% regressions; 300+ for 5%; math of evals is statistical
- Cost of evals: 500-example run on GPT-4-class ~$10-50; cache, run on PRs
- Pre-deployment evals (curated test sets) vs production evals (sampled real traffic) — different beasts
- Prompt engineering as code (DSPy paradigm): write signatures, compile to optimized prompts, track in git
- Inspect (UK AISI): rigorous LLM eval framework designed for safety; equally useful for product
- Promptfoo: config-driven test cases; easy on-ramp
- Braintrust (commercial): 'MLflow for LLM apps'
- LangSmith, LangFuse, Helicone, Phoenix: LLM observability with evals built in
- TextGrad (Stanford): 'textual gradient' optimization of prompts via LLM feedback
- lm-evaluation-harness (EleutherAI): academic LLM benchmarks; run once to know where your model stands
