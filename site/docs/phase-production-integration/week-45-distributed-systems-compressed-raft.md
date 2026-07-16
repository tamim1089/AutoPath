---
sidebar_position: 1
---

# Week 45 — Distributed Systems Compressed (Raft)

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Build: implement Raft from scratch
- Use MIT 6.5840 lab specs: pass partition test, leader-death test, log compaction test
- ~2000 lines Go or Rust
- Then add a small replicated KV store on top of your Raft
- THIS IS THE SINGLE MOST VALUABLE WEEK FOR DISTRIBUTED SYSTEMS HIRING — a working Raft impl in your repo is the credential
- Raft is leader-based consensus; safer/simpler reformulation of Paxos by Ongaro & Ousterhout
- Implementation gotchas: persistent state must be on stable storage BEFORE responding to RPC (back to fsync from W10)
- Log entries applied in order; never apply a log entry whose predecessor isn't applied
- Leader transfer ≠ leader election; safe leader transfer requires log-up-to-date check
- Membership changes: joint consensus (paper's method) or single-node-at-a-time; getting this wrong = split brain on different views of membership
- Distributed-systems primitives you need alongside Raft (Tanenbaum's *Distributed Systems: Principles and Paradigms* is the canonical text): Lamport's logical clocks and vector clocks (ch6 — happened-before from W6 applied to message ordering across nodes); election algorithms (Bully, Ring, Large-Scale; ch6.5); mutual exclusion in distributed systems (ch6.3 — centralized, decentralized, distributed, token-ring variants)
- Distributed commit beyond Raft: two-phase commit (2PC) blocks on coordinator failure; three-phase commit (3PC) adds pre-commit phase to avoid blocking but assumes synchronous network — Tanenbaum ch8.5 walks through both
- Consistency models taxonomy (Tanenbaum ch7): continuous consistency (numerical bounds), data-centric (sequential, causal, FIFO, weak, release, entry), client-centric (eventual, monotonic reads, monotonic writes, read-your-writes, writes-follow-reads)
- Distributed naming beyond DNS (Tanenbaum ch5): flat naming via DHT (Chord, Pastry, CAN), structured naming (name spaces, name resolution), attribute-based naming (LDAP)
- RPC mechanics deep (Tanenbaum ch4): parameter passing semantics (value vs reference is hard distributed), asynchronous RPC, message-oriented vs stream-oriented communication, gossip-based dissemination
- Clocks in distributed systems: NTP can drift 10s of ms, jump backward; clock_gettime(CLOCK_MONOTONIC) is monotonic, gettimeofday is not
- Linearizability ≠ 'we use Raft'; property of how the client interacts; need read leases or read indexes for linearizable reads
- PACELC: under Partition, trade Consistency vs Availability; Else, trade Latency vs Consistency; CAP is the special case
- 'Exactly-once' is at-least-once + idempotency + dedup, NOT a transaction protocol; Kafka 'exactly-once' is this pattern
- Service-architecture patterns above Raft (*Software Architecture: The Hard Parts*): orchestration vs choreography for cross-service workflows (ch11); *transactional sagas* for distributed transactions without 2PC — Epic, Phone Tag, Fairy Tale, Time Travel, Fantasy Fiction, Horror Story, Parallel, Anthology (ch12, each a different combination of communication × consistency × coupling)
- More Hard Parts patterns: stamp coupling vs strict contracts (ch13), *architectural quantum* (ch2 — independently deployable units with high static + dynamic coupling), polyglot persistence (ch6), data ownership (ch9 — single/common/joint), *data mesh* (ch14 — analytical data as a product), ADRs (Architectural Decision Records), fitness functions for architecture
- Distributed systems testing: Jepsen (adversarial), Antithesis (deterministic simulation testing), TLA+ (formal specification)
- etcd raft library, hashicorp/raft, openraft (Rust): production references — READ AFTER BUILDING YOURS
- TigerBeetle: Viewstamped Replication for financial transactions; deterministic + embeddable; different consensus lineage
- FoundationDB: most rigorous distributed DB; deterministic simulation testing; read architecture
- Multi-Raft: many Raft groups, one per shard/range; pattern for partitioned distributed DBs (CockroachDB, TiDB)
- Beyond Raft: EPaxos (no leader, anyone can propose), Flexible Paxos, HotStuff (BFT linear comm), Tendermint (BFT)
- Byzantine fault tolerance (PBFT, HotStuff): malicious nodes, not just crashes; blockchains; not 'our 5 servers in one DC'
