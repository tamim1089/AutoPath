---
sidebar_position: 6
---

# Week 6 — Concurrency: Atomics, Memory Ordering, Lock-Free

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build deliverable 1: single-producer single-consumer lock-free ring buffer in C with stdatomic.h
- Build deliverable 2: multi-producer multi-consumer queue (Vyukov's design, or Michael-Scott); stress with 8 threads
- Build deliverable 3: remove memory barriers one at a time and observe failures (especially on ARM — Mac M-series counts; x86 hides many bugs)
- The *happened-before* relation (Lamport 1978) is the formal underpinning of all of this — every memory model, every race detector (TSan, KCSan), and every distributed-systems ordering scheme (W45) is a variant
- C11/C++11 memory orderings: relaxed (no ordering), acquire (reads after this stay after), release (writes before this stay before), acq_rel (both), seq_cst (total order)
- Most atomic code needs acquire/release, not seq_cst; seq_cst is the default because it's the only one beginners get right
- x86 has Total Store Ordering (strong) — code that works on Intel can fail on Apple Silicon (weak ordering); this is happening in production right now
- ARM and POWER are weakly-ordered; relaxed atomics there reorder freely; you MUST test on weak architectures
- Spinlock ≠ mutex: spinlock burns CPU waiting; mutex sleeps the thread; modern adaptive mutexes (glibc) spin briefly then sleep
- Lock-free is faster when correct, catastrophic when not; most 'lock-free' code in the wild is buggy — Loom and TSan are your friends
- Loom (Rust, github.com/tokio-rs/loom) — permutation-tests concurrent code by exploring all possible thread interleavings
- ThreadSanitizer (TSan): -fsanitize=thread; catches data races at runtime; should be CI gate
- RCU (Read-Copy-Update): the kernel's main lock-free pattern; reads have zero synchronization cost; writes copy then atomically swap pointer; liburcu brings it to userspace
- Hazard pointers: alternative to RCU; readers register pointers they're using; writers wait until all readers are done with old version; used in folly::SynchronizedPtr
- Seqlocks: writer increments a sequence number; readers retry if it changed during the read; used in Linux kernel vDSO clock_gettime lock-free read path
- Memory barriers / fences: instructions that force ordering across the barrier; smp_mb(), atomic_thread_fence(memory_order_seq_cst); hardware-specific
- Common races: TOCTOU (time-of-check to time-of-use — relevant for kernel exploitation W33), ABA problem in lock-free (use tagged pointers or hazard pointers)
- Thread-per-core, share-nothing: ScyllaDB, Redpanda, glommio — each core owns its data, no locks, cross-core via message passing
