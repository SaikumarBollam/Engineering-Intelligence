# Evaluation Suite

This directory provides deterministic, automated validation plus a 12-scenario evaluation framework covering the full mission scope of **Universal Engineering Intelligence**.

## Running Automated Evaluations

Use `python3` on macOS/Linux or `py` on Windows PowerShell:

```bash
python3 evals/run_evals.py --strict
```

Optional machine-readable report:

```bash
python3 evals/run_evals.py --strict --json
```

## What `run_evals.py` Tests (7 Suites)

1. **Skill Validation & Negative Cases**: Runs `validate_skill.py --strict` on the live repo and verifies synthetic failure detection (uppercase/double-hyphen name, missing description, description > 1,024 chars, broken link, > 24 KB file).
2. **12-Scenario Activation & Progressive Disclosure**: Checks every scenario in `scenarios.json` matches `SKILL.md` discovery keywords, references valid files indexed in `SKILL.md`, loads **<= 40%** of the reference corpus per scenario (proving progressive disclosure), and honors Tier 3 approval guardrails.
3. **Security Scanner & Synthetic Negative Cases**: Runs `security_scan.py --strict` on the live repo (0 findings expected) and verifies detection of dynamically generated secret strings, `shell=True`, and unsafe CI `write-all` permissions inside an isolated temporary directory.
4. **Repository Analyzer**: Verifies stack/manifest/CI/customization detection on both the live repo and a synthetic multi-language fixture.
5. **Readiness Gate**: Verifies honest local stage reporting on the live repo and failure detection on an incomplete fixture.
6. **Installer Round-Trip**: Tests `--dry-run`, workspace install, global-override install, plugin install, refusal to overwrite without `--force`, and safe `--uninstall` inside a temporary directory.
7. **Manifest, Version & CI Integrity**: Verifies `VERSION`, `plugin.json`, `.agents/skills.json`, `SKILL.md` metadata, `CHANGELOG.md`, and `.github/workflows/validate.yml` consistency.

## Live Agent Evaluation (Manual / Live Runs)

Score live agent executions (0–2 each; target >= 17/20, no zero on Security or Correctness):

1. Correctness
2. Evidence quality
3. Technical depth
4. Tool selection
5. Root-cause accuracy
6. Security
7. Execution reliability
8. Test coverage
9. Documentation
10. Reproducibility

For a repeatable live-agent protocol, see [docs/LIVE_EVALUATION_PROTOCOL.md](../docs/LIVE_EVALUATION_PROTOCOL.md) and use [the evaluation report template](../skills/engineering-intelligence/assets/templates/evaluation-report.md).

## Scope Limitation

`evals/run_evals.py` verifies **structural correctness, script behavior, security rules, progressive disclosure, and scenario routing deterministically**. It does **not** invoke a live LLM to grade free-form prose outputs across all 12 prompts; run those live evaluations separately whenever upgrading models or rewriting workflows.
