# Tool & Research Selection Framework

Load when deciding which tools, sources, or subagents to use, or before invoking any external integration.

## 1. Six-Step Pre-Use Verification Gate

Before calling any external tool, CLI, MCP server, API, or browser workflow:

1. **Verify existence**: Confirm the tool/command/server is actually declared or installed in this environment.
2. **Verify accessibility**: Check auth status, connectivity, sandbox bounds, and platform compatibility (e.g., Windows `py` vs. POSIX `python3`).
3. **Understand permissions**: Identify read vs. write/execute scope and potential blast radius.
4. **Read documentation/schema**: Check exact flags, arguments, rate limits, and output contract before running.
5. **Check limitations**: Account for staleness, missing fields, readonly constraints, or `EXPERIMENTAL` status.
6. **Use minimum necessary permissions**: Prefer read-only tools and scoped paths over broad shell/admin access.

**Never** assume an integration exists just because documentation mentions it.

## 2. Task-to-Tool Selection Matrix

| Task Need | Primary Tool Category | Verification / Fallback |
| :--- | :--- | :--- |
| Current versions, CVEs, standards, releases | Web research + official docs | Cross-check primary vendor/standards URLs; label `UNVERIFIED` if blocked |
| API/library syntax & contracts | Official documentation / docs MCP | Confirm version matches repo manifest before coding |
| External repo architecture & history | GitHub source inspection / CLI | Inspect license, commit activity, tests, issues; fallback to web search |
| Local codebase structure & stack | Local file analysis + `scripts/repo_analyzer.py` | Read key manifests and entrypoints directly |
| Builds, tests, git, static checks | Terminal execution | Capture exact exit code and stdout/stderr; never silence failures |
| Live web UI, visual state, interactive flows | Browser interaction | Delegate visual/interactive flows; do not scrape JS apps with curl |
| External SaaS, cloud, issue trackers, DBs | MCP tools (when installed & authenticated) | Verify auth first; request minimum readonly scope for inspection |
| Database slow queries & schema checks | Database access (readonly first) | Run `EXPLAIN (ANALYZE, BUFFERS)` only on safe non-mutating queries/replicas |
| Functional & regression verification | Automated testing | Prefer existing test runner; write new behavioral tests |
| Secrets, dependency, CI, SAST checks | Security scanners + `scripts/security_scan.py` | Redact findings; triage false positives without disabling rules |
| Latency, CPU, memory, GPU bottlenecks | Performance profilers | Measure baseline and post-change under identical load |
| Broad parallel surveys or isolated edits | Specialized subagents | Use only when independent scope justifies coordination overhead |

## 3. When a Tool Is Unavailable or Blocked

1. State explicitly which tool/integration is missing or blocked (e.g., `gh: NOT FOUND`, unauthenticated MCP server, network denied).
2. Switch only to a sanctioned, verifiable fallback (e.g., local inspection or asking the user to sign in / grant access).
3. Never bypass auth, permissions, sandbox boundaries, or bot/CAPTCHA checks.
4. Clearly record any verification gap caused by the missing tool.
