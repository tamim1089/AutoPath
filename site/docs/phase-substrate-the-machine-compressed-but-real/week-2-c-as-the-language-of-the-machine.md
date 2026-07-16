---
sidebar_position: 2
---

# Week 2 — C as the Language of the Machine

**Difficulty:** ★★★☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Why C now: every layer beneath your application is C or C-derived; the Linux kernel, every browser engine, every ML runtime, every malware sample you'll reverse
- Build deliverable: reimplement strdup(), memcpy(), memmove() — and explain why memmove exists when memcpy does (overlapping regions)
- Major build: a fixed-size memory pool allocator with pool_alloc(pool, size) and pool_free(pool, ptr) backed by a single mmap'd region with a free list
- Pass under valgrind --tool=memcheck — catches use-after-free, leaks, uninitialized reads
- Pass under clang -fsanitize=address,undefined — Address Sanitizer + UB Sanitizer; modern dev's safety net
- Undefined behavior is not abstract — the compiler EXPLOITS it: signed integer overflow is UB, so 'for (int i = 0; i ≤ INT_MAX; i++)' becomes an infinite loop the optimizer may delete entirely
- Strict aliasing: *(float*)&int_var is wrong (different pointer types accessing same memory); memcpy is the only portable type-pun. Linux kernel builds with -fno-strict-aliasing for a reason
- sizeof(arr) vs sizeof(ptr): in a function, arrays decay to pointers; sizeof gives pointer size, not array size; classic bug source
- Read declarations right-to-left from the name: int (*p)[5] vs int *p[5] — pointer to array of 5 ints vs array of 5 pointers; spelling matters
- volatile is NOT a synchronization primitive — it tells the compiler not to optimize a load away (used for memory-mapped I/O); threads need atomics (Week 6)
- Modern C features you must know (Gustedt's *Modern C*): *_Generic* for type-generic programming (compile-time dispatch by type), *restrict* qualifier (W4-relevant for allocator optimization), *alignas*/*alignof* for SIMD and cache-line alignment
- More Modern C corners people skip: variadic macros (__VA_ARGS__, __VA_OPT__), longjmp/setjmp for non-local control flow, async-signal-safe signal handlers (vanishingly few stdlib functions qualify), proper use of static_assert
- The C ABI is the lingua franca: Rust, Go, Python (CFFI), JavaScript (WASM), every JIT — they all call C-ABI functions; this matters when reversing or injecting
- Header files (.h) are interfaces; .c files are implementations; #include is literal text substitution — this causes many bugs
- Static vs dynamic allocation: malloc/free is dynamic (heap, Week 4); arrays declared inside functions are stack-allocated; globals are static
- Pointer arithmetic: p+1 advances by sizeof(*p) bytes, not 1 byte; this is the source of array indexing magic
- Common bugs you must internalize: buffer overflow, use-after-free, double-free, NULL deref, integer overflow, format string vuln, off-by-one
- Modern C compilers (clang, gcc): -Wall -Wextra -Wpedantic -Werror — make warnings into errors; ship clean
- Read real C: pick one open-source project (Redis, SQLite, or Linux kernel's lib/) and read 200 lines this week
