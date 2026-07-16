---
sidebar_position: 5
---

# Week 5 — Assembly + CPU Reality

**Difficulty:** ★★★☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- You won't write assembly professionally; you'll READ it constantly — in debuggers, profilers, reversing, CUDA SASS, exploit dev
- Build deliverable 1: compile 10 small C functions at -O0, -O1, -O2, -O3 — read every line of asm output, annotate
- Build deliverable 2: write a small x86-64 function in pure asm doing 128-bit multiplication, link it to a C main
- Build deliverable 3: three microbenchmarks demonstrating microarchitectural effects — (1) cache-friendly vs hostile matrix traversal (row-major vs column-major, 4x speedup), (2) sorted vs unsorted branch prediction (5-10x), (3) false sharing between threads on adjacent cache lines
- Measure with perf stat -e cache-misses,branch-misses,cycles — see the hardware counters
- System V AMD64 calling convention: args in rdi, rsi, rdx, rcx, r8, r9; return in rax; callee-saved: rbx, rbp, r12-r15; stack must be 16-byte aligned at call
- Function calls stop being magic once you know this — you can step through any disassembled function
- Windows x64 ABI differs (rcx, rdx, r8, r9 for args); cross-platform code lives with both
- Cache hierarchy latencies in cycles: registers ~1, L1 ~4, L2 ~12, L3 ~40, DRAM ~200+; one DRAM access ≈ 50 L1 accesses; LOCALITY dominates modern performance
- Cache lines are 64 bytes on x86-64; two booleans on the same line, written by two threads, ping-pong constantly: false sharing — invisible bug killer
- Branch misprediction = 15-20 cycles wasted; branchless code (cmov, bit tricks, table lookups) wins for unpredictable branches
- Out-of-order execution: CPU reorders instructions to hide latency; memory accesses reorder too — origin of memory ordering (Week 6) and Spectre/Meltdown (Week 37)
- Speculative execution: CPU executes BEFORE knowing the result of a branch; rolls back if wrong; performance feature AND security disaster
- AT&T vs Intel syntax: Linux defaults to AT&T (mov src,dst); Intel is mov dst,src; use objdump -M intel if you find Intel readable (you will)
- Capstone library (capstone-engine.org) — multi-arch disassembly used in every modern RE tool
- llvm-mca (Machine Code Analyzer) — cycle-by-cycle predicted scheduling; tells you exactly why the CPU is stalling
- Intel PT (Processor Trace) — hardware traces every executed branch with low overhead; perf record -e intel_pt//; basis of magic-trace
- godbolt.org is your forever tool — paste C, see asm; experiment with different optimizations and flags
