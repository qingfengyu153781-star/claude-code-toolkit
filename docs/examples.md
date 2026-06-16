# Examples — Real Cases

Each rule was born from a real mistake. Here are the stories.

## Example 1: Batch Operations Saved 80% Rounds

**Task:** Rewrite 10 HTML resume templates — remove "project experience" section, add flexible slot areas.

**Without toolkit:** Read template 01 → design change → write 01 → wait → read 02 → similar change → write 02 → ... → 10 files = 10 rounds.

**With toolkit:** Parallel read all 10 → establish design pattern once ("dashed border + italic hint + slot-bg") → parallel write all 10 → 1 ls verify.

**Result:** 12 rounds → 3 rounds. 75% reduction.

---

## Example 2: ML Training — 8 Failures → 1 Success

**Task:** Launch LoRA fine-tuning on 8GB VRAM GPU.

**Without toolkit:**
1. HF symlink WinError 1314 → fix → restart
2. CLIPTextModel not found (transformers 5.x) → fix → restart
3. InterpolationMode import error → fix → restart
4. encode_prompt returns 4 values, unpacked 2 → fix → restart
5. UNet eating VRAM, cache took 188s/image → fix → restart
6. LoRAAttnProcessor2_0 API changed → fix → restart
7. to_out not supported by PEFT → fix → restart
8. Float/BFloat16 dtype mismatch → fix → restart

Each restart = 5-10 min. Total: ~2 hours, ~$8 in API tokens.

**With toolkit:**
1. Read full traceback → list all 8 errors
2. Fix all 8 in one pass
3. One restart → success

**Result:** 8 restarts → 1 restart. ~87% reduction.

---

## Example 3: Prompt Checklist Eliminated Regeneration

**Task:** Generate 10 character design images for an anime IP.

**Without toolkit:** 
- "Where's the negative prompt?" → regenerate
- "Which reference image?" → regenerate  
- "What settings should I use?" → regenerate
- Average: 3-5 iterations per image

**With toolkit:**
- All 6 elements present before output
- User copies, pastes, generates, done
- Average: 1-2 iterations per image

**Result:** ~50% reduction in prompt iterations.

---

## Example 4: Resume Protocol Prevented Wrong Status Report

**Scenario:** Session resume after generating images overnight.

**Without toolkit:**
Agent: "You have 15 Q-version images generated."
User: "Actually I generated 7 more last night, so 22."
Agent: "Let me re-read everything..." (wastes 3 rounds catching up)

**With toolkit:**
Agent: (reads system-reminder cache → reads metadata JSON → `ls` output directory)
Agent: "I see 23 Q-version images on disk. Your metadata says 15. Which is correct?"
User: "23 is correct, update the metadata."
Agent: (updates JSON + CLAUDE.md + README.md in one batch)

**Result:** 0 wasted rounds on status misalignment.

---

## Example 5: Environment Setup — 2-Round Give-Up

**Task:** Install community CGQA package for AI video generation.

**Without toolkit:**
- Download 7z file → extract → python.exe missing → try copying from system → DLL error → try different CUDA → segfault → ... (10+ rounds, ultimately abandoned)

**With toolkit:**
- Round 1: Diagnose (missing python.exe in package, CUDA 11 too old for RTX 5060)
- Round 2: Extract model checkpoint only, pip install with system Python 3.12
- Done. Package deleted (saved 12GB).

**Result:** 10+ rounds → 2 rounds. Saved disk space too.
