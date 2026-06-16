# Rule 03: Session Management

> **Savings: ~30%** | Eliminates "start over" on session resume.

## Core Rules

### 1. Disk is the ONLY source of truth

Never report project status from memory. Never trust conversation summaries. Always read the source files first.

### 2. Resume Protocol (executed in order)

```
1. Scan system-reminder blocks for cached file contents
2. Read project metadata JSON
3. Read current script / config files
4. Cross-reference all numbers/states
5. Only THEN speak about "where we are"
```

### 3. Cross-File Consistency

When updating a number/status/path:
- Update it in metadata JSON
- Update it in project CLAUDE.md
- Update it in README.md (if applicable)
- All three MUST match

### 4. Single-Source Declaration

Every number/status appears in only ONE authoritative location. Other files reference it, don't duplicate.

### 5. Pre-Exit Validation

Before ending session:
```bash
python sync_check.py  # Validates disk ↔ file consistency
```

### 6. Anti-Patterns (zero tolerance)

| Pattern | Detection |
|---------|-----------|
| Same number appears in 3 files with 3 different values | sync_check multi-value detection |
| Spoken update not written to disk | sync_check disk comparison |
| Updated one file but not dependent files | sync_check cross-file comparison |
| Reported number from memory | Mandatory `ls` before status report |

## The sync_check.py Pattern

A lightweight script that:
1. Scans all MD/JSON for numeric declarations
2. Compares against actual disk file counts
3. Flags ANY inconsistency
4. Run at session start AND session end
