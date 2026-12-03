---
id: AUTO-CONT-001
title: "Execution Tags"
category: automation-contract
severity: BLOCKER
domains: api, web, performance
public: true
last_updated: 2026-12-03
source: ai_mr_api_automation_prompt.md, ai_mr_web_automation_prompt.md
---

# AUTO-CONT-001: Execution Tags

## Deskripsi

Setiap scenario/feature file WAJIB memiliki execution tags yang sesuai dengan Automation Contract QA Platform. Tags ini digunakan oleh Jenkins/CI untuk menjalankan test suite yang tepat.

## Kapan Berlaku

- Setiap kali menulis feature file baru
- Saat review MR yang mengubah tags
- Saat setup test suite di CI/CD

## Cara Patuh

### 1. Tag Format

**STANDAR:** Setiap Scenario/Scenario Outline WAJIB memiliki combined run-suite tag:

```
@<module>-<submodule>-<suite>-<env>
```

**Contoh:**
```gherkin
@inagov-inagov2026-daily-dev
Scenario: User successfully login
  ...

@meterai-meterai-personal-daily-staging
Scenario: User generate meterai
  ...
```

### 2. Tag Placement

**WAJIB:** Tag harus ada di level Scenario, bukan hanya di Feature level.

```gherkin
# ❌ SALAH - Hanya feature-level tag
@inagov-inagov2026-daily-dev
Feature: User Authentication

  Scenario: User login
    ...

# ✅ BENAR - Scenario-level tag
Feature: User Authentication

  @inagov-inagov2026-daily-dev
  Scenario: User login
    ...
```

### 3. Tag Components

**STANDAR:**
- `<module>`: Nama module (lowercase-kebab-case)
- `<submodule>`: Nama submodule (lowercase-kebab-case)
- `<suite>`: Suite name (boleh camelCase bila terdaftar di registry)
- `<env>`: Environment (dev, staging, prod)

**Contoh valid:**
```
@inagov-inagov2026-daily-dev
@meterai-meterai-personal-daily-staging
@cots-digitalSignatureApi-daily-dev
@hrisMonitoringProd-hrisMonitoringProd-daily-prod
```

### 4. camelCase vs kebab-case

**PENTING:** 
- Folder path SELALU lowercase-kebab-case: `design-chip/design-chip`
- Jenkins/QA dashboard contract key BOLEH camelCase: `designChip`
- Keduanya valid dan merupakan konvensi penamaan yang berbeda

**Contoh:**
```
# Folder: design-chip/design-chip/
# Contract key: designChip
# Tag: @designChip-designChip-daily-dev  ← VALID (camelCase)
```

### 5. Contract Registry

**WAJIB:** Tag harus terdaftar di QA Platform contract registry.

Jika contract key tidak dapat dibuktikan dari diff/context:
- Laporkan sebagai SUGGESTION: "Tag combined belum terverifikasi"
- JANGAN mengarang tag pengganti
- JANGAN memotong atau mengubah tag yang sudah ada

## Severity

| Violation | Severity |
|-----------|----------|
| Missing execution tag di Scenario | BLOCKER |
| Tag format tidak sesuai contract | BLOCKER |
| Tag hanya di Feature level (bukan Scenario) | BLOCKER |
| Tag tidak terdaftar di contract registry | SUGGESTION |
| camelCase tag yang terdaftar di registry | VALID (jangan flag) |

## Referensi

- [R4: Execution Tag Validation](r01-r21-review-policy.md#r4-execution-tag-validation)
- [R5: Execution Tag dengan Registry Tidak Tersedia](r01-r21-review-policy.md#r5-execution-tag-dengan-registry-tidak-tersedia)
- [QA Platform Contract Registry](https://docs.google.com/spreadsheets/d/1b2RBemEgo5B0YfUJHqAw8D0dH9Pg2Avgcncb7iz1PxY)
