---
sidebar_position: 9
---

# Week 9 — Networking from Electrons to TLS

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Heavy week — pace yourself; this is the substrate for every inference server, service mesh, network attack, and forensic flow
- Build 1: packet capture in C using raw sockets
- Build 2: partial TCP in userspace via raw sockets — 3-way handshake, in-order delivery, retransmission, sliding window
- Build 3: HTTP/1.1 server with keep-alive and chunked encoding
- Build 4: TLS 1.3 client (via OpenSSL or rustls bindings) printing every handshake step
- NIC → driver IRQ → softirq (NET_RX_SOFTIRQ) → sk_buff → network stack → socket buffer → userspace recv(); every step has a queue (ethtool -S shows which fills)
- iptables/nftables hook Netfilter at PREROUTING/INPUT/FORWARD/OUTPUT/POSTROUTING; learn which fires when
- conntrack tracks every connection; nf_conntrack_max; when full, connections drop silently — routinely crashes K8s clusters
- XDP runs eBPF at driver level, before sk_buff allocation; Cloudflare DDoS mitigation runs here
- TCP state machine: LISTEN, SYN_SENT, SYN_RECV, ESTABLISHED, FIN_WAIT_1/2, CLOSE_WAIT, LAST_ACK, TIME_WAIT, CLOSED; ss -tn shows live states
- TIME_WAIT (2*MSL ≈ 60s on Linux): on busy clients, exhausts ephemeral ports; connection pooling, SO_REUSEADDR, tcp_tw_reuse
- Nagle + delayed ACK = classic 200ms delay on small-payload RPCs; TCP_NODELAY disables Nagle — set it on every RPC connection
- Congestion control: Reno → CUBIC (default) → BBR (Google) → BBR v3 (2023+, ECN-aware); BBR models bandwidth and RTT, doesn't use loss as signal
- Initial congestion window ~10 packets — fresh connection is slow even on fast networks → why connection reuse matters
- Bufferbloat: oversized router buffers destroy latency under load; fq_codel and CAKE are the queue disciplines that fix it
- HTTP/1.1 head-of-line: one slow request stalls others on a connection; HTTP/2 multiplexes streams but has TCP-level HoL; HTTP/3 (QUIC over UDP) fixes via independent stream retransmits
- HPACK (HTTP/2) / QPACK (HTTP/3) header compression — 50%+ header byte savings
- Server-Sent Events (SSE, text/event-stream): the right protocol for LLM token-by-token streaming; every LLM API uses it
- TLS 1.3 dropped a LOT (RSA KX, RC4, MD5, SHA-1, AES-CBC, compression); what's left is short and clean; RFC 8446 is genuinely readable
- Certificate Transparency: every public CA-issued cert is logged to append-only Merkle logs; browsers check via SCTs
- mTLS: client also has a cert; service-mesh identity primitive; SPIFFE/SPIRE is the standard for internal PKI
- Post-quantum TLS (ML-KEM/Kyber): Chrome supports X25519MLKEM768 already; real concern by 2027 for long-lived data
