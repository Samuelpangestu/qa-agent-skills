# Fase 2 Plan — Review, Test, Validasi & Fixing

**Status:** Draft v2 (revisi per koreksi Samuel 9 Des 17:26 WIB)  
**Target Start:** Setelah approval Samuel  
**Duration:** 6-8 minggu  
**Owner:** Samuel (approval & review), QA Platform Team (eksekusi)  
**Version:** 2.0.0 (dokumen plan — revisi dari v1.0.0 "Adopsi & Enforcement". Ini versi DOKUMEN, BUKAN versi repo. Repo baseline v1.)  

---

## 1. Latar Belakang

### 1.1 Baseline: v1 (Current State)

Fase 1 telah selesai dengan status **PHASE 1 CLEAR** — ini adalah **v1**:
- **Tag:** v1.0.0@7272423
- **plugin.json:** version 1.0.0
- **Consumer pin:** v1.0.0 (501/281)
- 11 skill terdaftar (10 DONE, 1 PARTIAL: qa-web-automation-peruri)
- Dokumentasi terpusat (docs/README.md, docs/VERSIONING.md)
- Confluence parent/child 1:1 dengan SKILL.md
- Jira TEST-7409 Done

### 1.2 Post-Tag Changes (Unreleased toward v1.x)

- Repo cleanup PR #15 merged ke main (commit 36d0a04) — foldering, docs map, versioning policy
- **Status:** Perubahan sudah di main, **belum dirilis** (belum ada tag baru)
- Menuju v1.x berikutnya sesuai SemVer

### 1.3 Koreksi Tema Fase 2

**Koreksi Samuel (9 Des 17:26 WIB):** Tema Fase 2 BUKAN adopsi/enforcement. Fase 2 fokus ke **REVIEW, TEST, VALIDASI, dan FIXING dari feedback**. Item lama (Peruri PARTIAL, SAST, QATM API_Master, stale MR, metrik AI review) masuk sebagai area review/test/validasi — temuan difix bila terbukti, bukan tema utama adopsi.

### 1.4 Koreksi Versioning

**Koreksi Samuel (9 Des 17:26 WIB):** 
- Baseline saat ini adalah **v1** (bukan v2)
- Fase 2 menghasilkan rilis **v1.x berikutnya** (patch/minor sesuai SemVer)
- **BUKAN v2**, kecuali ada breaking change yang disetujui Samuel
- Repo cleanup PR #15 (merged setelah tag v1.0.0) dicatat sebagai perubahan belum rilis menuju v1.x berikutnya
- **Jangan buat tag/pin tanpa approval Samuel**

---

## 2. Objective

1. **Review menyeluruh** — 11 skill, rules, prompts, templates, docs, dan Confluence 1:1
2. **Test/validasi nyata** — per skill dan per rule: positive/negative, dummy/real evidence, false positive/negative, konsistensi output dan dokumentasi
3. **Kumpulkan feedback/temuan** — triase severity/prioritas
4. **Fixing** — di skill/rules/docs lewat branch + PR
5. **Retest** — sesudah fixing, update evidence, Confluence, Jira, changelog/versioning

---

## 3. Scope — 4 Fase Kerja

### 3.1 Fase 2A: Review Menyeluruh

**Tujuan:** Audit lengkap semua artefak repo.

**Cakupan review:**

| Area | Item yang Direview | Kriteria |
|------|-------------------|----------|
| Skills (11) | Tiap SKILL.md | Input/output jelas, workflow bisa diikuti agent, rule diterapkan, batasan tidak dilanggar, contoh konsisten |
| Rules (47) | Tiap rule file | Severity tepat, contoh valid, tidak ada kontradiksi antar rule, public-safe |
| Prompts | code-generation/ + mr-review/ | Konsisten dengan rules, tidak ada instruksi bertentangan |
| Templates | docs/templates/ | Field docs lengkap, sinkron dengan template eksternal |
| Docs | docs/README.md, VERSIONING.md, LINKS.md, dll | Link valid, tidak ada informasi stale |
| Confluence (12 halaman) | Parent + 11 child | 1:1 dengan SKILL.md, versi terkini |
| plugin.json | 11 skill terdaftar | Path valid, versi sesuai, JSON valid |
| Scripts | validate-repo.sh, check-links.sh, review.py | Berfungsi, output benar |
| Examples | specs, plans, reports | Bisa dijalankan/dipakai, konsisten dengan skill |

**Output:** Daftar temuan per area, dikategorikan severity (BLOCKER/WARNING/SUGGESTION).

**Owner:** QA Platform Team  
**Durasi:** 2 minggu

---

### 3.2 Fase 2B: Test & Validasi Nyata

**Tujuan:** Validasi tiap skill dan rule dengan test positif/negatif.

**Metodologi per skill:**

| Test Type | Deskripsi | Evidence |
|-----------|-----------|----------|
| Positive test | Agent mengikuti workflow skill, output sesuai spesifikasi | Screenshot/log output |
| Negative test | Agent diberi input invalid, output error sesuai batasan | Screenshot/log error |
| Konsistensi dokumentasi | Output agent cocok dengan apa yang didokumentasi di SKILL.md | Side-by-side comparison |
| Rule detection | Untuk skill yang enforce rules: positive (violation detected) + negative (no false positive) | review.py output |

**Test per skill:**

| # | Skill | Test Focus |
|---|-------|------------|
| 1 | test-plan-doc | Generate Test Plan dari requirement sample, verifikasi 10-section compliance |
| 2 | test-manager | GO/NO-GO decision dari metrik sample, verifikasi framework ISTQB |
| 3 | test-reporting | Generate SIT Report + Execution Summary dari data QATM sample |
| 4 | uat-doc | Generate UAT Report, verifikasi sourceQuote verbatim enforcement |
| 5 | qa-web-automation | Jalankan test di demo app, verifikasi 3/3 PASS |
| 6 | qa-web-automation-peruri | Review spec structure, tagging, ENV pattern (live run jika akses tersedia) |
| 7 | ai-review-compliance | review.py self-check di file violation + file clean, verifikasi detection |
| 8 | qa-skills-testing | Validasi skill bisa menjalankan loop MR test (dry-run) |
| 9 | product-knowledge | Generate product knowledge doc, verifikasi visual wajib (Prinsip 6) |
| 10 | qatm-content-generator | Generate TC_Master dari PRD sample, verifikasi kolom QATM |
| 11 | qa-application-review | Static analysis di sample code, verifikasi 8 rules coverage |

**Test per rule (47 rules):**

| Category | Test Method |
|----------|-------------|
| CODE-QUAL-001..004 | Positive: violation spec → detected. Negative: clean code → no flag |
| AUTO-CONT-001..002 | Positive: wrong tag/env → detected. Negative: correct → no flag |
| QA-SEC-001..005 | Positive: violation pattern → detected. Negative: clean → no flag |
| QA-FE-001..005 | Positive: violation → detected. Negative: compliant → no flag |
| QA-PRD-001..004 | Positive: violation → detected. Negative: compliant → no flag |
| QA-GEN-001..002 | Positive: violation → detected. Negative: compliant → no flag |
| R1-R21 | Severity guidance validation via review.py |
| COMMIT-001 | Commit message validation |
| SCENARIO-GEN-001..002 | Scenario generation validation |
| REVIEW-SCOPE | Diff-only review validation |

**Output:** Test report per skill + per rule, dengan status PASS/FAIL/PARTIAL dan evidence.

**Owner:** QA Platform Team  
**Durasi:** 2 minggu

---

### 3.3 Fase 2C: Triase & Fixing

**Tujuan:** Kumpulkan semua temuan, triase, lalu fix via branch + PR.

**Triase temuan:**

| Severity | Kriteria | Tindak Lanjut |
|----------|----------|---------------|
| BLOCKER | Skill tidak bisa dipakai, rule salah, dokumentasi menyesatkan | Fix segera, PR terpisah |
| WARNING | Skill bisa dipakai tapi ada inkonsistensi, rule ambigu | Fix dalam batch PR |
| SUGGESTION | Perbaikan minor, clarifikasi dokumentasi | Fix jika waktu memungkinkan |

**Fixing workflow:**

```
Temuan → Triase severity → Buat branch fix → Fix di skill/rules/docs → 
Review internal → PR → Samuel approval → Merge → Retest
```

**Item lama dari Fase 1 (masuk sebagai area review/test):**

| Item | Review/Test Focus | Fix Jika |
|------|-------------------|----------|
| qa-web-automation-peruri PARTIAL | Test structure + tagging + ENV pattern | Akses INADigital tersedia → live run → fix evidence |
| SAST (QA-SEC-001..005) | Test qa-application-review patterns | False positive/negative ditemukan → fix patterns |
| QATM API_Master | Test qatm-content-generator output | Output tidak sesuai → fix generator |
| 5 stale MR | Review apakah perlu re-review | Pin naik → re-review jika temuan valid |
| Metrik AI review | Kumpulkan data before/after v1.0.0 | Metrik menunjukkan masalah → fix rules |

**Owner:** QA Platform Team (fix), Samuel (approval PR)  
**Durasi:** 2 minggu

---

### 3.4 Fase 2D: Retest & Update

**Tujuan:** Validasi semua fix, update semua artefak.

**Kegiatan:**

| Kegiatan | Deskripsi |
|----------|-----------|
| Retest | Ulangi test positif/negatif untuk semua item yang difix |
| Update evidence | Update test/SKILL-TESTING-EVIDENCE-v1.1.0.md |
| Update Confluence | Sync 1:1 SKILL.md → Confluence child pages |
| Update Jira | TEST-7409 comment dengan hasil Fase 2 |
| Update changelog | CHANGELOG.md (root) + rules/CHANGELOG.md |
| Update versioning | plugin.json version bump, per-skill version |

**Owner:** QA Platform Team  
**Durasi:** 1 minggu

---

## 4. Out of Scope

- **Tambah skill baru** — kecuali Samuel membuka scope
- **Mobile testing skill** — kecuali Samuel membuka scope
- **Fase 3 items** (risk matrix, QATM dinamis, lesson learned) — ditunda ke Fase 3

---

## 5. Milestone & Urutan Kerja

| # | Milestone | Owner | Durasi | Start | End |
|---|-----------|-------|--------|-------|-----|
| 1 | Approval dokumen ini | Samuel | - | Week 0 | Week 0 |
| 2 | Review 11 skill (2A) | QA Platform | 2 minggu | Week 1 | Week 2 |
| 3 | Review rules + prompts + templates + docs (2A) | QA Platform | 1 minggu | Week 1 | Week 2 |
| 4 | Review Confluence 1:1 (2A) | QA Platform | 1 minggu | Week 2 | Week 3 |
| 5 | Test 11 skill positif/negatif (2B) | QA Platform | 2 minggu | Week 3 | Week 5 |
| 6 | Test 47 rules positif/negatif (2B) | QA Platform | 1 minggu | Week 4 | Week 5 |
| 7 | Triase temuan (2C) | QA Platform | 1 minggu | Week 5 | Week 6 |
| 8 | Fix BLOCKER temuan (2C) | QA Platform | 1 minggu | Week 6 | Week 7 |
| 9 | Fix WARNING temuan (2C) | QA Platform | 1 minggu | Week 7 | Week 8 |
| 10 | Retest semua fix (2D) | QA Platform | 1 minggu | Week 8 | Week 9 |
| 11 | Update evidence + Confluence + Jira + changelog (2D) | QA Platform | 1 minggu | Week 9 | Week 10 |
| 12 | Samuel approval Fase 2 complete | Samuel | 1 minggu | Week 10 | Week 11 |

**Total duration:** ~8-10 minggu (bisa overlap antar fase)

---

## 6. Definition of Done (DoD) Fase 2

Fase 2 dianggap **DONE** jika:

- [ ] **Review selesai:** 11 skill + 47 rules + prompts + templates + docs + Confluence direview
- [ ] **Test selesai:** Tiap skill dan tiap rule di-test positif/negatif dengan evidence
- [ ] **Temuan terdokumentasi:** Semua temuan tercatat dengan severity, area, deskripsi
- [ ] **Fix selesai:** Semua temuan valid (BLOCKER + WARNING) sudah difix via branch + PR
- [ ] **Retest selesai:** Semua fix diretest, test report updated
- [ ] **Evidence updated:** test/SKILL-TESTING-EVIDENCE-v1.1.0.md lengkap
- [ ] **Confluence synced:** 12 halaman (parent + 11 child) 1:1 dengan SKILL.md terbaru
- [ ] **Jira updated:** TEST-7409 comment dengan hasil Fase 2
- [ ] **Changelog updated:** CHANGELOG.md + rules/CHANGELOG.md
- [ ] **Tidak ada temuan valid yang hanya dicatat tanpa tindak lanjut** — semua BLOCKED eksplisit dengan owner + alasan

### 6.1 Temuan BLOCKED

Jika temuan tidak bisa difix karena blocker eksternal:

| Temuan | Blocker | Owner | Alasan |
|--------|---------|-------|--------|
| (diisi saat triase) | (diisi saat triase) | (diisi saat triase) | (diisi saat triase) |

**Prinsip:** Tidak ada temuan valid yang hanya dicatat tanpa tindak lanjut. Jika BLOCKED, harus eksplisit owner + alasan + rencana mitigasi.

---

## 7. Versioning & Release Plan

Mengikuti [docs/VERSIONING.md](./VERSIONING.md):

### 7.1 Current Version: v1

**Baseline:** v1.0.0@7272423 (tagged, pinned by consumers 501/281)

**Post-tag changes (unreleased):**
- Repo cleanup PR #15 (merged 36d0a04) — foldering, docs map, versioning policy

### 7.2 Next Release: v1.x

**Target:** v1.x (patch or minor bump, determined by findings)

**Decision rule:**
- **v1.0.x (PATCH):** doc fixes, typo corrections, clarifications — no behavior change
- **v1.1.0 (MINOR):** new capabilities, significant fixes, rule additions — backward compatible
- **v2.0.0 (MAJOR):** breaking changes — **only with explicit Samuel approval**

**Trigger:** Fase 2 selesai (semua DoD terpenuhi)

**Konten rilis:**
- Fix dari temuan Fase 2 (skill/rules/docs)
- Repo cleanup changes (PR #15)
- Updated test evidence
- Updated Confluence
- Updated changelog

**Checklist release:**
- [ ] All 11 skills listed in plugin.json (update version jika berubah)
- [ ] plugin.json top-level version = v1.x (determined by findings)
- [ ] CHANGELOG.md updated
- [ ] scripts/validate-repo.sh passes
- [ ] scripts/check-links.sh passes
- [ ] CI workflow passes
- [ ] Confluence synced
- [ ] **Samuel approval required**

**Prinsip:**
- **Jangan buat tag/pin tanpa approval Samuel**
- Baseline adalah v1, next release tetap di v1.x series
- MAJOR bump ke v2.0.0 hanya jika ada breaking change yang disetujui Samuel

---

## 8. Deliverables

| Deliverable | Format | Lokasi |
|-------------|--------|--------|
| Review report | Markdown | docs/reports/FASE2-REVIEW-REPORT.md |
| Test report per skill | Markdown | test/FASE2-TEST-REPORT-SKILLS.md |
| Test report per rule | Markdown | test/FASE2-TEST-REPORT-RULES.md |
| Temuan list | Markdown | docs/reports/FASE2-FINDINGS.md |
| Fix PRs | GitHub PRs | Branch per fix batch |
| Updated evidence | Markdown | test/SKILL-TESTING-EVIDENCE-v1.1.0.md |
| Confluence sync | Confluence pages | 12 halaman updated |
| Jira update | Jira comment | TEST-7409 |
| Changelog | Markdown | CHANGELOG.md + rules/CHANGELOG.md |

---

## 9. Risiko

| Risiko | Probabilitas | Impact | Mitigasi |
|--------|--------------|--------|----------|
| Temuan BLOCKER banyak | Medium | High | Prioritaskan fix BLOCKER, WARNING ditunda |
| Akses INADigital untuk Peruri PARTIAL | Medium | Medium | Test structure saja jika akses tidak tersedia, BLOCKED eksplisit |
| SAST tool tidak tersedia | Medium | Medium | Test qa-application-review patterns saja, BLOCKED eksplisit |
| Samuel lambat review PR | Low | Medium | Follow up weekly, batch PR untuk efisiensi |
| Confluence sync gagal | Low | Low | Manual sync sebagai fallback |

---

## 10. Success Criteria

Fase 2 dianggap **sukses** jika:

1. **Review lengkap:** 11 skill + 47 rules + semua artefak direview
2. **Test komprehensif:** Tiap skill dan rule di-test positif/negatif
3. **Fix terbukti:** Semua temuan valid difix dan diretest PASS
4. **Evidence lengkap:** Test report + evidence updated
5. **Tidak ada temuan menggantung:** Semua BLOCKED eksplisit dengan owner + alasan

---

## 11. Next Steps

1. Samuel review dokumen ini (revisi v2.0.0)
2. Samuel approval (atau revisi lagi)
3. Kickoff Fase 2A: Review menyeluruh
4. Weekly sync untuk track progress

---

**Dibuat:** 9 Desember 2026  
**Revisi:** 9 Desember 2026 17:30 WIB (v2.0.0 — koreksi Samuel: tema REVIEW/TEST/VALIDASI/FIXING, bukan adopsi/enforcement)  
**Author:** QA Platform Team (T3 Code)  
**Status:** Draft v2 (menunggu approval Samuel)
