#!/usr/bin/env python3
"""Safe cross-platform installer/uninstaller for Universal Engineering Intelligence.

Supports workspace, global (~/.gemini/config/skills), agents-global (~/.agents/skills),
and plugin scopes with dry-run, overwrite protection, and safe uninstall checks.
Uses Python 3.10+ standard library only.
"""

from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path

SKILL_NAME = "engineering-intelligence"
PLUGIN_NAME = "universal-engineering-intelligence"


def configure_utf8() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass


def repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def resolve_destination(scope: str, target: Path | None) -> Path:
    home = Path.home()
    if scope == "workspace":
        base = target.resolve() if target else Path.cwd().resolve()
        return base / ".agents" / "skills" / SKILL_NAME
    if scope == "global":
        base = (target.resolve() / ".gemini" / "config" / "skills") if target else (home / ".gemini" / "config" / "skills")
        return base / SKILL_NAME
    if scope == "agents-global":
        base = (target.resolve() / ".agents" / "skills") if target else (home / ".agents" / "skills")
        return base / SKILL_NAME
    if scope == "plugin":
        base = (target.resolve() / ".agents" / "plugins") if target else (home / ".gemini" / "config" / "plugins")
        return base / PLUGIN_NAME
    raise ValueError(f"Unsupported scope: {scope}")


def copy_tree_clean(src: Path, dst: Path) -> None:
    ignore = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store", "Thumbs.db")
    shutil.copytree(src, dst, ignore=ignore)


def remove_path(dest: Path) -> None:
    if dest.is_symlink():
        dest.unlink()
    elif dest.is_dir():
        shutil.rmtree(dest)
    elif dest.exists():
        dest.unlink()


def is_safe_uninstall_target(dest: Path, scope: str) -> bool:
    expected_name = PLUGIN_NAME if scope == "plugin" else SKILL_NAME
    if dest.name != expected_name:
        return False
    if dest.is_symlink():
        return True
    if scope == "plugin":
        return (dest / "plugin.json").is_file() and (dest / "skills" / SKILL_NAME / "SKILL.md").is_file()
    return (dest / "SKILL.md").is_file()


def main() -> int:
    configure_utf8()
    parser = argparse.ArgumentParser(description="Install or uninstall Universal Engineering Intelligence.")
    parser.add_argument("--scope", choices=("workspace", "global", "agents-global", "plugin"), required=True)
    parser.add_argument("--target", type=Path, default=None, help="Target workspace root (or override base dir for tests).")
    parser.add_argument("--mode", choices=("copy", "symlink"), default="copy", help="Install mode (default: copy).")
    parser.add_argument("--force", action="store_true", help="Overwrite an existing installation.")
    parser.add_argument("--dry-run", action="store_true", help="Print planned actions without modifying the filesystem.")
    parser.add_argument("--uninstall", action="store_true", help="Remove an existing installation safely.")
    args = parser.parse_args()

    root = repo_root()
    skill_src = root / "skills" / SKILL_NAME
    dest = resolve_destination(args.scope, args.target)

    if args.uninstall:
        if not dest.exists() and not dest.is_symlink():
            print(f"Nothing to uninstall at: {dest}")
            return 0
        if not is_safe_uninstall_target(dest, args.scope):
            print(f"ERROR: Refusing to remove unrecognized directory: {dest}", file=sys.stderr)
            return 1
        if args.dry_run:
            print(f"[DRY-RUN] Would remove: {dest}")
            return 0
        remove_path(dest)
        print(f"Uninstalled: {dest}")
        return 0

    if not skill_src.is_dir() or not (skill_src / "SKILL.md").is_file():
        print(f"ERROR: Source skill missing at {skill_src}", file=sys.stderr)
        return 1

    if (dest.exists() or dest.is_symlink()) and not args.force:
        print(f"ERROR: Destination already exists: {dest} (re-run with --force to replace)", file=sys.stderr)
        return 1

    if args.dry_run:
        print(f"[DRY-RUN] Scope={args.scope} Mode={args.mode} Dest={dest}")
        if dest.exists() or dest.is_symlink():
            print(f"[DRY-RUN] Would replace existing directory (force=True)")
        return 0

    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() or dest.is_symlink():
        remove_path(dest)

    if args.scope == "plugin":
        if args.mode == "symlink":
            os.symlink(root, dest, target_is_directory=True)
        else:
            dest.mkdir(parents=True, exist_ok=True)
            shutil.copy2(root / "plugin.json", dest / "plugin.json")
            copy_tree_clean(root / "rules", dest / "rules")
            (dest / "skills").mkdir(parents=True, exist_ok=True)
            copy_tree_clean(skill_src, dest / "skills" / SKILL_NAME)
    else:
        if args.mode == "symlink":
            os.symlink(skill_src, dest, target_is_directory=True)
        else:
            copy_tree_clean(skill_src, dest)

    print(f"Installed ({args.scope}, {args.mode}): {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
