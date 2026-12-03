---
id: QA-GEN-002
title: "Test Case Development Standards"
category: qa-generation
severity: WARNING
domains: api, web, mobile
public: true
last_updated: 2026-12-04
source: standar-test-case.pdf (QA Platform guideline)
---

# QA-GEN-002: Test Case Development Standards

## Deskripsi

Standar penulisan test case yang komprehensif mencakup komponen test case, best practices, validation matrix untuk berbagai tipe input, testing techniques, dan security testing. Rule ini diekstrak dari guideline QA Platform untuk memastikan konsistensi kualitas test case yang dihasilkan.

## Kapan Berlaku

- Saat membuat test case manual maupun otomatis
- Saat review test case yang di-generate oleh AI
- Saat merancang test scenario dari PRD/AC
- Saat melakukan security testing

## Cara Patuh

### 1. Komponen Test Case

**WAJIB:** Setiap test case harus memiliki komponen berikut:

| Komponen | Deskripsi |
|----------|-----------|
| Test Case ID | Identifier unik (format: `TC-<MODULE>-<NUMBER>`) |
| Priority | 1 (Critical) sampai 6 (Low) |
| Features / Sub-Features | Modul dan sub-modul yang diuji |
| Automated | Yes/No — apakah test case diotomasi |
| Automation Tool | Alat otomasi (Cucumber, Selenium, Appium, dll.) |
| Test Type | Functional, Security, Performance, Accessibility, dll. |
| Test Environment | Dev, Staging, Production |
| Scenario | Skenario uji dalam bahasa natural |
| Preconditions | Kondisi yang harus dipenuhi sebelum eksekusi |
| Test Steps | Langkah-langkah eksekusi (gunakan Gherkin) |
| Test Data | Data yang digunakan untuk uji |
| Expected Result | Hasil yang diharapkan |
| Actual Result | Hasil aktual (diisi saat eksekusi) |
| Status | Pass/Fail/Blocked |

### 2. Best Practices Penulisan Test Case

**WAJIB:**

- Gunakan format **Gherkin** (Given/When/Then) untuk test steps
- Tulis dari **perspektif user**, bukan implementasi teknis
- **Jangan duplikasi** test case — setiap scenario harus unik
- Pastikan **coverage lengkap**: positive, negative, edge case
- Test case harus **reproducible** — langkah jelas dan tidak ambigu

**CONTOH:**

```gherkin
@positive
Scenario: User login with valid credentials
  Given user is on the login page
  When user enters valid username "testuser@email.com"
  And user enters valid password "SecureP@ss1"
  And user clicks the login button
  Then user should be redirected to the dashboard
  And the welcome message should display "testuser"

@negative
Scenario: User login with invalid password
  Given user is on the login page
  When user enters valid username "testuser@email.com"
  And user enters invalid password "wrongpass"
  And user clicks the login button
  Then user should see error message "Invalid username or password"
  And user should remain on the login page
```

### 3. Universal Input Validation Matrix

**WAJIB:** Untuk setiap input field, pertimbangkan kategori validasi berikut sesuai priority:

#### Priority 1 — Basic Validation
- **Required Field**: Kosongkan field → error message
- **Empty String**: Input spasi saja (" ") → ditolak
- **Whitespace Only**: Input hanya whitespace → ditolak

#### Priority 1 — Security (Injection)
- **SQL Injection**: `' OR 1=1--`, `'; DROP TABLE users;--`
- **XSS**: `<script>alert('XSS')</script>`
- **HTML Injection**: `<h1>Test</h1>`
- **Command Injection**: `; ls -la`, `| cat /etc/passwd`

#### Priority 1 — Boundary
- **Minimum Length**: Input di bawah minimum → error
- **Maximum Length**: Input di atas maximum → error
- **At Boundary**: Input tepat di batas → diterima
- **Empty Input**: Tidak ada input → validasi required

#### Priority 2 — Functional
- **Special Characters**: `@#$%^&*()`, unicode `Jöhn Dôé`
- **Numeric Format**: Angka saja, format ribuan
- **Space Handling**: Leading/trailing/multiple spaces
- **Case Sensitivity**: UPPERCASE vs lowercase vs MixedCase

#### Priority 2 — Authentication
- **Brute Force Protection**: 5+ percobaan gagal → account lockout
- **Rate Limiting**: 100 request dalam 1 menit → throttling
- **Account Enumeration**: Error message harus generic ("Invalid credentials")

#### Priority 3 — Boundary (Numeric)
- **Below Minimum**: Range 1-100 → input 0 → error
- **At Minimum**: Range 1-100 → input 1 → accepted
- **At Maximum**: Range 1-100 → input 100 → accepted
- **Above Maximum**: Range 1-100 → input 101 → error
- **Zero Values**: Input 0 → validasi sesuai konteks
- **Negative Values**: Input -1 → error jika tidak valid

#### Priority 3 — Date Validation
- **Invalid Format**: "2023/13/45", "02/30/2023" → error
- **Past/Future Dates**: Validasi range yang sesuai
- **Leap Year**: "02/29/2024" vs "02/29/2023"
- **Locale Formats**: DD/MM/YYYY vs MM/DD/YYYY

#### Priority 4 — File Upload
- **File Type**: Validasi extension dan MIME type
- **File Size**: Below/at/above limit, zero-byte files
- **Malicious Content**: PDF dengan embedded JS, image dengan hidden script
- **File Name**: Special characters, path traversal `../../../etc/passwd`

#### Priority 5 — Session & CSRF
- **Session Timeout**: Idle melebihi batas → redirected to login
- **Session Fixation**: Reuse old session token → rejected
- **CSRF Token**: Missing/invalid/expired token → request rejected
- **Concurrent Sessions**: Multiple logins → sesuai policy

#### Priority 6 — Compatibility & Integration
- **Browser Compatibility**: Chrome, Firefox, Safari, Edge
- **Mobile vs Desktop**: Responsive layout
- **API Integration**: Success/error/timeout/service unavailable
- **Error Recovery**: Database failure, network interruption → graceful error

### 4. Login Credential Validation

**WAJIB:** Test case untuk login harus mencakup:

| Priority | Kategori | Test Cases |
|----------|----------|------------|
| 1 | Required Fields | Empty username, empty password, both empty |
| 1 | Length Validation | Too short, too long (username & password) |
| 1 | Invalid Credentials | Invalid user + valid pass, valid user + invalid pass, both invalid, unregistered email |
| 1 | Injection Testing | SQL injection in username, XSS in credentials |
| 1 | Brute Force | 5+ wrong passwords → lockout, account enumeration |
| 2 | Rate Limiting | 10 attempts/minute → throttling |
| 3 | Case Sensitivity | USER@email.com vs user@email.com, Pass123 vs pass123 |
| 3 | Special Characters | user+test@email.com, Pass@#$123 |

### 5. Testing Techniques

**WAJIB:** Terapkan teknik testing berikut sesuai konteks:

#### 5.1. Boundary Value Analysis (BVA)
Uji di batas-batas nilai input.

**Contoh:** NIK (16 digit)
- Lower bound: 15 digit → rejected
- Valid bound: 16 digit → accepted
- Upper bound: 17 digit → rejected

#### 5.2. Equivalence Partitioning (EP)
Bagi input menjadi partition, uji satu representatif per partition.

**Contoh:** Validasi umur
- Invalid: 0-17 (underage) → test age 15
- Valid: 18-65 (registration) → test age 30
- Valid + benefit: 66+ (senior) → test age 70

#### 5.3. State Transition
Uji behavior sistem saat berpindah state.

**Contoh:** Portfolio loading
1. Loading → shimmer effect
2. Empty → "no data" message
3. Has data → display portfolio details

#### 5.4. Decision Table
Gunakan kombinasi True/False untuk test berbagai skenario.

#### 5.5. Exploratory Testing
Jelajahi di luar test plan untuk menemukan unexpected issues.

#### 5.6. Error Guessing
Gunakan pengalaman untuk menebak potensi error:
- API: missing parameters, wrong HTTP method, expired tokens
- Mobile: orientation change, low network, force-close during operation
- Login: non-existent username, multiple failed attempts, special characters
- Form: blank required fields, excessively long text, invalid email format
- File Upload: unsupported types, oversized files, special chars in filename
- Search: special characters, partial keywords, common words
- Session: idle timeout, user switching without logout, access after logout

### 6. Security Testing Techniques

**WAJIB:** Untuk aplikasi yang menangani data sensitif, terapkan:

#### 6.1. Stored XSS
- Input: `<script>alert('XSS')</script>` di form komentar/forum
- Expected: Input disanitize, output di-encode

#### 6.2. SQL Injection
- Input: `' OR 1=1--`, `' UNION SELECT`, `'; DROP TABLE users;--`
- Expected: Parameterized queries, no database errors exposed

#### 6.3. Broken Access Control
- Horizontal: User A mengakses data User B → denied
- Vertical: Regular user mengakses admin endpoint → denied
- IDOR: Modify resource IDs in URLs → denied

#### 6.4. Unauthenticated API Access
- Send PUT/POST/DELETE tanpa auth token → 401 Unauthorized
- Send dengan expired/fake token → 401 Unauthorized

#### 6.5. Common Security Recommendations
- **Rate Limiting**: Implement per-user rate limiting (max 3-5 OTP requests per 5-10 minutes)
- **File Upload**: Only allow necessary extensions + MIME type checking + content scanning
- **Account Enumeration**: Generic error messages ("Invalid credentials"), consistent response timing
- **API Key Security**: Different API keys per systemID, key must match token
- **Credential Security**: Passwords hashed, HTTPS enforced, secure reset process

### 7. Mobile-Specific Testing

**WAJIB:** Untuk mobile app, pertimbangkan:

| Priority | Area | Test Cases |
|----------|------|------------|
| 1 | Installation | Fresh install, update, reinstall |
| 1 | Permissions | Required vs optional, deny/accept flow |
| 2 | Local Data | Encrypted storage, cleanup after logout |
| 2 | Offline Mode | No network, airplane mode, data sync on reconnect |
| 2 | Orientation | Portrait/landscape, state preservation |
| 3 | Performance | Memory usage, battery, CPU |
| 3 | Device Features | Camera, biometrics, location, push notifications |
| 4 | Navigation | Back button, home button, app switching |
| 4 | Updates | Force update, optional update, background update |
| 4 | Mobile Security | Screen overlay detection, root/jailbreak detection, app tampering |

## Severity

- **BLOCKER**: Test case tidak memiliki komponen wajib (Test Steps, Expected Result)
- **WARNING**: Test case tidak mencakup negative/edge cases untuk input validation
- **INFO**: Test case bisa diperkaya dengan security testing atau testing techniques

## Referensi

- [ISTQB Foundation Level Syllabus](https://www.istqb.org/)
- [OWASP Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [Gherkin Syntax Reference](https://cucumber.io/docs/gherkin/)
- QA Platform Internal Guideline: "Test Scenario Development" (Confluence)
