# Registry Link Dinamis — Template Dokumen QA

File ini adalah **sumber kebenaran tunggal** untuk semua link template dokumen QA. Tiap skill dokumen (test-plan-doc, uat-doc, test-reporting) menunjuk ke template lewat link di tabel ini.

**Bila URL template berubah, yang diubah HANYA file ini** (dan SKILL.md bila menyebut URL langsung).

## Template dari qa-document-templates

Repo sumber: [Samuelpangestu/qa-document-templates](https://github.com/Samuelpangestu/qa-document-templates) (v2.1, MIT)

| No | Nama Template | Tujuan | URL Raw GitHub | Versi |
|----|--------------|--------|----------------|-------|
| 01 | Test Plan | Dokumen perencanaan pengujian: scope, pendekatan, jadwal, risiko, entry/exit criteria | [01_TEST_PLAN.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/01_TEST_PLAN.md) | v2.0 |
| 02 | SIT Report | Laporan hasil System Integration Test: metrik eksekusi, defect, rekomendasi GO/NO-GO | [02_SIT_REPORT.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/02_SIT_REPORT.md) | v2.0 |
| 03 | UAT Report | Laporan User Acceptance Test: acceptance criteria, skenario UAT, bukti eksekusi, sign-off | [03_UAT_REPORT.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/03_UAT_REPORT.md) | v2.0 |
| 04 | Performance Test Report | Laporan hasil performance/load test | [04_PERFORMANCE_TEST_REPORT.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/04_PERFORMANCE_TEST_REPORT.md) | v2.0 |
| 05 | Test Execution Summary | Ringkasan eksekusi test: progress aktual vs rencana, coverage, defect by severity | [05_TEST_EXECUTION_SUMMARY.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/05_TEST_EXECUTION_SUMMARY.md) | v2.0 |
| 06 | Test Closure Report | Laporan penutupan pengujian (DITUNDA — bukan bagian v1) | [06_TEST_CLOSURE_REPORT.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/06_TEST_CLOSURE_REPORT.md) | v2.0 |
| 07 | Security Test Report | Laporan hasil security/VAPT test | [07_SECURITY_TEST_REPORT.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/07_SECURITY_TEST_REPORT.md) | v2.0 |
| 08 | Regression Test Report | Laporan hasil regression test | [08_REGRESSION_TEST_REPORT.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/08_REGRESSION_TEST_REPORT.md) | v2.0 |
| 09 | QATM | Standar QA Test Management: struktur test case, execution status, bug lifecycle, testing matrix, automation standard, evidence standard | [09_QATM.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/09_QATM.md) | v2.1 |

## Salinan In-Repo

Template yang disalin ke repo ini sebagai referensi yang dibaca skill. Salinan ini memudahkan agent membaca template tanpa fetch URL eksternal setiap kali.

| File In-Repo | Sumber | Keterangan |
|--------------|--------|------------|
| [`docs/templates/09_QATM.md`](./templates/09_QATM.md) | [09_QATM.md](https://raw.githubusercontent.com/Samuelpangestu/qa-document-templates/main/09_QATM.md) (v2.1) | Standar QA Test Management — 10 tab, ~96 kolom |
| [`docs/templates/QATM-COLUMNS.md`](./templates/QATM-COLUMNS.md) | Confluence page 1315733528 + 09_QATM.md | Detail per-kolom QATM: apa kolom, apa diisi, format, contoh |

> **Catatan:** URL Google Sheets QATM sudah diisi di 09_QATM.md. Bila ada info kolom yang hanya ada di NOTE sheet Google Sheets, perlu mintakan link-nya ke Samuel.

## Template yang Dipakai di v1

| Skill | Template yang Dipakai |
|-------|----------------------|
| test-plan-doc | 01_TEST_PLAN.md |
| test-reporting | 02_SIT_REPORT.md, 05_TEST_EXECUTION_SUMMARY.md |
| uat-doc | 03_UAT_REPORT.md (struktur canonical + mode A/B/C di skills/uat-doc/SKILL.md; per-field di docs/templates/03_UAT_REPORT-FIELDS.md; checker scripts/check_uat_doc.py) |

## Catatan Versi

- **v2.0** (2026): Template standar Bahasa Indonesia, istilah teknis English, keputusan PASS/FAIL dan GO/NO-GO tetap English.
- Template 06 (Test Closure Report) **DITUNDA** — bukan bagian scope v1 repo ini.
- Template 04, 07, 08 tersedia di repo sumber tapi tidak dipakai di skill v1 repo ini.
