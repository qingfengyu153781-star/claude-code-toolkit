#!/bin/bash
# Claude Code Toolkit — One-Command Shell Installer
# Usage: curl -fsSL <raw-url> | bash

set -e

REPO="https://github.com/qingfengyu153781-star/claude-code-toolkit.git"
TMP_DIR=$(mktemp -d)

echo "Claude Code Toolkit Installer"
echo "============================"
echo ""

# Clone
echo "[1/3] Downloading toolkit..."
git clone --depth 1 "$REPO" "$TMP_DIR" 2>/dev/null

# Install
echo "[2/3] Installing rules..."
cd "$TMP_DIR"
python3 scripts/install.py --all 2>/dev/null || python scripts/install.py --all

# Cleanup
echo "[3/3] Cleaning up..."
rm -rf "$TMP_DIR"

echo ""
echo "Done! Toolkit rules installed to:"
echo "  Global: ~/.claude/CLAUDE.md"
echo "  Project: ./CLAUDE.md (if in a project directory)"
echo ""
echo "Rules will activate on your next Claude Code session."
echo "To verify: grep 'claude-code-toolkit' ~/.claude/CLAUDE.md"
