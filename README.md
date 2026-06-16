# Claude Code Toolkit

> Battle-tested rules & tools to 10x your Claude Code efficiency. Save 50%+ tokens, eliminate repetitive debugging, and ship faster.

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Stars](https://img.shields.io/github/stars/qingfengyu153781-star/claude-code-toolkit?style=social)](https://github.com/qingfengyu153781-star/claude-code-toolkit)

## Why this exists

After 200+ hours of Claude Code sessions building AI video pipelines, training ML models, and generating hundreds of images — we discovered **repeating patterns of token waste**. Each wasted round-trip costs seconds of latency and dollars of API cost. Multiply by dozens of sessions, and it's hundreds of dollars down the drain.

This toolkit is the **distilled rulebook** from those sessions. Every rule was written **after making the mistake at least once**. Nothing here is theoretical.

**Measured impact (from real sessions):**
- Token savings: **50-60%** reduction in redundant tool calls
- Round-trip reduction: **3-8x** fewer iterations for common tasks
- Batch operations: **1 round instead of N** for multi-file edits
- ML training startups: **8 failures → 1 success** (eliminated the debug loop)

## Quick Install

```bash
# One command: download and integrate into your Claude Code setup
curl -fsSL https://raw.githubusercontent.com/qingfengyu153781-star/claude-code-toolkit/main/scripts/install.sh | bash
```

Or manually:

```bash
git clone https://github.com/qingfengyu153781-star/claude-code-toolkit.git
cd claude-code-toolkit
python scripts/install.py
```

The installer appends the toolkit rules to your `CLAUDE.md`. That's it.

## What's inside

| Module | Problem it solves | Token savings |
|--------|------------------|---------------|
| [Token Efficiency](rules/01-token-efficiency.md) | Redundant reads, verbose responses, wasted context | **~40%** |
| [Batch Operations](rules/02-batch-operations.md) | Editing files one-at-a-time instead of all-at-once | **~60%** |
| [Session Management](rules/03-session-management.md) | Lost context on resume, re-reading cached files | **~30%** |
| [Prompt Checklist](rules/04-prompt-checklist.md) | Incomplete prompts causing regeneration loops | **~50%** |
| [ML Training](rules/05-ml-training.md) | Sequential debug-fix-restart loops (8 attempts → 1) | **~85%** |
| [Environment Setup](rules/06-environment-setup.md) | Blind trial-and-error on dependency issues | **~70%** |

## How it works

### The Problem

Most Claude Code users waste tokens on:

1. **Reading files one at a time** instead of parallel reads
2. **Writing files one at a time** instead of parallel writes
3. **Not checking what's cached** before re-reading
4. **Fixing bugs one at a time** instead of collecting all errors first
5. **Generating incomplete prompts** that need 3+ iterations
6. **Losing session context** and re-doing work on resume

### The Solution

A set of **agent-executable rules** that live in your `CLAUDE.md`. The agent reads them at session start and automatically follows the efficiency patterns.

**Key insight:** Claude doesn't need "prompt engineering" — it needs **operational rules** that tell it *how to execute efficiently*, not *what to do*.

### Architecture

```
Your CLAUDE.md
    └── @import claude-code-toolkit/claude.md   ← 1-line integration
        ├── rules/01-token-efficiency.md        ← Auto-loaded
        ├── rules/02-batch-operations.md        ← Auto-loaded
        ├── ...                                  ← Auto-loaded
        └── scripts/sync_check.py               ← Optional: validate state
```

## Who is this for

- **AI developers** using Claude Code daily
- **Teams** wanting consistent agent behavior
- **Anyone** tired of watching Claude make the same inefficiency mistakes
- **Beginners** who want to skip the "learning by wasting tokens" phase

## Real-world results

> "Went from 8 failed training launches to 1 successful run. Saved about 2 hours of GPU idle time and $15 in API costs." — ML training session, June 2026

> "Batch-writing 10 HTML templates in 1 round instead of 10 rounds. Reduced a 40-minute task to 3 minutes." — Resume template generation, June 2026

> "Prompt checklist eliminated the 'missing negative prompt' and 'missing reference image path' errors entirely. Zero regeneration loops." — AI video production, June 2026

## Repository structure

```
claude-code-toolkit/
├── README.md                  ← You are here
├── README_zh.md               ← 中文版
├── claude.md                  ← Main rule file (import this)
├── LICENSE                    ← MIT
├── rules/                     ← Individual rule modules
│   ├── 01-token-efficiency.md
│   ├── 02-batch-operations.md
│   ├── 03-session-management.md
│   ├── 04-prompt-checklist.md
│   ├── 05-ml-training.md
│   └── 06-environment-setup.md
├── scripts/                   ← Automation scripts
│   ├── install.sh             ← One-command installer
│   └── install.py             ← Cross-platform installer
└── docs/                      ← Full documentation
    ├── quick-start.md
    ├── operation-manual.md
    ├── operation-manual_zh.md
    └── examples.md
```

## Quick Start

See [docs/quick-start.md](docs/quick-start.md) for a 2-minute setup guide.

See [docs/operation-manual_zh.md](docs/operation-manual_zh.md) for the full Chinese operation manual.

## Contributing

Found a new token-wasting pattern? Submit a PR! This is a living document — every rule was born from a real mistake.

1. Fork the repo
2. Add your rule to `rules/` following the template
3. Include a real example of the mistake (anonymized)
4. Submit PR with "before/after" token comparison

## License

MIT — use it, modify it, ship it. Just keep the license notice.

## Star History

If this saves you tokens, consider [starring the repo](https://github.com/qingfengyu153781-star/claude-code-toolkit). It helps others find it.

---

*Built from 200+ hours of Claude Code sessions. Every rule has a scar.*
