---
sidebar_position: 3
---

# Week 3 — From .c to Running Process

**Difficulty:** ★★★☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Compile a 3-file C project with explicit gcc -E (preprocess), -S (assemble), -c (compile to object), then link manually — see every stage
- Inspect each stage: read the preprocessed source (see #include expansion), read assembly output (Week 5 deep), inspect object file with objdump -d, readelf -a, nm
- Build a static library (.a, archive of .o files) and a shared library (.so, loaded at runtime); see the difference in linking and deployment
- Use LD_PRELOAD to intercept malloc: write a tiny .so that wraps malloc, log every allocation; the technique behind profilers, sanitizers, AND rootkits
- ELF (Executable and Linkable Format) sections you must know: .text (code), .data (initialized globals), .bss (zero-initialized globals), .rodata (read-only constants), .rel.* (relocations), .dynsym (dynamic symbols), .got (Global Offset Table), .plt (Procedure Linkage Table)
- The dynamic linker (ld.so = /lib64/ld-linux-x86-64.so.2) is itself a program; it runs BEFORE your main(); LD_DEBUG=libs ./prog shows every resolution
- PLT/GOT lazy binding: function calls go through small stubs that resolve on first call; the mechanism attackers hijack in W29 binary exploitation
- Symbol visibility: __attribute__((visibility('hidden'))) hides symbols from other libs; why glibc upgrades don't break everything
- DT_RUNPATH vs DT_RPATH: runtime library search path; almost every 'library not found' production issue traces here
- patchelf: surgically modify ELF binaries (change interpreter, rpath, soname, needed libs) without recompiling; NixOS depends on it
- ifunc resolvers: single symbol with multiple implementations chosen at load time by CPU features (AVX-512 etc); how glibc's memcpy picks the right SIMD variant per machine
- vDSO ([vdso] in /proc/self/maps): tiny kernel-provided library mapped into your process so clock_gettime() doesn't need a syscall; why time queries are fast
- DWARF debug info: -g flag, objcopy --only-keep-debug to separate; how distros ship stripped binaries with downloadable -dbgsym packages
- Static-PIE binaries: statically linked but position-independent; modern hardened static binaries
- Why this matters for security: every binary exploitation primitive (Week 30) abuses something here — PLT/GOT overwrites, ROP gadgets in libc, symbol confusion
