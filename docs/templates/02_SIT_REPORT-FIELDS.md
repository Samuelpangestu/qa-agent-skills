# Template 02 — SIT Report: Detail Per Field/Seksi

Dokumen ini menjelaskan setiap field dan seksi di template 02_SIT_REPORT.md — apa field itu, apa yang diisi, format/aturan, dan contoh isi. Skill test-reporting menggunakan file ini sebagai referensi saat mengisi template.

**Sumber:** [02_SIT_REPORT.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/02_SIT_REPORT.md) (v2.0, 508 baris)

---

## Header Dokumen

| Field | Apa Ini | Format / Aturan | Contoh Isi |
|-------|---------|-----------------|------------|
| PROYEK | Nama proyek | Nama lengkap | `QA Platform` |
| MODUL | Nama modul | Nama modul yang diuji | `AI Review` |
| SUBMODUL | Kode + nama submodul | `[Kode] - [Nama]` | `1.1 - Login Page` |

## Informasi Dokumen

| Field | Apa Ini | Format / Aturan | Contoh Isi |
|-------|---------|-----------------|------------|
| Nomor Dokumen | ID dokumen | `SIT/[KodeProyek]/[Modul]/[Tahun]` | `SIT/QA-PLATFORM/AI-Review/2026` |
| Versi | Versi dokumen | Angka | `1.0` |
| Periode Testing | Rentang waktu testing | `DD-MM-YYYY s/d DD-MM-YYYY` | `01-12-2026 s/d 07-12-2026` |
| Tanggal Report | Tanggal laporan dibuat | `DD-MM-YYYY` | `08-12-2026` |
| Status | Hasil SIT | `[ ] PASS [ ] CONDITIONAL [ ] NOT PASS` | `[x] PASS` |
| Klasifikasi | Klasifikasi | `Internal` (tetap) | `Internal` |

## History Perubahan

Sama dengan Test Plan: Versi, Tanggal, Perubahan, Oleh.

## Dibuat Oleh

| Role | Nama | Tanggal | Tanda Tangan |
|------|------|---------|--------------|
| QA Lead | [Nama] | | |
| QA Engineer | [Nama] | | |

## Direview Oleh

| Role | Nama | Tanggal | Tanda Tangan |
|------|------|---------|--------------|
| Project Manager | [Nama] | | |
| Technical Lead | [Nama] | | |

---

## Seksi 1: Ringkasan Eksekutif

### 1.1 Ringkasan
**Apa ini:** Paragraf singkat yang menjelaskan kapan SIT dilaksanakan, di environment mana, dan komponen apa yang diintegrasikan.

**Format:** `System Integration Testing (SIT) untuk [SubModul] telah dilaksanakan selama periode [DD-MM-YYYY] s/d [DD-MM-YYYY] di environment Staging. Testing mencakup integrasi antar komponen internal...`

**PENTING:** SIT berfokus pada Integrasi Internal — memastikan komponen dalam satu SubModul dapat berinteraksi dengan benar.

### 1.2 Hasil Utama
**Apa ini:** Tabel metrik utama SIT — target vs actual.

| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| Total Test Cases | [N] | [N] | — |
| Execution Rate | 100% | [N%] | PASS/FAIL |
| Pass Rate | ≥ 95% | [N%] | PASS/FAIL |
| Open Blocker | 0 | [N] | PASS/FAIL |
| Prod Bugs | 0 | [N] | PASS/FAIL |

### 1.3 Status Keseluruhan
**Apa ini:** Status final SIT — PASS, CONDITIONAL, atau NOT PASS — dengan alasan.

| Status | Arti | Contoh Alasan |
|--------|------|---------------|
| PASS | Sistem terintegrasi dengan baik | `Pass rate 98%, zero blocker` |
| CONDITIONAL | Ada issue tapi masih bisa lanjut dengan syarat | `Pass rate 96%, 2 medium bugs dengan workaround` |
| NOT PASS | Ada blocker yang menghalangi | `Pass rate 85%, 3 high severity blockers` |

### 1.4 Highlight Utama
**Apa ini:** Ringkasan angka-angka kunci:
- Total skenario dieksekusi
- Pass rate
- Total bugs ditemukan
- Critical/High severity bugs
- Medium severity bugs

---

## Seksi 2: Tujuan SIT

**Apa ini:** Menjelaskan tujuan SIT — apa yang ingin dicapai dengan integration testing.

Poin-poin yang harus disebutkan:
- Memverifikasi integrasi antar komponen dalam SubModul
- Memastikan data mengalir dengan benar antar komponen
- Mendeteksi defect integrasi sebelum UAT
- Memvalidasi API contract antar komponen

---

## Seksi 3: Scope Testing

### 3.1 Integrasi yang Diuji
**Apa ini:** Daftar pasangan komponen yang diintegrasikan dan diuji.

**Format:** `[Komponen A] <-> [Komponen B]`

### 3.2 Yang Tidak Diuji (Out of Scope)
**Apa ini:** Komponen/integrasi yang TIDAK diuji + alasan.

---

## Seksi 4: Ringkasan Eksekusi Test

### 4.1 Test Execution Summary
**Apa ini:** Tabel ringkasan eksekusi per feature/submodul.

| Feature | Total TC | Executed | Passed | Failed | Blocked | Pass Rate |
|---------|----------|----------|--------|--------|---------|-----------|

### 4.2 Detail per Feature
**Apa ini:** Detail hasil eksekusi per feature — scenario mana yang pass/fail/blocked.

---

## Seksi 5: Analisis Bug

### 5.1 Bug Summary
**Apa ini:** Tabel ringkasan bug by severity dan status.

| Severity | Open | In Progress | Fixed | Verified | Closed | Total |
|----------|------|-------------|-------|----------|--------|-------|
| Critical | | | | | | |
| High | | | | | | |
| Medium | | | | | | |
| Low | | | | | | |

### 5.2 Bug Detail
**Apa ini:** Daftar bug dengan detail: Bug ID, Feature, Priority, Status, Title, Assigned To.

### 5.3 Bug Trend
**Apa ini:** Analisis tren bug — apakah jumlah bug meningkat atau menurun selama periode testing.

---

## Seksi 6: Metric QATM

**Apa ini:** Metrik yang diambil dari QATM Summary tab.

| Metric | Value | Sumber (Tab QATM) |
|--------|-------|-------------------|
| Pass Rate | [N%] | Summary |
| Open Blocker | [N] | Summary / BugReport |
| Prod Bugs | [N] | Summary / BugReport |
| Coverage per Feature | [N%] | TC_Master |
| Defect Density | [N/modul] | BugReport |

---

## Seksi 7: Kesimpulan & Rekomendasi

### 7.1 Kesimpulan
**Apa ini:** Paragraf kesimpulan hasil SIT — apakah integrasi berhasil, apa temuan utama.

### 7.2 Rekomendasi GO/NO-GO
**Apa ini:** Keputusan dan rekomendasi ke fase berikutnya.

| Keputusan | Syarat | Dasar |
|-----------|--------|-------|
| GO (lanjut UAT) | Exit criteria terpenuhi | 0 open critical, pass rate ≥ 95% |
| CONDITIONAL GO | Syarat tertentu harus dipenuhi dulu | Fix medium bugs sebelum UAT |
| NO-GO | Tidak bisa lanjut | Masih ada blocker |

**Format rekomendasi yang benar:**
- ✅ `GO: exit criteria terpenuhi (0 open critical, pass rate 97%, coverage 95%)`
- ❌ `Lanjut` (tidak ada dasar keputusan)

---

## Seksi 8: Lampiran

**Apa ini:** Daftar lampiran pendukung:
- Screenshot eksekusi
- Log file
- Automation report
- QATM sheet link
- Test data

---

## Catatan Penting

1. **Pisahkan fakta dari rekomendasi:** Angka metrik adalah fakta. GO/NO-GO adalah rekomendasi. Jangan campur.
2. **Semua metrik HARUS traceable ke QATM:** Setiap angka harus bisa ditelusur ke data di QATM.
3. **Jangan mengarang angka:** Bila data tidak tersedia, tulis `[Data tidak tersedia]`.
4. **Status SIT:** PASS (semua exit criteria terpenuhi), CONDITIONAL (ada minor issue), NOT PASS (ada blocker).
