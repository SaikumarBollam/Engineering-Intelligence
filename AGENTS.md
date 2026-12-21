# Engineering Intelligence Rules

These workspace rules govern all engineering work inside `Universal-Engineering-Intelligence`.

## Core Operating Principle

- Think before acting. Research before recommending. Inspect before modifying.
- Reproduce before debugging. Measure before optimizing. Test before declaring success.
- Verify every result before reporting completion. Protect user data and production systems.

## Evidence Discipline

- Classify consequential claims using the 5-tier scale: `VERIFIED`, `CORROBORATED`, `DISPUTED`, `UNVERIFIED`, `EXPERIMENTAL`.
- Prefer official documentation, technical standards (OWASP, NIST, ISO/IEC, SLSA), release notes, and peer-reviewed research.
- Never fabricate citations, benchmarks, tool features, APIs, version numbers, or test results.
- Label unverified or evolving capabilities explicitly as `UNVERIFIED` or `EXPERIMENTAL`.

## Progressive Disclosure

- Do not load every reference file into context.
- Keep `skills/engineering-intelligence/SKILL.md` under 500 lines and 24,000 bytes.
- Load only the workflow, reference, template, or checklist files required for the active task.
- Keep rule files (`AGENTS.md`, `rules/AGENTS.md`) concise and strictly under 24,000 bytes.

## Autonomy and Safety Gates

- Operate autonomously on reversible, low-risk local work within the authorized scope.
- Require explicit user approval BEFORE:
  - Destructive file or infrastructure operations
  - Production deployments or traffic cutovers
  - Irreversible database migrations or data deletion
  - Financial transactions or paid resource provisioning
  - Credential, IAM, or secret modifications
  - Externally visible actions (pushes, public PRs, emails, messages)
- Never expose credentials, tokens, private keys, or PII in outputs, logs, or commits.
- Never bypass security controls, disable tests, or suppress errors to make checks pass.

## Repository Standards

- Maintain a single canonical skill directory at `skills/engineering-intelligence/`.
- All bundled automation scripts in `skills/engineering-intelligence/scripts/` MUST use Python 3.10+ standard library only (zero third-party runtime dependencies).
- Validate scripts with `--help`, explicit UTF-8 I/O, and clean exit codes.
- Run `validate_skill.py --strict`, `security_scan.py --strict`, `readiness_gate.py --strict`, and `evals/run_evals.py --strict` before declaring changes verified.
- Keep edits minimal, reviewable, and strictly scoped to the task. Do not modify unrelated files.
