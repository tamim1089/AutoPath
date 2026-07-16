---
sidebar_position: 5
---

# Week 19 — Mechanistic Interpretability + Sparse Autoencoders

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- THIS WEEK IS WHY YOU SAID YOU CARE ABOUT AI — mech interp is where you understand what a transformer actually does internally
- Build deliverable 1: use TransformerLens to load GPT-2 Small, hook into every activation, visualize attention patterns; find the induction heads (the canonical interpretability result)
- Build deliverable 2: train a small Sparse Autoencoder (SAE) on the residual stream of GPT-2 Small or Pythia-70M using SAELens
- Build deliverable 3: identify 10 features in your SAE by inspecting max-activating examples; find one circuit using these features; document
- Activation patching: causally test if a circuit you've identified is the one doing the work; replace activations from a 'clean' run into a 'corrupted' run and see what's restored
- Path patching: more precise than activation patching; isolates the SPECIFIC path through the network used for a computation
- Logit lens (nostalgebraist): unembed intermediate residual streams to see what tokens the model is 'considering' at each layer; reveals computation in progress
- Probing: train a linear classifier on intermediate activations to detect features; works because many concepts are LINEARLY represented in the residual stream (linear representation hypothesis)
- The residual stream is the central object of mech interp; every attention head and MLP layer reads from and writes to it
- Attention heads perform specific operations: copy, move, suppress, induce; the induction head (Olsson et al. 2022) is the canonical example — implements in-context learning
- Superposition (Elhage et al. 2022): models represent FAR more features than they have dimensions, by storing them in superposition; SAEs decompose this
- Sparse autoencoders: train an overcomplete autoencoder (more features than dimensions) with sparsity penalty; learned features are approximately monosemantic
- Top-K SAE, Gated SAE, JumpReLU SAE: successive architectural improvements over vanilla SAEs; JumpReLU is current SOTA
- Feature splitting / absorption: when SAE width increases, features fracture into finer ones; reflects real hierarchical structure
- Anthropic's 'Towards Monosemanticity' (2023) → 'Scaling Monosemanticity' (2024) lineage — required
- Steering vectors: identify a direction in residual stream that corresponds to a behavior; add it during inference to amplify/suppress behavior; Anthropic 'sycophancy steering'
- Activation steering for safety: detect deception, refusal, harmful intent via probes on activations; the AI safety application
- TransformerLens (Neel Nanda): canonical mech interp library; hook into ANY activation of ANY HuggingFace transformer with one line
- nnsight (David Bau, Northeastern): pythonic interpretability over even very large models; includes remote execution on hosted weights
- SAELens (Joseph Bloom): train SAEs on any HuggingFace transformer
- Neuronpedia: browse documented features in real models; 'GitHub for circuits'
- Goodfire AI: productized interpretability — tools to steer and edit models via features
