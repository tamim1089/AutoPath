---
sidebar_position: 8
---

# Week 8 — Virtual Memory + I/O Models

**Difficulty:** ★★★☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build deliverable 1: a C program that mmaps a 100GB sparse file on a 16GB machine — that's the point; touch pages randomly and watch RSS grow; experiment with madvise flags
- Build deliverable 2: the same TCP echo server FOUR ways — blocking one-thread-per-conn, blocking thread-pool, non-blocking epoll, io_uring; benchmark at 1K, 10K, 100K concurrent connections
- Virtual memory ≠ swap: virtual is the abstraction (each process sees its own address space); swap is one possible backing; you can have huge VM with no swap
- The OOM killer: Linux overcommits memory; fork() can 'succeed' without enough memory; OOM killer picks victim by oom_score; tunable via oom_score_adj
- Major vs minor page faults: minor = page in memory not mapped to this process (just update tables); major = must fetch from disk/swap (slow)
- Transparent Huge Pages (THP): 2MB pages instead of 4KB; win for DBs with large buffer pools, loss for variable-size allocations; MongoDB and Postgres recommend disabling
- Page cache: OS's LRU of disk pages; reads/writes go through it unless O_DIRECT; Postgres embraces it, InnoDB/ScyllaDB bypass it
- O_DIRECT bypasses page cache; databases manage their own buffer pool to control eviction, prefetch, durability
- epoll is level-triggered by default, edge-triggered with EPOLLET; edge-triggered demands you drain the fd completely or you miss events — most common epoll bug
- C10K → C10M: Kegel's 1999 problem (10K connections) → modern (10M with epoll/io_uring → DPDK/XDP for kernel bypass)
- io_uring (Linux 5.1+): submit ops to a ring, kernel completes async; network AND disk in ONE model; substrate of new high-perf servers
- IORING_SETUP_SQPOLL: kernel polls submission queue, you don't syscall to submit work — ultra-low-latency pattern
- Registered buffers and registered files: pre-pin so each io_uring op skips reference-counting; real speedup
- SO_REUSEPORT: multiple sockets bound to same port; kernel distributes connections across cores without contention; Nginx, Envoy use this
- DPDK: bypass kernel for packets entirely; drivers in userspace; carrier-grade networking, Cloudflare
- AF_XDP: eBPF-based kernel bypass; lower setup overhead than DPDK; the trend
- memfd_create: anonymous file-backed memory; used in modern IPC (pass memory between processes via fd), in seccomp filter installation, in DRM buffer sharing
- userfaultfd: handle page faults in userspace; basis of live VM migration (CRIU), of post-copy migration in QEMU
- Pressure Stall Information (PSI): /proc/pressure/memory; modern memory pressure signal; basis of earlyoom, oomd
