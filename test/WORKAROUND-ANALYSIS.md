# Workaround Analysis: 7 FAIL Rules

**Version:** 1.0.0  
**Date:** 2026-12-08  
**Status:** Documented workarounds for rules that cannot be validated via MR test

## Executive Summary

7 rules failed MR-based testing because AI review focuses on **test code quality**, not **application-level architecture**. These rules require validation at the application layer, not the test layer. This document provides explicit workarounds per rule: why MR test is insufficient, alternative agent methods, inputs, steps, evidence, PASS/FAIL criteria, and limitations.

**FAIL Rules:**
- QA-PRD-002: Data Integrity
- QA-PRD-004: Integration Patterns
- QA-SEC-001: Input Validation
- QA-SEC-002: Authentication
- QA-SEC-003: Authorization
- QA-SEC-004: Data Protection
- QA-SEC-005: API Security

---

## Why MR Test Failed

AI review tools (GitLab MR review, GitHub PR review) analyze **test code** for compliance with coding standards (R1-R21, CODE-QUAL-*, AUTO-CONT-*). They do NOT analyze **application code** for architectural compliance.

**Example:**
- MR test embeds a violation in `test.spec.ts`
- AI review checks if `test.spec.ts` follows coding standards
- AI review does NOT check if the application being tested implements data integrity, authentication, authorization, etc.

**Result:** 7 rules that validate application architecture cannot be tested via MR test.

---

## Workaround Per Rule

### QA-PRD-002: Data Integrity

**Why MR Test Failed:**  
Data integrity (foreign keys, cascade rules, audit trails, transactions) is enforced at the **database/application layer**, not in test code. AI review cannot detect missing FK constraints from test code.

**Workaround Method:** Static Analysis + Schema Validation

**Input:**
- Database schema file (`.sql`, `schema.prisma`, `migrations/`)
- ORM models (if applicable)
- Application code that performs CRUD operations

**Autonomous Steps:**
1. Extract database schema from migration files or ORM models
2. Parse schema for foreign key constraints
3. Check for CASCADE/RESTRICT rules on FK relationships
4. Scan application code for transaction usage (BEGIN/COMMIT/ROLLBACK)
5. Verify audit trail implementation (audit_logs table, AuditLogger class)
6. Generate compliance report

**Evidence Required:**
- Schema file with FK constraints highlighted
- Transaction usage in application code
- Audit trail implementation (if applicable)
- Compliance report: ✅ PASS or ❌ FAIL per sub-rule

**PASS Criteria:**
- All FK relationships have explicit CASCADE/RESTRICT rules
- Multi-step operations use transactions
- Audit trails implemented for sensitive operations (if required)

**FAIL Criteria:**
- Missing FK constraints
- Missing CASCADE/RESTRICT rules
- Missing transactions for multi-step operations

**Limitations:**
- Requires access to database schema (not available in public repo)
- Cannot validate runtime behavior (only static code)
- Audit trail requirement is RECOMMENDED, not BLOCKER

**Tools:**
- SQL parser (e.g., `sqlparse`, `prisma format`)
- Grep/regex for transaction keywords
- Manual review for audit trail patterns

---

### QA-PRD-004: Integration Patterns

**Why MR Test Failed:**  
Integration patterns (retry logic, circuit breaker, timeout handling, graceful degradation) are implemented in **application code**, not test code. AI review cannot detect missing retry logic from test code.

**Workaround Method:** Static Analysis + Pattern Detection

**Input:**
- Application code that calls external APIs/services
- HTTP client configuration
- Error handling code

**Autonomous Steps:**
1. Scan application code for external API calls (fetch, axios, http.get)
2. Check for retry logic (retry loop, exponential backoff)
3. Check for timeout configuration (AbortController, timeout parameter)
4. Check for circuit breaker pattern (CircuitBreaker class, state machine)
5. Check for graceful degradation (fallback, cache, default value)
6. Generate compliance report

**Evidence Required:**
- Code snippets showing retry logic
- Timeout configuration
- Circuit breaker implementation (if applicable)
- Fallback mechanism (if applicable)
- Compliance report: ✅ PASS or ❌ FAIL per sub-rule

**PASS Criteria:**
- All external API calls have retry logic
- All external API calls have timeout configuration
- Circuit breaker implemented for critical services (if applicable)
- Graceful degradation implemented (if applicable)

**FAIL Criteria:**
- Missing retry logic
- Missing timeout configuration
- Missing circuit breaker (for critical services)
- Missing graceful degradation (for critical services)

**Limitations:**
- Requires access to application code (not available in public repo)
- Cannot validate runtime behavior (only static code)
- Circuit breaker and graceful degradation are RECOMMENDED, not BLOCKER

**Tools:**
- AST parser (e.g., `@babel/parser`, `typescript`)
- Grep/regex for retry/timeout keywords
- Manual review for pattern implementation

---

### QA-SEC-001: Input Validation

**Why MR Test Failed:**  
Input validation (server-side validation, parameterized queries, sanitization) is enforced at the **application layer**, not in test code. AI review cannot detect missing input validation from test code.

**Workaround Method:** Static Analysis + SAST (Static Application Security Testing)

**Input:**
- Application code that receives user input (API endpoints, form handlers)
- Database query code
- HTML rendering code

**Autonomous Steps:**
1. Scan application code for user input reception (req.body, req.query, req.params)
2. Check for server-side validation (regex, type check, length check)
3. Check for parameterized queries (prepared statements, ORM)
4. Check for output sanitization (HTML escaping, XSS prevention)
5. Check for whitelist validation (allowed characters, allowed values)
6. Generate compliance report

**Evidence Required:**
- Code snippets showing input validation
- Parameterized query usage
- Output sanitization implementation
- Compliance report: ✅ PASS or ❌ FAIL per sub-rule

**PASS Criteria:**
- All user input validated server-side
- All database queries use parameterized queries
- All HTML output sanitized
- Whitelist validation used (if applicable)

**FAIL Criteria:**
- Missing server-side validation
- SQL injection vulnerabilities (string concatenation in queries)
- XSS vulnerabilities (unsanitized HTML output)
- Missing type/length validation

**Limitations:**
- Requires access to application code (not available in public repo)
- Cannot validate runtime behavior (only static code)
- SAST tools may produce false positives

**Tools:**
- SAST tools (e.g., SonarQube, Semgrep, CodeQL)
- AST parser for pattern detection
- Grep/regex for SQL injection patterns
- Manual review for validation logic

**Gap Disclosure:**  
SAST enforcement (SonarQube, CodeQL) is **NOT yet installed** in the pipeline. This workaround is a manual/agent-based alternative. Full SAST integration requires approval and setup.

---

### QA-SEC-002: Authentication

**Why MR Test Failed:**  
Authentication (password hashing, session management, brute force protection, MFA) is implemented at the **application layer**, not in test code. AI review cannot detect missing authentication from test code.

**Workaround Method:** Static Analysis + Security Pattern Detection

**Input:**
- Application code that handles authentication (login, register, password reset)
- User model/schema
- Session configuration
- JWT/token handling code

**Autonomous Steps:**
1. Scan application code for password storage (check for hashing: bcrypt, argon2, pbkdf2)
2. Check for plain text password storage (❌ FAIL)
3. Check for session configuration (secure, httpOnly, sameSite, expiration)
4. Check for brute force protection (rate limiting, account lockout)
5. Check for MFA implementation (if required)
6. Check for password reset flow (token expiration, single-use)
7. Check for JWT security (expiration, issuer, audience, strong secret)
8. Generate compliance report

**Evidence Required:**
- Password hashing implementation
- Session configuration
- Rate limiting implementation
- MFA implementation (if applicable)
- JWT configuration
- Compliance report: ✅ PASS or ❌ FAIL per sub-rule

**PASS Criteria:**
- Passwords hashed with bcrypt/argon2/pbkdf2 (cost factor ≥ 12)
- Session configured with secure, httpOnly, sameSite, expiration
- Brute force protection implemented (rate limiting, account lockout)
- MFA implemented (if required for sensitive accounts)
- Password reset tokens expire and are single-use
- JWT has expiration, issuer, audience, strong secret

**FAIL Criteria:**
- Plain text password storage
- Predictable session IDs
- Missing brute force protection
- Missing MFA (if required)
- Predictable/expiring password reset tokens
- JWT without expiration or with weak secret

**Limitations:**
- Requires access to application code (not available in public repo)
- Cannot validate runtime behavior (only static code)
- MFA is RECOMMENDED, not BLOCKER (unless required by policy)

**Tools:**
- Grep/regex for password hashing keywords
- AST parser for session configuration
- Manual review for authentication flow

**Gap Disclosure:**  
SAST enforcement (SonarQube, CodeQL) is **NOT yet installed** in the pipeline. This workaround is a manual/agent-based alternative. Full SAST integration requires approval and setup.

---

### QA-SEC-003: Authorization

**Why MR Test Failed:**  
Authorization (RBAC, resource ownership, least privilege, privilege escalation protection) is implemented at the **application layer**, not in test code. AI review cannot detect missing authorization from test code.

**Workaround Method:** Static Analysis + Access Control Pattern Detection

**Input:**
- Application code with API endpoints
- User role/permission model
- Middleware for authorization checks
- Resource ownership validation code

**Autonomous Steps:**
1. Scan application code for API endpoints
2. Check for authorization middleware (requirePermission, requireRole)
3. Check for resource ownership validation (resource.user_id === current_user.id)
4. Check for least privilege (default deny, explicit grant)
5. Check for horizontal privilege escalation protection (IDOR prevention)
6. Check for vertical privilege escalation protection (role validation)
7. Generate compliance report

**Evidence Required:**
- Authorization middleware implementation
- Resource ownership validation
- Permission system (RBAC)
- Compliance report: ✅ PASS or ❌ FAIL per sub-rule

**PASS Criteria:**
- All API endpoints have authorization checks
- Resource ownership validated (or explicit permission for all-access)
- Least privilege enforced (default deny)
- Horizontal privilege escalation protected (IDOR prevention)
- Vertical privilege escalation protected (role validation)

**FAIL Criteria:**
- Missing authorization checks on API endpoints
- Missing resource ownership validation (IDOR vulnerability)
- Overly permissive roles (e.g., default user has all permissions)
- Missing horizontal/vertical privilege escalation protection

**Limitations:**
- Requires access to application code (not available in public repo)
- Cannot validate runtime behavior (only static code)
- Cannot validate permission configuration (only code structure)

**Tools:**
- AST parser for endpoint detection
- Grep/regex for authorization keywords
- Manual review for permission system

**Gap Disclosure:**  
SAST enforcement (SonarQube, CodeQL) is **NOT yet installed** in the pipeline. This workaround is a manual/agent-based alternative. Full SAST integration requires approval and setup.

---

### QA-SEC-004: Data Protection

**Why MR Test Failed:**  
Data protection (encryption at rest/in transit, data classification, masking, retention) is implemented at the **application/infrastructure layer**, not in test code. AI review cannot detect missing encryption from test code.

**Workaround Method:** Static Analysis + Configuration Review

**Input:**
- Application code that handles sensitive data (PII, financial, credentials)
- Database schema (encrypted columns)
- TLS/SSL configuration
- Logging code (for data masking)
- Data retention policy

**Autonomous Steps:**
1. Identify sensitive data fields (PII, financial, credentials)
2. Check for encryption at rest (AES-256, pgcrypto, encrypted columns)
3. Check for encryption in transit (TLS 1.2+, HTTPS)
4. Check for data masking in logs (credit card, SSN, email masking)
5. Check for data retention policy (automatic deletion, cleanup jobs)
6. Check for GDPR compliance features (data export, right to erasure)
7. Generate compliance report

**Evidence Required:**
- Encryption implementation (at rest, in transit)
- Data masking implementation
- Data retention policy
- GDPR compliance features (if applicable)
- Compliance report: ✅ PASS or ❌ FAIL per sub-rule

**PASS Criteria:**
- Sensitive data encrypted at rest (AES-256)
- All data transmitted over HTTPS (TLS 1.2+)
- Sensitive data masked in logs
- Data retention policy implemented
- GDPR compliance features implemented (if required)

**FAIL Criteria:**
- Plain text storage of sensitive data
- HTTP connections (no encryption)
- Sensitive data logged in plain text
- No data retention policy
- Missing GDPR compliance features (if required)

**Limitations:**
- Requires access to application code and infrastructure configuration
- Cannot validate runtime behavior (only static code)
- Cannot validate encryption key management
- GDPR compliance is RECOMMENDED, not BLOCKER (unless required by law)

**Tools:**
- Grep/regex for encryption keywords
- AST parser for logging code
- Manual review for TLS configuration
- Infrastructure configuration review (for encryption at rest)

**Gap Disclosure:**  
SAST enforcement (SonarQube, CodeQL) is **NOT yet installed** in the pipeline. This workaround is a manual/agent-based alternative. Full SAST integration requires approval and setup. Infrastructure-level validation (TLS, encryption at rest) requires access to deployment configuration.

---

### QA-SEC-005: API Security

**Why MR Test Failed:**  
API security (rate limiting, CORS, JWT security, input validation, security headers) is implemented at the **application layer**, not in test code. AI review cannot detect missing rate limiting from test code.

**Workaround Method:** Static Analysis + API Security Pattern Detection

**Input:**
- Application code with API endpoints
- CORS configuration
- Rate limiting configuration
- JWT handling code
- Security headers configuration

**Autonomous Steps:**
1. Scan application code for API endpoints
2. Check for rate limiting (Limiter, rate limit middleware)
3. Check for CORS configuration (allowed origins, methods, headers)
4. Check for JWT security (expiration, issuer, audience, strong secret)
5. Check for input validation (schema validation, sanitization)
6. Check for security headers (X-Frame-Options, X-Content-Type-Options, CSP, HSTS)
7. Check for error handling (no sensitive data in error responses)
8. Generate compliance report

**Evidence Required:**
- Rate limiting implementation
- CORS configuration
- JWT configuration
- Input validation implementation
- Security headers configuration
- Compliance report: ✅ PASS or ❌ FAIL per sub-rule

**PASS Criteria:**
- All API endpoints have rate limiting
- CORS configured with whitelist (not `*`)
- JWT has expiration, issuer, audience, strong secret
- All input validated and sanitized
- Security headers configured (X-Frame-Options, CSP, HSTS, etc.)
- Error responses do not expose sensitive data

**FAIL Criteria:**
- Missing rate limiting
- Overly permissive CORS (`*` origin)
- JWT without expiration or with weak secret
- Missing input validation
- Missing security headers
- Sensitive data exposed in error responses

**Limitations:**
- Requires access to application code (not available in public repo)
- Cannot validate runtime behavior (only static code)
- Cannot validate rate limit thresholds (only presence)

**Tools:**
- AST parser for endpoint detection
- Grep/regex for security keywords
- Manual review for CORS/JWT configuration

**Gap Disclosure:**  
SAST enforcement (SonarQube, CodeQL) is **NOT yet installed** in the pipeline. This workaround is a manual/agent-based alternative. Full SAST integration requires approval and setup.

---

## Summary Table

| Rule | Why MR Test Failed | Workaround Method | Input Required | Tools | Gap |
|------|-------------------|-------------------|----------------|-------|-----|
| QA-PRD-002 | Data integrity is at DB/app layer | Static analysis + schema validation | DB schema, app code | SQL parser, grep | Needs DB schema access |
| QA-PRD-004 | Integration patterns are at app layer | Static analysis + pattern detection | App code with API calls | AST parser, grep | Needs app code access |
| QA-SEC-001 | Input validation is at app layer | Static analysis + SAST | App code with user input | SAST tools, grep | SAST not installed |
| QA-SEC-002 | Authentication is at app layer | Static analysis + security pattern detection | Auth code, user model | Grep, AST parser | SAST not installed |
| QA-SEC-003 | Authorization is at app layer | Static analysis + access control pattern detection | API endpoints, permission model | AST parser, grep | SAST not installed |
| QA-SEC-004 | Data protection is at app/infra layer | Static analysis + config review | Sensitive data handling, TLS config | Grep, manual review | SAST not installed, needs infra access |
| QA-SEC-005 | API security is at app layer | Static analysis + API security pattern detection | API endpoints, CORS/JWT config | AST parser, grep | SAST not installed |

---

## Gap Disclosure

**What is documented:**
- Workaround methodology per rule (static analysis, pattern detection)
- Input required, steps, evidence, PASS/FAIL criteria
- Limitations and tools needed

**What is NOT enforced:**
- SAST tools (SonarQube, CodeQL, Semgrep) are **NOT installed** in the pipeline
- Automated enforcement of QA-PRD-* and QA-SEC-* rules is **NOT implemented**
- This workaround is a **manual/agent-based alternative**, not automated enforcement

**What requires approval:**
- SAST tool installation (SonarQube, CodeQL) requires infrastructure approval
- Pipeline integration requires DevOps approval
- Access to application code (not in public repo) requires project approval

**Current status:**
- Workaround documented for agent-based validation
- Manual/agent validation can be performed when application code is available
- Automated enforcement pending SAST tool installation and approval

---

## Next Steps

1. **Short-term:** Use this workaround for agent-based validation when application code is available
2. **Medium-term:** Propose SAST tool installation (SonarQube, CodeQL) to infrastructure team
3. **Long-term:** Integrate SAST into CI/CD pipeline for automated enforcement of QA-PRD-* and QA-SEC-* rules

---

## References

- `rules/product-rules/data-integrity.md` — QA-PRD-002
- `rules/product-rules/integration-patterns.md` — QA-PRD-004
- `rules/security-privacy/input-validation.md` — QA-SEC-001
- `rules/security-privacy/authentication.md` — QA-SEC-002
- `rules/security-privacy/authorization.md` — QA-SEC-003
- `rules/security-privacy/data-protection.md` — QA-SEC-004
- `rules/security-privacy/api-security.md` — QA-SEC-005
- `test/RULE-TEST-CHECKLIST.md` — MR test results
- `skills/qa-skills-testing/SKILL.md` — Testing methodology
