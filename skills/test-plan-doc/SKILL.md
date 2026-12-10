---
name: test-plan-doc
description: Buat dokumen Test Plan lengkap dari template 01_TEST_PLAN.md dengan data proyek, traceability requirement, dan entry/exit criteria yang terukur.
version: 1.0.0
last_updated: 2026-12-08
status: Belum divalidasi Samuel
priority: [Menunggu jawaban Samuel]
---

# Test Plan Document Generator

Buat dokumen Test Plan yang lengkap dan sesuai standar ISTQB CTAL-TM menggunakan template 01_TEST_PLAN.md. Skill ini mengisi template dengan data proyek nyata, bukan sekadar menyalin format.

## Pengguna

- QA Engineer (primary)
- QA Lead (reviewer)
- Agent lain yang perlu membuat Test Plan

## Kapan Dipakai

- Saat perlu membuat Test Plan baru dari requirement yang sudah ada
- Saat perlu mengisi template Test Plan dengan data proyek spesifik
- Saat perlu memastikan Test Plan memuat semua komponen yang diperlukan
- Saat perlu memverifikasi Test Plan sudah sesuai standar ISTQB CTAL-TM

## Kapan TIDAK Dipakai

- Saat perlu membuat skenario/test case di QATM — gunakan `qatm-scenario-generator`
- Saat perlu membuat script automation Playwright — gunakan `qa-web-automation` atau `qa-web-automation-peruri`
- Saat perlu membuat laporan dari data eksekusi QATM — gunakan `test-reporting`
- Saat perlu membuat dokumen UAT — gunakan `uat-doc`
- Saat perlu monitoring & control (bukan dokumen) — gunakan `test-manager`

## Quick Start Guide — Minimum Viable Test Plan

**Untuk proyek kecil (< 10 test case), gunakan template minimal ini (1-2 halaman):**

```markdown
# TEST PLAN — [Nama Proyek]

## 1. Tujuan
- Memverifikasi [fitur utama] berfungsi sesuai requirement
- Memastikan tidak ada defect critical/major yang blocking

## 2. Scope
**In Scope:**
- [Fitur 1]
- [Fitur 2]

**Out of Scope:**
- [Fitur yang tidak diuji + alasan]

## 3. Entry Criteria
- Requirement finalized dan approved
- Environment test ready
- Test data available

## 4. Exit Criteria
- 0 open defect Critical
- Maks 2 open defect Major
- Pass rate ≥ 95%
- Semua test case critical/high dieksekusi

## 5. Test Cases
| ID | Fitur | Skenario | Priority | Status |
|----|-------|----------|----------|--------|
| TC-001 | [Fitur 1] | [Skenario 1] | Critical | [ ] |
| TC-002 | [Fitur 1] | [Skenario 2] | High | [ ] |
| TC-003 | [Fitur 2] | [Skenario 3] | High | [ ] |

## 6. Risiko
| Risiko | Mitigasi |
|--------|----------|
| [Risiko 1] | [Mitigasi 1] |

## 7. Timeline
- Mulai: [DD-MM-YYYY]
- Selesai: [DD-MM-YYYY]
```

**Kapan pakai template minimal vs template lengkap (01_TEST_PLAN.md):**
- **Minimal (1-2 halaman):** Proyek kecil, < 10 test case, timeline pendek (< 2 minggu), tim kecil (1-2 QA)
- **Lengkap (10+ halaman):** Proyek medium-besar, > 10 test case, timeline panjang, tim besar, banyak stakeholder

## Field Mandatory vs Optional per Skala Proyek

### Proyek Kecil (< 10 test case)
**Mandatory (WAJIB diisi):**
- Tujuan pengujian
- Scope (in scope & out of scope)
- Entry & exit criteria (terukur)
- Daftar test case minimal (ID, fitur, skenario, priority)
- Timeline

**Optional (boleh di-skip):**
- Pendekatan pengujian detail
- Risk matrix lengkap
- Defect management process detail
- Peran & tanggung jawab formal

### Proyek Medium (10-50 test case)
**Mandatory:**
- Semua field proyek kecil +
- Pendekatan pengujian (level, jenis, teknik)
- Risiko & mitigasi
- Defect management process
- Peran & tanggung jawab

**Optional:**
- Traceability matrix detail
- Performance/security testing plan (jika tidak relevan)

### Proyek Besar (> 50 test case)
**Mandatory:**
- Semua field di atas +
- Traceability matrix lengkap (requirement → test case)
- Environment detail
- Test data management
- Tool & automation strategy
- Communication plan

## Test Management — QATM atau Manual Tracking?

**QATM (QA Test Management) TIDAK WAJIB untuk semua proyek.** Pilih sesuai kebutuhan:

### Opsi 1: QATM (untuk proyek medium-besar)
**Cocok untuk:**
- Proyek dengan > 50 test case
- Tim QA > 3 orang
- Butuh tracking defect formal
- Butuh reporting ke stakeholder
- Butuh integrasi dengan automation

**Tools:**
- QATM Spreadsheet (Google Sheets)
- QA Dashboard
- Jira integration

### Opsi 2: Manual Tracking (untuk proyek kecil)
**Cocok untuk:**
- Proyek < 50 test case
- Tim QA 1-2 orang
- Timeline pendek (< 1 bulan)
- Tidak perlu reporting formal

**Tools sederhana:**
- **Spreadsheet sederhana** (Google Sheets / Excel):
  - Tab "Test Cases": ID, Fitur, Skenario, Priority, Status
  - Tab "Execution": Tanggal, Tester, Result, Notes
  - Tab "Defects": ID, Deskripsi, Severity, Status, Assigned To

**Template spreadsheet minimal:**
```
Sheet 1: Test Cases
| ID | Fitur | Skenario | Priority | Status |
|----|-------|----------|----------|--------|
| TC-001 | Login | Login berhasil | Critical | TODO |

Sheet 2: Execution Log
| Tanggal | Tester | TC_ID | Result | Notes |
|---------|--------|-------|--------|-------|
| 02-12-2026 | [Nama] | TC-001 | PASS | - |

Sheet 3: Defects
| ID | Deskripsi | Severity | Status | Assigned To |
|----|-----------|----------|--------|-------------|
| BUG-001 | [Deskripsi] | High | Open | [Nama] |
```

### Opsi 3: No Tracking Tool (untuk proyek sangat kecil)
**Cocok untuk:**
- Proyek < 10 test case
- Solo QA
- One-time testing
- Tidak perlu audit trail

**Tools:**
- Test Plan dokumen (Markdown/Word) + checklist manual
- Screenshot sebagai evidence
- Email/chat untuk komunikasi defect

## Contoh Test Plan Minimal (Copy-Paste Ready)

**File: `test-plan-minimal.md`**
```markdown
# TEST PLAN — Demo Login App

## 1. Tujuan
- Memverifikasi fitur login berfungsi sesuai requirement
- Memastikan tidak ada defect critical/major yang blocking

## 2. Scope
**In Scope:**
- Login dengan kredensial valid
- Login dengan kredensial invalid
- Validasi form (required fields)

**Out of Scope:**
- Registration (akan diuji di sprint berikutnya)
- Forgot password (belum ada di requirement)

## 3. Entry Criteria
- Requirement finalized dan approved
- Environment test ready (localhost:3000)
- Test data available (admin/password123)

## 4. Exit Criteria
- 0 open defect Critical
- Maks 2 open defect Major
- Pass rate ≥ 95%
- Semua 4 test case dieksekusi

## 5. Test Cases
| ID | Fitur | Skenario | Priority | Status |
|----|-------|----------|----------|--------|
| TC-001 | Login | Login berhasil dengan kredensial valid | Critical | [ ] |
| TC-002 | Login | Login gagal dengan username salah | High | [ ] |
| TC-003 | Login | Login gagal dengan password salah | High | [ ] |
| TC-004 | Login | Login gagal dengan kredensial kosong | Medium | [ ] |

## 6. Risiko
| Risiko | Mitigasi |
|--------|----------|
| Server tidak running saat test | Gunakan webServer config di Playwright |

## 7. Timeline
- Mulai: 02-12-2026
- Selesai: 03-12-2026
```

## Input yang Dibutuhkan

- Requirement dokumen atau user stories yang akan diuji
- Scope pengujian: modul, fitur, requirement yang akan diuji (dan yang TIDAK diuji)
- Jadwal dan timeline pengujian
- Resource yang tersedia (QA, environment, tools)
- Risiko yang diketahui dan mitigasi
- Entry dan exit criteria yang terukur
- Stakeholder yang terlibat (QA Lead, PM, developer, business user)

## Langkah Kerja

### 1. Pahami Konteks Proyek

**Baca dan pahami:**
- Requirement dokumen atau user stories
- Scope pengujian yang diminta
- Jadwal dan timeline
- Resource yang tersedia
- Risiko yang diketahui

**Urutan membaca:**
1. Requirement dokumen terlebih dahulu
2. Scope pengujian
3. Jadwal dan timeline
4. Resource yang tersedia
5. Risiko yang diketahui

**Bila konteks tidak cukup:**
- Tanyakan ke user untuk requirement yang tidak jelas
- Tanyakan ke user untuk scope yang tidak jelas
- Tandai field sebagai `[Perlu dikonfirmasi]` — jangan dikarang

### 2. Baca Template

Download dan baca template Test Plan:
- URL: https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/01_TEST_PLAN.md
- Lihat juga: docs/LINKS.md untuk registry link dinamis

### 3. Isi Template

Isi setiap section template dengan data proyek nyata:

**1. Pendahuluan**
- Tujuan pengujian: apa yang ingin dicapai (misal: memverifikasi requirement fungsional, memastikan tidak ada defect critical)
- Scope: apa yang diuji dan apa yang TIDAK diuji (dengan alasan)
- Referensi: requirement dokumen, user stories, acceptance criteria

**2. Pendekatan Pengujian**
- Level: unit, integration, system, acceptance
- Jenis: fungsional, non-fungsional, regression
- Teknik: black-box, white-box, experience-based
- Traceability: requirement → modul → skenario (pastikan setiap requirement punya test case)

**3. Jadwal dan Estimasi**
- Kapan mulai, kapan selesai
- Resource yang dibutuhkan (jumlah QA, effort per modul)
- Milestone dan deliverables

**4. Lingkungan Pengujian**
- Environment: development, staging, production
- Data test: sumber, volume, karakteristik
- Tools: test management, automation, defect tracking

**5. Entry dan Exit Criteria**
- Entry criteria: kapan test boleh dimulai (harus terukur)
  - Contoh: "Requirement finalized, environment staging ready, test data available"
- Exit criteria: kapan test dianggap selesai (harus terukur)
  - Contoh: "0 open critical, maks 3 open major, pass rate ≥ 95%, coverage ≥ 90%"

**6. Risiko dan Mitigasi**
- Identifikasi risiko (likelihood × impact)
- Prioritaskan risiko tinggi
- Rencana mitigasi untuk setiap risiko
- Risk-based testing: risiko tinggi = test lebih awal dan lebih mendalam

**7. Defect Management**
- Bagaimana defect dicatat (template, field wajib)
- Bagaimana defect diprioritaskan (severity, priority)
- Bagaimana defect ditindaklanjuti (assign, fix, verify, close)
- SLA untuk setiap severity

**8. Peran dan Tanggung Jawab**
- Siapa melakukan apa (QA Lead, QA Engineer, PM, developer, business user)

### 4. Verifikasi Dokumen

Pastikan Test Plan memuat:
- [ ] Tujuan pengujian yang jelas
- [ ] Scope yang jelas (apa yang diuji dan TIDAK diuji)
- [ ] Traceability requirement → modul → skenario
- [ ] Entry dan exit criteria yang terukur
- [ ] Risiko dan mitigasi
- [ ] Defect management process
- [ ] Peran dan tanggung jawab

### 5. Laporkan Hasil

Berikan laporan ringkas:
- Path dokumen Test Plan yang dibuat
- Jumlah requirement yang di-cover
- Jumlah test case yang direncanakan
- Entry dan exit criteria yang ditetapkan
- Risiko tinggi yang diidentifikasi
- Blocker atau field yang perlu dikonfirmasi

## Output yang Diharapkan

- Dokumen Test Plan yang lengkap dan sesuai template 01_TEST_PLAN.md
- Test Plan memuat semua komponen ISTQB CTAL-TM
- Entry dan exit criteria terukur (bukan sekadar "siap test")
- Traceability requirement → modul → skenario jelas
- Risiko dan mitigasi teridentifikasi
- Dokumen siap di-review oleh stakeholder

## Template yang Dipakai

Skill ini memakai template **01_TEST_PLAN.md**:

📄 [01_TEST_PLAN.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/01_TEST_PLAN.md) (v2.0)

Lihat juga [`docs/LINKS.md`](../../docs/LINKS.md) untuk registry link dinamis.

## Detail Per-Field Template 01_TEST_PLAN.md

Berikut detail setiap field/section di template 01_TEST_PLAN.md — apa field itu, apa yang diisi, format/aturan, dan contoh isi yang benar vs salah.

### Informasi Dokumen (Header)

| Field | Apa Ini | Apa Diisi | Format / Aturan | Contoh Benar | Contoh Salah |
|-------|---------|-----------|-----------------|-------------|-------------|
| Nomor Dokumen | ID dokumen | Identitas dokumen | `TP/[KodeProyek]/[Modul]/[Tahun]` | `TP/QA-PLATFORM/AI-REVIEW/2026` | `Test Plan 1` |
| Versi | Versi dokumen | Nomor versi, naik tiap revisi besar | `1.0`, `1.1`, `2.0` | `1.0` | `final`, `latest` |
| Tanggal | Tanggal pembuatan | Kapan dokumen dibuat | `DD-MM-YYYY` | `08-12-2026` | `Desember 2026` |
| Status | Status approval | Posisi dalam alur review | `Draft`, `Review`, `Approved` | `Draft` | `OK`, `Done` |
| Klasifikasi | Klasifikasi dokumen | Selalu `Internal` | `Internal` | `Internal` | `Public` |

### History Perubahan

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Versi | Versi yang berubah | `1.0`, `1.1` |
| Tanggal | Tanggal perubahan | `DD-MM-YYYY` |
| Perubahan | Deskripsi singkat | `Dokumen awal`, `Tambah scope fitur X` |
| Oleh | Nama pembuat perubahan | `Tim QA`, nama individu |

### Persetujuan

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Role | Peran penanda tangan | `QA Lead`, `Project Manager`, `Technical Lead` |
| Nama | Nama penanda tangan | Nama lengkap |
| Tanggal | Tanggal tanda tangan | `DD-MM-YYYY` |
| Tanda Tangan | Tanda tangan (bisa digital) | — |

### Section 1: Pendahuluan

| Field | Apa Ini | Apa Diisi | Format | Contoh Benar | Contoh Salah |
|-------|---------|-----------|--------|-------------|-------------|
| Tujuan | Tujuan dokumen Test Plan | Apa yang ingin dicapai + konteks proyek/modul | 2-3 kalimat: modul apa, di proyek apa | `Dokumen ini menjelaskan rencana testing untuk modul Login dalam proyek QA Platform` | `Dokumen Test Plan` |
| Struktur Project | Hierarki proyek | Project → Modul → SubModul → Feature | Tree diagram | `Project: QA Platform → Modul: AI Review → SubModul: 1.1 - Code Review` | — |
| Deskripsi Scope | Deskripsi fungsi submodul | Apa fungsi submodul ini | 2-3 kalimat | `Submodul ini menangani login dan autentikasi user...` | `Modul login` |
| Nilai Bisnis | Business value | Manfaat bisnis dari submodul ini | 1-2 kalimat | `Memastikan hanya user terautentikasi yang bisa akses sistem` | `Penting` |
| Fitur Utama | Daftar fitur | Fitur dalam submodul | Bullet list: nama + deskripsi singkat | `Login - Autentikasi user dengan email/password` | `Login, Register` (tanpa deskripsi) |

### Section 2: Strategi Testing

| Field | Apa Ini | Apa Diisi | Format | Contoh Benar | Contoh Salah |
|-------|---------|-----------|--------|-------------|-------------|
| Test Levels | Level pengujian | Unit, Integration, System, UAT | Per level: tanggung jawab, target coverage, tools | `Unit Testing: Developer, 80% min, Jest` | `Semua level` |
| Jenis Testing | Jenis pengujian | Functional, Performance, Security, Regression | Per jenis: scope, tools, frekuensi | `Functional: Positive/Negative/Boundary` | `Functional testing` |
| Automation | Strategi otomasi (opsional) | Tool, target coverage, scope | Per platform: tool, target, scope | `Web: Playwright, 60% coverage, critical path` | `Automated` |
| Performance SLA | Target performa | P95 response time + error rate per kategori API | Tabel: kategori, P95, error rate, prioritas | `Critical API: P95 < 1500ms, Error < 0.1%` | `Cepat` |

### Section 3: Scope Testing

| Field | Apa Ini | Apa Diisi | Format | Contoh Benar | Contoh Salah |
|-------|---------|-----------|--------|-------------|-------------|
| In Scope | Fitur yang diuji | Daftar fitur + sub-fitur + prioritas + jenis test | Tabel: No, Feature, Sub-Feature, Prioritas, Jenis Test | `Login, Login dengan email, Critical, Functional` | `Semua fitur` |
| RBAC Roles | Role yang diuji | Role user yang akan di-test | Checklist: Super Admin, Admin, User, Guest | `[x] Admin, [x] User` | — |
| Environments | Environment yang dipakai | Dev, Staging, Production | Checklist | `[x] Staging` | — |
| Out of Scope | Yang TIDAK diuji | Fitur + alasan | Tabel: Fitur, Alasan | `Payment, belum diimplementasikan` | `Tidak ada` |

### Section 4: Test Environment

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Environment | Nama environment | `Development`, `Staging`, `Production` |
| URL | URL environment | Full URL |
| Database | Nama + versi database | `PostgreSQL 15` |
| Services | Daftar service + versi | `Auth Service v2.1` |
| Test Data | Lokasi/deskripsi data test | `Seed data dari folder /tests/fixtures` |

### Section 5: Jadwal Testing

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Tanggal Mulai | Kapan testing dimulai | `DD-MM-YYYY` |
| Tanggal Selesai | Kapan testing selesai | `DD-MM-YYYY` |
| Milestone | Tahapan testing + tanggal | Per milestone: deskripsi, tanggal, deliverable |
| Resource | Resource yang dibutuhkan | Jumlah QA, effort per modul |

### Section 6: Integrasi QATM

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| QATM Spreadsheet URL | Link ke QATM sheet | Full URL Google Sheets |
| Spreadsheet ID | ID spreadsheet | 44-character ID |
| Dashboard URL | Link QA Dashboard | URL jika terdaftar |
| Tab Sheet Name | Nama tab di QATM | `[MODULE]-[SUBMODULE]` |

### Section 7: Entry & Exit Criteria

| Field | Apa Ini | Apa Diisi | Format | Contoh Benar | Contoh Salah |
|-------|---------|-----------|--------|-------------|-------------|
| Entry Criteria | Kapan test boleh dimulai | Syarat yang harus dipenuhi SEBELUM testing | Checklist terukur | `[x] Requirement finalized, [x] Environment staging ready` | `Siap test` |
| Exit Criteria | Kapan test dianggap selesai | Syarat yang harus dipenuhi AGAR testing selesai | Checklist terukur dengan angka | `[x] 0 open Critical, [x] Pass rate >= 95%` | `Test selesai` |

### Section 8: Manajemen Defect

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Defect Workflow | Alur defect | `Open → In Progress → Fixed → Verified → Closed` |
| Severity Classification | Klasifikasi severity | `Critical/High/Medium/Low` + definisi per level |
| Defect Template | Field wajib defect | Bug ID, Type, Priority, Status, Steps, Expected/Actual |
| SLA per Severity | Target waktu perbaikan | Critical: 1 hari, High: 3 hari, Medium: 7 hari |

### Section 9: Manajemen Risiko

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Risiko | Deskripsi risiko | Kalimat spesifik |
| Probabilitas | Kemungkinan terjadi | `High`, `Medium`, `Low` |
| Dampak | Dampak jika terjadi | `High`, `Medium`, `Low` |
| Mitigasi | Rencana penanganan | Kalimat actionable |

### Section 10: Referensi

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Dokumen Terkait | Dokumen yang dirujuk | Nama + link: PRD, SIT Report, UAT Report, QATM |
| Standards | Standar yang dipakai | ISTQB, OWASP, WCAG + link |
| Glossary | Daftar istilah | Term + definisi |

Untuk contoh Test Plan terisi, lihat [`examples/test-plan-contoh.md`](../../examples/test-plan-contoh.md).
> **Catatan:** `examples/test-plan-contoh.md` menggunakan struktur template v1 (lama) dan belum diperbarui ke v2.0. Untuk struktur yang benar, ikuti template `01_TEST_PLAN.md` (v2.0) dan Detail Per-Field di atas.

## Cara Verifikasi

1. Pastikan Test Plan memuat semua komponen: tujuan, scope, pendekatan, jadwal, lingkungan, entry/exit criteria, risiko, defect management, peran
2. Pastikan entry dan exit criteria terukur (misal: "0 open Critical", "pass rate ≥ 95%")
3. Pastikan traceability requirement → modul → skenario jelas
4. Pastikan risiko dan mitigasi teridentifikasi
5. Pastikan tidak ada field yang dikarang (bila konteks tidak cukup, tanya user)

## Batasan

- Skill ini adalah panduan agent, bukan worker QA Platform otomatis
- Skill ini tidak menyediakan Risk Matrix detail (likelihood × impact, matriks 3×3) — itu fitur Fase 2 QA Platform
- Skill ini tidak menyediakan Lesson Learned detail — itu fitur Fase 2
- Skill ini tidak menyediakan QATM dinamis — itu fitur Fase 2
- Skill ini tidak menyediakan closure report — itu DITUNDA (bukan bagian v1)
- Skill ini tidak mengotorisasi keputusan GO/NO-GO — keputusan akhir ada di stakeholder

## Format Laporan Akhir

```text
Test Plan: [path dokumen]
Requirement covered: [X requirement]
Test case planned: [Y test case]
Entry criteria: [terukur, spesifik]
Exit criteria: [terukur, spesifik]
Risiko tinggi: [Z risiko teridentifikasi]
Blocker: [jika ada]
```

## Standar yang Ditegakkan Skill Ini

### Standar ISTQB CTAL-TM (Test Manager)

**Standar apa:**
- Test Plan harus memuat semua komponen ISTQB CTAL-TM: tujuan, scope, pendekatan, jadwal, lingkungan, entry/exit criteria, risiko, defect management, peran
- Entry dan exit criteria harus terukur (bukan sekadar "siap test" atau "test selesai")
- Traceability requirement → modul → skenario harus jelas
- Risiko harus diidentifikasi dan dim mitigasi (risk-based testing)

**Sumber:**
- ISTQB CTAL-TM Syllabus (2019) — Certified Tester Advanced Level: Test Manager
- ISTQB CTFL Syllabus (2018) — Certified Tester Foundation Level
- Materi Confluence CTAL-TM: digitalperuri, space TEST, folder "Team Knowledge & Improvement", parent "Ringkasan ISTQB CTAL-TM" (5.214 baris)

**Langkah verifikasi:**
1. Check dokumen Test Plan memuat semua komponen ISTQB CTAL-TM (tujuan, scope, pendekatan, jadwal, lingkungan, entry/exit criteria, risiko, defect management, peran)
2. Check entry dan exit criteria terukur (misal: "0 open Critical", "pass rate ≥ 95%", "coverage ≥ 90%")
3. Check traceability requirement → modul → skenario jelas (setiap requirement punya test case)
4. Check risiko dan mitigasi teridentifikasi
5. Check tidak ada field yang dikarang (bila konteks tidak cukup, tanya user)

### Standar Template qa-document-templates

**Standar apa:**
- Dokumen harus mengikuti format template 01_TEST_PLAN.md (v2.0)
- Bahasa Indonesia primary, istilah teknis English
- Keputusan PASS/FAIL dan GO/NO-GO tetap English

**Sumber:**
- Template 01_TEST_PLAN.md di repo Samuelpangestu/qa-document-templates (v2.0)

**Langkah verifikasi:**
1. Check dokumen mengikuti struktur template 01_TEST_PLAN.md
2. Check bahasa Indonesia primary, istilah teknis English
3. Check keputusan PASS/FAIL dan GO/NO-GO dalam English

## References

Skill ini diadaptasi dari:
- ISTQB CTAL-TM Syllabus (2019) — Certified Tester Advanced Level: Test Manager
- ISTQB CTFL Syllabus (2018) — Certified Tester Foundation Level
- Materi Confluence CTAL-TM: digitalperuri, space TEST, folder "Team Knowledge & Improvement", parent "Ringkasan ISTQB CTAL-TM" (5.214 baris)
- [fugazi/test-automation-skills-agents](https://github.com/fugazi/test-automation-skills-agents) (MIT) — qa-manual-istqb skill
- [github/awesome-copilot](https://github.com/github/awesome-copilot) — breakdown-breakdown-test skill (9.269 install)
- Template 01_TEST_PLAN.md di repo Samuelpangestu/qa-document-templates (v2.0)
