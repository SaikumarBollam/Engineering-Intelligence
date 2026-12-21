# High-Risk Execution Approval Request (Tier 3)

**Do not execute until the user explicitly approves.**

- **Requested Action:** `<plain-language summary>`
- **Risk Classification:** `Tier 3 — Restricted / High-Risk`
- **Category:** `Destructive Op` | `Production Deploy` | `Irreversible DB Change` | `Financial` | `Credential/IAM` | `External Action`
- **Target Environment / Account / Resource:** `<exact identifier — no secrets>`

## 1. Exact Command(s) or API Operations

```text
<exact command(s) with secret values redacted as <REDACTED>>
```

## 2. Scope & Blast Radius

- Affected files, tables, services, users, or external systems: `<list>`
- Reversible? `Yes` / `No` / `Partially`
- Estimated downtime / cost impact: `<estimate or none>`

## 3. Pre-Flight Verification Completed

- [ ] Dry-run / diff / plan inspected: `<summary>`
- [ ] Backup or snapshot verified: `<summary>`
- [ ] No secrets or private keys exposed in command/output

## 4. Rollback Plan

1. `<exact recovery steps if execution fails mid-way>`

## 5. Post-Action Verification Plan

1. `<how success will be verified immediately after approval>`

**Awaiting explicit user approval to proceed.**
