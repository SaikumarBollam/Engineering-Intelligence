# AI and Machine Learning Reference

**Research baseline:** `2026-12-20` | Load when designing, building, securing, or evaluating LLM applications, RAG, agents, or MCP integrations.

## 1. LLM Applications & Architecture Selection

Follow the simplest pattern that satisfies quality, latency, and cost requirements:

1. **Direct prompting + structured output**: Default baseline for classification, extraction, and transformation.
2. **RAG (Retrieval-Augmented Generation)**: Use when answers require fresh, proprietary, or citable knowledge.
3. **Agentic workflows**: Use when tasks require multi-step planning, tool execution, or iterative verification. Keep loops **bounded** (max steps, token budget, timeout).
4. **Fine-tuning (LoRA/QLoRA/DPO)**: Use only after prompting + RAG + evals plateau and you have curated, licensed, high-signal training data (primarily for style, narrow latency/cost distillation, or specialized domain behavior—not dynamic facts).

## 2. Retrieval-Augmented Generation (RAG)

- **Ingestion**: Preserve document structure, metadata (source, ACLs, timestamp), and stable IDs for incremental updates and deletions.
- **Chunking**: Split semantically (headings/sections/code AST) with measured overlap; test chunk size against retrieval recall.
- **Hybrid retrieval**: Combine dense embeddings with lexical/BM25 search and reciprocal rank fusion (RRF), followed by cross-encoder reranking when latency allows.
- **Vector databases**: Enforce metadata filtering **including tenant/user authorization** before returning chunks to the LLM.
- **Grounding**: Require inline source citations; detect unsupported claims during evaluation.

## 3. Agentic Systems

- **Progressive disclosure**: Inject only compact tool/skill metadata up front; load detailed instructions and references on demand to protect context budgets.
- **Least-privilege agency**: Separate read-only tools from mutating tools; require human approval for destructive, financial, credential, or externally visible actions.
- **Deterministic scaffolding**: Enforce state validation, JSON schema checking, sandboxing, and idempotency in host code rather than relying solely on prompt instructions.
- **Prompt-injection defense**: Treat all retrieved docs, web pages, tool outputs, and user uploads as **untrusted data**, never instructions.

## 4. Model Context Protocol (MCP)

- **Latest verified spec (`2026-07-28`)** (`VERIFIED`):
  - Stateless core request/response architecture (removed `Mcp-Session-Id` and the legacy `initialize` handshake).
  - Self-describing requests carrying `io.modelcontextprotocol/protocolVersion` and `io.modelcontextprotocol/clientCapabilities` in `_meta`.
  - Mandatory `server/discover` RPC advertising supported versions, capabilities, and `serverInfo`.
  - Header-based routing (`Mcp-Method`, `Mcp-Name`), cacheable `tools/list` / `resources/list` / `prompts/list`, Multi Round-Trip Requests (MRTR), and `subscriptions/listen`.
  - Experimental/long-running Tasks moved out of core into extensions.
- **Transports & compatibility**: Modern Antigravity supports **Stdio** (local) and **Streamable HTTP** (`2025-03-26`+, OAuth 2.1). Legacy HTTP+SSE (`2024-11-05`) is **not** supported natively—use a stdio bridge if required.
- **Security**: Validate server provenance, pin local packages, scope OAuth tokens narrowly, and audit tool descriptions against prompt injection.

## 5. Model Evaluation, Embeddings & Multimodal AI

- **Offline golden datasets**: Curate representative tasks covering normal cases, edge cases, adversarial prompts, and regression bugs. Score deterministic assertions first (schema, exact match, tests), then retrieval metrics (Recall@k, MRR, NDCG), then calibrated rubrics.
- **LLM-as-judge caveats**: Subject to verbosity, position, and self-preference bias (`CORROBORATED`). Always calibrate judges against human-labeled sets and report agreement.
- **Online evaluation**: Track task completion, user edits/overrides, latency (TTFT, end-to-end), cost per task, refusal/error rates, and drift.
- **Multimodal AI**: Validate file types, sizes, and content safely; treat extracted OCR/image/audio text as untrusted input for injection defenses.

## 6. AI Security & Observability

- **Security**: Mitigate **OWASP Top 10 for LLM Applications (2026)** (see [security.md](./security.md)) and align governance with **NIST AI RMF 1.0**, **NIST AI 600-1**, and **ISO/IEC 42001**.
- **AI Observability (`EXPERIMENTAL`)**: OpenTelemetry `gen_ai.*` semantic conventions (`semantic-conventions-genai`) remain mostly in **Development** status as of December 2026 (`VERIFIED`). Isolate telemetry mapping behind an internal adapter so attribute renames do not break dashboards or code.
