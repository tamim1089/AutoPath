---
sidebar_position: 5
---

# Week 24 — Multimodal: Vision-Language, Audio, Embeddings Foundation

**Difficulty:** ★★★☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build 1: small CLIP from scratch (vision encoder + text encoder + contrastive loss); train on small image-text dataset
- Build 2: pretrained CLIP for zero-shot image classification on ImageNet subset
- Build 3: vision-language pipeline — pretrained vision encoder (DINOv2 or CLIP image tower) + open LLM (Llama 3.1 8B) + learned MLP projection; fine-tune on LLaVA-style instruction data with frozen backbones
- CLIP (OpenAI 2021): dual encoder trained on contrastive loss over 400M pairs; substrate of all multimodal AI
- VLMs (LLaVA, Qwen-VL, Llama 3.2 Vision, Pixtral, Phi-3.5-Vision, Molmo): vision encoder + projection + LLM; often only projection is trained
- DINOv2 (Meta): self-supervised vision encoder; often beats CLIP image tower for downstream tasks
- SigLIP (Google): sigmoid loss instead of contrastive softmax; often beats CLIP
- Audio: Whisper (OpenAI) for ASR is commodity; faster-whisper / WhisperX are CTranslate2 wrappers (much faster production)
- Voice agents: STT → LLM → TTS pipeline has 1-3s latency; real-time bidirectional (OpenAI Realtime, GPT-4o, Gemini Live) skip transcription, encode audio directly
- TTS: ElevenLabs (premium), Cartesia (sub-300ms streaming), Kokoro (open, excellent for size), Piper (offline)
- Embeddings have geometry: cosine sim standard but Euclidean/dot product matter for some models; dim 768-4096
- Modern embeddings trained with hard-negative mining (BGE, NV-Embed, Voyage, Stella, GTE): crush old NLI-only models
- ColBERT / ColPali: late-interaction retrieval (token-level similarity); better recall, more storage; ColPali for PDF-as-image
- MTEB (Massive Text Embedding Benchmark): leaderboard for embedding models; check monthly
- Diffusion for image gen: DDPM, latent diffusion (Stable Diffusion), flow matching (SD3); different objective than autoregressive
- Visual grounding/segmentation: SAM (Segment Anything, Meta), Grounding DINO, OWL-ViT
