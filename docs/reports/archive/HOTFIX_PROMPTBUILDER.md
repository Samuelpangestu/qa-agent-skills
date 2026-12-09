# Hotfix: 8 Kontradiksi PromptBuilder.java

**Tanggal:** 3 Desember 2026  
**Status:** DRAFT untuk MR ke peruri-qa/api-test-core  
**Branch:** `fix/prompt-builder-contradictions`

## Ringkasan

PromptBuilder.java (895 baris) mengandung 8 kontradiksi yang menyebabkan AI generate test scenarios dengan format yang inkonsisten. Hotfix ini menyelesaikan semua kontradiksi dengan memilih satu sisi yang paling konsisten dengan QA-GEN-001 rules.

## 8 Kontradiksi dan Resolusi

### 1. Credential Format (Line 29 vs 62-67, 99)

**Kontradiksi:**
- Line 29: `ACCOUNT_{PRODUCT}_{ROLE} format (no STAGING prefix)` ✅
- Line 62-67: `{ACCOUNT_STAGING_{PRODUCT}_ADMIN_EMAIL}` ❌ (pakai STAGING prefix)
- Line 99: `ACCOUNT_STAGING_{PRODUCT}_{ROLE}_EMAIL/PASSWORD` ❌ (pakai STAGING prefix)

**Resolusi:** Pilih format TANPA STAGING prefix (sesuai line 29 dan QA-GEN-001).

**Fix:**
```java
// Line 62-67: Ganti semua {ACCOUNT_STAGING_{PRODUCT}_ADMIN_EMAIL} dengan {ACCOUNT_{PRODUCT}_ADMIN_EMAIL}
// Line 99: Ganti ACCOUNT_STAGING_{PRODUCT}_{ROLE}_EMAIL/PASSWORD dengan ACCOUNT_{PRODUCT}_{ROLE}_EMAIL/PASSWORD
```

**Contoh setelah fix:**
```java
// Line 62 (sebelum):
prompt.append("    | 1  | Valid email, invalid password          | \"{ACCOUNT_STAGING_").append(productName).append("_ADMIN_EMAIL}\"    | \"wrongpassword\"                          | 400        | \"Username/Password Anda Salah\" |\n");

// Line 62 (sesudah):
prompt.append("    | 1  | Valid email, invalid password          | \"{ACCOUNT_").append(productName).append("_ADMIN_EMAIL}\"    | \"wrongpassword\"                          | 400        | \"Username/Password Anda Salah\" |\n");
```

### 2. Variable Placeholder Format (Line 31 vs 186)

**Kontradiksi:**
- Line 31: `Use <Variable> format for Examples table data, {VARIABLE} format for scenario headers or base url` ✅
- Line 186: `Use {VARIABLE} format for placeholders, not <Variable>` ❌ (kontradiksi langsung)

**Resolusi:** Pilih format yang membedakan konteks (sesuai line 31 dan QA-GEN-001):
- `<Variable>` untuk Examples table data
- `{VARIABLE}` untuk scenario headers atau base URL

**Fix:**
```java
// Line 186: Ganti dengan penjelasan yang lebih jelas
prompt.append("5. Use <Variable> format for Examples table data (e.g., <Credential>, <StatusCode>), {VARIABLE} format for scenario headers or base url (e.g., {BASE_URL_<PRODUCT>})\n");
```

### 3. Status Code untuk Invalid Input (Line 68-72)

**Kontradiksi:**
- Line 68-72: Whitespace/SQLi/XSS return 500 ❌ (seharusnya 400 untuk bad input)

**Resolusi:** Ganti semua 500 menjadi 400 untuk invalid input (sesuai QA-GEN-001).

**Fix:**
```java
// Line 68: Ganti 500 dengan 400
prompt.append("    | 7  | Whitespace only in credentials         | \" \"                                          | \" \"                                    | 400        | \"Invalid credentials format\"      |\n");

// Line 70: Ganti 500 dengan 400
prompt.append("    | 9  | SQL injection attempt                  | \"' OR 1=1 --\"                               | \"' OR 1=1 --\"                         | 400        | \"Invalid input format\"            |\n");

// Line 71: Ganti 500 dengan 400
prompt.append("    | 10 | XSS payload                           | \"<script>alert(1)</script>\"                 | \"<script>alert(1)</script>\"           | 400        | \"Invalid input format\"            |\n");

// Line 72: Ganti 500 dengan 400
prompt.append("    | 11 | Special characters in credentials      | \"<()&*#$%!\"                                 | \"<()&*#$%!\"                           | 400        | \"Invalid input format\"            |\n");
```

### 4. Scenario Naming Convention (Line 76-84 vs 807-810)

**Kontradiksi:**
- Line 76-84: `User Successfully [Action]` dan `User Failed to [Action] - [Reason]` ✅
- Line 807-810: Sama, tapi dengan tambahan "via API" / "via Web Interface" ❌ (inkonsisten)

**Resolusi:** Pilih format yang lebih sederhana (sesuai line 76-84 dan QA-GEN-001).

**Fix:**
```java
// Line 807-810: Hapus atau ganti dengan referensi ke line 76-84
// Opsi 1: Hapus entirely
// Opsi 2: Ganti dengan komentar referensi
prompt.append("SCENARIO NAMING CONVENTIONS (see above):\n");
prompt.append("- Follow the pattern shown in lines 76-84\n");
```

### 5. Variable Naming Convention (Line 99)

**Kontradiksi:**
- Line 99: `ACCOUNT_STAGING_{PRODUCT}_{ROLE}_EMAIL/PASSWORD` ❌ (pakai STAGING prefix)
- Line 29: `ACCOUNT_{PRODUCT}_{ROLE}` ✅ (tanpa STAGING prefix)

**Resolusi:** Sudah tercakup di fix #1.

### 6. Base URL Pattern (Line 28 vs 100)

**Kontradiksi:**
- Line 28: `Use {BASE_URL_<PRODUCT>} format` ✅ (tanpa STAGING prefix)
- Line 100: `BASE_URL_{PRODUCT}` ✅ (sama, tapi format berbeda)

**Resolusi:** Kedua format sebenarnya sama, tapi perlu konsistensi. Pilih format line 28.

**Fix:**
```java
// Line 100: Ganti dengan format yang sama
prompt.append("- Base URL: {BASE_URL_").append(productName).append("}\n");
```

### 7. HTTP Method Detection (Line 295-299)

**Limitasi:**
- PromptBuilder hanya mengambil method dari request pertama
- Untuk collection dengan multiple methods, ini bisa menyebabkan inkonsistensi

**Resolusi:** Tambahkan komentar untuk dokumentasi limitasi.

**Fix:**
```java
// Tambahkan komentar di line 295
// NOTE: This method only takes the HTTP method from the first request.
// For collections with multiple methods, consider splitting into separate feature files.
```

### 8. Login Step Pattern (Line 37-41 vs 112)

**Kontradiksi:**
- Line 37-41: `Given client login on "{PRODUCT}" with credential "<Credential>" and sends a POST request to "{BASE_URL_<PRODUCT>}/auth/login"` ✅
- Line 112: Sama, tapi dengan format yang sedikit berbeda ❌

**Resolusi:** Pastikan semua login step menggunakan format yang sama persis.

**Fix:**
```java
// Line 112: Pastikan format sama dengan line 37-41
prompt.append("  Given client login on \"").append(productName).append("\" with credential \"<Credential>\" and sends a POST request to \"{BASE_URL_").append(productName).append("}/auth/login\"\n");
```

## Testing Plan

Setelah hotfix diterapkan:

1. **Unit Test:** Generate test scenarios dari sample Postman collection
2. **Verify:** Pastikan semua credential format konsisten (tanpa STAGING prefix)
3. **Verify:** Pastikan variable placeholder format benar (<Variable> vs {VARIABLE})
4. **Verify:** Pastikan status code untuk invalid input = 400 (bukan 500)
5. **Verify:** Pastikan scenario naming konsisten

## MR Description

```
fix: resolve 8 contradictions in PromptBuilder.java

This hotfix resolves 8 contradictions that caused inconsistent test scenario generation:

1. Credential format: Remove STAGING prefix (line 62-67, 99)
2. Variable placeholder: Clarify <Variable> vs {VARIABLE} usage (line 186)
3. Status codes: Change 500 to 400 for invalid input (line 68-72)
4. Scenario naming: Remove duplicate/inconsistent conventions (line 807-810)
5. Variable naming: Already covered in fix #1
6. Base URL pattern: Ensure consistency (line 100)
7. HTTP method detection: Add documentation comment (line 295)
8. Login step pattern: Ensure exact format consistency (line 112)

All fixes align with QA-GEN-001 rules in qa-agent-skills repository.

Testing:
- Generate test scenarios from sample Postman collection
- Verify credential format consistency
- Verify variable placeholder format
- Verify status codes for invalid input
- Verify scenario naming consistency

Related: qa-agent-skills/rules/qa-generation/api-test-generation.md
```

## Checklist

- [ ] Apply all 8 fixes to PromptBuilder.java
- [ ] Run unit tests
- [ ] Generate sample test scenarios
- [ ] Verify consistency
- [ ] Create MR to peruri-qa/api-test-core
- [ ] Add MR description
- [ ] Request review dari Pingu
- [ ] Wait for approval (jangan merge sendiri)

## Catatan Penting

**JANGAN merge MR ini sebelum Pingu verifikasi + Samuel setuju.** Ini mengubah core generation logic yang digunakan oleh semua consumer.
