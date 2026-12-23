# Database and Storage Engineering

Load when designing schemas, transactions, indexes, data pipelines, caches, or distributed persistence.

## Storage model selection

| Model | Strong fit | Key trade-offs |
|---|---|---|
| Relational / distributed SQL | Relationships, constraints, transactions, ad-hoc queries | Distributed variants add coordination and latency |
| Key-value | Predictable key lookup, sessions, counters | Query flexibility limited; key design is critical |
| Document | Aggregate-oriented records and flexible attributes | Cross-document transactions and joins vary |
| Wide-column | Large partitioned workloads | Query patterns and partition keys constrain use |
| Graph | Relationship traversal and graph algorithms | Specialized modeling and operations |
| Time-series | Timestamped measurements and retention | Cardinality and ingestion design matter |
| Object storage | Large immutable or versioned blobs | Not a transactional row store |
| Search index | Full-text and relevance retrieval | Usually derived data; indexing lag and reindexing |
| Cache | Repeated reads with latency/cost constraints | Invalidation, staleness, stampedes, eviction |

Choose from access patterns, invariants, consistency, operational skills, recovery, and cost—not popularity.

## Internals and transactions

- ACID: atomicity, consistency, isolation, durability; state the configured guarantees.
- MVCC: versions reduce reader/writer blocking; long transactions can retain old versions and cause bloat.
- WAL: write-ahead logging supports recovery and durability; understand fsync, checkpoints, replication, retention.
- B-trees: ordered indexes support range scans; maintenance and write amplification matter.
- LSM trees: write-optimized structures use memtables and compaction; read amplification, tombstones, and compaction debt matter.
- Bloom filters: probabilistic membership tests can have false positives; they do not replace index correctness.
- Isolation: read committed, repeatable read, snapshot isolation, and serializable differ by engine. Test write skew, phantom behavior, and serialization retries.

## Query and schema engineering

1. Start from critical query patterns and invariants.
2. Inspect execution plans and actual row counts.
3. Index selective predicates, joins, and sort paths; measure write/storage overhead.
4. Avoid N+1 queries and unbounded scans; use cursor pagination for large or mutable datasets.
5. Define uniqueness, foreign keys, check constraints, and transaction boundaries.
6. Use expand-migrate-contract for backward-compatible schema changes; plan rollback and dual-read/write risks.
7. Bound connection pools across all replicas; pool size is a global capacity decision.

## Distributed data

For sharding, replication, quorum, consistent hashing, read repair, anti-entropy, CDC, and materialized views, document partition key, hot-key risk, ordering, replication lag, conflict resolution, rebalancing, repair, and failure behavior. Quorum intersection alone does not guarantee application-level serializability.

## Cache engineering

Specify cache-key scope (including tenant and authorization context), TTL, invalidation source, stale-read tolerance, stampede protection, negative caching, eviction, warmup, and outage behavior. Cache contents must not be the authorization source of truth.

## Operational tests

Test backup restore, failover, replication lag, connection exhaustion, slow queries, lock contention, deadlocks, disk pressure, WAL/log growth, compaction, schema rollback, and corrupted/stale derived data. Capture query plans and before/after measurements.

When comparing PostgreSQL, MySQL, CockroachDB, Spanner, Cassandra, DynamoDB, MongoDB, Redis, ScyllaDB, FoundationDB, or alternatives, verify current capabilities, consistency, limits, licensing, and pricing in official docs.
