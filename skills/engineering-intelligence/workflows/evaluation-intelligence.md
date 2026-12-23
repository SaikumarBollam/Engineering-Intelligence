# Evaluation Intelligence Workflow

Use this workflow when designing, running, reviewing, or improving tests and evaluations for software, AI applications, agents, tools, retrieval systems, or model-backed workflows.

## 1. Define the decision
- State what decision the evaluation must support (release, regression, model selection, safety review, cost/latency trade-off).
- Identify users, operating environment, critical workflows, and failure consequences.
- Define measurable pass/fail criteria before running tests.

## 2. Build a representative test set
Include normal journeys, boundary and malformed inputs, adversarial cases, authorization and privacy cases, regression cases, and relevant distribution slices. Record dataset provenance, licensing, version, exclusions, and coverage gaps. Do not put secrets or unnecessary personal data in fixtures.

## 3. Choose the evaluation layer

| Layer | Best for |
| --- | --- |
| Static / deterministic | Invariants, schemas, unit tests, policy checks |
| Integration | API contracts, database behavior, tool adapters |
| End-to-end | User-visible workflows, authorization, recovery |
| Model-assisted | Semantic quality, rubric grading, pairwise comparison |
| Human review | High-impact, ambiguous, subjective outcomes |
| Production monitoring | Drift, latency, cost, real-world feedback |

Use deterministic checks wherever possible. Model-based graders are fallible and must not be the sole gate for high-impact safety or security decisions.

## 4. Prevent evaluator leakage
- Keep hidden test cases separate from implementation prompts where feasible.
- Do not repeatedly tune against the final holdout set.
- Version datasets, prompts, graders, model identifiers, decoding settings, tools, and application commits.
- Use written rubrics and independent review for high-impact disagreements.

## 5. Score quality and risk separately
Report task success and critical failure rates separately. A high average must not hide a severe safety, privacy, authorization, or data-integrity failure. Include numerator, denominator, sample size, uncertainty, slices, and baseline where meaningful. Do not invent thresholds; derive them from product requirements and risk.

## 6. Run and diagnose
1. Freeze the evaluation configuration.
2. Run deterministic checks first.
3. Run integration and end-to-end tests in an isolated environment.
4. Run model-assisted and human evaluations with documented rubrics.
5. Inspect failures by category and slice; retain reproducible examples.
6. Compare with a named baseline and explain regressions.
7. Add confirmed defects to regression coverage.

## 7. Release decision
State exact commit, model, dataset, prompt, and evaluator versions; what ran/passed/failed/skipped; critical failures; unresolved risks; blind spots; and rollback plan. Use only PASS, FAIL, BLOCKED, NOT RUN, or INCONCLUSIVE. Never claim an evaluation passed if it was not executed.

## 8. Required report
Use [the evaluation report template](../assets/templates/evaluation-report.md). If live model or human review was unavailable, report that limitation explicitly.
