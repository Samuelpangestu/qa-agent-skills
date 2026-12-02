# Catatan ISTQB — Grounding Singkat

File ini berisi ringkasan konsep ISTQB yang dipakai sebagai grounding skill di repo ini. Ini **bukan** materi kursus lengkap — hanya poin-poin yang relevan untuk skill v1.

Sumber utama: ISTQB CTAL-TM (Certified Tester Advanced Level — Test Manager) dan CTFL (Certified Tester Foundation Level).

## 1. Test Planning (CTAL-TM)

Test Plan adalah dokumen yang menjelaskan **apa yang akan diuji, bagaimana, kapan, dan oleh siapa**. Produk nyata seorang test manager bukan test plan itu sendiri, melainkan **keputusan yang bisa dipercaya** berdasarkan bukti.

### Komponen Test Plan (CTAL-TM)

1. **Tujuan pengujian** — apa yang ingin dicapai (misal: memverifikasi requirement fungsional, memastikan tidak ada defect critical)
2. **Scope** — apa yang diuji (modul, fitur, requirement) dan apa yang TIDAK diuji
3. **Pendekatan pengujian** — level (unit, integration, system, acceptance), jenis (fungsional, non-fungsional), teknik (black-box, white-box, experience-based)
4. **Jadwal dan estimasi** — kapan mulai, kapan selesai, resource yang dibutuhkan
5. **Lingkungan pengujian** — environment, data test, tools
6. **Entry dan exit criteria** — kapan test boleh dimulai dan kapan dianggap selesai
7. **Risiko dan mitigasi** — risiko yang mungkin terjadi dan rencana mitigasi (risk-based testing)
8. **Defect management** — bagaimana defect dicatat, diprioritaskan, dan ditindaklanjuti
9. **Peran dan tanggung jawab** — siapa melakukan apa

### Entry Criteria (contoh)

- Requirement sudah finalized dan approved
- Test environment sudah siap dan bisa diakses
- Test data sudah tersedia
- Test case sudah di-review dan approved

### Exit Criteria (contoh terukur)

- 100% test case critical dan high priority sudah dieksekusi
- 0 open defect dengan severity Critical
- Maksimum 3 open defect dengan severity Major (dengan workaround documented)
- Pass rate ≥ 95% untuk semua test case
- Test coverage requirement ≥ 90%

## 2. Monitoring dan Control (CTAL-TM)

Test manager memantau progres pengujian secara berkala dan membandingkan **aktual vs rencana**:

- **Progress eksekusi** — berapa test case sudah dieksekusi, pass/fail/blocked/skipped
- **Defect** — jumlah defect by severity dan status, trend defect
- **Risiko** — risiko yang sudah jadi issue dan dampaknya
- **Re-prioritisasi** — bila risiko jadi issue, test manager mere-prioritisasi pengujian

### Metrik yang Dilaporkan

- Coverage requirement (% requirement yang sudah punya test case)
- Pass rate (% test case yang pass dari total yang dieksekusi)
- Defect density (defect per modul/fitur)
- Defect by severity dan status
- Progress aktual vs rencana (timeline)

## 3. Test Reporting

Laporan test memisahkan **fakta** (angka hasil eksekusi) dari **rekomendasi** (GO/NO-GO + syarat).

### SIT Report (System Integration Test)

- Ringkasan eksekusi: total test case, pass/fail/blocked/skipped
- Defect ditemukan: by severity dan status
- Coverage requirement
- Rekomendasi GO/NO-GO untuk lanjut ke UAT

### UAT Report (User Acceptance Test)

- Acceptance criteria per journey/fitur
- Skenario UAT yang dieksekusi oleh business user
- Bukti eksekusi (screenshot, log)
- Daftar defect UAT + keputusan
- Sign-off stakeholder (QA Lead, PM, business)
- **UAT lolos hanya bila acceptance criteria terpenuhi** — bukan bila "sudah dicoba"

### Test Execution Summary

- Progress aktual vs rencana
- Coverage requirement
- Pass/fail/blocked/skipped by modul
- Defect by severity/status
- Rekomendasi GO/NO-GO berdasarkan metrik + defect

## 4. Risk-Based Testing (CTAL-TM)

Pengujian diprioritaskan berdasarkan risiko:

- **Likelihood** — seberapa mungkin risiko terjadi
- **Impact** — seberapa besar dampaknya bila terjadi
- **Prioritas test** — risiko tinggi = test lebih awal dan lebih mendalam

Catatan: Risk Matrix detail (likelihood × impact, matriks 3×3) adalah fitur Fase 2 QA Platform — tidak dibuat di v1 repo ini.

## 5. Prinsip Pengisian Dokumen

Untuk skill dokumen (test-plan-doc, uat-doc, test-reporting), agent WAJIB:

1. **Mengerti konteks dulu SEBELUM mengisi** — baca requirement/proyek (untuk Test Plan dan UAT) dan data eksekusi QATM (untuk laporan). Konteks adalah sumber isi, template hanya wadahnya.
2. **Setiap field diisi sesuai format template DAN sesuai tujuan field itu** — misal field "acceptance criteria" berisi kriteria yang bisa diverifikasi (bukan deskripsi fitur); field "bukti eksekusi" berisi bukti nyata (bukan klaim).
3. **Bila konteks tidak cukup, TANYAKAN atau tandai field sebagai `[Perlu dikonfirmasi]`** — JANGAN dikarang.

## Referensi

- ISTQB CTAL-TM Syllabus (2019)
- ISTQB CTFL Syllabus (2018)
- Materi Confluence CTAL-TM: digitalperuri, space TEST, folder "Team Knowledge & Improvement", parent "Ringkasan ISTQB CTAL-TM"
