---
id: CODE-QUAL-001
title: "Centralized Configuration"
category: code-quality
severity: WARNING
domains: api, web, performance
public: true
last_updated: 2026-12-03
source: ai_mr_api_automation_prompt.md, ai_mr_web_automation_prompt.md
---

# CODE-QUAL-001: Centralized Configuration

## Deskripsi

Semua konfigurasi yang bersifat environment-specific harus dipusatkan dan tidak boleh di-hardcode di test code. Ini termasuk URLs, credentials, timeouts, service names, dan constants lainnya.

## Kapan Berlaku

- Setiap kali menulis test code (API, Web, Performance)
- Saat review MR yang menambahkan konfigurasi baru
- Saat refactoring test code

## Cara Patuh

### 1. Base URL

**WAJIB:** Gunakan placeholder `{BASE_URL_<PRODUCT>}` atau environment variable.

```java
// ❌ SALAH - Hardcoded URL
String url = "https://api.example.com/v1/users";

// ✅ BENAR - Environment variable
String url = System.getenv("BASE_URL_EXAMPLE") + "/v1/users";

// ✅ BENAR - Placeholder pattern (di feature file)
Given client send a "GET" request to "{BASE_URL_EXAMPLE}/v1/users"
```

### 2. Credentials

**WAJIB:** Gunakan environment variable atau .env file.

```java
// ❌ SALAH - Hardcoded credentials
String username = "admin";
String password = "secret123";

// ✅ BENAR - Environment variable
String username = System.getenv("ACCOUNT_EXAMPLE_ADMIN_USERNAME");
String password = System.getenv("ACCOUNT_EXAMPLE_ADMIN_PASSWORD");

// ✅ BENAR - Placeholder pattern (di feature file)
Given client login on "Example" with credential "<Credential>"
Examples:
  | Credential                          |
  | ACCOUNT_EXAMPLE_ADMIN               |
```

### 3. Timeouts

**WAJIB:** Definisikan timeout di config terpusat.

```java
// ❌ SALAH - Hardcoded timeout
driver.manage().timeouts().implicitlyWait(30, TimeUnit.SECONDS);

// ✅ BENAR - Centralized config
int timeout = Config.getTimeout("implicit.wait");
driver.manage().timeouts().implicitlyWait(timeout, TimeUnit.SECONDS);
```

### 4. Service Names & Constants

**WAJIB:** Gunakan constants atau config file.

```java
// ❌ SALAH - Magic strings
if (response.getStatusCode() == 200) { ... }
String role = "ADMIN";

// ✅ BENAR - Constants
if (response.getStatusCode() == HttpStatus.OK.value()) { ... }
String role = UserRole.ADMIN.getValue();
```

### 5. ENV Naming Convention

**STANDAR:**
- **Placeholder pattern** (di code/feature): `{ACCOUNT_<SUBMODULE>_<FIELD>}` — TANPA env prefix
- **Global env variable** (di .env file): `ACCOUNT_<ENV>_<SUBMODULE>_<FIELD>` — DENGAN env prefix

**Contoh:**
```
# ✅ BENAR
Placeholder: {ACCOUNT_PORTAL_USERNAME}
.env: ACCOUNT_DEV_PORTAL_USERNAME, ACCOUNT_STAGING_PORTAL_USERNAME

# ❌ SALAH
Placeholder: {ACCOUNT_DEV_PORTAL_USERNAME}  # env prefix tidak boleh di placeholder!
```

**Alasan:** `resolveUtils` auto-adds ENV prefix berdasarkan environment aktif.

## Severity

| Violation | Severity |
|-----------|----------|
| Hardcoded credentials (actual values) | BLOCKER |
| Hardcoded BASE_URL | WARNING |
| Hardcoded timeout | WARNING |
| Magic numbers/strings | SUGGESTION |
| ENV naming tidak konsisten | WARNING |

## Referensi

- [R10: ENV Prefix](r01-r21-review-policy.md#r10-env-prefix)
- [QA-GEN-001: API Test Generation](../qa-generation/api-test-generation.md)
