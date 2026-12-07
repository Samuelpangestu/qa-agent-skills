---
name: qa-skills-testing
description: Framework dan prosedur testing untuk semua skill di qa-agent-skills, termasuk loop testing per rule dengan MR test di consumer
category: testing
version: 1.0.0
author: Samuel Pangestu
license: MIT
---

# QA Skills Testing

Framework dan prosedur testing untuk memvalidasi semua skill dan rule di qa-agent-skills repository.

## Tujuan

- Memastikan setiap skill berfungsi sesuai spesifikasi
- Memvalidasi bahwa rule dapat dideteksi oleh AI review
- Menyediakan prosedur testing yang konsisten dan terdokumentasi
- Menghasilkan bukti testing yang dapat diaudit

## Ruang Lingkup

Skill ini mencakup:
- Planning testing per skill
- Loop testing per rule via MR test di consumer
- Dokumentasi hasil testing
- Tracking progress testing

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

## Referensi

- [QA-SKILLS-TEST-PLAN.md](../../test/QA-SKILLS-TEST-PLAN.md) - Planning testing per skill
- [RULE-TEST-CHECKLIST.md](../../test/RULE-TEST-CHECKLIST.md) - Checklist testing per rule
- [Rules Documentation](../../rules/README.md) - Daftar lengkap rule
- [Skills Documentation](../../README.md) - Daftar lengkap skill

## Changelog

- **v1.0.0** (2026-12-07) - Initial release
  - Framework testing per skill dan per rule
  - Prosedur loop testing via MR test
  - Dokumentasi testing limitations
  - Progress tracking system
