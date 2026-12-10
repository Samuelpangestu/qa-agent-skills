---
name: test-manager
description: Merencanakan, memantau, dan mengendalikan pengujian (scope, jadwal, risiko, defect, GO/NO-GO) sesuai ISTQB CTAL-TM, dengan keputusan yang bisa dipercaya berdasarkan bukti.
version: 1.0.0
last_updated: 2026-12-08
status: Belum divalidasi Samuel
priority: Belum ditentukan
validated_by: Samuel
---

# Test Manager

Merencanakan, memantau, dan mengendalikan pengujian sesuai ISTQB CTAL-TM. Produk nyata seorang test manager bukan test plan itu sendiri, melainkan **keputusan yang bisa dipercaya** berdasarkan bukti.

## Kapan Dipakai

- Saat perlu merencanakan pengujian dari awal (Test Plan)
- Saat perlu memantau progres pengujian dan membandingkan aktual vs rencana
- Saat perlu mengendalikan pengujian: re-prioritisasi saat risiko jadi issue, manajemen defect, keputusan GO/NO-GO
- Saat perlu membuat laporan monitoring & control
- Saat perlu mengarsipkan hasil pengujian (completion)

## Kapan TIDAK Dipakai

Skill ini **BUKAN** generator skenario QATM. Skill ini **membaca** data QATM untuk laporan monitoring, tetapi **tidak menghasilkan** (generate) baris TC_Master atau API_Master ke QATM. Jika Anda perlu:

- **Generate skenario menjadi baris QATM** (isi TC_Master, API_Master): gunakan skill `qatm-content-generator` (skill ke-10, sedang dikerjakan terpisah)
- **Generate script Playwright dari skenario**: gunakan `qa-web-automation` atau `qa-web-automation-peruri`
- **Generate laporan dari data QATM yang sudah ada**: gunakan `test-reporting`

## Input yang Dibutuhkan

- Requirement atau acceptance criteria yang akan diuji
- Scope pengujian: modul, fitur, requirement yang akan diuji (dan yang TIDAK diuji)
- Jadwal dan timeline pengujian
- Resource yang tersedia (QA, environment, tools)
- Risiko yang diketahui dan mitigasi
- Data eksekusi test (untuk monitoring & control)
- Daftar defect (untuk monitoring & control)

## Langkah Kerja

### 1. Pahami Konteks Proyek

- Baca requirement atau acceptance criteria
- Identifikasi stakeholder dan peran (QA Lead, PM, developer, business user)
- Pahami lingkungan pengujian (environment, data test, tools)
- Identifikasi kendala dan asumsi

### 2. Perencanaan Pengujian (Test Planning)

Buat Test Plan yang memuat:

**Tujuan Pengujian:**
- Apa yang ingin dicapai (misal: memverifikasi requirement fungsional, memastikan tidak ada defect critical)

**Scope:**
- Apa yang diuji (modul, fitur, requirement)
- Apa yang TIDAK diuji (dan alasannya)

**Pendekatan Pengujian:**
- Level: unit, integration, system, acceptance
- Jenis: fungsional, non-fungsional, regression
- Teknik: black-box, white-box, experience-based

**Jadwal dan Estimasi:**
- Kapan mulai, kapan selesai
- Resource yang dibutuhkan (jumlah QA, effort per modul)
- Milestone dan deliverables

**Lingkungan Pengujian:**
- Environment: development, staging, production
- Data test: sumber, volume, karakteristik
- Tools: test management, automation, defect tracking

**Entry dan Exit Criteria:**
- Entry: kapan test boleh dimulai (requirement finalized, environment ready, test data available, test case approved)
- Exit: kapan test dianggap selesai (0 open critical, pass rate ≥ 95%, coverage ≥ 90%)

**Risiko dan Mitigasi:**
- Identifikasi risiko (likelihood × impact)
- Prioritaskan risiko tinggi
- Rencana mitigasi untuk setiap risiko
- Risk-based testing: risiko tinggi = test lebih awal dan lebih mendalam

**Defect Management:**
- Bagaimana defect dicatat (template, field wajib)
- Bagaimana defect diprioritaskan (severity, priority)
- Bagaimana defect ditindaklanjuti (assign, fix, verify, close)
- SLA untuk setiap severity

**Peran dan Tanggung Jawab:**
- Siapa melakukan apa (QA Lead, QA Engineer, PM, developer, business user)

### 3. Monitoring dan Control

Pantau progres pengujian secara berkala:

**Progress Eksekusi:**
- Total test case sudah dieksekusi
- Pass/fail/blocked/skipped
- Progress aktual vs rencana (timeline)

**Defect:**
- Jumlah defect by severity dan status
- Trend defect (apakah meningkat atau menurun)
- Defect density per modul/fitur

**Risiko:**
- Risiko yang sudah jadi issue
- Dampak issue terhadap pengujian
- Re-prioritisasi pengujian

**Metrik yang Dilaporkan:**
- Coverage requirement (% requirement yang sudah punya test case)
- Pass rate (% test case yang pass dari total yang dieksekusi)
- Defect density (defect per modul/fitur)
- Defect by severity dan status
- Progress aktual vs rencana (timeline)

### 4. Keputusan GO/NO-GO

Buat keputusan berdasarkan bukti:

**GO (lanjut ke fase berikutnya):**
- Exit criteria terpenuhi
- 0 open defect critical
- Pass rate ≥ 95%
- Coverage requirement ≥ 90%
- Stakeholder approve

**NO-GO (tunda atau batalkan):**
- Exit criteria tidak terpenuhi
- Ada open defect critical
- Pass rate < 95%
- Coverage requirement < 90%
- Risiko tinggi belum term mitigasi

### 5. Completion

Arsipkan hasil pengujian:
- Test Plan final
- Test case dan hasil eksekusi
- Defect report
- Monitoring & control report
- Lesson learned (untuk Fase 2)

## Output yang Diharapkan

- Test Plan yang lengkap dan sesuai ISTQB CTAL-TM
- Laporan monitoring & control yang membandingkan aktual vs rencana
- Keputusan GO/NO-GO yang bisa dipercaya berdasarkan bukti
- Arsip hasil pengujian yang lengkap

## Template yang Dipakai

Skill ini memakai template **01_TEST_PLAN.md** untuk dokumen Test Plan, dan **membaca** **09_QATM.md** untuk data monitoring & control. Skill ini TIDAK menghasilkan (generate) baris baru ke QATM.

📄 [01_TEST_PLAN.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/01_TEST_PLAN.md) (v2.0)
📄 [09_QATM.md](../../docs/templates/09_QATM.md) (v2.1 — salinan in-repo, dibaca untuk monitoring)
📄 [QATM-COLUMNS.md](../../docs/templates/QATM-COLUMNS.md) — detail per-kolom QATM (96 kolom, 10 tab)

Lihat juga [`docs/LINKS.md`](../../docs/LINKS.md) untuk registry link dinamis.

## QATM — Kolom yang Dipakai Skill Ini

Skill test-manager menggunakan QATM untuk monitoring & control. Kolom-kolom berikut wajib dipahami saat membaca/mengisi QATM:

### TC_Master (Tab 2) — Definisi Test Case (16 kolom: A-P)

| Kolom | Header | Diisi Apa | Format |
|-------|--------|-----------|--------|
| B | SubModul | Smallest standalone unit; 3rd level hierarchy | `1.1`, `Talenta` |
| C | TC_ID | Unique identifier; jangan diubah | `TC001`, `TC-LOGIN-001` |
| D | Feature | Nama fitur/halaman | Teks bebas, konsisten |
| E | Priority | Urgensi + dampak release | `Critical`/`High`/`Medium`/`Low`/`Lowest` |
| F | Platform | Target platform | `Web`/`Mobile`/`Web & Mobile` |
| G | Test Type | Kategori skenario | `Positive`/`Negative`/`Edge Case` |
| H | Automated | Status otomasi | `Automated`/`To Do`/`Manual`/`Cannot be Automated` |
| I | Version | App version saat TC dibuat | `v1.0`, `v2.3` |
| J | Role (RBAC) | User role | `Admin`/`Super Admin`/`User`/`Viewer`/`Operator`/`Supervisor`/`Guest` |
| K | Scenario | Judul skenario | `[Role] Successfully [Verb] [Object]` atau `[Role] Failed to [Verb] [Object] with [Condition]` |
| L | Steps / Gherkin | Langkah BDD | Given-When-Then |
| M | Expected Result | Assertion spesifik & terukur | `User sees success message: Account created` |
| N | [AUTO] Test Level | Auto dari Priority | `Smoke` (Critical/High/Medium), `Regression` (Low/Lowest) |
| O | Requirement ID | Link RTM | `REQ-AUTH-001` |
| P | Requirement Desc | Deskripsi requirement | Opsional |

### TC_Execution (Tab 3) — Log Eksekusi

| Kolom | Keterangan |
|-------|------------|
| A-G | [AUTO] Sync dari TC_Master; JANGAN edit |
| H-Z | [INPUT] Status per tanggal: `TODO`/`PASSED`/`FAILED`/`BLOCKED` |
| Z | [AUTO] Latest Status: `FAILED > BLOCKED > IN PROGRESS > PASSED > TODO` |

### BugReport (Tab 6) — Defect Tracking (22 kolom: A-V)

| Kolom Kunci | Diisi Apa | Format |
|-------------|-----------|--------|
| A (Bug ID) | Unique identifier | `BUG-WEB-001`, `SQA-2026` |
| B (Type) | `Bug` atau `Improvement` | Dropdown |
| C (Priority) | Business impact | `Critical`/`High`/`Medium`/`Low` |
| D (Status) | Lifecycle | `Open → In Progress → Fixed → Verified → Closed` |
| I (Environment) | Lokasi bug | `Dev`/`Staging/UAT`/`Production` |
| J (Steps to Reproduce) | Langkah repro; WAJIB | Numbered list + test data |
| K/L (Expected/Actual) | Ekspektasi vs realita | WAJIB; dua-duanya diisi |

**Blocker definition:** Status Open/In Progress/Reopen/Fixed/Verified/In Progress VAPT/Done VAPT + Priority Critical/High/Medium. BUKAN blocker: Closed, Won't Fix.

### Summary (Tab 1) — KPI Dashboard

| Kolom | Arti |
|-------|------|
| Project | Nama proyek |
| Modul | Nama modul |
| Submodul | Pisahkan koma jika >1 |
| QA Lead | QA Team Lead |
| PIC QA | QA Engineer |
| Pass Rate | Auto-calculated |
| Open Blocker | Bug blocking release; target 0 |
| Prod Bugs | Bug di Production |

> **Detail lengkap semua kolom (dengan note sheet):** [`docs/templates/QATM-COLUMNS.md`](../../docs/templates/QATM-COLUMNS.md)

Untuk contoh Test Plan terisi, lihat [`examples/test-plan-contoh.md`](../../examples/test-plan-contoh.md).

## Cara Verifikasi

1. Pastikan Test Plan memuat semua komponen: tujuan, scope, pendekatan, jadwal, lingkungan, entry/exit criteria, risiko, defect management, peran
2. Pastikan entry dan exit criteria terukur (misal: "0 open Critical", "pass rate ≥ 95%")
3. Pastikan keputusan GO/NO-GO didasarkan pada metrik dan bukti (bukan asumsi)
4. Pastikan laporan monitoring & control memisahkan fakta (angka) dari rekomendasi (GO/NO-GO)

## Batasan

- Skill ini adalah panduan agent, bukan worker QA Platform otomatis
- Skill ini tidak menyediakan Risk Matrix detail (likelihood × impact, matriks 3×3) — itu fitur Fase 2 QA Platform
- Skill ini tidak menyediakan Lesson Learned detail — itu fitur Fase 2
- Skill ini tidak menyediakan QATM dinamis — itu fitur Fase 2
- Skill ini tidak menyediakan closure report — itu DITUNDA (bukan bagian v1)
- Skill ini tidak mengotorisasi keputusan GO/NO-GO — keputusan akhir ada di stakeholder

## Format Laporan Akhir

```text
Test Plan: [lengkap | perlu revisi]
Scope: [modul/fitur yang diuji]
Entry Criteria: [terpenuhi | belum terpenuhi]
Exit Criteria: [terpenuhi | belum terpenuhi]
Progress: [X% test case dieksekusi, Y% pass rate]
Defect: [Z open defect, by severity]
Risiko: [risiko tinggi yang jadi issue]
Rekomendasi: [GO | NO-GO] + syarat
Blocker: [jika ada]
```

## Cara Memahami Konteks

**Sumber konteks yang dibaca:**
1. Requirement atau acceptance criteria
2. Scope pengujian (modul, fitur, requirement)
3. Jadwal dan timeline
4. Resource yang tersedia
5. Risiko yang diketahui
6. Data eksekusi test (untuk monitoring)
7. Daftar defect (untuk monitoring)

**Urutan membaca:**
1. Baca requirement/acceptance criteria terlebih dahulu
2. Baca scope pengujian
3. Baca jadwal dan timeline
4. Baca resource yang tersedia
5. Baca risiko yang diketahui
6. Baca data eksekusi test (untuk monitoring)
7. Baca daftar defect (untuk monitoring)

**Bila konteks tidak cukup:**
- Tanyakan ke user untuk requirement yang tidak jelas
- Tanyakan ke user untuk scope yang tidak jelas
- Tandai field sebagai `[Perlu dikonfirmasi]` — jangan dikarang

## Tujuan Tiap Field (dalam Test Plan)

| Field | Tujuan | Contoh Isi yang Benar | Contoh Isi yang Salah |
|-------|--------|----------------------|----------------------|
| Tujuan | Menjelaskan apa yang ingin dicapai | "Memverifikasi requirement fungsional modul login dan memastikan tidak ada defect critical" | "Test modul login" |
| Scope | Menjelaskan apa yang diuji dan tidak diuji | "Modul login, register, dan forgot password. Modul profile TIDAK diuji karena belum stabil" | "Semua modul" |
| Entry criteria | Menjelaskan kapan test boleh dimulai | "Requirement finalized, environment staging ready, test data available" | "Siap test" |
| Exit criteria | Menjelaskan kapan test dianggap selesai | "0 open critical, maks 3 open major, pass rate ≥ 95%" | "Test selesai" |
| Risiko | Menjelaskan risiko dan mitigasi | "Risiko: environment tidak stabil. Mitigasi: prepare backup environment" | "Ada risiko" |
| GO/NO-GO | Keputusan berdasarkan bukti | "GO: exit criteria terpenuhi, 0 open critical, pass rate 97%" | "Lanjut" |

## Standar yang Ditegakkan Skill Ini

### Standar ISTQB CTAL-TM (Test Manager)

**Standar apa:**
- Test Plan harus memuat semua komponen ISTQB CTAL-TM: tujuan, scope, pendekatan, jadwal, lingkungan, entry/exit criteria, risiko, defect management, peran
- Entry dan exit criteria harus terukur (bukan sekadar "siap test" atau "test selesai")
- Traceability requirement → modul → skenario harus jelas
- Risiko harus diidentifikasi dan dim mitigasi (risk-based testing)
- Monitoring & control harus membandingkan aktual vs rencana
- Keputusan GO/NO-GO harus didasarkan pada metrik + bukti (bukan asumsi)
- Laporan harus memisahkan fakta (angka) dari rekomendasi (GO/NO-GO)

**Sumber:**
- ISTQB CTAL-TM Syllabus (2019) — Certified Tester Advanced Level: Test Manager
- ISTQB CTFL Syllabus (2018) — Certified Tester Foundation Level
- Materi Confluence CTAL-TM: digitalperuri, space TEST, folder "Team Knowledge & Improvement", parent "Ringkasan ISTQB CTAL-TM" (5.214 baris)
- `skills/senior-qa-manager/SKILL.md` di repo `qa-automation-agent`

**Langkah verifikasi:**
1. Check Test Plan memuat semua komponen ISTQB CTAL-TM (tujuan, scope, pendekatan, jadwal, lingkungan, entry/exit criteria, risiko, defect management, peran)
2. Check entry dan exit criteria terukur (misal: "0 open Critical", "pass rate ≥ 95%", "coverage ≥ 90%")
3. Check traceability requirement → modul → skenario jelas
4. Check risiko dan mitigasi teridentifikasi
5. Check keputusan GO/NO-GO didasarkan pada metrik + bukti
6. Check laporan memisahkan fakta (angka) dari rekomendasi

### Standar Metrik Test Management

**Standar apa:**
- Coverage requirement: (requirement diuji / total requirement) × 100%
- Pass rate: (PASS / dieksekusi) × 100%
- Defect density: defect per modul/fitur
- Defect by severity: Critical, Major, Minor, Cosmetic
- Defect by status: Open, In Progress, Resolved, Closed, Rejected
- Progress aktual vs rencana: deviasi dari timeline

**Sumber:**
- ISTQB CTAL-TM Syllabus (2019) — bab Monitoring & Control
- ISTQB CTFL Syllabus (2018) — bab Test Measurement

**Langkah verifikasi:**
1. Check coverage requirement dihitung dengan benar
2. Check pass rate dihitung dengan benar
3. Check defect density dihitung per modul/fitur
4. Check defect dilaporkan by severity dan status
5. Check progress aktual vs rencana dilaporkan

## Rules Reference

Skill ini mengikuti rules dari `qa-agent-skills/rules/`:

| Rule ID | Category | Deskripsi |
|---------|----------|-----------|
| [SCENARIO-GEN-001](../../rules/scenario-generation/scenario-development-standards.md) | scenario-generation | Scenario development standards — coverage criteria, priority mapping |
| [SCENARIO-GEN-002](../../rules/scenario-generation/prd-review-guidelines.md) | scenario-generation | PRD review guidelines — readiness assessment before test planning |
| [COMMIT-001](../../rules/commit-versioning/conventional-commit.md) | commit-versioning | Conventional commit format — versioning and release management |

**Cara pakai:** Saat merencanakan pengujian, pastikan test scenarios mengikuti SCENARIO-GEN-001 untuk coverage dan priority. Gunakan SCENARIO-GEN-002 untuk assess PRD readiness sebelum planning.

## References

Skill ini diadaptasi dari:
- ISTQB CTAL-TM Syllabus (2019) — Certified Tester Advanced Level: Test Manager
- ISTQB CTFL Syllabus (2018) — Certified Tester Foundation Level
- Materi Confluence CTAL-TM: digitalperuri, space TEST, folder "Team Knowledge & Improvement", parent "Ringkasan ISTQB CTAL-TM" (5.214 baris)
- `skills/senior-qa-manager/SKILL.md` di repo `qa-automation-agent`
