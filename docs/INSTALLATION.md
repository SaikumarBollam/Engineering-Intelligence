# Installation Guide

**Universal Engineering Intelligence** follows the Open Agent Skills specification and native Google Antigravity discovery paths. Choose **one** scope below—do not install duplicate copies in overlapping locations.

> **Python command note:** On Windows PowerShell use `py` (Python 3.10+); on macOS/Linux use `python3`. All scripts use the Python standard library only.

## 1. Option A — Use This Repo Directly (Workspace Discovery)

The repository already registers `skills/` via [`.agents/skills.json`](../.agents/skills.json) and exposes [`plugin.json`](../plugin.json) + [`AGENTS.md`](../AGENTS.md). Simply open this directory in Google Antigravity; `engineering-intelligence` is discovered automatically.

## 2. Option B — Install Into Another Project Workspace

Installs to `<project>/.agents/skills/engineering-intelligence/` so your team can version-control the skill with the project.

```bash
# Preview first (no changes made)
python3 skills/engineering-intelligence/scripts/install.py --scope workspace --target /path/to/your-project --dry-run

# Copy install (default, safest across Windows/CI)
python3 skills/engineering-intelligence/scripts/install.py --scope workspace --target /path/to/your-project
```

Windows PowerShell example:

```powershell
py skills/engineering-intelligence/scripts/install.py --scope workspace --target "C:\path\to\your-project" --dry-run
py skills/engineering-intelligence/scripts/install.py --scope workspace --target "C:\path\to\your-project"
```

*(Optional symlink mode for local live-editing: add `--mode symlink`.)*

## 3. Option C — Install Globally for Antigravity (App & IDE)

Installs to `~/.gemini/config/skills/engineering-intelligence/` (Windows: `%USERPROFILE%\.gemini\config\skills\engineering-intelligence\`).

```bash
python3 skills/engineering-intelligence/scripts/install.py --scope global --dry-run
python3 skills/engineering-intelligence/scripts/install.py --scope global
```

## 4. Option D — Cross-Tool Global Path (Open Agent Skills Hosts)

Installs to `~/.agents/skills/engineering-intelligence/`, scanned globally by Antigravity (lower priority than `~/.gemini/config/skills/`) and other Open Agent Skills compatible coding agents.

```bash
python3 skills/engineering-intelligence/scripts/install.py --scope agents-global
```

For Antigravity CLI-specific installs, you can manually copy `skills/engineering-intelligence/` to `~/.gemini/antigravity-cli/skills/engineering-intelligence/`.

## 5. Option E — Install as a Native Antigravity Plugin

Bundles `plugin.json`, `skills/engineering-intelligence/`, and `rules/AGENTS.md` into `~/.gemini/config/plugins/universal-engineering-intelligence/` (or pass `--target <project>` to install into `<project>/.agents/plugins/universal-engineering-intelligence/`).

```bash
python3 skills/engineering-intelligence/scripts/install.py --scope plugin --dry-run
python3 skills/engineering-intelligence/scripts/install.py --scope plugin
```

## 6. Updating & Uninstalling

- **Update** an existing install: re-run with `--force` after pulling updates.
- **Uninstall** safely (verifies the target is an `engineering-intelligence` or `universal-engineering-intelligence` directory before removal):

```bash
python3 skills/engineering-intelligence/scripts/install.py --scope global --uninstall --dry-run
python3 skills/engineering-intelligence/scripts/install.py --scope global --uninstall
```

## 7. Verify the Installation

Run the strict validator on the installed skill directory (adjust path as needed):

```bash
python3 skills/engineering-intelligence/scripts/validate_skill.py --skill ~/.gemini/config/skills/engineering-intelligence --strict
```

In Antigravity, start a new conversation and test activation with a prompt such as:
- *"Research and compare two technologies for event-driven messaging with verified sources."*
- *"Debug this failing test and identify the root cause with a regression test."*
