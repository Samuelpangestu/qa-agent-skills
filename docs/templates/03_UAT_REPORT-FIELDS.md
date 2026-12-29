# Template 03 — UAT Report v2: Detail Per Field/Seksi

Panduan per-field untuk template 03_UAT_REPORT v2, selaras 1:1 dengan
struktur canonical di `skills/uat-doc/SKILL.md` (v1.2.11, awaiting Samuel
revalidation) dan contoh dummy `examples/uat-contoh.md`. Heading dokumen
UAT harus persis seperti daftar di bawah, berurutan, tidak diterjemahkan
atau diganti nama (drift), dan tidak ditambah heading H2/H3 baru —
konten tambahan (traceability AC, skenario, statistik bug, rekomendasi/
syarat/dissent) ditulis sebagai blok berlabel tebal/tabel di bawah heading
yang sudah ada. Validasi mekanis: `scripts/check_uat_doc.py`.

Gunakan hanya salinan baru `Template-UAT-MASTER-v1.2.11.docx` lokal
dengan SHA-256 `e9d17adf808df377d02e0eed9dc9449db2e139778b1be604f64801bc6f1ab4b9`.
Acuan ini menggantikan ori dan v1.2.10. Verifikasi hash sebelum mengisi
dan gunakan salinan yang sama untuk `--template`. Inventaris berisi
965 slot, 235 isian wajib dan 41 entri daftar isi. Biarkan generator
mengisi blok 32. Pastikan nomor 2.1 dan 2.2 terbaca di isi dan daftar
isi. Periksa No, Prioritas, Traceability dan Referensi Kredensial.
Hanya slot konten dan pengulangan blok sesuai konteks yang boleh
berubah. Seluruh 22 bagian selain `word/document.xml` harus identik
byte demi byte, termasuk penomoran. Ukur master kosong (19 halaman),
uji tiga skenario (21 halaman) dan uji panjang secara terpisah.

Gunakan tanggal pada 22.5.0, nama tim pada 22.7.0, periode lengkap pada
19.8.0 dan pilihan VPN pada 99.9.0. Tanggal, penguji dan ID di 6.4 harus
cocok dengan log 6.5. Cocokkan tanda 160 dan 168, klaim bug Low di 177,
status persetujuan di 251, syarat 267–270 dan 272–275, serta penyebut
tingkat kelulusan pada alasan di 291 dengan bukti. Laporkan pecahan
label statis dan baris yang terpisah meski berasal dari acuan.

Untuk menghasilkan laporan jalankan
`python3 scripts/generate_uat_report.py template.docx draft.json HASIL_BARU`.
Gunakan salinan lokal dengan hash yang tercantum di skill. Isi `scope`
per fitur dan `bugs` per tiket. Periksa jejak ID pada tabel 63, jumlah sesi
pada tabel 96, Referensi Kredensial pada tabel 109 dan status pada tabel 221.
Jangan isi kata sandi. Tabel 28 memerlukan bukti keputusan hanya pada C.
Kosongkan tanda tangan dan tanggal persetujuan pada A/B. Periksa juga
klaim di 254–256, 278 dan 280. Cocokkan 41 nomor daftar isi dengan halaman
hasil. Simpan dua laporan pemeriksaan dan tinjau setiap halaman PDF.

**DOCX asli** menggunakan alur pengisian slot di `skills/uat-doc/SKILL.md`.
Buat inventaris memakai `scripts/fill_uat_slots.py`. Siapkan hash, mode,
semua nilai wajib dan seluruh skenario sesuai skema inventaris. Isi langsung
melalui XML dan pertahankan byte setiap bagian selain word/document.xml.
Ulangi blok utuh 6.4 sesuai urutan input, termasuk tabel, langkah, hasil,
bukti dan kutipan. Semua skenario tetap dalam DOCX. Rujuk 6.4 di 10.1.
Jalankan `python3 scripts/fill_uat_slots.py --prepare template.docx draft.json INPUT.json`
untuk menghitung tabel 181, 184, 187 dan angka narasi dari detail 6.4.
Hanya mode C memakai `decision` dari keputusan pemangku kepentingan.
Hitung `T = P + F + Blocked + Not Executed` dan `E = P + F` setelah
descope dengan bukti `ID · DD-MM-YYYY · pemberi persetujuan · alasan`.
Gunakan `2/3` dan `66.7%` untuk dua keberhasilan dari tiga kasus aktif.
Lihat contoh lengkap di SKILL.md. Pisahkan `template_defects` dan
`agent_findings` dari keluaran `--json`. Selisih halaman tetap dilaporkan.
Validasi dengan `--template` dan `--input`, lalu jalankan
`scripts/check_uat_render.py` dengan PDF asli, PDF hasil dan JSON input.
Periksa setiap halaman dan laporkan selisih jumlah halaman serta temuan
bawaan. Aturan perluasan lain di bawah berlaku untuk template lain.
Pada kolom sempit gunakan Referensi dan jelaskan referensi kredensial
dalam Note. Pertahankan tujuan pengujian secara lengkap.

**Sumber template:** [03_UAT_REPORT.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/03_UAT_REPORT.md) (v2.0) — registry di `docs/LINKS.md`.

**Mode dokumen (wajib dinyatakan di awal + INFORMASI DOKUMEN):**

| Mode | Isi | Hasil/Keputusan |
|------|-----|-----------------|
| A — Pra-eksekusi | Rencana UAT: scope, traceability AC, skenario, entry criteria | Tanpa hasil (Passed = 0, pass rate 6.1 N/A), tanpa keputusan final |
| B — Hasil eksekusi | Skenario tereksekusi, log, ringkasan bug, rekomendasi agent | Hasil ya; keputusan final belum dicentang |
| C — Penerimaan final | Mode B + keputusan stakeholder | Tepat satu APPROVED / CONDITIONAL / REJECTED dicentang |

**Aturan lintas seksi:**

- Pass Rate = **Passed / Total skenario in-scope** (bukan Passed/Executed;
  Blocked dan Not Executed tetap di denominator).
  `Passed + Failed + Blocked + Not Executed = Total`.
- Statistik bug rekonsiliasi: `Resolved + Open = Total Bug`, per severity
  dan total. **Reopened dihitung Open.**
- Agent hanya **merekomendasikan**; keputusan final milik **Business Owner
  + Product Manager + QA Lead**. CONDITIONAL wajib syarat + PIC + deadline.
  Dissent dicatat apa adanya; bila ada dissent, jangan klaim unanimous.
- Setiap skenario wajib `sourceQuote` verbatim dari dokumen requirement;
  setiap PASS, FAIL dan BLOCKED wajib evidence. Jangan fabrikasi requirement/UI/limit/role.
- **Tidak ada kolom Password** dan tidak ada nilai secret/PII di dokumen;
  akun uji cukup referensi vault. Kolom pengganti Password (Referensi
  Kredensial) **menempati posisi kolom Password asal**; urutan kolom
  lain tetap persis template — canonical `Role | Username | Referensi
  Kredensial | Tujuan` (Referensi sebelum Tujuan, jangan tertukar).
  Isi Tujuan ditulis **lengkap dari input, jangan disingkat** atau
  dipendekkan agar muat kolom.
- Narasi Bahasa Indonesia, istilah teknis English, tanggal DD-MM-YYYY.
- **Executed = Passed + Failed** (Blocked/Not Executed belum dieksekusi):
  klaim narasi eksekusi/total/lulus/gagal/blocked wajib sama dengan tabel
  6.1 (mis. 1 dari 12 BLOCKED → "11 dari 12 skenario dieksekusi").
  Kolom Count hanya pecahan/jumlah; persen hanya di kolom Persentase,
  jangan duplikasi di Count. Klaim panjang ID ("N karakter") wajib sama
  dengan panjang token ID aktual di dokumen.
- **INPUT-ONLY — agent hanya mengisi teks (Samuel, 23 Des 2026)**:
  agent hanya mengganti/mengisi teks pada placeholder, paragraf, dan sel
  yang sudah ada; **dilarang mengubah posisi, margin, section, page
  break, style, font family/size, bold/italic, alignment, spacing,
  indent, numbering, lebar/posisi tabel, header/footer/logo**. Baris
  tambahan hanya clone baris existing dengan format persis bila data
  melebihi baris template. Tabel/paragraf baru hanya bila template
  memang tidak punya wadah, wajib clone format terdekat persis, dan
  dicatat sebagai pengecualian di berkas sidecar `FORMAT-EXCEPTIONS.md`
  (satu bullet `- ` per blok atau `- Nx ...`), **bukan catatan meta di
  dalam laporan**. Jangan resave lewat editor yang menulis ulang format
  part (styles/numbering/theme/font/settings/header/footer/media):
  semua part itu + section properties wajib identik byte/XML dengan
  template. Identitas template (logo cover + header, branding, warna,
  copyright, END OF REPORT) utuh persis; rebranding hanya bila input
  eksplisit memerintahkan. Checker `--template` +
  `--format-exceptions` gagal bila format berubah
  (`TEMPLATE_FORMAT_CHANGED`, `TABLE_WIDTH_DRIFT`, dst).
- **Token tidak boleh pecah di tengah** — email/username (3.4, 10.6),
  referensi vault, URL, dan ID/hash register, **tanpa mengubah format
  apa pun**. Pemisah saja BUKAN break opportunity; beri zero-width space
  (U+200B) sesudah pemisah `@ . / - _ :` (segmen yang tetap tidak muat kolom existing: chunk zero-width
  space tiap 8 karakter di sel/paragraf existing). **Jangan lebarkan kolom
  mana pun** — melebarkan demi token adalah defect, tidak ada
  pengecualian; jangan perkecil font, jangan singkat isi. Kata biasa
  wrap di spasi dalam lebar kolom existing; kata tunggal yang tetap
  tidak muat adalah defect lebar warisan template untuk dilaporkan,
  bukan alasan mengubah lebar.
- Paragraf berlabel (`Kondisi 1: ...`) bold label saja, isi regular.
- Feedback/regression: jangan sintesis kategori/PIC/owner yang tidak ada
  di input — tulis `[Needs confirmation]`/kosong sesuai template, jangan
  ambil PIC dari bagian lain tanpa provenance eksplisit.
- Bila template asal berupa Google Doc/`.docx`: buat **copy fresh literal**,
  verifikasi hash awal sama dengan template asal, jangan pakai filled copy
  lama. Sebelum mengisi, buat **peta struktur** tiap bab/subbab/poin/tabel:
  tujuan bagian, field yang diisi, sumber data, dan style/font family/font
  size/bold/italic/alignment/numbering/format sel existing. Isi per poin
  sesuai tujuan bagian; teks baru wajib clone format konteksnya sehingga
  ukuran font tidak berbeda dari existing. Peta wajib mencakup tabel
  metadata cover dan field TOC di dalam SDT/content control serta
  header/footer. Blok bernomor berulang restart per blok tanpa
  mengubah definisi numbering (bila numbering template tidak restart
  sendiri, nomor langkah ditulis sebagai teks di paragraf body clone +
  catat pengecualian sidecar); **field TOC/SDT template wajib
  dipertahankan dan di-update (field/nomor halaman) sesudah mengisi —
  jangan ganti Daftar Isi jadi daftar statis/manual tanpa nomor
  halaman** (cepat basi, melanggar peta struktur); TOC hanya satu dan
  mutakhir; verifikasi render visual, bukan hanya checker. Checker:
  `TOC_FIELD_MISSING` bila template punya field TOC/SDT tetapi filled
  tidak punya field TOC (tanpa `--template`: DAFTAR ISI tanpa field
  TOC ditandai konservatif).

---

## INFORMASI DOKUMEN

| Field | Apa Ini | Format / Aturan | Contoh (dummy) |
|-------|---------|-----------------|----------------|
| Nomor Dokumen | ID dokumen | `UAT/[KodeProyek]/[Modul]/[Tahun]` | `UAT/DUMMY/LOGIN/2026` |
| Versi | Versi dokumen | Angka | `1.0` |
| Periode UAT | Rentang UAT | `DD-MM-YYYY s/d DD-MM-YYYY` | `21-12-2026 s/d 22-12-2026` |
| Tanggal Report | Tanggal laporan | `DD-MM-YYYY` | `23-12-2026` |
| Mode | A / B / C | Satu mode, konsisten dengan isi | `C` |
| Klasifikasi | Klasifikasi | `Internal` | `Internal` |

## HISTORY PERUBAHAN

| Kolom | Isi |
|-------|-----|
| Versi, Tanggal, Penulis, Perubahan | Satu baris per revisi dokumen |

## DIBUAT OLEH

| Role | Nama | Tanggal | Tanda Tangan |
|------|------|---------|--------------|
| QA Lead | Nama penyusun | DD-MM-YYYY | Tanda tangan / referensi sign-off |

## PERSETUJUAN UAT

Keputusan penerimaan oleh tiga pihak; agent tidak ikut memutuskan.

| Role | Nama | Tanggal | Keputusan |
|------|------|---------|-----------|
| Business Owner | [Nama] | | Approved / Rejected |
| Product Manager | [Nama] | | Approved / Rejected |
| QA Lead | [Nama] | | Approved / Rejected |

## DAFTAR ISI

Field TOC/SDT template dipertahankan dan di-update sesudah mengisi
(field/nomor halaman mutakhir), bukan daftar statis/manual. Daftar
seksi 1–10 sesuai heading canonical.

## DAFTAR GAMBAR

| No | Gambar | Lokasi |
|----|--------|--------|

## DAFTAR TABEL

| No | Tabel | Lokasi |
|----|-------|--------|

---

## 1. Pendahuluan

### 1.1 Tujuan Dokumen
Fungsi dokumen: mencatat rencana/hasil UAT (sesuai mode) dan memastikan
fitur memenuhi kebutuhan bisnis dalam PRD sebelum rilis Production.
Narasi Bahasa Indonesia, 2–3 kalimat spesifik — bukan sekadar "UAT Report".

### 1.2 Tujuan UAT
1. Kesesuaian fitur dengan PRD dan acceptance criteria.
2. Validasi business flow dari perspektif end-user.
3. Kelayakan rilis berdasarkan metrik dan keputusan stakeholder berwenang.

### 1.3 Partisipan UAT

| Role | Nama | Tanggung Jawab |
|------|------|----------------|
| Business Owner | | Keputusan penerimaan final |
| Product Manager | | Kesesuaian PRD |
| QA Lead | | Koordinasi UAT, rekomendasi |
| QA Engineer / End User Rep | | Eksekusi, evidence, perspektif user |

## 2. SCOPE UAT

### 2.1 Yang Termasuk (In Scope)

| No | Feature | Sub-Feature | User Role | Prioritas |
|----|---------|-------------|-----------|-----------|

### 2.2 Yang Tidak Termasuk (Out of Scope)

| Feature | Alasan |
|---------|--------|

**Traceability Acceptance Criteria**

Setiap AC spesifik, terukur, dan tertelusur. AC tanpa skenario, atau
skenario tanpa AC, adalah gap.

| AC ID | Acceptance Criteria | sourceQuote | Skenario |
|-------|---------------------|-------------|----------|
| AC-01 | Hasil terukur yang diharapkan | Kutipan verbatim requirement | UAT-01, UAT-03 |

## 3. DETAIL PELAKSANAAN

### 3.1 Periode Pelaksanaan

| Tanggal | Sesi | Durasi | Tester |
|---------|------|--------|--------|

### 3.2 Environment

| Environment | URL | Database | VPN Required |
|-------------|-----|----------|--------------|

### 3.3 Device & Browser

| Jenis | Model | Versi OS | Resolusi | Browser | Versi |
|-------|-------|----------|----------|---------|-------|

### 3.4 Test Accounts

**Tanpa kolom Password.** Nilai kredensial tidak pernah dicatat.
Referensi Kredensial menempati posisi kolom Password template
(`Role | Username | Password | Tujuan`), urutan kolom lain tetap —
Referensi sebelum Tujuan, jangan tertukar. Isi Tujuan lengkap dari
input, jangan disingkat. Username email dan referensi vault adalah
token: tidak boleh pecah di tengah (zero-width space sesudah pemisah),
jangan lebarkan kolom Username/Referensi Kredensial — lihat aturan token).

| Role | Username | Referensi Kredensial | Tujuan |
|------|----------|----------------------|--------|
| Admin | akun-uji@example.invalid | Vault: path/akun (nilai tidak dicatat) | Flow admin secara lengkap sesuai input |

**Skenario UAT**

`sourceQuote` wajib verbatim; status PASS, FAIL dan BLOCKED wajib evidence. Mode A: semua
status `Not Executed`.

| ID | AC | Skenario | Langkah | Expected Result | sourceQuote | Status | Evidence |
|----|----|----------|---------|-----------------|-------------|--------|----------|

## 4. RISIKO UAT

### 4.1 Risk Assessment

| No | Deskripsi Risiko | Probabilitas | Dampak | Mitigasi |
|----|------------------|--------------|--------|----------|

## 5. UAT Criteria

### 5.1 Entry Criteria
Terukur, dicentang jujur: SIT PASS/CONDITIONAL, Open Blocker = 0,
skenario disetujui stakeholder, environment + akun uji siap, partisipan
tersedia. Yang belum terpenuhi di mode A dicatat sebagai blocker.

### 5.2 Exit Criteria
Terukur: semua skenario in-scope tereksekusi atau Not Executed beralasan,
ambang pass rate dinyatakan dengan denominator Total in-scope, tidak ada
bug Critical/High open tanpa keputusan stakeholder, keputusan final oleh
Business Owner + Product Manager + QA Lead.

## 6. HASIL TESTING

Mode A: ringkasan nol/`—`, log kosong/Not Executed. Mode B/C: angka
terekonsiliasi dengan tabel skenario.

### 6.1 Ringkasan Keseluruhan

| Metric | Count |
|--------|-------|
| Total Scenario | Total in-scope |
| Passed | |
| Failed | |
| Blocked | |
| Not Executed | |
| Pass Rate | Passed / Total Scenario × 100% |

Bila tabel memakai kolom Persentase, Count hanya pecahan/jumlah
(mis. `10/12`) dan persen hanya di Persentase — jangan tulis
`10/12 = 83,3%` di Count.

### 6.2 Hasil per Feature

| Feature | Total | Passed | Failed | Blocked | Pass Rate |
|---------|-------|--------|--------|---------|-----------|

Pass rate per feature memakai denominator Total feature tersebut.

### 6.3 Hasil per Prioritas

| Prioritas | Total | Passed | Failed | Blocked | Not Executed | Pass Rate |
|-----------|-------|--------|--------|---------|--------------|-----------|

Pass rate per prioritas memakai denominator Total prioritas tersebut; jumlah per prioritas harus sama dengan ringkasan 6.1.

### 6.4 Detail Hasil Testing

Detail hasil per skenario (status dan evidence), selaras dengan blok Skenario UAT di bawah 3.4 dan log sesi 6.5.

| Skenario | Status | Evidence |
|----------|--------|----------|

### 6.5 Log Sesi UAT

Log **per sesi**: satu baris per sesi (tanggal/sesi/tester/skenario
ringkas). Log satu baris per skenario labelnya **Log Eksekusi
Skenario** (blok berlabel tebal), bukan Log Sesi UAT.

| Tanggal | Sesi | Tester | Skenario | Status | Evidence |
|---------|------|--------|----------|--------|----------|

## 7. Keputusan Penerimaan Bug

**Statistik Bug**

| Metric | Count |
|--------|-------|
| Total Bug | |
| Resolved | |
| Open | Termasuk Reopened |

**Distribusi per Severity**

| Severity | Ditemukan | Resolved | Open |
|----------|-----------|----------|------|
| Critical / High / Medium / Low | | | |

Jumlah Ditemukan per severity = Total Bug; Resolved + Open = Ditemukan.

**Bug Critical & High dan Bug Terbuka**

Semua bug Critical/High dan semua bug yang masih Open/Reopened.

| Bug ID | Severity | Status | Deskripsi | Dampak UAT | Resolusi |
|--------|----------|--------|-----------|------------|----------|

## 8. FEEDBACK & ISSUES

### 8.1 Feedback Stakeholder
### 8.2 Usability Issues
### 8.3 Feature Enhancement Requests

Feedback stakeholder di luar bug; beri tindak lanjut/prioritas bila ada.
Kategori feedback dan PIC tindak lanjut/regression hanya dari input:
jangan sintesis kategori/PIC yang tidak ada di sumber — tulis
`[Needs confirmation]` atau kosongkan sesuai template.

## 9. KESIMPULAN & KEPUTUSAN

Ringkasan Bahasa Indonesia: hasil vs acceptance criteria, keputusan dan
syaratnya, tindak lanjut. Angka harus sama dengan tabel seksi 6–7.

### 9.1 Keputusan Akhir

**Rekomendasi Agent**

Rekomendasi agent + metrik pendukungnya. Eksplisit: rekomendasi bukan
keputusan; keputusan milik Business Owner + Product Manager + QA Lead.

**Keputusan Final**

Mode C: tepat satu dicentang. Mode A/B: tidak ada yang dicentang.

- [ ] **APPROVED** — layak rilis; exit criteria terpenuhi.
- [ ] **CONDITIONAL** — layak rilis bersyarat; blok Syarat bila CONDITIONAL di bawah ini wajib.
- [ ] **REJECTED** — tidak layak rilis; blocker/AC tidak terpenuhi.

**Syarat bila CONDITIONAL**

| No | Syarat | PIC | Deadline |
|----|--------|-----|----------|

Wajib ≥1 baris nyata bila CONDITIONAL; deadline DD-MM-YYYY.
Baris kondisi berlabel (`Kondisi 1: ...`) bold label saja, isi regular.

**Dissent / Perbedaan Pendapat**

Catat dissent apa adanya (siapa, apa, mengapa), atau nyatakan tidak ada
dissent. Klaim unanimous dilarang bila dissent tercatat.

### 9.2 Rekomendasi Pasca UAT

Rekomendasi tindak lanjut sesudah UAT (perbaikan bug tersisa, monitoring rilis, enhancement) dengan PIC/batas waktu bila ada. Rekomendasi pasca-UAT bukan keputusan penerimaan; keputusan tetap di 9.1 oleh Business Owner + Product Manager + QA Lead.

## 10. Lampiran

### 10.1 Referensi Test Scenarios
Rujukan daftar skenario UAT (blok **Skenario UAT** di bawah 3.4) dan/atau
tautan QATM/test case management asal skenario.

### 10.2 Bug Reports
Rujukan bug report/tracker untuk bug di seksi 7 (ID, severity, status).

### 10.3 Test Evidence
Tautan screenshot/video/log per skenario (atau rujukan ke blok Skenario UAT di bawah 3.4, 6.4, dan 6.5).

### 10.4 Approval Document
Dokumen sumber + versi asal `sourceQuote` dan angka, serta lokasi bukti sign-off Business Owner, Product Manager, QA Lead.

### 10.5 Referensi PRD
PRD, Test Plan, SIT Report, QATM/defect tracking. Register ID/URL/hash
di lampiran: token tidak pecah di tengah (aturan token di atas), klaim
"N karakter" wajib sama dengan panjang token aktual, dan hash panjang
di narasi wajib chunk zero-width space / baris sendiri clone paragraf body.

### 10.6 Informasi Kontak
Kontak peran stakeholder (Business Owner, Product Manager, QA Lead) untuk
tindak lanjut. Tanpa data pribadi yang tidak perlu (nomor pribadi, email
pribadi) — cukup nama dan peran, atau kanal resmi tim. Kolom Email adalah
token: tidak boleh pecah di tengah (zero-width space sesudah pemisah),
jangan lebarkan kolom mana pun (aturan token di atas).
