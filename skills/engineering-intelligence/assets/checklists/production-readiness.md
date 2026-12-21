# Production Readiness Checklist (15 Gates)

Record **verified evidence** for each item. Leave unchecked if not directly verified.

- [ ] **1. Correctness**: Requirements, invariants, and edge cases implemented with zero placeholder logic.
- [ ] **2. Functional tests**: Unit/behavioral tests pass locally (`<command>`).
- [ ] **3. Integration tests**: Boundary contracts (DB, API, queues, CI) pass (`<command>`).
- [ ] **4. Security**: OWASP Top 10:2025 (and LLM Top 10 2026 if AI) checked; `security-review.md` completed.
- [ ] **5. Dependency vulnerabilities**: Lockfiles committed; SCA scan clean or risks formally accepted.
- [ ] **6. AuthN & AuthZ**: Server-side, default-deny access control and least-privilege IAM verified.
- [ ] **7. Error handling**: Fail-closed behavior, explicit contextual errors, no swallowed exceptions.
- [ ] **8. Input validation**: Strict schema validation, bounds/rate limits, safe encoding at boundaries.
- [ ] **9. Logging**: Structured logs with correlation IDs and PII/secret redaction.
- [ ] **10. Observability**: RED/USE metrics, traces, health probes, and SLO-based alerts configured.
- [ ] **11. Performance**: Baseline measured under realistic load against target SLOs.
- [ ] **12. Scalability**: Concurrency limits, backpressure, pooling, and bottlenecks documented.
- [ ] **13. Recovery**: Rollback procedure, backups/restore, RPO/RTO, and graceful shutdown verified.
- [ ] **14. Deployment**: Reproducible build, hardened CI/CD, safe rollout strategy, config externalized.
- [ ] **15. Documentation**: README, API contract, ADRs, runbook, changelog, and assumptions updated.

## Honest Verified Status Stage

Select **only** the highest verified stage:

- [ ] `Implemented`
- [ ] `Locally tested`
- [ ] `Integration tested`
- [ ] `Security reviewed`
- [ ] `Staging verified`
- [ ] `Production deployed`
- [ ] `Production monitored`
