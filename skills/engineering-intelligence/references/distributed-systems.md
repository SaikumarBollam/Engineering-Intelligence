# Distributed Systems Engineering

Load when components communicate across processes, machines, regions, or independently failing services.

## Fundamental model

Assume partial failure. Networks can delay, drop, duplicate, or reorder messages. Clocks are imperfect. A timeout means the caller did not receive a timely response; it does not prove the remote operation did not happen.

Model nodes, links, failure domains, message identity/order/deadlines, state ownership, replication, consistency, recovery, and trust boundaries.

## Consistency and coordination

| Concept | Meaning | Implication |
|---|---|---|
| Linearizability | Operations appear atomic in one real-time order consistent with completion order | Strong semantics; coordination and latency costs |
| Sequential consistency | Operations appear in one order preserving each process's program order | Does not necessarily preserve real-time order |
| Causal consistency | Causally related operations preserve order | Concurrent unrelated writes may differ |
| Eventual consistency | Replicas converge if updates stop and propagation succeeds | Reads may be stale; define conflict handling |
| Read-your-writes / monotonic reads | Session-level guarantees | May require session routing or metadata |
| Serializable isolation | Transactions equivalent to some serial order | May abort or constrain throughput |
| Snapshot isolation | Transactions read a consistent snapshot | Write skew can occur; not equivalent to serializability |

**CAP:** Under a network partition, a distributed data system cannot guarantee both linearizable consistency and availability for every request. CAP is not a general claim that systems choose only two properties during normal operation.

**PACELC:** During partition, consistency/availability trade-offs arise; otherwise latency/consistency trade-offs remain.

**FLP:** In a fully asynchronous model, deterministic consensus cannot guarantee termination in every execution with even one crash failure. Practical systems add timing assumptions, failure detectors, or randomized techniques.

Do not simplify these results without stating the model and assumptions.

## Consensus and transactions

- Raft / Paxos: consensus for replicated state machines; reason about terms/epochs, quorum, log matching, leader changes, safety, and liveness.
- Leader election: use terms or leases with fencing tokens where stale leaders could still act. A paused process may resume after a lease expires.
- Two-phase commit: coordinates participant commits but can block while awaiting coordinator recovery.
- Three-phase commit: depends on timing/failure assumptions unsuitable for arbitrary asynchronous networks.
- Byzantine fault tolerance: addresses arbitrary or malicious behavior; distinguish from crash-fault models.

## Messaging guarantees

| Guarantee | Design reality |
|---|---|
| At-most-once | Messages may be lost; duplicate processing is avoided |
| At-least-once | Delivery can repeat; consumers must be idempotent |
| Effectively-once | Deduplication and transactions provide a bounded guarantee; define the boundary |
| Exactly-once | Define scope precisely; external side effects need additional idempotency |

For Kafka, Pulsar, RabbitMQ, NATS, Redis Streams, SQS/SNS, Azure Service Bus, or Pub/Sub, compare ordering scope, partitioning, retention, replay, consumer coordination, DLQ, transactions, delivery semantics, operations, and cost using current official docs.

## Reliable workflow patterns

- Transactional outbox: commit business state and outgoing event in one local transaction; expect duplicate publication.
- Inbox / idempotent consumer: persist message identity with its effect in one transaction where possible.
- Saga: model each step, timeout, retry, compensation, and terminal state. Compensation is a new business action, not a rollback.
- Dead-letter queue: alert, inspect, preserve metadata, support safe replay, prevent poison-message loops.
- Backpressure: bound queues and concurrency; reject, shed, or defer load deliberately.

## Required failure analysis

Test slow responses, dropped connections, duplicate/reordered messages, node restart, leader change, partition, partial commit, consumer crash after side effect, clock skew, overload, and replay. Record expected behavior, telemetry, repair, and operator action.

## Checklist

- [ ] Deadlines propagate end-to-end; no unbounded waits.
- [ ] Retries are bounded, jittered, and safe/idempotent.
- [ ] Duplicate and out-of-order behavior is specified.
- [ ] Consistency guarantees are stated per read/write path.
- [ ] Data ownership and transaction boundaries are explicit.
- [ ] Queue depth, lag, retries, DLQ, and replication health are observable.
- [ ] Recovery and replay are tested.
