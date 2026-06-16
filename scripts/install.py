#!/usr/bin/env python3
"""Claude Code Toolkit — One-Command Installer

Integrates the toolkit rules into your existing CLAUDE.md.
Supports: global (~/.claude/CLAUDE.md), project (./CLAUDE.md), or both.

Usage:
    python install.py              # Interactive mode
    python install.py --global     # Install to global CLAUDE.md only
    python install.py --project    # Install to current project only
    python install.py --all        # Install to both
"""

import os
import sys
import shutil
from pathlib import Path

TOOLKIT_DIR = Path(__file__).resolve().parent.parent
RULES_DIR = TOOLKIT_DIR / "rules"
CORE_FILE = TOOLKIT_DIR / "claude.md"

GLOBAL_CLAUDE_MD = Path.home() / ".claude" / "CLAUDE.md"
PROJECT_CLAUDE_MD = Path.cwd() / "CLAUDE.md"

MARKER_START = "<!-- <<< claude-code-toolkit START >>> -->"
MARKER_END = "<!-- <<< claude-code-toolkit END >>> -->"

HEADER = """
## Claude Code Toolkit — Efficiency Rules

> Auto-installed by [claude-code-toolkit](https://github.com/qingfengyu153781-star/claude-code-toolkit).
> These rules reduce token waste by 50%+. Edit freely; re-run install.py to update.

"""


def get_rules_content():
    """Read all rule files and return combined content."""
    content = HEADER

    # Core rules first
    if CORE_FILE.exists():
        content += f"\n<!-- source: claude.md -->\n"
        content += CORE_FILE.read_text(encoding="utf-8")
        content += "\n"

    # Individual rule modules
    if RULES_DIR.exists():
        for rule_file in sorted(RULES_DIR.glob("*.md")):
            content += f"\n<!-- source: rules/{rule_file.name} -->\n"
            content += rule_file.read_text(encoding="utf-8")
            content += "\n"

    return content


def install_to(claude_md_path: Path):
    """Install toolkit rules into a specific CLAUDE.md file."""
    if not claude_md_path.exists():
        print(f"  Creating new: {claude_md_path}")
        claude_md_path.parent.mkdir(parents=True, exist_ok=True)
        claude_md_path.write_text("", encoding="utf-8")

    current = claude_md_path.read_text(encoding="utf-8")

    # Remove existing toolkit block if present
    if MARKER_START in current and MARKER_END in current:
        before = current.split(MARKER_START)[0]
        after = current.split(MARKER_END)[1] if MARKER_END in current else ""
        current = before.rstrip() + "\n" + after.lstrip()
        print(f"  Removed existing toolkit block")

    # Append new toolkit block
    rules = get_rules_content()
    new_content = current.rstrip()
    new_content += f"\n\n{MARKER_START}\n"
    new_content += rules
    new_content += f"\n{MARKER_END}\n"

    claude_md_path.write_text(new_content, encoding="utf-8")
    print(f"  Installed to: {claude_md_path}")


def install_sync_check(target_dir: Path):
    """Copy sync_check.py to project directory."""
    src = TOOLKIT_DIR / "scripts" / "sync_check.py"
    if src.exists():
        dst = target_dir / "sync_check.py"
        shutil.copy2(src, dst)
        print(f"  sync_check.py → {dst}")


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Install Claude Code Toolkit")
    parser.add_argument("--global", dest="global_install", action="store_true",
                        help="Install to global CLAUDE.md only")
    parser.add_argument("--project", action="store_true",
                        help="Install to current project only")
    parser.add_argument("--all", action="store_true",
                        help="Install to both global and project")
    args = parser.parse_args()

    if not any([args.global_install, args.project, args.__dict__.get('all', False)]):
        # Interactive mode
        print("Claude Code Toolkit Installer\n")
        print("Where do you want to install?")
        print("  [1] Global only  (~/.claude/CLAUDE.md)")
        print("  [2] This project  (./CLAUDE.md)")
        print("  [3] Both")
        print("  [q] Quit")
        choice = input("\nChoice (1/2/3/q): ").strip()

        if choice == "q":
            print("Cancelled.")
            sys.exit(0)
        elif choice == "1":
            args.global_install = True
        elif choice == "2":
            args.project = True
        elif choice == "3":
            args.global_install = True
            args.project = True
        else:
            print("Invalid choice. Defaulting to global only.")
            args.global_install = True

    print()

    if args.global_install:
        print(f"[Global] {GLOBAL_CLAUDE_MD}")
        install_to(GLOBAL_CLAUDE_MD)

    if args.project:
        print(f"[Project] {PROJECT_CLAUDE_MD}")
        install_to(PROJECT_CLAUDE_MD)
        install_sync_check(Path.cwd())

    print("\nDone. Toolkit installed. Rules will activate on next Claude Code session.")
    print(f"To update: re-run this script.")
    print(f"To remove: delete the block between {MARKER_START} and {MARKER_END}")


if __name__ == "__main__":
    main()
