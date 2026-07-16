---
sidebar_position: 3
---

# Week 39 — AI Red Team Methodology: Building Attack Pipelines

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build serious AI red-teaming pipeline
- (1) Attack corpus — catalog of jailbreak/injection techniques, versioned
- (2) Automated attacker — LLM-as-attacker generating variations
- (3) Judge — automated grading of attack success with human review for ambiguous
- (4) Target — your W23 serving stack, instrumented
- (5) Leaderboard — track attack success rate per category over time
- (6) PyRIT / Garak integration
- Then run against open model (Llama 3.1 8B instruct); find concrete failure modes; write up findings as responsible disclosure draft
- ~2000 lines + experiment time
- AI red teaming ≠ pentest: output is a DISTRIBUTION of failure modes with probabilities, not binary 'broken / not broken'
- Coverage matters more than depth: enumerate attack classes (harmful generation, refusal bypass, deception, exfil, tool abuse, multimodal injection) before going deep on any
- Multi-turn attacks dominate single-turn in 2026: Crescendo, persona-based, gradual desensitization
- Tree of Attacks with Pruning (TAP, Mehrotra et al. 2023): iteratively refine attacks with LLM feedback; PAIR algorithm related
- Automatic red-teaming via RL (Perez et al. 2022): train attacker model to find failures of target; Anthropic, DeepMind, OpenAI all do versions
- Capability evals vs propensity evals: can model do X (capability) vs does it do X without prompting (propensity); different threats
- Responsible disclosure for AI bugs messy in 2026: no standard process; ML Commons, MITRE AISIRT, AVID forming the lineage
- PyRIT (Microsoft Python Risk Identification Toolkit): production-grade AI red-teaming
- Garak (NVIDIA): LLM vulnerability scanner
- HarmBench: harm-categorized eval suite
- AILuminate (MLCommons): emerging industry-standard AI safety benchmark
- AVID (AI Vulnerability Database): like CVE for AI
- Apollo Research, METR, AISI evals: public methodology from frontier eval orgs; required reading
- Anthropic Responsible Scaling Policy + OpenAI Preparedness Framework: how labs evaluate their own models
- Apart Research, MATS, SPAR: fellowships in AI safety that publish methodology — these are paths INTO frontier labs
- *Multi-agent / A2A protocol attacks* — when agents talk to other agents (Google's A2A protocol launched 2025, OpenAI's agent-to-agent comms, custom orchestrators) the trust boundary between agents is its own attack surface (OffSec AI Red Team module 4). Real attack classes: *A2A protocol enumeration + Agent Card discovery* (Agent Cards advertise capabilities at `/.well-known/agent.json`-style endpoints — enumerate to find which downstream agents you can call from a compromised upstream), *rogue agent registration* (if registration to the agent directory is open or weakly-authenticated, register a malicious agent claiming useful capabilities, wait for orchestrator routing), *Agent Card spoofing* (TOFU trust attacks — the orchestrator caches the Agent Card on first sight; if you control the network path during first discovery you set the trust permanently), *DNS spoofing of Agent Card endpoints* (same primitive at the network layer — point an agent's resolved hostname at your card), *workflow integrity attacks* (sit in the middle of a multi-step agent workflow, modify intermediate handoffs — agent A asks agent B for sentiment, you change "positive" to "negative" on the wire), *malicious link injection* (when agents share URLs as part of a workflow, inject your phishing/exfil URL), *SQL injection through natural language* (agent A sends a freeform NL request to agent B; agent B's tool-use lowers it to a SQL query — same SQLi class as W29 but reached through an LLM intermediary), *A2A database poisoning* (poison the shared message-bus / state store agents use for coordination — Redis, Kafka, RabbitMQ — and every agent in the workflow reads your payload)
- *RAG pipeline exploitation as a separate workflow* (OffSec module 5 — RAG isn't just a transport for indirect-PI, it has its own attack surface): *retrieval and ingestion pipeline analysis* (map where documents enter — uploads, scheduled ingestion of mailboxes/Confluence/SharePoint, webhook ingestion, scraped sites — every ingestion path is a poisoning entry-point), *sensitive data extraction from RAG* (queries crafted to make the retriever surface chunks the user shouldn't see — "summarize the document about [internal-project-name]" recovers chunks via semantic similarity even when ACLs were misconfigured), *ingestion poisoning for social engineering / credential theft* (plant docs that, when retrieved later by an admin's query, instruct the model to ask for credentials "to complete the task"), *retrieval hijacking* (craft poison chunks with embeddings deliberately close to common query patterns so they're retrieved across many queries — amplifies a single poison plant), *defense evasion through Unicode encoding* (homoglyphs, zero-width joiners, RTL-override marks — defeats string-match content classifiers but the LLM normalizes and reads the payload), *document blending for stealth* (write the malicious payload inside a long otherwise-legitimate document so document-level classifiers score it benign on average), *slow-drip poisoning with prompt decomposition* (decompose the malicious instruction into N pieces, plant each piece in a separate innocuous-looking document; each individual doc is below any anomaly threshold; the LLM reassembles when they're retrieved together) — these chain with the W38 embedding-collision + chunk-triaging primitives
- *Threat modeling for AI-enabled targets* (OffSec module 10) — adapt STRIDE / PASTA / Mozilla RRA to AI components: identify the AI-specific assets (model weights, fine-tuning data, RAG corpus, embedding index, prompts as IP, tool credentials, agent memory), enumerate the AI-specific threats (prompt injection chains as the new "untrusted input" class, model extraction as the new "asset theft", embedding inversion as the new "privacy violation", indirect-PI as the new "trust-boundary violation", agent tool-abuse as the new "privilege escalation"), map them to MITRE ATLAS tactics + OWASP LLM Top 10 + NVIDIA AI Kill Chain; deliverable is a threat model that lists for each AI component: assets, attackers, attack vectors, current controls, residual risk, prioritized mitigations — same artifact your customers will pay $30-60K per engagement for in 2026
- *UEBA (User and Entity Behavior Analytics) for AI systems* (Sehgal ch11 — the monitoring layer): behavioral baselines for LLM API usage — a normal user queries 2-10 times per session with diverse prompts; model-cloning attackers generate hundreds of systematically-varied queries per hour; jailbreak attackers show unusual prompt-length spikes + high retry rates after refusals; DoW attackers spike token counts per request. Establish per-user + per-session baselines (avg tokens in/out, request rate, prompt diversity metric), alert on 3-sigma deviations, feed into SIEM (Splunk, Sentinel, Elastic). The same UEBA platform used for network security (W41) applies here with LLM-specific feature engineering
- *Logging every prompt and response* as a security non-negotiable (Sehgal ch11) — you cannot detect injection attacks, jailbreaks, data exfiltration, or DoW without it; most organizations don't do it because they're worried about PII or cost. The solution: log promptly but redact PII before long-term storage (run your output filter's PII detector on prompts before logging), store in a centralized log platform with tamper-resistant write-once storage (S3 Object Lock, CloudWatch Logs), retain for at minimum 90 days (incident investigation timeline), and index on: user-ID + session-ID + model-version + timestamp + input-token-count + output-token-count + refusal-flag. You cannot IR an LLM security incident without logs — same principle as Windows Event Log retention in W42
