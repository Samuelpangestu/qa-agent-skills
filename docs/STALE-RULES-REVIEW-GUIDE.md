# Stale Rules Re-Review Guide

**Version:** 1.0.0  
**Date:** 2026-12-08  
**Status:** Action guide for re-reviewing MRs with outdated rules  
**Related:** mr-open-closed-audit-2026-12-08.md

---

## Executive Summary

5 open developer MRs were reviewed with stale qa-agent-skills versions (v0.2.0-v0.4.0 or unavailable). These MRs must be re-reviewed with v0.7.0 to ensure no BLOCKER/WARNING findings were missed.

**This guide is for the AI reviewer bot, not developers.**

---

## Affected MRs

| MR | Current Rules | Latest Rules | Gap | Risk |
|----|---------------|--------------|-----|------|
| 501!547 | v0.3.0 | v0.7.0 | 4 versions | High |
| 501!548 | v0.3.0 | v0.7.0 | 4 versions | High |
| 281!452 | module unavailable | v0.7.0 | N/A | Medium |
| 281!453 | v0.2.0 | v0.7.0 | 5 versions | Critical |
| 281!458 | v0.4.0 | v0.7.0 | 3 versions | Medium |

---

## Re-Review Process

### Step 1: Trigger Re-Review

The AI reviewer bot should re-review these MRs automatically when:
- qa-agent-skills is pinned to v0.7.0 (already done: 501!580, 281!463)
- MR is updated (new commit pushed)
- Manual trigger via comment: `@gitlab-bot re-review with v0.7.0`

### Step 2: Compare Findings

For each MR, compare:
- Old findings (with stale rules)
- New findings (with v0.7.0 rules)

Document:
- New BLOCKER findings (must fix before merge)
- New WARNING findings (should fix before merge)
- Resolved findings (false positives from old rules)

### Step 3: Update MR Notes

Post updated AI review note on MR with:
- New findings
- Comparison with old review
- Recommendation (APPROVED / NEEDS CHANGES)

---

## Per-MR Re-Review Checklist

### 501!547 (Shield need-to-process/track docs)

**Current:** v0.3.0, APPROVED WITH SUGGESTIONS  
**Action:** Re-review with v0.7.0

**Check:**
- [ ] Combined run-suite tags (AUTO-CONT-001)
- [ ] Trailing newline (CODE-QUAL-004)
- [ ] Assertion quality (CODE-QUAL-003)
- [ ] DRY principle (CODE-QUAL-002)
- [ ] Conventional commit (COMMIT-001)
- [ ] Component structure (QA-FE-001)
- [ ] Business logic (QA-PRD-001)
- [ ] Data integrity (QA-PRD-002)
- [ ] Input validation (QA-SEC-001)
- [ ] Authentication (QA-SEC-002)
- [ ] Authorization (QA-SEC-003)
- [ ] Data protection (QA-SEC-004)
- [ ] API security (QA-SEC-005)

**Expected outcome:** May find new WARNING for integration patterns (QA-PRD-004) or security patterns (QA-SEC-*).

---

### 501!548 (IDNGold multi-tenant migration)

**Current:** v0.3.0, NEEDS CHANGES (1 BLOCKER, 4 WARNING)  
**Action:** Re-review with v0.7.0

**Check:**
- [ ] All items from 501!547
- [ ] Additional: 72 files changed, high complexity
- [ ] Verify BLOCKER is still valid with v0.7.0 rules
- [ ] Check for new BLOCKER/WARNING from v0.4.0-v0.7.0 rules

**Expected outcome:** BLOCKER likely still valid. May find additional findings from newer rules.

---

### 281!452 (Backoffice group permission)

**Current:** module unavailable, APPROVED  
**Action:** Re-review with v0.7.0

**Check:**
- [ ] All QA rules (module was unavailable, no rules loaded)
- [ ] API test patterns (QA-GEN-001, QA-GEN-002)
- [ ] BDD scenario structure (SCENARIO-GEN-001)
- [ ] Schema validation patterns

**Expected outcome:** Likely to find new findings since no rules were loaded initially.

---

### 281!453 (LMS learning preference)

**Current:** v0.2.0, APPROVED  
**Action:** Re-review with v0.7.0

**Check:**
- [ ] All items from 501!547
- [ ] Additional: 11 files, 6 feature files
- [ ] BDD scenario structure (SCENARIO-GEN-001)
- [ ] Schema validation patterns

**Expected outcome:** High risk — 5 versions behind. Likely to find new findings.

---

### 281!458 (KMS knowledge)

**Current:** v0.4.0, APPROVED  
**Action:** Re-review with v0.7.0

**Check:**
- [ ] All items from 501!547
- [ ] Additional: 37 files, high complexity
- [ ] BDD scenario structure (SCENARIO-GEN-001)
- [ ] Schema validation patterns
- [ ] Knowledge management patterns

**Expected outcome:** Medium risk — 3 versions behind. May find new findings.

---

## Re-Review Command

For the AI reviewer bot:

```
@bot re-review
project: {501|281}
mr: {!547|!548|!452|!453|!458}
rules_version: v0.7.0
compare_with: {v0.3.0|v0.2.0|v0.4.0|unavailable}
```

---

## Expected Outcomes

| MR | Current Status | Expected New Status | Action Required |
|----|----------------|---------------------|-----------------|
| 501!547 | APPROVED | APPROVED or NEEDS CHANGES | Fix new findings if any |
| 501!548 | NEEDS CHANGES | NEEDS CHANGES | Fix existing + new findings |
| 281!452 | APPROVED | NEEDS CHANGES (likely) | Fix new findings |
| 281!453 | APPROVED | NEEDS CHANGES (likely) | Fix new findings |
| 281!458 | APPROVED | APPROVED or NEEDS CHANGES | Fix new findings if any |

---

## Developer Communication

After re-review, notify developers:

```
Hi @{developer},

Your MR {mr_number} was originally reviewed with qa-agent-skills v{old_version}. 
We've re-reviewed it with v0.7.0 and found {n} new findings.

**New findings:**
- {BLOCKER/WARNING/SUGGESTION}: {description}

**Action required:**
- BLOCKER: Must fix before merge
- WARNING: Should fix before merge
- SUGGESTION: Optional improvement

Please address these findings and update your MR.

Best regards,
QA Platform Team
```

---

## Tracking

| MR | Re-Review Date | Old Rules | New Rules | Old Status | New Status | Findings Delta | Developer Notified |
|----|----------------|-----------|-----------|------------|------------|----------------|-------------------|
| 501!547 | [DATE] | v0.3.0 | v0.7.0 | APPROVED | [TBD] | [TBD] | [ ] |
| 501!548 | [DATE] | v0.3.0 | v0.7.0 | NEEDS CHANGES | [TBD] | [TBD] | [ ] |
| 281!452 | [DATE] | unavailable | v0.7.0 | APPROVED | [TBD] | [TBD] | [ ] |
| 281!453 | [DATE] | v0.2.0 | v0.7.0 | APPROVED | [TBD] | [TBD] | [ ] |
| 281!458 | [DATE] | v0.4.0 | v0.7.0 | APPROVED | [TBD] | [TBD] | [ ] |

---

## References

- `mr-open-closed-audit-2026-12-08.md` — Audit report
- `DEVELOPER-ACTION-ITEMS.md` — Developer action items
- `SAST-IMPLEMENTATION.md` — SAST implementation proposal

---

**Prepared by:** QA Platform Team  
**Date:** 2026-12-08  
**Status:** Action guide  
**Next Step:** Trigger re-review for 5 MRs
