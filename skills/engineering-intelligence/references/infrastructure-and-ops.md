# Infrastructure, CI/CD, Observability & Operations Reference

**Research baseline:** `2026-12-20` | Load when working with Linux, Docker, Kubernetes, CI/CD pipelines, IaC, cloud networking, observability, or production incident response.

## 1. Linux & Host Diagnostics

Start with read-only triage before mutating anything:
- **Process / CPU / memory**: `uptime`, `ps`, `top`/`htop`, `vmstat`, `free -h`, `dmesg -T` (check OOM kills), cgroup v2 limits (`/sys/fs/cgroup/`).
- **Network / sockets**: `ss -tulpn`, `ip addr`, `ip route`, DNS resolution checks, `curl -v` (timing breakdowns).
- **Storage / I/O**: `df -h`, `df -i` (inodes), `iostat -xz`.
- **Logs / services**: `journalctl -u <service> --since ...`, `systemctl status <service>`.

## 2. Containers (Docker / OCI)

- **Multi-stage builds**: Keep compilers and dev tools out of runtime images.
- **Minimal, non-root runtime**: Use distroless or minimal base images, run as a non-root UID, drop Linux capabilities, and set read-only root filesystems where possible.
- **Reproducibility & supply chain**: Pin base images by digest (`@sha256:...`), generate SBOMs, scan images in CI, and never bake secrets into image layers or build args (use BuildKit secret mounts if needed at build time).
- **Graceful shutdown**: Handle `SIGTERM` cleanly as PID 1 (or via an init shim) and avoid exec-form mistakes.

## 3. Kubernetes

- **Resource governance**: Set realistic CPU/memory `requests` and memory `limits` (understand OOMKill vs. CPU throttling trade-offs).
- **Health probes**: Configure separate `startupProbe`, `readinessProbe` (traffic gating), and `livenessProbe` (deadlock recovery only—do not tie liveness to flaky downstream dependencies).
- **Availability**: Use `PodDisruptionBudget` (PDB), topology spread constraints, rolling update `maxUnavailable`/`maxSurge`, and tested rollback commands.
- **Security**: Enforce `PodSecurityStandards` (`restricted` where feasible), least-privilege `ServiceAccount`, default-deny `NetworkPolicy`, and external secret injection.

## 4. CI/CD Hardening (GitHub Actions — Verified 2026)

- **Global least privilege**: Declare `permissions: contents: read` at workflow top level; grant write scopes (`id-token`, `attestations`, `pull-requests`) per job only.
- **`actions/checkout@v6`** (`VERIFIED`): Runs on Node 24, stores credentials outside `.git/config` under `$RUNNER_TEMP`, and refuses unsafe fork PR checkout on `pull_request_target` / `workflow_run` by default. Never bypass with `allow-unsafe-pr-checkout: true` without strict review.
- **SHA pinning**: For high-security/production repositories, pin third-party actions to full 40-char commit SHAs (with version comments) and keep them updated via Dependabot/Renovate.
- **Credential-less cloud auth**: Prefer **OIDC** short-lived tokens scoped by exact `sub` claim (`repo:org/repo:ref:refs/heads/main` or environment) over long-lived cloud keys.
- **Build provenance**: Generate signed attestations using `actions/attest-build-provenance` and verify downstream (`gh attestation verify`).

## 5. Terraform / IaC & Cloud

- Remote state with encryption, locking, and strict IAM access.
- Separate state blast radius by environment (`dev`/`staging`/`prod`) and lifecycle (networking vs. app).
- Always inspect `plan` before `apply`; enforce policy-as-code checks (e.g., OPA/Checkov) in CI and detect drift on schedule.
- Design networking explicitly: private subnets for databases, TLS 1.2/1.3 everywhere, strict security groups, predictable egress, and explicit load-balancer idle/request timeouts aligned with backend timeouts.

## 6. Observability & Incident Response

- **Metrics**: Track **RED** (Rate, Errors, Duration) for services and **USE** (Utilization, Saturation, Errors) for resources. Alert on user-facing **SLOs / burn rates**, not noisy raw CPU spikes.
- **Structured logging**: Emit JSON logs with timestamp, severity, service, version, trace/span IDs, and request IDs—**scrub PII and secrets**.
- **Distributed tracing**: Use OpenTelemetry SDKs/collectors for context propagation across HTTP, gRPC, and queues. (Note: `gen_ai.*` conventions remain largely in Development status as of Dec 2026.)
- **Incident response**: Define SEV levels, designate Incident Commander, mitigate/rollback first before deep debugging, preserve evidence/logs, and write blameless postmortems tracking root cause, detection gap, and action items with owners and dates.
