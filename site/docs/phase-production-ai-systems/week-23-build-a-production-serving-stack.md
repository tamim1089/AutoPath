---
sidebar_position: 4
---

# Week 23 — Build a Production Serving Stack

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build deliverable: a COMPLETE LLM serving system, ~2000 lines
- (1) FastAPI or Rust-axum HTTP front with SSE streaming
- (2) Request queue with priority + rate limit per user/tenant
- (3) Continuous batching scheduler
- (4) KV cache management with prefix caching
- (5) Structured output enforcement (Outlines or XGrammar)
- (6) Prometheus metrics with latency histograms (p50, p95, p99)
- (7) OpenTelemetry traces through every model call
- (8) Deployed in K8s on real GPU (Runpod, Modal, Lambda Labs)
- (9) Benchmark vs vLLM on same hardware — honest about gaps
- Prefill-decode disaggregation in production: different GPUs for prefill vs decode; NVIDIA Dynamo, Mooncake — 2024+ frontier architecture
- Prefix caching: SGLang RadixAttention stores prefix KV in radix tree; Anthropic and OpenAI expose this via API (prompt caching)
- Multimodal serving in production has its own architectural patterns (Inference Engineering ch6): VLMs need image-encoder + LM stages each with own GPU pool (potentially disaggregated); ASR (Whisper) and TTS (Cartesia/Kokoro) need chunked streaming protocols; video generation needs *context parallelism* across GPUs because a single 5-second video is too much KV for one card
- Modern production primitives (Inference Engineering ch7): NVIDIA NIMs (NVIDIA Inference Microservices — containerized, attestation-signed model deployments with managed scale), scale-to-zero with cold-start mitigation (pre-warm pools, weight streaming), geo-aware load balancing for global users, zero-downtime model swaps (canary by header), async inference for long-running, SSE/WebSocket streaming for token-by-token output
- Cost: A100-80GB ~$2/hr, H100-80GB ~$3-5/hr, spot ~50% off; reservation changes economics
- Tokens-per-dollar is the unit-economics metric; calculate yours
- Multi-tenancy: priority queues, fair scheduling per user, request preemption
- Graceful degradation: when overloaded, shed load by dropping low-priority requests, not by getting slower for everyone
- Autoscaling on GPU: model load is 10-60s; HPA needs custom metrics; KEDA for queue-depth scaling
- Observability: per-request token counts, time-to-first-token (TTFT), inter-token latency, total latency, GPU util, KV cache util
- Engines to know: vLLM (open default), SGLang (agent workloads), TGI (HuggingFace), TensorRT-LLM (NVIDIA, fastest but brutal config), llama.cpp (CPU/edge), MLX (Apple), exllamav2/v3 (single-GPU), lmdeploy (InternLM)
- Managed APIs to benchmark: Together AI, Fireworks AI, DeepInfra, Replicate, Modal — know their per-million-token pricing
