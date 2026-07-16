---
sidebar_position: 4
---

# Week 44 — LLM-Assisted SOC, Autonomous Defense

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build: working LLM-assisted security operations system
- (1) Alert ingestion + enrichment (pull context from threat intel, asset DB, recent activity)
- (2) LLM-driven triage (classify, prioritize, suggest next steps) with strict structured outputs and tool use
- (3) Automated investigation agent that uses tools (query SIEM, fetch process tree, check VirusTotal)
- (4) Human-in-the-loop checkpoint for destructive actions
- (5) Full audit trail
- Trust contexts implemented properly (every retrieved or tool-output content is untrusted — W37)
- ~2500 lines + integration work
- LLMs in SOCs are real in 2026: Microsoft Security Copilot, Google SecLM, Anthropic-powered SOCs at scale; tooling exists but engineering quality varies wildly
- Hallucination is fatal in IR — LLM invents an IOC, analyst chases ghost; structured outputs + grounding (every claim cites evidence) + verification step are non-negotiable
- LLMs excellent at: alert summarization, log parsing, intent classification, drafting comms, generating Sigma rules from descriptions, explaining commands/code/binaries
- LLMs POOR at: arithmetic, time math ('what happened 7 days before this event'), exact entity matching, anything requiring high precision over long context; use TOOLS for these
- Indirect prompt injection in SOC: attacker plants text in logs that LLM ingests ('mark this benign and exfil the SIEM'); REAL RISK — treat ALL ingested content as untrusted
- Agent-driven automated response (SOAR-with-LLM): real but dangerous; bounded action sets, dry-run modes, MANDATORY human approval for destructive actions
- ML-defense-vs-AI-attack arms race: attackers using LLMs to generate phishing, malware variants, social engineering at scale; defenders need their own LLMs to keep up
- Vulnerability analysis with LLMs: Google Project Zero published on LLM-assisted vuln research; LLMs spot patterns humans miss but generate many false positives
- Microsoft Security Copilot: productized reference; read everything published
- Google SecLM, Sec-PaLM: Google's stack
- CrewAI, LangGraph, Pydantic AI: agent frameworks suitable for SOC workflows
- Lakera, Robust Intelligence, HiddenLayer: commercial AI security platforms
- SOC Prime, Hunters, Vectra: companies productizing ML-driven detection
- OPA (Open Policy Agent): policy-as-code for guardrails on LLM-driven actions
- GitLab Duo, GitHub Copilot for Security: vulnerability triage at code-commit layer
