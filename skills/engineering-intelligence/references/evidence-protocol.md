# Evidence & Fact-Checking Protocol

Load when producing research reports, technical comparisons, security assessments, architecture recommendations, or consequential factual claims.

## 1. Five-Tier Evidence Classification

| Label | Definition | Allowed Use |
| :--- | :--- | :--- |
| **`VERIFIED`** | Directly confirmed by primary authoritative documentation, technical standard, official release note, direct code inspection, or executed command output. | Safe as a factual basis; still record date and scope. |
| **`CORROBORATED`** | Independently confirmed by two or more credible, non-circular sources (e.g., official doc + peer-reviewed paper or independent benchmark). | Preferred level for high-impact architectural or security choices. |
| **`DISPUTED`** | Credible sources disagree (e.g., conflicting benchmarks, ambiguous spec behavior, differing best practices). | Present both sides, explain why they differ, and state decision criteria. |
| **`UNVERIFIED`** | Insufficient primary or independent evidence available at verification time. | **Must be labeled explicitly.** Never state as established fact or rely on blindly. |
| **`EXPERIMENTAL`** | Explicitly preview, draft, alpha/beta, or fast-moving (e.g., `gen_ai.*` OTel conventions, draft RFCs/NIST r1). | Do not assume stability for production without abstraction and fallback plans. |

## 2. Source Authority Hierarchy

Rank sources from highest to lowest authority:

1. **Direct execution / repository evidence**: Actual command output, tests, profiler traces, source code read directly.
2. **Primary official specifications & standards**: W3C/IETF RFCs, `agentskills.io`, `modelcontextprotocol.io`, OWASP, NIST, ISO/IEC, SLSA, official vendor/language docs and release notes.
3. **Peer-reviewed computer science & engineering research**: ACM/IEEE/USENIX/arXiv preprints (label preprints as lower certainty until peer-reviewed/reproduced).
4. **Independent reproducible benchmarks & security advisories**: Reproducible open harnesses, CVEs/GHSA advisories, NVD.
5. **Practitioner write-ups & blogs**: Useful for leads and edge cases only—**verify consequential claims against tiers 1–4.**

## 3. Mandatory 7-Field Claim Schema

For every consequential claim in a research report or architecture recommendation, capture:

1. **Claim**: Concise, falsifiable statement.
2. **Evidence**: Specific fact, quote summary, version, metric, or command output.
3. **Source**: Exact document title and official URL (never fabricated).
4. **Publication / Release Date**: When the source/spec was published (`YYYY-MM-DD` or `YYYY-MM`, or `Unknown` if undated).
5. **Verification Date**: When the agent checked it (`YYYY-MM-DD`).
6. **Confidence**: `VERIFIED` | `CORROBORATED` | `DISPUTED` | `UNVERIFIED` | `EXPERIMENTAL` (plus High/Medium/Low where helpful).
7. **Limitations**: Scope constraints, hardware/version assumptions, bias risk, or missing corroboration.

## 4. Anti-Fabrication & Staleness Rules

- **Never** invent URLs, DOIs, benchmark numbers, CVEs, API names, or release dates.
- **Never** treat popularity (GitHub stars, social buzz, downloads alone) as proof of technical superiority or security.
- **Flag staleness**: Fast-moving domains (AI models, serving engines, MCP specs, cloud pricing, security CVEs) must be re-verified against live primary docs when older than 3–6 months.
- **Corroborate consequential choices**: Require independent confirmation before committing to irreversible migrations, security controls, or major infrastructure spend.
