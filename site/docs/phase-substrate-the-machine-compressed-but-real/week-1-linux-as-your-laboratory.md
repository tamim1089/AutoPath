---
sidebar_position: 1
---

# Week 1 — Linux as Your Laboratory

**Difficulty:** ★★☆☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- The thesis of this year: computing is observable, not magical; you install that habit this week
- Build deliverable: a C program + shell script pair that spawns 5 child processes via fork(), uses setrlimit() to cap their resources, opens 100 files in each, then inspects them via `/proc/<pid>/{status,maps,fd,limits}` and prints a unified report
- Bonus deliverable: a bpftrace one-liner that traces every openat() syscall on your system live — see what every process opens
- /proc is the kernel exposing its data structures as files; not a real filesystem, just a kernel API in file form
- /proc/``<pid>``/maps shows you exactly what mmap() did for that process — every memory region with permissions
- /proc/``<pid>``/stack shows the kernel call stack of a blocked process — gold for debugging hangs
- /proc/``<pid>``/status (State: field) tells you whether process is Running, Sleeping, or in uninterruptible Disk-wait (D-state, can't be killed)
- /proc/``<pid>``/fd/ — every open file descriptor; resolve symlinks to see what files (and sockets, pipes, devices) are open
- Everything is a file descriptor: regular files, sockets, pipes, eventfd, signalfd, timerfd, inotify, pidfd, memfd — networking and IPC stop being separate categories
- strace -f -e trace=openat,read,write,connect ``<prog>`` — three syscalls reveal what any program actually does; the syscall boundary IS the boundary between your code and 'magic'
- ulimit / RLIMIT_NOFILE / RLIMIT_NPROC — production limits you will hit; 'too many open files' originates here
- /proc/sys/ and sysctl — every kernel knob: vm.swappiness, net.ipv4.tcp_*, fs.file-max — know these exist
- nsenter and unshare: enter and create kernel namespaces from the command line; this is how you debug containers — Week 45 in miniature
- pidfd_open, pidfd_send_signal: the modern race-free way to manage processes; old kill(pid, sig) has TOCTOU race (PID reuse)
- bpftrace as your forever-tool: write tiny scripts that hook into any kernel tracepoint — you'll use this in Weeks 1, 31, 40, 46
- auditctl / auditd: production-grade syscall auditing; how SOC teams know what happened on a box (Week 40 will use this)
- Capabilities, not root: capset(2), setpriv --inh-caps -all — the right privilege model; 'run as root' is the wrong one
