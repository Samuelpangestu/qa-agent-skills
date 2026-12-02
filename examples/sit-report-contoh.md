# Contoh SIT Report - [Nama Proyek]

**Versi Dokumen:** 1.0  
**Tanggal:** [DD-MM-YYYY]  
**Status:** Draft  

---

## 1. Informasi Umum

### 1.1 Nama Proyek
[Nama Proyek]

### 1.2 Versi Aplikasi
[Versi Aplikasi]

### 1.3 Periode SIT
- **Tanggal Mulai:** [DD-MM-YYYY]
- **Tanggal Selesai:** [DD-MM-YYYY]

### 1.4 Tim SIT
- **Test Manager:** [Nama Test Manager]
- **Test Engineer:** [Nama Test Engineer]

---

## 2. Ringkasan Eksekutif

### 2.1 Tujuan SIT
System Integration Testing (SIT) dilakukan untuk memverifikasi bahwa [Nama Proyek] versi [Versi Aplikasi] sudah terintegrasi dengan baik antar modul dan siap untuk UAT.

### 2.2 Scope SIT
- [Modul/Fitur 1]
- [Modul/Fitur 2]
- [Modul/Fitur 3]

### 2.3 Kesimpulan SIT
**Status:** [READY FOR UAT / NOT READY FOR UAT]

[Ringkasan singkat hasil SIT, maksimal 3-4 kalimat]

---

## 3. Metrik Eksekusi

### 3.1 Test Case Summary

| Kategori | Jumlah |
|----------|--------|
| Total Test Case | [X] |
| Test Case Dieksekusi | [Y] |
| PASS | [Z] |
| FAIL | [W] |
| BLOCKED | [V] |
| SKIPPED | [U] |
| **Pass Rate** | **[X%]** |

### 3.2 Coverage Requirement

| Kategori | Jumlah |
|----------|--------|
| Total Requirement | [X] |
| Requirement yang Diuji | [Y] |
| **Coverage** | **[X%]** |

---

## 4. Defect Summary

### 4.1 Defect by Severity

| Severity | Open | In Progress | Resolved | Closed | Rejected | Total |
|----------|------|-------------|----------|--------|----------|-------|
| Critical | [X] | [Y] | [Z] | [W] | [V] | [Total] |
| Major | [X] | [Y] | [Z] | [W] | [V] | [Total] |
| Minor | [X] | [Y] | [Z] | [W] | [V] | [Total] |
| Cosmetic | [X] | [Y] | [Z] | [W] | [V] | [Total] |
| **Total** | **[X]** | **[Y]** | **[Z]** | **[W]** | **[V]** | **[Total]** |

### 4.2 Defect by Modul

| Modul | Critical | Major | Minor | Cosmetic | Total |
|-------|----------|-------|-------|----------|-------|
| [Modul 1] | [X] | [Y] | [Z] | [W] | [Total] |
| [Modul 2] | [X] | [Y] | [Z] | [W] | [Total] |
| [Modul 3] | [X] | [Y] | [Z] | [W] | [Total] |

### 4.3 Defect Density

| Modul | Jumlah Test Case | Jumlah Defect | Defect Density |
|-------|------------------|---------------|----------------|
| [Modul 1] | [X] | [Y] | [Y/X] |
| [Modul 2] | [X] | [Y] | [Y/X] |
| [Modul 3] | [X] | [Y] | [Y/X] |

---

## 5. Progress Aktual vs Rencana

### 5.1 Timeline

| Fase | Rencana | Aktual | Deviasi |
|------|---------|--------|---------|
| Mulai SIT | [DD-MM-YYYY] | [DD-MM-YYYY] | [X hari] |
| Selesai SIT | [DD-MM-YYYY] | [DD-MM-YYYY] | [X hari] |

### 5.2 Progress Test Execution

| Tanggal | Rencana Kumulatif | Aktual Kumulatif | Deviasi |
|---------|-------------------|------------------|---------|
| [DD-MM-YYYY] | [X%] | [Y%] | [Z%] |
| [DD-MM-YYYY] | [X%] | [Y%] | [Z%] |
| [DD-MM-YYYY] | [X%] | [Y%] | [Z%] |

---

## 6. Hasil Pengujian per Modul

### 6.1 [Modul/Fitur 1]

**Ringkasan:**
- Total Test Case: [X]
- PASS: [Y]
- FAIL: [Z]
- Pass Rate: [X%]

**Defect Ditemukan:**
- Critical: [X]
- Major: [Y]
- Minor: [Z]

**Kesimpulan:** [Modul 1 siap / belum siap untuk UAT]

---

### 6.2 [Modul/Fitur 2]

**Ringkasan:**
- Total Test Case: [X]
- PASS: [Y]
- FAIL: [Z]
- Pass Rate: [X%]

**Defect Ditemukan:**
- Critical: [X]
- Major: [Y]
- Minor: [Z]

**Kesimpulan:** [Modul 2 siap / belum siap untuk UAT]

---

### 6.3 [Modul/Fitur 3]

**Ringkasan:**
- Total Test Case: [X]
- PASS: [Y]
- FAIL: [Z]
- Pass Rate: [X%]

**Defect Ditemukan:**
- Critical: [X]
- Major: [Y]
- Minor: [Z]

**Kesimpulan:** [Modul 3 siap / belum siap untuk UAT]

---

## 7. Rekomendasi GO/NO-GO

### 7.1 Keputusan
**Keputusan:** [GO (Ready for UAT) / NO-GO (Not Ready for UAT)]

### 7.2 Dasar Keputusan

**Fakta (Data):**
- Pass rate: [X%] (target: [Y%])
- Coverage requirement: [X%] (target: [Y%])
- Open defect critical: [X] (target: 0)
- Open defect major: [X] (target: ≤ [Y])

**Analisis:**
- [Analisis 1 berdasarkan data]
- [Analisis 2 berdasarkan data]

### 7.3 Syarat (jika NO-GO)
- [Syarat 1 yang harus dipenuhi sebelum UAT]
- [Syarat 2 yang harus dipenuhi sebelum UAT]

### 7.4 Catatan Tambahan
- [Catatan 1]
- [Catatan 2]

---

## 8. Risiko dan Issue

### 8.1 Risiko yang Terealisasi

| Risiko | Dampak | Status | Mitigasi |
|--------|--------|--------|----------|
| [Risiko 1] | [High/Medium/Low] | [Resolved/Open] | [Rencana mitigasi] |

### 8.2 Issue Terbuka

| Issue | Dampak | Owner | Target Selesai |
|-------|--------|-------|----------------|
| [Issue 1] | [High/Medium/Low] | [Nama] | [DD-MM-YYYY] |

---

## 9. Lampiran

- Lampiran A: Detail test case
- Lampiran B: Defect report lengkap
- Lampiran C: Screenshot bukti eksekusi

---

**Catatan:** Dokumen ini adalah contoh template. Semua field yang ditandai dengan `[...]` harus diisi sesuai dengan proyek yang sebenarnya. Jangan menggunakan data fiktif.
