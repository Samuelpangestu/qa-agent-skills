---
name: qa-web-automation
description: Generate Playwright test code untuk web automation dengan best practices dan struktur yang standar.
version: 1.0.0
last_updated: 2026-12-08
status: Belum divalidasi Samuel
priority: Belum ditentukan
validated_by: Samuel
---

# QA Web Automation (General)

Buat, perbaiki, atau jalankan test web automation Playwright yang stabil, mudah dirawat, dan mengikuti best practices. Skill ini untuk proyek apa pun — tidak spesifik ke framework internal Peruri.

## Kapan Dipakai

- Saat QA perlu membuat test automation baru dari skenario yang sudah ada
- Saat QA perlu memperbaiki test automation yang gagal atau tidak stabil
- Saat QA perlu menjalankan test automation dan melaporkan hasilnya
- Saat QA perlu review kualitas test automation yang sudah ada

## Kapan TIDAK Dipakai

- Saat perlu generate test untuk repo INADigital Speed lane — gunakan `qa-web-automation-peruri`
- Saat perlu generate skenario QATM — gunakan `qatm-content-generator`
- Saat perlu review test code compliance — gunakan `ai-review-compliance`
- Saat perlu membuat dokumen (Test Plan, SIT Report, UAT) — gunakan `test-plan-doc`, `test-reporting`, atau `uat-doc`

## Aplikasi Demo untuk Testing

Repo ini menyediakan aplikasi demo login sederhana di `examples/qa-web-automation/demo-app/` untuk keperluan testing end-to-end.

### Cara Menjalankan Demo App

```bash
cd examples/qa-web-automation/demo-app
npm install
npm start
```

Aplikasi akan berjalan di `http://localhost:3000`.

### Kredensial Test

- **Valid:** username=`admin`, password=`password123`
- **Invalid:** username/password selain di atas

### Contoh Test dengan Demo App

Lihat `examples/qa-web-automation/demo-login.spec.ts` untuk contoh test Playwright yang bisa langsung dijalankan terhadap demo app ini.

```bash
# Dari root repo
cd examples/qa-web-automation
npm install
npx playwright test demo-login.spec.ts
```

## Quick Start Guide — Setup Proyek dari Nol

**Untuk proyek yang belum punya Playwright:**

```bash
# 1. Inisialisasi proyek Node.js (jika belum ada package.json)
npm init -y

# 2. Install Playwright Test
npm install --save-dev @playwright/test

# 3. Install browser (Chromium untuk test web)
npx playwright install chromium

# 4. Buat struktur folder minimal
mkdir -p tests

# 5. Buat file konfigurasi playwright.config.ts
```

**Struktur folder minimal:**
```
project-root/
├── package.json
├── playwright.config.ts
├── tests/
│   └── example.spec.ts
└── .env (optional, untuk data test)
```

**Template playwright.config.ts:**
```typescript
import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './tests',
  timeout: 30000,
  expect: {
    timeout: 5000
  },
  use: {
    baseURL: process.env.BASE_URL || 'http://localhost:3000',
    trace: 'on-first-retry',
  },
  projects: [
    {
      name: 'chromium',
      use: { browserName: 'chromium' },
    },
  ],
});
```

## Setup Environment Variables

**Untuk menyimpan data test (kredensial, URL, dll):**

**1. Buat file `.env` di root proyek:**
```bash
# .env
BASE_URL=http://localhost:3000
USERNAME_TEST=admin
PASSWORD_TEST=password123
```

**2. Install dotenv (optional, untuk load .env di Node.js):**
```bash
npm install --save-dev dotenv
```

**3. Load .env di playwright.config.ts:**
```typescript
import { defineConfig } from '@playwright/test';
import dotenv from 'dotenv';

dotenv.config(); // Load .env file

export default defineConfig({
  // ... config lainnya
  use: {
    baseURL: process.env.BASE_URL,
  },
});
```

**4. Akses di test file:**
```typescript
import { test, expect } from '@playwright/test';

test('login test', async ({ page }) => {
  const username = process.env.USERNAME_TEST;
  const password = process.env.PASSWORD_TEST;
  
  await page.goto('/login');
  await page.getByLabel('Username').fill(username);
  await page.getByLabel('Password').fill(password);
  await page.getByRole('button', { name: 'Login' }).click();
});
```

**5. Buat `.env.example` untuk dokumentasi (tanpa nilai asli):**
```bash
# .env.example
BASE_URL=http://localhost:3000
USERNAME_TEST=
PASSWORD_TEST=
```

**Catatan:** Jangan commit `.env` ke git! Tambahkan ke `.gitignore`:
```
.env
```

## Contoh Lengkap — Login Test (Copy-Paste Ready)

**File: `tests/login.spec.ts`**
```typescript
import { test, expect } from '@playwright/test';

test.describe('Login Functionality', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/login');
  });

  test('@positive @high @login TC-LOGIN-001 Login berhasil dengan kredensial valid', async ({ page }) => {
    await test.step('Input username', async () => {
      await page.getByLabel('Username').fill(process.env.USERNAME_TEST || '');
    });

    await test.step('Input password', async () => {
      await page.getByLabel('Password').fill(process.env.PASSWORD_TEST || '');
    });

    await test.step('Click login button', async () => {
      await page.getByRole('button', { name: 'Login' }).click();
    });

    await test.step('Verify success message', async () => {
      const message = page.locator('#message');
      await expect(message).toBeVisible();
      await expect(message).toHaveClass(/success/);
      await expect(message).toContainText('Login berhasil');
    });
  });

  test('@negative @high @login TC-LOGIN-002 Login gagal dengan kredensial salah', async ({ page }) => {
    await test.step('Input wrong credentials', async () => {
      await page.getByLabel('Username').fill('wronguser');
      await page.getByLabel('Password').fill('wrongpass');
    });

    await test.step('Click login button', async () => {
      await page.getByRole('button', { name: 'Login' }).click();
    });

    await test.step('Verify error message', async () => {
      const message = page.locator('#message');
      await expect(message).toBeVisible();
      await expect(message).toHaveClass(/error/);
      await expect(message).toContainText('Login gagal');
    });
  });
});
```

**Cara menjalankan:**
```bash
npx playwright test tests/login.spec.ts
```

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

Untuk contoh spec Playwright, lihat [`examples/qa-web-automation/login-example.spec.ts`](../../examples/qa-web-automation/login-example.spec.ts).

## Cara Verifikasi

1. Jalankan test di environment yang diminta: `npx playwright test <spec-path>`
2. Baca hasil aktual dan failure evidence
3. Pastikan semua assertion pass
4. Jalankan quality check (jika ada): `npm run lint`, `npm run type-check`
5. Pastikan tidak ada `test.only`, `waitForTimeout`, atau hardcode kredensial

## Troubleshooting

### Browser tidak terinstall
**Masalah:** Error "Executable doesn't exist" atau "browser not found"

**Solusi:**
```bash
# Install Chromium browser
npx playwright install chromium

# Install semua browser (Chromium, Firefox, WebKit)
npx playwright install

# Install dengan dependencies (Linux only)
npx playwright install --with-deps chromium
```

### Server tidak running saat test
**Masalah:** Error "net::ERR_CONNECTION_REFUSED" atau "Failed to fetch"

**Solusi:**
1. Pastikan server aplikasi berjalan sebelum test
2. Atau gunakan `webServer` config di `playwright.config.ts`:
```typescript
export default defineConfig({
  webServer: {
    command: 'npm run dev',
    port: 3000,
    timeout: 120000,
    reuseExistingServer: !process.env.CI,
  },
});
```

### Element tidak ditemukan
**Masalah:** Error "locator.click: Error: strict mode violation" atau "waiting for locator"

**Solusi:**
1. Gunakan locator yang lebih spesifik:
```typescript
// ❌ Salah - terlalu generic
await page.locator('button').click();

// ✅ Benar - spesifik dengan role dan name
await page.getByRole('button', { name: 'Submit' }).click();
```

2. Tunggu element visible sebelum interaksi:
```typescript
await expect(page.getByRole('button')).toBeVisible();
await page.getByRole('button').click();
```

3. Check apakah element ada di DOM:
```typescript
const button = page.getByRole('button');
await expect(button).toHaveCount(1);
```

### Timeout error
**Masalah:** Error "Timeout 30000ms exceeded"

**Solusi:**
1. Tingkatkan timeout untuk specific test:
```typescript
test('slow test', async ({ page }) => {
  test.setTimeout(60000); // 60 detik
  // ... test code
});
```

2. Atau tingkatkan timeout global di config:
```typescript
export default defineConfig({
  timeout: 60000, // 60 detik per test
  expect: {
    timeout: 10000, // 10 detik per assertion
  },
});
```

3. Gunakan auto-waiting Playwright (jangan pakai `waitForTimeout`):
```typescript
// ❌ Salah
await page.waitForTimeout(3000);
await page.click('button');

// ✅ Benar - Playwright auto-wait
await page.click('button');
```

### Environment variables tidak terbaca
**Masalah:** `process.env.VARIABLE` returns `undefined`

**Solusi:**
1. Pastikan `.env` file ada di root project
2. Install dan load `dotenv` di `playwright.config.ts`:
```typescript
import dotenv from 'dotenv';
dotenv.config();
```

3. Restart test runner setelah update `.env`
4. Check nama variable (case-sensitive):
```bash
# .env
BASE_URL=http://localhost:3000  # ✅ UPPERCASE

# test file
process.env.BASE_URL  # ✅ Match
process.env.base_url  # ❌ Wrong case
```

### Test pass lokal tapi fail di CI
**Masalah:** Test berjalan di lokal tapi timeout/fail di CI environment

**Solusi:**
1. Gunakan `webServer` config untuk auto-start server
2. Tambahkan retry untuk flaky tests:
```typescript
export default defineConfig({
  retries: process.env.CI ? 2 : 0,
});
```

3. Jalankan browser di headless mode di CI:
```typescript
export default defineConfig({
  use: {
    headless: true,
  },
});
```

4. Check resource limits di CI (memory, CPU)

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

## Rules Reference

Skill ini mengikuti rules dari `qa-agent-skills/rules/`:

| Rule ID | Category | Deskripsi |
|---------|----------|-----------|
| [CODE-QUAL-001](../../rules/code-quality/centralized-config.md) | code-quality | Centralized configuration — gunakan environment variables untuk URL, credentials, timeouts |
| [CODE-QUAL-002](../../rules/code-quality/dry-principle.md) | code-quality | DRY principle — reuse step definitions, helper methods, test data |
| [CODE-QUAL-003](../../rules/code-quality/assertion-quality.md) | code-quality | Assertion quality — meaningful assertions, no self-comparison, use web-first assertions |
| [AUTO-CONT-001](../../rules/automation-contract/execution-tags.md) | automation-contract | Execution tags — format `@<module>-<submodule>-<suite>-<env>` di setiap scenario |
| [AUTO-CONT-002](../../rules/automation-contract/environment-config.md) | automation-contract | Environment configuration — environment switching, secret management |
| [SCENARIO-GEN-001](../../rules/scenario-generation/scenario-development-standards.md) | scenario-generation | Scenario development — 1 Positive + 1 Negative + 1 Edge per AC, Given/When/Then format |

**Cara pakai:** Saat membuat atau review test automation, pastikan semua rules di atas dipenuhi. Setiap violation akan di-flag oleh AI review sesuai severity yang tercantum di rule.

## Detail Skill

### Siapa Pengguna

| Pengguna | Fungsi skill ini untuk mereka |
|----------|------------------------------|
| QA Engineer (general) | Membuat test Playwright untuk proyek apa pun — tidak perlu tahu framework internal |
| QA Engineer (non-Peruri) | Skill ini satu-satunya opsi untuk proyek di luar INADigital |
| Developer | Menulis test automation untuk aplikasi sendiri |
| Agent lain | Dipanggil saat agent diminta "buat test Playwright untuk proyek X" |

### Input — Apa yang Dibutuhkan

| Input | Wajib/Opsional | Sumber |
|-------|---------------|--------|
| Skenario test / test case | Wajib | User, QATM, atau dokumen requirement |
| URL target aplikasi | Wajib | User |
| Environment (dev/staging/prod) | Wajib | User |
| Data test (kredensial, dll) | Wajib | User — skill TIDAK menyediakan |
| Konfigurasi Playwright existing | Opsional | `playwright.config.ts` di project |
| Helper/fixture existing | Opsional | Project (login, OTP, dll) |

### Workflow — Langkah Detail

1. **Pahami skenario**: baca requirement/acceptance criteria, identifikasi langkah utama, tentukan data test, identifikasi expected result
2. **Setup konfigurasi**: pastikan Playwright terinstall, gunakan config existing, reuse helper/fixture, gunakan env vars
3. **Tulis test**:
   - Locator: `getByTestId` > `getByRole` > `getByLabel` > CSS stabil > XPath (terakhir)
   - Assertion: web-first (`expect(locator).toBeVisible()`, dll) — bukan `isVisible()` atau `count()`
   - Struktur: 1 test = 1 skenario bisnis, `test.step()` untuk grouping
   - Tag: `@positive`/`@negative`, severity (`@critical`/`@high`/`@medium`/`@low`), TC ID
   - Data: env vars, generate unik sekali per test, reuse untuk assertion dan cleanup
   - Cleanup: hapus data test sendiri, jangan hapus shared data
4. **Verifikasi**: jalankan `npx playwright test <spec-path>`, baca hasil, perbaiki defect, ulangi
5. **Laporkan**: outcome, source, scope, change, browser result, quality, evidence, remaining

### Output — Apa yang Diharapkan

| Output | Format |
|--------|--------|
| File test Playwright | `.spec.ts` atau `.test.ts` |
| Laporan hasil | Outcome + source + scope + change + browser + quality + evidence + remaining |
| Test pass di environment target | `npx playwright test` — semua pass |

### Rule/Standar yang Ditegakkan

| Standar | Rule ID | Deskripsi |
|---------|---------|-----------|
| Centralized config | CODE-QUAL-001 | Env vars untuk URL, credentials, timeouts — NO hardcode |
| DRY principle | CODE-QUAL-002 | Reuse helper, jangan duplikasi setup/login |
| Assertion quality | CODE-QUAL-003 | Web-first assertions, meaningful, no self-comparison |
| Execution tags | AUTO-CONT-001 | Format `@<module>-<submodule>-<suite>-<env>` |
| Environment config | AUTO-CONT-002 | Environment switching, secret management |
| Scenario standards | SCENARIO-GEN-001 | 1 Positive + 1 Negative + 1 Edge per AC, Given/When/Then |
| Playwright best practices | (community) | Locator stabil, web-first assertion, no `waitForTimeout`, no `test.only` |
| Naming & tagging | (community) | Title deskriptif, tag lengkap, file kebab-case |

### Contoh Hasil

**Test compliant — siap commit:**
```typescript
import { test, expect } from '@playwright/test';

test.describe('Login Functionality', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/login');
  });

  test('@positive @high @login TC-LOGIN-001 Login berhasil dengan kredensial valid', async ({ page }) => {
    await test.step('Input credentials', async () => {
      await page.getByLabel('Username').fill(process.env.USERNAME_TEST || '');
      await page.getByLabel('Password').fill(process.env.PASSWORD_TEST || '');
    });

    await test.step('Submit login', async () => {
      await page.getByRole('button', { name: 'Login' }).click();
    });

    await test.step('Verify dashboard', async () => {
      await expect(page).toHaveURL('/dashboard');
      await expect(page.locator('h1')).toContainText('Welcome');
    });
  });
});
```

**Laporan hasil verifikasi:**
```text
Outcome: verified locally
Source: repo qa-agent-skills, branch docs/skill-detail, commit abc123
Scope: tests/login.spec.ts, TC-LOGIN-001
Browser: npx playwright test tests/login.spec.ts, 1 passed, 0 failed, 5.2s
Quality: npx eslint tests/, 0 errors, 0 warnings
Evidence: test-results/ (sanitized)
Remaining: none
```

### Batasan

| Batasan | Keterangan |
|---------|-----------|
| Panduan agent, bukan worker | Tidak menyediakan guard repair otomatis, browser hosted, atau reporting Platform |
| Tidak menyediakan kredensial | User harus menyediakan data test sendiri |
| Tidak menjamin test pass | Pass bergantung pada kualitas aplikasi dan test data |
| Tidak mengotorisasi merge/deploy | Skill ini hanya untuk membuat dan memverifikasi test |
| Tidak spesifik Peruri | Untuk Speed lane INADigital, gunakan `qa-web-automation-peruri` |

### Pemetaan ke Template & Referensi

| Komponen Skill | Template/Referensi | Lokasi |
|---------------|-------------------|--------|
| Demo app | `examples/qa-web-automation/demo-app/` | Repo ini |
| Demo test | `examples/qa-web-automation/demo-test.spec.ts` | Repo ini |
| Contoh login test | `examples/qa-web-automation/login-example.spec.ts` | Repo ini |
| Playwright config template | `playwright.config.ts` (template di SKILL.md) | SKILL.md § Quick Start |
| Rules | CODE-QUAL-001..003, AUTO-CONT-001..002, SCENARIO-GEN-001 | `rules/` |
| lackeyjb/playwright-skill | MIT, v5.0.0 | GitHub |
| Playwright docs | Official | playwright.dev |

## References

Skill ini diadaptasi dari referensi berikut (semua MIT):
- [lackeyjb/playwright-skill](https://github.com/lackeyjb/playwright-skill) (3.337★, v5.0.0) — Playwright automation umum
- [testdino-hq/playwright-skill](https://github.com/testdino-hq/playwright-skill) (429★) — Playwright best practices
- [currents-dev/playwright-best-practices-skill](https://github.com/currents-dev/playwright-best-practices-skill) (448★) — Playwright best practices
- [LambdaTest/agent-skills](https://github.com/LambdaTest/agent-skills) (399★, 46 skill) — Test automation skill registry
- [a-saven/agent-skills](https://github.com/a-saven/agent-skills) — Playwright MCP QA
