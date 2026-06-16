# Quick Start (2 minutes)

## Step 1: Install

```bash
git clone https://github.com/qingfengyu153781-star/claude-code-toolkit.git
cd claude-code-toolkit
python scripts/install.py --all
```

## Step 2: Verify

```bash
grep "claude-code-toolkit" ~/.claude/CLAUDE.md
```

You should see: `<!-- <<< claude-code-toolkit START >>> -->`

## Step 3: Use

Start a new Claude Code session. The rules auto-load.

That's it. No config files, no API keys, no dependencies.

## What changes?

Your Claude Code agent will now:

- **Read files in parallel** instead of one at a time
- **Write files in parallel** instead of one at a time
- **Check cache** before re-reading files
- **Collect all errors** before restarting failed operations
- **Include all 6 elements** in image/video prompts
- **Verify API signatures** before calling third-party libraries

## Optional: sync_check.py

```bash
# Run at session start/end to validate consistency
python sync_check.py --project-root ./
```

## Update

```bash
cd claude-code-toolkit
git pull origin main
python scripts/install.py --all
```

## Uninstall

Edit `~/.claude/CLAUDE.md` and delete everything between:
- `<!-- <<< claude-code-toolkit START >>> -->`
- `<!-- <<< claude-code-toolkit END >>> -->`
