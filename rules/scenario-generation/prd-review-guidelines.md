---
id: SCENARIO-GEN-002
title: "PRD Review Guidelines"
category: scenario-generation
severity: BLOCKER
domains: api, web
public: true
last_updated: 2026-12-03
source: qa-engineering-productivity-platform/src/lib/prd-review-service.ts
---

# SCENARIO-GEN-002: PRD Review Guidelines

## Deskripsi

Guidelines untuk review PRD (Product Requirements Document) sebelum generate test scenarios. PRD review adalah gerbang wajib sebelum publish ke QATM.

## Kapan Berlaku

- Sebelum generate test scenarios dari PRD
- Saat review kesiapan PRD untuk testing
- Saat memvalidasi completeness dan testability dari requirements

## Cara Patuh

### 1. Review Checklist

**WAJIB:** Review PRD harus mencakup aspek-aspek berikut:

#### A. Decision
- Apakah PRD sudah siap untuk generate scenarios?
- Apakah ada blockers yang harus diselesaikan dulu?

#### B. Blockers
- Requirements yang tidak jelas atau ambigu
- Missing acceptance criteria
- Missing user stories atau use cases
- Contradictions antar requirements

#### C. Rule Gaps
- Business rules yang tidak didefinisikan dengan jelas
- Missing validation rules
- Missing error handling scenarios
- Missing edge cases

#### D. Missing/Unclear
- Missing user roles dan permissions
- Missing data formats dan constraints
- Missing API contracts (untuk API testing)
- Missing UI flows (untuk UI testing)

#### E. Risks
- High-risk areas yang butuh extra coverage
- Security-sensitive areas
- Payment/transaction flows
- Data privacy/PII handling

#### F. Testability Notes
- Apakah requirements bisa di-test secara otomatis?
- Apakah ada dependencies yang perlu di-mock?
- Apakah ada data requirements yang perlu disiapkan?

#### G. Recommendations
- Saran untuk improve PRD clarity
- Saran untuk add missing scenarios
- Saran untuk prioritize testing areas

### 2. Specific Checks

#### Authentication & Access Control
- [ ] User roles didefinisikan dengan jelas
- [ ] Permission matrix tersedia
- [ ] Authentication flow dijelaskan
- [ ] Authorization rules untuk setiap endpoint/feature

#### Input Validation
- [ ] Required fields didefinisikan
- [ ] Data formats specified (email, phone, date, dll)
- [ ] Validation rules (min/max length, pattern, range)
- [ ] Error messages untuk invalid input

#### Data Format
- [ ] Request/response schemas (untuk API)
- [ ] Data types dan constraints
- [ ] Optional vs required fields
- [ ] Default values

#### Rate Limiting
- [ ] Rate limit rules didefinisikan
- [ ] Error handling untuk rate limit exceeded
- [ ] Retry mechanisms

#### Boundary Values
- [ ] Minimum dan maximum values untuk numeric fields
- [ ] Minimum dan maximum length untuk string fields
- [ ] Date ranges dan constraints

#### Error Handling
- [ ] Error codes dan messages
- [ ] HTTP status codes (untuk API)
- [ ] Error scenarios dan expected behavior
- [ ] Retry/fallback mechanisms

#### Response/Status Code Contract
- [ ] Success response format
- [ ] Error response format
- [ ] Status codes untuk setiap scenario
- [ ] Response headers

#### Sensitive Data Masking
- [ ] PII fields yang perlu di-mask
- [ ] Masking rules (partial/full mask)
- [ ] Logging restrictions untuk sensitive data

#### Form Validation (UI)
- [ ] Field validation rules
- [ ] Form submission validation
- [ ] Real-time validation vs on-submit validation
- [ ] Error message display

#### User Flow
- [ ] User journey dari start to finish
- [ ] Branching logic (if/else scenarios)
- [ ] Error recovery flows
- [ ] Success/failure paths

#### Responsive Behavior (UI)
- [ ] Breakpoints untuk different screen sizes
- [ ] Mobile vs desktop behavior
- [ ] Touch vs click interactions

#### Accessibility (UI)
- [ ] WCAG compliance level
- [ ] Keyboard navigation
- [ ] Screen reader compatibility
- [ ] Color contrast requirements

#### File Upload Validation
- [ ] Allowed file types
- [ ] Maximum file size
- [ ] File name sanitization
- [ ] Virus scanning requirements

#### Severity Mapping
- [ ] Priority definitions (Critical/High/Medium/Low/Lowest)
- [ ] Severity untuk setiap scenario type
- [ ] Risk-based testing approach

#### Positive/Negative/Edge Coverage
- [ ] Positive scenarios untuk setiap AC
- [ ] Negative scenarios untuk validation rules
- [ ] Edge cases untuk boundary values

#### Security Coverage
- [ ] Authentication scenarios
- [ ] Authorization scenarios
- [ ] Input sanitization
- [ ] SQL injection prevention
- [ ] XSS prevention
- [ ] CSRF protection

#### Traceability
- [ ] AC/UC/User Story IDs
- [ ] Mapping dari requirements ke scenarios
- [ ] Coverage matrix

### 3. Output Format

**STANDAR:** Hasil review PRD harus dalam format terstruktur:

```json
{
  "decision": "READY | NOT_READY | CONDITIONAL",
  "blockers": [
    {
      "issue": "Description of blocker",
      "evidence": "Where in PRD this was found",
      "example": "Example of the problem",
      "recommendation": "How to fix"
    }
  ],
  "criticalIssues": [
    {
      "issue": "Description of critical issue",
      "severity": "Critical | High",
      "evidence": "Where in PRD this was found",
      "recommendation": "How to fix"
    }
  ],
  "ruleGaps": [
    {
      "gap": "Description of missing rule",
      "impact": "What scenarios cannot be generated",
      "recommendation": "What to add to PRD"
    }
  ],
  "missing": [
    {
      "item": "What is missing",
      "category": "Authentication | Validation | Error Handling | etc",
      "recommendation": "What to add"
    }
  ],
  "risks": [
    {
      "risk": "Description of risk",
      "severity": "Critical | High | Medium",
      "mitigation": "How to address in testing"
    }
  ],
  "testabilityNotes": [
    {
      "note": "Testability concern",
      "recommendation": "How to make it more testable"
    }
  ],
  "recommendations": [
    {
      "recommendation": "Improvement suggestion",
      "priority": "P0 | P1 | P2",
      "rationale": "Why this is important"
    }
  ]
}
```

### 4. Decision Criteria

**READY:** PRD siap untuk generate scenarios
- Semua AC memiliki expected behavior yang jelas
- User roles dan permissions didefinisikan
- Validation rules tersedia
- Error handling scenarios dijelaskan
- API contracts (jika ada) lengkap

**NOT_READY:** PRD belum siap, ada blockers
- Missing critical acceptance criteria
- Ambiguous requirements yang tidak bisa di-test
- Contradictions antar requirements
- Missing user roles/permissions untuk critical flows

**CONDITIONAL:** PRD bisa di-generate dengan catatan
- Beberapa areas masih unclear tapi bisa di-workaround
- Non-critical information missing tapi bisa di-assume
- Recommendations untuk improve PRD tapi tidak block testing

### 5. Recommendation Priority

**P0 (Critical):** Harus diselesaikan sebelum generate scenarios
- Missing acceptance criteria untuk critical flows
- Ambiguous requirements yang bisa menyebabkan salah interpretasi
- Contradictions antar requirements

**P1 (High):** Sebaiknya diselesaikan sebelum generate scenarios
- Missing validation rules
- Missing error handling scenarios
- Incomplete API contracts

**P2 (Medium):** Bisa di-generate dulu, improve later
- Missing edge cases
- Incomplete documentation
- Minor ambiguities

## Contoh Review Output

```json
{
  "decision": "CONDITIONAL",
  "blockers": [],
  "criticalIssues": [
    {
      "issue": "Missing validation rules for password field",
      "severity": "High",
      "evidence": "AC-001: User Registration",
      "recommendation": "Add password complexity requirements (min 8 chars, 1 uppercase, 1 number, 1 special char)"
    }
  ],
  "ruleGaps": [
    {
      "gap": "No error handling defined for duplicate email registration",
      "impact": "Cannot generate negative scenario for duplicate email",
      "recommendation": "Add error code and message for duplicate email (e.g., 409 Conflict, 'Email already registered')"
    }
  ],
  "missing": [
    {
      "item": "Rate limiting rules for login endpoint",
      "category": "Security",
      "recommendation": "Define rate limit (e.g., 5 attempts per minute) and error response (429 Too Many Requests)"
    }
  ],
  "risks": [
    {
      "risk": "Payment flow has no rollback mechanism defined",
      "severity": "Critical",
      "mitigation": "Add test scenarios for payment failure and rollback. Clarify with product team about expected behavior."
    }
  ],
  "testabilityNotes": [
    {
      "note": "Third-party API integration has no sandbox environment",
      "recommendation": "Create mock service for third-party API responses in test environment"
    }
  ],
  "recommendations": [
    {
      "recommendation": "Add boundary values for file upload size",
      "priority": "P1",
      "rationale": "Current PRD only says 'max 10MB' but doesn't specify error handling for files > 10MB"
    },
    {
      "recommendation": "Clarify user session timeout behavior",
      "priority": "P2",
      "rationale": "PRD mentions 'session expires' but doesn't specify timeout duration or redirect behavior"
    }
  ]
}
```

## Severity

| Violation | Severity |
|-----------|----------|
| Tidak review PRD sebelum generate scenarios | BLOCKER |
| Generate scenarios dari PRD yang NOT_READY | BLOCKER |
| Skip critical issues dari review | WARNING |
| Tidak dokumentasi review output | WARNING |
| Tidak follow up recommendations | SUGGESTION |

## Referensi

- [QA Platform PRD Review Service](https://gitlab.inadigital.co.id/qa/website-internal/qa-engineering-productivity-platform/-/blob/main/src/lib/prd-review-service.ts)
- [QATM Documentation](https://qa-platform.inadigital.co.id/docs/qatm)
- [PRD Template](https://qa-platform.inadigital.co.id/templates/prd-template.md)
