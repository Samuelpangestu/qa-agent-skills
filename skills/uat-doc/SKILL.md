---
name: uat-doc
description: Buat dokumen dan laporan UAT dari template 03_UAT_REPORT.md dengan acceptance criteria per journey, skenario UAT oleh business user, bukti eksekusi, dan sign-off stakeholder.
---

# UAT Document Generator

Buat dokumen dan laporan User Acceptance Test (UAT) yang lengkap menggunakan template 03_UAT_REPORT.md. UAT lolos hanya bila acceptance criteria terpenuhi — bukan bila "sudah dicoba".

## Kapan Dipakai

- Saat perlu membuat dokumen UAT dari requirement yang sudah ada
- Saat perlu mengisi template UAT Report dengan data proyek spesifik
- Saat perlu membuat acceptance criteria per journey/fitur
- Saat perlu membuat skenario UAT yang bisa dijalankan oleh business user
- Saat perlu membuat laporan UAT dengan bukti eksekusi dan sign-off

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

Untuk contoh UAT Report terisi, lihat [`examples/uat-doc/uat-report-contoh.md`](../../examples/uat-doc/uat-report-contoh.md).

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
