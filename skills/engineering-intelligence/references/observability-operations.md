# Observability and Production Operations

Load for operational health, telemetry, incident response, on-call, release readiness, and disaster recovery.

## Signals

- Metrics: numeric time series for rates, errors, saturation, and business outcomes.
- Logs: structured events with stable fields and correlation context.
- Traces: causal spans across request and dependency boundaries.
- Profiles: sampled CPU, allocation, lock, and runtime behavior.

Use consistent service/resource identity and trace context. Avoid high-cardinality metric labels. Never put credentials, tokens, or unnecessary personal data into telemetry.

## SLI / SLO practice

Choose SLIs representing user experience: successful request ratio, latency distribution, freshness, task completion, or durability. Define window, aggregation, exclusions, and source. SLOs need owners and alerting aligned to error-budget consumption. An SLA is a contractual commitment, not a synonym for an internal SLO.

## Incident response

1. Detect and declare incident with severity and incident commander.
2. Stabilize users and protect data; prefer reversible mitigations.
3. Establish timeline, scope, impact, and known facts.
4. Form and test hypotheses; preserve evidence.
5. Communicate status and next update time.
6. Recover and validate business correctness, not only process health.
7. Conduct blameless review with contributing factors, detection gaps, and tracked actions.

## Reliability and deployment

Define dependency maps, failure domains, graceful degradation, load shedding, circuit breakers, bulkheads, retry budgets, and queue bounds. Exercise backups, failover, and disaster recovery. Record RPO/RTO and validate through restore/failover tests.

Use progressive delivery where suitable, health gates, compatibility checks, rollback criteria, and observable rollout. Database migrations require expand/contract sequencing and backward-compatible application versions. A green health endpoint does not prove workflows are correct.

## Operations checklist

- [ ] User-facing SLIs/SLOs defined and instrumented.
- [ ] Dashboards cover rate, errors, latency, saturation, and business outcomes.
- [ ] Alerts are actionable, owned, and tested.
- [ ] Logs/traces are correlated and privacy-safe.
- [ ] Runbooks include diagnosis, mitigation, escalation, and rollback.
- [ ] Backups restored and DR objectives tested.
- [ ] Capacity, quotas, and dependency failure behavior reviewed.
- [ ] Post-incident actions tracked to closure.
