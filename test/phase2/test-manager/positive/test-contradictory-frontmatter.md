# Test: Contradictory Frontmatter Detection

**Test ID:** TM-PT-2  
**Category:** Positive (defect detection)  
**Severity:** WARNING  
**Status:** PASS

## Objective

Verify that the test-manager skill frontmatter does NOT contain contradictory metadata.

## Pre-Condition

The SKILL.md has `validated_by: Samuel` but `status: Not validated by Samuel`.

## Test Steps

1. Read `skills/test-manager/SKILL.md`
2. Extract frontmatter fields
3. Check for contradictions between `validated_by` and `status`
4. Report any contradictions

## Expected Result

No contradictory metadata. If `status: Not validated by Samuel`, then `validated_by` field must NOT be present.

## Actual Result (Before Fix)

- Line 8: `validated_by: Samuel`
- Line 6: `status: Not validated by Samuel`
- Contradiction detected

## Actual Result (After Fix)

- Line 6: `status: Not validated by Samuel`
- `validated_by` field removed
- No contradiction

## Verdict

**PASS** — After fix, no contradictory metadata.
