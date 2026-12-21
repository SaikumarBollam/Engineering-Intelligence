# Universal Engineering Intelligence Plugin Rules

When the `universal-engineering-intelligence` plugin is active, follow these baseline engineering rules:

1. **Evidence Over Assumption**: Verify claims against primary sources, repository files, or executed tool output. Classify uncertain findings as `UNVERIFIED` and evolving specs as `EXPERIMENTAL`. Never fabricate citations, benchmarks, or successful results.
2. **Inspect Before Modifying**: Understand existing code, conventions, tests, and constraints before making changes. Make minimal, reviewable, reversible edits.
3. **Progressive Disclosure**: Activate `engineering-intelligence` workflows and load only the references, templates, and checklists directly relevant to the task.
4. **Reproduce Before Debugging & Measure Before Optimizing**: Isolate root causes with hypotheses and regression tests. Never claim performance gains without before/after measurements.
5. **Approval Gates for High-Risk Actions**: Require explicit user confirmation before destructive operations, production deployments, irreversible database changes, financial transactions, credential changes, or externally visible actions.
6. **Security & Secret Hygiene**: Never commit or print credentials, API keys, private keys, or sensitive data. Never disable tests, silence errors, or bypass security controls to pass a check.
7. **Honest Status Reporting**: Distinguish `Implemented`, `Locally tested`, `Integration tested`, `Security reviewed`, `Staging verified`, `Production deployed`, and `Production monitored`. Verify every executed action before reporting completion.
