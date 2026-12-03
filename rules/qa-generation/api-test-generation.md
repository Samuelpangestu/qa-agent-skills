---
id: QA-GEN-001
title: "API Test Generation Standards"
category: qa-generation
severity: BLOCKER
domains: api
public: true
last_updated: 2026-12-03
source: PromptBuilder.java
---

# QA-GEN-001: API Test Generation Standards

## Deskripsi

Standar untuk generate API test scenarios dari Postman collection ke Gherkin/Cucumber format. Aturan ini membersihkan 8 kontradiksi yang ada di PromptBuilder.java dan memilih satu sisi yang paling konsisten.

## Kapan Berlaku

- Saat generate API test dari Postman collection
- Saat review API test yang di-generate oleh AI
- Saat membuat feature file baru untuk API testing

## Cara Patuh

### 1. Tags

**WAJIB:** Gunakan `@positive` dan `@negative` untuk setiap scenario.

```gherkin
@positive
Scenario Outline: User Successfully Login
  ...

@negative
Scenario Outline: User Failed Login due to Invalid Credential
  ...
```

### 2. Base URL Format

**PILIHAN:** Gunakan `{BASE_URL_<PRODUCT>}` format (TANPA prefix STAGING).

**KEPUTUSAN:** Kontradiksi di PromptBuilder (line 28 vs 100) diresolve dengan memilih format tanpa STAGING prefix karena lebih konsisten dan fleksibel untuk multi-environment.

```gherkin
# ✅ BENAR
Given client login on "{PRODUCT}" with credential "<Credential>" and sends a POST request to "{BASE_URL_<PRODUCT>}/auth/login"

# ❌ SALAH
Given client login on "{PRODUCT}" with credential "<Credential>" and sends a POST request to "{BASE_URL_STAGING_<PRODUCT>}/auth/login"
```

### 3. Credential Format

**PILIHAN:** Gunakan `ACCOUNT_<PRODUCT>_{ROLE}` format (TANPA prefix STAGING).

**KEPUTUSAN:** Kontradiksi di PromptBuilder (line 29 vs 62-67, 99) diresolve dengan memilih format tanpa STAGING prefix. Environment ditentukan oleh BASE_URL, bukan oleh credential name.

```gherkin
# ✅ BENAR
Examples:
  | Credential          | StatusCode | Schema              |
  | ACCOUNT_<PRODUCT>_ADMIN | 200    | <product>/login.json |
  | ACCOUNT_<PRODUCT>_USER  | 200    | <product>/login.json |

# ❌ SALAH
Examples:
  | Credential                    | StatusCode | Schema              |
  | ACCOUNT_STAGING_<PRODUCT>_ADMIN | 200      | <product>/login.json |
```

**Catatan:** Untuk environment-specific credentials (seperti di Examples table untuk failed login), gunakan format:
```
"{ACCOUNT_<PRODUCT>_ADMIN_EMAIL}"
"{ACCOUNT_<PRODUCT>_ADMIN_PASSWORD}"
```

### 4. Variable Placeholder Format

**PILIHAN:** 
- Gunakan `<Variable>` format untuk **Examples table data**
- Gunakan `{VARIABLE}` format untuk **scenario headers atau base URL**

**KEPUTUSAN:** Kontradiksi di PromptBuilder (line 31 vs 186) diresolve dengan membedakan konteks: Examples table pakai `<>`, scenario steps pakai `{}`.

```gherkin
# ✅ BENAR
Scenario Outline: User Successfully Login
  Given client login on "{PRODUCT}" with credential "<Credential>" and sends a POST request to "{BASE_URL_<PRODUCT>}/auth/login"
  Then the response status code should be <StatusCode>
  And the response body should match with json schema "<Schema>"
  
  Examples:
    | Credential          | StatusCode | Schema              |
    | ACCOUNT_<PRODUCT>_ADMIN | 200    | <product>/login.json |

# ❌ SALAH
Scenario Outline: User Successfully Login
  Given client login on "<PRODUCT>" with credential "{Credential}" and sends a POST request to "<BASE_URL_<PRODUCT>>/auth/login"
  Then the response status code should be {StatusCode}
```

### 5. Schema Path Format

**PILIHAN:** Gunakan `<product>/{feature}.json` format (lowercase product name).

**KEPUTUSAN:** Konsisten di seluruh PromptBuilder, tidak ada kontradiksi.

```gherkin
# ✅ BENAR
And the response body should match with json schema "<Schema>"

Examples:
  | Schema              |
  | myproduct/login.json |
  | myproduct/profile.json |

# ❌ SALAH
Examples:
  | Schema                |
  | MyProduct/Login.json  |
  | MYPRODUCT/login.json  |
```

### 6. Step Definition Patterns

**WAJIB:** Gunakan EXACT step patterns dari existing framework.

```gherkin
# ✅ BENAR - Login scenario
Given client login on "{PRODUCT}" with credential "<Credential>" and sends a POST request to "{endpoint}"
Then the response status code should be <StatusCode>
And the response body should match with json schema "<Schema>"

# ✅ BENAR - Request scenario
When client send a "GET" request to "{endpoint}"
Then the response status code should be <StatusCode>

# ❌ SALAH - Jangan ubah pattern
Given user login with "<Credential>"
When send GET request to "{endpoint}"
```

### 7. Scenario Naming Convention

**PILIHAN:** 
- Positive: `Scenario Outline: User Successfully [Action]`
- Negative: `Scenario Outline: User Failed to [Action] - [Reason]`

**KEPUTUSAN:** Kontradiksi di PromptBuilder (line 76 vs 111) diresolve dengan memilih format yang lebih deskriptif dan konsisten.

```gherkin
# ✅ BENAR
Scenario Outline: User Successfully Generate QR Image
Scenario Outline: User Successfully Get Product List
Scenario Outline: User Failed to Generate QR Image - Invalid Serial Number
Scenario Outline: User Failed to Get Product List - Unauthorized Access

# ❌ SALAH
Scenario Outline: GenerateQRImage - Successful Operation
Scenario Outline: GetProductList - Unauthorized Access
```

### 8. HTTP Method Detection

**PILIHAN:** Gunakan HTTP method dari request pertama di Postman collection.

**KEPUTUSAN:** PromptBuilder hanya mengambil method dari request pertama (line 295-299). Ini adalah limitasi yang diketahui. Untuk collection dengan multiple methods, pertimbangkan split ke beberapa feature files.

```gherkin
# Jika Postman collection punya:
# 1. GET /products
# 2. POST /products
# 3. PUT /products/{id}

# Maka generate feature file untuk method yang paling dominan atau split:
# - products-get.feature (GET)
# - products-create.feature (POST)
# - products-update.feature (PUT)
```

### 9. Response Status Codes

**STANDAR:**
- `200` - Success
- `201` - Created
- `400` - Bad Request (invalid input, validation error)
- `401` - Unauthorized (missing/invalid auth)
- `403` - Forbidden (insufficient permissions)
- `404` - Not Found
- `500` - Internal Server Error (hanya untuk input yang seharusnya valid)

**KEPUTUSAN:** Kontradiksi di PromptBuilder (line 68-72) untuk whitespace/SQLi/XSS yang return 500 seharusnya 400 (bad input).

```gherkin
# ✅ BENAR
Examples:
  | No | Condition                    | User              | Password        | ResponCode | Message                        |
  | 1  | Whitespace only in credentials | " "             | " "             | 400        | "Invalid credentials format"   |
  | 2  | SQL injection attempt        | "' OR 1=1 --"    | "' OR 1=1 --"  | 400        | "Invalid input format"         |
  | 3  | XSS payload                  | "<script>..."    | "<script>..."  | 400        | "Invalid input format"         |

# ❌ SALAH
Examples:
  | No | Condition                    | User              | Password        | ResponCode | Message            |
  | 1  | Whitespace only in credentials | " "             | " "             | 500        | "Login Failed"     |
```

### 10. User Roles

**STANDAR:** Gunakan role yang konsisten:
- `ADMIN` - Full system access
- `USER` - Regular user with basic access
- `MANAGER` - Elevated permissions
- `CUSTOMER` - Customer/client user
- `MODERATOR` - Content moderator
- `GUEST` - Limited access
- `OPERATOR` - System operator
- `SUPERVISOR` - Supervisor role

```gherkin
# ✅ BENAR
Examples:
  | Credential              | StatusCode | Schema              |
  | ACCOUNT_<PRODUCT>_ADMIN | 200        | <product>/data.json |
  | ACCOUNT_<PRODUCT>_USER  | 200        | <product>/data.json |
  | ACCOUNT_<PRODUCT>_MANAGER | 200      | <product>/data.json |
```

## Contoh Lengkap

### ✅ Positive Scenario

```gherkin
@positive
Scenario Outline: User Successfully Login
  Given client login on "{PRODUCT}" with credential "<Credential>" and sends a POST request to "{BASE_URL_<PRODUCT>}/auth/login"
  Then the response status code should be <StatusCode>
  And the response body should match with json schema "<Schema>"
  
  Examples:
    | Credential              | StatusCode | Schema              |
    | ACCOUNT_<PRODUCT>_ADMIN | 200        | <product>/login.json |
    | ACCOUNT_<PRODUCT>_USER  | 200        | <product>/login.json |
    | ACCOUNT_<PRODUCT>_MANAGER | 200      | <product>/login.json |
```

### ✅ Negative Scenario

```gherkin
@negative
Scenario Outline: User Failed Login due to Invalid Credential
  When client send a "POST" request to "{BASE_URL_<PRODUCT>}/auth/login" with body:
  """
  {
    "email": "<Email>",
    "password": "<Password>"
  }
  """
  Then the response status code should be <StatusCode>
  
  Examples:
    | No | Condition                    | Email                          | Password                       | StatusCode | Message                        |
    | 1  | Valid email, invalid password | "admin@example.com"            | "wrongpassword"                | 400        | "Username/Password Anda Salah" |
    | 2  | Invalid email, valid password | "[EMAIL_REDACTED]"             | "CorrectPass123"               | 400        | "Username/Password Anda Salah" |
    | 3  | Both fields empty            | ""                             | ""                             | 400        | "Email is Missing, Empty, or Null." |
    | 4  | SQL injection attempt        | "' OR 1=1 --"                  | "' OR 1=1 --"                  | 400        | "Invalid input format"         |
    | 5  | XSS payload                  | "<script>alert(1)</script>"    | "<script>alert(1)</script>"    | 400        | "Invalid input format"         |
```

## Severity

| Violation | Severity |
|-----------|----------|
| Tidak pakai `@positive`/`@negative` tags | BLOCKER |
| Credential format salah (pakai STAGING prefix) | BLOCKER |
| Variable placeholder format salah (`{}` di Examples, `<>` di steps) | BLOCKER |
| Scenario naming tidak konsisten | WARNING |
| Response status code tidak sesuai standar (500 untuk bad input) | WARNING |
| Step definition pattern diubah | BLOCKER |

## Referensi

- [PromptBuilder.java](https://github.com/peruri-qa/api-test-core/blob/main/src/main/java/inadigital/ai/config/PromptBuilder.java)
- [Cucumber Documentation](https://cucumber.io/docs/cucumber/)
- [RestAssured Documentation](https://rest-assured.io/)

## Catatan Implementasi

Aturan ini membersihkan 8 kontradiksi di PromptBuilder.java:
1. ✅ Credential format: pilih TANPA STAGING prefix
2. ✅ Variable placeholder: `<Variable>` untuk Examples, `{VARIABLE}` untuk steps
3. ✅ Schema path: konsisten lowercase `<product>/{feature}.json`
4. ✅ Login step pattern: konsisten pakai `{BASE_URL_<PRODUCT>}`
5. ✅ Credential examples: konsisten pakai `ACCOUNT_<PRODUCT>_{ROLE}`
6. ✅ Base URL pattern: konsisten pakai `{BASE_URL_<PRODUCT>}`
7. ✅ HTTP method detection: ambil dari request pertama (limitasi diketahui)
8. ✅ Scenario naming: `User Successfully [Action]` untuk positive, `User Failed to [Action] - [Reason]` untuk negative
