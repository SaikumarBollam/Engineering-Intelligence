# Research Intelligence Workflow

Use this workflow when investigating an unfamiliar technology, validating a technical or business idea, surveying a GitHub repository, or comparing architectural/tooling options.

Load [evidence-protocol.md](../references/evidence-protocol.md) and [tool-selection.md](../references/tool-selection.md) when producing consequential recommendations. Use [research-report.md](../assets/templates/research-report.md) for the deliverable and [technology-comparison.md](../assets/templates/technology-comparison.md) when choosing among tools or platforms.

## 10-Step Procedure

1. **Clarify the actual objective**: Separate the underlying engineering/business goal from the proposed technology or buzzword. State scope, constraints, and decision criteria.
2. **Identify unknowns**: List specific questions that could invalidate the idea or change the choice (maturity, licensing, security, latency, operational cost, ecosystem lock-in).
3. **Search authoritative sources**: Prioritize primary docs, official release notes, technical standards (OWASP, NIST, ISO/IEC, SLSA), peer-reviewed papers, and vendor security advisories. Record publication dates.
4. **Inspect real implementations and repositories**: For open-source candidates, inspect GitHub source, recent commit activity, issue patterns, license, dependencies, and tests. For local repos, run `scripts/repo_analyzer.py --format markdown`.
5. **Compare viable solutions**: Include at least one boring/established baseline alongside newer options. Evaluate: what it does, why it matters, maturity, limitations, alternatives, licensing, security implications, and operational cost.
6. **Evaluate technical feasibility**: Test critical assumptions with small, reversible prototypes, documentation checks, or benchmark math when feasible.
7. **Corroborate consequential claims**: Independently verify performance claims, security posture, deprecations, and compatibility limits across multiple credible sources.
8. **Surface limitations and contradictions**: Document `DISPUTED` points, vendor marketing claims lacking independent benchmarks, and `EXPERIMENTAL` features.
9. **Produce evidence-backed conclusions**: Classify every key finding (`VERIFIED`, `CORROBORATED`, `DISPUTED`, `UNVERIFIED`, `EXPERIMENTAL`) with source, release/publication date, verification date, confidence, and limitations.
10. **Recommend the most defensible approach**: Choose the option best supported by evidence—**do not confuse popularity (stars, hype) with technical superiority**. Include concrete next steps and reversal criteria.

## Comparison discipline

Compare candidates against an established baseline and explicit workload/constraints. Separate documented capabilities from measured behavior. Do not create numeric scores unless weights, evidence, and scoring rules are explicit. Mark unavailable or conflicting evidence as EVIDENCE INCONCLUSIVE.

## Anti-Patterns to Avoid

- Citing blog posts when official documentation exists.
- Treating star counts or social sentiment as proof of production readiness.
- Presenting unverified release notes, APIs, or benchmarks as fact.
- Skipping license and security supply-chain checks.

## Verification Checklist

- [ ] Objective and decision criteria explicitly stated.
- [ ] All consequential claims classified with dates and sources.
- [ ] At least one established baseline compared against newer options.
- [ ] Limitations, unknowns, and `UNVERIFIED`/`EXPERIMENTAL` items clearly labeled.
