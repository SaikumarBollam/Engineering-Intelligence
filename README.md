# Engineering Intelligence

A reusable, evidence-backed, progressive-disclosure **Agent Skill** and **Antigravity Plugin** for researching, architecting, developing, debugging, evaluating, safely executing, and optimizing real-world software and AI systems.

- **Version:** `1.0.0` ([CHANGELOG.md](./CHANGELOG.md))
- **Research Baseline:** `2026-12-20` ([docs/RESEARCH_BASELINE.md](./docs/RESEARCH_BASELINE.md))
- **Compatibility:** Google Antigravity + Open Agent Skills (`agentskills.io`)
- **Runtime Dependencies:** Python 3.10+ standard library only (zero third-party packages)
- **License:** [Apache-2.0](./LICENSE)

## Architecture

```mermaid
flowchart TD
    U["Engineering Task"] --> S["skills/engineering-intelligence/SKILL.md"]
    S --> W["1. Select Workflow (8 Modes)"]
    S --> R["2. Load Relevant References Only"]
    S --> T["3. Select Template / Checklist"]
    S --> X["4. Run Stdlib Scripts"]
    W --> W1["Research · Architecture · Development · Debugging<br/>Execution · Optimization · AI Systems · Evaluation"]
    R --> R1["Architecture · Distributed Systems · Data<br/>Backend · Performance · AI · Ops · Security · Standards"]
```

Only the files needed for the active task are loaded into context, preserving the Antigravity 24 KB per-file cap and 20,000-token customization budgets.

## Eight Operating Modes

| Mode | Purpose | Workflow |
| :--- | :--- | :--- |
| **Research** | Authoritative research, idea validation, repo surveys, comparisons | [research-intelligence.md](./skills/engineering-intelligence/workflows/research-intelligence.md) |
| **Architecture** | Stack inspection, NFRs (ISO/IEC 25010:2023), failure modes, ADRs | [architecture-intelligence.md](./skills/engineering-intelligence/workflows/architecture-intelligence.md) |
| **Development** | Incremental implementation, validation, tests, no placeholders | [development-intelligence.md](./skills/engineering-intelligence/workflows/development-intelligence.md) |
| **Debugging** | Reproduction, competing hypotheses, minimal fix, regression test, RCA | [debugging-intelligence.md](./skills/engineering-intelligence/workflows/debugging-intelligence.md) |
| **Execution** | Risk-tiered commands, secret redaction, Tier 3 approval gates, verification | [execution-intelligence.md](./skills/engineering-intelligence/workflows/execution-intelligence.md) |
| **Optimization** | Baseline profiling, isolated tuning, before/after benchmarks | [optimization-intelligence.md](./skills/engineering-intelligence/workflows/optimization-intelligence.md) |
| **AI Systems** | LLM serving, RAG/agent systems, GPU workloads, inference reliability and performance | [ai-systems-intelligence.md](./skills/engineering-intelligence/workflows/ai-systems-intelligence.md) |
| **Evaluation** | Test strategy, agent/model evaluation, regression, quality and release decisions | [evaluation-intelligence.md](./skills/engineering-intelligence/workflows/evaluation-intelligence.md) |

## Repository Layout

```text
.
├── .agents/skills.json                         # Workspace discovery pointer
├── .github/workflows/validate.yml              # Hardened CI (checkout@v6, read-only perms)
├── AGENTS.md                                   # Workspace engineering rules (< 24 KB)
├── plugin.json                                 # Native Antigravity plugin manifest
├── rules/AGENTS.md                             # Plugin-scoped engineering rules
├── docs/
│   ├── INSTALLATION.md                         # All installation scopes & verification
│   ├── RESEARCH_BASELINE.md                    # Point-in-time standards & tech matrix
│   └── LIVE_EVALUATION_PROTOCOL.md              # Separate live-agent evaluation method
├── evals/
│   ├── README.md                               # Deterministic evals & live-evaluation boundary
│   ├── scenarios.json                          # 12 structured evaluation scenarios
│   └── run_evals.py                            # 7-suite deterministic test runner
└── skills/engineering-intelligence/            # Canonical Open Agent Skill
    ├── SKILL.md                                # Orchestrator & progressive disclosure index
    ├── workflows/                              # 8 operating mode runbooks
    ├── references/                             # 8 modular domain & governance guides
    ├── assets/templates/                       # 5 structured deliverable templates
    ├── assets/checklists/                      # Production readiness & security checklists
    ├── assets/templates/evaluation-report.md  # Reproducible evaluation report
    └── scripts/                                # 5 stdlib-only Python CLI utilities
```

### Engineering knowledge layer

The skill uses a knowledge map to route tasks to modular references covering architecture and design patterns, distributed systems, system design and capacity, databases and storage, backend/API engineering, concurrency and performance, observability and operations, and formal standards. It also includes reusable system-design and technology-comparison specifications. Only task-relevant modules should be loaded.

## Quick Install

See [docs/INSTALLATION.md](./docs/INSTALLATION.md) for all scopes (`workspace`, `global`, `agents-global`, `plugin`, and CLI).

```bash
# Preview global Antigravity install
python3 skills/engineering-intelligence/scripts/install.py --scope global --dry-run

# Install globally (~/.gemini/config/skills/engineering-intelligence)
python3 skills/engineering-intelligence/scripts/install.py --scope global
```

*(On Windows PowerShell, use `py` instead of `python3`.)*

## Automation Scripts & Evaluation

```bash
python3 skills/engineering-intelligence/scripts/validate_skill.py --strict
python3 skills/engineering-intelligence/scripts/security_scan.py --strict
python3 skills/engineering-intelligence/scripts/repo_analyzer.py --format markdown
python3 skills/engineering-intelligence/scripts/readiness_gate.py --strict
python3 evals/run_evals.py --strict
```

## Security & Governance

- Explicit user approval is required before destructive operations, production deployments, irreversible database migrations, financial actions, credential/IAM changes, or externally visible actions.
- All consequential claims follow the 5-tier evidence scale (`VERIFIED`, `CORROBORATED`, `DISPUTED`, `UNVERIFIED`, `EXPERIMENTAL`).
- Contributions welcome — see [CONTRIBUTING.md](./CONTRIBUTING.md).
