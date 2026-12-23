# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Modular engineering knowledge layer based on the expanded engineering specification: architecture/design, distributed systems, system design/scalability, data/storage, backend/API, concurrency/performance, observability/operations, and standards applicability.
- Knowledge map for task-to-reference routing and domain dependencies.
- System design specification and technology comparison templates.
- Architecture and research workflow integration for structured technical specifications and evidence-based technology decisions.


### Added
- **AI Systems workflow** covering workload characterization, inference-path analysis, reproducible GPU/LLM benchmarks, bottleneck diagnosis, distributed failure behavior, and AI-specific security.
- **Evaluation workflow** separating deterministic, integration, end-to-end, model-assisted, human, and production-monitoring evaluation layers.
- **Live Agent Evaluation Protocol** with version pinning, adversarial task coverage, scoring rubric, result states, and limitations.
- **Evaluation report template** for reproducible results, acceptance criteria, failures, uncertainty, and release decisions.
- Expanded the orchestrator and README from six to eight operating modes; added explicit guidance that deterministic tests do not establish live-agent quality.

## [1.0.0] - 2026-12-20

### Added
- **Central Orchestrator Skill**: `skills/engineering-intelligence/SKILL.md` compliant with Open Agent Skills and Google Antigravity progressive disclosure budgets.
- **Six Operating Mode Workflows**:
  - `research-intelligence.md` (10-step evidence-backed research)
  - `architecture-intelligence.md` (10-step architecture and ADR design)
  - `development-intelligence.md` (10-step incremental engineering)
  - `debugging-intelligence.md` (12-step scientific debugging and RCA)
  - `execution-intelligence.md` (risk-classified execution and approval gates)
  - `optimization-intelligence.md` (measurement-first profiling and benchmarking)
- **Eight Modular Reference Guides** (December 20, 2026 baseline):
  - `software-engineering.md`, `ai-and-ml.md`, `ai-infrastructure.md`, `infrastructure-and-ops.md`, `security.md`, `tool-selection.md`, `evidence-protocol.md`, `production-gates.md`.
- **Reusable Templates & Checklists**:
  - Research report, ADR, debugging RCA, optimization benchmark, execution approval templates.
  - Production readiness and security review checklists.
- **Stdlib-Only Python Automation Scripts**:
  - `validate_skill.py`, `security_scan.py`, `repo_analyzer.py`, `readiness_gate.py`, `install.py`.
- **Discovery, Governance & Docs**:
  - `plugin.json`, `.agents/skills.json`, `AGENTS.md`, `rules/AGENTS.md`, `CONTRIBUTING.md`, `VERSION`, `LICENSE`.
  - `docs/RESEARCH_BASELINE.md` and `docs/INSTALLATION.md`.
- **Evaluation Suite & CI**:
  - 12-scenario `evals/scenarios.json`, `evals/README.md`, automated `evals/run_evals.py`.
  - Hardened GitHub Actions workflow `.github/workflows/validate.yml`.
