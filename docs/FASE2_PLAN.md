# Fase 2 Plan — Adopsi & Enforcement

**Status:** Draft (menunggu approval Samuel)  
**Target Start:** Setelah PR #15 merged ke main  
**Duration:** 8-10 minggu  
**Owner:** Samuel (approval & koordinasi), QA Platform Team (eksekusi)  
**Version:** 1.0.0 (draft)  

---

## 1. Latar Belakang

Fase 1 telah selesai dengan status **PHASE 1 CLEAR**:
- ✅ 11 skill terdaftar (10 DONE, 1 PARTIAL: qa-web-automation-peruri)
- ✅ Tag v1.0.0@7272423, consumer pin 501/281 executed
- ✅ Repo cleanup PR #15 merged ke main (commit 36d0a04)
- ✅ Dokumentasi terpusat (docs/README.md, docs/VERSIONING.md)
- ✅ Confluence parent/child 1:1 dengan SKILL.md
- ✅ Jira TEST-7409 Done

**Blocker yang tersisa dari Fase 1:**
- qa-web-automation-peruri PARTIAL (butuh akses repo internal + package + test data + staging)
- SAST tool belum terinstall (QA-SEC-001..005 enforcement)
- 5 stale MR belum di-re-review setelah pin naik ke v1.0.0
- API_Master sheet belum diputuskan (Google Sheets vs publish generator)

**Fase 2 fokus pada adopsi nyata dan enforcement**, bukan menambah skill baru.

---

## 2. Objective

1. **Pilot pemakaian nyata** — minimal 2 tim QA menggunakan skill dalam workflow harian, dengan metrik A/B AI review (before/after pin v1.0.0)
2. **Tutup Peruri PARTIAL** — qa-web-automation-peruri live run di repo INADigital dengan akses penuh (repo + package + test data + staging)
3. **SAST pilot** — install SAST tool di 1 repo consumer, integrasikan qa-application-review ke CI, perbaiki false positive/negative
4. **QATM operasional** — keputusan final API_Master (Google Sheets vs publish generator), uji publish generator jika dipilih
5. **Mekanisme re-review** — prosedur otomatis/manual untuk re-review stale MR saat pin naik

---

## 3. Scope Prioritas

### 3.1 Pilot Pemakaian Nyata + Metrik A/B AI Review

**Tujuan:** Validasi bahwa skill v1.0.0 benar-benar meningkatkan kualitas MR review.

**Kegiatan:**
- Pilih 2 tim QA (1 web, 1 API) untuk pilot 4 minggu
- Kumpulkan baseline: MR review sebelum pin v1.0.0 (jumlah BLOCKER/WARNING/SUGGESTION, false positive rate)
- Kumpulkan data pilot: MR review setelah pin v1.0.0
- Hitung metrik A/B:
  - Reduction rate BLOCKER/WARNING
  - False positive rate (before vs after)
  - Time-to-merge (before vs after)
  - Developer satisfaction survey (opsional)

**Owner:** Samuel (koordinasi tim), QA Platform Team (kumpulkan data)  
**Durasi:** 4 minggu pilot + 1 minggu analisis  
**Dependensi:** Tim QA bersedia pilot, akses MR history

**Risiko:**
- Tim QA tidak punya waktu untuk pilot → mitigasi: pilih tim yang sudah familiar dengan skill
- Data MR history tidak lengkap → mitigasi: gunakan data 3 bulan terakhir saja

---

### 3.2 Tutup Peruri PARTIAL

**Tujuan:** qa-web-automation-peruri bisa live run di repo INADigital.

**Kegiatan:**
- Koordinasi dengan INADigital DevOps untuk akses:
  - Repo: `inadigital-web-test-automation-playwright`
  - Package: `@peruri-qa/web-test-core`
  - Test data: API_Master sheet asli (atau mock data yang representatif)
  - Staging: akses environment staging
- Jalankan live test: `speed doctor` + `speed check` + `speed run`
- Update SKILL.md dengan hasil live run (evidence: screenshot, log, pass/fail)
- Update Confluence child page 1315143769

**Owner:** Samuel (koordinasi INADigital), QA Platform Team (eksekusi live run)  
**Durasi:** 2 minggu  
**Dependensi:** INADigital DevOps memberikan akses

**Risiko:**
- INADigital DevOps lambat memberikan akses → mitigasi: eskalasi ke Samuel setelah 1 minggu
- Test data tidak representatif → mitigasi: gunakan mock data yang disetujui Samuel

---

### 3.3 SAST Pilot + Integrasi CI

**Tujuan:** Enforce QA-SEC-001..005 via SAST tool, integrasikan qa-application-review ke CI.

**Kegiatan:**
- Pilih 1 repo consumer (rekomendasi: repo web yang sudah ada MR history)
- Install SAST tool (SonarQube/Snyk/OWASP ZAP — keputusan Samuel)
- Konfigurasi SAST untuk scan QA-SEC-001..005 rules
- Integrasi qa-application-review ke CI pipeline (sebagai gate: BLOCKER = fail CI)
- Jalankan SAST di repo pilot, kumpulkan hasil:
  - True positive rate
  - False positive rate
  - False negative rate (bandingkan dengan manual review)
- Perbaiki false positive/negative berdasarkan hasil
- Update qa-application-review SKILL.md dengan hasil pilot
- Update Confluence child page 1316683881

**Owner:** Samuel (pilih SAST tool), QA Platform Team (integrasi CI), DevOps (install SAST)  
**Durasi:** 3 minggu  
**Dependensi:** SAST tool approved, DevOps support

**Risiko:**
- SAST tool terlalu banyak false positive → mitigasi: tuning rule, whitelist false positive
- CI pipeline lambat → mitigasi: jalankan SAST async, bukan blocking
- DevOps tidak support → mitigasi: eskalasi ke Samuel

---

### 3.4 QATM Operasional

**Tujuan:** Keputusan final API_Master dan uji publish generator.

**Kegiatan:**
- Samuel memutuskan: API_Master tetap di Google Sheets atau publish ke generator?
- Jika Google Sheets:
  - Dokumentasikan prosedur update API_Master
  - Train tim QA cara update
- Jika publish generator:
  - Develop generator (qatm-content-generator skill sudah ada)
  - Uji publish: generate API_Master dari PRD sample
  - Validasi output dengan Samuel
  - Dokumentasikan prosedur publish

**Owner:** Samuel (keputusan), QA Platform Team (eksekusi)  
**Durasi:** 1 minggu  
**Dependensi:** Keputusan Samuel

**Risiko:**
- Samuel belum memutuskan → mitigasi: follow up di weekly sync
- Generator belum siap → mitigasi: gunakan Google Sheets sebagai fallback

---

### 3.5 Mekanisme Re-Review Stale MR

**Tujuan:** Saat pin naik (v1.0.0 → v1.1.0 dst), MR yang sudah di-review dengan versi lama perlu di-re-review.

**Kegiatan:**
- Definisikan prosedur:
  - Otomatis: CI detect pin change, trigger re-review MR open
  - Manual: QA Lead notify developer untuk re-open MR
- Implementasi (jika otomatis):
  - Script untuk detect MR open dengan pin lama
  - Trigger AI review ulang dengan pin baru
  - Notify developer via Slack/email
- Dokumentasikan prosedur di docs/STALE-MR-REVIEW.md
- Uji prosedur dengan 1 MR sample

**Owner:** QA Platform Team (implementasi), Samuel (approval prosedur)  
**Durasi:** 1 minggu  
**Dependensi:** Tidak ada

**Risiko:**
- Prosedur terlalu kompleks → mitigasi: mulai dengan manual, automate nanti
- Developer resist re-review → mitigasi: komunikasikan benefit (catch issue lebih awal)

---

## 4. Out of Scope

- **Tambah skill baru** — kecuali Samuel membuka scope
- **Mobile testing skill** — kecuali Samuel membuka scope
- **Fase 3 items** (risk matrix, QATM dinamis, lesson learned) — ditunda ke Fase 3

---

## 5. Milestone & Urutan Kerja

| # | Milestone | Owner | Durasi | Start | End | Dependensi |
|---|-----------|-------|--------|-------|-----|------------|
| 1 | PR #15 merged ke main | Samuel | - | - | Week 0 | - |
| 2 | Pilot kickoff (2 tim QA selected) | Samuel | 1 minggu | Week 1 | Week 1 | Milestone 1 |
| 3 | Baseline data collected (MR before v1.0.0) | QA Platform | 1 minggu | Week 1 | Week 2 | Milestone 2 |
| 4 | Peruri PARTIAL closed (live run success) | Samuel + QA Platform | 2 minggu | Week 1 | Week 3 | INADigital access |
| 5 | SAST tool installed di 1 repo | DevOps + Samuel | 1 minggu | Week 2 | Week 3 | SAST approved |
| 6 | qa-application-review integrated ke CI | QA Platform | 1 minggu | Week 3 | Week 4 | Milestone 5 |
| 7 | SAST pilot completed (true/false positive analyzed) | QA Platform | 1 minggu | Week 4 | Week 5 | Milestone 6 |
| 8 | API_Master decision made | Samuel | 1 minggu | Week 3 | Week 4 | - |
| 9 | QATM generator tested (if chosen) | QA Platform | 1 minggu | Week 4 | Week 5 | Milestone 8 |
| 10 | Re-review mechanism implemented | QA Platform | 1 minggu | Week 5 | Week 6 | - |
| 11 | Pilot data collected (MR after v1.0.0) | QA Platform | 2 minggu | Week 3 | Week 5 | Milestone 3 |
| 12 | A/B analysis completed | QA Platform | 1 minggu | Week 5 | Week 6 | Milestone 11 |
| 13 | Fase 2 report published | QA Platform | 1 minggu | Week 6 | Week 7 | All milestones |
| 14 | Samuel approval Fase 2 complete | Samuel | 1 minggu | Week 7 | Week 8 | Milestone 13 |

**Total duration:** 8 minggu (jika semua milestone on-track)

---

## 6. Metrik Sukses & DoD Fase 2

### 6.1 Metrik Sukses

| Metrik | Target | Cara Ukur |
|--------|--------|-----------|
| **Pilot adoption** | ≥2 tim QA menggunakan skill dalam workflow harian | Survey tim QA + log MR |
| **BLOCKER/WARNING reduction** | ≥30% reduction setelah pin v1.0.0 | A/B analysis MR review |
| **False positive rate** | <10% setelah tuning | SAST pilot result |
| **Peruri PARTIAL → DONE** | qa-web-automation-peruri live run success | Evidence: screenshot + log |
| **SAST integration** | 1 repo consumer dengan SAST + CI gate | CI pipeline config |
| **QATM operational** | API_Master decision made + tested | Decision doc + test result |
| **Re-review mechanism** | Prosedur documented + tested 1 MR | docs/STALE-MR-REVIEW.md + test log |

### 6.2 Definition of Done (DoD) Fase 2

Fase 2 dianggap **DONE** jika:

- [ ] Minimal 2 tim QA menggunakan skill dalam workflow harian (bukti: log MR + survey)
- [ ] qa-web-automation-peruri live run success di repo INADigital (bukti: screenshot + log)
- [ ] SAST tool installed di 1 repo consumer, qa-application-review integrated ke CI (bukti: CI config + scan result)
- [ ] API_Master decision made (Google Sheets atau publish generator) + tested (bukti: decision doc + test result)
- [ ] Re-review mechanism documented + tested 1 MR (bukti: docs/STALE-MR-REVIEW.md + test log)
- [ ] A/B analysis completed dengan metrik: BLOCKER/WARNING reduction ≥30%, false positive <10% (bukti: analysis report)
- [ ] Fase 2 report published di Confluence (bukti: Confluence page)
- [ ] Samuel approval Fase 2 complete (bukti: Jira comment atau email approval)

---

## 7. Versioning & Release Plan

Mengikuti [docs/VERSIONING.md](./VERSIONING.md):

### 7.1 Rilis Berikutnya

**Target:** v1.1.0 (MINOR bump)

**Trigger:** Fase 2 selesai (semua DoD terpenuhi)

**Konten rilis:**
- qa-web-automation-peruri v1.1.0 (PARTIAL → DONE)
- qa-application-review v1.1.0 (SAST integration)
- qatm-content-generator v1.1.0 (jika API_Master publish generator chosen)
- docs/STALE-MR-REVIEW.md (new document)
- Fase 2 report (Confluence + repo)

**Checklist release:**
- [ ] All 11 skills listed in plugin.json (update version)
- [ ] plugin.json top-level version = v1.1.0
- [ ] CHANGELOG.md updated dengan v1.1.0 section
- [ ] scripts/validate-repo.sh passes
- [ ] scripts/check-links.sh passes
- [ ] CI workflow passes
- [ ] Consumer 501/281 pins updated (jika breaking change)
- [ ] Confluence parent page updated dengan v1.1.0
- [ ] Git tag created: `git tag -a v1.1.0 -m "v1.1.0" && git push origin v1.1.0`
- [ ] Samuel approval

**Catatan:**
- Tidak akan ada tag/pin tanpa approval Samuel
- MAJOR bump (v2.0.0) hanya jika ada breaking change di consumer-facing paths
- PATCH bump (v1.0.1) hanya untuk doc fix/typo

---

## 8. Dependensi & Blocker Eksternal

| Blocker | Owner | Impact | Mitigasi |
|---------|-------|--------|----------|
| INADigital DevOps access (repo + package + test data + staging) | Samuel | Peruri PARTIAL tidak bisa closed | Eskalasi ke Samuel setelah 1 minggu |
| SAST tool approval | Samuel | SAST pilot tidak bisa dimulai | Pilih 1 tool dari 3 opsi (SonarQube/Snyk/OWASP ZAP) |
| Tim QA willingness untuk pilot | Samuel | Pilot adoption gagal | Pilih tim yang sudah familiar |
| API_Master decision | Samuel | QATM operational tertunda | Follow up di weekly sync |
| DevOps support untuk CI integration | DevOps | qa-application-review tidak bisa integrated ke CI | Eskalasi ke Samuel |

---

## 9. Risiko

| Risiko | Probabilitas | Impact | Mitigasi |
|--------|--------------|--------|----------|
| INADigital DevOps lambat memberikan akses | Medium | High | Eskalasi ke Samuel setelah 1 minggu |
| SAST tool terlalu banyak false positive | Medium | Medium | Tuning rule, whitelist false positive |
| Tim QA tidak punya waktu untuk pilot | Low | High | Pilih tim yang sudah familiar |
| API_Master decision tertunda | Medium | Low | Gunakan Google Sheets sebagai fallback |
| CI pipeline lambat setelah SAST integration | Low | Medium | Jalankan SAST async, bukan blocking |
| Developer resist re-review | Low | Low | Komunikasikan benefit |

---

## 10. Success Criteria

Fase 2 dianggap **sukses** jika:

1. **Adopsi nyata:** Minimal 2 tim QA menggunakan skill dalam workflow harian
2. **Enforcement:** SAST tool + qa-application-review integrated ke CI di 1 repo
3. **Peruri PARTIAL closed:** qa-web-automation-peruri live run success
4. **QATM operational:** API_Master decision made + tested
5. **Metrik terukur:** BLOCKER/WARNING reduction ≥30%, false positive <10%

Jika semua success criteria terpenuhi, Fase 2 dianggap **DONE** dan siap untuk rilis v1.1.0.

---

## 11. Next Steps

1. Samuel review dokumen ini
2. Samuel approval (atau revisi)
3. PR #15 merged ke main
4. Kickoff Fase 2 (Milestone 2)
5. Weekly sync untuk track progress

---

**Dibuat:** 9 Desember 2026  
**Author:** QA Platform Team (T3 Code)  
**Status:** Draft (menunggu approval Samuel)  
**Next review:** Setelah PR #15 merged
