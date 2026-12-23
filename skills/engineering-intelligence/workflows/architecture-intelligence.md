# Architecture Intelligence Workflow

Use this workflow before building substantial systems, designing distributed architectures, introducing major dependencies, or proposing significant refactors.

Start with [knowledge-map.md](../references/knowledge-map.md), then load only the relevant domain modules. For design decisions use [architecture-and-design.md](../references/architecture-and-design.md), [system-design-scalability.md](../references/system-design-scalability.md), [distributed-systems.md](../references/distributed-systems.md), [data-storage-engineering.md](../references/data-storage-engineering.md), and [backend-api-engineering.md](../references/backend-api-engineering.md) as applicable. Also load [production-gates.md](../references/production-gates.md). Document decisions with [adr-template.md](../assets/templates/adr-template.md) and produce a [system design specification](../assets/templates/system-design-spec.md) for substantial systems.

## 10-Step Procedure

1. **Inspect the existing repository**: Run `scripts/repo_analyzer.py --format markdown` or read manifests, entrypoints, CI, and existing ADRs. Never design in a vacuum.
2. **Map the current technology stack**: Record languages, frameworks, runtime versions, databases, queues, cloud services, and test infrastructure.
3. **Identify architectural constraints**: Capture legacy compatibility, regulatory/compliance rules, team size/skills, SLA/SLO targets, hardware/GPU limits, and deployment boundaries.
4. **Define functional and nonfunctional requirements (NFRs)**: Frame NFRs using ISO/IEC 25010:2023 characteristics (Functional Suitability, Performance Efficiency, Compatibility, Interaction Capability, Reliability, IT Security, Maintainability, Flexibility, Safety) with concrete measurable targets.
5. **Evaluate alternative architectures**: Compare at least two realistic options (always consider the simplest modular monolith / incremental evolution before microservices or distributed complexity).
6. **Analyze scalability and failure modes**: Identify bottlenecks, single points of failure, retry storms, partial network partitions, backpressure behavior, data consistency guarantees, and recovery targets (RPO/RTO).
7. **Design APIs and data models**: Specify explicit contracts (schemas, versioning, idempotency keys, pagination, error shapes), storage invariants, indexing strategy, and migration/rollback paths.
8. **Assess security and privacy**: Apply STRIDE threat modeling, OWASP Top 10:2025 (and OWASP LLM Top 10 2026 for AI systems), least-privilege IAM, authn/authz boundaries, encryption, PII minimization, and audit logging.
9. **Estimate complexity and operational cost**: Account for build effort, ongoing maintenance, compute/GPU/storage/egress costs, on-call burden, and observability requirements.
10. **Document decisions in ADRs**: Record context, options considered, decision, trade-offs, consequences, and conditions that would trigger revisiting the decision.

## Technical specification depth

For substantial designs, cover requirements and assumptions, workload/capacity calculations, component boundaries, API/event contracts, data ownership and consistency, security/privacy, failure behavior, observability, rollout/rollback, and measurable acceptance criteria. Use the system-design template rather than producing an unstructured narrative.

## Anti-Patterns to Avoid

- Unnecessary rewrites when incremental refactoring meets requirements.
- Premature microservices or distributed transactions without clear domain boundaries and operational maturity.
- Designing happy-path APIs without failure, timeout, or idempotency semantics.
- Deferring security, observability, and migration rollback plans until after coding.

## Verification Checklist

- [ ] Existing stack and constraints inspected directly from repo evidence.
- [ ] Measurable NFRs and explicit failure modes documented.
- [ ] Security, privacy, and operational cost evaluated.
- [ ] ADR captures rejected alternatives and honest trade-offs.
