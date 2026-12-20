# Template 01 — Test Plan: Detail Per Field/Seksi

Dokumen ini menjelaskan setiap field dan seksi di template 01_TEST_PLAN.md — apa field itu, apa yang diisi, format/aturan, dan contoh isi. Skill test-plan-doc menggunakan file ini sebagai referensi saat mengisi template.

**Sumber:** [01_TEST_PLAN.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/01_TEST_PLAN.md) (v2.0, 540 baris)

---

## Header Dokumen

| Field | Apa Ini | Format / Aturan | Contoh Isi |
|-------|---------|-----------------|------------|
| PROYEK | Nama proyek | Nama lengkap proyek | `QA Platform`, `SINET Mobile App` |
| MODUL | Nama modul dalam proyek | Nama modul yang diuji | `AI Review`, `Authentication` |
| SUBMODUL | Kode + nama submodul | `[Kode] - [Nama]` | `1.1 - Login Page` |

## Informasi Dokumen

| Field | Apa Ini | Format / Aturan | Contoh Isi |
|-------|---------|-----------------|------------|
| Nomor Dokumen | ID dokumen | `TP/[KodeProyek]/[Modul]/[Tahun]` | `TP/QA-PLATFORM/AI-Review/2026` |
| Versi | Versi dokumen | Angka; mulai dari 1.0 | `1.0` |
| Tanggal | Tanggal dokumen dibuat | `DD-MM-YYYY` | `08-12-2026` |
| Status | Status approval | `[ ] Draft [ ] Review [ ] Approved` | `[x] Draft` |
| Klasifikasi | Klasifikasi keamanan | `Internal` (tetap) | `Internal` |

## History Perubahan

| Field | Apa Ini | Format / Aturan | Contoh Isi |
|-------|---------|-----------------|------------|
| Versi | Versi yang diubah | Angka | `1.0` |
| Tanggal | Tanggal perubahan | `DD-MM-YYYY` | `08-12-2026` |
| Perubahan | Deskripsi perubahan | Singkat | `Dokumen awal` |
| Oleh | Pembuat perubahan | Nama/Tim | `Tim QA` |

## Persetujuan

| Field | Apa Ini | Format / Aturan | Contoh Isi |
|-------|---------|-----------------|------------|
| QA Lead | QA Lead yang menyetujui | Nama + tanggal + tanda tangan | `Samuel Pangestu` |
| Project Manager | PM yang menyetujui | Nama + tanggal + tanda tangan | — |
| Technical Lead | Tech Lead yang menyetujui | Nama + tanggal + tanda tangan | — |

---

## Seksi 1: Pendahuluan

### 1.1 Tujuan
**Apa ini:** Deskripsi singkat tujuan Test Plan. Menjelaskan scope testing dalam 2-3 kalimat.

**Format:** `Dokumen ini menjelaskan rencana testing untuk [SubModul] dalam project [Proyek].`

### 1.2 Struktur Project
**Apa ini:** Diagram hierarki project → modul → submodul → feature.

**Format:** Tree diagram dengan indentasi:
```
Project: [Nama Proyek]
 └─ Modul: [Nama Modul]
     └─ SubModul: [Kode] - [Nama SubModul]
         ├─ Feature 1
         ├─ Feature 2
         └─ Feature 3
```

### 1.3 Deskripsi Scope
**Apa ini:** Penjelasan fungsi submodul dalam 2-3 kalimat + nilai bisnis + fitur utama.

| Sub-field | Apa Ini | Format | Contoh |
|-----------|---------|--------|--------|
| SubModul | Deskripsi fungsi | 2-3 kalimat | `Submodul Login menangani autentikasi user...` |
| Nilai Bisnis | Business value | 1-2 kalimat | `Memastikan keamanan akses pengguna ke sistem` |
| Fitur Utama | Daftar fitur utama | Bullet list: `[Feature] - [Deskripsi]` | `Login - Autentikasi user dengan email/password` |

---

## Seksi 2: Strategi Testing

### 2.1 Test Levels
**Apa ini:** Level pengujian yang akan dilakukan, tanggung jawab, target, dan tools.

| Sub-field | Apa Ini | Format / Aturan | Contoh |
|-----------|---------|-----------------|--------|
| Unit Testing | Tanggung jawab developer | Target coverage 80% minimum | Jest/JUnit/PyTest |
| Integration Testing | QA + Developer | Scope integrasi komponen | Postman/REST Assured |
| System Testing | Tim QA | E2E workflow | Playwright/Selenium/Appium |
| User Acceptance Testing | Stakeholder + QA | Validasi bisnis | Manual dengan panduan QA |

### 2.2 Test Types
**Apa ini:** Jenis pengujian yang akan dilakukan.

| Sub-field | Apa Ini | Contoh |
|-----------|---------|--------|
| Functional | Validasi fungsi sesuai requirement | Login, CRUD, workflow |
| Regression | Re-test setelah code changes | Smoke test harian |
| Integration | Interaksi antar komponen | API integration, DB sync |
| Security | Keamanan aplikasi | Auth, authorization, input validation |
| Performance | Performa sistem | Load test, stress test |

### 2.3 Test Techniques
**Apa ini:** Teknik desain test case.

| Teknik | Apa Ini | Kapan Dipakai |
|--------|---------|---------------|
| Black-box | Test dari perspektif user tanpa lihat code | Functional testing |
| White-box | Test dengan lihat code/internal | Unit testing |
| Experience-based | Berdasarkan pengalaman tester | Exploratory testing |

### 2.4 Traceability
**Apa ini:** Matriks yang menghubungkan requirement → test case.

**Format:** `[Requirement ID] → [Test Case ID] → [Feature]`

---

## Seksi 3: Scope Testing

### 3.1 In Scope
**Apa ini:** Daftar fitur/modul yang AKAN diuji.

**Format:** Tabel: `No | Feature | Sub-Feature | User Role | Prioritas | Test Case Count`

### 3.2 Out of Scope
**Apa ini:** Daftar fitur/modul yang TIDAK diuji + alasan.

**Format:** Tabel: `No | Feature | Alasan Tidak Diuji`

---

## Seksi 4: Test Environment

### 4.1 Environment Detail
**Apa ini:** Spesifikasi environment pengujian.

| Sub-field | Apa Ini | Contoh |
|-----------|---------|--------|
| Environment | Nama environment | Dev, Staging, Production |
| URL | URL akses | `https://staging.example.com` |
| Database | DB yang dipakai | PostgreSQL 14 |
| OS/Browser | OS dan browser untuk test | Windows 11, Chrome 120 |

### 4.2 Test Data
**Apa ini:** Sumber dan karakteristik data test.

| Sub-field | Apa Ini | Contoh |
|-----------|---------|--------|
| Sumber | Dari mana data berasal | `Generated via script seed`, `Production copy (anonymized)` |
| Volume | Berapa banyak data | `100 user accounts`, `50 produk` |
| Karakteristik | Sifat data | `Valid credentials`, `Edge case values` |

### 4.3 Tools
**Apa ini:** Tools yang dipakai untuk test management, automation, defect tracking.

| Sub-field | Contoh |
|-----------|--------|
| Test Management | QATM (Google Sheets) |
| Automation | Playwright, K6, Appium |
| Defect Tracking | Jira, BugReport di QATM |
| Reporting | Jenkins, QA Dashboard |

---

## Seksi 5: Jadwal Testing

**Apa ini:** Timeline pengujian dengan milestone.

| Sub-field | Apa Ini | Format / Aturan | Contoh |
|-----------|---------|-----------------|--------|
| Tanggal Mulai | Kapan testing dimulai | `DD-MM-YYYY` | `08-12-2026` |
| Tanggal Selesai | Kapan testing selesai | `DD-MM-YYYY` | `15-12-2026` |
| Durasi | Lama testing | Hari/minggu | `8 hari`, `2 minggu` |
| Milestone | Titik penting dalam jadwal | Tabel: `Milestone | Tanggal | Deliverable` | `Test Case Review → 10-12-2026` |

### Resource
**Apa ini:** Resource yang dibutuhkan.

| Sub-field | Contoh |
|-----------|--------|
| QA Engineer | 2 orang |
| Test Environment | Staging |
| Tools | Playwright, QATM |

---

## Seksi 6: Integrasi QATM

**Apa ini:** Cara Test Plan terhubung dengan QATM.

| Sub-field | Apa Ini | Contoh |
|-----------|---------|--------|
| QATM Tab Name | Nama tab di QATM | `AUTH-LOGIN` |
| TC_Master | Test case didefinisikan di tab TC_Master | — |
| TC_Execution | Hasil eksekusi dicatat di TC_Execution | — |
| BugReport | Defect dicatat di BugReport | — |

---

## Seksi 7: Entry & Exit Criteria

### Entry Criteria
**Apa ini:** Syarat yang HARUS dipenuhi SEBELUM testing dimulai.

| Criteria | Apa Ini | Format | Contoh |
|----------|---------|--------|--------|
| Requirement | Apakah requirement sudah final | Status | `Requirement finalized dan approved` |
| Environment | Apakah environment siap | Status | `Environment Staging ready dan stabil` |
| Test Data | Apakah test data tersedia | Status | `Test data available (100 user accounts)` |
| Test Case | Apakah test case sudah di-review | Status | `Test case approved oleh QA Lead` |
| Tools | Apakah tools siap | Status | `QATM template siap, Playwright configured` |

### Exit Criteria
**Apa ini:** Syarat yang HARUS dipenuhi SEBELUM testing dinyatakan selesai.

| Criteria | Target | Terukur? |
|----------|--------|----------|
| Open Blocker (Critical) | 0 | Ya |
| Open Major Defect | Maks 3 | Ya |
| Pass Rate | ≥ 95% | Ya |
| Coverage Requirement | ≥ 90% | Ya |
| Regression Test | 100% executed | Ya |

---

## Seksi 8: Manajemen Defect

### 8.1 Defect Lifecycle
**Apa ini:** Alur hidup defect dari ditemukan sampai ditutup.

**Format:** `Open → In Progress → Fixed → Verified → Closed`

### 8.2 Severity & Priority

| Severity | Definisi | Release Impact |
|----------|----------|----------------|
| Critical | System down, data loss | Release BLOCKED |
| High | Major feature broken | Need fix or PM approval |
| Medium | Minor feature issue | Potential blocker |
| Low | Cosmetic | Non-blocker |

### 8.3 SLA Defect

| Severity | Target Fix | Target Retest |
|----------|------------|---------------|
| Critical | < 4 jam | < 2 jam |
| High | < 24 jam | < 8 jam |
| Medium | < 72 jam | < 24 jam |
| Low | Next sprint | Next sprint |

---

## Seksi 9: Manajemen Risiko

**Apa ini:** Identifikasi risiko, likelihood, impact, dan mitigasi.

| Sub-field | Apa Ini | Format | Contoh |
|-----------|---------|--------|--------|
| Risiko | Deskripsi risiko | Kalimat | `Environment tidak stabil` |
| Likelihood | Kemungkinan terjadi | High/Medium/Low | `Medium` |
| Impact | Dampak jika terjadi | High/Medium/Low | `High` |
| Mitigasi | Rencana penanganan | Kalimat actionable | `Siapkan backup environment; koordinasi dengan DevOps` |
| Risk Level | Likelihood × Impact | Critical/High/Medium/Low | `High` |

---

## Seksi 10: Referensi

**Apa ini:** Daftar dokumen terkait.

| Sub-field | Contoh |
|-----------|--------|
| PRD / Requirement | Link ke dokumen requirement |
| User Stories | Link ke Jira epic/story |
| Technical Spec | Link ke dokumen teknis |
| QATM | Link ke QATM sheet |

---

## Catatan Penting

1. **Language:** English is the primary repository language; preserve exact source quotations, UI labels, and domain terms where needed. PASS/FAIL and GO/NO-GO remain English. See [CONTRIBUTING.md](../../CONTRIBUTING.md#language-policy).
2. **Jangan dikarang:** Bila data tidak tersedia, tulis `[Perlu dikonfirmasi]` — jangan isi dengan tebakan.
3. **Entry/Exit criteria HARUS terukur:** "Siap test" bukan entry criteria. "0 open Critical, pass rate ≥ 95%" adalah exit criteria.
4. **Traceability wajib:** Setiap requirement harus punya minimal 1 test case. Setiap test case harus bisa ditelusur ke requirement.
