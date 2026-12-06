# Rule Testing Checklist

**Methodology:** Per Samuel (6 Des 22:17 WIB)
- POSITIF: MR dengan pelanggaran → AI review HARUS notice
- NEGATIF: MR bersih → AI review TIDAK notice
- Kedua skenario harus OK → rule dinyatakan OK
- MR test ditutup unmerged setelah OK

## Status Summary
- Total rules: 47
- Tested OK: 0
- Tested NOT OK: 0
- Pending: 47
- Cannot test via MR: 0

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
| AUTO-CONT-001: Execution Tags | PENDING | - | - | - | Tag pattern @scope-env |
| AUTO-CONT-002: Environment Config | PENDING | - | - | - | ENV variable pattern |

---

## CODE-QUAL: Code Quality (4 rules)

| Rule | Status | MR Test | Positif | Negatif | Catatan |
|------|--------|---------|---------|---------|---------|
| CODE-QUAL-001: Centralized Config | ✅ OK | !551 (closed) | ✅ Hardcoded URL detected | ✅ Clean spec passed | AI review correctly flagged hardcoded URL and credentials |
| CODE-QUAL-002: DRY Principle | PENDING | - | - | - | No repeated boilerplate |
| CODE-QUAL-003: Assertion Quality | PENDING | - | - | - | Meaningful assertions |
| CODE-QUAL-004: Trailing Newline | PENDING | - | - | - | File ends with \n (POSIX standard) |

---

## COMMIT: Commit Standards (1 rule)

| Rule | Status | MR Test | Positif | Negatif | Catatan |
|------|--------|---------|---------|---------|---------|
| COMMIT-001: Conventional Commit | PENDING | - | - | - | Commit message format |

---

## QA-FE: Frontend Stack (5 rules)

| Rule | Status | MR Test | Positif | Negatif | Catatan |
|------|--------|---------|---------|---------|---------|
| QA-FE-001: Component Structure | PENDING | - | - | - | React component patterns |
| QA-FE-002: State Management | PENDING | - | - | - | State management patterns |
| QA-FE-003: Accessibility | PENDING | - | - | - | ARIA labels, keyboard nav |
| QA-FE-004: Performance | PENDING | - | - | - | Memoization, lazy loading |
| QA-FE-005: Security | PENDING | - | - | - | XSS prevention, CSP |

---

## QA-GEN: QA Generation (2 rules)

| Rule | Status | MR Test | Positif | Negatif | Catatan |
|------|--------|---------|---------|---------|---------|
| QA-GEN-001: API Test Generation | PENDING | - | - | - | API test patterns |
| QA-GEN-002: Test Case Standards | PENDING | - | - | - | Test case structure |

---

## QA-PRD: Product Rules (4 rules)

| Rule | Status | MR Test | Positif | Negatif | Catatan |
|------|--------|---------|---------|---------|---------|
| QA-PRD-001: Business Logic | PENDING | - | - | - | Business rule validation |
| QA-PRD-002: Data Integrity | PENDING | - | - | - | Data validation |
| QA-PRD-003: User Experience | PENDING | - | - | - | UX patterns |
| QA-PRD-004: Integration Patterns | PENDING | - | - | - | Integration patterns |

---

## QA-SEC: Security (5 rules)

| Rule | Status | MR Test | Positif | Negatif | Catatan |
|------|--------|---------|---------|---------|---------|
| QA-SEC-001: Input Validation | PENDING | - | - | - | Input sanitization |
| QA-SEC-002: Authentication | PENDING | - | - | - | Auth patterns |
| QA-SEC-003: Authorization | PENDING | - | - | - | Access control |
| QA-SEC-004: Data Protection | PENDING | - | - | - | Encryption, secrets |
| QA-SEC-005: API Security | PENDING | - | - | - | API security patterns |

---

## SCENARIO-GEN: Scenario Generation (2 rules)

| Rule | Status | MR Test | Positif | Negatif | Catatan |
|------|--------|---------|---------|---------|---------|
| SCENARIO-GEN-001: Scenario Development | PENDING | - | - | - | Scenario structure |
| SCENARIO-GEN-002: PRD Review | PENDING | - | - | - | PRD review guidelines |

---

## REVIEW-SCOPE: Review Scope (1 rule)

| Rule | Status | MR Test | Positif | Negatif | Catatan |
|------|--------|---------|---------|---------|---------|
| REVIEW-SCOPE: Only Review Current Diff | PENDING | - | - | - | Review only changed files |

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
