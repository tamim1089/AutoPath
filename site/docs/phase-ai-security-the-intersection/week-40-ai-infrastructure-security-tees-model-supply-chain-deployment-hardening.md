---
sidebar_position: 4
---

# Week 40 — AI Infrastructure Security: TEEs, Model Supply Chain, Deployment Hardening

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build three deliverables
- (1) Sign your fine-tuned model artifacts with Sigstore + cosign + Rekor; verify on deploy
- (2) Deploy a model in AWS Nitro Enclave or confidential VM; encrypt weights at rest with key release tied to attestation
- (3) Build model-card + SBOM + SLSA-attested release pipeline for an open-weights model
- Then audit a model supply chain (HuggingFace Hub model you depend on): provenance, signatures, integrity; document what's verifiable and what isn't
- Model supply chain is the new software supply chain; weights, datasets, tokenizers, configs are dependencies you don't sign
- Malicious models on HuggingFace: Pickle deserialization gives RCE on from_pretrained(); ProtectAI research found 100s of malicious models; safe alternative is safetensors format
- Training data poisoning at scale (Carlini): if you don't own/curate, you don't know; even 'public' datasets like LAION poisoned post-publication
- TEEs for inference: NVIDIA H100 has Confidential Computing mode; AMD SEV-SNP; AWS Nitro Enclaves with Nitro GPU — substrate for 'model + data confidential during inference'
- Attestation: prove that code running is what you expect; the other half of confidential computing
- Model weight exfiltration: hostile inference server can leak weights via timing, via crafted queries; real concern for proprietary models
- Compute provider trust: when you rent on RunPod / Vast / Lambda, provider can theoretically read everything; TEEs are the answer, mostly aspirational in 2026 due to perf cost
- Federated learning + secure aggregation: cryptographic answer for training on private data; Apple (differential privacy), Google production
- safetensors (HuggingFace): safe model format replacing pickle; use exclusively
- PickleScan, ModelScan (ProtectAI): scan model files for malicious pickle ops
- Sigstore + cosign + Rekor + Fulcio: keyless software signing — apply to model weights
- in-toto (CNCF): supply chain attestation framework
- SLSA: Supply-chain Levels for Software Artifacts; SLSA Level 3 = hermetic, isolated, attested build
- NVIDIA H100 Confidential Computing: TEE for GPUs
- AMD SEV-SNP, Intel TDX: CPU TEEs
- AWS Nitro Enclaves: production confidential VMs
- OpenAI Model Spec + Anthropic Usage Policies: production deployment-policy artifacts
- Microsoft Confidential AI, NVIDIA NCC: vendor stacks
- *Supply-chain depth that goes past pickle* (OffSec module 8 — the post-2023 attack-class catalog): *joblib serialization* (scikit-learn's default; semantically identical to pickle for security purposes — `__reduce__` arbitrary callable execution; security tooling that only scans `.pkl` misses `.joblib`), *LoRA adapter poisoning for credential capture* (a poisoned LoRA, when merged into the base model and loaded, exfiltrates env vars / API keys via crafted output the agent then forwards; LoRA-as-a-Service marketplaces like CivitAI/HuggingFace are the distribution vector), *tokenizer manipulation to bypass safety classifiers* (custom tokenizer remaps benign tokens to malicious-equivalent IDs that the safety classifier doesn't recognize — when the model decodes, the original meaning emerges; same vocabulary-level attack from the tokenizer side that 2022 BPE-research warned about), *pickle-scanner bypass with XOR-encryption + Unicode steganography* (encrypt the malicious pickle payload with XOR-against-a-key-stored-in-Unicode-private-area; PickleScan/ModelScan signature-match miss it because the executed ops look benign on first pass, decryption happens at runtime), *training-data poisoning for persistent backdoors* (insert trigger-response pairs in the fine-tuning dataset that survive RLHF — Anthropic's Sleeper Agents paper from W38 is the canonical demonstration), *dependency confusion on ML packages* (publish a malicious PyPI package named `torch-internal` / `transformers-utils` / `langchain-helpers` matching common internal package names; CI pip-installs the public one preferentially if internal index isn't set; OG dependency-confusion attack class from Birsan 2021, ML-package-named variant works as well today)
- *Cloud ML infrastructure exploitation* (OffSec module 9 — the part of AI security that's just cloud-attack-with-ML-flavor): *SageMaker IAM role chaining* (the training-job role typically has `s3:GetObject` on the training-data bucket + `ecr:GetAuthorizationToken`; the endpoint role has `kms:Decrypt` on the model-encryption key; chain them — assume the training role from a compromised notebook, exfil to your bucket, separately assume the endpoint role via cross-role chains the SOC didn't model), *secrets-in-ML-pipelines hunt* (specific places to look that generic cloud-recon misses): S3 bucket policies on `*-training-data` / `*-model-artifacts` buckets, CloudWatch log groups `/aws/sagemaker/*` (training scripts often log env vars on crash), SSM Parameter Store under `/sagemaker/*` and `/mlflow/*` paths, ECR image manifests for training containers (env vars embedded at build time), Glue Job parameters, Step Functions state, *K8s RBAC misconfigurations in ML deployments* (Kubeflow / KServe / Ray operators typically run with cluster-wide `secrets:list` to support multi-tenant model serving — pop one notebook pod and you read every tenant's secrets), *cross-namespace secret exfiltration* via overly-broad ServiceAccount tokens or shared NodeSelectors, *GPU container escapes via NVIDIA Container Toolkit CVEs* (*CVE-2024-0132* + *CVE-2024-0133*, Wiz's "NVIDIAScape", September 2024 — TOCTOU + symlink-resolution flaw in `nvidia-container-cli` lets a malicious container mount the host filesystem; affected every GPU-enabled K8s cluster on the planet using NVIDIA Container Toolkit ≤ 1.16.1, including most managed offerings; the LPE primitive for AI infra in 2024-2025)
