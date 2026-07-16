---
sidebar_position: 3
---

# Week 31 — Reverse Engineering

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build: reverse 3 binaries
- (1) A CrackMe — find the password without running it
- (2) An older open-source binary (Coreutils ls with source available); reverse it, compare to source
- (3) A defanged historical malware sample from MalwareBazaar; detailed teardown
- Use Ghidra primarily, IDA Free or Binary Ninja secondarily, radare2/rizin for scripting
- Write Python Ghidra scripts to automate parts of analysis
- Static analysis (read code without running) vs dynamic (run, observe); both needed
- Function recognition: signatures (BinDiff, FLIRT, Lumina); compiler optimization mangles signatures; manual recognition often needed
- Stripped binaries: no symbols, no debug info; function boundaries via control flow
- String decoding: many malware variants encrypt strings; find decode routine and call it from your RE tool
- Anti-analysis: anti-debug (IsDebuggerPresent, ptrace self-attach), anti-VM (CPUID, timing), packers (UPX trivial, Themida hard), control-flow obfuscation
- Decompilers (Hex-Rays, Ghidra) are HEURISTICS; output lies in subtle ways; verify against assembly
- ABI and calling convention recognition essential; varies across compilers (MSVC x64 ABI, System V AMD64 ABI)
- Cross-references (xrefs): who calls this, what reads this — primary navigation tool
- Android APK RE deep workflow (Nu1L Handbook ch4): APK structure (AndroidManifest.xml, classes.dex, resources, native libs), DEX bytecode, smali (assembly-like for DEX), JADX (DEX → readable Java), JEB (commercial decompiler with strong analysis), Frida runtime hooks for live behavior modification, Xposed framework for system-wide method hooking, anti-debug detection (ptrace, Debug.isDebuggerConnected, /proc/self/status), ARM/native .so unpacking
- iOS RE workflow (the Android counterpart most paths skip; Jonathan Levin's **OS Internals Vol III: Security &amp; Insecurity* is the canonical reference and the same book referenced again in W33 for kernel exploitation): IPSW firmware unpack (img4 → kernelcache extraction → lzfse decompression), kernelcache symbolication (Levin's *joker* tool, ipsw CLI), *dyld_shared_cache* extraction (every system framework binary is preloaded into one giant cache — analysis means splitting it first), MachO format (load commands, segments/sections, dyld bind/lazy bind opcodes), class-dump for Objective-C class hierarchies, jtool2 / otool for symbol + segment inspection, Frida + objection on jailbroken devices for runtime hooking, Theos for tweak development. iOS app analysis: most App Store binaries are FairPlay-DRM encrypted — you decrypt by running on a jailbroken device and dumping decrypted text from memory (frida-ios-dump, bagbak); only then static analysis works
- ARM RE depth (Azeria's *ARM Assembly Internals &amp; Reverse Engineering* is the book-length treatment; the path through Practical RE ch2 is condensed) — Armv8-A is now everywhere: Apple Silicon (M1/M2/M3/M4), Android (essentially every device), iOS, AWS Graviton, Ampere servers, Raspberry Pi, automotive, every IoT SoC. You need: AArch64 vs AArch32 execution states, A64 vs A32 vs T32 (Thumb) instruction sets and how to switch between them mid-binary, addressing modes (offset/pre-indexed/post-indexed/literal PC-relative), LDR/STR variants, exception levels EL0 (userland) / EL1 (kernel) / EL2 (hypervisor) / EL3 (secure monitor) and how malware/exploits use the EL boundaries, TrustZone (Secure World vs Normal World — where DRM and mobile-pay secrets live), the ELF dynamic loading flow on ARM (GOT, PLT, TLS access models). Same primitives reappear in W42 mobile forensics + Linux memory forensics
- Timeless Debugging (record + replay execution and step *backward* through any past point) — WinDbg has TTD (Time Travel Debugging) since 2017, on Linux *rr* from Mozilla is the production tool; cited again in W48 production debugging because Heisenbugs become tractable when you can step backward from the crash; used in RE to chase "how did this register get this value 3 million instructions ago" without re-running
- Intel Pin instrumentation (PinTool) — Nu1L Handbook ch5.7: write C++ tools that hook into any binary at runtime; trace executed instructions, modify memory live, log function calls; automated RE primitive used in CTF and malware analysis (e.g., counting executed instructions, recording command tracks, modifying memory between checks)
- Symbolic execution recap (angr): solve 'find input reaching this branch' automatically; combines with Pin tracing for hybrid analysis
- Ghidra: NSA's tool, free; mainstream IDA Pro alternative
- IDA Free / IDA Pro: historical industry standard; Hex-Rays decompiler best-in-class
- Binary Ninja: commercial, great Python scripting, modern UX
- rizin / Cutter: open-source alternative; fork of radare2
- frida: dynamic instrumentation; inject JS into native processes; 'DTrace for everything' on mobile/desktop
- dnSpy / ILSpy: .NET decompilation
- JADX: Android (DEX → Java)
- apktool: Android APK disassembly
- IDA scripting / IDAPython / IDC — the automation primitive that turns multi-hour analysis into seconds when you have 50+ similar functions to annotate (string-decryption loops, junk-code patterns, opaque predicates, indirect-call resolution); IDA SDK in C++ lets you write full plugins (the find-memcpy and indirect-call plugins in Earnshaw's *Reverse Engineering Code with IDA Pro* are template-quality examples to crib from); Ghidra equivalent is Ghidra Scripting in Python/Java; Binary Ninja has the best Python API of the three
