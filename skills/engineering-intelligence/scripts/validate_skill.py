#!/usr/bin/env python3
"""Validate SKILL.md frontmatter, Antigravity caps, Markdown links, JSON, and CI YAML.

Uses Python 3.10+ standard library only (zero third-party dependencies).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")

MAX_SKILL_BYTES = 24_000
MAX_SKILL_LINES = 500
MAX_RULE_BYTES = 24_000
MAX_NAME_LEN = 64
MAX_DESC_LEN = 1_024
MAX_COMPAT_LEN = 500


def configure_utf8() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass


def unquote(val: str) -> str:
    val = val.strip()
    if len(val) >= 2 and ((val[0] == '"' and val[-1] == '"') or (val[0] == "'" and val[-1] == "'")):
        return val[1:-1]
    return val


def parse_frontmatter(text: str) -> tuple[dict[str, Any] | None, str, str | None]:
    """Minimal stdlib-only YAML frontmatter parser for SKILL.md."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text, "Missing opening '---' YAML frontmatter delimiter."
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        return None, text, "Missing closing '---' YAML frontmatter delimiter."

    fm_lines = lines[1:end_idx]
    body = "\n".join(lines[end_idx + 1 :])
    data: dict[str, Any] = {}
    i = 0
    while i < len(fm_lines):
        raw = fm_lines[i]
        if not raw.strip() or raw.lstrip().startswith("#"):
            i += 1
            continue
        if "\t" in raw:
            return None, body, f"Tab character found in frontmatter line {i + 2}."
        indent = len(raw) - len(raw.lstrip(" "))
        if indent != 0 or ":" not in raw:
            return None, body, f"Invalid frontmatter syntax on line {i + 2}: {raw!r}"
        key, rest = raw.split(":", 1)
        key = key.strip()
        rest = rest.strip()
        i += 1

        if rest in (">", ">-", "|", "|-"):
            fold = rest.startswith(">")
            block: list[str] = []
            while i < len(fm_lines):
                nxt = fm_lines[i]
                if not nxt.strip():
                    block.append("")
                    i += 1
                    continue
                if len(nxt) - len(nxt.lstrip(" ")) == 0:
                    break
                block.append(nxt.strip())
                i += 1
            if fold:
                parts: list[str] = []
                buf: list[str] = []
                for b in block:
                    if b == "":
                        if buf:
                            parts.append(" ".join(buf))
                            buf = []
                    else:
                        buf.append(b)
                if buf:
                    parts.append(" ".join(buf))
                data[key] = "\n\n".join(parts)
            else:
                data[key] = "\n".join(block)
        elif rest == "":
            mapping: dict[str, str] = {}
            while i < len(fm_lines):
                nxt = fm_lines[i]
                if not nxt.strip() or nxt.lstrip().startswith("#"):
                    i += 1
                    continue
                if len(nxt) - len(nxt.lstrip(" ")) == 0:
                    break
                if ":" not in nxt:
                    return None, body, f"Invalid nested mapping on line {i + 2}: {nxt!r}"
                mk, mv = nxt.strip().split(":", 1)
                mapping[mk.strip()] = unquote(mv)
                i += 1
            data[key] = mapping
        else:
            data[key] = unquote(rest)

    return data, body, None


def strip_fenced_blocks(text: str) -> str:
    out: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    for line in text.splitlines():
        m = FENCE_RE.match(line)
        if m:
            tok = m.group(1)
            if not in_fence:
                in_fence = True
                fence_char = tok[0]
                fence_len = len(tok)
            elif tok[0] == fence_char and len(tok) >= fence_len:
                in_fence = False
            out.append("")
            continue
        out.append("" if in_fence else line)
    return "\n".join(out)


def check_links(md_path: Path, errors: list[str]) -> int:
    text = strip_fenced_blocks(md_path.read_text(encoding="utf-8"))
    checked = 0
    for raw_target in LINK_RE.findall(text):
        target = raw_target.strip().split(" ", 1)[0].strip("<>")
        if not target or target.startswith(("#", "http://", "https://", "mailto:", "file://")):
            continue
        if "<" in target or ">" in target:
            continue
        path_part = target.split("#", 1)[0].split("?", 1)[0]
        if not path_part:
            continue
        checked += 1
        resolved = (md_path.parent / path_part).resolve()
        if not resolved.exists():
            errors.append(f"Broken link in {md_path}: '{raw_target}' -> '{resolved}'")
    return checked


def validate_skill_dir(skill_dir: Path, errors: list[str], warnings: list[str]) -> dict[str, Any]:
    skill_md = skill_dir / "SKILL.md"
    info: dict[str, Any] = {"skill_dir": str(skill_dir), "links_checked": 0}
    if not skill_md.is_file():
        errors.append(f"Missing SKILL.md in {skill_dir}")
        return info

    raw_bytes = skill_md.read_bytes()
    text = raw_bytes.decode("utf-8")
    size = len(raw_bytes)
    lines = text.splitlines()
    info["skill_md_bytes"] = size
    info["skill_md_lines"] = len(lines)

    if size > MAX_SKILL_BYTES:
        errors.append(f"{skill_md} exceeds {MAX_SKILL_BYTES} bytes ({size} bytes).")

    fm, body, parse_err = parse_frontmatter(text)
    if parse_err or fm is None:
        errors.append(f"{skill_md}: {parse_err}")
        return info

    body_lines = body.splitlines()
    info["skill_body_lines"] = len(body_lines)
    if len(body_lines) > MAX_SKILL_LINES:
        errors.append(f"{skill_md} body exceeds {MAX_SKILL_LINES} lines ({len(body_lines)} lines).")

    name = fm.get("name")
    if not isinstance(name, str) or not name.strip():
        errors.append(f"{skill_md}: missing required 'name' field.")
    else:
        if len(name) > MAX_NAME_LEN:
            errors.append(f"{skill_md}: 'name' exceeds {MAX_NAME_LEN} chars ({len(name)}).")
        if not NAME_RE.match(name):
            errors.append(f"{skill_md}: 'name' must be lowercase alphanumeric with single hyphens: {name!r}")
        if name != skill_dir.name:
            errors.append(f"{skill_md}: 'name' ({name!r}) must match parent directory ({skill_dir.name!r}).")

    desc = fm.get("description")
    if not isinstance(desc, str) or not desc.strip():
        errors.append(f"{skill_md}: missing required 'description' field.")
    elif len(desc) > MAX_DESC_LEN:
        errors.append(f"{skill_md}: 'description' exceeds {MAX_DESC_LEN} chars ({len(desc)}).")
    info["description_chars"] = len(desc) if isinstance(desc, str) else 0

    compat = fm.get("compatibility")
    if compat is not None:
        if not isinstance(compat, str) or len(compat) > MAX_COMPAT_LEN:
            errors.append(f"{skill_md}: 'compatibility' must be a string <= {MAX_COMPAT_LEN} chars.")

    info["metadata"] = fm.get("metadata") if isinstance(fm.get("metadata"), dict) else {}

    for md_file in sorted(skill_dir.rglob("*.md")):
        info["links_checked"] += check_links(md_file, errors)

    if len(lines) > 450:
        warnings.append(f"{skill_md} is approaching the 500-line recommended ceiling ({len(lines)} lines).")
    return info


def validate_workflow_yaml(yml_path: Path, errors: list[str]) -> None:
    text = yml_path.read_text(encoding="utf-8")
    top_keys: set[str] = set()
    for idx, line in enumerate(text.splitlines(), start=1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if "\t" in line:
            errors.append(f"{yml_path}:{idx}: tab indentation is invalid in YAML.")
        if not line.startswith(" ") and ":" in line:
            key = line.split(":", 1)[0].strip()
            top_keys.add(key)
    for req in ("name", "on", "permissions", "jobs"):
        if req not in top_keys:
            errors.append(f"{yml_path}: missing required top-level key '{req}'.")


def validate_repo(repo_root: Path, skill_override: Path | None) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    stats: dict[str, Any] = {"repo": str(repo_root), "links_checked": 0, "json_checked": 0, "yaml_checked": 0}

    skill_dir = skill_override.resolve() if skill_override else (repo_root / "skills" / "engineering-intelligence")
    stats["skill"] = validate_skill_dir(skill_dir, errors, warnings)
    stats["links_checked"] += stats["skill"].get("links_checked", 0)

    if skill_override is None:
        for rule_rel in ("AGENTS.md", "rules/AGENTS.md"):
            rule_path = repo_root / rule_rel
            if rule_path.is_file():
                b = len(rule_path.read_bytes())
                if b > MAX_RULE_BYTES:
                    errors.append(f"{rule_path} exceeds {MAX_RULE_BYTES} bytes ({b} bytes).")
            else:
                warnings.append(f"Optional rule file not found: {rule_rel}")

        for md_rel in ("README.md", "CONTRIBUTING.md", "CHANGELOG.md"):
            p = repo_root / md_rel
            if p.is_file():
                stats["links_checked"] += check_links(p, errors)
        docs_dir = repo_root / "docs"
        if docs_dir.is_dir():
            for md_file in sorted(docs_dir.rglob("*.md")):
                stats["links_checked"] += check_links(md_file, errors)

        for json_rel in ("plugin.json", ".agents/skills.json", "evals/scenarios.json"):
            jp = repo_root / json_rel
            if jp.is_file():
                try:
                    json.loads(jp.read_text(encoding="utf-8"))
                    stats["json_checked"] += 1
                except json.JSONDecodeError as exc:
                    errors.append(f"Invalid JSON in {jp}: {exc}")
            else:
                warnings.append(f"Expected JSON file not found: {json_rel}")

        wf_dir = repo_root / ".github" / "workflows"
        if wf_dir.is_dir():
            for yml in sorted(list(wf_dir.glob("*.yml")) + list(wf_dir.glob("*.yaml"))):
                validate_workflow_yaml(yml, errors)
                stats["yaml_checked"] += 1

    return {"ok": len(errors) == 0, "errors": errors, "warnings": warnings, "stats": stats}


def main() -> int:
    configure_utf8()
    parser = argparse.ArgumentParser(description="Validate Agent Skill, Antigravity limits, links, JSON, and CI YAML.")
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[3], help="Repository root path.")
    parser.add_argument("--skill", type=Path, default=None, help="Validate only a specific skill directory.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as failures.")
    args = parser.parse_args()

    result = validate_repo(args.repo.resolve(), args.skill)
    failed = (not result["ok"]) or (args.strict and len(result["warnings"]) > 0)

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        status = "PASS" if not failed else "FAIL"
        print(f"validate_skill: {status} (errors={len(result['errors'])}, warnings={len(result['warnings'])})")
        sk = result["stats"].get("skill", {})
        if "skill_md_bytes" in sk:
            print(
                f"  SKILL.md: {sk['skill_md_bytes']} bytes / {MAX_SKILL_BYTES}, "
                f"{sk['skill_body_lines']} body lines / {MAX_SKILL_LINES}, "
                f"description {sk['description_chars']} chars / {MAX_DESC_LEN}"
            )
        print(
            f"  Checked: {result['stats']['links_checked']} relative links, "
            f"{result['stats']['json_checked']} JSON files, {result['stats']['yaml_checked']} CI workflows"
        )
        for w in result["warnings"]:
            print(f"  WARN: {w}")
        for e in result["errors"]:
            print(f"  ERROR: {e}")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
