# AI Review Compliance - Phase 2 Test Plan

## Objective
Validate ai-review-compliance skill (R1-R21) via positive (violation detection) and negative (no false positive) tests using NEW test MRs only.

## R22 English Policy Violations Found
1. **r01-r21-review-policy.md** - Entire file in Bahasa Indonesia (253 lines)
2. **review.py** - Output messages in Bahasa Indonesia (lines 331-338, 344, 350)

## Test Strategy
For each rule R1-R21:
- **Positive test**: Create test file with deliberate violation → verify review.py detects it
- **Negative test**: Create clean test file → verify review.py doesn't flag it

## Test Matrix

| Rule | Positive Test (Violation) | Negative Test (Clean) | Detectable by review.py? |
|------|---------------------------|-----------------------|--------------------------|
| R1: Shared Data Mutation | Test modifying shared data without cleanup | Test with proper data isolation | ❌ Semantic, not pattern-based |
| R2: TC ID Conflict | Same TC ID for different business TCs | Data variants with same TC ID | ❌ Requires QATM context |
| R3/R14: Evidence Missing | Test without evidence section | Test with complete evidence | ❌ Requires MR description |
| R4: Execution Tag Missing | Test without @e2e/@regression tag | Test with proper execution tag | ✅ Pattern-based (@daily check) |
| R5: Registry Unavailable | Test with incomplete tag | Test with complete tag | ✅ Pattern-based |
| R6: VU Sizing | Performance test without measurement | Performance test with measurement | ❌ Semantic analysis |
| R7: DRY Violation | Repeated boilerplate 3+ times | Helper function usage | ✅ Pattern-based (3-line blocks) |
| R8: Schema Required | Schema without required fields | Schema with proven required fields | ❌ Requires contract |
| R9: Naming/Formatting | Inconsistent naming (baseUrl vs base_url) | Consistent naming | ✅ Pattern-based |
| R10: ENV Prefix | Hardcoded URL/credentials | Environment variables | ✅ Pattern-based |
| R11: Error Matching | Exact vs substring (author choice) | Either approach | ❌ Author preference |
| R12: Revalidation | Old findings not revalidated | Findings revalidated against latest | ❌ Process-based |
| R13: Hypothetical Risks | Null-config warning for future code | Ignore hypothetical risks | ❌ Semantic analysis |
| R15: Locator Uniqueness | `.locator('.button')` without specificity | `getByRole('button')` or scoped selector | ✅ Pattern-based |
| R16: Helper Not Available | Reference to undefined helper | Use existing helper | ❌ Requires context |
| R17: Vacuous Assertion | Test without expect() | Test with meaningful assertion | ✅ Pattern-based |
| R18: Default Timeout | Change default page timeout | Per-action timeout | ❌ Semantic analysis |
| R19: Snapshot vs Web-First | `innerText()` without web assertion | Web-first assertion | ❌ Semantic analysis |
| R20: Optional Popup | Click optional popup without verification | Verify popup optional first | ❌ Semantic analysis |
| R21: Schema Keyword Mismatch | `type: string` with `minimum` | `type: string` with `minLength` | ❌ Requires schema parsing |
| R22: English Content | Bahasa Indonesia content | English content | ✅ Pattern-based (can add) |

## Test Files to Create

### Test Branch: `feat/ai-review-compliance-phase2-test`

#### Positive Tests (Violations)
1. `test-r10-hardcoded-url.spec.ts` - Hardcoded URL
2. `test-r10-hardcoded-credential.spec.ts` - Hardcoded password
3. `test-r17-vacuous-assertion.spec.ts` - Test without expect()
4. `test-r15-generic-locator.spec.ts` - `.locator('.button')`
5. `test-r7-boilerplate-duplication.spec.ts` - Repeated 3-line block 3+ times
6. `test-r4-execution-tag.spec.ts` - @daily tag issue
7. `test-r22-bahasa-content.spec.ts` - Bahasa Indonesia comments

#### Negative Tests (Clean Code)
1. `test-clean-env-variables.spec.ts` - Uses process.env
2. `test-clean-assertions.spec.ts` - Has meaningful expect()
3. `test-clean-locators.spec.ts` - Uses getByRole/getByTestId
4. `test-clean-helper-usage.spec.ts` - Extracted helper function
5. `test-clean-execution-tag.spec.ts` - Proper execution tag
6. `test-clean-english.spec.ts` - English comments only

## Test Execution

### Step 1: Run review.py on positive tests
```bash
for file in test-r*-*.spec.ts; do
  echo "=== Testing $file ==="
  python3 scripts/review.py --self "$file" --quiet
done
```

**Expected**: Each positive test should have at least 1 finding (BLOCKER/WARNING/SUGGESTION)

### Step 2: Run review.py on negative tests
```bash
for file in test-clean-*.spec.ts; do
  echo "=== Testing $file ==="
  python3 scripts/review.py --self "$file" --quiet
done
```

**Expected**: Each negative test should have 0 findings

### Step 3: Calculate detection rate
- **Positive detection rate**: (rules detected / rules testable) × 100
- **False positive rate**: (false positives / negative tests) × 100

## R22 Fix Plan

### Fix 1: Translate r01-r21-review-policy.md
- Translate entire file to English
- Keep rule IDs (R1-R21) unchanged
- Keep technical terms (QATM, TC ID, etc.)
- Update metadata: `last_updated: 2026-12-10`

### Fix 2: Translate review.py output
- Line 331: "Ditemukan" → "Found"
- Line 338: "Harus Diperbaiki" → "Must Fix"
- Line 344: "Disarankan Diperbaiki" → "Recommended Fix"
- Line 350: "Opsional" → "Optional"

### Fix 3: Add R22 check to review.py (optional)
- Pattern: Detect non-ASCII characters in comments
- Severity: SUGGESTION (per R22)
- Exception: Domain-specific terms, user quotes, templates

## Deliverables

1. **Test branch**: `feat/ai-review-compliance-phase2-test`
2. **Test MR**: PR with 13 test files (7 positive + 6 negative)
3. **Test report**: Detection rate, false positive rate, findings per rule
4. **R22 fixes**: Translated r01-r21-review-policy.md + review.py output
5. **Confluence update**: Child page 1315766275 with Phase 2 evidence
6. **Final report**: PR link, test counts, findings fixed/blocked

## Status
- **Current**: ✅ PASS — Validated by Samuel (11 Des 2026)
- **Backlog**: R17 severity masih SUGGESTION (policy WARNING), R24 satu tingkat rendah
- **Final validation**: Awaiting Samuel sign-off
