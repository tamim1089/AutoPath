---
sidebar_position: 4
---

# Week 14 — Classical Architectures + Road to Attention

**Difficulty:** ★★☆☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Brief week — context for what makes the transformer special; you need it to appreciate Week 15-19
- Build 1: small CNN on CIFAR-10 — Conv2d, BatchNorm, ResNet-style skip connections; understand image classification
- Build 2: small LSTM language model on text — see why RNNs were limited, why attention was invented
- Build 3: sequence-to-sequence model with Bahdanau attention (the original attention from 2014); see the seed of modern transformers
- Read the original papers AFTER building each — you'll appreciate them more
- ResNet skip connection (He et al. 2015) — the single most important architectural insight pre-transformers; enabled training of very deep networks
- LSTMs solve vanishing gradients via gates (input, forget, output); understanding RNNs is needed to understand why transformers won
- Attention origin: Bahdanau 2014 — alignment for neural machine translation; self-attention (Transformer 2017) generalized this
- Why CNNs win on images: locality + translation equivariance baked into the architecture; ViT (Vision Transformer) showed transformers can win at scale anyway
- Encoder-only (BERT, RoBERTa, DeBERTa): bidirectional, good for classification and embeddings
- Decoder-only (GPT family, LLaMA, Mistral, Qwen): unidirectional, good for generation
- Encoder-decoder (T5, BART, original transformer): cross-attention between encoder output and decoder input; good for translation, summarization
- Sutton's Bitter Lesson: general methods that scale with compute win over hand-crafted features; why 'more data + more params + transformer' beat everything
- *Mobile and efficient architectures* — the architecture family for edge deployment and IoT inference (Warden &amp; Situnayake's *TinyML* + the *Deep Learning Patterns and Practices* mobile chapter are the references): *MobileNet v1* introduces *depthwise separable convolutions* — split the standard 3D convolution into a depthwise step (one filter per input channel) + pointwise step (1×1 conv to mix channels) — 8-9x fewer operations, ~1% accuracy drop; *MobileNet v2* adds inverted residuals (expand channels → depthwise → project back down) and linear bottlenecks; *SqueezeNet* uses Fire modules (squeeze layer of 1×1 filters + expand layer of 1×1+3×3) for AlexNet-class accuracy in 50x fewer parameters; *ShuffleNet v1* uses pointwise group convolutions + channel shuffle to cut cost further; these architectures directly feed into W46's edge-AI deployment and W46's IoT security (the malware running on ARM routers uses these weight patterns)
- *SE-Net* (Squeeze-and-Excitation, Hu et al. 2018 CVPR) — channel attention as a re-usable architectural module: globally pool each feature map (squeeze), pass through a small FC bottleneck to generate per-channel weights (excite), multiply back into the feature maps; 10% fewer error rate at same FLOPS; applied as a drop-in 'SE link' to ResNet/Inception blocks; same attention concept that later appears in Transformer self-attention, just applied to convolutional channels first
- *Autoencoders* as an architecture class (separate from LLMs, relevant from W14 through W43): encoder compresses input to a latent code, decoder reconstructs it; trained to minimize reconstruction loss. Four useful variants: *sparse autoencoders* (sparsity penalty on the code — features interpretable, same primitive as W19 mechanistic interpretability on LLMs), *denoising autoencoders* (corrupt input, learn to reconstruct clean — the pretext task that trains features resilient to noise; foundation of BERT's masked language modeling and diffusion models), *variational autoencoders / VAEs* (make the latent space a probability distribution — sample from it to generate new examples), *super-resolution autoencoders* (low-res → high-res, used in upscaling pipelines); in W43 (ML for Security), autoencoders trained on benign network traffic are the standard anomaly-detection baseline (high reconstruction error = anomalous)
- *TF Lite / quantization for edge deployment* (chapter 8 of Warden's Deep Learning Patterns is the reference): post-training quantization converts float32 weights → int8 (4x size reduction, 2-4x latency reduction on CPUs/MCUs), TF Lite conversion for mobile/embedded deployment (.tflite format), TF Lite delegate API for hardware acceleration (NNAPI on Android, CoreML on iOS, EdgeTPU on Coral USB); this is the pipeline for getting W14 architectures onto W46's IoT/edge targets — same process adversarial ML practitioners (W38) use when deploying patch-resistant models on embedded vision systems; TFRecord as the production data pipeline format (binary serialized tf.train.Example, 3-5x faster than reading raw images, enables shuffling without I/O bottlenecks)
- CLIP (OpenAI 2021): contrastive image-text learning; substrate of multimodal AI; every modern vision-language model traces here
- Diffusion models (DDPM, latent diffusion / Stable Diffusion): image generation via reverse-diffusion process; different objective than autoregressive; worth understanding the math
- Whisper (OpenAI): encoder-decoder transformer for speech; why ASR became commodity
- timm library (Ross Wightman) — the PyTorch image models standard collection; read for design patterns
- Hugging Face Hub — 'GitHub of models'; create an account; you'll publish to it during capstone
