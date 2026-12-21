# Execution Intelligence Workflow

Use this workflow whenever running shell commands, installing dependencies, modifying files in bulk, executing database migrations, creating pull requests, deploying services, or orchestrating multi-step tool workflows.

Consult [tool-selection.md](../references/tool-selection.md) before invoking external tools. For restricted actions, draft an approval request using [execution-approval.md](../assets/templates/execution-approval.md) and wait for explicit user confirmation.

## Scope & Risk Classification Matrix

| Tier | Examples | Approval Required? | Controls |
| :--- | :--- | :--- | :--- |
| **Tier 0: Read-Only** | Reading files, `git status/diff/log`, repo analysis, non-mutating queries | No | Prefer read-only modes and narrow paths |
| **Tier 1: Local Reversible** | Scoped file edits, running local tests/builds/linters, temp scripts | No (within task scope) | Keep changes minimal and git-reversible |
| **Tier 2: Elevated Local** | Installing dependencies, running local migrations, starting background daemons | Confirm if unexpected | Inspect manifests/scripts first; pin versions |
| **Tier 3: Restricted / High-Risk** | Destructive deletes, force-push, prod deploys, irreversible DB migrations, financial ops, IAM/credential changes, external pushes/PRs/messages | **YES — Explicit Approval** | Present exact command, scope, blast radius, rollback plan |

## Pre-Flight Protocol

1. **Confirm authorization and scope**: Ensure the requested operation fits within the user's explicit authorization and workspace boundaries.
2. **Verify tool & environment**: Check installed tool versions, target directory/cluster/account, and active environment variables (without printing secret values).
3. **Preview before mutating**: Use `--dry-run`, `-n`, `git diff`, migration previews, or `terraform plan` whenever available.
4. **Assess rollback & backup**: Confirm how to reverse the change if it fails mid-execution.
5. **Enforce secret hygiene**: Never print, log, pass on shared CLI histories, or commit tokens, passwords, private keys, or PII. Redact matched values in summaries.
6. **Request approval for Tier 3**: Present the exact plan, affected systems, risk level, and rollback plan; pause until the user approves.

## Execution & Post-Action Verification

1. **Execute incrementally**: Run one logical step at a time and inspect exit codes and stderr/stdout immediately.
2. **Stop on unexpected state**: If an environment differs from assumptions or a step fails unexpectedly, halt downstream mutations and diagnose.
3. **Verify the real outcome**: Confirm the target state directly (test output, exit code, file contents, HTTP health check, service readiness, query result). **Never claim an action succeeded without verification.**
4. **Clean up artifacts**: Stop unintended background processes and remove temporary scratch files created during verification.
5. **Report transparently**: State exact commands executed, verified results, status on the 7-stage ladder, and any unexecuted/pending steps.

## Verification Checklist

- [ ] Risk tier classified accurately; Tier 3 approved explicitly before execution.
- [ ] Zero secrets or sensitive values exposed in outputs or commits.
- [ ] Every executed step verified by actual output or state check.
- [ ] Partial failures and rollback status reported honestly.
