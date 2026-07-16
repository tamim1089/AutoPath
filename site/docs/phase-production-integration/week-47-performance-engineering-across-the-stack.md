---
sidebar_position: 3
---

# Week 47 — Performance Engineering Across the Stack

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build: pick ONE real complex OSS project (PostgreSQL, Redis, ScyllaDB, Envoy, vLLM, llama.cpp)
- Profile it under load
- perf record + flamegraph
- Identify top hot functions
- Read source for one hot function
- Form a hypothesis on why it's hot
- Validate with bpftrace
- Write findings as if submitting upstream
- ~1 week disciplined work; outcome is REAL understanding of how perf investigation goes
- USE method (Brendan Gregg): per-resource Utilization, Saturation, Errors
- RED method: per-service Rate, Errors, Duration
- Top-down microarchitectural analysis (TMA): frontend-bound / backend-bound / bad-speculation / retiring; perf stat -d entry point
- IPC (Instructions Per Cycle) `< 0.5` = serious stalling; modern CPUs sustain 3-4
- Off-CPU profiling for latency (what's BLOCKED, not what's running); eBPF makes accessible
- Differential profiling: A vs B, diff; catches 'what changed'
- GPU profiling: Nsight Systems (timeline), Nsight Compute (kernel-level); essential for any GPU perf work
- Coordinated omission: most common benchmarking bug — when system is slow, you also slow generating load, so never measure how bad it is; read Gil Tene
- perf, bpftrace, BCC: kernel-level tracing
- async-profiler (JVM), py-spy (Python), rbspy (Ruby), 0x (Node), pprof (Go): language-level
- Parca, Pyroscope (Grafana Profiles): continuous profiling across a fleet; always-on flame graphs
- magic-trace (Jane Street): Intel PT capture; 'what happened in 50µs'
- BOLT (LLVM): re-optimize compiled binaries with profile data; 10-25% wins on hyperscale C++
- AutoFDO (LLVM, GCC): profile-guided optimization without instrumentation; production at Google
- heaptrack: heap profiler for C++; beautiful flame graphs of allocations
- wrk2, oha: load generators that fix coordinated omission
- MIT 6.172 / 6.106 Performance Engineering of Software Systems: free OCW course; Bentley's rules; READ the materials
