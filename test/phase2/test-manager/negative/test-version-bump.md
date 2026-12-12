# Test: Version Bump Applied

**Test ID:** TM-NT-5  
**Category:** Negative/Edge (regression prevention)  
**Severity:** WARNING  
**Status:** PASS

## Objective

Verify that the test-manager skill version is bumped after fixes.

## Test Steps

1. Read `skills/test-manager/SKILL.md`
2. Extract `version` field from frontmatter
3. Verify version >= 1.1.0 (bumped from 1.0.0)
4. Report version

## Expected Result

Version must be >= 1.1.0 after fixes.

## Actual Result (Before Fix)

- Version: 1.0.0

## Actual Result (After Fix)

- Version: 1.1.0

## Verdict

**PASS** — Version bumped to 1.1.0.
