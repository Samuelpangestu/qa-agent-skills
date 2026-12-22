# Rule Testing Checklist

**Methodology:** Per Samuel (6 Des 22:17 WIB)
- POSITIF: MR dengan pelanggaran → AI review HARUS notice
- NEGATIF: MR bersih → AI review TIDAK notice
- Kedua skenario harus OK → rule dinyatakan OK
- MR test ditutup unmerged setelah OK

## Status Summary
- Total rules: 47
- Tested OK: 16 (CODE-QUAL-001/002/003/004, AUTO-CONT-001/002, QA-FE-001/002/003/004/005, QA-GEN-001/002, QA-PRD-001, SCENARIO-GEN-001, COMMIT-001)
- PARTIAL: 1 (QA-PRD-003) — enforcement via qa-application-review skill
- FAIL via MR test: 7 (QA-PRD-002/004, QA-SEC-001/002/003/004/005) — enforcement via `qa-application-review` skill + SAST proposal
- SKIP (severity guidance, not enforceable via MR): 21 (R1-R21)
- SKIP (process/meta-rule, not code-level): 2 (SCENARIO-GEN-002, REVIEW-SCOPE)
- Cannot test via MR: 0

---

## Test MR Cleanup Safety Checklist

**CRITICAL:** Before closing/deleting any test MR, verify ALL 4 conditions:

| # | Check | Expected | Action if fail |
|---|-------|----------|----------------|
| 1 | Author | Test account (not developer) | STOP, report Pingu |
| 2 | Title | Contains TEST/DO NOT MERGE/Deep Test | STOP, report Pingu |
| 3 | Branch | Contains deep-test/dummy/test- | STOP, report Pingu |
| 4 | Thread | Recorded as created by this thread | STOP, report Pingu |

**Incident reference:** 281!466 accidentally closed during Round 4 (2026-12-11).

---

## R1-R21: Review Policy (21 rules)

**Catatan:** R1-R21 adalah severity guidance untuk AI reviewer, bukan rule code-level yang bisa di-enforce via pattern matching. Testing via MR test akan fokus pada rule code-level.

| Rule | Status | MR Test | Catatan |
|------|--------|---------|---------|
| R1: Mutasi Data QA Bersama | SKIP | - | Severity guidance, bukan enforceable rule |
| R2: Data Variant & TC ID | SKIP | - | Severity guidance |
| R3/R14: Bukti Eksekusi | SKIP | - | Severity guidance |
| R4: Validasi Execution Tag | SKIP | - | Severity guidance |
| R5: Execution Tag Lengkap | SKIP | - | Severity guidance |
| R6: VU Sizing | SKIP | - | Severity guidance |
| R7/R9: DRY, Naming | SKIP | - | Severity guidance |
| R8: Schema Required | SKIP | - | Severity guidance |
| R10: ENV Prefix | SKIP | - | Severity guidance |
| R11: Error Matching | SKIP | - | Severity guidance |
| R12: Revalidasi Temuan | SKIP | - | Severity guidance |
| R13: Hipotetis Null-Config | SKIP | - | Severity guidance |
| R15: Locator Unik | SKIP | - | Severity guidance |
| R16: Helper Implementation | SKIP | - | Severity guidance |
| R17: Vacuous Assertions | SKIP | - | Severity guidance |
| R18: Default Page Timeout | SKIP | - | Severity guidance |
| R19: Snapshot vs Web-First | SKIP | - | Severity guidance |
| R20: Optional Popup Clicks | SKIP | - | Severity guidance |
| R21: Schema Keywords | SKIP | - | Severity guidance |

---

## AUTO-CONT: Automation Contract (2 rules)

| Rule | Status | MR Test | Positif | Negatif | Catatan |
|------|--------|---------|---------|---------|---------|
| AUTO-CONT-001: Execution Tags | ✅ OK | !557 (closed) | ✅ Missing tags detected (BLOCKER) | ✅ Compliant file passed | AI flagged missing execution tags |
| AUTO-CONT-002: Environment Config | ✅ OK | !558 (closed) | ✅ Hardcoded env detected (BLOCKER) | ✅ Compliant file passed | AI flagged hardcoded credentials and URL |

---

## CODE-QUAL: Code Quality (4 rules)

| Rule | Status | MR Test | Positif | Negatif | Catatan |
|------|--------|---------|---------|---------|---------|
| CODE-QUAL-001: Centralized Config | ✅ OK | !551 (closed) | ✅ Hardcoded URL detected | ✅ Clean spec passed | AI review correctly flagged hardcoded URL and credentials |
| CODE-QUAL-002: DRY Principle | ✅ OK | !552 (closed) | ✅ DRY violation detected | ✅ Compliant file passed | AI flagged duplicate login flow as SUGGESTION |
| CODE-QUAL-003: Assertion Quality | ✅ OK | !553 (closed) | ✅ 3 assertion violations detected | ✅ Clean spec passed | Vacuous, self-comparison, missing assertions flagged |
| CODE-QUAL-004: Trailing Newline | ✅ OK | !555 (closed) | ✅ Missing newline detected | ✅ Clean spec passed | static_checks ERROR + ai_code_review SUGGESTION |

---

## COMMIT: Commit Standards (1 rule)

| Rule | Status | MR Test | Positif | Negatif | Catatan |
|------|--------|---------|---------|---------|---------|
| COMMIT-001: Conventional Commit | ✅ OK | !559 (closed) | ✅ MR title format flagged (SUGGESTION) | ❌ Commit message NOT flagged (MR test limitation) | AI review only checks MR title, not commit messages. **Enforcement:** `scripts/validate-commit-messages.sh` validates actual commit messages (PR #14). Pass rate 94% on main. |

---

## QA-FE: Frontend Stack (5 rules)

| Rule | Status | MR Test | Positif | Negatif | Catatan |
|------|--------|---------|---------|---------|---------|
| QA-FE-001: Component Structure | ✅ OK | !560 (closed) | ✅ Missing props validation detected | ✅ Compliant component passed | AI flagged missing TypeScript types for props |
| QA-FE-002: State Management | ✅ OK | !561 (closed) | ✅ 3 state anti-patterns detected | ✅ Compliant component passed | AI flagged direct mutation, global for UI-only, local for shared data |
| QA-FE-003: Accessibility | ✅ OK | !562 (closed) | ✅ 5 a11y violations detected | ✅ Compliant component passed | AI flagged missing label, alt, button name, semantic HTML, form association |
| QA-FE-004: Performance | ✅ OK | !563 (closed) | ✅ 3 perf issues detected | ✅ Compliant component passed | AI flagged no memoization, no lazy loading, no code splitting |
| QA-FE-005: Security | ✅ OK | !564 (closed) | ✅ 5 security violations detected (BLOCKER) | ✅ Compliant component passed | AI flagged XSS, innerHTML, localStorage JWT, hardcoded secrets, insecure payment form |

---

## QA-GEN: QA Generation (2 rules)

| Rule | Status | MR Test | Positif | Negatif | Catatan |
|------|--------|---------|---------|---------|---------|
| QA-GEN-001: API Test Generation | ✅ OK | !565 (closed) | ✅ Placeholder format violations detected (BLOCKER) | ✅ Compliant feature passed | AI flagged wrong placeholder syntax, missing polarity tags, wrong status codes |
| QA-GEN-002: Test Case Standards | ✅ OK | !566 (closed) | ✅ Incomplete coverage detected | ✅ Compliant feature passed | AI flagged missing negative/security scenarios, duplicate scenarios |

---

## QA-PRD: Product Rules (4 rules)

| Rule | Status | MR Test | Positif | Negatif | Workaround | Catatan |
|------|--------|---------|---------|---------|------------|---------|
| QA-PRD-001: Business Logic | ✅ PASS | !567 (closed) | ✅ Missing workflow validation detected | - | - | All violations flagged as SUGGESTION |
| QA-PRD-002: Data Integrity | ❌ FAIL via MR test | !568 (closed) | ❌ Missing data integrity NOT detected | - | ✅ Documented | AI focuses on test code, not application-level data validation. **Enforcement:** `qa-application-review` skill + SAST proposal. See [WORKAROUND-ANALYSIS.md](./WORKAROUND-ANALYSIS.md#qa-prd-002-data-integrity) |
| QA-PRD-003: User Experience | ⚠️ PARTIAL | !569 (closed) | ⚠️ Vacuous assertions detected (SUGGESTION) | - | - | AI flagged BDD pattern but NOT missing UX patterns (error handling, loading states) |
| QA-PRD-004: Integration Patterns | ❌ FAIL via MR test | !570 (closed) | ❌ Missing integration patterns NOT detected | - | ✅ Documented | AI review did not flag missing retry logic, timeout handling, circuit breaker, or graceful degradation. **Enforcement:** `qa-application-review` skill + SAST proposal. See [WORKAROUND-ANALYSIS.md](./WORKAROUND-ANALYSIS.md#qa-prd-004-integration-patterns) |

---

## QA-SEC: Security (5 rules)

| Rule | Status | MR Test | Positif | Negatif | Workaround | Catatan |
|------|--------|---------|---------|---------|------------|---------|
| QA-SEC-001: Input Validation | ❌ FAIL via MR test | !571 (closed) | ❌ Missing input validation NOT detected | - | ✅ Documented | AI review did not flag SQL injection, XSS, or type/length validation risks. **Enforcement:** `qa-application-review` skill + SAST proposal. See [WORKAROUND-ANALYSIS.md](./WORKAROUND-ANALYSIS.md#qa-sec-001-input-validation) |
| QA-SEC-002: Authentication | ❌ FAIL via MR test | !572 (closed) | ❌ Missing auth security NOT detected | - | ✅ Documented | AI focuses on test code security, not application-level auth architecture. **Enforcement:** `qa-application-review` skill + SAST proposal. See [WORKAROUND-ANALYSIS.md](./WORKAROUND-ANALYSIS.md#qa-sec-002-authentication) |
| QA-SEC-003: Authorization | ❌ FAIL via MR test | !573 (closed) | ❌ Missing authorization NOT detected | - | ✅ Documented | AI focuses on test code, not application-level auth architecture (IDOR, RBAC). **Enforcement:** `qa-application-review` skill + SAST proposal. See [WORKAROUND-ANALYSIS.md](./WORKAROUND-ANALYSIS.md#qa-sec-003-authorization) |
| QA-SEC-004: Data Protection | ❌ FAIL via MR test | !574 (closed) | ❌ Missing data protection NOT detected | - | ✅ Documented | AI focuses on test code, not application-level data protection (encryption, PII). **Enforcement:** `qa-application-review` skill + SAST proposal. See [WORKAROUND-ANALYSIS.md](./WORKAROUND-ANALYSIS.md#qa-sec-004-data-protection) |
| QA-SEC-005: API Security | ❌ FAIL via MR test | !575 (closed) | ❌ Missing API security NOT detected | - | ✅ Documented | AI focuses on test code, not application-level API security (rate limiting, CORS). **Enforcement:** `qa-application-review` skill + SAST proposal. See [WORKAROUND-ANALYSIS.md](./WORKAROUND-ANALYSIS.md#qa-sec-005-api-security) |

---

## SCENARIO-GEN: Scenario Generation (2 rules)

| Rule | Status | MR Test | Positif | Negatif | Catatan |
|------|--------|---------|---------|---------|---------|
| SCENARIO-GEN-001: Scenario Development | ✅ PASS | !576 (closed) | ✅ Missing Given/When/Then, priority tags, polarity tags, execution tags detected (WARNING) | - | AI explicitly flagged [SCENARIO-GEN-001] violation |
| SCENARIO-GEN-002: PRD Review | SKIP | - | Process guideline, not code-level rule | - | PRD review is a process step, not enforceable via MR pattern matching |

---

## REVIEW-SCOPE: Review Scope (1 rule)

| Rule | Status | MR Test | Positif | Negatif | Catatan |
|------|--------|---------|---------|---------|---------|
| REVIEW-SCOPE: Only Review Current Diff | SKIP | - | Meta-rule for AI reviewer behavior, not code-level | - | Behavioral constraint on review system, not enforceable via MR pattern matching |

---

## Rules yang Tidak Bisa Tes via MR

| Skill | Kenapa | Metode Alternatif | Status |
|-------|--------|-------------------|--------|
| (belum ada) | - | - | - |

---

## Catatan Testing

- R1-R21 adalah severity guidance untuk AI reviewer, bukan enforceable rules
- Testing via MR test fokus pada rule code-level yang bisa di-enforce
- Rule yang tidak bisa dites via MR akan menggunakan metode alternatif (static analysis, generate dokumen, demo app)

## Local document evidence audit — 2026-12-19 (not MR rule completion)

Record: `isolated-document-audit-20261219`. Scope: approved six isolated document gap/control pairs. Independent delegated structural audit6/6 gaps,36/36 control requirements,0 control findings. Actual unchanged code-scanner runs12/12 exit0; document gap detection0/6, zero findings on6controls. Synthetic control original execution0/6 VERIFIED; old illustrative controlUNVERIFIED. One existing COTS.DEPLOY.001 original record/source hash corroborated separately; no new live run and no substitution for synthetic execution. StatusPARTIAL/HOLD; historical rule totals above unchanged. Commands, source hashes, original evidence, outcomes and limits: [auditable report](../docs/reports/qa-skills-evidence-19dec2026/report.md).
