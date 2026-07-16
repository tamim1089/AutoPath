---
sidebar_position: 2
---

# Week 38 — Adversarial ML: Extraction, Poisoning, Evasion

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build five experiments
- (1) Adversarial examples on image classifier — implement FGSM, PGD, Carlini-Wagner attacks
- (2) Model extraction — query a deployed model API enough to train a 'stolen' student model
- (3) Training data extraction from fine-tuned LLM (Carlini's extraction attack)
- (4) Membership inference — given a model, determine if a specific example was in training
- (5) Backdoor / training data poisoning — train model with poisoned subset, demonstrate trigger behavior
- ~2000 lines + notebooks
- Adversarial examples (Szegedy 2013, Goodfellow 2014): imperceptible perturbations cause misclassification; decade of research, still no general defense
- Robust accuracy ≠ clean accuracy; adversarial training (PGD-trained models) trades clean accuracy for robustness
- Universal adversarial perturbations (Moosavi-Dezfooli): one perturbation fools model on most inputs; image / audio / text variants
- Patch attacks: printed pattern fools object detector (Brown et al. 2017); real-world physical attacks demonstrated
- Membership inference: given model and example, predict if example was in training; privacy attack
- Training data extraction: Carlini et al. extracted memorized data (including PII) from GPT-2, GPT-Neo, then LLaMA; real privacy concern for fine-tuned models on proprietary data
- Model extraction: query API, train surrogate; Tramèr et al. 2016; now applied to LLMs
- Data poisoning: insert malicious training examples → model learns backdoor
- Carlini et al. Poisoning Web-Scale Training Datasets is Practical (2024): practically poison a portion of Common Crawl by domain-squatting expired domains
- Backdoors: trigger-based — model behaves normally except on trigger input; hidden in pretraining or fine-tuning
- Anthropic Sleeper Agents (2024): backdoors that PERSIST through safety training; sobering paper
- CleverHans, Foolbox, ART (Adversarial Robustness Toolbox): adversarial example libraries
- TextAttack: adversarial NLP attacks
- MITRE ATLAS: adversarial ML attack-and-mitigation framework; 'ATT&CK for ML'
- NIST AI Risk Management Framework: government taxonomy
- Mech interp for defense: detect backdoors and deception via interpretability tools from W19; Apollo Research's main thesis
- *Embedding attacks* — a separate attack class from the model-attack class above, with its own bug-class taxonomy. Embeddings are dense vectors; they look opaque but are NOT one-way and NOT zero-information (OffSec AI Red Team module 6 is the only structured curriculum on this). The five attack families:
- *Embedding inversion* — reconstruct original plaintext from the embedding vector. Three regimes: *supervised* (best results — train an inverter model on `(text, embedding)` pairs from the target model; Morris et al.'s *Vec2Text*, NAACL 2023, recovers near-perfect 32-token text from text-embedding-ada-002 with an inverter trained on a few million pairs; *ALGEN* = Adversarial Latent Generation, newer, faster), *zero-shot* (no training data for the target model — use a template bank like `"the {topic} of {entity} is {value}"` and beam-search over fillings to find one whose embedding matches the target), *few-shot with canary injection* (inject known canary strings into the indexed corpus, observe their embeddings, use as anchors for the inverter)
- *Membership inference on embeddings* — given an embedding-index query interface, determine whether a specific document was indexed (privacy attack on RAG); separate from training-data membership inference (W38 above) because here the model is fixed and you're attacking the *index* not the model weights
- *Attribute inference from embeddings* — extract demographic, PII, or sensitive-attribute information from embeddings even when full inversion isn't possible (gender from name embeddings, salary band from job-title embeddings, age from speech-embedding clusters); same primitive that drove fairness-research interest in embedding bias 2018-2020, weaponized
- *Vector database fingerprinting + chunk triaging* — given query-only access, fingerprint *which vector DB is behind it* by behavioral signature (HNSW vs FAISS vs Chroma vs Pinecone vs Milvus vs pgvector each have distinct distance-ordering quirks, cold-cache latency profiles, error messages on malformed queries), then *chunk-triage* the corpus by issuing canary semantic queries ("customer credit card numbers", "AWS access keys", "SSH private keys") and reading back the top-k chunks — finds the sensitive needles in million-chunk haystacks
- *Embedding collision attacks* — craft input text whose embedding collides with a target high-value chunk's embedding; when the user later queries near the target, your collision-crafted chunk is also retrieved (and contains your indirect-PI payload from W37) → poisons retrieval without poisoning the embedding model itself; modern variant of adversarial-example research applied to retrieval
