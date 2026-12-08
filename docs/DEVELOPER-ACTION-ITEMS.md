# Developer Action Items

**Version:** 1.0.0  
**Date:** 2026-12-08  
**Status:** Action items for developers (read-only documentation)  
**Related:** mr-open-closed-audit-2026-12-08.md, STALE-RULES-REVIEW-GUIDE.md

---

## Executive Summary

This document lists action items for developers based on the MR audit. These items are documented here for reference — **no changes have been made to developer MRs**. Developers should address these items before merge.

**Total Action Items:** 7 MRs  
- 1 BLOCKER (must fix)
- 5 stale rules (re-review required)
- 1 informational (no action needed)

---

## Critical: BLOCKER Findings

### 501!546 — Combined run-suite tag incorrect

**MR:** https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/546  
**Title:** feat(digidoc neo): add login logout and renewal testcase  
**Author:** @radiansyah.amir  
**Status:** NEEDS CHANGES  
**AI Review:** v0.6.0, 1 BLOCKER, 2 WARNING

**BLOCKER:**
Combined run-suite tag is incorrect and duplicated. This will cause tests to not run in the correct pipeline.

**Required Fix:**
```typescript
// ❌ INCORRECT (current)
// tags: ['@run-suite-digidoc-neo', '@run-suite-digidoc-neo']

// ✅ CORRECT
// tags: ['@run-suite-digidoc-neo']
```

**Action Required:**
1. Remove duplicate `@run-suite-digidoc-neo` tag
2. Verify tag matches pipeline configuration
3. Push fix to branch `add/radi-digidoc-neo-p3-1`

**Additional WARNINGs:**
- WARNING: Missing test evidence (screenshots/videos)
- WARNING: Trailing comma in destructuring parameter

**Priority:** HIGH — Cannot merge until BLOCKER is fixed

---

## High Priority: Stale Rules Re-Review

These MRs were reviewed with outdated qa-agent-skills versions. They will be re-reviewed with v0.7.0. Developers should be prepared to address new findings.

### 501!547 — Shield need-to-process/track docs

**MR:** https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/547  
**Title:** feat(peruri-shield): add need to process docs and track docs scenario  
**Author:** @mfathurahman  
**Current Review:** v0.3.0, APPROVED WITH SUGGESTIONS  
**Action:** Re-review with v0.7.0 (see STALE-RULES-REVIEW-GUIDE.md)

**What to Expect:**
- May find new WARNING for integration patterns (QA-PRD-004)
- May find new WARNING for security patterns (QA-SEC-*)
- Current SUGGESTIONs may change

**Preparation:**
- Review v0.7.0 rules: https://github.com/Samuelpangestu/qa-agent-skills/tree/main/rules
- Check for integration patterns in your code
- Verify security best practices

---

### 501!548 — IDNGold multi-tenant migration

**MR:** https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/548  
**Title:** refactor(idngold): migrate idngold to multi-tenant peruri-code architecture  
**Author:** @farhan.alkautsar  
**Current Review:** v0.3.0, NEEDS CHANGES (1 BLOCKER, 4 WARNING)  
**Action:** Re-review with v0.7.0 (see STALE-RULES-REVIEW-GUIDE.md)

**What to Expect:**
- Existing BLOCKER likely still valid
- May find additional findings from v0.4.0-v0.7.0 rules
- 72 files changed — high complexity

**Preparation:**
- Fix existing BLOCKER first
- Review v0.7.0 rules
- Expect more findings due to high file count

---

### 281!452 — Backoffice group permission

**MR:** https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/452  
**Title:** feat(backoffice): add group permission create, delete, and get API tests for API.BO.183-214  
**Author:** @rico.fauzy  
**Current Review:** module unavailable, APPROVED  
**Action:** Re-review with v0.7.0 (see STALE-RULES-REVIEW-GUIDE.md)

**What to Expect:**
- Original review had no rules loaded (module unavailable)
- Likely to find new findings
- May need to fix BDD scenario structure

**Preparation:**
- Review qa-agent-skills v0.7.0 rules
- Check BDD scenario structure (SCENARIO-GEN-001)
- Verify schema validation patterns

---

### 281!453 — LMS learning preference

**MR:** https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/453  
**Title:** feat(lms): add learning preference survey API tests for API.LMS.048-070  
**Author:** @rico.fauzy  
**Current Review:** v0.2.0, APPROVED  
**Action:** Re-review with v0.7.0 (see STALE-RULES-REVIEW-GUIDE.md)

**What to Expect:**
- 5 versions behind (v0.2.0 → v0.7.0)
- High risk of new findings
- May need to fix multiple issues

**Preparation:**
- Review v0.7.0 rules thoroughly
- Check all 11 files for compliance
- Expect significant changes

---

### 281!458 — KMS knowledge

**MR:** https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/458  
**Title:** feat(kms): add KMS knowledge API tests for API.KMS.001-102  
**Author:** @rico.fauzy  
**Current Review:** v0.4.0, APPROVED  
**Action:** Re-review with v0.7.0 (see STALE-RULES-REVIEW-GUIDE.md)

**What to Expect:**
- 3 versions behind (v0.4.0 → v0.7.0)
- Medium risk of new findings
- 37 files changed — high complexity

**Preparation:**
- Review v0.7.0 rules
- Check BDD scenario structure
- Verify schema validation patterns

---

## Informational: No Action Needed

### 501!537, 501!538, 501!549, 501!579

**Status:** Reviewed with v0.6.0, APPROVED  
**Action:** None required

These MRs were reviewed with current rules and have no BLOCKER/WARNING findings. They can proceed to merge after peer review.

---

## Re-Review Timeline

| MR | Developer | Re-Review Date | Expected Completion |
|----|-----------|----------------|---------------------|
| 501!546 | @radiansyah.amir | N/A (BLOCKER must fix first) | After fix |
| 501!547 | @mfathurahman | Week 1 | Week 2 |
| 501!548 | @farhan.alkautsar | Week 1 | Week 2 |
| 281!452 | @rico.fauzy | Week 1 | Week 2 |
| 281!453 | @rico.fauzy | Week 1 | Week 2 |
| 281!458 | @rico.fauzy | Week 1 | Week 2 |

---

## Developer Checklist

Before pushing fixes, developers should:

- [ ] Read qa-agent-skills v0.7.0 rules: https://github.com/Samuelpangestu/qa-agent-skills/tree/main/rules
- [ ] Check CODE-QUAL-* rules (code quality)
- [ ] Check AUTO-CONT-* rules (automation contracts)
- [ ] Check COMMIT-001 (conventional commit)
- [ ] Check QA-FE-* rules (frontend, if applicable)
- [ ] Check QA-PRD-* rules (product requirements)
- [ ] Check QA-SEC-* rules (security, if applicable)
- [ ] Check SCENARIO-GEN-001 (BDD scenario structure)
- [ ] Run local tests
- [ ] Update MR description if needed

---

## Escalation

If developers have questions or need clarification:

1. Check qa-agent-skills documentation: https://github.com/Samuelpangestu/qa-agent-skills
2. Check Confluence: QA Skills Testing (1315799042)
3. Contact QA Platform Team: @samuel.gonggom

---

## References

- `mr-open-closed-audit-2026-12-08.md` — Full audit report
- `STALE-RULES-REVIEW-GUIDE.md` — Re-review process
- `SAST-IMPLEMENTATION.md` — SAST implementation proposal
- qa-agent-skills v0.7.0: https://github.com/Samuelpangestu/qa-agent-skills/releases/tag/v0.7.0

---

**Prepared by:** QA Platform Team  
**Date:** 2026-12-08  
**Status:** Documentation for developers  
**Next Step:** Developers address action items, QA team triggers re-review
