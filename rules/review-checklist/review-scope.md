---
id: REVIEW-SCOPE
title: "Review Scope — Only Review Current Diff"
category: review-checklist
severity: BLOCKER
domains: api, web, performance
public: true
last_updated: 2026-12-03
source: Samuel decision 2026-12-03, MR !528 case
---

# REVIEW-SCOPE: Only Review Current Diff

## Deskripsi

AI review HANYA mereview perubahan yang ada di diff saat ini (current MR vs target branch). JANGAN pernah mereview atau men-flag code yang sudah ada di main / sudah merged sebelumnya.

## Kapan Berlaku

Setiap kali AI reviewer melakukan review MR di repo QA.

## Aturan

### 1. Review Hanya Diff Saat Ini
- **Severity:** BLOCKER (jika melanggar)
- **Aturan:** Review HANYA file dan baris yang ada di diff saat ini (current MR vs target branch).
- **Cara patuh:** 
  - Jangan flag code yang sudah ada di main sebelum MR ini dibuat
  - Jangan mereview file yang tidak berubah dalam MR ini
  - Fokus hanya pada perubahan baru yang ditambahkan/dimodifikasi dalam MR

### 2. Resolve Thread Usang Setelah Rebase
- **Severity:** BLOCKER (jika tidak resolve)
- **Aturan:** Setelah rebase/push baru, resolve/close thread inline AI-review sebelumnya yang filenya sudah tidak ada di diff saat ini.
- **Cara patuh:**
  - Setelah hitung diff saat ini, ambil daftar diskusi inline AI-review sebelumnya di MR/PR itu
  - Resolve (via API) thread yang filenya tidak ada di diff saat ini
  - Resolve thread yang barisnya sudah hilang (file masih ada tapi baris spesifik sudah tidak ada)
  - Pertahankan hanya thread yang masih relevan dengan diff saat ini

### 3. Jangan Flag Pre-existing Code
- **Severity:** BLOCKER (jika melanggar)
- **Aturan:** Code yang sudah ada di main (pre-existing) TIDAK BOLEH di-flag sebagai temuan baru.
- **Cara patuh:**
  - Jika file sudah identik dengan main setelah rebase, jangan flag apapun dari file itu
  - Jika baris tertentu sudah ada di main sebelum MR ini, jangan flag baris itu
  - Hanya flag perubahan baru yang ditambahkan/dimodifikasi dalam MR ini

## Contoh Kasus: MR !528

**Situasi:**
- Review awal (job 29811, head b636683f) menandai `track-document.spec.ts` (note 85355, WARNING "cancelled") saat diff masih 220 file
- Sesudah rebase Samuel, diff = 5 file. `track-document.spec.ts` IDENTIK dengan main (file sudah di main, pre-existing)
- Review baru (job 29828, head f832ffd3) SUDAH BENAR: hanya me-review 5 file, TIDAK menandai file itu lagi
- TAPI thread lama 85355 masih OPEN (resolvable, resolved=false)

**Masalah:**
- GitLab tidak menandai thread 85355 sebagai outdated (barisnya tidak berubah, file-nya cuma keluar dari diff)
- Thread ini membingungkan: seolah AI review menuntut perbaikan code yang sudah ada di main

**Solusi yang Benar:**
- Script review harus resolve thread 85355 secara otomatis karena file `track-document.spec.ts` sudah tidak ada di diff saat ini
- Thread yang filenya keluar dari diff = usang, harus di-resolve

## Implementasi di Script

Script review (`ai_review_gitlab.py` dan `ai_review_github.py`) harus:

1. Setelah hitung diff saat ini, ambil daftar diskusi inline AI-review sebelumnya
2. Untuk setiap thread:
   - Cek apakah file thread masih ada di diff saat ini
   - Cek apakah baris spesifik thread masih ada di diff saat ini
   - Jika tidak, resolve thread tersebut via API
3. Pertahankan hanya thread yang masih relevan dengan diff saat ini
4. Jangan rusak dedup/thread-retention yang sudah jalan

## Ground Facts

- LLM hanya menerima diff saat ini, jadi scoping LLM sudah benar
- Yang perlu diperbaiki: script review harus resolve thread usang
- Thread yang filenya keluar dari diff = usang, harus di-resolve
- Thread yang barisnya hilang = usang, harus di-resolve

## Referensi

- Samuel decision 2026-12-03
- MR !528 case (qa/inadigital-web-test-automation-playwright)
- Note 85355 (thread usang yang harus di-resolve)
