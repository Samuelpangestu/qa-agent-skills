# Template 03 — UAT Report: Detail Per Field/Seksi

Dokumen ini menjelaskan setiap field dan seksi di template 03_UAT_REPORT.md — apa field itu, apa yang diisi, format/aturan, dan contoh isi. Skill uat-doc menggunakan file ini sebagai referensi saat mengisi template.

**Sumber:** [03_UAT_REPORT.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/03_UAT_REPORT.md) (v2.0, 638 baris)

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
| Nomor Dokumen | ID dokumen | `UAT/[KodeProyek]/[Modul]/[Tahun]` | `UAT/QA-PLATFORM/AI-Review/2026` |
| Versi | Versi dokumen | Angka | `1.0` |
| Periode UAT | Rentang waktu UAT | `DD-MM-YYYY s/d DD-MM-YYYY` | `08-12-2026 s/d 12-12-2026` |
| Tanggal Report | Tanggal laporan | `DD-MM-YYYY` | `13-12-2026` |
| Status | Hasil UAT | `[ ] APPROVED [ ] CONDITIONAL [ ] REJECTED` | `[x] APPROVED` |
| Klasifikasi | Klasifikasi | `Internal` (tetap) | `Internal` |

## Dibuat Oleh

| Role | Nama | Tanggal | Tanda Tangan |
|------|------|---------|--------------|
| QA Lead | [Nama] | | |

## Persetujuan UAT

| Role | Nama | Tanggal | Tanda Tangan | Keputusan |
|------|------|---------|--------------|-----------|
| Business Owner | [Nama] | | | `[ ] Approved [ ] Rejected` |
| Product Manager | [Nama] | | | `[ ] Approved [ ] Rejected` |
| Stakeholder | [Nama] | | | `[ ] Approved [ ] Rejected` |

---

## Seksi 1: Pendahuluan

### 1.1 Tujuan Dokumen
**Apa ini:** Menjelaskan fungsi dokumen — mencatat hasil UAT dan memastikan fitur memenuhi kebutuhan bisnis dalam PRD sebelum rilis ke Production.

### 1.2 Tujuan UAT
**Apa ini:** Tiga tujuan utama UAT:

1. **Memastikan kesesuaian fitur dengan PRD** — validasi semua requirement bisnis terpenuhi, verifikasi acceptance criteria
2. **Memvalidasi business flow dari perspektif end-user** — testing real-world scenarios, validasi usability & UX
3. **Menentukan apakah fitur layak rilis** — final approval dari business stakeholder, Go/No-go decision

### 1.3 Partisipan UAT
**Apa ini:** Daftar partisipan UAT dengan role dan tanggung jawab.

| Role | Tanggung Jawab |
|------|----------------|
| Business Owner | Final approval, business requirement validation |
| Product Manager | Feature acceptance, PRD alignment check |
| End User Representative | Real-world scenario testing |
| QA Lead | Koordinasi UAT, facilitation |
| QA Engineer | Dukungan eksekusi test, bug tracking |

---

## Seksi 2: Scope UAT

### 2.1 Yang Termasuk (In Scope)
**Apa ini:** Tabel fitur yang AKAN diuji dalam UAT.

| No | Feature | Sub-Feature | User Role | Prioritas |
|----|---------|-------------|-----------|-----------|

### 2.2 Yang Tidak Termasuk (Out of Scope)
**Apa ini:** Fitur yang TIDAK diuji dalam UAT + alasan.

---

## Seksi 3: Detail Pelaksanaan

### 3.1 Acceptance Criteria per Journey
**Apa ini:** Acceptance criteria untuk setiap user journey. Setiap criteria HARUS:
- **Spesifik** — menjelaskan apa yang diharapkan
- **Terukur** — bisa diverifikasi (pass/fail)
- **Traceable** — bisa ditelusur ke requirement/PRD

**Format:** `[Journey] → [Acceptance Criteria 1, 2, 3...]`

### 3.2 Skenario UAT
**Apa ini:** Daftar skenario UAT per journey. **WAJIB** setiap skenario punya `sourceQuote` verbatim dari PRD.

| Field | Apa Ini | Format / Aturan |
|-------|---------|-----------------|
| Journey/Fitur | Nama journey atau fitur | Sesuai PRD |
| Skenario | Deskripsi skenario | Langkah yang bisa dijalankan business user |
| Source Quote | Kutipan verbatim dari PRD | WAJIB; teks asli dari PRD |
| Expected Result | Hasil yang diharapkan | Spesifik, terukur |
| Test Data | Data yang diperlukan | — |
| Status | Hasil eksekusi | PASS/FAIL/BLOCKED |
| Evidence | Bukti eksekusi | Screenshot, log |

---

## Seksi 4: Risiko UAT

**Apa ini:** Identifikasi risiko yang mungkin muncul selama UAT.

| Risiko | Likelihood | Impact | Mitigasi |
|--------|------------|--------|----------|

---

## Seksi 5: Entry & Exit Criteria

### Entry Criteria UAT
| Criteria | Deskripsi |
|----------|-----------|
| SIT PASS/CONDITIONAL | SIT sudah selesai dengan hasil minimal CONDITIONAL |
| Environment UAT ready | Environment UAT sudah disiapkan |
| Test data UAT ready | Data test untuk UAT tersedia |
| Stakeholder available | Business owner/stakeholder siap berpartisipasi |

### Exit Criteria UAT
| Criteria | Deskripsi |
|----------|-----------|
| Semua acceptance criteria terpenuhi | Semua AC PASS |
| Business owner approved | Final approval diberikan |
| No open critical/high defects | Semua defect critical/high sudah closed |
| Sign-off semua stakeholder | QA Lead, PM, Business signed off |

---

## Seksi 6: Hasil Testing

### 6.1 Ringkasan Eksekusi
**Apa ini:** Tabel ringkasan hasil UAT per journey.

| Journey | Total Skenario | PASS | FAIL | BLOCKED | Pass Rate |
|---------|---------------|------|------|---------|-----------|

### 6.2 Detail Hasil per Skenario
**Apa ini:** Tabel detail setiap skenario — ID, skenario, expected result, actual result, status, evidence.

---

## Seksi 7: Ringkasan Bug

### 7.1 Bug Ditemukan Selama UAT
**Apa ini:** Daftar bug yang ditemukan selama UAT dengan keputusan.

| Bug ID | Feature | Severity | Status | Keputusan (Blocker/Tidak) |
|--------|---------|----------|--------|---------------------------|

### 7.2 Bug yang Belum Selesai
**Apa ini:** Bug yang masih open setelah UAT selesai + rencana tindak lanjut.

---

## Seksi 8: Feedback & Issues

**Apa ini:** Feedback dari business user/stakeholder selama UAT — bukan bug, tapi masukan untuk improvement.

| No | Feedback | Dari | Kategori | Tindak Lanjut |
|----|----------|------|----------|---------------|

---

## Seksi 9: Kesimpulan & Keputusan

### 9.1 Kesimpulan
**Apa ini:** Ringkasan hasil UAT — apakah fitur memenuhi kebutuhan bisnis.

### 9.2 Keputusan Final
**Apa ini:** Keputusan final UAT — APPROVED, CONDITIONAL, atau REJECTED.

| Keputusan | Arti | Syarat |
|-----------|------|--------|
| APPROVED | Fitur layak rilis ke Production | Semua AC terpenuhi, stakeholder approved |
| CONDITIONAL | Layak rilis dengan syarat | Ada minor issue yang harus diselesaikan |
| REJECTED | Tidak layak rilis | Ada major blocker atau AC tidak terpenuhi |

---

## Seksi 10: Lampiran

**Apa ini:** Daftar lampiran:
- Screenshot eksekusi UAT
- Bukti sign-off stakeholder
- PRD/referensi
- Link QATM/defect tracking

---

## Catatan Penting

1. **Source Quote WAJIB:** Setiap skenario UAT HARUS punya `sourceQuote` verbatim dari PRD. Jangan fabrikasi requirement, UI elements, kredensial, endpoint, limit, account roles, business rules, atau success evidence.
2. **UAT lolos hanya bila acceptance criteria terpenuhi** — bukan bila "sudah dicoba".
3. **Sign-off HARUS dari stakeholder yang berwenang** — agent tidak bisa sign-off.
4. **Acceptance criteria HARUS spesifik dan terukur** — "User bisa login" terlalu umum.
5. **Bahasa:** Indonesia primary, istilah teknis English.
