---
name: qa-skills-testing
description: Testing framework and procedures for all skills in qa-agent-skills, including loop testing per rule with test MR in consumer
category: testing
version: 1.2.1
author: Samuel Pangestu
license: MIT
status: PASS
validated_by: Samuel
validated_date: 2026-12-19
validated_time: "12:05 WIB"
priority: Not determined
---

# QA Skills Testing

Samuel validated PASS on 19 December 2026 at 12:05 WIB; overall QA Agent Skills validation is 12/12 PASS. Validation preserves the evidence limits below.

- Detection: 6/6 isolated document gaps; 0/6 FP paired control (1 unique control repeated).
- Synthetic execution UNVERIFIED, 0/6 VERIFIED; old !551–!554 remain UNVERIFIED.
- Independent Claude QA: 6/6 gaps, 0/6 paired-control FP.
- Organic ai-review n=0 eligible, separate from controlled evidence; quality unmeasured.

Testing framework and procedures to validate all skills and rules in the qa-agent-skills repository.

## Objectives

- Ensure each skill functions according to specifications
- Validate that rules can be detected by AI review
- Provide consistent and documented testing procedures
- Generate auditable testing evidence

## When to Use

- When you need to validate qa-agent-skills functions according to specifications
- When you need loop testing per rule with test MR in consumer
- When you need consistent and auditable testing documentation
- When you need to track testing progress for all skills

## When NOT to Use

- When you need to generate test code — use `qa-web-automation` or `qa-web-automation-peruri`
- When you need to generate documents (Test Plan, SIT Report, UAT) — use `test-plan-doc`, `test-reporting`, or `uat-doc`
- When you need to review test code compliance — use `ai-review-compliance`
- When you need to review application code — use `qa-application-review`

## Scope

This skill covers:
- Planning testing per skill
- Loop testing per rule via test MR in consumer
- Testing documentation
- Testing progress tracking

## Workflow

1. **Select Skill to Test** — From the 13 available skills
2. **Generate Output** — Use skill to produce documents/specs/code
3. **Verify Structure** — Check completeness and correctness of output
4. **Verify Compliance** — Check if output complies with relevant rules
5. **Loop Testing per Rule** — Create positive and negative test MRs in consumer
6. **Document Results** — Update checklist and create testing reports
7. **Verify Detection** — Ensure AI review detects violations (for loop tests)

## Document-gap validation criteria

Approved by Samuel, 18 December 2026 20:38 WIB. Evaluate document structure separately from execution evidence. This rubric is a skill-guided document audit; the code-pattern scanner is not a document validator.

| Gap | Structural requirement | Missing-condition finding |
|-----|------------------------|---------------------------|
| methodology | Testing Methodology describes how output is checked | No substantive method |
| workflow | Workflow Documentation lists ordered actions and recording | No ordered workflow |
| scope | Scope maps in-scope skills/rules to test cases and exclusions | No scope/coverage mapping |
| evidence | Test Evidence identifies the evidence record and its verification state | No evidence record |
| criteria | Success Criteria gives a measurable detection/control target | No measurable target |
| checklist | Checklist Update maps a test case to its recorded outcome | No checklist mapping |

Samuel confirmed on 19 December 2026 10:53 WIB: apply these requirements literally within each named section (section-scoped). Content in another section does not satisfy a missing required section.

Run the bounded document scanner with `python3 scripts/document_scanner.py <plan.md>`; JSON reports per-requirement source anchors and a separate execution verification result. Exit 1 indicates structural gaps, exit 0 indicates no structural gaps under the supported template; neither certifies original execution.

For each gap, compare an isolated missing-section fixture against its complete control. Keep every other section byte-identical, record the absent section, source line anchors, outcome and control outcome. Empty headings and placeholders do not satisfy a structural requirement. A six-fixture structural audit is not general document-detector accuracy.

Execution verification is a separate result: inspect original referenced run/review records, exact tested revision, command/scope, outcomes and checklist updates before marking VERIFIED. Synthetic links, illustrative MR numbers, checkmarks and uninspected claims remain UNVERIFIED even when all structural requirements pass. Missing evidence structure is a gap; declared synthetic evidence is structurally present but execution UNVERIFIED. Do not infer genuine execution from a populated heading.

The old control with MR !551–!554/checkmarks/generic checklist is structurally complete but execution UNVERIFIED. Its generic checklist text is a historical control convention, not evidence of an actual checklist update. Use the new isolated controls for the explicit mapping requirement above. Preserve PARTIAL until original execution evidence is verified; structural 6/6 alone never grants final PASS.

The preceding PARTIAL gate describes the pre-validation state. Samuel explicitly validated this skill PASS on 19 December 2026 at 12:05 WIB; that decision changes the skill status without changing synthetic execution verification or any control/organic caveat.

Fixtures and audit: `test/phase2/qa-skills-testing/isolated/README.md`.

## Testing Methodology

### 1. Testing per Skill

For each skill, perform:

1. **Generate Output**: Use skill to produce output (documents, specs, etc.)
2. **Verify Structure**: Check completeness and correctness of output structure
3. **Verify Compliance**: Check if output complies with relevant rules
4. **Document Results**: Record testing results in checklist

**Examples for document skills:**
- Generate documents from sample requirements
- Verify mandatory sections are complete
- Verify traceability requirement → test case
- Verify no data fabrication

**Examples for automation skills:**
- Generate specs from sample requirements
- Run specs against demo app (if available)
- Verify spec compliance with rules
- Document execution results

### 2. Loop Testing per Rule

For each code-level rule, perform:

1. **Create Positive Test MR**:
   - Branch: `test/<rule-id>-<description>`
   - Plant rule violation in test spec
   - Push and create MR with title "TEST: <rule-id> <rule-name> (DO NOT MERGE)"
   - Wait for AI review to complete

2. **Verify Detection**:
   - Read review notes
   - Ensure AI review detects the violation
   - Record reported severity
   - Compare with expected severity

3. **Create Negative Test MR**:
   - Commit spec compliant with the rule
   - Push to the same branch
   - Wait for AI review to complete

4. **Verify No False Positives**:
   - Read review notes
   - Ensure AI review does NOT detect violations
   - Ensure no irrelevant warnings/errors

5. **Close Test MR**:
    - After both scenarios pass, close MR without merging
    - **SAFETY CHECK (4 verifikasi sebelum close/hapus):**
      1. Author akun tes (bukan developer)
      2. Judul mengandung TEST/DO NOT MERGE/Deep Test
      3. Branch berisi deep-test/dummy/test-
      4. MR tercatat dibuat oleh thread ini
    - **Jika salah satu tidak cocok → JANGAN sentuh, laporkan Pingu**
    - Update status in RULE-TEST-CHECKLIST.md
    - Proceed to next rule

**Contoh:**
```bash
# 1. Buat branch test
git checkout -b test/code-qual-001-centralized-config

# 2. Buat spec dengan pelanggaran
cat > tests/test-violation.spec.ts << 'EOF'
import { test, expect } from '@playwright/test';

test('test with hardcoded URL', async ({ page }) => {
  // VIOLATION: Hardcoded URL instead of environment variable
  await page.goto('https://api.staging.example.com/login');
  await page.getByLabel('Username').fill('admin');
  await page.getByLabel('Password').fill('password123');
  await page.getByRole('button', { name: 'Login' }).click();
  await expect(page).toHaveURL(/.*dashboard/);
});
EOF

# 3. Commit dan push
git add tests/test-violation.spec.ts
git commit -m "test: CODE-QUAL-001 positive test - hardcoded URL violation"
git push origin test/code-qual-001-centralized-config

# 4. Buat MR
glab mr create --title "TEST: CODE-QUAL-001 Centralized Configuration (DO NOT MERGE)" \
  --description "Test MR for qa-agent-skills validation..."

# 5. Tunggu AI review, verifikasi deteksi

# 6. Commit spec compliant
cat > tests/test-compliant.spec.ts << 'EOF'
import { test, expect } from '@playwright/test';

test('test with environment variable', async ({ page }) => {
  // COMPLIANT: Using environment variable
  const baseUrl = process.env.BASE_URL || 'http://localhost:3000';
  await page.goto(`${baseUrl}/login`);
  await page.getByLabel('Username').fill(process.env.TEST_USERNAME || 'admin');
  await page.getByLabel('Password').fill(process.env.TEST_PASSWORD || 'password');
  await page.getByRole('button', { name: 'Login' }).click();
  await expect(page).toHaveURL(/.*dashboard/);
});
EOF

git add tests/test-compliant.spec.ts
git commit -m "test: CODE-QUAL-001 negative test - compliant spec"
git push origin test/code-qual-001-centralized-config

# 7. Tunggu AI review, verifikasi tidak ada false positive

# 8. Close MR
glab mr close <MR_IID>
```

### 3. Rules That Cannot Be Tested via MR

Some rules cannot be tested via MR due to limitations:

**qa-web-automation-peruri:**
- Requires INADigital internal repo + test data sheet + staging access
- Alternative method: Static analysis + mock/dry-run
- Generate specs following Speed patterns, validate structure

**QA-FE-001 to 005 (Frontend Stack):**
- Frontend-specific, no frontend consumer in GitLab
- Alternative method: Static analysis
- Verify rules are well-documented

**QA-PRD-001 to 004 (Product Rules):**
- Product rules, require PRD for validation
- Alternative method: Generate documents + verify
- Use test-plan-doc/uat-doc skills to generate, verify compliance

**R1-R21 (Review Policy):**
- Severity guidance for AI reviewers, not code-level rules
- Cannot be enforced via pattern matching
- Skip from loop testing

## Files and Documentation

### Planning
- `test/QA-SKILLS-TEST-PLAN.md` - Testing plan per skill
- `test/RULE-TEST-CHECKLIST.md` - Testing checklist per rule

### Testing Results
- `test/TEST-RESULTS.md` - Testing results summary
- Update RULE-TEST-CHECKLIST.md as testing progresses

### Consumer MR Test
- Branch: `test/<rule-id>-<description>`
- MR title: "TEST: <rule-id> <rule-name> (DO NOT MERGE)"
- MR description: Explain test purpose, rule being validated, expected results
- Status: Closed unmerged after validation passes

## Progress Tracking

Gunakan RULE-TEST-CHECKLIST.md untuk tracking:

```markdown
| Rule | Status | MR Test | Positif | Negatif | Catatan |
|------|--------|---------|---------|---------|---------|
| CODE-QUAL-001 | ✅ OK | !551 (closed) | ✅ Hardcoded URL detected | ✅ Clean spec passed | AI review correctly flagged |
| CODE-QUAL-002 | 🔄 Testing | !552 (running) | - | - | In progress |
| CODE-QUAL-003 | ⏳ Pending | - | - | - | Not started |
```

**Status:**
- ✅ OK - Both scenarios (positive/negative) passed
- 🔄 Testing - Currently in testing process
- ⏳ Pending - Not started yet
- ⏭️ Skip - Cannot test via MR (use alternative method)

## Success Criteria

Testing is considered successful if:

1. **All skills tested** with appropriate methods
2. **All code-level rules** (47 rules) tested via MR loop
3. **Each rule** has:
   - Positive test MR (violation detected)
   - Negative test MR (no false positives)
   - Result documentation in checklist
4. **Testing evidence** is auditable (test MRs closed, review notes saved)

## Important Notes

1. **DO NOT merge test MRs** - Test MRs are always closed unmerged after validation passes
2. **DO NOT touch developer MRs** - Test MRs are new MRs created specifically for testing
3. **Consumer pin version** - Ensure consumer is bumped to latest version before testing
4. **Mobile testing** - HELD (no scope changes)
5. **Tag/release** - Owner's decision, DO NOT tag yourself

## Detail Skill

### Who Are the Users

| User | How this skill helps them |
|------|---------------------------|
| QA Engineer (skill author) | Validate that created skills function according to specifications |
| QA Lead | Ensure all skills and rules are tested before release |
| Agent (self-test) | Agent runs testing against itself via MR test loop |
| Reviewer | Audit testing evidence (test MRs closed, review notes saved)

### Input — What's Needed

| Input | Required/Optional | Source |
|-------|-------------------|--------|
| Skill to be tested | Required | `skills/` in repo |
| Rule to be tested | Required (for loop testing) | `rules/` in repo |
| Consumer repo (for MR test) | Required for loop testing | Git provider (example: `inadigital-web-test-automation-playwright`) |
| Test plan | Optional — already exists | `test/QA-SKILLS-TEST-PLAN.md` |
| Tracking checklist | Optional — already exists | `test/RULE-TEST-CHECKLIST.md` |

### Workflow — Langkah Detail

**Testing per Skill:**
1. **Generate output**: use skill to produce output (documents, specs, etc.)
2. **Verify structure**: check completeness and correctness of output structure
3. **Verify compliance**: check if output complies with relevant rules
4. **Document results**: record results in checklist

**Loop Testing per Rule (via MR):**
1. **Create test branch**: `test/<rule-id>-<description>`
2. **Positive MR**: plant rule violation → push → create MR "TEST: ... (DO NOT MERGE)" → wait for AI review → verify violation detected
3. **Negative MR**: commit compliant spec → push to same branch → wait for AI review → verify NO false positives
4. **Close MR**: after both scenarios pass, close MR without merging
5. **Update checklist**: mark status in `RULE-TEST-CHECKLIST.md`

**Alternative testing (for rules that cannot use MR):**
- **qa-web-automation-peruri**: static analysis + mock/dry-run (requires INADigital internal repo)
- **QA-FE-001 to 005**: static analysis (no frontend consumer)
- **QA-PRD-001 to 004**: generate documents + verify compliance (use test-plan-doc/uat-doc skills)
  - **QA-PRD-002 (Data Integrity) and QA-PRD-004 (Integration Patterns)**: AI review cannot detect from test code because these rules apply at application layer. Workaround: static analysis + schema validation / pattern detection. Details: [`WORKAROUND-ANALYSIS.md`](../../test/WORKAROUND-ANALYSIS.md)
- **QA-SEC-001 to 005 (Security)**: AI review cannot detect from test code because these rules apply at application layer. Workaround: static analysis + SAST (Static Application Security Testing). Details: [`WORKAROUND-ANALYSIS.md`](../../test/WORKAROUND-ANALYSIS.md)
- **R1-R21**: skip — severity guidance for AI reviewers, not code-level rules

### Output — What's Produced

| Output | Format |
|--------|--------|
| Test MRs (positive + negative) | MRs in consumer repo, closed unmerged |
| Review notes (AI detection) | Saved in MR discussion |
| Checklist update | `RULE-TEST-CHECKLIST.md` updated |
| Test results summary | `test/TEST-RESULTS.md` |

### Example Results

**Checklist entry after successful testing:**
```markdown
| Rule | Status | MR Test | Positif | Negatif | Catatan |
|------|--------|---------|---------|---------|---------|
| CODE-QUAL-001 | ✅ OK | !551 (closed) | ✅ Hardcoded URL detected | ✅ Clean spec passed | AI review correctly flagged |
| CODE-QUAL-002 | 🔄 Testing | !552 (running) | - | - | In progress |
```

**Positive test MR — violation detected:**
```text
MR: !551 "TEST: CODE-QUAL-001 Centralized Configuration (DO NOT MERGE)"
AI Review: BLOCKER — R10: Hardcoded URL 'https://api.staging.example.com/login'
            ditemukan di test-violation.spec.ts:4
Status: ✅ Detected as expected
```

**Negative test MR — no false positives:**
```text
MR: !551 (updated) — spec compliant di-push
AI Review: No issues found
Status: ✅ Clean — no false positive
Action: Close MR unmerged
```

### Limitations

| Limitation | Description |
|------------|-------------|
| Requires consumer repo | Loop testing via MR requires consumer repo connected to AI review |
| Cannot test all rules | R1-R21 (review policy) cannot be enforced via pattern matching |
| qa-web-automation-peruri limited | Requires INADigital internal repo + test data sheet + staging access |
| Frontend rules limited | QA-FE-001 to 005 have no frontend consumer in GitLab |
| DO NOT merge test MRs | Test MRs are always closed unmerged after validation |
| DO NOT touch developer MRs | Test MRs are new MRs specifically for testing |

### Mapping to Templates & References

| Skill Component | Template/Reference | Location |
|-----------------|-------------------|----------|
| Test plan | `QA-SKILLS-TEST-PLAN.md` | `test/` |
| Rule checklist | `RULE-TEST-CHECKLIST.md` | `test/` |
| Test results | `TEST-RESULTS.md` | `test/` |
| Rules registry | `rules/README.md` | `rules/` |
| Skills registry | `README.md` | Root repo |
| Consumer repo (MR test) | `inadigital-web-test-automation-playwright` | Git provider |
| Product knowledge test | `test/product-knowledge-test.md` | `test/` |
| Product knowledge test report | `test/product-knowledge-test-report.md` | `test/` |

## References

- [QA-SKILLS-TEST-PLAN.md](../../test/QA-SKILLS-TEST-PLAN.md) - Testing plan per skill
- [RULE-TEST-CHECKLIST.md](../../test/RULE-TEST-CHECKLIST.md) - Testing checklist per rule
- [Rules Documentation](../../rules/README.md) - Complete list of rules
- [Skills Documentation](../../README.md) - Complete list of skills

## Changelog

- **v1.2.1** (2026-12-13) - Create missing test/TEST-RESULTS.md
  - test/TEST-RESULTS.md was referenced in v1.2.0 changelog as existing but file was missing
  - Created test/TEST-RESULTS.md with current status summary (13 skills, 47 rules, PARTIAL)
- **v1.2.0** (2026-12-13) - Phase 2 review fixes
  - Remove contradictory validated_by from frontmatter (status: Partial, awaiting Samuel validation)
  - Update skill count: 11 → 13 (added document-classifier, product-knowledge)
  - Update rule count: 25 → 47 (per RULE-TEST-CHECKLIST.md summary)
  - Remove "(to be created)" from test/TEST-RESULTS.md references
  - Update status: "Not validated by Samuel" → "Partial — awaiting Samuel validation"
- **v1.1.0** (2026-12-08) - Added workaround methodology for application-level rules
  - Documented workaround for QA-PRD-002, QA-PRD-004, QA-SEC-001..005
  - Explained why AI review cannot detect these rules from test code
  - Referenced [`WORKAROUND-ANALYSIS.md`](../../test/WORKAROUND-ANALYSIS.md) for detailed workaround per rule
  - Clarified gap: SAST enforcement not yet installed
- **v1.0.0** (2026-12-07) - Initial release
  - Testing framework per skill and per rule
  - Loop testing procedure via test MR
  - Testing limitations documentation
  - Progress tracking system
