---
sidebar_position: 2
---

# Week 49 — Design Doc

**Difficulty:** ★★★☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build a real design doc that's your contract with future-you
- Section 1: Problem statement — what are you building and WHY?
- Section 2: Non-goals — equally important; what are you DELIBERATELY not building?
- Section 3: Architecture diagram — components, data flow, trust boundaries
- Section 4: Design choices and tradeoffs — name each choice explicitly, the alternative, why this one
- Section 5: Failure modes — what can go wrong, how you'll handle it
- Section 6: Eval plan — how will you know it works? (For ML: metrics; for security: PoC criteria; for systems: benchmarks)
- Section 7: Timeline with milestones — week-by-week deliverables for W50-52
- Section 8: Open questions — what you don't know yet
- Get feedback: AI is fine for critique, humans better; post on Discord (GPU MODE, EleutherAI), Mech Interp Discord, AI safety Discord depending on track
- Stub out the repo: README, LICENSE, structure, CI from day one
- Set up observability infrastructure now (W&B for ML, Sentry/OTel for systems, eval harness for AI features)
- Pick your stack and STOP — don't rewrite later because you saw a shinier framework
- Time-box research; if you're still researching at end of week, scope is too big — narrow it
- Common failure mode: trying to research/design through the build; the design doc IS the research phase
- Reference designs you should crib from: vLLM architecture, Anthropic agent loops, FoundationDB simulation, Project Zero CVE writeup format
- Write the design doc in markdown in your repo; you'll update it as you build; it's a living document
- Honest scope check: if your design doc describes 12 weeks of work, you've over-scoped; trim to 4
