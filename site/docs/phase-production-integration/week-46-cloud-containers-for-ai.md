---
sidebar_position: 2
---

# Week 46 — Cloud + Containers for AI

**Difficulty:** ★★★☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build (track 1): container runtime from scratch in Go
- clone() with CLONE_NEWNS | CLONE_NEWPID | CLONE_NEWNET | CLONE_NEWUTS | CLONE_NEWIPC | CLONE_NEWUSER
- pivot_root() into extracted OCI image
- cgroups v2 limits (memory, CPU, IO)
- Run a process inside; verify isolation
- ~800 lines
- Build (track 2): deploy your W23 serving stack to real cloud
- Managed K8s (EKS / GKE) with Karpenter / GPU-aware autoscaling
- OpenTelemetry observability + Prometheus + Grafana
- IAM with least privilege (and OIDC for CI, no long-lived keys)
- NetworkPolicy + service mesh mTLS
- Signed container images (cosign + Sigstore)
- Calculate monthly cost — track tokens/hr, dollars/hr
- Containers are processes with namespaces + cgroups; not magic
- GPU scheduling in K8s: NVIDIA device plugin, time-slicing, MIG (Multi-Instance GPU on A100/H100); real ops constraint for inference clusters
- Spot instances cut cost 60-90%; inference can tolerate, training requires checkpointing strategy
- Egress is the dark cost ($0.09/GB out of AWS); multi-region for model serving = $$$
- IAM is THE control plane; misconfigured IAM is #1 cloud breach (Capital One 2019, dozens since)
- Confidential VMs for sensitive inference workloads (from W40)
- runc, crun, youki, gVisor, Kata Containers, Firecracker: container runtimes spectrum (perf ↔ isolation)
- Cilium: eBPF-based CNI + service mesh; replaces kube-proxy
- Karpenter (AWS): smarter cluster autoscaler
- KServe, Ray Serve, Triton Inference Server: model serving on K8s
- vLLM Production Stack: github.com/vllm-project/production-stack
- Modal, Runpod, Lambda Labs, vast.ai, CoreWeave, Crusoe: GPU clouds; pricing varies 3-10x
- OpenTofu, Pulumi, Crossplane: IaC (OpenTofu is the post-HashiCorp open fork)
- ArgoCD, Flux: GitOps; cluster state in git, controller reconciles
- Backstage: developer portal / IDP
- Tailscale: mesh VPN replacing OpenVPN/IPsec; WireGuard + identity
- Network automation for the GPU cluster side (Oswalt/Adell/Lowe/Edelman *Network Programmability and Automation*, 2nd ed O'Reilly 2023) — the same Cisco/Juniper/Arista devices from W34 (network-device attacks) are what you'll manage from this side: *Netmiko* (Kirk Byers' Python SSH library for legacy CLI) → *NAPALM* (multi-vendor abstraction) → *Nornir* (parallel automation framework, the modern Ansible-for-network) → *Ansible network modules* + *Puppet* + *Chef*. Modern device APIs: *NETCONF* (XML-over-SSH, RFC 6241), *RESTCONF* (HTTP/JSON variant), *gNMI* (gRPC + YANG models — Google's, used by Arista &amp; Juniper). Configuration as code with YANG models. SDN controllers (*OpenFlow*, *OpenDaylight*, *Cisco ACI/APIC*). For AI infra specifically: RoCE / InfiniBand fabric management, BGP-EVPN for spine-leaf, the network team's job at every GPU-cluster operator
- DevSecOps as a real job category — security integrated into every SDLC phase rather than as a separate gate. The Packt *DevSecOps for Azure* playbook (Sandbu) maps cleanly to any stack: *Plan phase* — threat modeling with Microsoft Threat Modeling Tool (STRIDE methodology) or Mozilla RRA (Rapid Risk Assessment); *Pre-commit* — IDE security plugins (Snyk, GitHub Copilot Security), git pre-commit hooks (*detect-secrets*, *detect-private-key*, gitleaks); *Source control* — GitHub Advanced Security (CodeQL semantic SAST, Dependabot, secret-scanning + *push protection*) or Azure DevOps equivalents, branch protection rules requiring reviewers + status checks; *Build phase* — *Microsoft Security DevOps extension* (multi-tool wrapper that runs CredScan + ESLint security rules + Bandit + Trivy + Checkov + tfsec + Terrascan in one CI step), GHAS dependency-scanning in pipelines, signed builds with Sigstore + cosign; *Test phase* — DAST tools (OWASP ZAP automation, Burp Enterprise) in staging pipelines, IAST agents in test environments; *Release* — SBOM generation (Syft, CycloneDX), provenance attestations (SLSA framework), container-image signature verification at admission (Kyverno, OPA Gatekeeper); *Operate* — Microsoft Defender for Cloud / AWS Security Hub / GCP Security Command Center for CSPM, drift detection on IaC, runtime protection from W41 stack. "DevSecOps engineer" / "AppSec engineer" / "Platform Security engineer" are real 2026 job titles paying $180-350K; if your capstone Track D (agent platform) or Track F (LLM-assisted SOC) ships with a full DevSecOps pipeline visible in the repo, that's a hiring-grade artifact
