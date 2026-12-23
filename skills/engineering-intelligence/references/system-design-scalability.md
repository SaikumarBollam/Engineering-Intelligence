# System Design and Scalability Engineering

Load when translating product requirements into deployable design or sizing workloads. Pair with architecture, distributed systems, data storage, security, and observability references.

## Requirements before components

Separate functional requirements, nonfunctional requirements, and constraints. NFRs include latency, throughput, availability, durability, consistency, security, privacy, accessibility, maintainability, portability, and cost. Each important NFR needs a measurement method, target, workload assumptions, and owner.

Distinguish:
- SLI: the measurement.
- SLO: the internal target over a defined window.
- SLA: an external or contractual commitment.
- Error budget: tolerated unreliability over a defined window; not a substitute for safety or data integrity.

## Capacity estimation

Write assumptions first; use consistent units and distinguish average from peak.

- Average RPS = daily requests / 86,400.
- Peak RPS = average RPS × peak factor; derive factor from observed or explicitly assumed traffic.
- Approximate concurrency = arrival rate × average latency in seconds (Little's Law, for a stable system).
- Raw storage = records/day × bytes/record × retention days.
- Replicated storage = raw storage × replication factor; add indexes, WAL, compaction, backups, and headroom separately.
- Network bandwidth = requests/second × average response bytes × 8 bits/byte.

Illustrative example: 1,000,000 requests/day averages about 11.6 RPS. At an assumed 5× peak, estimate about 58 RPS before burst and safety margins. At 0.2 seconds mean latency, Little's Law estimates about 11.6 in-flight requests at average load. These are assumptions, not benchmarks.

Do not size from averages alone. Include burstiness, tail latency, retries, background jobs, failover capacity, growth, and degraded modes.

## Scalability levers

- Vertical scaling: simpler operations, finite ceiling and larger failure unit.
- Horizontal scaling: more capacity/isolation, but needs partitioning, coordination, and statelessness or distributed state.
- Caching: define key, TTL, invalidation, staleness, stampede protection, tenant isolation, fallback.
- Queues: smooth bursts and isolate work; require bounded depth, retry, DLQ, and idempotency.
- Load balancing: define health checks, draining, locality, sticky sessions, and overload behavior.
- Database scaling: optimize queries/indexes first; then replicas, partitioning, sharding, caching, or distributed storage as justified.
- Multi-region: specify residency, write ownership, replication lag, failover, split-brain prevention, recovery.
- Autoscaling: use leading and lagging signals, cooldowns, bounds, warm capacity, and safe scale-down.

## Reliability and recovery

Define failure domains and dependencies. Specify RPO (maximum tolerable data loss) and RTO (maximum tolerable recovery time) for each critical workflow. Design graceful degradation, bulkheads, circuit breakers, bounded retries, load shedding, and tested backups. A backup is not proven until restore is exercised.

## Required design deliverable

1. Context, actors, use cases, and trust boundaries.
2. Functional requirements and measurable NFR/SLI/SLO.
3. Workload model and capacity assumptions/calculations.
4. Component and deployment diagrams with data flows.
5. Data ownership, consistency, storage, and retention.
6. API/event contracts and failure semantics.
7. Security/privacy threat model.
8. Scaling plan, bottleneck hypotheses, and load-test design.
9. Availability, RPO/RTO, backup, restore, and disaster recovery.
10. Cost model, operational ownership, rollout, rollback, and open questions.

## Review questions

- Which assumptions dominate capacity and cost?
- What is the first bottleneck at 2× and 10× traffic?
- What happens when a dependency is slow rather than down?
- Can the system reject work safely under overload?
- Is each failure mode observable and recoverable?
- Which requirement justifies each distributed component?
