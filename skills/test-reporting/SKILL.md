---
name: test-reporting
description: Buat laporan test v1 (SIT Report + Test Execution Summary) dari data eksekusi QATM dengan metrik coverage, pass/fail, defect, dan rekomendasi GO/NO-GO yang traceable.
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
📄 [09_QATM.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/09_QATM.md) (v2.1)

Lihat juga [`docs/LINKS.md`](../../docs/LINKS.md) untuk registry link dinamis.

Untuk contoh laporan terisi, lihat:
- [`examples/test-reporting/sit-report-contoh.md`](../../examples/test-reporting/sit-report-contoh.md)
- [`examples/test-reporting/execution-summary-contoh.md`](../../examples/test-reporting/execution-summary-contoh.md)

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
