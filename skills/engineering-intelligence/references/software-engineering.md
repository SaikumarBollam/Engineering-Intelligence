# Software Engineering Reference

**Research baseline:** `2026-12-20` | Load only when designing, building, or optimizing application code, APIs, or distributed systems.

## 1. Language & Runtime Baselines (Verified December 2026)

| Language / Runtime | Current Baseline | Status | Practical Guidance |
| :--- | :--- | :--- | :--- |
| **Python** | 3.15.3 / 3.14.11 | `VERIFIED` | 5-year lifecycle per release (no separate LTS label). Enforce type hints, `pyproject.toml`, lockfiles, and bounded `asyncio` concurrency. Use `py` on Windows when `python` points to the Store alias. |
| **TypeScript / Node.js** | Node.js 26 Active LTS (24/22 Maintenance) | `VERIFIED` | Node 20 is EOL. Prefer strict TypeScript (`strict: true`), schema validation at boundaries, and current security patch releases (e.g., Node 26.15.1+). |
| **C# / .NET** | .NET 10 LTS / .NET 11 STS | `VERIFIED` | .NET 8 and .NET 9 reached End of Support in Nov 2026. Target .NET 10 LTS for production longevity; use nullable reference types, `CancellationToken` propagation, and `IAsyncEnumerable` for streams. |
| **Java** | Java 25 LTS (Java 27 feature) | `VERIFIED` | Prefer Java 25 LTS for enterprise production. Leverage virtual threads for high-concurrency I/O while avoiding pinning synchronized blocks. |
| **Go** | Go 1.27 / Go 1.26 | `VERIFIED` | Two-latest-releases support policy (Go 1.25 out of active maintenance). Always pass `context.Context`, handle every error explicitly, bound goroutines, and configure HTTP server/client timeouts. |
| **Rust** | Rust 1.100 (6-week release train) | `VERIFIED` | Use for latency-critical, memory-safe systems. Avoid unnecessary `unwrap()` in production paths, keep `unsafe` isolated and audited, and enforce `clippy` + `cargo audit`. |
| **C++** | C++20 / C++23 | `CORROBORATED` | Prefer modern RAII, smart pointers, spans, and compiler sanitizers (ASan, UBSan, TSan) in CI. Minimize raw owning pointers and undefined behavior. |
| **JavaScript** | ES2025+ / Browser & Node 26 | `VERIFIED` | Treat client inputs as untrusted, avoid prototype pollution and unsafe DOM sinks, and pin transitive npm dependencies via lockfiles. |

## 2. API Design

- **Protocol choice**:
  - **REST/JSON (OpenAPI)**: Default for public APIs, web clients, and cacheable resource endpoints.
  - **gRPC/Protobuf**: Prefer for internal low-latency service-to-service contracts and streaming with strict schema evolution.
  - **GraphQL**: Use only when diverse clients require flexible graph queries; enforce query depth/cost limits and prevent N+1 via batching/DataLoaders.
- **Reliability contracts**: Explicit timeouts, pagination (cursor-based for large/mutable datasets), idempotency keys (`Idempotency-Key`) for non-idempotent mutations, structured problem details (`application/problem+json` / RFC 9457), and backward-compatible schema versioning.
- **Validation**: Reject invalid payloads at the boundary with strict schemas; never trust client-supplied identifiers, roles, or prices.

## 3. Backend & Frontend Engineering

- **Backend**: Separate transport handlers, domain logic, and persistence adapters (high cohesion, low coupling). Use parameterized queries, explicit transactions, connection pooling, graceful shutdown (`SIGTERM`), and structured JSON logging with trace IDs.
- **Frontend**: Manage loading, empty, error, and stale states explicitly. Minimize client bundle size and network waterfalls, validate accessibility (keyboard nav, focus management, contrast, ARIA), and enforce CSP and output encoding to prevent XSS.

## 4. Distributed Systems & Architecture

- **Default to a Modular Monolith** when team size, domain clarity, and operational budget do not justify microservices overhead. Split services only along clear ownership, scaling, or failure-isolation boundaries.
- **Failure tolerance**: Bounded retries with exponential backoff + jitter (only on idempotent operations), circuit breakers, bulkheads, rate limiting, and explicit deadlines propagated across hops.
- **Data consistency**: Prefer single-database ACID transactions where possible. Across service boundaries, avoid fragile 2PC; use the **Transactional Outbox** pattern, idempotent consumers, and saga/compensating actions with clear eventual-consistency semantics.
- **Event-driven architectures**: Version event schemas (additive backward-compatible changes), partition keys carefully for ordering, configure dead-letter queues (DLQs) with alerting and replay tooling, and design consumers to tolerate at-least-once delivery.

## 5. Testing Strategy

- **Unit tests**: Pure domain rules, boundary conditions, invariants.
- **Integration / contract tests**: Real DB/queue containers or schema compatibility checks verifying API/event boundaries.
- **End-to-end tests**: Small, reliable suite covering critical user journeys.
- Test **observable behavior**, not private implementation details.
