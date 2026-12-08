---
id: SCENARIO-GEN-001
title: "Scenario Development Standards"
category: scenario-generation
severity: BLOCKER
domains: api, web
public: true
last_updated: 2026-12-03
source: qa-engineering-productivity-platform/src/lib/scenario-guidelines.ts
---

# SCENARIO-GEN-001: Scenario Development Standards

## Deskripsi

Standar untuk mengembangkan test scenarios dari PRD/AC. Mengadopsi QATM scenario standards dan testing matrix coverage dari QA Platform.

## Kapan Berlaku

- Saat generate test scenarios dari PRD/Acceptance Criteria
- Saat review test scenarios yang di-generate oleh AI
- Saat membuat test cases baru berdasarkan requirements

## Cara Patuh

### 1. Priority Definitions

**STANDAR:**
- **Critical**: Very high risk. Blocks release/go-live or makes core user/business flow unusable. Includes data loss/corruption, payment/transaction failure, unauthorized access, privacy/PII leak, security bypass, production outage.
- **High**: Significant risk. Major flow, permission, integration, calculation, state transition, or validation failure broken for important user group. Business impact high, but system not fully down.
- **Medium**: Moderate risk. Important negative/edge/UAT coverage, recoverable validation issue, boundary case, timeout/retry handling, partial data consistency risk.
- **Low**: Low risk. Minor usability, copy, layout, optional field, non-critical validation, rare condition, cosmetic issue.
- **Lowest**: Informational or nice-to-have. No meaningful release impact. Observation, improvement suggestion, cosmetic polish.

### 2. Priority to Severity Mapping

**P1 (Critical/High):**
- Authentication token validation
- Authorization access control (RBAC, IDOR)
- Required fields validation
- Data format validation
- File upload validation (type, size, name sanitization)
- Form validation (UI)
- Cross-browser compatibility (UI)

**P2 (Medium):**
- Input sanitization & special characters handling
- SQL injection prevention
- XSS prevention
- Sensitive data masking (PII protection)
- Boundary values testing
- Error handling (400, 401, 403, 404, 429, 500)
- User experience flow (UI)
- Responsive design (UI)

**P3 (Low/Lowest):**
- Rate limiting
- Brute force protection
- Performance response time
- Security headers
- Accessibility (UI)

### 3. Scenario Coverage per AC/UC/User Story

**WAJIB:** Untuk setiap major AC/UC/User Story, buat:

1. **1 Positive path** - Happy path scenario
2. **1 Negative/denied/validation path** - Ketika PRD mendefinisikan rule
3. **1 Edge case** - Hanya ketika PRD/API context mendukung

**Contoh:**

```gherkin
# AC: User dapat login dengan email dan password yang valid

# 1. Positive path
@positive @P1
Scenario: User successfully login with valid credentials
  Given user has valid account
  When user login with valid email and password
  Then user should be redirected to dashboard
  And user should see welcome message

# 2. Negative path
@negative @P1
Scenario: User failed login with invalid password
  Given user has valid account
  When user login with valid email and invalid password
  Then user should see error message "Invalid credentials"
  And user should remain on login page

# 3. Edge case (jika PRD/API mendukung)
@edge @P2
Scenario: User login with maximum password length
  Given user has valid account
  When user login with valid email and 128-character password
  Then user should be redirected to dashboard
```

### 4. Security and Validation Cases

**WAJIB:** Include security and validation cases ketika relevan:

- **Authentication/Authorization:**
  - 401 Unauthorized (missing/invalid token)
  - 403 Forbidden (insufficient permissions)

- **Input Validation:**
  - 400 Bad Request (invalid input format)
  - Boundary values (min/max length, range)
  - Special characters handling
  - SQL injection attempts
  - XSS payload attempts

- **Data Protection:**
  - PII exposure prevention
  - Sensitive data masking
  - Rate limiting (429 Too Many Requests)

- **Error Handling:**
  - Timeout scenarios
  - Duplicate submissions
  - Malformed requests
  - Concurrent access

**Contoh:**

```gherkin
@negative @security @P1
Scenario: Prevent SQL injection in login
  Given login endpoint
  When user submit login with SQL injection payload "' OR 1=1 --"
  Then response should be 400 Bad Request
  And response should not contain database error

@negative @security @P2
Scenario: Prevent XSS in user input
  Given user profile update endpoint
  When user submit profile with XSS payload "<script>alert(1)</script>"
  Then response should be 400 Bad Request
  And payload should be sanitized in database

@negative @validation @P2
Scenario: Handle maximum request size
  Given file upload endpoint
  When user upload file larger than 10MB
  Then response should be 413 Payload Too Large
```

### 5. Step Format

**WAJIB:** Gunakan format Given/When/And di kolom Steps. **Then TIDAK BOLEH ada di kolom Steps.**

```gherkin
# ✅ BENAR - Steps di kolom L (TC_Master)
Given user has valid account
And user has verified email
When user login with valid credentials
And user select "Remember me"

# ❌ SALAH
Given user has valid account
When user login with valid credentials
Then user should be redirected to dashboard  # Then tidak boleh di Steps
And user should see welcome message          # Then tidak boleh di Steps
```

**Aturan:**
- Tiap langkah newline sendiri, **JANGAN gabungkan dengan semicolon (;)**
- Di tabel markdown, gunakan `<br>` untuk line break antar langkah
- Then masuk kolom Expected Result (kolom M), bukan kolom Steps (kolom L)

### 6. Expected Results

**WAJIB:** Expected Result **WAJIB dimulai dengan Then**

```gherkin
# ✅ BENAR - Expected Result di kolom M (TC_Master)
Then response status code should be 200
And response body should contain user profile
And user should be redirected to dashboard

# ❌ SALAH
When response status code is 200  # Tidak dimulai Then
Given response body contains user profile  # Tidak dimulai Then
```

**Aturan:**
- **WAJIB dimulai dengan Then** — Expected Result adalah assertion
- Tiap baris newline sendiri, **JANGAN gabungkan dengan semicolon (;)**
- Di tabel markdown, gunakan `<br>` untuk line break antar baris

### 7. Grounding in PRD/Schema Facts

**WAJIB:** Semua varian scenario harus grounded di fakta PRD/schema

```gherkin
# ✅ BENAR - Grounded di PRD
# PRD: "Password must be 8-128 characters"
@positive @P1
Scenario: Login with minimum password length
  Given user has account with 8-character password
  When user login with valid credentials
  Then user should be redirected to dashboard

@edge @P2
Scenario: Login with password below minimum length
  Given user attempts to register with 7-character password
  Then registration should fail
  And error message should indicate "Password must be at least 8 characters"

# ❌ SALAH - Tidak grounded di PRD
@edge @P3
Scenario: Login with 1000-character password
  # Tidak ada requirement di PRD tentang 1000-character password
```

## Contoh Lengkap

### API Testing Scenario

```gherkin
Feature: User Authentication

  @positive @P1
  Scenario Outline: User successfully login with valid credentials
    Given user has valid account with role "<Role>"
    When user send POST request to "/auth/login" with body:
      | email    | <Email>    |
      | password | <Password> |
    Then response status code should be 200
    And response body should match schema "auth/login-success.json"
    And response should contain access token
    And response should contain refresh token
    
    Examples:
      | Role  | Email              | Password   |
      | ADMIN | [EMAIL_REDACTED] | Admin123!  |
      | USER  | [EMAIL_REDACTED] | User123!   |

  @negative @P1
  Scenario: User failed login with invalid credentials
    Given user has account with email "[EMAIL_REDACTED]"
    When user send POST request to "/auth/login" with body:
      | email    | [EMAIL_REDACTED] |
      | password | WrongPass123     |
    Then response status code should be 401
    And response body should contain error "Invalid credentials"

  @negative @security @P1
  Scenario: Prevent unauthorized access without token
    Given protected endpoint "/api/users"
    When user send GET request to "/api/users" without token
    Then response status code should be 401
    And response body should contain error "Unauthorized"

  @negative @security @P2
  Scenario: Prevent SQL injection in login
    Given login endpoint "/auth/login"
    When user send POST request with SQL injection payload:
      | email    | ' OR 1=1 -- |
      | password | ' OR 1=1 -- |
    Then response status code should be 400
    And response should not expose database information

  @edge @P2
  Scenario: Handle concurrent login attempts
    Given user has valid account
    When user send 10 concurrent login requests
    Then all requests should be processed
    And each request should return valid token
```

### UI Testing Scenario

```gherkin
Feature: Login Page

  @positive @P1
  Scenario: User successfully login via UI
    Given user is on login page
    When user enter valid email "[EMAIL_REDACTED]"
    And user enter valid password "Admin123!"
    And user click "Login" button
    Then user should be redirected to dashboard
    And user should see welcome message "Welcome, Admin"

  @negative @P1
  Scenario: User failed login with invalid password
    Given user is on login page
    When user enter valid email "[EMAIL_REDACTED]"
    And user enter invalid password "WrongPass"
    And user click "Login" button
    Then user should see error message "Invalid credentials"
    And user should remain on login page

  @negative @validation @P2
  Scenario: Prevent XSS in login form
    Given user is on login page
    When user enter XSS payload "<script>alert(1)</script>" in email field
    And user click "Login" button
    Then user should see validation error "Invalid email format"
    And script should not be executed

  @edge @P2
  Scenario: Handle maximum input length
    Given user is on login page
    When user enter 254-character email
    And user enter 128-character password
    And user click "Login" button
    Then form should accept input
    And validation should proceed normally
```

## Severity

| Violation | Severity |
|-----------|----------|
| Tidak ada positive path untuk major AC | BLOCKER |
| Tidak ada negative path untuk validation rules | BLOCKER |
| Step format tidak pakai Given/When/Then | BLOCKER |
| Scenario tidak grounded di PRD/schema | WARNING |
| Missing security cases untuk authentication/authorization | WARNING |
| Missing edge cases untuk boundary values | SUGGESTION |

## Referensi

- [QATM Scenario Standards](https://qa-platform.inadigital.co.id/docs/qatm)
- [QA Platform scenario-guidelines.ts](https://gitlab.inadigital.co.id/qa/website-internal/qa-engineering-productivity-platform/-/blob/main/src/lib/scenario-guidelines.ts)
- [Testing Matrix Coverage](https://qa-platform.inadigital.co.id/docs/testing-matrix)
