# Debugging Root Cause Analysis (RCA): <Issue Title>

- **Date:** `YYYY-MM-DD`
- **Severity / Scope:** `<SEV-1..4 or Local/CI>`
- **Affected Component / Version:** `<service, commit SHA, runtime>`
- **Status Stage:** `<Locally tested | Integration tested | Staging verified | ...>`

## 1. Symptom & Reproduction

- **Observed Error (exact):** `<message, stack trace snippet, exit code, status>`
- **Minimal Reproduction:** `<exact command or test>`
- **Environment:** `<OS, runtime version, config diff>`

## 2. Execution Trace & Timeline

- `<timestamp/step>` -> `<observed behavior>`
- **Symptom vs. Root Cause:** Clearly separate downstream noise from the broken invariant.

## 3. Competing Hypotheses

| Hypothesis | Falsification Check | Result | Evidence |
| :--- | :--- | :--- | :--- |
| H1: `<primary>` | `<read-only check>` | `Confirmed` / `Ruled out` | |
| H2: `<alternative>` | `<read-only check>` | `Confirmed` / `Ruled out` | |

## 4. Fix & Regression Verification

- **Minimal Fix:** `<files changed and why>`
- **Regression Test Added:** `<path and test name>`
- **Verification Executed:** `<exact command and exit code>`
- **Related Suite / Blast Radius:** `<what else was verified>`

## 5. Prevention & Follow-Up

- `<action item, owner, due date>`
