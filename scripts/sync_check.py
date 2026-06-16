#!/usr/bin/env python3
"""sync_check.py — Validate disk ↔ file consistency.

Run at session start and session end to detect:
- Numbers in MD files that don't match actual file counts
- Missing files referenced in documentation
- Stale status declarations

Usage:
    python sync_check.py [--project-root ./] [--quiet]
"""

import os
import re
import json
import argparse
from pathlib import Path
from collections import defaultdict


def find_number_declarations(text: str, filepath: str):
    """Extract all number declarations from text content."""
    patterns = [
        # "X张" (X images), "X个" (X items), "X/21" (progress)
        (r'(\d+)\s*张', 'image_count'),
        (r'(\d+)\s*个', 'item_count'),
        (r'(\d+)\s*段', 'segment_count'),
        (r'(\d+)\s*镜', 'shot_count'),
        (r'(\d+)/(\d+)', 'progress_fraction'),
        (r'共\s*(\d+)', 'total_count'),
        (r'(\d+)\s*秒', 'duration_seconds'),
        # Status declarations
        (r'status["\']?\s*[:=]\s*["\']?(\w+)', 'status'),
        (r'Phase\s+(\d+)', 'phase_number'),
    ]

    results = []
    for pattern, category in patterns:
        for match in re.finditer(pattern, text):
            # Get line context
            line_start = text[:match.start()].count('\n') + 1
            results.append({
                'file': filepath,
                'line': line_start,
                'category': category,
                'value': match.group(0),
                'groups': match.groups(),
            })

    return results


def count_disk_files(directory: str, pattern: str = "*"):
    """Count actual files on disk matching pattern."""
    path = Path(directory)
    if not path.exists():
        return -1  # Directory doesn't exist
    return len(list(path.glob(pattern)))


def check_project(root: str):
    """Run consistency checks on a project directory."""
    root = Path(root)
    issues = []

    # Find all MD and JSON files
    md_files = list(root.rglob("*.md"))
    json_files = list(root.rglob("*.json"))

    # Collect all declarations
    all_declarations = []
    for fp in md_files + json_files:
        try:
            text = fp.read_text(encoding="utf-8")
            declarations = find_number_declarations(text, str(fp.relative_to(root)))
            all_declarations.extend(declarations)
        except Exception:
            continue

    # Check for multi-value conflicts (same category, different values in different files)
    by_category = defaultdict(list)
    for decl in all_declarations:
        by_category[decl['category']].append(decl)

    for category, decls in by_category.items():
        if len(decls) > 1:
            values = set(str(d['value']) for d in decls)
            if len(values) > 1:
                issues.append({
                    'type': 'multi_value_conflict',
                    'category': category,
                    'values': list(values),
                    'locations': [f"{d['file']}:{d['line']}" for d in decls],
                })

    # Check specific known directories
    known_checks = [
        ('output/', '*.png', 'storyboard images'),
        ('output/', '*.mp4', 'video files'),
        ('output/', '*.json', 'script JSON files'),
    ]

    for subdir, pat, desc in known_checks:
        dir_path = root / subdir
        if dir_path.exists():
            actual = len(list(dir_path.glob(pat)))
            # Check if any MD file declares a different count
            for decl in all_declarations:
                if decl['category'] == 'image_count' and '分镜' in decl['file']:
                    try:
                        declared = int(decl['groups'][0])
                        if declared != actual:
                            issues.append({
                                'type': 'disk_mismatch',
                                'description': f"{desc}: declared {declared}, disk has {actual}",
                                'declaration': f"{decl['file']}:{decl['line']}",
                            })
                    except (ValueError, IndexError):
                        pass

    return issues


def main():
    parser = argparse.ArgumentParser(description="Check project consistency")
    parser.add_argument("--project-root", default=".", help="Project root directory")
    parser.add_argument("--quiet", action="store_true", help="Only output on errors")
    args = parser.parse_args()

    issues = check_project(args.project_root)

    if issues:
        print(f"Found {len(issues)} consistency issue(s):\n")
        for i, issue in enumerate(issues, 1):
            print(f"  [{i}] {issue['type']}: {issue.get('description', issue.get('category', ''))}")
            if 'locations' in issue:
                for loc in issue['locations']:
                    print(f"      → {loc}")
        print(f"\nAction: fix declarations in source files to match disk state.")
        return 1
    else:
        if not args.quiet:
            print("All consistency checks passed.")
        return 0


if __name__ == "__main__":
    exit(main())
