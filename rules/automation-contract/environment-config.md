---
id: AUTO-CONT-002
title: "Environment Configuration"
category: automation-contract
severity: WARNING
domains: api, web, performance
public: true
last_updated: 2026-12-03
source: ai_mr_api_automation_prompt.md, ai_mr_web_automation_prompt.md
---

# AUTO-CONT-002: Environment Configuration

## Deskripsi

Konfigurasi environment harus terpusat, konsisten, dan mudah di-switch antar environment (dev, staging, prod). Hindari hardcoding environment-specific values.

## Kapan Berlaku

- Saat setup test environment
- Saat review MR yang mengubah konfigurasi
- Saat menambahkan environment baru

## Cara Patuh

### 1. Environment Variable Pattern

**STANDAR:**
- **Placeholder pattern** (di code/feature): `{ACCOUNT_<SUBMODULE>_<FIELD>}` — TANPA env prefix
- **Actual env variable** (di .env file): `ACCOUNT_<ENV>_<SUBMODULE>_<FIELD>` — DENGAN env prefix

**Contoh:**
```
# Placeholder di code
{ACCOUNT_PORTAL_USERNAME}
{BASE_URL_PORTAL}

# .env file
ACCOUNT_DEV_PORTAL_USERNAME=admin
ACCOUNT_STAGING_PORTAL_USERNAME=admin
ACCOUNT_PROD_PORTAL_USERNAME=admin

BASE_URL_DEV_PORTAL=https://dev.portal.example.com
BASE_URL_STAGING_PORTAL=https://staging.portal.example.com
BASE_URL_PROD_PORTAL=https://portal.example.com
```

### 2. Environment Switching

**WAJIB:** Gunakan mechanism yang jelas untuk switch environment.

```java
// ❌ SALAH - Hardcoded environment
String baseUrl = "https://staging.portal.example.com";

// ✅ BENAR - Environment-aware configuration
public class EnvironmentConfig {
    private static final String ENV = System.getenv("TEST_ENV") != null 
        ? System.getenv("TEST_ENV") 
        : "dev";
    
    public static String getBaseUrl() {
        return System.getenv("BASE_URL_" + ENV.toUpperCase() + "_PORTAL");
    }
    
    public static String getCredentials(String field) {
        return System.getenv("ACCOUNT_" + ENV.toUpperCase() + "_PORTAL_" + field);
    }
}
```

### 3. Configuration Files

**STANDAR:** Gunakan file konfigurasi terpusat.

```yaml
# config/application.yml
environments:
  dev:
    base_url: https://dev.portal.example.com
    timeout: 30
    retry_count: 3
    
  staging:
    base_url: https://staging.portal.example.com
    timeout: 30
    retry_count: 3
    
  prod:
    base_url: https://portal.example.com
    timeout: 60
    retry_count: 5
```

### 4. Secret Management

**WAJIB:** Jangan commit secrets ke repository.

```
# ❌ SALAH - Commit .env file
.env
.env.local
config/secrets.yml

# ✅ BENAR - Add to .gitignore
.env
.env.*
!.env.example
config/secrets.yml
```

**Template .env.example:**
```bash
# Environment
TEST_ENV=dev

# Portal Credentials
ACCOUNT_DEV_PORTAL_USERNAME=
ACCOUNT_DEV_PORTAL_PASSWORD=
ACCOUNT_STAGING_PORTAL_USERNAME=
ACCOUNT_STAGING_PORTAL_PASSWORD=

# Base URLs
BASE_URL_DEV_PORTAL=
BASE_URL_STAGING_PORTAL=
BASE_URL_PROD_PORTAL=

# API Keys
API_KEY_DEV_SERVICE=
API_KEY_STAGING_SERVICE=
```

### 5. Environment-Specific Test Data

**PENTING:** Test data bisa berbeda antar environment.

```java
// ❌ SALAH - Hardcoded test data
String testEmail = "[EMAIL_REDACTED]@example.com";

// ✅ BENAR - Environment-aware test data
public class TestData {
    public static String getTestEmail() {
        String env = System.getenv("TEST_ENV");
        return String.format("test.%[EMAIL_REDACTED]%s.com", env);
    }
    
    public static String getTestPhone() {
        String env = System.getenv("TEST_ENV");
        if ("prod".equals(env)) {
            return "+6281234567890";  // Production test number
        }
        return "+628" + String.format("%09d", new Random().nextInt(1000000000));
    }
}
```

## Severity

| Violation | Severity |
|-----------|----------|
| Hardcoded environment URLs | WARNING |
| Hardcoded credentials | BLOCKER |
| Missing .env.example template | SUGGESTION |
| Committing .env file to repository | BLOCKER |
| Inconsistent environment variable naming | WARNING |

## Referensi

- [CODE-QUAL-001: Centralized Configuration](../code-quality/centralized-config.md)
- [R10: ENV Prefix](../review-checklist/r01-r21-review-policy.md#r10-env-prefix)
- [QA-GEN-001: API Test Generation](../qa-generation/api-test-generation.md)
