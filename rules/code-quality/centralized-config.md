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

#### 4a. Magic-string hanya bila LITERAL berulang

**WAJIB saat melaporkan magic-string:** hitung kemunculan **literal string itu sendiri**
di diff, bukan kemunculan variabel yang memegangnya.

```typescript
// PelaporanFlow.ts
const note = "Penjelasan otomatis QA.";   // ← satu-satunya literal (1x)
await submit(note);
await submit(note);                        // ← ini referensi variabel, BUKAN literal
```

Menghitung `submit(note)` sebagai pengulangan literal adalah **salah hitung**. Di contoh
di atas literal muncul **1 kali**; angka 3 berasal dari pemakaian variabel.

**Cara memverifikasi sebelum melapor:**
1. Cari literal di diff (`"..."`, `'...'`, `` `...` ``). Hitung kemunculannya.
2. Bila literal muncul **1 kali** dan dideklarasikan sebagai `const`/`final`/variabel
   bernama, **jangan** laporkan magic-string — itu sudah pola yang benar.
3. Bila literal muncul **≥2 kali sebagai literal** (bukan lewat variabel), barulah
   magic-string. Sebutkan jumlah persisnya dan kutip tiap barisnya.

#### 4b. Sekali deklarasi lalu dipakai ulang = PATUH

**String yang dideklarasikan sekali sebagai `const` (atau setara) lalu dipakai ulang
melalui variabelnya adalah PATUH, bukan pelanggaran magic-string.**

```typescript
// ✅ PATUH - jangan flag, jangan sarankan "deklarasikan sebagai const"
const note = "Penjelasan otomatis QA.";
await fillNote(note);
await verifyNote(note);
```

**Jangan lakukan:**
- ❌ Menyarankan "deklarasikan sebagai `const`" ketika `const`-nya **sudah ada**.
- ❌ Menganggap pemakaian variabel sebagai pengulangan nilai.
- ❌ Melaporkan magic-string tanpa menghitung literal di diff lebih dulu.

**Yang tetap boleh dilaporkan:** nilai yang sama ditulis sebagai literal di beberapa
tempat berbeda (mis. `"Penjelasan otomatis QA."` di dua file terpisah), atau literal
yang seharusnya berasal dari config terpusat (URL, credential, timeout) — untuk kasus
konfigurasi, gunakan bagian 1–3 di atas.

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

### 6. Unused Import Verification

**WAJIB sebelum melaporkan unused import:**

Jangan hanya memeriksa apakah identifier muncul di luar baris import. Anda harus memverifikasi bahwa identifier tersebut **benar-benar tidak digunakan** di seluruh file.

**Cara verifikasi yang benar:**
1. Cari semua kemunculan identifier di file (selain di baris import itu sendiri)
2. Periksa apakah identifier digunakan sebagai:
   - Function call: `expect(...)`, `test(...)`, `describe(...)`
   - Type annotation: `const x: SomeType = ...`
   - Decorator: `@SomeDecorator`
   - JSX element: `<SomeComponent />`
   - Property access: `SomeModule.someFunction()`

**Contoh FALSE POSITIVE yang harus dihindari:**

```typescript
import { test, expect } from '@playwright/test';

test('example', async ({ page }) => {
  expect(value).toBeGreaterThan(0);  // ← expect DIGUNAKAN di sini
});
```

❌ **JANGAN laporkan** "Unused import: 'expect'" karena `expect` jelas digunakan pada baris 5.

✅ **Hanya laporkan unused import jika:**
- Identifier tidak muncul sama sekali di luar baris import
- Identifier hanya muncul di komentar atau string literal
- Identifier di-import tapi tidak ada satupun fungsi/method yang memanggilnya

**Common framework imports yang sering salah di-flag:**
- `expect` dari test frameworks (Playwright, Jest, Vitest) — digunakan untuk assertions
- `test`, `describe`, `it` — digunakan untuk test definitions
- `beforeEach`, `afterEach`, `beforeAll`, `afterAll` — digunakan untuk test hooks
- React hooks: `useState`, `useEffect`, dll — digunakan di component body
- Utility functions yang mungkin hanya dipakai di test tertentu

## Referensi

- [R10: ENV Prefix](r01-r21-review-policy.md#r10-env-prefix)
- [QA-GEN-001: API Test Generation](../qa-generation/api-test-generation.md)
