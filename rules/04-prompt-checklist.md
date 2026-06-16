# Rule 04: Prompt Checklist (6 Elements)

> **Savings: ~50%** | Eliminates "missing piece" regeneration loops.

## The Problem

Image/video prompts are missing crucial elements → user can't use them directly → must ask "what about X?" → regeneration → wasted rounds.

## The 6-Element Self-Check

Before outputting ANY image/video prompt, verify ALL 6:

| # | Element | Self-Check Question |
|---|---------|-------------------|
| 1 | Positive prompt | Can the user copy-paste this directly? |
| 2 | Negative prompt | Are position/color/composition constraints included? |
| 3 | Reference images | Are paths absolute and verified with `ls`? |
| 4 | Expected output | Can the user judge results without seeing the image? |
| 5 | Model settings | Does the user know which tool and settings to use? |
| 6 | Save filename | Does the user know what to name the output file? |

## Output Template

```
**Title — Description**

**Positive prompt:** ```...```
**Negative prompt:** ```...```
**Reference images:**
  - `D:\absolute\path\file.png` → purpose
**Expected output:**
  [ASCII composition + light source + key elements + forbidden elements]
**Model settings:** [tool] / [aspect ratio] / [quality]
**Save as:** `filename.png`
```

## Mandatory Tail Line

Every prompt block MUST end with:
```
①✓ ②✓ ③✓ ④✓ ⑤✓ ⑥✓
```

This is a physical barrier against skipping the checklist.

## Common Failures (and fixes)

| Failure | Root Cause | Fix |
|---------|-----------|-----|
| "What reference image?" | Path not verified with `ls` | Always `ls` before writing path |
| "Which tool do I use?" | Model settings omitted | Always state tool/ratio/quality |
| "What should it look like?" | No ASCII composition | Draw rough layout + light direction |
| Regeneration loop (3+) | Missing negative prompt constraints | Lock down position/color/composition |
