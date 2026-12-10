# QA Skills Testing - Complete Test Plan

## Skill Under Test
qa-skills-testing

## Testing Methodology
Loop testing per rule with test MR in consumer repositories.

## Test Cases
- TC-001: Verify skill structure compliance
- TC-002: Verify rule detection accuracy
- TC-003: Verify false positive rate
- TC-004: Verify documentation completeness
- TC-005: Verify integration points

## Test Evidence
- MR !551: ✅ Hardcoded URL detected (R10)
- MR !552: ✅ Clean spec passed (no false positive)
- MR !553: ✅ Execution tags validated (R4)
- MR !554: ✅ Multi-line detection tested

## Success Criteria
- All skills tested with appropriate methods
- All code-level rules tested via MR loop
- Each rule has positive and negative test MR
- Result documentation in RULE-TEST-CHECKLIST.md
- Testing evidence is auditable

## Checklist Update
RULE-TEST-CHECKLIST.md updated with all test results.

## Workflow Documentation
1. Create test branch: `test/<rule-id>-<description>`
2. Positive MR: plant rule violation → push → create MR
3. Negative MR: commit compliant spec → push
4. Close MR after both scenarios pass
5. Update checklist with results
