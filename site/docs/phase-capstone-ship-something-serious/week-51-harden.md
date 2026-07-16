---
sidebar_position: 4
---

# Week 51 — Harden

**Difficulty:** ★★★☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- The 80% of effort that distinguishes a toy from a system
- Error handling: every external call wrapped in proper error handling; no naked try/except that swallows errors
- Observability: structured logging with trace IDs, Prometheus metrics, distributed traces if multiple services
- Tests: unit tests for critical paths, integration tests for end-to-end flows, property-based tests for invariants
- Performance: profile your spine, fix the obvious wins; don't over-optimize
- Documentation: README that's a STORY of design decisions, not a manual; assumes a reader has 0 context
- API contracts: if you have an HTTP/gRPC API, write the schema (OpenAPI, Protobuf); if Python, type hints everywhere with mypy/pyright passing
- Configuration: 12-factor app principles; config from environment, no hardcoded secrets
- Reproducibility: someone should be able to git clone and 'make' or 'docker-compose up' and have your project running in under 10 minutes
- Security: dependency scan (Trivy, Snyk), secrets in env not in code, principle of least privilege for any cloud resources
- For ML projects: eval harness automated, runs on PRs, blocks merges that regress
- For security projects: false positive rate documented and acceptable, results reproducible
- For systems projects: chaos tests if distributed, load tests with histograms (not means), graceful failure modes
- For mech interp: every claim has supporting code and figure; reproducibility seed-pinned
- Write a 'GETTING_STARTED.md' for someone with no context
- Write a 'DESIGN.md' that documents architecture and tradeoffs (lives next to your W49 design doc, updated)
- If you have a working app: deploy somewhere public (Vercel, Fly.io, Modal, your VPS); demo URL in README
- If you have a library: publish to PyPI/crates.io/npm so people can install
- Common failure mode: trying to add new features instead of hardening; resist; ship what you have
- By end of week: project that could be on Hacker News tomorrow without embarrassment
