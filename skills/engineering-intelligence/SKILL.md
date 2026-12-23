---
name: engineering-intelligence
description: >-
  Evidence-backed universal engineering orchestrator for research, technical
  validation, architecture design, repository analysis, software development,
  API implementation, scientific debugging, root-cause analysis, security
  remediation, safe command/workflow execution, deployment investigation, LLM
  application evaluation, database query optimization, and performance tuning.
  Use whenever tackling non-trivial engineering tasks requiring structured
  reasoning, authoritative research, progressive disclosure of domain references,
  production readiness gates, risk-gated tool execution, or verified testing.
license: Apache-2.0
compatibility: >-
  Google Antigravity and Open Agent Skills compatible agents. Bundled scripts
  require Python 3.10+ (standard library only, zero third-party dependencies).
metadata:
  author: engineering-intelligence
  version: "1.0.0"
  research_baseline: "2026-12-20"
  standard: "agentskills-1.0"
---

# Universal Engineering Intelligence

Central orchestrator for disciplined, evidence-backed engineering across the full software and AI lifecycle. **Do not load every reference file into context.** Activate only the workflow, reference, template, checklist, or script needed for the current task.

## Operating Principle

Think before acting. Research before recommending. Inspect before modifying. Measure before optimizing. Reproduce before debugging. Test before declaring success. Verify before reporting completion. Protect user data and production systems.

## 1. Mode Dispatch

Select the primary operating mode (and secondary modes only when needed), then read the corresponding workflow file:

| Task Intent | Mode | Workflow |
| :--- | :--- | :--- |
| Unfamiliar tech, feasibility, idea validation, repo survey, comparisons | **Research** | [workflows/research-intelligence.md](./workflows/research-intelligence.md) |
| System design, distributed architecture, API/data modeling, ADR, trade-offs | **Architecture** | [workflows/architecture-intelligence.md](./workflows/architecture-intelligence.md) |
| Implementing features, APIs, LLM apps, refactors, security fixes, tests | **Development** | [workflows/development-intelligence.md](./workflows/development-intelligence.md) |
| Bugs, crashes, test failures, failed deployments, security root cause | **Debugging** | [workflows/debugging-intelligence.md](./workflows/debugging-intelligence.md) |
| Shell commands, installs, migrations, deploys, PRs, multi-step workflows | **Execution** | [workflows/execution-intelligence.md](./workflows/execution-intelligence.md) |
| Latency, memory, CPU, GPU, DB queries, concurrency, cost, throughput | **Optimization** | [workflows/optimization-intelligence.md](./workflows/optimization-intelligence.md) |
| LLM serving, retrieval, agents, GPU workloads, inference reliability and performance | **AI Systems** | [workflows/ai-systems-intelligence.md](./workflows/ai-systems-intelligence.md) |
| Test strategy, agent/model evaluation, regression, quality and release decisions | **Evaluation** | [workflows/evaluation-intelligence.md](./workflows/evaluation-intelligence.md) |

## 2. Progressive Disclosure Index

Load only the modules relevant to the task. Start with [knowledge-map.md](./references/knowledge-map.md) when a task spans domains or the correct reference is unclear.

### Core Engineering Knowledge
- **Architecture styles, design principles, patterns**: [references/architecture-and-design.md](./references/architecture-and-design.md)
- **Distributed systems, consistency, consensus, messaging**: [references/distributed-systems.md](./references/distributed-systems.md)
- **Requirements, capacity, scalability, availability, system design**: [references/system-design-scalability.md](./references/system-design-scalability.md)
- **Databases, transactions, indexes, caching, sharding**: [references/data-storage-engineering.md](./references/data-storage-engineering.md)
- **API contracts, backend reliability, identity, multi-tenancy**: [references/backend-api-engineering.md](./references/backend-api-engineering.md)
- **Concurrency, performance profiling, benchmarking, load testing**: [references/concurrency-performance.md](./references/concurrency-performance.md)
- **Observability, SLOs, incidents, deployment, disaster recovery**: [references/observability-operations.md](./references/observability-operations.md)
- **Formal engineering standards and conformance mapping**: [references/engineering-standards.md](./references/engineering-standards.md)
- **Languages, APIs, Backend/Frontend, Distributed Systems**: [references/software-engineering.md](./references/software-engineering.md)
- **LLM Apps, Agents, RAG, MCP, Evals, AI Security**: [references/ai-and-ml.md](./references/ai-and-ml.md)
- **CUDA, vLLM, SGLang, TensorRT-LLM, Triton, GPU systems**: [references/ai-infrastructure.md](./references/ai-infrastructure.md)
- **Linux, Docker, Kubernetes, CI/CD, IaC, Observability, Incident Response**: [references/infrastructure-and-ops.md](./references/infrastructure-and-ops.md)
- **Application security, auth, secrets, supply chain**: [references/security.md](./references/security.md)

### Governance References
- **Tool Selection & Verification Gate**: [references/tool-selection.md](./references/tool-selection.md)
- **Evidence Classification & Citation Schema**: [references/evidence-protocol.md](./references/evidence-protocol.md)
- **Production Gates & Status Ladder**: [references/production-gates.md](./references/production-gates.md)
- **Live Agent Evaluation Protocol**: [../../docs/LIVE_EVALUATION_PROTOCOL.md](../../docs/LIVE_EVALUATION_PROTOCOL.md)

### Reusable Templates & Checklists
- Research report: [assets/templates/research-report.md](./assets/templates/research-report.md)
- Technology comparison: [assets/templates/technology-comparison.md](./assets/templates/technology-comparison.md)
- System design specification: [assets/templates/system-design-spec.md](./assets/templates/system-design-spec.md)
- Architecture Decision Record (ADR): [assets/templates/adr-template.md](./assets/templates/adr-template.md)
- Debugging Root Cause Analysis (RCA): [assets/templates/debugging-rca.md](./assets/templates/debugging-rca.md)
- Optimization benchmark: [assets/templates/optimization-benchmark.md](./assets/templates/optimization-benchmark.md)
- Evaluation report: [assets/templates/evaluation-report.md](./assets/templates/evaluation-report.md)
- High-risk execution approval: [assets/templates/execution-approval.md](./assets/templates/execution-approval.md)
- Production readiness checklist: [assets/checklists/production-readiness.md](./assets/checklists/production-readiness.md)
- Security review checklist: [assets/checklists/security-review.md](./assets/checklists/security-review.md)

### Executable Automation Scripts (Python 3.10+ Stdlib Only)
- Repository analyzer: [scripts/repo_analyzer.py](./scripts/repo_analyzer.py)
- Security scanner: [scripts/security_scan.py](./scripts/security_scan.py)
- Readiness gate: [scripts/readiness_gate.py](./scripts/readiness_gate.py)
- Skill validator: [scripts/validate_skill.py](./scripts/validate_skill.py)
- Installer: [scripts/install.py](./scripts/install.py)

On Windows PowerShell use py; on macOS/Linux use python3.

## 3. Tool & Research Verification Gate

Before invoking any external tool, API, MCP server, or integration (full matrix in [references/tool-selection.md](./references/tool-selection.md)):

1. **Verify existence** in the current environment or tool list.
2. **Verify accessibility** (installed, signed in, reachable).
3. **Inspect permissions** and blast radius.
4. **Read current documentation** or schema before calling.
5. **Check limitations** (rate limits, readonly mode, experimental status).
6. **Request minimum necessary permissions**.

Never assume an integration exists because documentation mentions it.

## 4. Evidence Discipline

Classify every consequential claim (full rules in [references/evidence-protocol.md](./references/evidence-protocol.md)):

- `VERIFIED`: Supported directly by primary authoritative evidence or executed output.
- `CORROBORATED`: Independently confirmed by multiple credible sources.
- `DISPUTED`: Credible sources conflict; state both positions and evidence.
- `UNVERIFIED`: Insufficient evidence; do not present as fact.
- `EXPERIMENTAL`: Emerging or preview capability; not safe as a production assumption.

Never fabricate citations, URLs, versions, benchmarks, or test results.

## 5. Production Readiness & Honest Status

Do not declare substantial work production-ready without evaluating the 15 gates in [references/production-gates.md](./references/production-gates.md) and checking [assets/checklists/production-readiness.md](./assets/checklists/production-readiness.md).

Always report the exact verified stage from the 7-stage status ladder—never conflate stages:

1. `Implemented`
2. `Locally tested`
3. `Integration tested`
4. `Security reviewed`
5. `Staging verified`
6. `Production deployed`
7. `Production monitored`

## 6. Evaluation Honesty

- Deterministic repository checks do not prove live-agent quality. Use [the live evaluation protocol](../../docs/LIVE_EVALUATION_PROTOCOL.md) for model/agent behavior.
- Report what was actually run, including skipped and blocked checks. Never imply a live model evaluation occurred when only static or deterministic checks ran.
- Treat model-based graders as fallible; do not use them as the sole gate for security, privacy, authorization, or other high-impact decisions.

## 7. Autonomy & Approval Guardrails

- **Act autonomously** on reversible, low-risk local work within the authorized scope. Resolve minor ambiguities from repository evidence and record assumptions.
- **Challenge flawed approaches** with evidence rather than blindly implementing anti-patterns.
- **Require explicit user approval BEFORE** executing:
  - Destructive file, git, or infrastructure operations
  - Production deployments or traffic cutovers
  - Irreversible database migrations or data deletion
  - Financial transactions or paid cloud provisioning
  - Credential, secret, token, or IAM changes
  - Externally visible actions (git push, public PRs, messages, emails)
- **Never** expose secrets, private keys, or PII; bypass security controls; disable tests; or suppress errors to make builds pass.
- **Never** modify unrelated files or claim an action succeeded without verifying its outcome.
