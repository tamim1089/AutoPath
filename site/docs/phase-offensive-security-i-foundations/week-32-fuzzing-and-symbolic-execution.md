---
sidebar_position: 4
---

# Week 32 — Fuzzing and Symbolic Execution

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build deliverables
- (1) Coverage-guided fuzzer from scratch in Rust or C using SanitizerCoverage callbacks; get it working on a small parser
- (2) Use AFL++ on a real target (older libxml2, libpng, or mruby); find a crash, triage, write PoC
- (3) Use angr or KLEE to symbolically execute a small CrackMe and recover the password
- ~1500 lines + 40 hours fuzzing
- Coverage-guided fuzzing (Marc Heuse → AFL → AFL++): mutate inputs, keep ones hitting new edges; most productive bug-finding technique ever
- Sanitizers (-fsanitize=address,undefined,memory,thread) catch bugs program would otherwise survive; without them fuzzer finds crashes only, not memory bugs
- Structure-aware fuzzing: many parsers reject random bytes immediately; provide grammar (Protobuf, JSON, custom) so fuzzer generates valid-ish inputs
- Differential fuzzing: compare two implementations of same spec; bugs surface as disagreements; libfuzzer found endless OpenSSL/BoringSSL/wolfSSL bugs
- In-process fuzzing (libFuzzer-style) vs out-of-process (AFL fork-server): different speed/isolation tradeoffs
- Snapshot fuzzing (Nyx, what.cf): restore state per iteration; faster than fork for stateful targets; heavy use in kernel fuzzing
- Symbolic execution: model program as constraint problem; solve with SMT; scales poorly with path explosion but lethal on small targets
- Concolic execution (concrete + symbolic): run with concrete input, collect path constraints, negate one to find new path
- OSS-Fuzz (Google): fuzz any OSS project; 30K+ bugs found; submit your target
- ClusterFuzz, ClusterFuzzLite: fuzzing-at-scale infrastructure
- syzkaller: Linux kernel coverage-guided fuzzer; finds dozens of bugs/month
- Jazzer: Java/JVM fuzzer; cargo-fuzz (Rust), atheris (Python): language-specific
- Echidna: Ethereum smart contract fuzzer (different domain, same technique)
- Sanitizers as part of fuzz pipeline: AddressSanitizer, MemorySanitizer, UBSan, TSan, KCSAN — make CI bake them in
- Mobile attack-surface fuzzing (Drake et al. *Android Hacker's Handbook* ch6) — Android broadcast receivers, content providers, intent extras, and AIDL IPC endpoints are the highest-yield mobile fuzz targets because they're reachable from any unprivileged app and most apps don't validate input across the IPC boundary; tools = *Drozer* for runtime discovery + fuzzing, *ic3* for static intent-flow analysis, custom AFL harnesses wrapping Binder for native services; this is the technique that found the Stagefright class and most subsequent media-server CVEs
