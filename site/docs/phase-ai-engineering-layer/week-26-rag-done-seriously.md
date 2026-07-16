---
sidebar_position: 2
---

# Week 26 — RAG Done Seriously

**Difficulty:** ★★★☆☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build: full RAG end-to-end, ~2500 lines
- (1) Document ingestion (PDF, HTML, code, with format-aware parsers)
- (2) Semantic chunking (by section, code block, semantic boundary — NOT by token count)
- (3) Embed with BGE, NV-Embed, or Voyage
- (4) HNSW from W25
- (5) Hybrid search (BM25 + vector + RRF fusion)
- (6) Cross-encoder reranker (BGE-reranker)
- (7) Generation with explicit citations
- (8) Eval harness with held-out QA set, RAGAS-style metrics
- (9) Production observability: which docs retrieved per query, reranker scores, latency breakdown
- Chunking is NOT 'split by 500 tokens' — real chunking is semantic; bad chunking poisons RAG and no model fixes it downstream
- Late chunking (Jina 2024): embed WHOLE document, chunk in embedding space; preserves cross-chunk context
- RRF (Reciprocal Rank Fusion) is the standard combiner for hybrid search
- Cross-encoder rerankers: slow but accurate; pipeline = retriever → top-100 → reranker → top-10 → context
- 'Lost in the middle' (Liu et al. 2023): models attend to start and end of context, ignore middle; PUT CRITICAL INFO AT THE ENDS
- GraphRAG (Microsoft): build knowledge graph from docs via LLM extraction; query via graph + vector; better for 'global' questions over corpora
- Eval bottleneck of RAG: faithfulness (generation matches retrieved context?), context precision (top-K relevant?), answer relevance
- Document parsing 2026: ColPali / vision-LM-as-parser for PDFs (Marker, Docling), structured outputs for HTML/JSON; old OCR + bbox dying
- Query rewriting: expansion, decomposition, HyDE (hypothetical document embeddings)
- Multi-hop retrieval: retrieve, generate intermediate query, retrieve again
- Citations and grounding: every claim should cite a source chunk; structured outputs make this reliable
