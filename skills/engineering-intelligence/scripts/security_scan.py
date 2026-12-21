#!/usr/bin/env python3
"""Scan a repository for hardcoded secrets, unsafe CI configs, and risky shell patterns.

Redacts all matched values so sensitive strings are never printed in plaintext.
Uses Python 3.10+ standard library only.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import re
import sys
from pathlib import Path
from typing import Any

SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv", "dist", "build"}
BINARY_EXTS = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf", ".zip", ".tar", ".gz",
    ".whl", ".exe", ".dll", ".so", ".dylib", ".pyc", ".woff", ".woff2", ".ttf",
}

SECRET_RULES: list[tuple[str, str, re.Pattern[str]]] = [
    ("SEC-AWS-KEY", "Potential AWS access key ID", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("SEC-GH-TOKEN", "Potential GitHub personal access token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b")),
    ("SEC-PRIVATE-KEY", "Potential private key header", re.compile(r"-----BEGIN (?:RSA |EC |DSA |OPENSSH )?PRIVATE KEY-----")),
    ("SEC-API-ASSIGN", "Potential hardcoded secret/token assignment", re.compile(r"(?i)\b(?:api_key|secret_key|access_token|password)\s*[:=]\s*['\"][A-Za-z0-9_\-/+=]{16,}['\"]")),
    ("SEC-CONN-URI", "Potential connection string with embedded credentials", re.compile(r"\b(?:postgres|postgresql|mysql|mongodb|redis)://[^:/\s]+:[^@/\s]{6,}@")),
]

CODE_RULES: list[tuple[str, str, re.Pattern[str], set[str]]] = [
    ("CODE-SHELL-TRUE", "subprocess called with shell=True", re.compile(r"\bshell\s*=\s*True\b"), {".py"}),
    ("CODE-EVAL", "Use of dynamic eval()", re.compile(r"(?<![A-Za-z0-9_])eval\s*\("), {".py", ".js", ".ts", ".mjs", ".cjs"}),
    ("CODE-RM-RF-ROOT", "Dangerous recursive root deletion pattern", re.compile(r"\brm\s+-rf\s+/(?:\s|$)"), {".sh", ".bash", ".yml", ".yaml", ".py"}),
    ("CODE-CURL-PIPE-SH", "Unverified curl piped directly to shell", re.compile(r"curl\s+[^|\n]+\|\s*(?:ba)?sh\b"), {".sh", ".bash", ".yml", ".yaml"}),
]


def configure_utf8() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass


def redact(value: str) -> str:
    if len(value) <= 6:
        return "[REDACTED]"
    return f"{value[:2]}...[{len(value)} chars REDACTED]...{value[-2:]}"


def is_excluded(rel_posix: str, patterns: list[str]) -> bool:
    return any(fnmatch.fnmatch(rel_posix, pat) for pat in patterns)


def scan_workflow(wf_path: Path, rel: str, findings: list[dict[str, Any]]) -> None:
    text = wf_path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    if not re.search(r"(?m)^permissions\s*:", text):
        findings.append({
            "rule": "CI-MISSING-PERMS",
            "severity": "medium",
            "file": rel,
            "line": 1,
            "message": "Workflow missing explicit top-level 'permissions:' block.",
        })
    for idx, line in enumerate(lines, start=1):
        if re.search(r"\bwrite-all\b", line):
            findings.append({
                "rule": "CI-WRITE-ALL",
                "severity": "high",
                "file": rel,
                "line": idx,
                "message": "Workflow grants 'write-all' permissions instead of least privilege.",
            })
    if re.search(r"(?m)^\s*pull_request_target\b", text) and re.search(r"github\.event\.pull_request\.head\.(?:sha|ref)", text):
        findings.append({
            "rule": "CI-UNSAFE-PR-TARGET",
            "severity": "high",
            "file": rel,
            "line": 1,
            "message": "pull_request_target combined with untrusted PR head ref/sha checkout risk.",
        })


def scan_directory(root: Path, excludes: list[str]) -> dict[str, Any]:
    findings: list[dict[str, Any]] = []
    files_scanned = 0
    self_path = Path(__file__).resolve()

    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() in BINARY_EXTS:
            continue
        rel = path.relative_to(root).as_posix()
        if is_excluded(rel, excludes):
            continue
        if path.resolve() == self_path:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        files_scanned += 1
        lines = text.splitlines()
        in_workflow = rel.startswith(".github/workflows/") and path.suffix.lower() in {".yml", ".yaml"}
        if in_workflow:
            scan_workflow(path, rel, findings)

        for idx, line in enumerate(lines, start=1):
            for rule_id, msg, pattern in SECRET_RULES:
                m = pattern.search(line)
                if m:
                    findings.append({
                        "rule": rule_id,
                        "severity": "high",
                        "file": rel,
                        "line": idx,
                        "message": f"{msg} (match: {redact(m.group(0))})",
                    })
            if path.suffix.lower() in {".py", ".js", ".ts", ".mjs", ".cjs", ".sh", ".bash", ".yml", ".yaml"}:
                for rule_id, msg, pattern, exts in CODE_RULES:
                    if path.suffix.lower() in exts and pattern.search(line):
                        findings.append({
                            "rule": rule_id,
                            "severity": "medium",
                            "file": rel,
                            "line": idx,
                            "message": msg,
                        })

    return {
        "ok": len(findings) == 0,
        "root": str(root),
        "files_scanned": files_scanned,
        "findings": findings,
    }


def main() -> int:
    configure_utf8()
    parser = argparse.ArgumentParser(description="Scan repository for secrets, unsafe CI, and risky code patterns.")
    parser.add_argument("--path", type=Path, default=Path(__file__).resolve().parents[3], help="Directory to scan.")
    parser.add_argument("--exclude", action="append", default=[], help="Glob pattern relative to root to exclude.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero on any finding (including medium).")
    args = parser.parse_args()

    result = scan_directory(args.path.resolve(), args.exclude)
    high_count = sum(1 for f in result["findings"] if f["severity"] == "high")
    failed = (high_count > 0) or (args.strict and len(result["findings"]) > 0)

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        status = "PASS" if not failed else "FAIL"
        print(f"security_scan: {status} (files_scanned={result['files_scanned']}, findings={len(result['findings'])}, high={high_count})")
        for f in result["findings"]:
            print(f"  [{f['severity'].upper()}] {f['rule']} {f['file']}:{f['line']} - {f['message']}")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
