---
name: uat-doc
description: Generate User Acceptance Test (UAT) documentation dengan struktur dan template yang sudah ditentukan.
version: 1.0.0
last_updated: 2026-12-08
status: Belum divalidasi Samuel
priority: P2
validated_by: Samuel
---

# UAT Document Generator

Buat dokumen dan laporan User Acceptance Test (UAT) yang lengkap menggunakan template 03_UAT_REPORT.md. UAT lolos hanya bila acceptance criteria terpenuhi — bukan bila "sudah dicoba".

## Kapan Dipakai

- Saat perlu membuat dokumen UAT dari requirement yang sudah ada
- Saat perlu mengisi template UAT Report dengan data proyek spesifik
- Saat perlu membuat acceptance criteria per journey/fitur
- Saat perlu membuat skenario UAT yang bisa dijalankan oleh business user
- Saat perlu membuat laporan UAT dengan bukti eksekusi dan sign-off

## Kapan TIDAK Dipakai

- Saat perlu generate skenario QATM — gunakan `qatm-content-generator`
- Saat perlu membuat Test Plan — gunakan `test-plan-doc`
- Saat perlu membuat SIT Report — gunakan `test-reporting`
- Saat perlu monitoring & control — gunakan `test-manager`
- Saat perlu review test code compliance — gunakan `ai-review-compliance`

## Input yang Dibutuhkan

- Requirement dokumen atau user stories yang akan diuji (sumber kebenaran)
- Acceptance criteria per journey/fitur (bila sudah ada)
- Daftar skenario UAT yang akan dieksekusi
- Bukti eksekusi (screenshot, log, dll)
- Daftar defect UAT + keputusan
- Stakeholder yang terlibat (QA Lead, PM, business user)

## Langkah Kerja

### 1. Pahami Konteks Bisnis

**Baca dan pahami:**
- Requirement dokumen atau user stories (sumber kebenaran)
- Acceptance criteria per journey/fitur
- Skenario UAT yang akan dieksekusi
- Bukti eksekusi yang tersedia

**Urutan membaca:**
1. Requirement dokumen terlebih dahulu (sumber kebenaran)
2. Acceptance criteria per journey/fitur
3. Skenario UAT yang akan dieksekusi
4. Bukti eksekusi yang tersedia

**Bila konteks tidak cukup:**
- Tanyakan ke user untuk requirement yang tidak jelas
- Tanyakan ke user untuk acceptance criteria yang tidak jelas
- Tandai field sebagai `[Perlu dikonfirmasi]` — jangan dikarang

### 2. Baca Template

Download dan baca template UAT Report:
- URL: https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/03_UAT_REPORT.md
- Lihat juga: docs/LINKS.md untuk registry link dinamis

### 3. Buat Acceptance Criteria

Untuk setiap journey/fitur, buat acceptance criteria yang:
- **Spesifik** — menjelaskan apa yang diharapkan
- **Terukur** — bisa diverifikasi (pass/fail)
- **Traceable** — bisa ditelusur ke requirement

Contoh acceptance criteria yang benar:
- ✅ "User bisa login dengan username dan password yang valid, dan diarahkan ke dashboard"
- ✅ "Sistem menampilkan error message 'Username atau password salah' bila login gagal"
- ✅ "User bisa menambahkan item ke keranjang dan total harga terupdate otomatis"

Contoh acceptance criteria yang salah:
- ❌ "User bisa login" (terlalu umum, tidak terukur)
- ❌ "Sistem bekerja dengan baik" (tidak spesifik, tidak terukur)

### 4. Buat Skenario UAT

Untuk setiap acceptance criteria, buat skenario UAT yang:
- **Berbasis requirement** — tiap skenario WAJIB punya `sourceQuote` verbatim dari requirement dokumen
- **Langkah jelas** — langkah-langkah yang bisa dijalankan oleh business user
- **Expected result jelas** — hasil yang diharapkan bisa diverifikasi
- **Test data jelas** — data yang diperlukan untuk menjalankan skenario

**PENTING:** Setiap skenario WAJIB punya `sourceQuote` verbatim dari requirement dokumen. Jangan fabrikasi requirement, UI elements, kredensial, endpoint, limit, account roles, business rules, atau success evidence.

### 5. Isi Template

Isi setiap section template dengan data proyek nyata:

**1. Pendahuluan**
- Tujuan UAT: memverifikasi acceptance criteria per journey/fitur
- Scope: journey/fitur yang diuji
- Referensi: requirement dokumen, user stories, acceptance criteria

**2. Acceptance Criteria**
- Daftar acceptance criteria per journey/fitur
- Setiap criteria harus spesifik, terukur, dan traceable

**3. Skenario UAT**
- Daftar skenario UAT per journey/fitur
- Setiap skenario harus punya sourceQuote verbatim dari requirement
- Setiap skenario harus punya langkah, expected result, dan test data

**4. Hasil Eksekusi**
- Daftar skenario yang dieksekusi
- Status: PASS/FAIL/BLOCKED
- Bukti eksekusi (screenshot, log)
- Defect ditemukan (jika ada)

**5. Daftar Defect UAT**
- Daftar defect ditemukan selama UAT
- Severity dan priority
- Status: open, in progress, resolved, closed
- Keputusan: apakah defect blocker atau tidak

**6. Sign-Off**
- Keputusan: UAT PASS atau FAIL
- QA Lead: nama, tanggal, tanda tangan
- PM: nama, tanggal, tanda tangan
- Business: nama, tanggal, tanda tangan

### 6. Verifikasi Dokumen

Pastikan UAT Report memuat:
- [ ] Acceptance criteria per journey/fitur yang spesifik dan terukur
- [ ] Skenario UAT dengan sourceQuote verbatim dari requirement
- [ ] Bukti eksekusi (screenshot, log)
- [ ] Daftar defect UAT + keputusan
- [ ] Sign-off stakeholder (QA Lead, PM, business)

### 7. Laporkan Hasil

Berikan laporan ringkas:
- Path dokumen UAT Report yang dibuat
- Jumlah acceptance criteria
- Jumlah skenario UAT
- Jumlah skenario PASS/FAIL/BLOCKED
- Jumlah defect ditemukan
- Keputusan: UAT PASS atau FAIL
- Blocker atau field yang perlu dikonfirmasi

## Output yang Diharapkan

- Dokumen UAT Report yang lengkap dan sesuai template 03_UAT_REPORT.md
- Acceptance criteria per journey/fitur yang spesifik dan terukur
- Skenario UAT dengan sourceQuote verbatim dari requirement
- Bukti eksekusi yang jelas
- Daftar defect UAT + keputusan
- Sign-off stakeholder

## Template yang Dipakai

Skill ini memakai template **03_UAT_REPORT.md**:

📄 [03_UAT_REPORT.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/03_UAT_REPORT.md) (v2.0)

Lihat juga [`docs/LINKS.md`](../../docs/LINKS.md) untuk registry link dinamis.

## Detail Per-Field Template 03_UAT_REPORT.md

Berikut detail setiap field/section di template 03_UAT_REPORT.md — apa field itu, apa yang diisi, format/aturan, dan contoh isi yang benar vs salah.

### Informasi Dokumen (Header)

| Field | Apa Diisi | Format | Contoh Benar |
|-------|-----------|--------|-------------|
| Nomor Dokumen | Identitas dokumen | `UAT/[KodeProyek]/[Modul]/[Tahun]` | `UAT/QA-PLATFORM/AI-REVIEW/2026` |
| Versi | Versi dokumen | `1.0`, `1.1` | `1.0` |
| Periode UAT | Rentang UAT | `DD-MM-YYYY s/d DD-MM-YYYY` | `08-12-2026 s/d 12-12-2026` |
| Tanggal Report | Tanggal laporan | `DD-MM-YYYY` | `15-12-2026` |
| Status | Status UAT | `APPROVED`, `CONDITIONAL`, `REJECTED` | `APPROVED` |

### Persetujuan UAT

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Business Owner | Nama + keputusan | `[x] Approved` atau `[x] Rejected` |
| Product Manager | Nama + keputusan | `[x] Approved` atau `[x] Rejected` |
| Stakeholder | Nama + keputusan | `[x] Approved` atau `[x] Rejected` |

### Section 1: Pendahuluan

| Field | Apa Ini | Apa Diisi | Format | Contoh Benar | Contoh Salah |
|-------|---------|-----------|--------|-------------|-------------|
| Tujuan Dokumen | Tujuan laporan UAT | Konteks: apa, di proyek apa, untuk apa | 2-3 kalimat | `Dokumen ini mencatat hasil UAT modul Login, memastikan fitur memenuhi PRD sebelum rilis Production` | `Laporan UAT` |
| Tujuan UAT | Tujuan UAT itu sendiri | 3 tujuan: kesesuaian PRD, validasi business flow, kelayakan rilis | 3 poin dengan sub-bullet | `1. Memastikan kesesuaian fitur dengan PRD - Validasi semua requirement bisnis terpenuhi` | `Test UAT` |
| Partisipan UAT | Siapa terlibat | Role, Nama, Tanggung Jawab | Tabel: Business Owner, Product Manager, End User Rep, QA Lead, QA Engineer | `Business Owner: [Nama], Final approval` | — |

### Section 2: Scope UAT

| Field | Apa Diisi | Format | Contoh Benar |
|-------|-----------|--------|-------------|
| In Scope | Fitur yang diuji UAT | Tabel: No, Feature, Sub-Feature, User Role, Prioritas | `Login, Login dengan email, Admin/User, Critical` |
| Business Flow | Alur bisnis yang divalidasi | Per flow: step 1, step 2, expected outcome | `Flow Login: 1. Buka app, 2. Masukkan kredensial, 3. Klik Login → Masuk dashboard` |
| User Roles | Role yang diuji | Checklist: Super Admin, Admin, User, Guest | `[x] Admin, [x] User` |
| Out of Scope | Yang TIDAK termasuk UAT | Fitur + alasan | `Performance Testing - sudah covered di Perf Test Report` |

### Section 3: Detail Pelaksanaan

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Periode Pelaksanaan | Tanggal mulai, selesai, total hari, jumlah sesi | Tabel |
| Environment | URL, database, VPN required | Tabel |
| Device & Browser | Hardware + software yang dipakai | Tabel: jenis, model, versi OS, resolusi; software: browser, versi |
| Test Accounts | Akun test per role | Tabel: role, username, password, tujuan |

### Section 4: Risiko UAT

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Risk Assessment | Risiko UAT | Tabel: No, Deskripsi Risiko, Probabilitas, Dampak, Mitigasi |
| Contoh Risiko | — | Kegagalan UAT (defect kritis), Environment tidak stabil, Perubahan requirement, Participant tidak available, Misalignment PRD vs Implementation |

### Section 5: Entry & Exit Criteria

| Field | Apa Ini | Apa Diisi | Format | Contoh Benar | Contoh Salah |
|-------|---------|-----------|--------|-------------|-------------|
| Entry Criteria | Kapan UAT boleh dimulai | 6 syarat: development selesai, SIT PASS, no critical blocker, test scenarios approved, environment ready, participants ready | Checklist terukur | `[x] SIT Report status = PASS, [x] Open Blocker = 0` | `Siap UAT` |
| Exit Criteria (Mandatory) | Kapan UAT APPROVED | 5 syarat: semua scenario dieksekusi, pass rate >= 95%, no critical blocker, medium/high bugs ada workaround, stakeholder approval | Checklist terukur | `[x] Pass rate >= 95%, [x] Zero critical bugs open` | `UAT selesai` |
| Exit Criteria (Conditional) | Syarat opsional | Low bugs bisa defer, max N low bugs open dengan approval | — | — |

### Section 6: Hasil Testing

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Ringkasan Keseluruhan | Total, Dieksekusi, Passed, Failed, Blocked, Pass Rate | Tabel: metric, count, persentase |
| Hasil per Feature | Per fitur: total, passed, failed, blocked, pass rate, status | Tabel |
| Hasil per Prioritas | Per priority: total, passed, failed, blocked, pass rate, status | Tabel |

### Section 7: Ringkasan Bug

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Statistik Bug | Total, Resolved, Open | Tabel |
| Distribusi per Severity | Per severity: ditemukan, resolved, open | Tabel |
| Distribusi per Feature | Per fitur: critical/high/medium/low, total, open | Tabel |
| Bug Critical & High | Detail per bug: ID, Severity, Status, Deskripsi, Dampak UAT, Resolusi | Per bug |

### Section 8: Feedback & Issues

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Feedback Positif | Apa yang berjalan baik | Bullet list |
| Issues & Concerns | Masalah yang ditemukan | Bullet list + severity + action |
| Improvement Suggestions | Saran perbaikan | Bullet list + priority |

### Section 9: Kesimpulan & Keputusan

| Field | Apa Diisi | Format | Contoh Benar | Contoh Salah |
|-------|-----------|--------|-------------|-------------|
| Status UAT | APPROVED / CONDITIONAL / REJECTED | Status + alasan berdasarkan metrik | `APPROVED: semua acceptance criteria terpenuhi, pass rate 98%, zero critical blocker` | `Done` |
| Kondisi (jika CONDITIONAL) | Syarat yang harus dipenuhi | Checklist dengan PIC + deadline | `Bug MED-003 harus difix sebelum production release (PIC: John, ETA: 20-12-2026)` | — |
| Tindak Lanjut | Next steps | Action items dengan PIC + timeline | `Deploy ke Production: 22-12-2026` | — |

### Section 10: Lampiran

| Field | Apa Diisi | Format |
|-------|-----------|--------|
| Evidence | Screenshot, video, log | Link ke drive/attachment |
| Dokumen Terkait | PRD, Test Plan, SIT Report, QATM | Link |
| Sign-off | Tanda tangan stakeholder | Scan/foto/digital sign |

Untuk contoh UAT Report terisi, lihat [`examples/uat-contoh.md`](../../examples/uat-contoh.md).

## Cara Verifikasi

1. Pastikan acceptance criteria per journey/fitur spesifik dan terukur
2. Pastikan setiap skenario UAT punya sourceQuote verbatim dari requirement
3. Pastikan bukti eksekusi jelas (screenshot, log)
4. Pastikan daftar defect UAT + keputusan jelas
5. Pastikan sign-off stakeholder lengkap (QA Lead, PM, business)
6. Pastikan tidak ada field yang dikarang (bila konteks tidak cukup, tanya user)

## Batasan

- Skill ini adalah panduan agent, bukan worker QA Platform otomatis
- Skill ini tidak menyediakan Risk Matrix detail — itu fitur Fase 2 QA Platform
- Skill ini tidak menyediakan Lesson Learned detail — itu fitur Fase 2
- Skill ini tidak menyediakan QATM dinamis — itu fitur Fase 2
- Skill ini tidak menyediakan closure report — itu DITUNDA (bukan bagian v1)
- Skill ini tidak mengotorisasi keputusan UAT PASS/FAIL — keputusan akhir ada di stakeholder
- Skill ini tidak mengotorisasi sign-off — sign-off harus dilakukan oleh stakeholder yang berwenang

## Format Laporan Akhir

```text
UAT Report: [path dokumen]
Acceptance criteria: [X criteria]
Skenario UAT: [Y skenario]
Hasil: [Z PASS, A FAIL, B BLOCKED]
Defect: [C defect ditemukan]
Keputusan: [UAT PASS | UAT FAIL]
Blocker: [jika ada]
```

## Standar yang Ditegakkan Skill Ini

### Standar UAT Berbasis Acceptance Criteria

**Standar apa:**
- UAT harus berbasis acceptance criteria per journey/fitur
- Acceptance criteria harus spesifik, terukur, dan traceable ke requirement
- Setiap skenario UAT WAJIB punya sourceQuote verbatim dari requirement dokumen
- UAT lolos hanya bila acceptance criteria terpenuhi — bukan bila "sudah dicoba"
- Jangan fabrikasi requirement, UI elements, kredensial, endpoint, limit, account roles, business rules, atau success evidence

**Sumber:**
- ISTQB CTFL Syllabus (2018) — Certified Tester Foundation Level, bab Acceptance Testing
- Skill `generate-uat` di repo `qa-automation-agent` (setiap skenario WAJIB `sourceQuote` verbatim)
- Template 03_UAT_REPORT.md di repo Samuelpangestu/qa-document-templates (v2.0)

**Langkah verifikasi:**
1. Check setiap acceptance criteria spesifik, terukur, dan traceable ke requirement
2. Check setiap skenario UAT punya sourceQuote verbatim dari requirement dokumen
3. Check tidak ada fabrikasi requirement, UI elements, kredensial, endpoint, dll
4. Check keputusan UAT PASS/FAIL didasarkan pada acceptance criteria (bukan "sudah dicoba")
5. Check sign-off stakeholder lengkap (QA Lead, PM, business)

### Standar Template qa-document-templates

**Standar apa:**
- Dokumen harus mengikuti format template 03_UAT_REPORT.md (v2.0)
- Bahasa Indonesia primary, istilah teknis English
- Keputusan PASS/FAIL dan GO/NO-GO tetap English

**Sumber:**
- Template 03_UAT_REPORT.md di repo Samuelpangestu/qa-document-templates (v2.0)

**Langkah verifikasi:**
1. Check dokumen mengikuti struktur template 03_UAT_REPORT.md
2. Check bahasa Indonesia primary, istilah teknis English
3. Check keputusan PASS/FAIL dalam English

## References

Skill ini diadaptasi dari:
- ISTQB CTFL Syllabus (2018) — Certified Tester Foundation Level, bab Acceptance Testing
- Skill `generate-uat` di repo `qa-automation-agent` (setiap skenario WAJIB `sourceQuote` verbatim, tanpa fabrikasi)
- Template 03_UAT_REPORT.md di repo Samuelpangestu/qa-document-templates (v2.0)
