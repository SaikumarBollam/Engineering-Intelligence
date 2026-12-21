# Security Review Checklist

Use alongside [security.md](../../references/security.md) for code changes, PRs, APIs, CI pipelines, and AI/agent systems.

## Application & API Security (OWASP Top 10:2025)
- [ ] **A01 Broken Access Control / SSRF**: Server-side default-deny checks per resource; outbound URL allowlists where applicable.
- [ ] **A02 Security Misconfiguration**: Hardened defaults, minimal permissions, strict headers/CORS.
- [ ] **A03 Supply Chain Failures**: Dependencies pinned via lockfile; container digests/action SHAs pinned where required; SBOM considered.
- [ ] **A04 Cryptographic Failures**: TLS 1.2/1.3, modern AEAD/Argon2id/scrypt, no hardcoded keys or weak hashes.
- [ ] **A05 Injection**: Parameterized queries, safe templating, no shell-string interpolation or `shell=True`.
- [ ] **A06 Insecure Design**: Threat model (STRIDE) completed for new trust boundaries; rate limits in place.
- [ ] **A07 Authentication Failures**: Standard OAuth 2.1/OIDC/MFA, short-lived tokens, safe logout/rotation.
- [ ] **A08 Integrity Failures**: Provenance/attestations checked; no unsafe deserialization (e.g., untrusted pickle).
- [ ] **A09 Logging & Alerting**: Auth/admin/failure events logged structurally without secrets or PII.
- [ ] **A10 Exceptional Conditions**: Errors fail closed without leaking stack traces, secrets, or internal topology.

## AI / LLM / Agent Security (OWASP LLM Top 10 — 2026)
- [ ] **LLM01 Prompt Injection**: Untrusted data separated from instructions; privileged actions validated in host code.
- [ ] **LLM02 Sensitive Info Disclosure**: PII minimized; RAG ACL filtering enforced pre-retrieval.
- [ ] **LLM03 Excessive Agency**: Narrow tool scopes; explicit user approval for Tier 3 actions.
- [ ] **LLM04–05 Supply Chain & Poisoning**: Model/adapter/plugin provenance and dataset integrity checked.
- [ ] **LLM06 Unbounded Consumption**: Token, step, rate, concurrency, and cost limits enforced.
- [ ] **LLM07–10 Misinformation / Context / Vector / Output**: Grounded citations; no secrets in prompts; outputs sanitized/validated.

## Secrets & CI/CD
- [ ] Automated secret/pattern scan passed (`scripts/security_scan.py --strict`).
- [ ] GitHub Actions workflows set top-level `permissions: contents: read` and avoid unsafe `pull_request_target` checkouts.
