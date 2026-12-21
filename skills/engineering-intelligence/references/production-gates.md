# Production Engineering Gates & Status Ladder

Load before declaring any substantial implementation, API, service, or skill ready for release or production use.

## 1. Seven-Stage Honest Status Ladder

Report **only** the highest stage supported by direct evidence. Never represent an earlier stage as a later one.

| Stage | Definition | Minimum Evidence Required |
| :--- | :--- | :--- |
| **1. Implemented** | Code/config written; not yet executed. | Diff or created files exist. |
| **2. Locally tested** | Unit/local checks/evals executed and passed locally. | Actual command output with exit code `0`. |
| **3. Integration tested** | Verified against real/emulated boundaries (DB, queue, API, CI). | Passing integration or CI pipeline output. |
| **4. Security reviewed** | Threat model, secret scan, SCA, authz/input checks completed. | Scanner output + manual review checklist completed. |
| **5. Staging verified** | Deployed to production-like staging; health, smoke, rollback tested. | Staging smoke test & rollback evidence. |
| **6. Production deployed** | Live in production with approved rollout. | Deployment record and post-deploy health check. |
| **7. Production monitored** | SLOs, alerts, logs, traces active and observed under real traffic. | Live dashboard/alerting verification window. |

## 2. Fifteen-Point Production Engineering Gate

Evaluate all 15 gates (see checklist [production-readiness.md](../assets/checklists/production-readiness.md)):

1. **Correctness**: Meets functional requirements, invariants, and edge cases.
2. **Functional tests**: Automated unit/behavioral tests cover happy paths and edge cases.
3. **Integration tests**: Boundary contracts (DB, API, queues, external mocks/containers) verified.
4. **Security**: OWASP Top 10:2025 (and LLM Top 10 2026 for AI) reviewed; zero secrets exposed.
5. **Dependency vulnerabilities**: Lockfiles present; SCA scan clean or accepted risks documented.
6. **Authentication & authorization**: Default-deny server-side enforcement; least privilege.
7. **Error handling**: Fail-closed, explicit contextual errors, no swallowed exceptions.
8. **Input validation**: Strict schema validation, size/rate bounds, safe encoding at boundaries.
9. **Logging**: Structured logs with correlation/trace IDs and PII/secret redaction.
10. **Observability**: RED/USE metrics, traces, SLO-oriented alerts, health probes.
11. **Performance**: Realistic baseline measured; latency/memory/cost within target budget.
12. **Scalability**: Bottlenecks, concurrency limits, backpressure, and growth path understood.
13. **Recovery**: Backup/restore, rollback steps, RPO/RTO, and graceful degradation verified.
14. **Deployment**: Reproducible build, hardened CI/CD, safe rollout strategy, config separation.
15. **Documentation**: README, runbook, API contract, ADRs, changelog, and assumptions updated.

## 3. Mapping to ISO/IEC 25010:2023 Quality Model (`VERIFIED`)

Map nonfunctional requirements across all 9 characteristics:
- Functional Suitability · Performance Efficiency · Compatibility · Interaction Capability · Reliability · IT Security · Maintainability · Flexibility · Safety.

Note: ISO/IEC 25010:2023 separates **IT Security** (defending against malicious actors) from **Safety** (preventing harm to people, property, or environment)—important for autonomous/AI systems.

## 4. Automated Repository Gate Script

Run `scripts/readiness_gate.py --strict` to evaluate automated repository hygiene checks (documentation, license, version/changelog, CI, tests/evals, `.gitignore`, security checks, skill validation). It **never** claims `Staging verified`, `Production deployed`, or `Production monitored` because those require live runtime evidence.
