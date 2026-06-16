# Rule 02: Batch Operations

> **Savings: ~60%** | The highest-impact single rule.

## The Pattern

```
WRONG (sequential):
  Write file_01 → wait → success
  Write file_02 → wait → success
  ...
  Write file_10 → wait → success
  Total: 10 rounds, ~30 seconds latency

RIGHT (parallel):
  Write file_01 + file_02 + ... + file_10 → all at once
  ls verify → done
  Total: 2 rounds, ~6 seconds latency
```

## When to Use

| Task Type | Batch Strategy |
|-----------|---------------|
| N HTML templates | Parallel Read all → pattern → parallel Write all |
| N config files | Batch all edits → 1 Edit call per unique file |
| N video prompts | Write all to design doc → 1 Write call |
| N image prompts | 1 design doc → all prompts inside |

## HTML Template Batch Pattern

```
Step 0: Establish reusable design pattern (once, not per file)
Step 1: Parallel Read all source files (skip cached)
Step 2: Apply pattern → parallel Write all outputs
Step 3: 1 ls + 1 grep sample → verify
```

## When NOT to Batch

- Files that depend on previous file's content
- Single trivial fix (typo in one file)
- User explicitly wants step-by-step review

## Cost Model

| N files | Sequential (rounds) | Parallel (rounds) | Savings |
|---------|---------------------|-------------------|---------|
| 5 | 7-8 | 2-3 | ~65% |
| 10 | 12-15 | 2-3 | ~80% |
| 20 | 22-30 | 2-3 | ~90% |
