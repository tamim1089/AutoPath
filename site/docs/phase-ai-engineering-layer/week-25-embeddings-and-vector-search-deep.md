---
sidebar_position: 1
---

# Week 25 — Embeddings and Vector Search Deep

**Difficulty:** ★★★☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build deliverable: implement HNSW from scratch — multi-layer skip list where each layer is a navigable graph; ~1500 lines
- Build a vector search service: ingest text → embed → store in your HNSW → query with cosine sim
- Compare recall vs latency against FAISS on same dataset
- Implement IVF-PQ (Inverted File + Product Quantization); see memory/recall tradeoff
- HNSW algorithm: greedy search at top layer (sparse, long edges), descend to denser layers, refine at base; logarithmic complexity
- HNSW params: M (out-degree ~16-32), efConstruction (build quality 100-500), ef (query quality 50-200); affect recall × latency × memory
- IVF-PQ: cluster vectors into Voronoi cells, quantize residuals with PQ; 10x compression, ~5% recall loss
- DiskANN (Microsoft): SSD-resident vector index for billion-scale; on-disk ANN with cache-aware traversal
- ScaNN (Google): fast filtered search via anisotropic quantization; underrated
- SPANN (Microsoft): hybrid memory-disk vector index
- Late interaction (ColBERT, ColBERTv2, ColPali): per-token similarity, not pooled; better recall, more storage; ColPali for PDF-as-image
- Reranking pipeline: retriever fetches top-100 (cheap, recall), cross-encoder reranks to top-10 (expensive, precision)
- Cross-encoder rerankers: BGE-Reranker (open), Cohere Rerank, Voyage Reranker, Jina Reranker
- Vector DB choice by use case: pgvector (have Postgres? default), Qdrant (best pure VDB, Rust), Weaviate (hybrid built in), Milvus (huge scale + GPU), Lance/LanceDB (columnar + vector)
- Filtered search is hard: filter-then-search misses recall; search-then-filter wastes work; modern systems integrate filtering into HNSW traversal
- Hybrid search (BM25 + vector, RRF-fused) beats vector-only 10-30% on real benchmarks
- Embeddings have geometry: cosine sim standard but Euclidean/dot matter for some models
- Modern embeddings with hard-negative mining (BGE, NV-Embed, Voyage): 5-10 pt gains on retrieval benchmarks over NLI-trained
