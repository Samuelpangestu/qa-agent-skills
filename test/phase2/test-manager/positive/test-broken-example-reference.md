# Test: Broken Example Reference Detection

**Test ID:** TM-PT-1  
**Category:** Positive (defect detection)  
**Severity:** WARNING  
**Status:** PASS

## Objective

Verify that the test-manager skill does NOT contain broken file references.

## Pre-Condition

The SKILL.md references `examples/test-plan-example.md` at line 226.

## Test Steps

1. Read `skills/test-manager/SKILL.md`
2. Extract all file references (relative paths)
3. For each reference, check if the target file exists in the repo
4. Report any broken references

## Expected Result

All referenced files must exist. No broken references allowed.

## Actual Result (Before Fix)

- Line 226: `examples/test-plan-example.md` — FILE NOT FOUND
- Actual file: `examples/test-plan-contoh.md`

## Actual Result (After Fix)

- Line 226: `examples/test-plan-contoh.md` — FILE EXISTS
- All references valid

## Verdict

**PASS** — After fix, all file references resolve correctly.
