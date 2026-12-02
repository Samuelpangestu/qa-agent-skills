# Contoh Test Plan - [Nama Proyek]

**Versi Dokumen:** 1.0  
**Tanggal:** [DD-MM-YYYY]  
**Status:** Draft  

---

## 1. Informasi Proyek

### 1.1 Nama Proyek
[Nama Proyek]

### 1.2 Versi Aplikasi
[Versi Aplikasi]

### 1.3 Tim Pengujian
- **Test Manager:** [Nama Test Manager]
- **Test Engineer:** [Nama Test Engineer]
- **Business Analyst:** [Nama Business Analyst]

---

## 2. Pendahuluan

### 2.1 Tujuan Dokumen
Dokumen ini menjelaskan rencana pengujian untuk [Nama Proyek] versi [Versi Aplikasi]. Test Plan ini mencakup strategi pengujian, scope, jadwal, resource, dan kriteria penerimaan.

### 2.2 Referensi
- [Nama Dokumen Requirement] versi [versi]
- [Nama Dokumen Design] versi [versi]
- [Standar/Regulasi yang berlaku]

---

## 3. Scope Pengujian

### 3.1 Fitur yang Diuji
- [Modul/Fitur 1]: [Deskripsi singkat]
- [Modul/Fitur 2]: [Deskripsi singkat]
- [Modul/Fitur 3]: [Deskripsi singkat]

### 3.2 Fitur yang TIDAK Diuji
- [Modul/Fitur A]: [Alasan tidak diuji]
- [Modul/Fitur B]: [Alasan tidak diuji]

### 3.3 Asumsi dan Kendala
**Asumsi:**
- [Asumsi 1]
- [Asumsi 2]

**Kendala:**
- [Kendala 1]
- [Kendala 2]

---

## 4. Strategi Pengujian

### 4.1 Level Pengujian
- **Unit Testing:** Dilakukan oleh developer
- **Integration Testing:** Dilakukan oleh QA Engineer
- **System Testing:** Dilakukan oleh QA Engineer
- **User Acceptance Testing (UAT):** Dilakukan oleh business user

### 4.2 Jenis Pengujian
- **Functional Testing:** Menguji fungsionalitas sesuai requirement
- **Regression Testing:** Menguji fitur existing setelah perubahan
- [Jenis pengujian lain jika ada]

### 4.3 Teknik Pengujian
- **Black Box Testing:** Equivalence Partitioning, Boundary Value Analysis
- [Teknik lain jika ada]

### 4.4 Tools Pengujian
- **Test Management:** [Nama Tool]
- **Bug Tracking:** [Nama Tool]
- **Automation:** [Nama Tool, jika ada]

---

## 5. Lingkungan Pengujian

### 5.1 Environment
- **Server:** [Spesifikasi server]
- **Database:** [Tipe dan versi database]
- **Browser:** [Browser yang diuji]

### 5.2 Data Testing
- Data testing disiapkan oleh [tim/bagian]
- [Keterangan tentang data testing]

---

## 6. Jadwal Pengujian

| Fase | Tanggal Mulai | Tanggal Selesai | Durasi |
|------|---------------|-----------------|--------|
| Test Planning | [DD-MM-YYYY] | [DD-MM-YYYY] | [X hari] |
| Test Design | [DD-MM-YYYY] | [DD-MM-YYYY] | [X hari] |
| Test Execution | [DD-MM-YYYY] | [DD-MM-YYYY] | [X hari] |
| UAT | [DD-MM-YYYY] | [DD-MM-YYYY] | [X hari] |

---

## 7. Resource dan Tanggung Jawab

| Peran | Nama | Tanggung Jawab |
|-------|------|----------------|
| Test Manager | [Nama] | Mengelola keseluruhan proses testing |
| Test Engineer | [Nama] | Membuat dan menjalankan test case |
| Business Analyst | [Nama] | Review requirement dan UAT |

---

## 8. Kriteria Penerimaan

### 8.1 Entry Criteria
- [ ] Requirement sudah final dan approved
- [ ] Test environment sudah siap
- [ ] Test data sudah tersedia
- [ ] Test case sudah di-review dan approved

### 8.2 Exit Criteria
- [ ] 100% test case dengan priority High sudah dieksekusi
- [ ] Pass rate ≥ [X]%
- [ ] Tidak ada defect dengan severity Critical yang open
- [ ] Semua defect Major sudah ada workaround atau fix

---

## 9. Risiko dan Mitigasi

| Risiko | Dampak | Probabilitas | Mitigasi |
|--------|--------|--------------|----------|
| [Risiko 1] | [High/Medium/Low] | [High/Medium/Low] | [Rencana mitigasi] |
| [Risiko 2] | [High/Medium/Low] | [High/Medium/Low] | [Rencana mitigasi] |

---

## 10. Deliverables

- Test Plan ini
- Test Case Document
- Test Data
- Test Summary Report
- Defect Report

---

## 11. Approval

| Peran | Nama | Tanggal | Tanda Tangan |
|-------|------|---------|--------------|
| Test Manager | [Nama] | [DD-MM-YYYY] | |
| Project Manager | [Nama] | [DD-MM-YYYY] | |
| Business Owner | [Nama] | [DD-MM-YYYY] | |

---

**Catatan:** Dokumen ini adalah contoh template. Semua field yang ditandai dengan `[...]` harus diisi sesuai dengan proyek yang sebenarnya. Jangan menggunakan data fiktif.
