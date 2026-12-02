---
name: qa-web-automation
description: Buat, perbaiki, atau jalankan test web automation Playwright yang stabil dan mudah dirawat untuk proyek apa pun, tanpa perlu tahu framework internal Peruri.
---

# QA Web Automation (General)

Buat, perbaiki, atau jalankan test web automation Playwright yang stabil, mudah dirawat, dan mengikuti best practices. Skill ini untuk proyek apa pun — tidak spesifik ke framework internal Peruri.

## Kapan Dipakai

- Saat QA perlu membuat test automation baru dari skenario yang sudah ada
- Saat QA perlu memperbaiki test automation yang gagal atau tidak stabil
- Saat QA perlu menjalankan test automation dan melaporkan hasilnya
- Saat QA perlu review kualitas test automation yang sudah ada

## Input yang Dibutuhkan

- Skenario test atau test case yang akan diotomasi
- URL target aplikasi yang akan diuji
- Environment test (development, staging, production)
- Data test yang diperlukan (username, password, dll) — disediakan oleh user atau dari test data sheet
- Requirement atau acceptance criteria yang akan diverifikasi

## Langkah Kerja

### 1. Pahami Skenario dan Konteks

- Baca requirement atau acceptance criteria yang akan diverifikasi
- Identifikasi langkah-langkah utama dalam skenario
- Tentukan data test yang diperlukan
- Identifikasi expected result untuk setiap langkah

### 2. Setup dan Konfigurasi

- Pastikan Playwright sudah terinstall di project
- Gunakan konfigurasi Playwright yang sudah ada di project (jika ada)
- Gunakan helper/fixture yang sudah ada untuk login, OTP, dll — jangan duplikasi
- Gunakan environment variables untuk URL dan kredensial — jangan hardcode

### 3. Tulis Test Automation

Ikuti prinsip berikut:

**Locator yang Stabil:**
- Prefer `getByTestId`, `getByRole`, `getByLabel`, lalu CSS yang stabil
- XPath adalah pilihan terakhir
- Hindari locator yang bergantung pada teks yang bisa berubah
- Scope locator ke container yang tepat bila ada label duplikat

**Web-First Assertion:**
- Gunakan `expect(locator).toBeVisible()`, `toHaveText()`, `toHaveValue()`, dll
- Hindari `isVisible()` atau `count()` sebagai assertion — mereka tidak menunggu
- Gunakan auto-waiting Playwright — jangan tambahkan `waitForTimeout`

**Struktur Test yang Jelas:**
- Satu test = satu skenario bisnis
- Gunakan `test.step()` untuk mengelompokkan langkah-langkah
- Berikan nama test yang jelas dan deskriptif
- Sertakan tag yang sesuai: `@positive` atau `@negative`, severity (`@critical`, `@high`, `@medium`, `@low`)

**Data Test:**
- Gunakan environment variables untuk kredensial dan URL
- Generate data unik sekali per test bila diperlukan (misal: nama record baru)
- Reuse nilai yang sudah di-generate untuk assertion dan cleanup
- Jangan hardcode data test di dalam test

**Cleanup:**
- Hapus data test yang dibuat oleh test (jika diperlukan)
- Scope cleanup hanya ke data yang dibuat oleh test itu sendiri
- Jangan hapus data shared atau data milik test lain

### 4. Verifikasi Test

- Jalankan test di environment yang diminta
- Baca hasil aktual dan failure evidence (jika ada)
- Perbaiki defect script yang terbukti — jangan melemahkan assertion
- Ulangi verifikasi setelah edit source terakhir
- Pastikan semua Example/data row sudah diuji

### 5. Laporkan Hasil

Berikan laporan ringkas:
- Path spec yang diubah/dibuat
- Branch/revision source
- Environment dan actor yang dipakai
- Perintah verifikasi yang dijalankan
- Hasil browser (pass/fail/blocked)
- Hasil quality check (jika ada)
- Evidence path (sanitized)
- Blocker yang tersisa (jika ada)

## Output yang Diharapkan

- Test automation Playwright yang stabil dan mudah dirawat
- Test lolos di environment yang diminta
- Test mengikuti best practices (locator stabil, web-first assertion, tanpa `waitForTimeout`)
- Laporan hasil yang ringkas dan bisa di-review

## Template yang Dipakai

Skill ini tidak memakai template dokumen. Output adalah source code test automation (`.spec.ts` atau `.test.ts`).

Untuk contoh spec Playwright, lihat [`examples/qa-web-automation/login-success.spec.ts`](../../examples/qa-web-automation/login-success.spec.ts).

## Cara Verifikasi

1. Jalankan test di environment yang diminta: `npx playwright test <spec-path>`
2. Baca hasil aktual dan failure evidence
3. Pastikan semua assertion pass
4. Jalankan quality check (jika ada): `npm run lint`, `npm run type-check`
5. Pastikan tidak ada `test.only`, `waitForTimeout`, atau hardcode kredensial

## Batasan

- Skill ini adalah panduan agent, bukan worker QA Platform otomatis
- Skill ini tidak menyediakan guard repair otomatis, browser hosted, atau reporting Platform
- Skill ini tidak mengotorisasi merge atau deployment
- Skill ini tidak menyediakan kredensial atau akses ke environment test — user harus menyediakannya
- Skill ini tidak menjamin test pass — test pass bergantung pada kualitas aplikasi dan test data

## Format Laporan Akhir

```text
Outcome: draft | verified locally | blocked | failed
Source: repo, branch, commit/revision, uncommitted changes
Scope: spec paths, test IDs, Examples, environment and actor reference (no secrets)
Change: requested behavior and minimal correction
Browser: command, counts passed/failed/skipped/expected-failed and duration
Quality: command/version, blocking findings and advisory findings separately
Evidence: same-run sanitized report/trace paths; CI/MR link only if actually created
Remaining: unavailable checks, expected/actual blocker, next owner action
```

Jangan fabrikasi count, timing, hash source, link evidence, atau status CI.

## Cara Memahami Konteks

**Sumber konteks yang dibaca:**
1. Requirement atau acceptance criteria yang akan diverifikasi
2. Konfigurasi Playwright yang sudah ada di project
3. Helper/fixture yang sudah ada (login, OTP, dll)
4. Test yang sudah ada di project (untuk referensi pola)
5. Environment variables yang tersedia

**Urutan membaca:**
1. Baca requirement/acceptance criteria terlebih dahulu
2. Baca konfigurasi Playwright (playwright.config.ts)
3. Baca helper/fixture yang relevan
4. Baca test yang sudah ada di scope yang sama
5. Baca environment variables yang tersedia

**Bila konteks tidak cukup:**
- Tanyakan ke user untuk requirement yang tidak jelas
- Tanyakan ke user untuk data test yang tidak tersedia
- Tandai field sebagai `[Perlu dikonfirmasi]` — jangan dikarang

## Tujuan Tiap Field (dalam Test)

| Field | Tujuan | Contoh Isi yang Benar | Contoh Isi yang Salah |
|-------|--------|----------------------|----------------------|
| Test title | Menjelaskan skenario yang diuji | `@positive @high @login TC-LOGIN-001 Login berhasil` | `test 1` |
| Locator | Mengidentifikasi elemen UI dengan stabil | `page.getByRole('button', { name: 'Masuk' })` | `page.locator('div > button:nth-child(2)')` |
| Assertion | Memverifikasi hasil yang diharapkan | `await expect(page).toHaveURL('/dashboard')` | `await page.waitForTimeout(3000)` |
| Data test | Menyediakan data untuk test | `process.env.ACCOUNT_STAGING_USERNAME` | `'admin123'` |

## Standar yang Ditegakkan Skill Ini

### Standar Playwright Best Practices

**Standar apa:**
- Locator harus stabil dan semantik: `getByTestId`, `getByRole`, `getByLabel` (prioritas), lalu CSS stabil. XPath hanya pilihan terakhir.
- Assertion harus web-first: `expect(locator).toBeVisible()`, `toHaveText()`, `toHaveValue()`, dll. Bukan `isVisible()` atau `count()` yang tidak menunggu.
- DILARANG menggunakan `waitForTimeout` — gunakan auto-waiting Playwright.
- DILARANG commit `test.only` — ini akan membuat test lain tidak dijalankan di CI.
- Satu test = satu skenario bisnis yang jelas.
- Data test harus melalui environment variables — DILARANG hardcode kredensial.
- Cleanup data test yang dibuat oleh test (jika diperlukan).

**Sumber:**
- [lackeyjb/playwright-skill](https://github.com/lackeyjb/playwright-skill) (MIT, v5.0.0)
- [testdino-hq/playwright-skill](https://github.com/testdino-hq/playwright-skill) (MIT)
- [currents-dev/playwright-best-practices-skill](https://github.com/currents-dev/playwright-best-practices-skill) (MIT)
- [LambdaTest/agent-skills](https://github.com/LambdaTest/agent-skills) (MIT)
- Playwright official documentation

**Langkah verifikasi:**
1. Check semua locator menggunakan `getByRole`, `getByLabel`, `getByTestId`, atau CSS stabil (bukan XPath kecuali terpaksa)
2. Check semua assertion menggunakan web-first assertion (`expect(locator).toBeVisible()`, dll)
3. Check tidak ada `waitForTimeout` dalam kode
4. Check tidak ada `test.only` dalam kode
5. Check tidak ada hardcode kredensial (username, password, token) — semua via environment variables
6. Check setiap test memiliki minimal satu `expect(...)` yang bermakna
7. Jalankan `npx playwright test <spec-path>` dan pastikan semua test pass

### Standar Penamaan dan Tagging Test

**Standar apa:**
- Test title harus jelas dan deskriptif: menjelaskan skenario bisnis yang diuji
- Tag harus lengkap: `@positive` atau `@negative`, severity (`@critical`, `@high`, `@medium`, `@low`), dan TC ID
- Nama file spec harus deskriptif: `<feature>-<scenario>.spec.ts`

**Sumber:**
- Konvensi Playwright community
- ISTQB CTFL — test case naming conventions

**Langkah verifikasi:**
1. Check test title menjelaskan skenario bisnis (bukan "test 1" atau "test login")
2. Check tag lengkap: polarity, severity, TC ID
3. Check nama file deskriptif dan mengikuti konvensi kebab-case

## References

Skill ini diadaptasi dari referensi berikut (semua MIT):
- [lackeyjb/playwright-skill](https://github.com/lackeyjb/playwright-skill) (3.337★, v5.0.0) — Playwright automation umum
- [testdino-hq/playwright-skill](https://github.com/testdino-hq/playwright-skill) (429★) — Playwright best practices
- [currents-dev/playwright-best-practices-skill](https://github.com/currents-dev/playwright-best-practices-skill) (448★) — Playwright best practices
- [LambdaTest/agent-skills](https://github.com/LambdaTest/agent-skills) (399★, 46 skill) — Test automation skill registry
- [a-saven/agent-skills](https://github.com/a-saven/agent-skills) — Playwright MCP QA
