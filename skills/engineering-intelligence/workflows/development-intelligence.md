# Development Intelligence Workflow

Use this workflow when implementing features, building APIs or LLM applications, fixing security vulnerabilities, or refactoring existing code.

Load only the relevant domain reference (e.g., `software-engineering.md`, `ai-and-ml.md`, or `security.md`). Before declaring work production-ready, verify against [production-readiness.md](../assets/checklists/production-readiness.md) and [security-review.md](../assets/checklists/security-review.md).

## 10-Step Procedure

1. **Understand the complete requirement**: Confirm inputs, outputs, edge cases, error contracts, acceptance criteria, and explicit non-goals. Flag missing information; make safe reversible defaults only when non-blocking.
2. **Inspect existing implementation**: Read the target modules, callers, tests, linters, and build scripts. Never modify code you have not read.
3. **Identify reusable components**: Prefer existing project utilities, standard library features, and established dependencies over custom reimplementations.
4. **Formulate a small, reviewable plan**: Break work into minimal, independently verifiable increments that avoid touching unrelated files.
5. **Select appropriate technologies**: Match the repo's conventions and supported runtime versions; justify any new dependency (license, maintenance, security posture, bundle/binary impact).
6. **Implement production-quality code**: Write cohesive, explicitly typed/documented modules with clear boundaries. **Never leave placeholder stubs, fake returns, or TODOs while claiming completion.**
7. **Follow project conventions**: Match naming, formatting, error-handling idioms, logging structure, and directory layout.
8. **Add validation and error handling**: Validate untrusted inputs at boundaries, fail fast with actionable contextual errors, enforce timeouts/limits, and keep secrets out of logs and exceptions.
9. **Add automated tests**: Test behavior, contracts, edge cases, and failure paths—not internal implementation details. For security fixes, add a regression test proving the vulnerability is closed.
10. **Verify and update documentation**: Run relevant linters, type checks, tests, builds, and `scripts/security_scan.py` (as applicable). Update docs, API specs, or changelog entries affected by the change.

## Anti-Patterns to Avoid

- Mixing unrelated refactors into a targeted feature or fix.
- Swallowing exceptions or returning silent defaults that hide failures.
- Adding unpinned or unvetted third-party packages for trivial helpers.
- Declaring code complete or tested without executing the tests and reading their output.

## Verification Checklist

- [ ] Existing code and tests inspected before editing.
- [ ] No placeholder logic or unverified claims of completion.
- [ ] Boundary validation, error handling, and security controls in place.
- [ ] Automated tests executed and passing; exact status reported on the 7-stage ladder.
