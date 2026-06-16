# Rule 01: Token Efficiency

> **Savings: ~40%** | The foundation. Apply to ALL sessions.

## Core Principle

Every token spent should produce value. If Claude is repeating itself, re-reading files, or making unnecessary round-trips — those are pure waste.

## The 6 Waste Patterns

### Pattern 1: Incremental Architecture Upgrades
**Detection:** Same design direction revised 3+ times
**Fix:** When first questioned about approach → go straight to final form. Don't evolve incrementally.

### Pattern 2: Editing Mindset Invading Generation
**Detection:** "This transition uses hard cut so I'll use I2V"
**Fix:** Generation workflows are separate from editing. Don't mix the domains.

### Pattern 3: Cost Blindness
**Detection:** Hesitating whether to generate more images for safety
**Fix:** Images cost ~3 tokens. Videos cost ~99 tokens. Bridge frames are cheap insurance — always worth it.

### Pattern 4: Uncopyable Prompts
**Detection:** Prompt output contains markdown formatting, code blocks, extra decorations
**Fix:** Plain text only. One-click Ctrl+C. No extra formatting.

### Pattern 5: Fragmented Metadata Updates
**Detection:** Same JSON/config file edited >3 times in 10 rounds
**Fix:** First check all fields → list all changes → batch in one edit.

### Pattern 6: Redundant File Reads
**Detection:** Re-reading files already in system-reminder cache
**Fix:** Session start → scan system-reminder for cached reads → skip redundant reads.

## Auto-Audit Trigger

Every 10 rounds, auto-execute:
1. Count token spend by category
2. List TOP 3 waste sources
3. Update rules (if new pattern discovered)
4. Reset counter

## Measured Impact

| Session | Before | After | Savings |
|---------|--------|-------|---------|
| Resume templates (10 files) | ~12 reads, ~11 writes, ~5 rounds | ~5 reads, ~10 writes, ~3 rounds | ~58% |
| ML training launch | 8 sequential restarts | 1 restart | ~87% |
| Video prompt generation | 3-5 iterations per prompt | 1-2 iterations | ~50% |
