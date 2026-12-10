---
name: qa-web-automation-peruri
description: Generate Playwright test code untuk framework internal Peruri dengan struktur dan konvensi yang sudah ditentukan.
version: 1.0.0
last_updated: 2026-12-08
status: Belum divalidasi Samuel
priority: P0
validated_by: Samuel
---

# QA Web Automation — Peruri Speed Lane

Buat, perbaiki, atau jalankan test Speed lane Playwright di repo INADigital yang lolos `speed doctor` + `speed check` + `speed run`, mengikuti standar penamaan, tagging, dan helper yang sudah ada.

Skill ini **spesifik untuk repo Playwright INADigital** yang menggunakan Speed lane. Untuk Playwright umum (proyek lain), gunakan skill `qa-web-automation`.

## Kapan Dipakai

- Saat QA INADigital perlu membuat test Speed baru di repo Playwright
- Saat QA perlu memperbaiki test Speed yang gagal `speed check` atau `speed run`
- Saat QA perlu menjalankan test Speed dan melaporkan hasilnya
- Saat QA perlu memahami standar penamaan, tagging, dan helper Speed lane

## Kapan TIDAK Dipakai

- Saat perlu generate test untuk proyek non-INADigital — gunakan `qa-web-automation`
- Saat perlu generate skenario QATM — gunakan `qatm-content-generator`
- Saat perlu review test code compliance — gunakan `ai-review-compliance`
- Saat perlu membuat dokumen (Test Plan, SIT Report, UAT) — gunakan `test-plan-doc`, `test-reporting`, atau `uat-doc`

## Prasyarat

**Skill ini MEMBUTUHKAN akses ke repository internal INADigital:**

1. **Repository Playwright INADigital** yang menggunakan Speed lane (contoh: `inadigital-web-test-automation-playwright`)
2. **Package `@peruri-qa/web-test-core`** — package internal yang menyediakan helper dan utilities Speed lane
3. **Test data sheet** — berisi kredensial test dan data yang dibutuhkan (biasanya di Google Sheets internal)
4. **Akses ke environment staging/production** — URL dan network access ke aplikasi yang akan di-test

**Jika Anda tidak memiliki akses ke resources di atas:**
- Gunakan skill `qa-web-automation` (general) sebagai gantinya
- Atau minta akses ke tim QA Lead Anda

Skill ini tidak dapat digunakan tanpa resources internal tersebut karena bergantung pada package dan konfigurasi spesifik INADigital.

## Input yang Dibutuhkan

- Skenario test atau TC ID yang akan diotomasi
- Project, module, submodule, feature (sesuai struktur Speed)
- URL target atau base URL environment
- Actor/role yang akan dipakai (username/password dari test data sheet)
- Environment (staging, production, dll)

## Langkah Kerja

### 1. Bind Request ke Repository

- Baca `docs/AI_SPEED_CONTEXT.md` di repo target (bila ada)
- Baca `AGENTS.md` di repo target
- Inspect package scripts, test configuration, dan test terdekat sebelum memilih path, tag, command, atau framework
- Jangan asumsikan setiap repo memakai Speed — pastikan repo ini memang menggunakan Speed lane

### 2. Konfirmasi Mode yang Diminta

**Create, extend, atau repair:** implementasi dan verifikasi scope yang diminta tanpa konfirmasi rutin di setiap langkah. Untuk repair, reproduksi atau inspect failure evidence sebelum membuat koreksi terkecil yang didukung.

**Run unchanged:** eksekusi source yang dipilih tanpa edit. Failure mengotorisasi diagnosis, bukan rewrite yang tidak diminta.

**Add steps:** pertahankan steps, Examples, dan assertions existing sambil menambahkan coverage yang diminta.

**Review/report:** berikan assessment yang diminta; jangan menjalankan atau publish hanya untuk mendapatkan pass.

### 3. Struktur File Speed

**Path:** `tests/speed/<project>/<module>/<submodule>/<feature>/<scenario-name>.spec.ts`

**Contoh dengan label lengkap (5 segmen):**
```
tests/speed/inadigital/cots/pertamina/login/login-success.spec.ts
             │          │       │          │        │
             │          │       │          │        └─ scenario: login-success
             │          │       │          └─ feature: login
             │          │       └─ submodule: pertamina
             │          └─ module: cots
             └─ project: inadigital
```

**Contoh lain:**
```
tests/speed/inadigital/digidoc/digidoc2/auth/otp-verification.spec.ts
             │          │        │         │        │
             │          │        │         │        └─ scenario: otp-verification
             │          │        │         └─ feature: auth
             │          │        └─ submodule: digidoc2
             │          └─ module: digidoc
             └─ project: inadigital
```

Aturan:
- Gunakan lowercase kebab-case untuk nama
- Hindari segmen generik seperti `module-1` atau `new-test`
- Pertahankan path spec existing saat repair — saran penamaan bukan alasan memindahkan skenario yang sudah terverifikasi

### 4. Tagging dan Title

Gunakan bentuk lengkap ini untuk test Speed baru:

```typescript
test('@speed @<positive|negative> @<critical|high|medium|low> @<module>-<submodule>-<suite>-<env> @<feature> <TC-ID> <business scenario>', async ({ page }) => {
  // ...
});
```

| Bagian | Aturan |
|--------|--------|
| `@speed` | Wajib untuk spec Speed baru |
| Polarity | `@positive` atau `@negative` sesuai skenario bisnis |
| Severity | `@critical`, `@high`, `@medium`, atau `@low` — pilih sesuai risiko |
| Run-suite | Tag gabungan terdaftar, misal `@cots-pertamina-smoke-staging`. Match module/submodule ke scope repo yang approved dan environment ke config aktual |
| Feature | Tag fitur bisnis yang jelas, misal `@login`, `@kelola-notifikasi`. Bukan pengganti run-suite, TC ID, atau severity |
| TC ID | Identifier terdaftar persis seperti `TC-LOGIN-001`, `HCDPN.013`. Jangan karang ID |
| Scenario | Hasil bisnis yang jelas, bukan hanya "test" atau aksi tool |

Contoh title (ilustratif, bukan identitas test terdaftar):

```typescript
test('@speed @positive @high @cots-pertamina-smoke-staging @login TC-LOGIN-001 Login berhasil', async ({ page }) => {
  // ...
});
```

### 5. ENV Variables

**Pola Google Sheet (untuk CI/CD):** `ACCOUNT_<ENV>_<PROJECT>_USERNAME_[OPTIONAL]`
- Contoh: `ACCOUNT_STG_COTS_USERNAME_1`, `ACCOUNT_STG_PERISAI_USERNAME_ADMIN`
- Juga berlaku untuk: `BASE_URL_<ENV>_<PROJECT>`, `ACCOUNT_<ENV>_<PROJECT>_PASSWORD`

**Pola test code (source files):** `{ACCOUNT_<PROJECT>_USERNAME_[OPTIONAL]}`
- Contoh: `{ACCOUNT_COTS_USERNAME_1}`, `{ACCOUNT_PERISAI_USERNAME_ADMIN}`
- Juga: `{BASE_URL_COTS}`, `{ACCOUNT_PERTAMINA_PASSWORD}`

**Data source:**
- CI/CD: Google Sheet dengan prefix ENV
- Local: file `.env` dengan prefix ENV
- Test code: tanpa prefix ENV (resolveUtils auto-add berdasarkan variabel ENV)

❌ Deprecated: `GMAIL_*_USERNAME`, `<ROLE>_<PROJECT>_USERNAME`

### 6. Helper dan Configuration

- Reuse helper login/OTP yang sudah ada di repo — jangan duplikasi di spec
- Gunakan resolver yang sudah di-inspect dan referensi key yang approved persis
- Di resolver normal tim, source memakai `{BASE_URL_PRODUCT}`/`{ACCOUNT_PRODUCT_EMAIL}` dan runtime menambahkan prefix environment. Inspect kontrak helper aktual sebelum transformasi key
- Reuse flow OTP/email repo. Bila didukung, ambil baseline mailbox sebelum trigger email dan exclude pesan lama
- Gunakan locator semantik yang stabil: test ID, role/name, label, lalu scoped stable CSS; XPath adalah pilihan terakhir

### 7. Code Quality

- Setiap test harus punya minimal satu `expect(...)` yang bermakna
- Jangan commit `test.only`
- Jangan gunakan `waitForTimeout` — gunakan auto-waiting Playwright dan web-first assertion
- Prefer `getByTestId`, `getByRole`, `getByLabel`, lalu stable CSS. XPath adalah pilihan terakhir

### 8. Verifikasi

Jalankan pemeriksaan berikut:

```bash
# 1. Cek prasyarat
npm run speed -- doctor

# 2. Cek standar
npm run speed -- check

# 3. Jalankan spec penuh
npm run speed -- run <spec-path>
```

Aturan verifikasi:
- Jalankan spec penuh, termasuk semua Example yang relevan
- Untuk perubahan helper shared, sertakan coverage dependen yang relevan
- Jangan menjalankan business suite secara membabi-buta terhadap shared accounts
- Baca hasil aktual dan failure evidence
- Perbaiki defect script yang terbukti, lalu ulangi verifikasi penuh setelah edit source terakhir
- Pass sebelumnya tidak memverifikasi revisi later

### 9. Laporkan Hasil

Gunakan kontrak hasil ringkas ini:

```text
Outcome: draft | verified locally | blocked | failed
Source: repo, branch, commit/revision, uncommitted changes
Scope: spec paths, TC IDs, Examples, environment and actor reference (no secrets)
Change: requested behavior and minimal correction
Browser: command, counts passed/failed/skipped/expected-failed and duration
Quality: command/version, blocking findings and advisory findings separately
Evidence: same-run sanitized report/trace paths; CI/MR link only if actually created
Remaining: unavailable checks, expected/actual blocker, next owner action
```

Jangan fabrikasi count, timing, hash source, link evidence, atau status CI.

## Output yang Diharapkan

- Test Speed yang lolos `speed doctor` + `speed check` + `speed run`
- Test mengikuti standar penamaan, tagging, dan helper yang sudah ada
- Test stabil dan mudah dirawat
- Laporan hasil yang ringkas dan bisa di-review

## Template yang Dipakai

Skill ini tidak memakai template dokumen. Output adalah source code test automation (`.spec.ts`).

Untuk contoh spec Speed, lihat [`examples/qa-web-automation-peruri/login-success.spec.ts`](../../examples/qa-web-automation-peruri/login-success.spec.ts).

## Cara Verifikasi

1. Jalankan `npm run speed -- doctor` — pastikan semua prasyarat terpenuhi
2. Jalankan `npm run speed -- check` — pastikan tidak ada violation standar
3. Jalankan `npm run speed -- run <spec-path>` — pastikan semua Example pass
4. Baca hasil aktual dan failure evidence
5. Ulangi verifikasi setelah edit source terakhir

## Batasan

- Skill ini adalah panduan agent, bukan worker QA Platform otomatis
- Skill ini tidak menyediakan guard repair otomatis, browser hosted, atau reporting Platform
- Skill ini tidak mengotorisasi merge atau deployment
- Skill ini tidak menyediakan kredensial atau akses ke environment test — user harus menyediakannya melalui test data sheet
- Skill ini tidak menjamin test pass — test pass bergantung pada kualitas aplikasi dan test data
- Skill ini spesifik untuk repo Playwright INADigital yang menggunakan Speed lane — untuk proyek lain, gunakan `qa-web-automation`

## Cara Memahami Konteks

**Sumber konteks yang dibaca:**
1. `docs/AI_SPEED_CONTEXT.md` di repo target
2. `AGENTS.md` di repo target
3. Konfigurasi Playwright (`playwright.speed.config.ts`)
4. Helper/fixture yang sudah ada (login, OTP, dll)
5. Test Speed yang sudah ada di scope yang sama
6. Environment variables dan test data sheet

**Urutan membaca:**
1. Baca `AI_SPEED_CONTEXT.md` terlebih dahulu
2. Baca `AGENTS.md`
3. Baca konfigurasi Playwright Speed
4. Baca helper/fixture yang relevan
5. Baca test Speed yang sudah ada di scope yang sama
6. Baca environment variables dan test data sheet

**Bila konteks tidak cukup:**
- Tanyakan ke user untuk requirement yang tidak jelas
- Tanyakan ke user untuk data test yang tidak tersedia
- Tandai field sebagai `[Perlu dikonfirmasi]` — jangan dikarang

## Tujuan Tiap Field (dalam Test Speed)

| Field | Tujuan | Contoh Isi yang Benar | Contoh Isi yang Salah |
|-------|--------|----------------------|----------------------|
| Test title | Mengidentifikasi test dengan lengkap | `@speed @positive @high @cots-pertamina-smoke-staging @login TC-LOGIN-001 Login berhasil` | `test login` |
| File path | Mengorganisir test sesuai struktur Speed | `tests/speed/inadigital/cots/pertamina/login/login-success.spec.ts` | `tests/login.spec.ts` |
| Run-suite tag | Mengelompokkan test untuk eksekusi gabungan | `@cots-pertamina-smoke-staging` | `@smoke` |
| TC ID | Identifier terdaftar untuk traceability | `TC-LOGIN-001` | `TC001` |
| Locator | Mengidentifikasi elemen UI dengan stabil | `page.getByRole('button', { name: 'Masuk' })` | `page.locator('div > button:nth-child(2)')` |
| Assertion | Memverifikasi hasil yang diharapkan | `await expect(page).toHaveURL('/dashboard')` | `await page.waitForTimeout(3000)` |
| ENV variable | Menyediakan data test secara aman | `{ACCOUNT_COTS_USERNAME_1}` | `'admin123'` |

## Standar yang Ditegakkan Skill Ini

### Standar Speed Lane INADigital

**Standar apa:**
- Path file HARUS mengikuti pola: `tests/speed/<project>/<module>/<submodule>/<feature>/<scenario>.spec.ts`
- Tagging HARUS lengkap: `@speed`, `@positive`/`@negative`, severity (`@critical`/`@high`/`@medium`/`@low`), run-suite tag (`@<module>-<submodule>-<suite>-<env>`), feature tag, dan TC ID
- Environment variables HARUS mengikuti pola: `{BASE_URL_[PROJECT]}`, `{ACCOUNT_[PROJECT]_USERNAME}`, `{ACCOUNT_[PROJECT]_PASSWORD}` — di-resolve dengan `resolveUtils.resolvedValue()`
- Verifikasi WAJIB sebelum commit: `speed doctor` + `speed check` + `speed run <spec-path>`
- DILARANG hardcode kredensial, DILARANG `waitForTimeout`, DILARANG `test.only`
- Setiap test HARUS memiliki minimal satu `expect(...)` yang bermakna

**Sumber:**
- `docs/AI_SPEED_CONTEXT.md` di repo `inadigital-web-test-automation-playwright` (261 baris)
- `.agents/skills/qa-web-automation/SKILL.md` di repo `inadigital-web-test-automation-playwright` (259 baris)
- `skills/` di repo `qa-automation-agent` (11 skill)
- `docs/AI_SPEED_AGENT_LATEST.md` di repo `qa-automation-agent`
- `docs/AI_SPEED_AGENT_TECHNICAL_REFERENCE.md` di repo `qa-automation-agent`
- `AGENTS.md` di repo `qa-automation-agent`

**Langkah verifikasi:**
1. Check path file mengikuti pola `tests/speed/<project>/<module>/<submodule>/<feature>/<scenario>.spec.ts`
2. Check tagging lengkap: `@speed`, polarity, severity, run-suite, feature, TC ID
3. Check environment variables mengikuti pola `{BASE_URL_[PROJECT]}`, `{ACCOUNT_[PROJECT]_*}`
4. Check tidak ada hardcode kredensial
5. Check tidak ada `waitForTimeout` atau `test.only`
6. Jalankan `npm run speed -- doctor` — pastikan semua prasyarat terpenuhi
7. Jalankan `npm run speed -- check` — pastikan tidak ada violation standar
8. Jalankan `npm run speed -- run <spec-path>` — pastikan semua Example pass

### Standar Playwright Best Practices (General)

**Standar apa:**
- Locator harus stabil dan semantik: `getByTestId`, `getByRole`, `getByLabel` (prioritas), lalu CSS stabil. XPath hanya pilihan terakhir.
- Assertion harus web-first: `expect(locator).toBeVisible()`, `toHaveText()`, `toHaveValue()`, dll.
- Auto-waiting Playwright — DILARANG `waitForTimeout`
- Satu test = satu skenario bisnis yang jelas

**Sumber:**
- Playwright official documentation
- [lackeyjb/playwright-skill](https://github.com/lackeyjb/playwright-skill) (MIT)

**Langkah verifikasi:**
1. Check semua locator menggunakan `getByRole`, `getByLabel`, `getByTestId`, atau CSS stabil
2. Check semua assertion menggunakan web-first assertion
3. Check tidak ada `waitForTimeout` dalam kode
4. Check setiap test memiliki minimal satu `expect(...)` yang bermakna

## Rules Reference

Skill ini mengikuti rules dari `qa-agent-skills/rules/`:

| Rule ID | Category | Deskripsi |
|---------|----------|-----------|
| [AUTO-CONT-001](../../rules/automation-contract/execution-tags.md) | automation-contract | Execution tags — format `@speed @<polarity> @<severity> @<module>-<submodule>-<suite>-<env> @<feature> <TC-ID>` |
| [AUTO-CONT-002](../../rules/automation-contract/environment-config.md) | automation-contract | Environment configuration — ENV variable patterns `{BASE_URL_<PROJECT>}`, `{ACCOUNT_<PROJECT>_<FIELD>}` |
| [CODE-QUAL-001](../../rules/code-quality/centralized-config.md) | code-quality | Centralized configuration — gunakan ENV variables, bukan hardcoded values |
| [CODE-QUAL-002](../../rules/code-quality/dry-principle.md) | code-quality | DRY principle — reuse helper login/OTP, jangan duplikasi di spec |
| [CODE-QUAL-003](../../rules/code-quality/assertion-quality.md) | code-quality | Assertion quality — web-first assertions, no `waitForTimeout`, minimal 1 meaningful `expect()` |
| [SCENARIO-GEN-001](../../rules/scenario-generation/scenario-development-standards.md) | scenario-generation | Scenario development — 1 Positive + 1 Negative + 1 Edge per AC |

**Cara pakai:** Saat membuat atau repair test Speed, pastikan semua rules di atas dipenuhi. Khusus AUTO-CONT-001, tagging Speed lane lebih spesifik dari general web automation.

## Detail Skill

### Siapa Pengguna

| Pengguna | Fungsi skill ini untuk mereka |
|----------|------------------------------|
| QA Engineer INADigital | Membuat/memperbaiki test Speed di repo Playwright INADigital |
| QA Lead INADigital | Memastikan test Speed mengikuti standar penamaan, tagging, dan helper |
| Agent Speed lane | Agent di repo `inadigital-web-test-automation-playwright` |
| Agent `qa-automation-agent` | Agent di repo `qa-automation-agent` (11 skill Speed) |

**Bukan untuk:** QA di luar INADigital — gunakan `qa-web-automation` (general).

### Input — Apa yang Dibutuhkan

| Input | Wajib/Opsional | Sumber |
|-------|---------------|--------|
| Skenario test / TC ID | Wajib | User, QATM |
| Project, module, submodule, feature | Wajib | Struktur Speed lane |
| URL target / base URL | Wajib | Environment staging/production |
| Actor/role (username/password) | Wajib | Test data sheet (Google Sheets internal) |
| Akses repo INADigital | Wajib | `inadigital-web-test-automation-playwright` |
| Package `@peruri-qa/web-test-core` | Wajib | Internal npm registry |
| Environment (staging/production) | Wajib | User |

### Workflow — Langkah Detail

1. **Bind request ke repo**: baca `docs/AI_SPEED_CONTEXT.md`, `AGENTS.md`, inspect package scripts, test config, test terdekat
2. **Konfirmasi mode**: create/extend/repair (implementasi + verifikasi), run unchanged (eksekusi tanpa edit), add steps (tambah coverage), review/report (assessment saja)
3. **Tentukan path file**: `tests/speed/<project>/<module>/<submodule>/<feature>/<scenario>.spec.ts` — lowercase kebab-case
4. **Tulis tagging lengkap**: `@speed @<polarity> @<severity> @<module>-<submodule>-<suite>-<env> @<feature> <TC-ID> <business scenario>`
5. **Setup ENV variables**: pola `{BASE_URL_[PROJECT]}`, `{ACCOUNT_[PROJECT]_USERNAME}`, `{ACCOUNT_[PROJECT]_PASSWORD}` — resolve via `resolveUtils.resolvedValue()`
6. **Reuse helper**: login/OTP yang sudah ada — jangan duplikasi di spec
7. **Code quality**: web-first assertion, no `waitForTimeout`, no `test.only`, locator semantik
8. **Verifikasi**: `npm run speed -- doctor` → `npm run speed -- check` → `npm run speed -- run <spec-path>`
9. **Laporkan**: outcome, source, scope, change, browser, quality, evidence, remaining

### Output — Apa yang Diharapkan

| Output | Format |
|--------|--------|
| File test Speed | `.spec.ts` di path `tests/speed/<project>/<module>/<submodule>/<feature>/` |
| Laporan hasil | Outcome + source + scope + change + browser + quality + evidence + remaining |
| Test lolos 3 gate | `speed doctor` + `speed check` + `speed run` — semua pass |

### Rule/Standar yang Ditegakkan

| Standar | Rule ID | Deskripsi |
|---------|---------|-----------|
| Execution tags (Speed) | AUTO-CONT-001 | Format `@speed @<polarity> @<severity> @<module>-<submodule>-<suite>-<env> @<feature> <TC-ID>` |
| Environment config (Speed) | AUTO-CONT-002 | ENV variable patterns `{BASE_URL_<PROJECT>}`, `{ACCOUNT_<PROJECT>_<FIELD>}` |
| Centralized config | CODE-QUAL-001 | ENV variables via resolveUtils, NO hardcode |
| DRY principle | CODE-QUAL-002 | Reuse helper login/OTP, jangan duplikasi |
| Assertion quality | CODE-QUAL-003 | Web-first assertions, no `waitForTimeout`, minimal 1 meaningful `expect()` |
| Scenario standards | SCENARIO-GEN-001 | 1 Positive + 1 Negative + 1 Edge per AC |
| Speed path structure | (INA Digital) | `tests/speed/<project>/<module>/<submodule>/<feature>/<scenario>.spec.ts` |
| Speed verification gates | (INA Digital) | `speed doctor` + `speed check` + `speed run` |

### Contoh Hasil

**Test Speed compliant — siap commit:**
```typescript
import { test, expect } from '@playwright/test';
import { resolveUtils } from '@peruri-qa/web-test-core';

test('@speed @positive @high @cots-pertamina-smoke-staging @login TC-LOGIN-001 Login berhasil', async ({ page }) => {
  const baseUrl = resolveUtils.resolvedValue('{BASE_URL_COTS}');
  const username = resolveUtils.resolvedValue('{ACCOUNT_COTS_USERNAME_1}');
  const password = resolveUtils.resolvedValue('{ACCOUNT_COTS_PASSWORD}');

  await test.step('Navigate to login', async () => {
    await page.goto(`${baseUrl}/login`);
  });

  await test.step('Input credentials', async () => {
    await page.getByLabel('Username').fill(username);
    await page.getByLabel('Password').fill(password);
  });

  await test.step('Submit and verify', async () => {
    await page.getByRole('button', { name: 'Masuk' }).click();
    await expect(page).toHaveURL(/.*dashboard/);
    await expect(page.getByRole('heading', { name: 'Dashboard' })).toBeVisible();
  });
});
```

**Laporan verifikasi Speed:**
```text
Outcome: verified locally
Source: inadigital-web-test-automation-playwright, branch feat/login-pertamina, commit def456
Scope: tests/speed/inadigital/cots/pertamina/login/login-success.spec.ts, TC-LOGIN-001
Change: new spec — login positive scenario
Browser: npm run speed -- run tests/speed/.../login-success.spec.ts, 1 passed, 0 failed, 8.3s
Quality: npm run speed -- check, 0 violations
Evidence: test-results/speed/ (sanitized)
Remaining: none
```

### Batasan

| Batasan | Keterangan |
|---------|-----------|
| Spesifik INADigital | Hanya untuk repo Playwright INADigital dengan Speed lane — proyek lain gunakan `qa-web-automation` |
| Butuh akses internal | Repository INADigital, package `@peruri-qa/web-test-core`, test data sheet, akses staging |
| Tidak menyediakan kredensial | User harus menyediakan melalui test data sheet |
| Tidak bisa di-test via MR loop | qa-skills-testing tidak bisa loop-test skill ini karena butuh repo internal |
| Panduan agent, bukan worker | Tidak menyediakan guard repair otomatis, browser hosted, atau reporting Platform |

### Pemetaan ke Template & Referensi

| Komponen Skill | Template/Referensi | Lokasi |
|---------------|-------------------|--------|
| AI_SPEED_CONTEXT.md | 261 baris — panduan utama Speed | `inadigital-web-test-automation-playwright` |
| qa-web-automation SKILL.md | 259 baris — skill Playwright internal | `.agents/skills/` di repo INADigital |
| 11 skill qa-automation-agent | generate-script, repair-test-step, extend-existing, dll | `skills/` di `qa-automation-agent` |
| AI_SPEED_AGENT_LATEST.md | Panduan agent Speed terbaru | `docs/` di `qa-automation-agent` |
| AI_SPEED_AGENT_TECHNICAL_REFERENCE.md | Referensi teknis Speed | `docs/` di `qa-automation-agent` |
| AGENTS.md | Konfigurasi agent | Root `qa-automation-agent` |
| Contoh Speed spec | `examples/qa-web-automation-peruri/login-success.spec.ts` | Repo ini |
| Rules | AUTO-CONT-001..002, CODE-QUAL-001..003, SCENARIO-GEN-001 | `rules/` |
| Package core | `@peruri-qa/web-test-core` | Internal npm registry |

## References

Skill ini diadaptasi dari sumber internal INADigital:
- `docs/AI_SPEED_CONTEXT.md` di repo `inadigital-web-test-automation-playwright` (261 baris)
- `.agents/skills/qa-web-automation/SKILL.md` di repo `inadigital-web-test-automation-playwright` (259 baris)
- `skills/` di repo `qa-automation-agent` (11 skill: generate-script, repair-test-step, extend-existing, local-browser-assistance, author-fixture, explain-stuck, explain-setup-failure, ai-review-precheck, generate-uat, generate-ui-contract, senior-qa-manager)
- `docs/AI_SPEED_AGENT_LATEST.md` di repo `qa-automation-agent`
- `docs/AI_SPEED_AGENT_TECHNICAL_REFERENCE.md` di repo `qa-automation-agent`
- `AGENTS.md` di repo `qa-automation-agent`

Skill ini tidak memiliki padanan di repo trending GitHub — ini spesifik INADigital/QA Platform.
