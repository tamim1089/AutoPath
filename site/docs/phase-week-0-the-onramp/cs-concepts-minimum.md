---
sidebar_position: 4
---

# CS Concepts Minimum

**Difficulty:** ★☆☆☆☆
**Time:** 3-5 days

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- What is a function: input → process → output; pure vs side-effecting
- Recursion vs iteration: when each is natural; base case + recursive case mental model
- Big-O intuition (not memorization): O(1) constant, O(n) linear, O(n²) quadratic, O(log n) logarithmic; when scale matters
- Data structure shapes: array (contiguous, fast index), linked list (chained, fast insert), hash table (key→value, fast lookup), tree (hierarchical), graph (arbitrary relationships)
- Stack vs heap: stack is fast LIFO function-call memory; heap is slow general-purpose; relevant Week 4 onward
- What a process is: a running program, its own memory, its own scheduler slot
- Bits and bytes: 8 bits = 1 byte; binary (base 2), hex (base 16, easier for humans reading bytes)
- Two's complement: how negative integers are stored; why integer overflow wraps around
- ASCII vs UTF-8: ASCII is 7-bit English-only; UTF-8 is variable-length, encodes every Unicode codepoint
- What a syscall is (briefly): your program asking the kernel to do something privileged (open file, send packet); Week 1 explains the rest
- What an API is: a contract for how to call something; REST, function signatures, library APIs — all the same concept
- Client vs server: who initiates the connection; you'll be writing both this year
- Compilation vs interpretation: C compiles to machine code, Python is interpreted (with bytecode under the hood); JIT is in between
- Optional but high-leverage: *Nand2Tetris / Elements of Computing Systems* takes you from a single NAND gate to a working OS — the clearest mental model of 'how a computer is a computer' that exists
- Goal: when you read 'the model runs in a separate process and the parent does fork/exec' in Week 7, you have a faint mental image
