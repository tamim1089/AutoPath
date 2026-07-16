---
sidebar_position: 1
---

# Capstone Tracks — Pick One Before Week 49

**Difficulty:** ★★★★☆
**Time:** Choose first

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- TRACK A — LLM Serving Stack: vLLM-class inference engine from scratch with continuous batching, PagedAttention, prefix caching, speculative decoding (Medusa/EAGLE/Lookahead — W21 vocabulary), quantization, structured outputs, observability, deployed on real GPUs; benchmark vs vLLM honestly. Highest-paid track in 2026-2027.
- Hiring landing zone (A): vLLM-adjacent (Anyscale, Lepton, Fireworks, Together, Baseten — Baseten authored *Inference Engineering*), model labs' inference teams (Anthropic, OpenAI, xAI, Cohere), AI startups building serving infra; $300-700K TC
- TRACK B — AI Red Team Tool: serious AI red-teaming framework that beats PyRIT/Garak on at least one axis; 200+ attack techniques versioned, automated attacker, judge pipeline, leaderboard; novel contribution as new attack class or new defense eval methodology
- Hiring landing zone (B): Anthropic Frontier Red Team, OpenAI Preparedness, GDM responsible AI, Microsoft AIRT, UK/US AISI, Apollo Research, METR, Lakera, Robust Intelligence, HiddenLayer; $250-600K TC
- TRACK C — Mechanistic Interpretability Research: this is the 'love' track if you mean what you said about mech interp; three sub-options
- C1: find and characterize a novel circuit in a small open model (GPT-2 Small, Pythia-160M, Gemma-2-2B); use activation patching, path patching, SAE features
- C2: improve SAE methodology — pick a known failure mode (dead features, feature absorption) and try to fix it
- C3: mech interp for AI safety — build deception-detection probe using Sleeper Agents setup; train probes on intermediate activations; honest eval
- Hiring landing zone (C): Anthropic interpretability team, Apollo Research, Goodfire AI, Transluce, GDM interpretability, academic labs (Bau Lab at Northeastern, Hadfield-Menell at MIT); path = capstone Track C → MATS / SPAR / ARENA fellowship → permanent role; $300-700K TC
- TRACK D — AI Agent Platform with Novel Security Model: combine Block 5 (agents, MCP) with Block 8 (AI security); defensible security properties — bounded state machines, trust contexts at type level, capability-based tool access, formal verification of invariants
- Hiring landing zone (D): Anthropic Claude for Work, agent startups (Sierra, Adept, Imbue, MultiOn, Anchor), enterprise AI security companies
- TRACK E — Security Research with Real CVE: pick non-trivial open-source target with real users (parser, popular library, serialization format, small kernel subsystem); build coverage-guided fuzzer or symbolic-execution tool; find REAL vuln, responsibly disclose, get CVE, publish detailed teardown
- Hiring landing zone (E): Trail of Bits, NCC Group, Google Project Zero (very high bar), Microsoft MSRC, Mandiant, GreyNoise, Censys, consulting firms, bug bounty income
- TRACK F — AI-Assisted SOC Tool: production-grade open-source LLM-assisted security ops tool; alert triage agent with structured outputs and tool use; trust contexts at architectural level; Sigma rule generation from incident descriptions; honest evals on real SOC workload
- Hiring landing zone (F): Microsoft Security Copilot team, Google Cloud Security AI, SOC-tooling startups (Dropzone AI, Prophet Security, Radiant, Torq), security teams at AI labs
- TRACK G — Distributed ML Training Platform: 3D-parallel pretraining for 1-3B parameter model; FSDP + tensor parallel + optional pipeline; fault tolerance (checkpoint, recover, replace failed node); cost tracking and observability per-node
- Hiring landing zone (G): model labs' training infra teams, hyperscalers (AWS Bedrock, GCP Vertex), AI hardware companies (Cerebras, Tenstorrent, SambaNova); $250-500K TC
- TRACK H — Real OSS Contribution: Linux kernel patch (driver, scheduler tweak, eBPF improvement), PostgreSQL extension, vLLM optimization with measurable speedup, Rust compiler improvement, Cilium feature, TransformerLens/SAELens feature — REAL contribution, accepted upstream, you in commit history
- Hiring landing zone (H): companies care about your specific OSS contributions; often more valuable than polished side-projects
