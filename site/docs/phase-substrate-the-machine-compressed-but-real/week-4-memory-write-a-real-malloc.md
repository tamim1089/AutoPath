---
sidebar_position: 4
---

# Week 4 — Memory: Write a Real malloc

**Difficulty:** ★★★☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build deliverable: a real malloc — segregated free lists with coalescing, configurable first-fit vs best-fit; pass a stress test of 10M random alloc/free at varying sizes; measure fragmentation
- ~800 lines of C; this single project teaches more than a semester of 'data structures'
- The process address space is regions: .text (code), .data, .bss, heap (grown via brk/sbrk/mmap), shared libraries, stack (grows down), vDSO; cat /proc/self/maps is forever reference
- mmap is more fundamental than malloc — malloc sits on top; large allocs bypass the heap and mmap directly; SQLite, LMDB, many runtimes are mmap-based
- The page cache is RAM-as-disk-cache: cat large_file > /dev/null warms it; second cat is 100x faster; most 'disk I/O' questions are page-cache questions
- Stack vs heap: lifetime ownership, not just 'where'; escape analysis bridges them in Go and Java
- Fragmentation: external (free space exists, request can't fit because non-contiguous) vs internal (waste inside an allocation); jemalloc, tcmalloc, mimalloc differ in how they fight it
- Free list design: separate lists per size class, splitting large blocks, coalescing adjacent free blocks; first-fit (fast, fragments more) vs best-fit (slower, packs tighter)
- Allocator metadata: every malloc'd block has a header (size, prev/next free pointer); attackers in W30 forge these headers (House of Force, tcache poisoning)
- mimalloc (Microsoft, github.com/microsoft/mimalloc) — often beats jemalloc; secure mode hardens against heap exploits
- snmalloc (Microsoft Research) — message-passing allocator design; excellent for many-thread workloads
- hardened_malloc (GrapheneOS) — security-focused; randomized allocations, double-free detection, separate zones for sizes
- jemalloc heap profiling: MALLOC_CONF=prof:true,prof_prefix:/tmp/jeprof then jeprof renders flame graphs of allocations; real leak hunting
- madvise advice flags that matter in production: MADV_FREE (lazy free, kernel reclaims when needed), MADV_COLD/MADV_PAGEOUT (demote cold pages), MADV_HUGEPAGE (request transparent huge pages)
- NUMA awareness: numactl --hardware, numactl --cpunodebind=0 --membind=0; multi-socket servers (and even Apple Silicon) have NUMA effects
- Memory cgroups: memory.high (soft limit with throttling), memory.max (hard limit with OOM); the right way to bound a service
- Arena allocators / region-based memory: bulk-free entire regions, no per-object free; Apache HTTPD, PostgreSQL, browsers use this — massive speedup for transient data
- BPF memleak (bcc tools) — eBPF-based leak detection without recompilation: memleak -p ``<pid>``
