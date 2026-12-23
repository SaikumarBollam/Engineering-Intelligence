# Research Baseline — December 20, 2026

> **Point-in-time snapshot:** This document records claims made for the 2026-12-20 baseline; it is not a live compatibility or release-status feed. Before relying on a version, API, standard revision, platform limit, licensing statement, or maturity label, re-check the linked primary source and record the new verification date. Items without a fresh primary-source check must be treated as unverified for the current task.

This dossier records the verified technical baseline used to design **Universal Engineering Intelligence** (`v1.0.0`). Every entry reflects authoritative primary documentation, technical standards, or official release guidance verified on **`2026-12-20`**. Unverified or rapidly evolving capabilities are explicitly tagged `UNVERIFIED` or `EXPERIMENTAL`.

## 1. Source Categories Consulted

1. Official Google Antigravity documentation (`antigravity.google` and bundled customization guides)
2. Agent Skills open specification (`agentskills.io`)
3. Official Model Context Protocol specification (`modelcontextprotocol.io`)
4. Official GitHub documentation (`docs.github.com` / `actions/checkout` / Artifact Attestations)
5. Official language & runtime documentation (`python.org`, `nodejs.org`, `go.dev`, `rust-lang.org`, `oracle.com`, `microsoft.com`)
6. OWASP security standards (`owasp.org` — Top 10:2025 & LLM Top 10 2026)
7. NIST publications (`nist.gov` — SP 800-218, SP 800-218r1 draft, SP 800-218A, AI RMF 1.0, AI 600-1)
8. ISO/IEC standards (ISO/IEC 42001, ISO/IEC 27001, ISO/IEC 25010:2023)
9. Supply-chain & observability specifications (SLSA v1.2, OpenTelemetry `semantic-conventions-genai`)
10. AI inference infrastructure ecosystem (vLLM, TensorRT-LLM, SGLang, NVIDIA Triton / Dynamo)

## 2. Core Standards & Technology Matrix

| Technology / Standard | What It Does | Why It Matters | Maturity / Status | Limitations | Alternatives | Licensing | Security Implications | Official Doc | Last Verified |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Google Antigravity Customizations** | Discovers skills, rules, plugins, hooks, and MCP servers across workspace (`.agents/`) and global (`~/.gemini/config/`) roots with progressive disclosure. | Canonical platform target for reusable skills, plugins, and safety hooks. | Stable (`VERIFIED`) | 24 KB per-file cap; 20k-token rules & customization budgets; hooks support `type: "command"` only. | Repo-local `AGENTS.md`, Open Agent Skills hosts | Proprietary platform docs | User/workspace hooks fail open; org hooks fail closed; treat external MCP/plugins as supply-chain inputs. | https://antigravity.google/docs/skills.md | 2026-12-20 |
| **Open Agent Skills (`SKILL.md`)** | Portable `<name>/SKILL.md` format with YAML frontmatter plus optional `scripts/`, `references/`, `assets/`. | Enables one skill repo to run across Antigravity and compatible coding agents. | Stable (`VERIFIED`) | `allowed-tools` field is marked `EXPERIMENTAL`; metadata token bloat hurts discovery if oversized. | Proprietary prompt packs | Open spec | Skills can steer tool calls—audit instructions and bundled scripts before installation. | https://agentskills.io | 2026-12-20 |
| **Model Context Protocol (`2026-07-28`)** | Stateless tool/resource/prompt protocol with `_meta` self-describing requests, mandatory `server/discover`, header routing, MRTR, and `subscriptions/listen`. | Standardizes secure AI-to-tool/data integration without connection-sticky sessions. | Stable (`VERIFIED`); Tasks moved to extensions | Legacy HTTP+SSE (`2024-11-05`) unsupported in Antigravity; clients/servers must migrate from stateful handshakes. | Direct REST/gRPC APIs, CLI wrappers | Open spec (MIT-licensed org repos — `UNVERIFIED` per individual SDK) | Tool-poisoning / prompt injection; enforce OAuth 2.1 scoping and server provenance. | https://modelcontextprotocol.io | 2026-12-20 |
| **OWASP Top 10:2025** | Categorizes top web application security risks (A01 Broken Access Control incl. SSRF through A10 Mishandling of Exceptional Conditions). | Authoritative baseline for web/API threat modeling and code reviews. | Stable (`VERIFIED`) | High-level taxonomy; pair with ASVS/CWE for granular verification controls. | CWE Top 25, NIST SSDF | CC BY-SA 4.0 | New A03 Supply Chain and A10 Exceptional Conditions categories highlight CI/CD and fail-open flaws. | https://owasp.org | 2026-12-20 |
| **OWASP Top 10 for LLM Apps (2026)** | Prioritizes LLM/agent security risks (LLM01 Prompt Injection through LLM10 Improper Output Handling). | Directly governs RAG, tool-calling agents, and prompt/output boundaries. | Stable (`VERIFIED`) | Rapidly evolving threat landscape; requires periodic re-check. | MITRE ATLAS, NIST AI 600-1 | CC BY-SA 4.0 | Focuses on indirect/cross-modal injection, excessive agency (LLM03), and vector/embedding attacks (LLM09). | https://owasp.org | 2026-12-20 |
| **NIST SP 800-218 (SSDF)** | Secure Software Development Framework (PO/PS/PW/RV); v1.1 baseline, r1 (v1.2) public draft, 800-218A GenAI profile. | Standardized SDLC security practices for enterprise and federal attestations. | v1.1 & 800-218A Stable; v1.2 `EXPERIMENTAL` (draft) (`VERIFIED`) | Process-oriented; requires concrete tooling and CI enforcement to operationalize. | OWASP SAMM, BSIMM | US Public Domain | Addresses build integrity, provenance, and foundation-model SDLC risks. | https://csrc.nist.gov | 2026-12-20 |
| **NIST AI RMF 1.0 + AI 600-1** | Lifecycle AI risk management (Govern, Map, Measure, Manage) plus Generative AI profile. | Structured risk framing for trustworthiness, hallucinations, and human oversight. | Stable (`VERIFIED`) | Non-prescriptive on implementation metrics; subject to ongoing revisions. | ISO/IEC 42001, EU AI Act guidance | US Public Domain | Helps catch governance/evaluation gaps before deployment. | https://www.nist.gov | 2026-12-20 |
| **SLSA v1.2** | Supply-chain framework adding normative Source Track (L1–L3) alongside Build Track. | Protects code authorship, branch rules, and artifact provenance end to end. | Stable (`VERIFIED`, Nov 2025) | Higher levels require platform-enforced controls and signed provenance infrastructure. | in-toto, Sigstore standalone | Apache-2.0 / Linux Foundation | Mitigates force-pushes, single-maintainer takeovers, and build tampering. | https://slsa.dev | 2026-12-20 |
| **ISO/IEC 42001 & 27001 & 25010:2023** | AIMS (38 Annex A AI controls), ISMS, and 9-characteristic software product quality model (separating IT Security and Safety). | Bridges governance audits with measurable engineering NFRs. | Stable (`VERIFIED`) | Paid standards text; full compliance audits require accredited assessors. | SOC 2, NIST CSF/AI RMF | Proprietary ISO/IEC copyright | Aligns AI safety/bias/transparency with core infosec controls. | https://www.iso.org | 2026-12-20 |
| **OpenTelemetry GenAI (`gen_ai.*`)** | Semantic conventions for LLM calls, tokens, tools, and agent spans (`semantic-conventions-genai`). | Vendor-neutral AI observability and distributed tracing schema. | `EXPERIMENTAL` (mostly Development status, `VERIFIED`) | Attribute names may change before RC/Stable; core `error.type`/`server.*` are stable. | Proprietary APM schemas | Apache-2.0 | Never log raw secrets or PII in prompt/completion span attributes. | https://opentelemetry.io | 2026-12-20 |
| **GitHub Actions (`checkout@v6`, OIDC, Attestations)** | CI/CD automation with Node 24 runtime, `$RUNNER_TEMP` credential isolation, safer fork PR defaults, OIDC, and Sigstore attestations. | Hardens automated build, test, and release pipelines against supply-chain attacks. | Stable (`VERIFIED`) | Runner minimum version required; SHA pinning adds update overhead. | GitLab CI, Buildkite, Jenkins | Proprietary service / MIT actions | Avoids `pwn-request` leaks and eliminates long-lived cloud secrets. | https://docs.github.com | 2026-12-20 |
| **vLLM / SGLang / TensorRT-LLM / Triton** | Production LLM serving engines (PagedAttention, RadixAttention, compiled kernels, multi-model orchestration) + Disaggregated Prefill-Decode. | Maximizes GPU utilization and protects TTFT/ITL under concurrency. | Stable engines; disaggregated topologies context-dependent (`CORROBORATED`) | TRT-LLM locks to NVIDIA; disaggregated serving adds KV-transfer & routing ops burden. | Managed inference APIs, llama.cpp | Apache-2.0 (vLLM, SGLang, TensorRT-LLM — `UNVERIFIED` per sub-component) | Verify model artifact integrity (`safetensors`), enforce auth/rate limits in front of serving ports. | https://docs.vllm.ai | 2026-12-20 |

## 3. Language & Runtime Baselines (`VERIFIED`, 2026-12-20)

- **Python**: 3.15.3 / 3.14.11 (5-year lifecycle; `https://www.python.org`)
- **Node.js**: 26 Active LTS (24 & 22 Maintenance LTS; 20 EOL; `https://nodejs.org`)
- **Go**: 1.27 / 1.26 (two-latest maintenance policy; 1.25 out of active maintenance; `https://go.dev`)
- **Rust**: 1.100 (6-week release train; `https://www.rust-lang.org`)
- **Java**: 25 LTS (27 feature release; `https://openjdk.org` / `https://www.oracle.com/java/`)
- **.NET**: .NET 10 LTS / .NET 11 STS (.NET 8 & 9 reached End of Support Nov 2026; `https://dotnet.microsoft.com`)

## 4. Explicit Unverified & Experimental Notes

- **Specific sub-component licensing** for individual MCP SDKs and third-party serving plugins: marked `UNVERIFIED` here; always inspect the target repository's `LICENSE` file before adoption.
- **OpenTelemetry `gen_ai.*` semantic conventions**: `EXPERIMENTAL` (Development status); wrap behind an adapter.
- **NIST SP 800-218r1 (SSDF v1.2)**: `EXPERIMENTAL` (public draft as of baseline verification).
- **Agent Skills `allowed-tools` frontmatter field**: `EXPERIMENTAL` in the open specification; omitted in `SKILL.md` for maximum cross-agent compatibility.
