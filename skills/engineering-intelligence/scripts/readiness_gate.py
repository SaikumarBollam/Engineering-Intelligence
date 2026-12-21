#!/usr/bin/env python3
"""Evaluate repository hygiene against automated Production Engineering Gates.

Honestly reports the highest verified local maturity stage — never claims
Staging verified, Production deployed, or Production monitored.
Uses Python 3.10+ standard library only.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

# Allow sibling imports when executed directly.
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import security_scan  # noqa: E402
import validate_skill  # noqa: E402


def configure_utf8() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass


def gate(name: str, status: str, detail: str) -> dict[str, str]:
    return {"gate": name, "status": status, "detail": detail}


def evaluate(root: Path) -> dict[str, Any]:
    gates: list[dict[str, str]] = []

    readme = root / "README.md"
    gates.append(gate("documentation_readme", "PASS" if readme.is_file() and readme.stat().st_size > 200 else "FAIL", "README.md present and non-trivial"))

    lic = root / "LICENSE"
    gates.append(gate("license", "PASS" if lic.is_file() else "WARN", "LICENSE file present"))

    ver = root / "VERSION"
    chg = root / "CHANGELOG.md"
    gates.append(gate("versioning_changelog", "PASS" if ver.is_file() and chg.is_file() else "WARN", "VERSION and CHANGELOG.md present"))

    gi = root / ".gitignore"
    gates.append(gate("gitignore", "PASS" if gi.is_file() else "WARN", ".gitignore present"))

    wf_dir = root / ".github" / "workflows"
    has_ci = wf_dir.is_dir() and any(wf_dir.glob("*.y*ml"))
    gates.append(gate("ci_workflow", "PASS" if has_ci else "WARN", "GitHub Actions workflow present"))

    has_tests = (root / "tests").is_dir() or (root / "evals" / "run_evals.py").is_file()
    gates.append(gate("automated_tests_or_evals", "PASS" if has_tests else "FAIL", "tests/ directory or evals/run_evals.py present"))

    sec = security_scan.scan_directory(root, [])
    sec_status = "PASS" if sec["ok"] else ("FAIL" if any(f["severity"] == "high" for f in sec["findings"]) else "WARN")
    gates.append(gate("security_scan", sec_status, f"{len(sec['findings'])} findings across {sec['files_scanned']} files"))

    skill_dir = root / "skills" / "engineering-intelligence"
    if skill_dir.is_dir():
        val = validate_skill.validate_repo(root, None)
        v_status = "PASS" if val["ok"] and not val["warnings"] else ("FAIL" if not val["ok"] else "WARN")
        gates.append(gate("skill_compliance", v_status, f"errors={len(val['errors'])}, warnings={len(val['warnings'])}"))
    else:
        has_manifest = any((root / m).is_file() for m in ("package.json", "pyproject.toml", "Cargo.toml", "go.mod"))
        has_lock = any((root / lk).is_file() for lk in ("package-lock.json", "pnpm-lock.yaml", "yarn.lock", "poetry.lock", "uv.lock", "Cargo.lock", "go.sum"))
        dep_status = "PASS" if (not has_manifest or has_lock) else "WARN"
        gates.append(gate("dependency_lockfile", dep_status, f"manifest={has_manifest}, lockfile={has_lock}"))

    fails = sum(1 for g in gates if g["status"] == "FAIL")
    warns = sum(1 for g in gates if g["status"] == "WARN")
    stage = "Implemented" if fails > 0 else "Locally tested (automated gates only; runtime/staging verification still required)"

    return {
        "ok": fails == 0,
        "root": str(root),
        "fails": fails,
        "warns": warns,
        "honest_verified_stage": stage,
        "gates": gates,
    }


def main() -> int:
    configure_utf8()
    parser = argparse.ArgumentParser(description="Evaluate automated Production Engineering Gates.")
    parser.add_argument("--path", type=Path, default=Path(__file__).resolve().parents[3], help="Repository directory.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero on WARN or FAIL.")
    args = parser.parse_args()

    result = evaluate(args.path.resolve())
    failed = (not result["ok"]) or (args.strict and result["warns"] > 0)

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"readiness_gate: {'PASS' if not failed else 'FAIL'} (fails={result['fails']}, warns={result['warns']})")
        print(f"  Honest verified stage: {result['honest_verified_stage']}")
        for g in result["gates"]:
            print(f"  [{g['status']}] {g['gate']}: {g['detail']}")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
