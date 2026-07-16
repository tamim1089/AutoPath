---
sidebar_position: 7
---

# Week 7 — Processes, Threads, Schedulers

**Difficulty:** ★★★☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build deliverable 1: a mini-init in C — fork 3 worker children, reap on death, respawn; SIGTERM handler drains gracefully; Unix-socket control plane
- Build deliverable 2: a user-space cooperative scheduler using ucontext (or setjmp/longjmp) with epoll integration for I/O readiness; ~700 lines
- You have just written, in miniature, what Tokio, Go's runtime, Node's libuv, and Python's asyncio all do
- On Linux, pthread_create() is clone() with shared flags; a thread IS a process with different sharing — same primitive, different sharing scopes
- fork() is copy-on-write: forking a 4GB process is cheap until the child writes; Redis background saves use this
- Zombies and orphans: PID 1 must reap dead children; else zombie processes leak; THE container gotcha (Week 45)
- Signals are async-signal-unsafe — most signal handlers people write are broken because they call printf() or malloc() (not async-signal-safe)
- signalfd: turn signals into file descriptors readable in your event loop; the modern way
- prctl(PR_SET_PDEATHSIG, SIGTERM): make child die when parent dies; single most useful syscall for reliable supervisors
- Linux scheduler: CFS (Completely Fair Scheduler), transitioning to EEVDF in recent kernels; vruntime-based fair share
- nice for soft priority; chrt/SCHED_FIFO/SCHED_RR for realtime; SCHED_DEADLINE for earliest-deadline-first (audio, robotics)
- Cooperative vs preemptive: Tokio is cooperative — a long-running task starves others; Go was cooperative pre-1.14, now async-preemptive
- Work-stealing (Go, Tokio, Rayon) vs FIFO queues (Node single-threaded); different load shapes win
- M:N threading: many user-space tasks on few OS threads; goroutines, Tokio tasks, Java 21 virtual threads
- Priority inversion crashed Mars Pathfinder; priority inheritance fixes it; relevant for realtime
- sched_ext: write your own kernel scheduler as eBPF programs (kernel 6.12+); Facebook uses it in prod
- glommio (Rust, github.com/DataDog/glommio): thread-per-core io_uring runtime; different paradigm than Tokio
- tokio-console: live introspection of a running Tokio runtime; like top for async tasks; catches blocking-the-executor instantly
