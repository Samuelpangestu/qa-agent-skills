---
name: qa-skills-testing
description: Framework dan prosedur testing untuk semua skill di qa-agent-skills, termasuk loop testing per rule dengan MR test di consumer
category: testing
version: 1.1.0
author: Samuel Pangestu
license: MIT
status: Belum divalidasi Samuel
priority: Belum ditentukan
validated_by: Samuel
---

# QA Skills Testing

Framework dan prosedur testing untuk memvalidasi semua skill dan rule di qa-agent-skills repository.

## Tujuan

- Memastikan setiap skill berfungsi sesuai spesifikasi
- Memvalidasi bahwa rule dapat dideteksi oleh AI review
- Menyediakan prosedur testing yang konsisten dan terdokumentasi
- Menghasilkan bukti testing yang dapat diaudit

## Kapan Dipakai

- Saat perlu validasi skill qa-agent-skills berfungsi sesuai spesifikasi
- Saat perlu loop testing per rule dengan MR test di consumer
- Saat perlu dokumentasi hasil testing yang konsisten dan teraudit
- Saat perlu tracking progress testing semua skill

## Kapan TIDAK Dipakai

- Saat perlu generate test code — gunakan `qa-web-automation` atau `qa-web-automation-peruri`
- Saat perlu generate dokumen (Test Plan, SIT Report, UAT) — gunakan `test-plan-doc`, `test-reporting`, atau `uat-doc`
- Saat perlu review test code compliance — gunakan `ai-review-compliance`
- Saat perlu review application code — gunakan `qa-application-review`

## Ruang Lingkup

Skill ini mencakup:
- Planning testing per skill
- Loop testing per rule via MR test di consumer
- Dokumentasi hasil testing
- Tracking progress testing

## Langkah Kerja

1. **Pilih Skill yang Akan Ditest** — Dari 11 skill yang tersedia
2. **Generate Output** — Gunakan skill untuk menghasilkan dokumen/spec/code
3. **Verifikasi Struktur** — Cek kelengkapan dan kebenaran output
4. **Verifikasi Compliance** — Cek apakah output mematuhi rule yang relevan
5. **Loop Testing per Rule** — Buat MR test positif dan negatif di consumer
6. **Dokumentasi Hasil** — Update checklist dan buat laporan testing
7. **Verifikasi Deteksi** — Pastikan AI review mendeteksi pelanggaran (untuk loop test)

## Metodologi Testing

### 1. Testing per Skill

Untuk setiap skill, lakukan:

1. **Generate Output**: Gunakan skill untuk menghasilkan output (dokumen, spec, dll)
2. **Verifikasi Struktur**: Cek kelengkapan dan kebenaran struktur output
3. **Verifikasi Compliance**: Cek apakah output mematuhi rule yang relevan
4. **Dokumentasi Hasil**: Catat hasil testing di checklist

**Contoh untuk skill dokumen:**
- Generate dokumen dari sample requirements
- Verifikasi sections mandatory lengkap
- Verifikasi traceability requirement → test case
- Verifikasi tidak ada fabrikasi data

**Contoh untuk skill automation:**
- Generate spec dari sample requirements
- Jalankan spec terhadap demo app (jika ada)
- Verifikasi spec compliant dengan rule
- Dokumentasikan hasil execution

### 2. Loop Testing per Rule

Untuk setiap rule code-level, lakukan:

1. **Buat MR Test Positif**:
   - Branch: `test/<rule-id>-<description>`
   - Tanam pelanggaran rule di spec test
   - Push dan buat MR dengan judul "TEST: <rule-id> <rule-name> (DO NOT MERGE)"
   - Tunggu AI review selesai

2. **Verifikasi Deteksi**:
   - Baca review notes
   - Pastikan AI review mendeteksi pelanggaran
   - Catat severity yang dilaporkan
   - Bandingkan dengan severity yang diharapkan

3. **Buat MR Test Negatif**:
   - Commit spec yang compliant dengan rule
   - Push ke branch yang sama
   - Tunggu AI review selesai

4. **Verifikasi Tidak Ada False Positive**:
   - Baca review notes
   - Pastikan AI review TIDAK mendeteksi pelanggaran
   - Pastikan tidak ada warning/error yang tidak relevan

5. **Close MR Test**:
   - Setelah kedua skenario OK, close MR tanpa merge
   - Update status di RULE-TEST-CHECKLIST.md
   - Lanjut ke rule berikutnya

**Contoh:**
```bash
# 1. Buat branch test
git checkout -b test/code-qual-001-centralized-config

# 2. Buat spec dengan pelanggaran
cat > tests/test-violation.spec.ts << 'EOF'
import { test, expect } from '@playwright/test';

test('test with hardcoded URL', async ({ page }) => {
  // VIOLATION: Hardcoded URL instead of environment variable
  await page.goto('https://api.staging.example.com/login');
  await page.getByLabel('Username').fill('admin');
  await page.getByLabel('Password').fill('password123');
  await page.getByRole('button', { name: 'Login' }).click();
  await expect(page).toHaveURL(/.*dashboard/);
});
EOF

# 3. Commit dan push
git add tests/test-violation.spec.ts
git commit -m "test: CODE-QUAL-001 positive test - hardcoded URL violation"
git push origin test/code-qual-001-centralized-config

# 4. Buat MR
glab mr create --title "TEST: CODE-QUAL-001 Centralized Configuration (DO NOT MERGE)" \
  --description "Test MR for qa-agent-skills validation..."

# 5. Tunggu AI review, verifikasi deteksi

# 6. Commit spec compliant
cat > tests/test-compliant.spec.ts << 'EOF'
import { test, expect } from '@playwright/test';

test('test with environment variable', async ({ page }) => {
  // COMPLIANT: Using environment variable
  const baseUrl = process.env.BASE_URL || 'http://localhost:3000';
  await page.goto(`${baseUrl}/login`);
  await page.getByLabel('Username').fill(process.env.TEST_USERNAME || 'admin');
  await page.getByLabel('Password').fill(process.env.TEST_PASSWORD || 'password');
  await page.getByRole('button', { name: 'Login' }).click();
  await expect(page).toHaveURL(/.*dashboard/);
});
EOF

git add tests/test-compliant.spec.ts
git commit -m "test: CODE-QUAL-001 negative test - compliant spec"
git push origin test/code-qual-001-centralized-config

# 7. Tunggu AI review, verifikasi tidak ada false positive

# 8. Close MR
glab mr close <MR_IID>
```

### 3. Rule yang Tidak Bisa Tes via MR

Beberapa rule tidak bisa dites via MR test karena keterbatasan:

**qa-web-automation-peruri:**
- Butuh repo internal INADigital + test data sheet + akses staging
- Metode alternatif: Static analysis + mock/dry-run
- Generate spec mengikuti pola Speed, validasi struktur

**QA-FE-001 s/d 005 (Frontend Stack):**
- Frontend-specific, tidak ada consumer frontend di GitLab
- Metode alternatif: Static analysis
- Verifikasi rule terdokumentasi dengan baik

**QA-PRD-001 s/d 004 (Product Rules):**
- Product rules, butuh PRD untuk validasi
- Metode alternatif: Generate dokumen + verifikasi
- Gunakan skill test-plan-doc/uat-doc untuk generate, verifikasi compliance

**R1-R21 (Review Policy):**
- Severity guidance untuk AI reviewer, bukan rule code-level
- Tidak bisa di-enforce via pattern matching
- Skip dari loop testing

## File dan Dokumentasi

### Planning
- `test/QA-SKILLS-TEST-PLAN.md` - Planning testing per skill
- `test/RULE-TEST-CHECKLIST.md` - Checklist testing per rule

### Hasil Testing
- `test/TEST-RESULTS.md` - Ringkasan hasil testing (akan dibuat)
- Update RULE-TEST-CHECKLIST.md seiring testing berjalan

### Consumer MR Test
- Branch: `test/<rule-id>-<description>`
- MR title: "TEST: <rule-id> <rule-name> (DO NOT MERGE)"
- MR description: Jelaskan tujuan test, rule yang divalidasi, expected result
- Status: Closed unmerged setelah validasi OK

## Progress Tracking

Gunakan RULE-TEST-CHECKLIST.md untuk tracking:

```markdown
| Rule | Status | MR Test | Positif | Negatif | Catatan |
|------|--------|---------|---------|---------|---------|
| CODE-QUAL-001 | ✅ OK | !551 (closed) | ✅ Hardcoded URL detected | ✅ Clean spec passed | AI review correctly flagged |
| CODE-QUAL-002 | 🔄 Testing | !552 (running) | - | - | In progress |
| CODE-QUAL-003 | ⏳ Pending | - | - | - | Not started |
```

**Status:**
- ✅ OK - Kedua skenario (positif/negatif) berhasil
- 🔄 Testing - Sedang dalam proses testing
- ⏳ Pending - Belum dimulai
- ⏭️ Skip - Tidak bisa tes via MR (pakai metode alternatif)

## Kriteria Sukses

Testing dianggap sukses jika:

1. **Semua skill teruji** dengan metode yang sesuai
2. **Semua rule code-level** (25 rule) dites via MR loop
3. **Setiap rule** memiliki:
   - MR test positif (pelanggaran terdeteksi)
   - MR test negatif (tidak ada false positive)
   - Dokumentasi hasil di checklist
4. **Bukti testing** dapat diaudit (MR test closed, review notes tersimpan)

## Catatan Penting

1. **JANGAN merge MR test** - MR test selalu ditutup unmerged setelah validasi OK
2. **JANGAN sentuh MR developer** - MR test adalah MR baru yang dibuat khusus untuk testing
3. **Consumer pin version** - Pastikan consumer sudah di-bump ke versi terbaru sebelum testing
4. **Mobile testing** - HELD (tidak ada perubahan scope)
5. **Tag/release** - Keputusan owner, JANGAN tag sendiri

## Detail Skill

### Siapa Pengguna

| Pengguna | Fungsi skill ini untuk mereka |
|----------|------------------------------|
| QA Engineer (skill author) | Memvalidasi bahwa skill yang dibuat berfungsi sesuai spesifikasi |
| QA Lead | Memastikan semua skill dan rule teruji sebelum release |
| Agent (self-test) | Agent menjalankan testing terhadap dirinya sendiri via loop MR test |
| Reviewer | Mengaudit bukti testing (MR test closed, review notes tersimpan) |

### Input — Apa yang Dibutuhkan

| Input | Wajib/Opsional | Sumber |
|-------|---------------|--------|
| Skill yang akan diuji | Wajib | `skills/` di repo |
| Rule yang akan diuji | Wajib (untuk loop testing) | `rules/` di repo |
| Consumer repo (untuk MR test) | Wajib untuk loop testing | Git provider (contoh: `inadigital-web-test-automation-playwright`) |
| Test plan | Opsional — sudah ada | `test/QA-SKILLS-TEST-PLAN.md` |
| Checklist tracking | Opsional — sudah ada | `test/RULE-TEST-CHECKLIST.md` |

### Workflow — Langkah Detail

**Testing per Skill:**
1. **Generate output**: gunakan skill untuk menghasilkan output (dokumen, spec, dll)
2. **Verifikasi struktur**: cek kelengkapan dan kebenaran struktur output
3. **Verifikasi compliance**: cek apakah output mematuhi rule yang relevan
4. **Dokumentasi hasil**: catat hasil di checklist

**Loop Testing per Rule (via MR):**
1. **Buat branch test**: `test/<rule-id>-<description>`
2. **MR positif**: tanam pelanggaran rule → push → buat MR "TEST: ... (DO NOT MERGE)" → tunggu AI review → verifikasi pelanggaran terdeteksi
3. **MR negatif**: commit spec compliant → push ke branch sama → tunggu AI review → verifikasi TIDAK ada false positive
4. **Close MR**: setelah kedua skenario OK, close MR tanpa merge
5. **Update checklist**: tandai status di `RULE-TEST-CHECKLIST.md`

**Testing alternatif (untuk rule yang tidak bisa MR):**
- **qa-web-automation-peruri**: static analysis + mock/dry-run (butuh repo internal INADigital)
- **QA-FE-001 s/d 005**: static analysis (tidak ada consumer frontend)
- **QA-PRD-001 s/d 004**: generate dokumen + verifikasi compliance (pakai skill test-plan-doc/uat-doc)
  - **QA-PRD-002 (Data Integrity) dan QA-PRD-004 (Integration Patterns)**: AI review tidak bisa deteksi dari test code karena rule ini berlaku di application layer. Workaround: static analysis + schema validation / pattern detection. Detail: [`WORKAROUND-ANALYSIS.md`](../../test/WORKAROUND-ANALYSIS.md)
- **QA-SEC-001 s/d 005 (Security)**: AI review tidak bisa deteksi dari test code karena rule ini berlaku di application layer. Workaround: static analysis + SAST (Static Application Security Testing). Detail: [`WORKAROUND-ANALYSIS.md`](../../test/WORKAROUND-ANALYSIS.md)
- **R1-R21**: skip — severity guidance untuk AI reviewer, bukan rule code-level

### Output — Apa yang Dihasilkan

| Output | Format |
|--------|--------|
| MR test (positif + negatif) | MR di consumer repo, closed unmerged |
| Review notes (deteksi AI) | Tersimpan di MR discussion |
| Checklist update | `RULE-TEST-CHECKLIST.md` terupdate |
| Test results summary | `test/TEST-RESULTS.md` (akan dibuat) |

### Contoh Hasil

**Checklist entry setelah testing sukses:**
```markdown
| Rule | Status | MR Test | Positif | Negatif | Catatan |
|------|--------|---------|---------|---------|---------|
| CODE-QUAL-001 | ✅ OK | !551 (closed) | ✅ Hardcoded URL detected | ✅ Clean spec passed | AI review correctly flagged |
| CODE-QUAL-002 | 🔄 Testing | !552 (running) | - | - | In progress |
```

**MR test positif — pelanggaran terdeteksi:**
```text
MR: !551 "TEST: CODE-QUAL-001 Centralized Configuration (DO NOT MERGE)"
AI Review: BLOCKER — R10: Hardcoded URL 'https://api.staging.example.com/login'
            ditemukan di test-violation.spec.ts:4
Status: ✅ Detected as expected
```

**MR test negatif — tidak ada false positive:**
```text
MR: !551 (updated) — spec compliant di-push
AI Review: No issues found
Status: ✅ Clean — no false positive
Action: Close MR unmerged
```

### Batasan

| Batasan | Keterangan |
|---------|-----------|
| Butuh consumer repo | Loop testing via MR memerlukan repo consumer yang terhubung AI review |
| Tidak bisa tes semua rule | R1-R21 (review policy) tidak bisa di-enforce via pattern matching |
| qa-web-automation-peruri terbatas | Butuh repo internal INADigital + test data sheet + akses staging |
| Frontend rules terbatas | QA-FE-001 s/d 005 tidak ada consumer frontend di GitLab |
| JANGAN merge MR test | MR test selalu ditutup unmerged setelah validasi |
| JANGAN sentuh MR developer | MR test adalah MR baru khusus testing |

### Pemetaan ke Template & Referensi

| Komponen Skill | Template/Referensi | Lokasi |
|---------------|-------------------|--------|
| Test plan | `QA-SKILLS-TEST-PLAN.md` | `test/` |
| Rule checklist | `RULE-TEST-CHECKLIST.md` | `test/` |
| Test results | `TEST-RESULTS.md` | `test/` (akan dibuat) |
| Rules registry | `rules/README.md` | `rules/` |
| Skills registry | `README.md` | Root repo |
| Consumer repo (MR test) | `inadigital-web-test-automation-playwright` | Git provider |
| Product knowledge test | `test/product-knowledge-test.md` | `test/` |
| Product knowledge test report | `test/product-knowledge-test-report.md` | `test/` |

## Referensi

- [QA-SKILLS-TEST-PLAN.md](../../test/QA-SKILLS-TEST-PLAN.md) - Planning testing per skill
- [RULE-TEST-CHECKLIST.md](../../test/RULE-TEST-CHECKLIST.md) - Checklist testing per rule
- [Rules Documentation](../../rules/README.md) - Daftar lengkap rule
- [Skills Documentation](../../README.md) - Daftar lengkap skill

## Changelog

- **v1.1.0** (2026-12-08) - Added workaround methodology for application-level rules
  - Documented workaround for QA-PRD-002, QA-PRD-004, QA-SEC-001..005
  - Explained why AI review cannot detect these rules from test code
  - Referenced [`WORKAROUND-ANALYSIS.md`](../../test/WORKAROUND-ANALYSIS.md) for detailed workaround per rule
  - Clarified gap: SAST enforcement not yet installed
- **v1.0.0** (2026-12-07) - Initial release
  - Framework testing per skill dan per rule
  - Prosedur loop testing via MR test
  - Dokumentasi testing limitations
  - Progress tracking system
