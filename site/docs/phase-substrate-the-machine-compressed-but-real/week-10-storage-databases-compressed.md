---
sidebar_position: 10
---

# Week 10 — Storage + Databases, Compressed

**Difficulty:** ★★★★☆
**Time:** 1 week

*Note pending generation. Run the writer to produce this note.*

## Sub-topics

- Heavy week; aim for working basics on each, not perfection — you'll revisit storage in Block 4 (vector DBs) and Capstone
- Build 1: write-ahead log library in C — append-only file, fsync on commit, recovery on startup; three modes (per-write fsync, group commit, O_DSYNC); benchmark
- Build 2: disk-backed B+ tree with fixed-size pages, internal nodes with separators, leaves with values, split on overflow, merge on underflow
- Build 3: basic LSM tree with memtable (skip list), immutable memtable flush to SSTable, simple compaction
- fsync = force durable persistence through disk write cache to NV storage; 1-10ms on modern systems; THE OLTP bottleneck
- fdatasync syncs data but not metadata (mtime, atime); faster when applicable
- Filesystem journaling protects the FS metadata, not your data — your data still needs fsync
- Lost-write window: between write() returning success and fsync() success, data is in page cache; crash here = loss
- Filesystems may LIE about fsync if disk has write cache without battery backup; enterprise SSDs have Power-Loss Protection (PLP), consumer don't
- Group commit: batch many writes, single fsync at end; massive throughput gain at slight latency cost
- B+ tree: low read amp (1 disk read per level), high write amp (in-place updates dirty pages); fanout sized to page (4K-16K)
- LSM tree (Log-Structured Merge-tree): high read amp (must check multiple SSTables), low write amp (sequential writes only); compaction manages read amp
- Compaction strategies: leveled (LevelDB/RocksDB), size-tiered (Cassandra), universal; write amp ≈ 2 × num_levels for leveled
- Bloom filter per SSTable to skip on reads (1% false positive ≈ 10 bits/key); skipped reads are huge wins
- Tombstones for deletes in LSM; heavy delete workloads → tombstone hell in Cassandra
- On-disk filesystem layouts you'll meet again in W42 forensics: FAT/exFAT (FAT chains + directory entries), NTFS (MFT records, $LogFile, alternate data streams), EXT3/4 (inode tables + journal + extent trees), XFS (B+ trees, allocation groups), Btrfs (CoW B-trees) — performance AND forensics both live here
- MVCC (Multi-Version Concurrency Control): each row has versions tagged with transaction IDs; readers see consistent snapshot without blocking writers
- Snapshot Isolation (SI): what most DBs give you when you say 'transaction'; allows write skew anomalies
- Berenson 1995 A Critique of ANSI SQL Isolation Levels — REQUIRED; ANSI isolation levels are loose and DB-specific
- Postgres 'Repeatable Read' is actually Snapshot Isolation — stronger than ANSI RR, weaker than serializable
- Serializable Snapshot Isolation (SSI): what Postgres SERIALIZABLE uses; detects dangerous structures and aborts
- 'Exactly-once' is at-least-once + idempotency + dedup, not a transaction protocol; Kafka 'exactly-once' is this pattern
- Query planning: plan is a tree of operators (scan, filter, join, aggregate); planner picks cheapest by cost from statistics
- Three join algorithms: nested loop (small × small), hash join (large × any with equality), merge join (sorted × sorted)
- Index types: B-tree (range queries), hash (exact), GiST/GIN (full-text, arrays, geo), BRIN (tiny, for ordered-on-disk), HNSW (vectors, W25)
