# A/B Test Execution Tracking

**Start Date:** 2026-12-04  
**Status:** Phase 1 - Preparation Complete, Phase 2 - Execution Starting

## Baseline Measurement (Group B - Without Self-Check)

Data from last 5 merged MRs in api-test-core (before self-check tool):

| MR# | Developer | Date | Files | Lines +/- | BLOCKER | WARNING | SUGGESTION | Rule IDs Violated |
|-----|-----------|------|-------|-----------|---------|---------|------------|-------------------|
| #114 | Samuel | 12/3 | 2 | +261/-33 | 0 | 1 | 3 | TEST-EVIDENCE |
| #113 | Samuel | 12/3 | 3 | +21/-13 | 0 | 1 | 2 | TEST-EVIDENCE |
| #111 | Samuel | 12/3 | 3 | +43/-4 | 0 | 0 | 0 | - |
| #110 | Samuel | 12/3 | 3 | +4/-4 | 0 | 0 | 0 | - |
| #109 | Samuel | 12/3 | 6 | +435/-167 | 0 | 2 | 2 | TEST-EVIDENCE, PERFORMANCE |

**Baseline Summary:**
- Total: 0 BLOCKER, 4 WARNING, 7 SUGGESTION
- Average per MR: 0 BLOCKER, 0.8 WARNING, 1.4 SUGGESTION
- Most common warnings: TEST-EVIDENCE (missing test execution proof), PERFORMANCE (caching without TTL)
- Note: "Quality Issues" in Quick Stats = WARNING count, NOT BLOCKER. BLOCKER section explicitly states "Tidak ada blocker" for all 5 MRs.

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

## Baseline Implication Analysis

**Problem:** Baseline BLOCKER = 0.0 across all 5 MRs. This makes the primary success metric "≥50% fewer BLOCKER findings" meaningless — we cannot reduce BLOCKER by 50% when baseline is already 0.

**Root Cause:** The 5 MRs analyzed (#109-#114) were created AFTER qa-agent-skills v0.2.0 was integrated (MR #109). The AI review already uses centralized rules, so BLOCKER findings are already minimal.

**Options for Samuel's Decision:**

### Option A: Shift Primary Metrics to WARNING/SUGGESTION
- **Primary metric:** "≥30% fewer WARNING findings" (baseline: 0.8/MR)
- **Secondary metric:** "≥20% fewer SUGGESTION findings" (baseline: 1.4/MR)
- **Rationale:** WARNING and SUGGESTION are more sensitive to self-check impact. If self-check catches issues early, WARNING should decrease.
- **Pros:** Can measure impact with current baseline
- **Cons:** WARNING/SUGGESTION are less critical than BLOCKER; impact may be less meaningful

### Option B: Use Older MRs (Pre-Rules Integration) as Baseline
- **Baseline MRs:** Use MRs from before qa-agent-skills integration (e.g., MR #100-#108)
- **Expected:** Higher BLOCKER count (before rules were enforced)
- **Rationale:** Compare "before rules" vs "after rules + self-check" to measure total impact
- **Pros:** More meaningful BLOCKER comparison
- **Cons:** Requires historical data collection; confounding variables (different code, different developers)

### Option C: Redefine A/B Test Scope
- **Change scope:** Instead of "self-check vs no self-check", measure "rules v0.3.0 vs v0.2.0"
- **Group A:** MRs reviewed with qa-agent-skills v0.3.0 (new rules: QA-GEN-002, REVIEW-SCOPE)
- **Group B:** MRs reviewed with qa-agent-skills v0.2.0 (old rules)
- **Rationale:** Measure impact of new rules, not self-check tool
- **Pros:** Can measure rule quality improvement
- **Cons:** Different question than originally intended; requires parallel review with two rule versions

### Option D: Keep Original Design, Accept 0 BLOCKER Baseline
- **Keep design:** 5 MRs with self-check vs 5 MRs without
- **Accept:** BLOCKER baseline = 0 for both groups
- **Focus:** Measure WARNING/SUGGESTION reduction + developer experience
- **Rationale:** Self-check may still reduce WARNING/SUGGESTION even if BLOCKER is already 0
- **Pros:** Original design preserved; can still measure secondary metrics
- **Cons:** Primary metric (BLOCKER reduction) cannot be validated

**Recommendation:** Option A (shift to WARNING/SUGGESTION) is the most practical. It allows us to measure self-check impact with current baseline without requiring historical data or changing the test scope.

**Decision Required:** Samuel, please choose Option A, B, C, or D. Or propose an alternative approach.

## Next Actions Required

1. **Identify Group A MRs:** Need 5 upcoming MRs with actual code changes (not config bumps) where developer will run self-check before creating MR
2. **Identify Group B MRs:** Need 5 upcoming MRs with actual code changes where developer will NOT run self-check
3. **Developer Briefing:** Brief developers on self-check tool usage for Group A
4. **Data Collection:** Start recording metrics as MRs are created

## Notes

- MRs with `ai-prompt/` prefix skip version bump and are config-only — not suitable for A/B test
- Need MRs with actual code changes (Java, Python, TypeScript) to measure self-check impact
- Baseline shows 0 BLOCKER across all 5 MRs — BLOCKER section explicitly states "Tidak ada blocker" for each
- Most common warnings are TEST-EVIDENCE (missing test execution proof) and PERFORMANCE (caching without TTL)
- SUGGESTION count averages 1.4/MR — mostly maintainability and code-quality improvements
