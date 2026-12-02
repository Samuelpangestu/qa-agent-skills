---
name: test-plan-doc
description: Buat dokumen Test Plan lengkap dari template 01_TEST_PLAN.md dengan data proyek, traceability requirement, dan entry/exit criteria yang terukur.
---

# Test Plan Document Generator

Buat dokumen Test Plan yang lengkap dan sesuai standar ISTQB CTAL-TM menggunakan template 01_TEST_PLAN.md. Skill ini mengisi template dengan data proyek nyata, bukan sekadar menyalin format.

## Kapan Dipakai

- Saat perlu membuat Test Plan baru dari requirement yang sudah ada
- Saat perlu mengisi template Test Plan dengan data proyek spesifik
- Saat perlu memastikan Test Plan memuat semua komponen yang diperlukan
- Saat perlu memverifikasi Test Plan sudah sesuai standar ISTQB CTAL-TM

## Input yang Dibutuhkan

- Requirement dokumen atau user stories yang akan diuji
- Scope pengujian: modul, fitur, requirement yang akan diuji (dan yang TIDAK diuji)
- Jadwal dan timeline pengujian
- Resource yang tersedia (QA, environment, tools)
- Risiko yang diketahui dan mitigasi
- Entry dan exit criteria yang terukur
- Stakeholder yang terlibat (QA Lead, PM, developer, business user)

## Langkah Kerja

### 1. Pahami Konteks Proyek

**Baca dan pahami:**
- Requirement dokumen atau user stories
- Scope pengujian yang diminta
- Jadwal dan timeline
- Resource yang tersedia
- Risiko yang diketahui

**Urutan membaca:**
1. Requirement dokumen terlebih dahulu
2. Scope pengujian
3. Jadwal dan timeline
4. Resource yang tersedia
5. Risiko yang diketahui

**Bila konteks tidak cukup:**
- Tanyakan ke user untuk requirement yang tidak jelas
- Tanyakan ke user untuk scope yang tidak jelas
- Tandai field sebagai `[Perlu dikonfirmasi]` — jangan dikarang

### 2. Baca Template

Download dan baca template Test Plan:
- URL: https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/01_TEST_PLAN.md
- Lihat juga: docs/LINKS.md untuk registry link dinamis

### 3. Isi Template

Isi setiap section template dengan data proyek nyata:

**1. Pendahuluan**
- Tujuan pengujian: apa yang ingin dicapai (misal: memverifikasi requirement fungsional, memastikan tidak ada defect critical)
- Scope: apa yang diuji dan apa yang TIDAK diuji (dengan alasan)
- Referensi: requirement dokumen, user stories, acceptance criteria

**2. Pendekatan Pengujian**
- Level: unit, integration, system, acceptance
- Jenis: fungsional, non-fungsional, regression
- Teknik: black-box, white-box, experience-based
- Traceability: requirement → modul → skenario (pastikan setiap requirement punya test case)

**3. Jadwal dan Estimasi**
- Kapan mulai, kapan selesai
- Resource yang dibutuhkan (jumlah QA, effort per modul)
- Milestone dan deliverables

**4. Lingkungan Pengujian**
- Environment: development, staging, production
- Data test: sumber, volume, karakteristik
- Tools: test management, automation, defect tracking

**5. Entry dan Exit Criteria**
- Entry criteria: kapan test boleh dimulai (harus terukur)
  - Contoh: "Requirement finalized, environment staging ready, test data available"
- Exit criteria: kapan test dianggap selesai (harus terukur)
  - Contoh: "0 open critical, maks 3 open major, pass rate ≥ 95%, coverage ≥ 90%"

**6. Risiko dan Mitigasi**
- Identifikasi risiko (likelihood × impact)
- Prioritaskan risiko tinggi
- Rencana mitigasi untuk setiap risiko
- Risk-based testing: risiko tinggi = test lebih awal dan lebih mendalam

**7. Defect Management**
- Bagaimana defect dicatat (template, field wajib)
- Bagaimana defect diprioritaskan (severity, priority)
- Bagaimana defect ditindaklanjuti (assign, fix, verify, close)
- SLA untuk setiap severity

**8. Peran dan Tanggung Jawab**
- Siapa melakukan apa (QA Lead, QA Engineer, PM, developer, business user)

### 4. Verifikasi Dokumen

Pastikan Test Plan memuat:
- [ ] Tujuan pengujian yang jelas
- [ ] Scope yang jelas (apa yang diuji dan TIDAK diuji)
- [ ] Traceability requirement → modul → skenario
- [ ] Entry dan exit criteria yang terukur
- [ ] Risiko dan mitigasi
- [ ] Defect management process
- [ ] Peran dan tanggung jawab

### 5. Laporkan Hasil

Berikan laporan ringkas:
- Path dokumen Test Plan yang dibuat
- Jumlah requirement yang di-cover
- Jumlah test case yang direncanakan
- Entry dan exit criteria yang ditetapkan
- Risiko tinggi yang diidentifikasi
- Blocker atau field yang perlu dikonfirmasi

## Output yang Diharapkan

- Dokumen Test Plan yang lengkap dan sesuai template 01_TEST_PLAN.md
- Test Plan memuat semua komponen ISTQB CTAL-TM
- Entry dan exit criteria terukur (bukan sekadar "siap test")
- Traceability requirement → modul → skenario jelas
- Risiko dan mitigasi teridentifikasi
- Dokumen siap di-review oleh stakeholder

## Template yang Dipakai

Skill ini memakai template **01_TEST_PLAN.md**:

📄 [01_TEST_PLAN.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/01_TEST_PLAN.md) (v2.0)

Lihat juga [`docs/LINKS.md`](../../docs/LINKS.md) untuk registry link dinamis.

Untuk contoh Test Plan terisi, lihat [`examples/test-plan-doc/test-plan-contoh.md`](../../examples/test-plan-doc/test-plan-contoh.md).

## Cara Verifikasi

1. Pastikan Test Plan memuat semua komponen: tujuan, scope, pendekatan, jadwal, lingkungan, entry/exit criteria, risiko, defect management, peran
2. Pastikan entry dan exit criteria terukur (misal: "0 open Critical", "pass rate ≥ 95%")
3. Pastikan traceability requirement → modul → skenario jelas
4. Pastikan risiko dan mitigasi teridentifikasi
5. Pastikan tidak ada field yang dikarang (bila konteks tidak cukup, tanya user)

## Batasan

- Skill ini adalah panduan agent, bukan worker QA Platform otomatis
- Skill ini tidak menyediakan Risk Matrix detail (likelihood × impact, matriks 3×3) — itu fitur Fase 2 QA Platform
- Skill ini tidak menyediakan Lesson Learned detail — itu fitur Fase 2
- Skill ini tidak menyediakan QATM dinamis — itu fitur Fase 2
- Skill ini tidak menyediakan closure report — itu DITUNDA (bukan bagian v1)
- Skill ini tidak mengotorisasi keputusan GO/NO-GO — keputusan akhir ada di stakeholder

## Format Laporan Akhir

```text
Test Plan: [path dokumen]
Requirement covered: [X requirement]
Test case planned: [Y test case]
Entry criteria: [terukur, spesifik]
Exit criteria: [terukur, spesifik]
Risiko tinggi: [Z risiko teridentifikasi]
Blocker: [jika ada]
```

## Standar yang Ditegakkan Skill Ini

### Standar ISTQB CTAL-TM (Test Manager)

**Standar apa:**
- Test Plan harus memuat semua komponen ISTQB CTAL-TM: tujuan, scope, pendekatan, jadwal, lingkungan, entry/exit criteria, risiko, defect management, peran
- Entry dan exit criteria harus terukur (bukan sekadar "siap test" atau "test selesai")
- Traceability requirement → modul → skenario harus jelas
- Risiko harus diidentifikasi dan dim mitigasi (risk-based testing)

**Sumber:**
- ISTQB CTAL-TM Syllabus (2019) — Certified Tester Advanced Level: Test Manager
- ISTQB CTFL Syllabus (2018) — Certified Tester Foundation Level
- Materi Confluence CTAL-TM: digitalperuri, space TEST, folder "Team Knowledge & Improvement", parent "Ringkasan ISTQB CTAL-TM" (5.214 baris)

**Langkah verifikasi:**
1. Check dokumen Test Plan memuat semua komponen ISTQB CTAL-TM (tujuan, scope, pendekatan, jadwal, lingkungan, entry/exit criteria, risiko, defect management, peran)
2. Check entry dan exit criteria terukur (misal: "0 open Critical", "pass rate ≥ 95%", "coverage ≥ 90%")
3. Check traceability requirement → modul → skenario jelas (setiap requirement punya test case)
4. Check risiko dan mitigasi teridentifikasi
5. Check tidak ada field yang dikarang (bila konteks tidak cukup, tanya user)

### Standar Template qa-document-templates

**Standar apa:**
- Dokumen harus mengikuti format template 01_TEST_PLAN.md (v2.0)
- Bahasa Indonesia primary, istilah teknis English
- Keputusan PASS/FAIL dan GO/NO-GO tetap English

**Sumber:**
- Template 01_TEST_PLAN.md di repo Samuelpangestu/qa-document-templates (v2.0)

**Langkah verifikasi:**
1. Check dokumen mengikuti struktur template 01_TEST_PLAN.md
2. Check bahasa Indonesia primary, istilah teknis English
3. Check keputusan PASS/FAIL dan GO/NO-GO dalam English

## References

Skill ini diadaptasi dari:
- ISTQB CTAL-TM Syllabus (2019) — Certified Tester Advanced Level: Test Manager
- ISTQB CTFL Syllabus (2018) — Certified Tester Foundation Level
- Materi Confluence CTAL-TM: digitalperuri, space TEST, folder "Team Knowledge & Improvement", parent "Ringkasan ISTQB CTAL-TM" (5.214 baris)
- [fugazi/test-automation-skills-agents](https://github.com/fugazi/test-automation-skills-agents) (MIT) — qa-manual-istqb skill
- [github/awesome-copilot](https://github.com/github/awesome-copilot) — breakdown-breakdown-test skill (9.269 install)
- Template 01_TEST_PLAN.md di repo Samuelpangestu/qa-document-templates (v2.0)
