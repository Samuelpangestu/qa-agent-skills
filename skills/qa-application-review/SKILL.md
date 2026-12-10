---
name: qa-application-review
description: Validate application-level QA rules (QA-PRD-002/004, QA-SEC-001..005) via static analysis patterns. Use when reviewing application code repositories for compliance with data integrity, integration patterns, input validation, authentication, authorization, data protection, and API security rules. Not for test code review — use ai-review-compliance for that.
category: security
version: 1.0.0
author: Samuel Pangestu
license: MIT
status: Belum divalidasi Samuel
priority: Belum ditentukan
validated_by: Samuel
---

# QA Application Review

Validate application-level QA rules that cannot be enforced via MR test. These rules require analysis of application code, not test code.

## Tujuan

- Enforce 7 FAIL rules (QA-PRD-002/004, QA-SEC-001..005) via agent-executable patterns
- Provide static analysis methodology when SAST tools are not available
- Generate compliance reports with PASS/FAIL per sub-rule
- Bridge gap until SAST tools (SonarQube, Semgrep) are installed

## Kapan Dipakai

- Saat perlu review application code untuk compliance dengan QA-PRD-002/004 dan QA-SEC-001..005
- Saat perlu validasi data integrity, input validation, authentication, authorization, data protection, API security
- Saat SAST tools belum tersedia dan perlu static analysis manual

## Kapan TIDAK Dipakai

- Saat perlu review test code — gunakan `ai-review-compliance`
- Saat perlu generate dokumen (Test Plan, SIT Report, UAT) — gunakan `test-plan-doc`, `test-reporting`, atau `uat-doc`
- Saat perlu generate skenario QATM — gunakan `qatm-content-generator`
- Saat perlu validasi skill lain — gunakan `qa-skills-testing`

## Ruang Lingkup

This skill covers:
- QA-PRD-002: Data Integrity (FK constraints, cascade rules, transactions)
- QA-PRD-003: User Experience (error handling, loading states, empty states, feedback)
- QA-PRD-004: Integration Patterns (retry, timeout, circuit breaker)
- QA-SEC-001: Input Validation (SQL injection, XSS, parameterized queries)
- QA-SEC-002: Authentication (password hashing, session management, JWT)
- QA-SEC-003: Authorization (RBAC, IDOR prevention, least privilege)
- QA-SEC-004: Data Protection (encryption, PII masking, TLS)
- QA-SEC-005: API Security (rate limiting, CORS, security headers)

## Langkah Kerja

1. **Identifikasi Scope** — Tentukan repository dan file yang akan di-review
2. **Pilih Rule yang Relevan** — QA-PRD-002/004 dan/atau QA-SEC-001..005
3. **Jalankan Static Analysis** — Gunakan grep/regex patterns dari Metodologi
4. **Dokumentasi Temuan** — Catat PASS/FAIL per sub-rule dengan evidence
5. **Buat Laporan Compliance** — Format: rule, status, evidence, rekomendasi
6. **Berikan Rekomendasi Perbaikan** — Sertakan code example untuk fix

## Metodologi

### 1. Pattern-Based Static Analysis

For each rule, use grep/regex/AST patterns to detect violations:

**QA-PRD-002: Data Integrity**
```bash
# Check for FK constraints in SQL files
grep -r "FOREIGN KEY" --include="*.sql" src/
grep -r "ON DELETE" --include="*.sql" src/

# Check for transactions in application code
grep -r "beginTransaction\|BEGIN TRANSACTION\|@Transactional" --include="*.ts" --include="*.js" --include="*.java" src/
grep -r "commit\|rollback" --include="*.ts" --include="*.js" --include="*.java" src/

# Check for data validation
grep -r "validate\|isValid\|schema.validate" --include="*.ts" --include="*.js" src/
```

**QA-PRD-004: Integration Patterns**
```bash
# Check for retry logic
grep -r "retry\|Retry\|exponential.*backoff" --include="*.ts" --include="*.js" src/

# Check for timeout configuration
grep -r "timeout\|AbortController\|setTimeout" --include="*.ts" --include="*.js" src/

# Check for circuit breaker
grep -r "CircuitBreaker\|circuit.*breaker" --include="*.ts" --include="*.js" src/

# Check for graceful degradation
grep -r "fallback\|cache\|default.*value" --include="*.ts" --include="*.js" src/
```

**QA-SEC-001: Input Validation**
```bash
# Check for SQL injection vulnerabilities
grep -rE "SELECT.*\+.*req\.|INSERT.*\+.*req\.|UPDATE.*\+.*req\." --include="*.ts" --include="*.js" --include="*.java" src/
grep -rE "f\"SELECT.*\{|f\"INSERT.*\{" --include="*.py" src/

# Check for parameterized queries
grep -rE "query\(\".*\?\"|query\(\".*:.*\"|prepareStatement" --include="*.ts" --include="*.js" --include="*.java" src/

# Check for XSS vulnerabilities
grep -rE "innerHTML|outerHTML|document\.write" --include="*.ts" --include="*.js" src/
grep -rE "res\.send\(.*req\.|res\.send\(.*\$\{" --include="*.ts" --include="*.js" src/

# Check for input validation
grep -rE "validate|isValid|schema\.validate|Joi\.|Zod\." --include="*.ts" --include="*.js" src/
```

**QA-SEC-002: Authentication**
```bash
# Check for password hashing
grep -rE "bcrypt|argon2|pbkdf2|scrypt" --include="*.ts" --include="*.js" --include="*.java" src/

# Check for plain text password storage (VIOLATION)
grep -rE "password.*=.*req\.body|INSERT.*password.*VALUES.*\?" --include="*.ts" --include="*.js" src/

# Check for session configuration
grep -rE "secure:.*true|httpOnly:.*true|sameSite:.*strict" --include="*.ts" --include="*.js" src/

# Check for JWT security
grep -rE "jwt\.sign|jwt\.verify|expiresIn|issuer|audience" --include="*.ts" --include="*.js" src/
```

**QA-SEC-003: Authorization**
```bash
# Check for authorization middleware
grep -rE "requirePermission|requireRole|authorize|@PreAuthorize" --include="*.ts" --include="*.js" --include="*.java" src/

# Check for resource ownership validation
grep -rE "user_id.*===.*current_user|resource\.owner.*===|checkOwnership" --include="*.ts" --include="*.js" src/

# Check for RBAC implementation
grep -rE "role.*permission|RBAC|access.*control" --include="*.ts" --include="*.js" src/
```

**QA-SEC-004: Data Protection**
```bash
# Check for encryption at rest
grep -rE "AES|crypto\.createCipher|pgcrypto|encrypted" --include="*.ts" --include="*.js" --include="*.java" src/

# Check for TLS/HTTPS
grep -rE "https:|tls:|ssl:" --include="*.ts" --include="*.js" src/

# Check for PII masking in logs
grep -rE "mask|redact|sanitize.*log" --include="*.ts" --include="*.js" src/

# Check for sensitive data in logs (VIOLATION)
grep -rE "console\.log.*password|console\.log.*credit.*card|logger\.info.*ssn" --include="*.ts" --include="*.js" src/
```

**QA-SEC-005: API Security**
```bash
# Check for rate limiting
grep -rE "rate.*limit|RateLimiter|express-rate-limit|throttle" --include="*.ts" --include="*.js" src/

# Check for CORS configuration
grep -rE "cors\(|CORS|allowedOrigins|Access-Control" --include="*.ts" --include="*.js" src/

# Check for security headers
grep -rE "X-Frame-Options|X-Content-Type-Options|Content-Security-Policy|Strict-Transport-Security" --include="*.ts" --include="*.js" src/

# Check for JWT expiration
grep -rE "expiresIn|exp:|jwt.*expire" --include="*.ts" --include="*.js" src/
```

### 2. Compliance Report Generation

After running patterns, generate compliance report:

```markdown
# QA Application Review Report

**Repository:** [repo-name]
**Date:** [YYYY-MM-DD]
**Rules Version:** qa-agent-skills v0.7.0

## Summary

| Rule | Status | Findings | Severity |
|------|--------|----------|----------|
| QA-PRD-002 | ✅ PASS / ❌ FAIL | 0 violations | - |
| QA-PRD-004 | ✅ PASS / ❌ FAIL | 2 violations | WARNING |
| QA-SEC-001 | ✅ PASS / ❌ FAIL | 1 violation | BLOCKER |
| QA-SEC-002 | ✅ PASS / ❌ FAIL | 0 violations | - |
| QA-SEC-003 | ✅ PASS / ❌ FAIL | 0 violations | - |
| QA-SEC-004 | ✅ PASS / ❌ FAIL | 0 violations | - |
| QA-SEC-005 | ✅ PASS / ❌ FAIL | 0 violations | - |

## Detailed Findings

### QA-SEC-001: Input Validation

**Finding 1:** SQL injection vulnerability in `src/api/users.ts:42`
```typescript
// VIOLATION: String concatenation in SQL query
const query = `SELECT * FROM users WHERE id = ${req.params.id}`;
```

**Recommendation:** Use parameterized query
```typescript
const query = "SELECT * FROM users WHERE id = ?";
db.query(query, [req.params.id]);
```

## Conclusion

**Overall Status:** ❌ FAIL (1 BLOCKER, 2 WARNING)

**Action Required:**
- Fix SQL injection vulnerability (BLOCKER)
- Add retry logic to external API calls (WARNING)
- Add timeout configuration to HTTP client (WARNING)
```

### 3. Integration with CI/CD

When SAST tools are not available, use this skill as a pre-MR check:

```yaml
# .gitlab-ci.yml
qa-application-review:
  stage: test
  script:
    - ./scripts/validate-qa-prd-rules.sh
    - ./scripts/validate-qa-sec-rules.sh
  artifacts:
    reports:
      qa-review: qa-application-review-report.md
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
```

## Detail Skill

### Siapa Pengguna

| Pengguna | Fungsi skill ini untuk mereka |
|----------|------------------------------|
| QA Engineer | Validate application code for QA-PRD/SEC compliance |
| Developer | Self-check application code before MR |
| Agent (autonomous) | Generate compliance reports for application repos |
| Security Team | Audit application security patterns |

### Input — Apa yang Dibutuhkan

| Input | Wajib/Opsional | Sumber |
|-------|---------------|--------|
| Application code repository | Wajib | Git provider |
| Source code directory | Wajib | `src/`, `app/`, `lib/` |
| Database schema files | Opsional | `migrations/`, `schema.sql` |
| Configuration files | Opsional | `config/`, `.env.example` |

### Workflow — Langkah Detail

1. **Clone repository** (if not already cloned)
2. **Identify source directory** (`src/`, `app/`, `lib/`)
3. **Run pattern checks** for each rule (QA-PRD-002/004, QA-SEC-001..005)
4. **Collect findings** (file path, line number, violation description)
5. **Generate compliance report** (PASS/FAIL per rule, detailed findings)
6. **Post report** to MR or save as artifact

### Output — Apa yang Dihasilkan

| Output | Format |
|--------|--------|
| Compliance report | Markdown (qa-application-review-report.md) |
| Findings list | File path, line number, violation, severity |
| Recommendations | Code snippets showing correct patterns |
| Overall status | ✅ PASS or ❌ FAIL |

### Contoh Hasil

**Compliance report:**
```markdown
# QA Application Review Report

**Repository:** qa/inadigital-web-test-automation-playwright
**Date:** 2026-12-08
**Rules Version:** qa-agent-skills v0.7.0

## Summary

| Rule | Status | Findings |
|------|--------|----------|
| QA-PRD-002 | ✅ PASS | 0 violations |
| QA-PRD-004 | ❌ FAIL | 2 violations (missing retry, timeout) |
| QA-SEC-001 | ✅ PASS | 0 violations |
| QA-SEC-002 | ✅ PASS | 0 violations |
| QA-SEC-003 | ✅ PASS | 0 violations |
| QA-SEC-004 | ✅ PASS | 0 violations |
| QA-SEC-005 | ✅ PASS | 0 violations |

## Detailed Findings

### QA-PRD-004: Integration Patterns

**Finding 1:** Missing retry logic in `src/api/external.ts:15`
```typescript
// VIOLATION: No retry logic for external API call
const response = await fetch('https://api.example.com/data');
```

**Recommendation:** Add retry logic
```typescript
const response = await retry(async () => {
  return await fetch('https://api.example.com/data');
}, { retries: 3, backoff: 'exponential' });
```

**Finding 2:** Missing timeout configuration in `src/api/client.ts:8`
```typescript
// VIOLATION: No timeout configuration
const response = await fetch(url);
```

**Recommendation:** Add timeout
```typescript
const controller = new AbortController();
setTimeout(() => controller.abort(), 5000);
const response = await fetch(url, { signal: controller.signal });
```

## Conclusion

**Overall Status:** ❌ FAIL (2 WARNING)

**Action Required:**
- Add retry logic to external API calls
- Add timeout configuration to HTTP client
```

### Batasan

| Batasan | Keterangan |
|---------|-----------|
| Pattern-based only | Cannot detect all violations (e.g., complex business logic) |
| False positives possible | May flag safe code as violation |
| Requires application code | Cannot validate from test code alone |
| No runtime validation | Only static analysis, not dynamic testing |
| SAST tools recommended | This skill is a workaround until SAST is installed |

### Pemetaan ke Template & Referensi

| Komponen Skill | Template/Referensi | Lokasi |
|---------------|-------------------|--------|
| Rule definitions | `rules/product-rules/*.md`, `rules/security-privacy/*.md` | `rules/` |
| Workaround analysis | `WORKAROUND-ANALYSIS.md` | `test/` |
| SAST implementation | `SAST-IMPLEMENTATION.md` | `docs/` |
| Validation scripts | `scripts/validate-qa-prd-rules.sh`, `scripts/validate-qa-sec-rules.sh` | `scripts/` |

## Referensi

- [WORKAROUND-ANALYSIS.md](../../test/WORKAROUND-ANALYSIS.md) - Workaround methodology per rule
- [SAST-IMPLEMENTATION.md](../../docs/SAST-IMPLEMENTATION.md) - SAST tool installation plan
- [rules/product-rules/data-integrity.md](../../rules/product-rules/data-integrity.md) - QA-PRD-002
- [rules/product-rules/integration-patterns.md](../../rules/product-rules/integration-patterns.md) - QA-PRD-004
- [rules/security-privacy/input-validation.md](../../rules/security-privacy/input-validation.md) - QA-SEC-001
- [rules/security-privacy/authentication.md](../../rules/security-privacy/authentication.md) - QA-SEC-002
- [rules/security-privacy/authorization.md](../../rules/security-privacy/authorization.md) - QA-SEC-003
- [rules/security-privacy/data-protection.md](../../rules/security-privacy/data-protection.md) - QA-SEC-004
- [rules/security-privacy/api-security.md](../../rules/security-privacy/api-security.md) - QA-SEC-005

## Changelog

- **v1.0.0** (2026-12-08) - Initial release
  - Agent-executable patterns for 7 FAIL rules
  - Static analysis methodology (grep/regex/AST)
  - Compliance report template
  - CI/CD integration guide
  - Bridge gap until SAST tools are installed
