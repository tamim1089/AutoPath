---
sidebar_position: 4
---

# Week 48 — Production Debugging and Reliability

**Difficulty:** ★★★☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build: set up a broken environment with multiple failure modes
- (1) Service with a memory leak
- (2) Service with a deadlock
- (3) Database with a slow query under specific conditions
- (4) Network partition causing split-brain in a distributed system
- Diagnose each as a production incident
- Write public-style postmortems with timeline, root cause, mitigations, action items, lessons
- Five-whys discipline: keep asking 'why' to systemic cause, not symptom — 'service crashed' → 'OOM' → 'leak in cache' → 'TTL not set on negative cache entries' → 'API contract didn't specify error caching'; root is contract/process, not 'code is bad'
- gdb --core=core.123 /path/bin: inspect every variable at crash moment; most engineers fear core dumps — they're a gift
- rr (record-replay): record a session, replay deterministically, step BACKWARD in time; Heisenbugs become tractable
- For non-crash slowness: perf record, bpftrace, strace, ltrace, tcpdump, lsof, pstack, ftrace
- Cardinal rule: don't fix and forget; after fix ask preventable systemically? Could monitoring catch earlier? Could API prevent? Could type system?
- SLOs as currency: error budgets reframe reliability conversations; SLI (indicator), SLO (target % over window), SLA (contractual)
- Nines math: 99.9% = 8.76h/year, 99.99% = 52min, 99.999% = 5.26min; each nine ≈ 10× engineering effort
- Burn-rate alerts: alert when consuming error budget too fast for window; multi-window multi-burn-rate gives signal without noise
- Postmortems blameless to surface truth; system failures, not human failures
- Game days / chaos engineering: inject failures in production with humans on call; else reliability is theoretical
- Toil: repetitive manual work; engineer it away, don't normalize
- Hedging (Tail at Scale, Dean & Barroso): send duplicate request after delay, take whichever returns first; reduces p99 dramatically
- Shuffle sharding (AWS): partition clients into combinations of shards; noisy client only affects a tiny subset
- Cell architecture (AWS DynamoDB, S3): independent failure domains, traffic routed to cell, blast radius bounded
- rr (record-replay): time-travel debugger
- Pernosco: commercial rr-based debugger; hosted; database of every execution
- Antithesis: deterministic simulation testing for distributed systems
- Sentry, Rollbar, Honeycomb: error/observability aggregation
- Stripe canonical log lines: one structured log line per request with all relevant fields; replaces 20 metrics and 10 logs; the modern philosophy
