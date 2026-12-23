# Laporan UAT — Proyek Dummy

> **DUMMY EXAMPLE v2** — seluruh nama, angka, tautan, dan evidence di dokumen ini dummy untuk ilustrasi struktur template 03_UAT_REPORT v2. Bukan hasil UAT nyata dan bukan keputusan rilis.

Mode: C

## INFORMASI DOKUMEN

| Field | Nilai |
|-------|-------|
| Nomor Dokumen | UAT/DUMMY/LOGIN/2026 |
| Versi | 1.0 |
| Periode UAT | 21-12-2026 s/d 22-12-2026 |
| Tanggal Report | 23-12-2026 |
| Mode | C |
| Klasifikasi | Internal |

## HISTORY PERUBAHAN

| Versi | Tanggal | Penulis | Perubahan |
|-------|---------|---------|-----------|
| 1.0 | 23-12-2026 | Dummy QA Lead | Laporan awal dummy |

## DIBUAT OLEH

| Role | Nama | Tanggal | Tanda Tangan |
|------|------|---------|--------------|
| QA Lead | Dummy QA Lead | 23-12-2026 | [dummy] |

## PERSETUJUAN UAT

| Role | Nama | Tanggal | Keputusan |
|------|------|---------|-----------|
| Business Owner | Dummy Business Owner | 23-12-2026 | Approved |
| Product Manager | Dummy Product Manager | 23-12-2026 | Approved |
| QA Lead | Dummy QA Lead | 23-12-2026 | Approved |

## DAFTAR ISI

1. Pendahuluan
2. SCOPE UAT
3. DETAIL PELAKSANAAN
4. RISIKO UAT
5. UAT Criteria
6. HASIL TESTING
7. Keputusan Penerimaan Bug
8. FEEDBACK & ISSUES
9. KESIMPULAN & KEPUTUSAN
10. Lampiran

## DAFTAR GAMBAR

| No | Gambar | Lokasi |
|----|--------|--------|
| 1 | Screenshot dummy login | Lampiran 10.3 |

## DAFTAR TABEL

| No | Tabel | Lokasi |
|----|-------|--------|
| 1 | Ringkasan eksekusi dummy | Seksi 6.1 |

## 1. Pendahuluan

### 1.1 Tujuan Dokumen

Dokumen ini mencatat hasil User Acceptance Testing untuk modul dummy dan memastikan fitur memenuhi kebutuhan bisnis yang tertulis dalam PRD dummy sebelum rilis ke Production.

### 1.2 Tujuan UAT

1. Memastikan kesesuaian fitur dengan PRD dummy dan acceptance criteria yang disepakati.
2. Memvalidasi business flow dari perspektif end-user dengan skenario yang realistis.
3. Menentukan kelayakan rilis berdasarkan metrik dan keputusan stakeholder yang berwenang.

### 1.3 Partisipan UAT

| Role | Nama | Tanggung Jawab |
|------|------|----------------|
| Business Owner | Dummy Business Owner | Keputusan penerimaan final |
| Product Manager | Dummy Product Manager | Kesesuaian PRD |
| QA Lead | Dummy QA Lead | Koordinasi UAT dan rekomendasi |
| QA Engineer | Dummy QA Engineer | Eksekusi dan evidence |

## 2. SCOPE UAT

### 2.1 Yang Termasuk (In Scope)

| No | Feature | Sub-Feature | User Role | Prioritas |
|----|---------|-------------|-----------|-----------|
| 1 | Login dummy | Login dengan email | Admin dummy | Critical |

### 2.2 Yang Tidak Termasuk (Out of Scope)

| Feature | Alasan |
|---------|--------|
| Performance Testing | Sudah dicakup laporan terpisah dummy |

**Traceability Acceptance Criteria**

| AC ID | Acceptance Criteria | sourceQuote | Skenario |
|-------|---------------------|-------------|----------|
| AC-01 | Pengguna valid dapat masuk dan diarahkan ke dashboard | "Pengguna dapat masuk dengan kredensial yang valid" | UAT-01, UAT-03, UAT-05, UAT-07, UAT-09 |
| AC-02 | Kredensial tidak valid menampilkan pesan kesalahan yang jelas | "Sistem menampilkan pesan kesalahan bila kredensial tidak valid" | UAT-02, UAT-04, UAT-06, UAT-08, UAT-10 |

## 3. DETAIL PELAKSANAAN

### 3.1 Periode Pelaksanaan

| Tanggal | Sesi | Durasi | Tester |
|---------|------|--------|--------|
| 21-12-2026 | Sesi 1 dummy | 2 jam | Dummy QA Engineer |

### 3.2 Environment

| Environment | URL | Database | VPN Required |
|-------------|-----|----------|--------------|
| Staging dummy | https://example.invalid | db-dummy | No |

### 3.3 Device & Browser

| Jenis | Model | Versi OS | Resolusi | Browser | Versi |
|-------|-------|----------|----------|---------|-------|
| Desktop dummy | Dummy Laptop | Dummy OS 1 | 1920x1080 | Chrome | 120 |

### 3.4 Test Accounts

| Role | Username | Referensi Kredensial | Tujuan |
|------|----------|--------|----------------------|
| Admin dummy | dummy-admin@example.invalid | Vault: dummy/uat-admin (nilai tidak dicatat) | Flow admin dummy secara lengkap sesuai input dummy |

**Skenario UAT**

| ID | AC | Skenario | Langkah | Expected Result | sourceQuote | Status | Evidence |
|----|----|----------|---------|-----------------|-------------|--------|----------|
| UAT-01 | AC-01 | Skenario dummy 1 untuk journey login | Langkah dummy 1 | Hasil yang diharapkan dummy 1 | "Pengguna dapat masuk dengan kredensial yang valid" | PASS | [evidence-dummy-1](https://example.invalid/uat-dummy/1) |
| UAT-02 | AC-02 | Skenario dummy 2 untuk journey login | Langkah dummy 2 | Hasil yang diharapkan dummy 2 | "Pengguna dapat masuk dengan kredensial yang valid" | PASS | [evidence-dummy-2](https://example.invalid/uat-dummy/2) |
| UAT-03 | AC-01 | Skenario dummy 3 untuk journey login | Langkah dummy 3 | Hasil yang diharapkan dummy 3 | "Pengguna dapat masuk dengan kredensial yang valid" | PASS | [evidence-dummy-3](https://example.invalid/uat-dummy/3) |
| UAT-04 | AC-02 | Skenario dummy 4 untuk journey login | Langkah dummy 4 | Hasil yang diharapkan dummy 4 | "Pengguna dapat masuk dengan kredensial yang valid" | PASS | [evidence-dummy-4](https://example.invalid/uat-dummy/4) |
| UAT-05 | AC-01 | Skenario dummy 5 untuk journey login | Langkah dummy 5 | Hasil yang diharapkan dummy 5 | "Pengguna dapat masuk dengan kredensial yang valid" | PASS | [evidence-dummy-5](https://example.invalid/uat-dummy/5) |
| UAT-06 | AC-02 | Skenario dummy 6 untuk journey login | Langkah dummy 6 | Hasil yang diharapkan dummy 6 | "Pengguna dapat masuk dengan kredensial yang valid" | PASS | [evidence-dummy-6](https://example.invalid/uat-dummy/6) |
| UAT-07 | AC-01 | Skenario dummy 7 untuk journey login | Langkah dummy 7 | Hasil yang diharapkan dummy 7 | "Pengguna dapat masuk dengan kredensial yang valid" | PASS | [evidence-dummy-7](https://example.invalid/uat-dummy/7) |
| UAT-08 | AC-02 | Skenario dummy 8 untuk journey login | Langkah dummy 8 | Hasil yang diharapkan dummy 8 | "Pengguna dapat masuk dengan kredensial yang valid" | PASS | [evidence-dummy-8](https://example.invalid/uat-dummy/8) |
| UAT-09 | AC-01 | Skenario dummy 9 untuk journey login | Langkah dummy 9 | Hasil yang diharapkan dummy 9 | "Pengguna dapat masuk dengan kredensial yang valid" | FAIL | [evidence-dummy-9](https://example.invalid/uat-dummy/9) |
| UAT-10 | AC-02 | Skenario dummy 10 untuk journey login | Langkah dummy 10 | Hasil yang diharapkan dummy 10 | "Pengguna dapat masuk dengan kredensial yang valid" | BLOCKED | [log-dummy-10](https://example.test/log/10) |

## 4. RISIKO UAT

### 4.1 Risk Assessment

| No | Deskripsi Risiko | Probabilitas | Dampak | Mitigasi |
|----|------------------|--------------|--------|----------|
| 1 | Environment dummy tidak stabil | Low | Medium | Siapkan environment cadangan dummy |

## 5. UAT Criteria

### 5.1 Entry Criteria

- [x] SIT Report status = PASS (dummy)
- [x] Open Blocker = 0
- [x] Skenario UAT disetujui stakeholder dummy
- [x] Environment dan akun uji siap

### 5.2 Exit Criteria

- [x] Semua skenario in-scope dieksekusi atau dicatat Not Executed dengan alasan
- [x] Pass rate dihitung Passed / Total skenario in-scope
- [x] Tidak ada bug Critical/High yang open tanpa keputusan stakeholder
- [x] Keputusan final diambil Business Owner, Product Manager, dan QA Lead

## 6. HASIL TESTING

### 6.1 Ringkasan Keseluruhan

| Metric | Count |
|--------|-------|
| Total Scenario | 10 |
| Passed | 8 |
| Failed | 1 |
| Blocked | 1 |
| Not Executed | 0 |
| Pass Rate | 80.0% |

### 6.2 Hasil per Feature

| Feature | Total | Passed | Failed | Blocked | Pass Rate |
|---------|-------|--------|--------|---------|-----------|
| Login dummy | 10 | 8 | 1 | 1 | 80.0% |

### 6.3 Hasil per Prioritas

| Prioritas | Total | Passed | Failed | Blocked | Not Executed | Pass Rate |
|-----------|-------|--------|--------|---------|--------------|-----------|
| Critical | 10 | 8 | 1 | 1 | 0 | 80.0% |

### 6.4 Detail Hasil Testing

| Skenario | Status | Evidence |
|----------|--------|----------|
| UAT-01 | PASS | [evidence-dummy-1](https://example.invalid/uat-dummy/1) |
| UAT-02 | PASS | [evidence-dummy-2](https://example.invalid/uat-dummy/2) |
| UAT-03 | PASS | [evidence-dummy-3](https://example.invalid/uat-dummy/3) |
| UAT-04 | PASS | [evidence-dummy-4](https://example.invalid/uat-dummy/4) |
| UAT-05 | PASS | [evidence-dummy-5](https://example.invalid/uat-dummy/5) |
| UAT-06 | PASS | [evidence-dummy-6](https://example.invalid/uat-dummy/6) |
| UAT-07 | PASS | [evidence-dummy-7](https://example.invalid/uat-dummy/7) |
| UAT-08 | PASS | [evidence-dummy-8](https://example.invalid/uat-dummy/8) |
| UAT-09 | FAIL | [evidence-dummy-9](https://example.invalid/uat-dummy/9) |
| UAT-10 | BLOCKED | [log-dummy-10](https://example.test/log/10) |

### 6.5 Log Sesi UAT

| Tanggal | Sesi | Tester | Skenario | Status | Evidence |
|---------|------|--------|----------|--------|----------|
| 22-12-2026 | Sesi 1 | Dummy QA Engineer | UAT-01 s.d. UAT-10 | PASS/FAIL/BLOCKED | [evidence-dummy-1](https://example.invalid/uat-dummy/1) |

**Log Eksekusi Skenario**

| Skenario | Tanggal | Tester | Status | Evidence |
|----------|---------|--------|--------|----------|
| UAT-01 | 22-12-2026 | Dummy QA Engineer | PASS | [evidence-dummy-1](https://example.invalid/uat-dummy/1) |
| UAT-02 | 22-12-2026 | Dummy QA Engineer | PASS | [evidence-dummy-2](https://example.invalid/uat-dummy/2) |
| UAT-03 | 22-12-2026 | Dummy QA Engineer | PASS | [evidence-dummy-3](https://example.invalid/uat-dummy/3) |
| UAT-04 | 22-12-2026 | Dummy QA Engineer | PASS | [evidence-dummy-4](https://example.invalid/uat-dummy/4) |
| UAT-05 | 22-12-2026 | Dummy QA Engineer | PASS | [evidence-dummy-5](https://example.invalid/uat-dummy/5) |
| UAT-06 | 22-12-2026 | Dummy QA Engineer | PASS | [evidence-dummy-6](https://example.invalid/uat-dummy/6) |
| UAT-07 | 22-12-2026 | Dummy QA Engineer | PASS | [evidence-dummy-7](https://example.invalid/uat-dummy/7) |
| UAT-08 | 22-12-2026 | Dummy QA Engineer | PASS | [evidence-dummy-8](https://example.invalid/uat-dummy/8) |
| UAT-09 | 22-12-2026 | Dummy QA Engineer | FAIL | [evidence-dummy-9](https://example.invalid/uat-dummy/9) |
| UAT-10 | 22-12-2026 | Dummy QA Engineer | BLOCKED | [log-dummy-10](https://example.test/log/10) |

## 7. Keputusan Penerimaan Bug

**Statistik Bug**

| Metric | Count |
|--------|-------|
| Total Bug | 2 |
| Resolved | 1 |
| Open | 1 |

**Distribusi per Severity**

| Severity | Ditemukan | Resolved | Open |
|----------|-----------|----------|------|
| Critical | 0 | 0 | 0 |
| High | 1 | 1 | 0 |
| Medium | 0 | 0 | 0 |
| Low | 1 | 0 | 1 |

**Bug Critical & High dan Bug Terbuka**

| Bug ID | Severity | Status | Deskripsi | Dampak UAT | Resolusi |
|--------|----------|--------|-----------|------------|----------|
| BUG-DUMMY-01 | High | Resolved | Pesan kesalahan dummy tidak tampil | Flow login dummy | Diperbaiki dan retest PASS dummy |
| BUG-DUMMY-02 | Low | Open | Label dummy kurang jelas | Kosmetik dummy | Syarat CONDITIONAL dummy |

## 8. FEEDBACK & ISSUES

### 8.1 Feedback Stakeholder

- Flow dummy mudah dipahami partisipan dummy.

### 8.2 Usability Issues

- Label dummy kurang jelas — ditindaklanjuti sebagai BUG-DUMMY-02.

### 8.3 Feature Enhancement Requests

- Perjelas label dummy pada rilis berikutnya.

## 9. KESIMPULAN & KEPUTUSAN

Berdasarkan hasil eksekusi dummy, fitur memenuhi acceptance criteria utama dengan satu syarat perbaikan bug Low sebelum rilis, sehingga keputusan yang tercatat adalah CONDITIONAL dan tindak lanjutnya jelas untuk semua pihak.

### 9.1 Keputusan Akhir

**Rekomendasi Agent**

Agent merekomendasikan CONDITIONAL berdasarkan metrik di atas. Rekomendasi ini bukan keputusan; keputusan final diambil oleh Business Owner, Product Manager, dan QA Lead.

**Keputusan Final**

- [ ] **APPROVED**
- [x] **CONDITIONAL**
- [ ] **REJECTED**

**Syarat bila CONDITIONAL**

| No | Syarat | PIC | Deadline |
|----|--------|-----|----------|
| 1 | Perbaiki BUG-DUMMY-02 sebelum rilis | Dummy QA Lead | 30-12-2026 |

**Dissent / Perbedaan Pendapat**

Tidak ada dissent yang tercatat; persetujuan unanimous dari Business Owner, Product Manager, dan QA Lead dummy.

### 9.2 Rekomendasi Pasca UAT

- Tindak lanjut dummy mengikuti syarat CONDITIONAL dan feedback di atas setelah keputusan stakeholder tercatat.

## 10. Lampiran

### 10.1 Referensi Test Scenarios

- Skenario dummy UAT-01 s/d UAT-10 tercantum pada blok Skenario UAT di bawah 3.4.

### 10.2 Bug Reports

- BUG-DUMMY-01 dan BUG-DUMMY-02 tercantum pada seksi 7 Keputusan Penerimaan Bug.

### 10.3 Test Evidence

- Evidence dummy per skenario tercantum pada blok Skenario UAT di bawah 3.4, detail 6.4, dan log sesi 6.5.

### 10.4 Approval Document

- Sumber: PRD dummy v1.0; sourceQuote dikutip verbatim dari PRD dummy.
- Sign-off dummy: Business Owner, Product Manager, QA Lead pada tabel PERSETUJUAN UAT.

### 10.5 Referensi PRD

- PRD dummy, Test Plan dummy, SIT Report dummy (tautan dummy).

### 10.6 Informasi Kontak

| Role | Nama | Kanal |
|------|------|-------|
| Business Owner | Dummy Business Owner | Kanal resmi tim dummy |
| Product Manager | Dummy Product Manager | Kanal resmi tim dummy |
| QA Lead | Dummy QA Lead | Kanal resmi tim dummy |
