# Debugging Intelligence Workflow

Use this workflow for bugs, crashes, flaky or failing tests, regressions, production incidents, failed deployments, and security defect investigations.

Load [infrastructure-and-ops.md](../references/infrastructure-and-ops.md) for deployment/Linux/Kubernetes incidents or [security.md](../references/security.md) for vulnerability root causes. Record substantial investigations with [debugging-rca.md](../assets/templates/debugging-rca.md).

## 12-Step Procedure

1. **Reproduce the issue**: Create a minimal, deterministic reproduction (test, command, request, or replay) capturing the failure before proposing fixes.
2. **Capture the actual error**: Record the exact exception, stack trace, exit code, HTTP status, timestamps, and environment metadata (OS, runtime, commit SHA).
3. **Examine logs and traces**: Inspect structured logs, distributed traces, CI/CD job output, container/pod events, and recent config or deployment diffs.
4. **Trace the execution path**: Follow the actual data and control flow from entrypoint to failure site—do not guess from error messages alone.
5. **Identify the symptom vs. root cause**: Distinguish downstream manifestations (e.g., `502 Bad Gateway`, timeout, null dereference) from the underlying defect or violated invariant.
6. **Formulate competing hypotheses**: List at least 2–3 plausible root causes ranked by likelihood and evidence, including config/environment and dependency changes.
7. **Design falsification tests**: For each hypothesis, identify the quickest read-only check or isolated experiment that would prove or disprove it.
8. **Confirm the root cause**: Record concrete evidence supporting the winning hypothesis and explaining why competing hypotheses were ruled out.
9. **Implement the smallest correct fix**: Fix the root cause cleanly without unrelated refactoring, speculative defensive hacks, or duct-tape workarounds.
10. **Add regression tests**: Write an automated test that fails before the fix and passes after it.
11. **Verify blast radius and related functionality**: Re-run the reproduction, regression test, and surrounding test/build suite to ensure no regressions.
12. **Document the root cause**: Capture trigger conditions, root cause, fix, prevention measures, and remaining risks in the RCA template.

## Hard Prohibitions

- **Never** hide, swallow, or silence errors to make a build appear green.
- **Never** disable, skip, or weaken failing tests without fixing the defect.
- **Never** assume a fix worked without re-running the reproduction and relevant suite.

## Verification Checklist

- [ ] Issue reproduced or exact blocker preventing reproduction documented.
- [ ] Root cause backed by direct evidence, distinct from symptoms.
- [ ] Minimal fix applied with regression test passing.
- [ ] Related functionality verified; honest status reported.
