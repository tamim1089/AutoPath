---
sidebar_position: 3
---

# Week 27 — Agents: Tool Use, MCP, State Machines

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build: agent platform, ~2500 lines
- (1) Tool registry with JSON Schema for every argument
- (2) Tool execution sandbox (don't run agent-decided code on your machine)
- (3) BOUNDED state machine for agent loops — NOT free-form ReAct
- (4) Memory layer: short-term context + long-term vector retrieval
- (5) MCP server exposing your tools to any compliant client
- (6) Eval harness with golden trajectories — does agent take the right path?
- (7) Two real applications: web search agent, code-modification agent
- Free-form ReAct loops are the MOST common agent failure mode; bounded state machines with explicit transitions win in production
- Tool use: structured outputs (JSON Schema) + execution + result back into context; schema enforcement non-negotiable
- Agent failure modes: infinite loops, tool hallucinations, context bloat, prompt injection through tool outputs (W37), task drift
- Trust contexts (Simon Willison): treat retrieved content / tool outputs as SEPARATE trust level than user input than system prompt; CRITICAL for security
- Long-term memory: hierarchical like OS pager; recent in context, old in vector store; Letta (MemGPT) is reference architecture
- MCP (Model Context Protocol, Anthropic 2024): open standard for connecting LLMs to tools/data; 'USB-C of AI agents'; adopted by OpenAI, Google in 2024-2025
- Computer-use agents (Anthropic, OpenAI Operator, Browser Use): drive browser/desktop; new attack surface
- DSPy (Stanford): programmatic prompting; compile signatures to optimized prompts; prompts as code
- LangGraph: explicit state-machine agent framework; right abstraction level (vs LangChain's free-form)
- Pydantic AI: type-first agent framework
- Multi-agent frameworks (CrewAI, AutoGen, Phidata): worth knowing exist; production usage varies
- Sandboxed code execution: E2B, Daytona, Modal Sandboxes; don't run agent code on your machine
- Browser automation: Browserbase, Anchor Browser, Skyvern; managed for production agents
- semantic-router: fast intent classification via embeddings; cheaper than LLM-as-router for simple branching
- Idempotency in agent tool calls: every call should be safe to repeat; same systems thinking as distributed systems
