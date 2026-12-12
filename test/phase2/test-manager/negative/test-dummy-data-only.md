# Test: Dummy Data Only

**Test ID:** TM-NT-3  
**Category:** Negative/Edge (regression prevention)  
**Severity:** WARNING  
**Status:** PASS

## Objective

Verify that the test-manager skill uses only dummy/example data, not real production data.

## Test Steps

1. Read `skills/test-manager/SKILL.md`
2. Extract all example data (project names, module names, user names)
3. Verify all examples are generic/dummy
4. Report any real production data

## Expected Result

Only dummy/example data: "Demo E-Commerce", "Demo App", "John Doe", "Jane Smith", generic modules (Login, Register, Checkout).

## Actual Result

- Project examples: "Demo E-Commerce", "Demo App"
- User examples: "John Doe", "Jane Smith"
- Module examples: Login, Register, Checkout, Profile
- All generic/dummy

## Verdict

**PASS** — Only dummy data used.
