---
sidebar_position: 3
---

# Week 22 — Distributed Training: FSDP, ZeRO, Tensor & Pipeline Parallel

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build: 2-4 rented GPUs (Runpod/Lambda Labs, ~$50-100); train same small transformer with three strategies
- (1) DDP — replicate model, split batch
- (2) FSDP / ZeRO-3 — full sharding of params/grads/optimizer states
- (3) Tensor parallelism via Megatron-style splits — split each layer matmul across GPUs
- Compare throughput, memory, communication overhead
- 3D parallelism: data parallel + tensor parallel + pipeline parallel; frontier training is all three
- Sequence parallelism (Megatron): split along sequence dim to reduce activation memory; critical for long-context training
- Activation checkpointing: recompute activations in backward; cost 33% more compute, 4-8x less memory
- All-reduce is the hot path: NCCL ring all-reduce, tree all-reduce; topology matters — NVLink intra-node, InfiniBand inter-node
- Communication-compute overlap: hide all-reduce behind backward compute; difference between 60% and 90% MFU
- MFU (Model FLOPs Utilization) = achieved FLOPs / theoretical peak; KPI of training infra work; 50-65% good, 70%+ great
- Mixed precision: master weights fp32, compute bf16, loss scaling for fp16 to prevent underflow (bf16 doesn't need scaling)
- Recovery from training failures (OOM, NaN, machine drop) is real engineering at scale; checkpoint frequently, automate restart
- Pipeline parallelism: split model into N stages; bubble overhead from warmup/cooldown; GPipe vs PipeDream-Flush vs 1F1B schedules
- Tensor parallelism: split matmul across GPUs; requires all-reduce after parallel matmul; communication-intensive; works well within node (NVLink)
- FSDP2 (PyTorch native): modernized FSDP API; production at Meta
- DeepSpeed ZeRO++: communication-efficient ZeRO with hierarchical compression
- Topology-aware training: rack-aware all-reduce, hierarchical comm; matters for >256 GPU jobs
- Slurm, Ray Train, Kubeflow: cluster orchestration for ML training jobs
