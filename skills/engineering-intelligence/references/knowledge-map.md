# Engineering Knowledge Map

Routing guide for the orchestrator. This is a dependency map, not a requirement to load the entire corpus.

## Task-to-reference routing

| Task | Primary reference | Load additionally when relevant |
|---|---|---|
| Architecture styles, SOLID, patterns, modularity | architecture-and-design.md | system-design-scalability.md, backend-api-engineering.md |
| Consensus, CAP/PACELC/FLP, replication, queues | distributed-systems.md | data-storage-engineering.md, observability-operations.md |
| System design, capacity, availability, scalability | system-design-scalability.md | architecture-and-design.md, distributed-systems.md |
| Databases, transactions, indexes, caches, sharding, CDC | data-storage-engineering.md | distributed-systems.md, concurrency-performance.md |
| API contracts, auth, authorization, tenancy | backend-api-engineering.md | security.md, distributed-systems.md |
| Threads, async, races, profiling, load testing | concurrency-performance.md | system-design-scalability.md, observability-operations.md |
| SLOs, incidents, deployment, DR, telemetry | observability-operations.md | system-design-scalability.md, security.md |
| ISO/IEEE/NIST/RFC/W3C/OWASP applicability | engineering-standards.md | evidence-protocol.md |
| Full technical specification | system-design-scalability.md | Relevant domain modules only; do not bulk-load |

## Dependency flow

Requirements and constraints inform system design and capacity. Those decisions shape architecture and boundaries. Architecture defines API contracts and data ownership. APIs and storage interact through distributed communication. Concurrency and performance affect runtime behavior. Observability and operations validate reliability and recovery. Security/privacy and standards/evidence apply across every stage.

## Retrieval rules

- Start with the primary reference; add dependencies only when they materially affect the decision.
- Do not duplicate concepts across modules; link to the canonical treatment.
- For multi-domain tasks, state which modules were consulted.
- Vendor/version-specific details require fresh primary-source verification.
- Do not imply this corpus is exhaustive; record missing topics and perform targeted research.
