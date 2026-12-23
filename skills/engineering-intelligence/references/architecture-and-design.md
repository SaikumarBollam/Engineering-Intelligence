# Architecture and Design Engineering

Load for architecture selection, decomposition, design review, and pattern selection. Pair with the Architecture workflow and ADR template.

## Architecture selection

Architecture styles are options, not maturity levels. Choose the simplest structure that meets measurable requirements.

| Style | Useful when | Costs and failure risks |
|---|---|---|
| Layered | Conventional applications with clear technical boundaries | Cross-layer coupling; business rules leak into infrastructure |
| Modular monolith | One product/team or shared deployment is acceptable; modules can enforce ownership | Shared release/runtime; boundaries can erode |
| Microservices | Independent ownership, scaling, or failure isolation justifies distributed operations | Network failures, data consistency, deployment and observability burden |
| Event-driven | Asynchronous workflows, fan-out, and loose coupling | Eventual consistency, schema evolution, duplicate handling |
| Hexagonal / ports-and-adapters | Domain logic must remain independent of I/O | Abstraction overhead for simple systems |
| Clean / Onion | Complex domain rules need inward dependency direction | Ceremony and indirection |
| Serverless | Bursty event workloads and managed operations | Quotas, cold starts, vendor coupling, distributed tracing |
| Cell-based | Large systems need bounded blast radius | Routing, rebalancing, cross-cell operations |
| Space-based | Workload and state can be partitioned to reduce central bottlenecks | Replication and consistency complexity |
| SOA / plugin / component | Enterprise integration or controlled extensibility | Governance and compatibility burden |

Do not prescribe microservices, event sourcing, CQRS, or service meshes by default. State the requirement that justifies the complexity.

## Design principles

Apply as heuristics, not laws:
- SOLID: manage change and dependency direction; avoid needless interfaces.
- DRY: remove duplicated knowledge that must change together; duplication can be safer than premature abstraction.
- KISS / YAGNI: meet current requirements with the smallest adequate design.
- Separation of concerns, cohesion, and coupling: group behavior that changes together and minimize unrelated knowledge.
- Encapsulation and information hiding: expose stable contracts; keep invariants internal.
- Composition over inheritance: prefer explicit collaborators; inherit only for genuine substitutability.
- Dependency inversion: isolate policy from infrastructure where the boundary has value.
- Immutability: reduce shared-state hazards while accounting for copying and memory cost.
- Law of Demeter: limit knowledge of internals without creating wrapper-method clutter.
- Fail-fast and defensive programming: reject invalid boundary states; never silently swallow failures.
- Design by contract: specify preconditions, postconditions, and invariants.
- Functional techniques: use pure functions and explicit effects where they improve testability.

## Pattern selection

| Pattern | Use when | Watch for |
|---|---|---|
| Factory, Abstract Factory, Builder, Prototype | Construction varies or has invariants | Hiding simple constructors |
| Singleton | One process-wide instance is truly required | Global mutable state and test interference |
| Adapter, Bridge, Facade, Proxy | Isolate incompatible interfaces or access concerns | Indirection without a real boundary |
| Composite, Decorator, Flyweight | Tree operations, composable behavior, shared intrinsic state | Complex graphs and hidden allocation costs |
| Strategy, State, Command | Behavior varies, lifecycle matters, or actions need audit/queueing | Excessive tiny classes |
| Observer, Mediator, Chain, Template Method | Stable coordination or extension points | Hidden control flow and event ordering |
| Iterator, Visitor, Memento | Traversal, operations over stable structures, controlled snapshots | Versioning and state-retention costs |
| Repository, Unit of Work | Isolate persistence and transaction boundaries | Hiding query behavior |
| CQRS, Event Sourcing | Distinct read/write needs or auditable event history justify complexity | Projection lag, replay, schema evolution |
| Saga, Outbox, Inbox | Coordinate multi-service workflows and reliable messaging | Compensation semantics and deduplication |
| Strangler Fig | Incrementally replace legacy systems | Routing and dual-running data |
| Bulkhead, Circuit Breaker, Retry, Timeout, Rate Limiter, Backpressure | Bound failure propagation and overload | Retry storms and unbounded queues |
| Sidecar, Ambassador, API Gateway, Service Discovery | Shared networking, policy, routing, discovery | Extra hops and control-plane dependency |
| Leader Election | Coordinate a single active actor | Split-brain, lease expiry, fencing |

## Required architecture decision

Record context, constraints, measurable requirements, at least two viable options including a simple baseline, data ownership, trust boundaries, deployment topology, failure domains, consistency guarantees, security, privacy, operations, cost, rejected alternatives, migration, rollback, and revisit triggers.

## Design review

- Which invariants must always hold?
- What can fail independently, and what is the blast radius?
- What happens under timeout, retry, duplicate, reordering, and partial success?
- Which components own data and enforce authorization?
- Can the actual team operate and debug the design?
- What evidence would change this decision?
