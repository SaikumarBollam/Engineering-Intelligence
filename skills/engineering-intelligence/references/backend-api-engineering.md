# Backend and API Engineering

Load for public/internal APIs, service boundaries, identity, authorization, and multi-tenant backends. Pair with security and distributed-systems references.

## Contract-first API design

Specify resources/actions, request/response schemas, validation, errors, pagination, filtering, sorting, versioning, idempotency, rate limits, and compatibility policy. Publish OpenAPI or an equivalent contract where useful.

- REST/HTTP: resource-oriented operations; use HTTP semantics consistently.
- GraphQL: flexible client queries; enforce depth/complexity limits, field-level authorization, and batching.
- gRPC/Protobuf: typed service contracts and streaming; evolve schemas compatibly and define deadlines/cancellation.
- WebSockets / SSE: define reconnect, replay, heartbeat, authorization refresh, and backpressure.
- Webhooks: sign payloads, include event IDs/timestamps, retry boundedly, and document duplicate delivery.

Choose protocols based on clients, observability, caching, security, and operations—not fashion.

## Reliability contract

Set explicit connection/request deadlines and propagate cancellation. Use idempotency keys for retryable mutations; define scope, retention, conflict behavior, and response replay. Use cursor pagination for large/mutable collections and bind cursors to query and authorization scope. Return stable machine-readable error codes and correlation IDs. Avoid retry multiplication across layers. Stage backward-compatible API/event changes.

## Identity and authorization

Distinguish authentication (who is calling) from authorization (what they may do). Validate token issuer, audience, signature, expiry, and key rotation. Never trust client-provided roles, tenant IDs, or ownership claims without server-side validation.

Use RBAC for role-centered policies and ABAC/policy evaluation when decisions depend on attributes/context. Enforce authorization at every object and operation boundary; test horizontal/vertical privilege escalation and tenant isolation. Prefer short-lived credentials and least privilege.

## Multi-tenancy

For every tenant-scoped object define tenant identity source, database enforcement, cache-key isolation, object-storage path policy, search-index filtering, logs/analytics access, backups, and support/admin access. Test cross-tenant reads, writes, exports, background jobs, and cache collisions. Application-level tenant filters alone may be insufficient for high-risk data.

## API security checklist

- [ ] Validate schemas and enforce size, depth, and content limits.
- [ ] Authorize every operation and object; default deny.
- [ ] Rate-limit by identity, tenant, and resource cost.
- [ ] Protect against SSRF, injection, mass assignment, and unsafe deserialization.
- [ ] Redact secrets and sensitive data from logs and traces.
- [ ] Define CORS, CSRF, CSP, TLS, and cookie policy for the client architecture.
- [ ] Verify webhook signatures and replay resistance.
- [ ] Test token expiry, rotation, and authorization changes.
- [ ] Version contracts and test old/new client compatibility.
