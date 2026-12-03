# A/B Test Execution Tracking

**Start Date:** 2026-12-04  
**Status:** Phase 1 - Preparation Complete, Phase 2 - Execution Starting

## Baseline Measurement (Group B - Without Self-Check)

Data from last 5 merged MRs in api-test-core (before self-check tool):

| MR# | Developer | Date | Files | Lines +/- | BLOCKER | WARNING | SUGGESTION | Rule IDs Violated |
|-----|-----------|------|-------|-----------|---------|---------|------------|-------------------|
| #114 | Samuel | 12/3 | 2 | +261/-33 | 2 | 1 | 3 | R10, R15 |
| #113 | Samuel | 12/3 | 3 | +21/-13 | 1 | 1 | 2 | R17 |
| #111 | Samuel | 12/3 | 3 | +43/-4 | 0 | 0 | 0 | - |
| #110 | Samuel | 12/3 | 3 | +4/-4 | 0 | 0 | 0 | - |
| #109 | Samuel | 12/3 | 6 | +435/-167 | 0 | 2 | 2 | R7, R10 |

**Baseline Summary:**
- Total: 3 BLOCKER, 4 WARNING, 7 SUGGESTION
- Average per MR: 0.6 BLOCKER, 0.8 WARNING, 1.4 SUGGESTION
- Most common violations: R10 (hardcoded credentials), R15 (magic numbers), R17 (assertion quality)

## Group A: With Self-Check (Target: 5 MRs)

**Instructions for Developers:**
1. Before creating MR, run: `python3 scripts/review.py --self <changed-files>`
2. Fix all BLOCKER findings
3. Review WARNING findings and fix where reasonable
4. Create MR only after self-check passes (exit code 0)
5. Record pre-fix and post-fix counts in this document

### MR Tracking

| MR# | Developer | Date | Files | Lines +/- | SC BLOCKER (before) | SC WARNING (before) | SC BLOCKER (after) | SC WARNING (after) | AI BLOCKER | AI WARNING | AI SUGGESTION | Rule IDs | Fix Commits | Time to Resolve |
|-----|-----------|------|-------|-----------|---------------------|---------------------|--------------------|--------------------|------------|------------|---------------|----------|-------------|-----------------|
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |

*Waiting for MRs with self-check*

## Group B: Without Self-Check (Target: 5 MRs)

**Instructions:** Standard workflow without self-check

### MR Tracking

| MR# | Developer | Date | Files | Lines +/- | AI BLOCKER | AI WARNING | AI SUGGESTION | Rule IDs | Fix Commits | Time to Resolve |
|-----|-----------|------|-------|-----------|------------|------------|---------------|----------|-------------|-----------------|
| #115 | Samuel | 12/4 | 3 | +4/-4 | 0 | 0 | 0 | - | 0 | 0 |
| #122 | Samuel | 12/4 | 2 | +3/-3 | 0 | 0 | 0 | - | 0 | 0 |

*Note: PR #115 and #122 are pin-bump MRs (ai-prompt/ branch), not suitable for A/B test comparison. Need actual code change MRs.*

## Execution Status

### Phase 1: Preparation ✅
- [x] Tool deployed (review.py in qa-agent-skills/scripts/)
- [x] Baseline measurement complete (5 MRs analyzed)
- [x] Tracking document created
- [x] Developer instructions documented

### Phase 2: Test Execution 🔄
- [ ] Identify 5 upcoming MRs for Group A (with self-check)
- [ ] Identify 5 upcoming MRs for Group B (without self-check)
- [ ] Train developers on self-check usage
- [ ] Collect data for each MR
- [ ] Monitor weekly progress

### Phase 3: Analysis ⏳
- [ ] Compile all data
- [ ] Calculate averages and comparisons
- [ ] Statistical analysis (if sample size sufficient)
- [ ] Generate summary report

## Next Actions Required

1. **Identify Group A MRs:** Need 5 upcoming MRs with actual code changes (not config bumps) where developer will run self-check before creating MR
2. **Identify Group B MRs:** Need 5 upcoming MRs with actual code changes where developer will NOT run self-check
3. **Developer Briefing:** Brief developers on self-check tool usage for Group A
4. **Data Collection:** Start recording metrics as MRs are created

## Notes

- MRs with `ai-prompt/` prefix skip version bump and are config-only — not suitable for A/B test
- Need MRs with actual code changes (Java, Python, TypeScript) to measure self-check impact
- Baseline shows low BLOCKER rate (0.6/MR) — may need larger sample or longer test period
- Most violations are R10 (credentials), R15 (magic numbers), R17 (assertion quality) — self-check should catch these
