# Security & Supply-Chain Reference

**Research baseline:** `2026-12-20` | Load when reviewing security posture, fixing vulnerabilities, designing auth/authz, handling secrets, or securing AI systems and CI/CD.

## 1. OWASP Top 10:2025 (Web Applications) (`VERIFIED`)

| ID | Category | Primary Mitigation |
| :--- | :--- | :--- |
| **A01:2025** | Broken Access Control *(incl. SSRF)* | Default-deny server-side checks per object/action; allowlist outbound URLs & block metadata IPs |
| **A02:2025** | Security Misconfiguration | Hardened defaults, minimal services, strict headers/CORS, automated IaC scanning |
| **A03:2025** | Software Supply Chain Failures | Lockfiles, pinned digests/SHAs, SBOMs, SCA scanning, SLSA v1.2 Source + Build controls |
| **A04:2025** | Cryptographic Failures | TLS 1.2/1.3, modern AEAD ciphers, Argon2id/scrypt for passwords, managed KMS keys |
| **A05:2025** | Injection | Parameterized queries, safe templating, strict input validation, zero shell-string interpolation |
| **A06:2025** | Insecure Design | Threat modeling (STRIDE), rate limits, invariant checks, safe failure design |
| **A07:2025** | Authentication Failures | OAuth 2.1/OIDC, MFA/Passkeys, short-lived tokens, secure session invalidation |
| **A08:2025** | Software or Data Integrity Failures | Signed artifacts, provenance verification, safe deserialization |
| **A09:2025** | Security Logging & Alerting Failures | Structured audit logs for auth/admin/failures, tamper-resistant storage, actionable alerts |
| **A10:2025** | Mishandling of Exceptional Conditions | Fail-closed error handling, bounded resources, safe generic client error messages |

## 2. OWASP Top 10 for LLM Applications (2026) (`VERIFIED`)

| ID | Category | Primary Mitigation |
| :--- | :--- | :--- |
| **LLM01** | Prompt Injection | Separate instructions from untrusted data; privilege-isolate tool calls; validate actions in code |
| **LLM02** | Sensitive Information Disclosure | Minimize context PII, redact logs/outputs, enforce ACLs before RAG retrieval |
| **LLM03** | Excessive Agency | Narrow tool scopes, read-only defaults, explicit human approval for high-risk mutations |
| **LLM04** | Supply Chain Vulnerabilities | Verify model/adapter/plugin provenance, checksums, safetensors over pickle |
| **LLM05** | Data and Model Poisoning | Authenticate ingestion pipelines, validate datasets, track provenance and eval regressions |
| **LLM06** | Unbounded Consumption | Enforce token, step, concurrency, rate, and cost budgets with circuit breakers |
| **LLM07** | Misinformation | Require grounded citations, deterministic verification, and honest uncertainty reporting |
| **LLM08** | Hidden Context Exposure | Never embed secrets in system prompts; enforce auth/policy in code, not prompt text |
| **LLM09** | Vector and Embedding Weaknesses | Tenant-isolate indexes, sanitize indexed text, enforce pre-retrieval ACL filters |
| **LLM10** | Improper Output Handling | Treat model output as untrusted; escape, schema-validate, and parameterize downstream |

## 3. Core Controls & Standards

- **Authentication & Authorization**: Use OAuth 2.1 + OIDC (PKCE for public clients) and WebAuthn/Passkeys where suitable. Enforce RBAC/ABAC/ReBAC on the server for **every** request and record ID; never trust client-supplied role/tenant fields.
- **Secrets Management**: Zero plaintext secrets in code, repos, container layers, prompts, or logs. Use KMS/Vault/Secret Manager and short-lived OIDC federation. Rotate immediately if exposed.
- **Supply Chain (`SLSA v1.2` + `NIST SSDF`)**:
  - **SLSA v1.2** (`VERIFIED`, Nov 2025) adds a normative **Source Track (L1–L3)** (protected branches, peer review, provenance of commits, history integrity) alongside the **Build Track**.
  - **NIST SP 800-218** (SSDF v1.1 baseline: PO, PS, PW, RV; **SP 800-218r1** v1.2 draft; **SP 800-218A** GenAI/Foundation Models profile).
  - Maintain CycloneDX or SPDX SBOMs and run automated dependency vulnerability scans.
- **Governance & Alignment**: Map security controls to **ISO/IEC 27001** (ISMS) and AI lifecycle governance/impact assessments to **ISO/IEC 42001** (AIMS, 38 Annex A controls) and **NIST AI RMF 1.0**.
- **Privacy & Threat Modeling**: Apply data minimization, explicit retention limits, encryption at rest/in transit, and PII redaction. Run **STRIDE** (Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege) on new trust boundaries.
