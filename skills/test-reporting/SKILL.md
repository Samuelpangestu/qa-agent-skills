---
name: test-reporting
description: Buat laporan test v1 (SIT Report + Test Execution Summary) dari data eksekusi QATM dengan metrik coverage, pass/fail, defect, dan rekomendasi GO/NO-GO yang traceable.
version: 1.0.0
last_updated: 2026-12-08
status: Belum divalidasi Samuel
priority: Belum ditentukan
validated_by: Samuel
---

# Test Reporting Generator

Buat laporan test v1 yang terdiri dari SIT Report (template 02) dan Test Execution Summary (template 05) berdasarkan data eksekusi QATM yang sudah ada. Laporan ini memisahkan fakta (angka hasil eksekusi) dari rekomendasi (GO/NO-GO + syarat).

**Catatan:** Closure Report (template 06) DITUNDA — bukan bagian v1. Performance/Security/Regression report juga bukan bagian v1.

## Kapan Dipakai

- Saat perlu membuat SIT Report setelah eksekusi System Integration Test
- Saat perlu membuat Test Execution Summary untuk melaporkan progress pengujian
- Saat perlu menghitung metrik test: coverage, pass/fail/blocked/skipped, defect by severity
- Saat perlu memberikan rekomendasi GO/NO-GO berdasarkan data eksekusi
- Saat perlu membandingkan progress aktual vs rencana

## Kapan TIDAK Dipakai

- Saat perlu generate skenario QATM — gunakan `qatm-content-generator`
- Saat perlu membuat Test Plan — gunakan `test-plan-doc`
- Saat perlu monitoring & control (bukan laporan) — gunakan `test-manager`
- Saat perlu membuat dokumen UAT — gunakan `uat-doc`
- Saat perlu review test code compliance — gunakan `ai-review-compliance`

## Input yang Dibutuhkan

- Data eksekusi QATM (skenario, hasil, defect) — sumber kebenaran
- Test Plan yang menjadi acuan (entry/exit criteria, scope, jadwal)
- Daftar defect dengan severity dan status
- Progress aktual vs rencana (timeline)
- Coverage requirement (berapa % requirement yang sudah diuji)

## Langkah Kerja

### 1. Pahami Konteks Eksekusi

**Baca dan pahami:**
- Data eksekusi QATM (skenario, hasil, defect) — sumber kebenaran
- Test Plan yang menjadi acuan
- Daftar defect dengan severity dan status
- Progress aktual vs rencana

**Urutan membaca:**
1. Data eksekusi QATM terlebih dahulu (sumber kebenaran)
2. Test Plan yang menjadi acuan (entry/exit criteria)
3. Daftar defect dengan severity dan status
4. Progress aktual vs rencana

**Bila konteks tidak cukup:**
- Tanyakan ke user untuk data eksekusi yang tidak lengkap
- Tanyakan ke user untuk defect yang tidak jelas
- Tandai field sebagai `[Perlu dikonfirmasi]` — jangan dikarang

### 2. Baca Template

Download dan baca template yang diperlukan:
- SIT Report: https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/02_SIT_REPORT.md
- Test Execution Summary: https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/05_TEST_EXECUTION_SUMMARY.md
- Lihat juga: docs/LINKS.md untuk registry link dinamis

### 3. Hitung Metrik Test

Dari data eksekusi QATM, hitung metrik berikut:

**Coverage Requirement:**
- Berapa % requirement yang sudah punya test case
- Berapa % requirement yang sudah dieksekusi
- Rumus: (jumlah requirement yang diuji / total requirement) × 100%

**Pass/Fail/Blocked/Skipped:**
- Total test case yang dieksekusi
- Jumlah PASS
- Jumlah FAIL
- Jumlah BLOCKED (test tidak bisa dieksekusi karena blocker)
- Jumlah SKIPPED (test tidak dieksekusi karena alasan tertentu)
- Pass rate: (jumlah PASS / total yang dieksekusi) × 100%

**Defect by Severity:**
- Critical: berapa open, berapa resolved, berapa closed
- Major: berapa open, berapa resolved, berapa closed
- Minor: berapa open, berapa resolved, berapa closed
- Cosmetic: berapa open, berapa resolved, berapa closed

**Defect by Status:**
- Open: defect yang belum dikerjakan
- In Progress: defect yang sedang dikerjakan
- Resolved: defect yang sudah diperbaiki tapi belum diverifikasi
- Closed: defect yang sudah diverifikasi dan ditutup
- Rejected: defect yang ditolak (bukan defect atau duplicate)

**Progress Aktual vs Rencana:**
- Timeline rencana: kapan mulai, kapan selesai
- Timeline aktual: kapan mulai, kapan selesai (atau progress saat ini)
- Deviasi: berapa hari/minggu deviasi dari rencana

### 4. Isi Template SIT Report

Isi setiap section template 02_SIT_REPORT.md dengan data proyek nyata:

**1. Pendahuluan**
- Tujuan SIT Report: melaporkan hasil System Integration Test
- Scope: modul/fitur yang diuji
- Periode: tanggal mulai sampai tanggal selesai
- Referensi: Test Plan, requirement dokumen

**2. Ringkasan Eksekusi**
- Total test case: berapa test case yang direncanakan
- Test case dieksekusi: berapa yang sudah dieksekusi
- Pass: berapa yang PASS
- Fail: berapa yang FAIL
- Blocked: berapa yang BLOCKED
- Skipped: berapa yang SKIPPED
- Pass rate: (PASS / dieksekusi) × 100%

**3. Coverage Requirement**
- Total requirement: berapa requirement yang harus diuji
- Requirement diuji: berapa requirement yang sudah diuji
- Coverage: (requirement diuji / total requirement) × 100%

**4. Defect Summary**
- Total defect: berapa defect ditemukan
- Defect by severity: Critical, Major, Minor, Cosmetic (open/resolved/closed)
- Defect by status: Open, In Progress, Resolved, Closed, Rejected
- Defect density: defect per modul/fitur

**5. Progress Aktual vs Rencana**
- Timeline rencana: kapan mulai, kapan selesai
- Timeline aktual: progress saat ini
- Deviasi: berapa hari/minggu deviasi

**6. Rekomendasi GO/NO-GO**
- Keputusan: GO (lanjut ke UAT) atau NO-GO (tunda atau batalkan)
- Syarat: apa yang harus dipenuhi sebelum lanjut
- Dasar keputusan: metrik + defect (harus traceable ke data)

Contoh rekomendasi yang benar:
- ✅ "GO: exit criteria terpenuhi (0 open critical, pass rate 97%, coverage 95%)"
- ✅ "NO-GO: masih ada 2 open defect critical, pass rate 89%, perlu fix dulu"

Contoh rekomendasi yang salah:
- ❌ "Lanjut" (tidak ada dasar keputusan)
- ❌ "Selesai" (tidak ada metrik)

### 5. Isi Template Test Execution Summary

Isi setiap section template 05_TEST_EXECUTION_SUMMARY.md dengan data proyek nyata:

**1. Ringkasan Eksekusi**
- Total test case: berapa test case yang direncanakan
- Test case dieksekusi: berapa yang sudah dieksekusi
- Pass/Fail/Blocked/Skipped
- Pass rate

**2. Coverage Requirement**
- Total requirement
- Requirement diuji
- Coverage %

**3. Defect Summary**
- Total defect
- Defect by severity
- Defect by status
- Defect density per modul

**4. Progress Aktual vs Rencana**
- Timeline rencana
- Timeline aktual
- Deviasi

**5. Rekomendasi**
- Keputusan GO/NO-GO
- Syarat
- Dasar keputusan (metrik + defect)

### 6. Verifikasi Laporan

Pastikan laporan memuat:
- [ ] Metrik test yang benar (coverage, pass/fail, defect by severity/status)
- [ ] Progress aktual vs rencana
- [ ] Rekomendasi GO/NO-GO yang traceable ke data
- [ ] Tidak ada angka yang dikarang (semua berdasarkan data eksekusi)
- [ ] Pemisahan fakta (angka) dari rekomendasi (GO/NO-GO)

### 7. Laporkan Hasil

Berikan laporan ringkas:
- Path dokumen SIT Report yang dibuat
- Path dokumen Test Execution Summary yang dibuat
- Metrik utama: coverage, pass rate, defect count
- Keputusan GO/NO-GO
- Blocker atau field yang perlu dikonfirmasi

## Output yang Diharapkan

- Dokumen SIT Report yang lengkap dan sesuai template 02_SIT_REPORT.md
- Dokumen Test Execution Summary yang lengkap dan sesuai template 05_TEST_EXECUTION_SUMMARY.md
- Metrik test yang benar dan traceable ke data eksekusi
- Rekomendasi GO/NO-GO yang didasarkan pada metrik + defect (bukan asumsi)
- Pemisahan fakta (angka) dari rekomendasi (GO/NO-GO)

## Template yang Dipakai

Skill ini memakai template:
- **02_SIT_REPORT.md** — untuk SIT Report
- **05_TEST_EXECUTION_SUMMARY.md** — untuk Test Execution Summary
- **09_QATM.md** — untuk standar QATM (struktur test case, execution status, bug lifecycle, metrik)

📄 [02_SIT_REPORT.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/02_SIT_REPORT.md) (v2.0)
📄 [05_TEST_EXECUTION_SUMMARY.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/05_TEST_EXECUTION_SUMMARY.md) (v2.0)
📄 [09_QATM.md](../../docs/templates/09_QATM.md) (v2.1 — salinan in-repo)
📄 [QATM-COLUMNS.md](../../docs/templates/QATM-COLUMNS.md) — detail per-kolom QATM (96 kolom, 10 tab)

Lihat juga [`docs/LINKS.md`](../../docs/LINKS.md) untuk registry link dinamis.

## QATM — Kolom yang Dibaca Skill Ini (Input Data)

Skill test-reporting MEMBACA data dari QATM sebagai sumber kebenaran. Berikut kolom-kolom yang wajib dipahami:

### TC_Execution (Tab 3) — Sumber Data Metrik Eksekusi

| Kolom | Keterangan | Cara Hitung Metrik |
|-------|-----------|--------------------|
| A-G | [AUTO] Sync dari TC_Master | — |
| H-Z (kolom tanggal) | [INPUT] Status per run: `TODO`/`PASSED`/`FAILED`/`BLOCKED` | Pass rate = PASSED / Total × 100% |
| Z | [AUTO] Latest Status; FAILED > BLOCKED > IN PROGRESS > PASSED > TODO | Pakai langsung |

### API_Execution (Tab 5) — Sumber Data Metrik API

| Kolom | Keterangan |
|-------|-----------|
| A-F | [AUTO] Sync dari API_Master |
| G-Y (kolom tanggal) | [INPUT] Status per run |
| Z | [AUTO] Latest Status |

### BugReport (Tab 6) — Sumber Data Defect (22 kolom: A-V)

| Kolom | Header | Arti untuk Reporting | Cara Hitung Metrik |
|-------|--------|---------------------|--------------------|
| A | Bug ID | Unique identifier | — |
| C | Priority | `Critical`/`High`/`Medium`/`Low` | Defect by severity = count per Priority |
| D | Status | `Open`/`In Progress`/`Fixed`/`Verified`/`Closed`/`Reopen`/`Won't Fix` | Defect by status = count per Status |
| E | Feature | Fitur terdampak | Defect density = defect per Feature |
| I | Environment | `Dev`/`Staging/UAT`/`Production` | Filter defect per env |
| M | Related TC_ID | Link ke test case | Traceability defect → test case |

**Open Blocker:** Status Open/In Progress/Reopen/Fixed/Verified/In Progress VAPT/Done VAPT + Priority Critical/High/Medium. Target: 0 sebelum production release.

### Summary (Tab 1) — Sumber KPI Dashboard

| Kolom | Arti untuk Reporting |
|-------|---------------------|
| Pass Rate | (PASSED / Total) × 100% — langsung pakai |
| Open Blocker | Bug blocking release — target 0 |
| Prod Bugs | Bug di Production |

### TC_Master (Tab 2) — Sumber Coverage

| Kolom | Header | Arti untuk Reporting |
|-------|--------|---------------------|
| B | SubModul | Coverage per submodul |
| C | TC_ID | Total test case planned |
| D | Feature | Coverage per fitur |
| E | Priority | Filter by priority |
| N | [AUTO] Test Level | Smoke vs Regression |

> **Detail lengkap semua kolom (dengan note sheet):** [`docs/templates/QATM-COLUMNS.md`](../../docs/templates/QATM-COLUMNS.md)

## Detail Per-Field Template 02_SIT_REPORT.md

Berikut detail setiap field/section di template 02_SIT_REPORT.md — apa field itu, apa yang diisi, format/aturan, dan contoh isi yang benar vs salah.

### Informasi Dokumen (Header)

| Field | Apa Diisi | Format | Contoh Benar |
|-------|-----------|--------|-------------|
| Nomor Dokumen | Identitas dokumen | `SIT/[KodeProyek]/[Modul]/[Tahun]` | `SIT/QA-PLATFORM/AI-REVIEW/2026` |
| Versi | Versi dokumen | `1.0`, `1.1` | `1.0` |
| Periode Testing | Rentang testing | `DD-MM-YYYY s/d DD-MM-YYYY` | `01-12-2026 s/d 05-12-2026` |
| Tanggal Report | Tanggal laporan | `DD-MM-YYYY` | `08-12-2026` |
| Status | Status SIT | `PASS`, `CONDITIONAL`, `NOT PASS` | `PASS` |

### Section 1: Ringkasan Eksekutif

| Field | Apa Diisi | Format | Contoh Benar | Contoh Salah |
|-------|-----------|--------|-------------|-------------|
| Ringkasan | Konteks SIT | Periode, environment, komponen yang diintegrasi | `SIT untuk modul Login dilaksanakan 01-05 Des 2026 di Staging` | `SIT selesai` |
| Hasil Utama | Tabel metric vs target | Total TC, Execution Rate, Pass Rate, Open Blocker, Prod Bugs | Pass Rate 97% (target >= 95%) → PASS | — |
| Status Keseluruhan | PASS/CONDITIONAL/NOT PASS + alasan | Status + justifikasi berdasarkan metrik | `PASS: Pass rate 97%, zero blocker` | `OK` |
| Highlight Utama | Ringkasan angka kunci | Total dieksekusi, pass rate, total bug, critical/high bugs | `45/45 executed, 97% pass, 3 bugs (0 critical)` | — |

### Section 2: Tujuan SIT

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Objektif Testing | Tujuan integrasi | Validasi integrasi antar komponen, data flow, API contract, error handling |
| Kriteria Keberhasilan | Kapan SIT PASS | Checklist terukur: Pass rate >= 95%, zero Critical/High blocker, all integration points working |

### Section 3: Scope Testing

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Internal Component Integration | Komponen yang diintegrasi | Tabel: Komponen A, Komponen B, Jenis Integrasi, Test Coverage |
| Data Flow Scenarios | Alur data | Create/Read/Update/Delete flow |
| Error Handling | Error yang diuji | 400, 401, 403, 404, 500 |
| Out of Scope | Yang TIDAK diuji | External integration, Performance, Security, UI/UX |
| Test Environment | Environment detail | URL, database, services, test data |

### Section 4: Ringkasan Eksekusi Test

| Field | Apa Diisi | Format | Cara Hitung |
|-------|-----------|--------|-------------|
| Statistik Keseluruhan | Total, Dieksekusi, Passed, Failed, Blocked | Tabel: metric, count, persentase | Dari TC_Execution Latest Status |
| Eksekusi per Komponen | Per komponen: total, passed, failed, blocked, pass rate | Tabel | Group by SubModul |
| Eksekusi per Prioritas | Per priority: total, passed, failed, blocked, pass rate | Tabel | Group by Priority |
| Timeline Eksekusi | Timeline harian | Hari 1: Setup & Smoke, Hari 2-3: Core, Hari 4: Error, Hari 5: Fix & Retest | — |

### Section 5: Analisis Bug

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Ringkasan Bug | Total, Resolved, Open | Dari BugReport |
| Per Severity | Ditemukan, Resolved, Open per Critical/High/Medium/Low | Group by Priority |
| Status Blocker | Open Blocker, Prod Bugs | Target: 0 |
| Distribusi per Komponen | Critical/High/Medium/Low per komponen | Group by SubModul + Priority |
| Bug Critical & High | Detail per bug | Bug ID, Severity, Status, Komponen, Deskripsi, Impact, Workaround, Resolusi |

### Section 6: Metric QATM

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| QATM Spreadsheet URL | Link sheet | Full URL |
| Spreadsheet ID | ID sheet | 44-character ID |
| Metric Utama | Pass Rate, Open Blocker, Prod Bugs, Execution Rate | Dari Summary tab |

### Section 7: Kesimpulan & Rekomendasi

| Field | Apa Diisi | Format | Contoh Benar | Contoh Salah |
|-------|-----------|--------|-------------|-------------|
| Kesimpulan | Ringkasan hasil SIT | 2-3 kalimat | `SIT PASS: semua integrasi berfungsi, pass rate 97%, zero blocker` | `Selesai` |
| Rekomendasi | GO/NO-GO ke UAT | GO atau NO-GO + syarat | `GO: lanjut ke UAT sesuai jadwal` atau `NO-GO: perbaiki 2 bug critical dulu` | `Lanjut` |
| Catatan Tambahan | Informasi tambahan | Known issues, workaround, lesson learned | `Bug MED-003 punya workaround: refresh halaman` | — |

## Detail Per-Field Template 05_TEST_EXECUTION_SUMMARY.md

Berikut detail setiap field/section di template 05_TEST_EXECUTION_SUMMARY.md.

### Informasi Dokumen (Header)

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Nomor Dokumen | Identitas | `TES/[KodeProyek]/[Modul]/[Tahun]` |
| Versi | Versi | `1.0` |
| Periode Testing | Rentang | `DD-MM-YYYY s/d DD-MM-YYYY` |
| Tanggal Laporan | Tanggal | `DD-MM-YYYY` |
| Kesiapan UAT | Status | `READY` atau `NOT READY` |

### Ringkasan Eksekutif

| Field | Apa Diisi | Format | Contoh Benar | Contoh Salah |
|-------|-----------|--------|-------------|-------------|
| Status Keseluruhan | Penyelesaian, Pass Rate, Kesiapan UAT | 3 angka + status | `100% complete, 97% pass, READY FOR UAT` | `OK` |
| Metric Utama | Total TC, Executed, Passed, Failed, Blocked, Bugs, Open Blocker, Prod Bugs | Tabel: metric, value, status | `Open Blocker: 0 → PASS` | — |
| Keputusan Kesiapan UAT | READY atau NOT READY + kriteria | Checklist terukur | `READY: pass rate 97% >= 95%, Open Blocker 0` | `READY` (tanpa justifikasi) |

### Status Eksekusi Test

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Eksekusi per Jenis Test | Functional (Web), Functional (Mobile), API, Integration | Tabel per jenis: total, executed, passed, failed, blocked, pass rate |
| Eksekusi per Feature | Per fitur | Tabel: total, executed, passed, failed, pass rate, status |
| Eksekusi per Priority | Critical, High, Medium, Low | Tabel: total, executed, passed, failed, pass rate |

### Ringkasan Bug

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Statistik Bug | Total, Resolved, Open | Dari BugReport |
| Distribusi per Severity | Per Critical/High/Medium/Low: Total, Open, In Progress, Fixed, Verified, Closed | Group by Priority + Status |
| Distribusi per Feature | Per fitur: Critical/High/Medium/Low, Total, Open | Group by Feature + Priority |
| Bug Critical & High | Detail per bug + dampak UAT | Bug ID, Severity, Status, Deskripsi, Dampak, Resolusi, Dampak UAT |
| Bug Trend | Timeline bug | Tanggal, New Bugs, Resolved, Open Cumulative + analisis trend |

### Status Environment

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Kesiapan Environment | Dev, Staging, UAT: URL, Status, Issues, Ready | Tabel per env |
| Checklist UAT Environment | Deployed, test data, test accounts, integration, infrastructure | Checklist |

### Outstanding Items

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Item Critical | Yang HARUS selesai sebelum UAT | Tabel: item, PIC, ETA, status |
| Item Non-Critical | Bisa defer ke post-UAT | Tabel: item, PIC, target, notes |

### QATM Metrics

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| QATM URL + ID | Link sheet | Full URL + 44-char ID |
| Metric Utama | Web/API/Mobile Pass Rate, Open Blocker, Prod Bugs, Execution Rate | Tabel: metric, value, target, status |
| Sumber Data | TC_Master, API_Master, BugReport count | Jumlah per tab |

### Rekomendasi

| Field | Apa Diisi | Format | Contoh Benar |
|-------|-----------|--------|-------------|
| Rekomendasi | GO/NO-GO + syarat | `READY FOR UAT` atau `NOT READY` + justifikasi metrik | `READY FOR UAT: pass rate 97%, 0 open blocker, environment stabil` |

Untuk contoh laporan terisi, lihat:
- [`examples/sit-report-contoh.md`](../../examples/sit-report-contoh.md)
- [`examples/execution-summary-contoh.md`](../../examples/execution-summary-contoh.md)

## Cara Verifikasi

1. Pastikan metrik test benar (coverage, pass/fail, defect by severity/status)
2. Pastikan progress aktual vs rencana jelas
3. Pastikan rekomendasi GO/NO-GO traceable ke data (metrik + defect)
4. Pastikan tidak ada angka yang dikarang (semua berdasarkan data eksekusi)
5. Pastikan pemisahan fakta (angka) dari rekomendasi (GO/NO-GO)
6. Pastikan tidak ada field yang dikarang (bila konteks tidak cukup, tanya user)

## Batasan

- Skill ini adalah panduan agent, bukan worker QA Platform otomatis
- Skill ini tidak menyediakan Risk Matrix detail — itu fitur Fase 2 QA Platform
- Skill ini tidak menyediakan Lesson Learned detail — itu fitur Fase 2
- Skill ini tidak menyediakan QATM dinamis — itu fitur Fase 2
- Skill ini tidak menyediakan closure report (template 06) — itu DITUNDA (bukan bagian v1)
- Skill ini tidak menyediakan performance/security/regression report — itu bukan bagian v1
- Skill ini tidak mengotorisasi keputusan GO/NO-GO — keputusan akhir ada di stakeholder
- Skill ini hanya memakai QATM yang sudah ada — bukan QATM dinamis (Fase 2)

## Format Laporan Akhir

```text
SIT Report: [path dokumen]
Execution Summary: [path dokumen]
Coverage: [X%]
Pass rate: [Y%]
Defect: [Z total, A critical, B major, C minor]
Progress: [aktual vs rencana]
Keputusan: [GO | NO-GO]
Blocker: [jika ada]
```

## Standar yang Ditegakkan Skill Ini

### Standar ISTQB CTAL-TM (Monitoring & Control)

**Standar apa:**
- Laporan test harus memisahkan fakta (angka hasil eksekusi) dari rekomendasi (GO/NO-GO + syarat)
- Rekomendasi GO/NO-GO harus didasarkan pada metrik + defect (bukan asumsi)
- Metrik test harus traceable ke data eksekusi (bukan dikarang)
- Progress aktual vs rencana harus dilaporkan
- Defect harus dilaporkan by severity dan status
- Coverage requirement harus dihitung

**Sumber:**
- ISTQB CTAL-TM Syllabus (2019) — Certified Tester Advanced Level: Test Manager, bab Monitoring & Control
- ISTQB CTFL Syllabus (2018) — Certified Tester Foundation Level
- Materi Confluence CTAL-TM: digitalperuri, space TEST, folder "Team Knowledge & Improvement"

**Langkah verifikasi:**
1. Check laporan memisahkan fakta (angka) dari rekomendasi (GO/NO-GO)
2. Check rekomendasi GO/NO-GO didasarkan pada metrik + defect (traceable)
3. Check metrik test traceable ke data eksekusi (bukan dikarang)
4. Check progress aktual vs rencana dilaporkan
5. Check defect dilaporkan by severity dan status
6. Check coverage requirement dihitung

### Standar Metrik Test Reporting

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
- QATM (QA Test Management) template yang sudah ada di repo internal

**Langkah verifikasi:**
1. Check coverage requirement dihitung dengan benar
2. Check pass rate dihitung dengan benar
3. Check defect density dihitung per modul/fitur
4. Check defect dilaporkan by severity (Critical, Major, Minor, Cosmetic)
5. Check defect dilaporkan by status (Open, In Progress, Resolved, Closed, Rejected)
6. Check progress aktual vs rencana dilaporkan (deviasi dari timeline)

### Standar Template qa-document-templates

**Standar apa:**
- Dokumen harus mengikuti format template 02_SIT_REPORT.md dan 05_TEST_EXECUTION_SUMMARY.md (v2.0)
- Bahasa Indonesia primary, istilah teknis English
- Keputusan PASS/FAIL dan GO/NO-GO tetap English

**Sumber:**
- Template 02_SIT_REPORT.md di repo Samuelpangestu/qa-document-templates (v2.0)
- Template 05_TEST_EXECUTION_SUMMARY.md di repo Samuelpangestu/qa-document-templates (v2.0)

**Langkah verifikasi:**
1. Check dokumen mengikuti struktur template 02 dan 05
2. Check bahasa Indonesia primary, istilah teknis English
3. Check keputusan GO/NO-GO dalam English

## References

Skill ini diadaptasi dari:
- ISTQB CTAL-TM Syllabus (2019) — Certified Tester Advanced Level: Test Manager, bab Monitoring & Control
- ISTQB CTFL Syllabus (2018) — Certified Tester Foundation Level, bab Test Measurement
- Materi Confluence CTAL-TM: digitalperuri, space TEST, folder "Team Knowledge & Improvement"
- QATM (QA Test Management) template yang sudah ada di repo internal
- Template 02_SIT_REPORT.md di repo Samuelpangestu/qa-document-templates (v2.0)
- Template 05_TEST_EXECUTION_SUMMARY.md di repo Samuelpangestu/qa-document-templates (v2.0)
