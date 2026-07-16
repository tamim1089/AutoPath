---
sidebar_position: 1
---

# Week 11 — GPU Architecture + CUDA Fundamentals

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build deliverable: hand-write CUDA kernels — (1) vector add, (2) naive matmul, (3) matmul with shared memory tiling (see 10x speedup), (4) reduction with warp-level primitives
- Profile every kernel with Nsight Systems (nsys, timeline) and Nsight Compute (ncu, kernel-level)
- Compare your kernels to cuBLAS — see how far you are from peak; instructive
- Then port one to Triton (OpenAI's GPU DSL) — productivity gain vs raw CUDA is dramatic; modern ML systems work happens in Triton
- GPU is a throughput machine, not a latency machine — thousands of threads in flight to hide memory latency
- Memory hierarchy on H100: registers (per-thread) → shared memory (per-block, ~100-228KB) → L2 (60MB) → HBM3 (80GB, ~3 TB/s); HBM bandwidth dominates ML perf
- Warp = 32 threads executing in lockstep (SIMT — Single Instruction Multiple Thread); divergence within a warp = serialization; branchless GPU code matters
- Occupancy = fraction of max threads per Streaming Multiprocessor (SM) running concurrently; high isn't always best — sometimes more registers per thread wins
- Tensor Cores: dedicated matrix-multiply units, fp16/bf16/fp8/int8; modern ML lives on these; using them is non-optional
- Coalesced vs strided memory access: 32 threads in a warp accessing 32 consecutive floats = ONE transaction; strided = 32 transactions; layout matters enormously
- GPU memory model: weak ordering; __syncthreads() for block-level sync; __threadfence() for memory ordering across threads
- Shared memory bank conflicts: 32 banks; threads in a warp accessing the same bank serialize; pad arrays to avoid
- Atomic operations on GPU: atomicAdd is cheap on shared memory, expensive on global; design around this
- Streams and async copies: cudaMemcpyAsync, cuda streams; overlap data transfer with compute — required for efficiency
- NCCL primitives (NVIDIA Collective Communications): all-reduce, all-gather, reduce-scatter, broadcast, all-to-all; vocabulary of distributed training
- Interconnects: PCIe (~30 GB/s) vs NVLink (~900 GB/s on H100) vs InfiniBand (~400 Gb/s); topology determines what parallelism is viable
- AMD ROCm and HIP: AMD's CUDA equivalent; HIP code mostly portable from CUDA via hipify; growing but NVIDIA dominates
- Triton kernels in 50 lines do what CUDA needs 500 — start there for new work, drop to CUDA only when needed
- CUTLASS (NVIDIA C++ templates for GEMM): library behind most GPU perf papers; read its examples
