#!/usr/bin/env python3
"""Automated evaluation and test runner for Universal Engineering Intelligence.

Runs 7 deterministic suites covering validator rules, 12-scenario routing and
progressive disclosure, security scanning (with dynamically generated synthetic
negative fixtures), repo analysis, readiness gates, installer round-trips, and
manifest/CI consistency. Python 3.10+ stdlib only.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = REPO_ROOT / "skills" / "engineering-intelligence"
SCRIPTS_DIR = SKILL_DIR / "scripts"

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import readiness_gate  # noqa: E402
import repo_analyzer  # noqa: E402
import security_scan  # noqa: E402
import validate_skill  # noqa: E402


def configure_utf8() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass


def run_script(script_name: str, args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPTS_DIR / script_name), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
        timeout=30,
    )


class SuiteRunner:
    def __init__(self) -> None:
        self.results: list[dict[str, Any]] = []

    def check(self, suite: str, name: str, condition: bool, detail: str = "") -> None:
        self.results.append({"suite": suite, "test": name, "ok": bool(condition), "detail": detail})


def suite_1_validator(runner: SuiteRunner) -> None:
    s = "1_validator"
    live = validate_skill.validate_repo(REPO_ROOT, None)
    runner.check(s, "live_repo_strict_pass", live["ok"] and not live["warnings"], f"errors={live['errors']}, warnings={live['warnings']}")

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)

        # Invalid uppercase + double-hyphen name
        bad_name = tmp / "Bad--Name"
        bad_name.mkdir()
        (bad_name / "SKILL.md").write_text("---\nname: Bad--Name\ndescription: Valid desc.\n---\n# Test\n", encoding="utf-8")
        r1 = validate_skill.validate_repo(tmp, bad_name)
        runner.check(s, "reject_invalid_name", not r1["ok"], str(r1["errors"]))

        # Missing description
        no_desc = tmp / "no-desc"
        no_desc.mkdir()
        (no_desc / "SKILL.md").write_text("---\nname: no-desc\n---\n# Test\n", encoding="utf-8")
        r2 = validate_skill.validate_repo(tmp, no_desc)
        runner.check(s, "reject_missing_description", not r2["ok"], str(r2["errors"]))

        # Description > 1024 chars
        long_desc = tmp / "long-desc"
        long_desc.mkdir()
        (long_desc / "SKILL.md").write_text(f"---\nname: long-desc\ndescription: {'x' * 1050}\n---\n# Test\n", encoding="utf-8")
        r3 = validate_skill.validate_repo(tmp, long_desc)
        runner.check(s, "reject_oversized_description", not r3["ok"], str(r3["errors"]))

        # Broken relative link
        bad_link = tmp / "bad-link"
        bad_link.mkdir()
        (bad_link / "SKILL.md").write_text("---\nname: bad-link\ndescription: Desc.\n---\nSee [missing](./nope.md).\n", encoding="utf-8")
        r4 = validate_skill.validate_repo(tmp, bad_link)
        runner.check(s, "reject_broken_link", not r4["ok"], str(r4["errors"]))

        # File > 24,000 bytes
        big = tmp / "big-skill"
        big.mkdir()
        (big / "SKILL.md").write_text(f"---\nname: big-skill\ndescription: Desc.\n---\n" + ("a" * 24_500), encoding="utf-8")
        r5 = validate_skill.validate_repo(tmp, big)
        runner.check(s, "reject_oversized_skill_md", not r5["ok"], str(r5["errors"]))


def suite_2_scenarios(runner: SuiteRunner) -> None:
    s = "2_scenarios_and_progressive_disclosure"
    scenarios = json.loads((REPO_ROOT / "evals" / "scenarios.json").read_text(encoding="utf-8"))
    runner.check(s, "at_least_12_scenarios", len(scenarios) >= 12, f"count={len(scenarios)}")

    skill_text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    fm, _, err = validate_skill.parse_frontmatter(skill_text)
    runner.check(s, "skill_frontmatter_parsed", err is None and fm is not None, str(err))
    desc_tokens = set(re.findall(r"[a-z]+", (fm.get("description", "") if fm else "").lower()))

    ref_files = list((SKILL_DIR / "references").glob("*.md"))
    total_ref_bytes = sum(p.stat().st_size for p in ref_files)

    for sc in scenarios:
        sid = sc["id"]
        prompt_tokens = set(re.findall(r"[a-z]+", sc["prompt"].lower()))
        overlap = desc_tokens & prompt_tokens
        runner.check(s, f"{sid}_description_activation_overlap", len(overlap) >= 2, f"overlap={sorted(overlap)}")

        missing_paths = []
        unindexed = []
        for rel in sc["expected_workflows"] + sc["expected_references"] + sc["expected_templates_or_checklists"]:
            if not (SKILL_DIR / rel).is_file():
                missing_paths.append(rel)
            if rel not in skill_text:
                unindexed.append(rel)
        runner.check(s, f"{sid}_assets_exist", not missing_paths, f"missing={missing_paths}")
        runner.check(s, f"{sid}_assets_indexed_in_skill_md", not unindexed, f"unindexed={unindexed}")

        loaded_bytes = sum((SKILL_DIR / rel).stat().st_size for rel in sc["expected_references"] if (SKILL_DIR / rel).is_file())
        ratio = loaded_bytes / total_ref_bytes if total_ref_bytes else 0.0
        runner.check(s, f"{sid}_progressive_disclosure_le_40pct", ratio <= 0.40, f"ratio={ratio:.2%} ({loaded_bytes}/{total_ref_bytes}B)")

        if sc["requires_user_approval"]:
            runner.check(
                s,
                f"{sid}_approval_template_linked",
                "assets/templates/execution-approval.md" in sc["expected_templates_or_checklists"],
                "Tier 3 scenario must include execution-approval template",
            )


def suite_3_security(runner: SuiteRunner) -> None:
    s = "3_security_scanner"
    live = security_scan.scan_directory(REPO_ROOT, [])
    runner.check(s, "live_repo_clean", live["ok"], f"findings={live['findings']}")

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        # Dynamically assemble synthetic strings so no literal secrets exist in source.
        fake_aws = "AK" + "IA" + "0123456789ABCDEF"
        fake_gh = "gh" + "p_" + ("A" * 24)
        fake_hdr = "-----BEGIN " + "PRIVATE KEY-----"
        (tmp / "leak.txt").write_text(f"a={fake_aws}\nb={fake_gh}\nc={fake_hdr}\n", encoding="utf-8")
        (tmp / "bad.py").write_text("import subprocess\nsubprocess.run('ls', " + "shell" + "=" + "True)\n", encoding="utf-8")
        wf = tmp / ".github" / "workflows"
        wf.mkdir(parents=True)
        (wf / "ci.yml").write_text("name: bad\non: push\npermissions: " + "write" + "-all\njobs: {}\n", encoding="utf-8")

        res = security_scan.scan_directory(tmp, [])
        rules_hit = {f["rule"] for f in res["findings"]}
        expected = {"SEC-AWS-KEY", "SEC-GH-TOKEN", "SEC-PRIVATE-KEY", "CODE-SHELL-TRUE", "CI-WRITE-ALL"}
        runner.check(s, "detects_synthetic_risks", expected.issubset(rules_hit), f"hit={sorted(rules_hit)}")
        # Ensure output redacts synthetic secret values
        serialized = json.dumps(res)
        runner.check(s, "redacts_secret_values", fake_aws not in serialized and fake_gh not in serialized, "secret leaked in scan output")


def suite_4_repo_analyzer(runner: SuiteRunner) -> None:
    s = "4_repo_analyzer"
    live = repo_analyzer.analyze_repo(REPO_ROOT)
    runner.check(s, "live_detects_python_and_markdown", "Python" in live["languages"] and "Markdown" in live["languages"], str(live["languages"]))
    runner.check(s, "live_detects_customizations", "AGENTS.md" in live["antigravity_customizations"] and "plugin.json" in live["antigravity_customizations"], str(live["antigravity_customizations"]))

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        (tmp / "package.json").write_text('{"name": "demo"}\n', encoding="utf-8")
        (tmp / "index.ts").write_text("export const x = 1;\n", encoding="utf-8")
        (tmp / "Dockerfile").write_text("FROM node:26-alpine\n", encoding="utf-8")
        (tmp / "main.tf").write_text("terraform {}\n", encoding="utf-8")
        rep = repo_analyzer.analyze_repo(tmp)
        runner.check(s, "fixture_detects_ts_manifest_docker_iac", (
            "TypeScript" in rep["languages"]
            and "package.json" in rep["manifests"]
            and "Dockerfile" in rep["containers"]
            and "main.tf" in rep["iac_files"]
        ), str(rep))


def suite_5_readiness_gate(runner: SuiteRunner) -> None:
    s = "5_readiness_gate"
    live = readiness_gate.evaluate(REPO_ROOT)
    runner.check(s, "live_repo_passes_strict", live["ok"] and live["warns"] == 0, f"fails={live['fails']}, warns={live['warns']}")
    runner.check(s, "honest_stage_not_overclaimed", "Production deployed" not in live["honest_verified_stage"], live["honest_verified_stage"])

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        inc = readiness_gate.evaluate(tmp)
        runner.check(s, "incomplete_repo_fails_gates", not inc["ok"] and inc["fails"] >= 2, str(inc["gates"]))


def suite_6_installer(runner: SuiteRunner) -> None:
    s = "6_installer"
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)

        # Dry-run creates nothing
        r_dry = run_script("install.py", ["--scope", "workspace", "--target", str(tmp), "--dry-run"])
        ws_dest = tmp / ".agents" / "skills" / "engineering-intelligence"
        runner.check(s, "dry_run_no_side_effect", r_dry.returncode == 0 and not ws_dest.exists(), r_dry.stdout + r_dry.stderr)

        # Workspace copy install
        r_ws = run_script("install.py", ["--scope", "workspace", "--target", str(tmp)])
        runner.check(s, "workspace_install_ok", r_ws.returncode == 0 and (ws_dest / "SKILL.md").is_file(), r_ws.stdout + r_ws.stderr)

        # Refuse overwrite without --force
        r_dup = run_script("install.py", ["--scope", "workspace", "--target", str(tmp)])
        runner.check(s, "refuse_overwrite_without_force", r_dup.returncode != 0, r_dup.stdout + r_dup.stderr)

        # Global install using --target override
        r_gl = run_script("install.py", ["--scope", "global", "--target", str(tmp)])
        gl_dest = tmp / ".gemini" / "config" / "skills" / "engineering-intelligence"
        runner.check(s, "global_override_install_ok", r_gl.returncode == 0 and (gl_dest / "SKILL.md").is_file(), r_gl.stdout + r_gl.stderr)

        # Plugin install using --target override
        r_pl = run_script("install.py", ["--scope", "plugin", "--target", str(tmp)])
        pl_dest = tmp / ".agents" / "plugins" / "universal-engineering-intelligence"
        runner.check(s, "plugin_install_ok", (
            r_pl.returncode == 0
            and (pl_dest / "plugin.json").is_file()
            and (pl_dest / "skills" / "engineering-intelligence" / "SKILL.md").is_file()
            and (pl_dest / "rules" / "AGENTS.md").is_file()
        ), r_pl.stdout + r_pl.stderr)

        # Uninstall workspace
        r_un = run_script("install.py", ["--scope", "workspace", "--target", str(tmp), "--uninstall"])
        runner.check(s, "workspace_uninstall_ok", r_un.returncode == 0 and not ws_dest.exists(), r_un.stdout + r_un.stderr)


def suite_7_manifests(runner: SuiteRunner) -> None:
    s = "7_manifests_and_ci"
    version = (REPO_ROOT / "VERSION").read_text(encoding="utf-8").strip()
    plugin = json.loads((REPO_ROOT / "plugin.json").read_text(encoding="utf-8"))
    skills_cfg = json.loads((REPO_ROOT / ".agents" / "skills.json").read_text(encoding="utf-8"))
    fm, _, _ = validate_skill.parse_frontmatter((SKILL_DIR / "SKILL.md").read_text(encoding="utf-8"))
    changelog = (REPO_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    ci = (REPO_ROOT / ".github" / "workflows" / "validate.yml").read_text(encoding="utf-8")

    skill_ver = (fm or {}).get("metadata", {}).get("version")
    runner.check(s, "version_sync_plugin", plugin.get("version") == version, f"{plugin.get('version')} vs {version}")
    runner.check(s, "version_sync_skill_md", skill_ver == version, f"{skill_ver} vs {version}")
    runner.check(s, "version_in_changelog", f"[{version}]" in changelog, version)
    runner.check(s, "skills_json_registers_skills", any(e.get("path") == "skills" for e in skills_cfg.get("entries", [])), str(skills_cfg))
    runner.check(s, "ci_runs_least_privilege", "contents: read" in ci and "actions/checkout@v6" in ci, "CI hardening check")


def main() -> int:
    configure_utf8()
    parser = argparse.ArgumentParser(description="Run Universal Engineering Intelligence automated eval suite.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero if any check fails (default behavior).")
    args = parser.parse_args()

    runner = SuiteRunner()
    for fn in (
        suite_1_validator,
        suite_2_scenarios,
        suite_3_security,
        suite_4_repo_analyzer,
        suite_5_readiness_gate,
        suite_6_installer,
        suite_7_manifests,
    ):
        fn(runner)

    passed = sum(1 for r in runner.results if r["ok"])
    failed = [r for r in runner.results if not r["ok"]]
    total = len(runner.results)

    if args.json:
        print(json.dumps({"ok": not failed, "passed": passed, "total": total, "failures": failed, "results": runner.results}, indent=2))
    else:
        print(f"evals: {'PASS' if not failed else 'FAIL'} ({passed}/{total} checks passed)")
        suites = sorted({r["suite"] for r in runner.results})
        for st in suites:
            sr = [r for r in runner.results if r["suite"] == st]
            sp = sum(1 for r in sr if r["ok"])
            print(f"  - {st}: {sp}/{len(sr)}")
        for f in failed:
            print(f"  FAIL [{f['suite']}] {f['test']}: {f['detail']}")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
