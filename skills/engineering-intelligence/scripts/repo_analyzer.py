#!/usr/bin/env python3
"""Read-only repository inspector summarizing stack, structure, CI, tests, and customizations.

Uses Python 3.10+ standard library only.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any

SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv", "dist", "build"}
LANG_MAP = {
    ".py": "Python",
    ".ts": "TypeScript",
    ".tsx": "TypeScript",
    ".js": "JavaScript",
    ".jsx": "JavaScript",
    ".mjs": "JavaScript",
    ".cjs": "JavaScript",
    ".go": "Go",
    ".rs": "Rust",
    ".java": "Java",
    ".cs": "C#",
    ".cpp": "C++",
    ".cc": "C++",
    ".h": "C/C++ Header",
    ".c": "C",
    ".md": "Markdown",
    ".json": "JSON",
    ".yml": "YAML",
    ".yaml": "YAML",
    ".toml": "TOML",
    ".tf": "Terraform",
    ".sh": "Shell",
    ".ps1": "PowerShell",
    ".sql": "SQL",
}
MANIFEST_NAMES = {
    "package.json", "package-lock.json", "pnpm-lock.yaml", "yarn.lock",
    "pyproject.toml", "requirements.txt", "poetry.lock", "uv.lock",
    "Cargo.toml", "Cargo.lock", "go.mod", "go.sum", "pom.xml",
    "build.gradle", "build.gradle.kts", "Directory.Build.props",
}


def configure_utf8() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass


def git_info(root: Path) -> dict[str, Any]:
    if not (root / ".git").exists():
        return {"is_git_repo": False}
    try:
        branch = subprocess.run(
            ["git", "-C", str(root), "branch", "--show-current"],
            capture_output=True, text=True, timeout=5, check=False,
        )
        status = subprocess.run(
            ["git", "-C", str(root), "status", "--porcelain"],
            capture_output=True, text=True, timeout=5, check=False,
        )
        dirty_lines = [ln for ln in status.stdout.splitlines() if ln.strip()]
        return {
            "is_git_repo": True,
            "branch": branch.stdout.strip() or "(detached)",
            "dirty_files": len(dirty_lines),
        }
    except (OSError, subprocess.SubprocessError):
        return {"is_git_repo": True, "branch": "unknown", "dirty_files": None}


def analyze_repo(root: Path) -> dict[str, Any]:
    lang_counts: Counter[str] = Counter()
    manifests: list[str] = []
    ci_files: list[str] = []
    containers: list[str] = []
    iac_files: list[str] = []
    tests: list[str] = []
    customizations: list[str] = []
    total_files = 0

    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        total_files += 1
        rel = path.relative_to(root).as_posix()
        lang = LANG_MAP.get(path.suffix.lower())
        if lang:
            lang_counts[lang] += 1
        if path.name in MANIFEST_NAMES or path.suffix.lower() in {".csproj", ".sln"}:
            manifests.append(rel)
        if rel.startswith(".github/workflows/") or path.name in {".gitlab-ci.yml", "Jenkinsfile"}:
            ci_files.append(rel)
        if path.name.startswith("Dockerfile") or path.name.startswith("docker-compose"):
            containers.append(rel)
        if path.suffix.lower() in {".tf", ".tfvars"} or path.name == "Chart.yaml":
            iac_files.append(rel)
        if any(tok in rel.lower().split("/") for tok in ("test", "tests", "evals")) or path.name.startswith("test_"):
            tests.append(rel)
        if (
            rel in {"AGENTS.md", "GEMINI.md", "plugin.json", "hooks.json", "mcp_config.json"}
            or rel.startswith(".agents/")
            or path.name == "SKILL.md"
        ):
            customizations.append(rel)

    return {
        "root": str(root),
        "total_files": total_files,
        "git": git_info(root),
        "languages": dict(lang_counts.most_common()),
        "manifests": manifests,
        "ci_files": ci_files,
        "containers": containers,
        "iac_files": iac_files,
        "test_and_eval_files": tests[:25],
        "test_and_eval_count": len(tests),
        "antigravity_customizations": customizations,
    }


def format_markdown(report: dict[str, Any]) -> str:
    lines = [
        "# Repository Analysis Report",
        "",
        f"- **Path:** `{report['root']}`",
        f"- **Total Files (excluding VCS/caches):** {report['total_files']}",
        f"- **Git Repo:** {report['git']['is_git_repo']}"
        + (f" (branch: `{report['git']['branch']}`, dirty: {report['git']['dirty_files']})" if report["git"]["is_git_repo"] else ""),
        "",
        "## Languages & Formats",
        "",
        "| Language / Format | Files |",
        "| :--- | ---: |",
    ]
    for lang, count in report["languages"].items():
        lines.append(f"| {lang} | {count} |")
    if not report["languages"]:
        lines.append("| (none detected) | 0 |")

    def add_section(title: str, items: list[str]) -> None:
        lines.extend(["", f"## {title}", ""])
        if items:
            for item in items:
                lines.append(f"- `{item}`")
        else:
            lines.append("- None detected")

    add_section("Package & Build Manifests", report["manifests"])
    add_section("CI/CD Configurations", report["ci_files"])
    add_section("Containers", report["containers"])
    add_section("Infrastructure as Code", report["iac_files"])
    add_section(f"Tests & Evals ({report['test_and_eval_count']} files)", report["test_and_eval_files"])
    add_section("Antigravity Customizations", report["antigravity_customizations"])
    return "\n".join(lines)


def main() -> int:
    configure_utf8()
    parser = argparse.ArgumentParser(description="Analyze repository structure and stack (read-only).")
    parser.add_argument("--path", type=Path, default=Path(__file__).resolve().parents[3], help="Repository directory.")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown", help="Output format.")
    args = parser.parse_args()

    target = args.path.resolve()
    if not target.is_dir():
        print(f"ERROR: Directory not found: {target}", file=sys.stderr)
        return 1

    report = analyze_repo(target)
    if args.format == "json":
        print(json.dumps(report, indent=2))
    else:
        print(format_markdown(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
