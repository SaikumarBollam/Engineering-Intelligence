# Contributing to Universal Engineering Intelligence

Contributions should improve correctness, evidence quality, safety, or usability without adding unnecessary complexity or dependencies.

## Authoring Standards

1. **Skill Structure & Budgets**
   - Keep the canonical skill under `skills/engineering-intelligence/`.
   - `SKILL.md` frontmatter must comply with the Open Agent Skills specification (`name` matching folder, lowercase hyphenated, <= 64 chars; `description` <= 1,024 chars; `compatibility` <= 500 chars).
   - Keep `SKILL.md` under 500 lines and 24,000 bytes; place detailed material in `references/`, `workflows/`, or `assets/`.
   - Keep `AGENTS.md` and `rules/AGENTS.md` under 24,000 bytes.
2. **Evidence & Citation Policy**
   - Cite official documentation, standards, release notes, or peer-reviewed research.
   - Include a verification date (`YYYY-MM-DD`) and evidence status (`VERIFIED`, `CORROBORATED`, `DISPUTED`, `UNVERIFIED`, or `EXPERIMENTAL`).
   - Do not fabricate URLs, benchmarks, versions, or APIs.
3. **Scripts & Tooling**
   - Scripts under `skills/engineering-intelligence/scripts/` must use Python 3.10+ standard library only.
   - Every script must support `--help`, explicit UTF-8 encoding, safe path handling, and deterministic exit codes.
   - Never commit real or realistic fake secret strings that trigger scanners; generate negative-test fixtures dynamically inside temporary directories.
4. **Validation Before Submitting**
   Run all checks locally (use `python3` on macOS/Linux or `py` on Windows):

   ```bash
   python3 skills/engineering-intelligence/scripts/validate_skill.py --strict
   python3 skills/engineering-intelligence/scripts/security_scan.py --strict
   python3 skills/engineering-intelligence/scripts/readiness_gate.py --strict
   python3 evals/run_evals.py --strict
   ```

## Pull Request Checklist

- [ ] Changes are minimal and scoped to a single concern.
- [ ] All internal Markdown links resolve.
- [ ] Claims distinguish stable practices from `EXPERIMENTAL` or `UNVERIFIED` items.
- [ ] Security scan passes with zero findings.
- [ ] Automated eval suite passes with zero failures.
- [ ] `CHANGELOG.md` and `VERSION` updated if behavior or references changed materially.
