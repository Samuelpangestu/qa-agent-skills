# Roadmap Adopsi & Enforcement — v1.5+

**Status:** Active
**Created:** 14 Desember 2026
**Supersedes:** PR #16 (docs/phase-2-planning @ 80769d9, 9 Des 2026) — stale: Fase 2 skill testing selesai 12/12, v1.5.0 sudah rilis, timeline 8 minggu tidak akurat
**Owner:** Samuel (approval), QA Platform Team (eksekusi)
**Version:** 1.0.0

---

## 1. Context

### 1.1 Current State (14 Des 2026)

- **Repo version:** v1.5.0 (tagged, 12 skills, 47 rules)
- **Fase 2 skill testing:** 12/12 complete
  - 10/12 PASS: test-plan-doc v1.2.0, test-reporting v1.1.0, ai-review-compliance, uat-doc, test-manager, qatm-content-generator, qa-web-automation, document-classifier, product-knowledge, qa-application-review
  - 2/12 HOLD: qa-skills-testing v1.2.1 (P1, gap rutin), qa-web-automation-peruri v1.0.0 (P0, business test belum jalan)
- **AI review field audit:** n=3, 92.9% precision, 1 FP (v1.5.0 UNAVAILABLE gap)
- **PR#16 (9 Des):** Stale — Fase 2 plan sudah selesai, timeline 8 minggu tidak akurat

### 1.2 Why This Roadmap

PR#16 dibuat sebelum Fase 2 selesai. Sekarang:
- Skill testing 12/12 done
- v1.5.0 sudah rilis (target v1.1.0 di PR#16 sudah lewat)
- Timeline 8 minggu tidak akurat (Fase 2 selesai dalam ~1 minggu, bukan 8)

Roadmap ini menutup gap adopsi & enforcement yang tersisa dengan fokus realistis.

---

## 2. Scope — 5 Workstreams

### 2.1 Pilot Pemakaian Nyata + Metrik AI Review

**Tujuan:** Ukur efektivitas AI review di production MR.

**Activities:**
1. Deploy AI review di 2-3 repo pilot (developer-selected)
2. Kumpulkan metrik selama 4 minggu:
   - Precision (true positive / total findings)
   - False positive rate
   - Developer acceptance rate (findings yang di-fix vs dismissed)
   - Time-to-feedback (MR submit → AI review comment)
3. Field audit n>=5 (minimum 5 MR per repo, manual cross-check)
4. Report metrik + rekomendasi go/no-go untuk wider rollout

**Owner:** QA Platform Team
**Duration:** 4 minggu + 1 minggu report
**Success criteria:** Precision >= 90%, FP rate <= 10%, field audit n>=5 PASS

**Status:** Not started

---

### 2.2 Tutup qa-web-automation-peruri Business Test

**Tujuan:** Validasi skill qa-web-automation-peruri dengan business test nyata.

**Current state:** HOLD/P0 — business test belum jalan, butuh:
- Test Data sheet (accounts) dari Test Data team
- Staging URL confirmation dari infra/tim
- Decision: environment target (STG vs PROD), module priority

**Activities:**
1. Confirm Test Data sheet availability (no credentials from Samuel — sheet only)
2. Confirm staging URL reachability (via tim infra, jangan tanya Samuel soal akun/OTP/password)
3. Run business test scenarios (Section 5 dari business-readiness doc):
   - Priority High: Login COTS, OTP DigiDoc, Perisai admin
   - Priority Medium: Dashboard nav, logout, session timeout
4. Update evidence, bump skill version, status → PASS

**Owner:** QA Platform Team
**Duration:** 2 minggu (jika data tersedia)
**Success criteria:** 3/3 High priority scenarios PASS, evidence updated

**Status:** Blocked on Test Data sheet + staging URL confirmation

**Constraints:**
- JANGAN tanya Samuel soal akun/OTP/password — semua dari Test Data sheet
- Staging URL konfirmasi lewat jalur tim infra, bukan Samuel langsung

---

### 2.3 SAST/CI Pilot

**Tujuan:** Validasi qa-application-review (SAST rules QA-SEC-001..005, QA-PRD-002/004) di CI pipeline.

**Current state:** qa-application-review v1.0.0 PASS (Phase 2 review), tapi belum di-pilot di CI.

**Activities:**
1. Select 1 repo pilot (developer-selected, ada application code)
2. Integrate qa-application-review patterns di CI (GitHub Actions / GitLab CI)
3. Run SAST scan di 5 MR (existing atau new)
4. Kumpulkan metrik:
   - Detection rate (true positive / total violations)
   - False positive rate
   - CI time impact
5. Report + rekomendasi

**Owner:** QA Platform Team
**Duration:** 3 minggu
**Success criteria:** Detection rate >= 85%, FP rate <= 15%, CI time impact < 2 min

**Status:** Not started

---

### 2.4 Mekanisme Re-Review Stale MR

**Tujuan:** Handle 5 stale MR (pin naik) yang terdeteksi di Fase 2.

**Current state:** 5 MR dengan AI review comments, pin naik (tidak di-fix). Perlu keputusan: re-review atau close.

**Activities:**
1. List 5 stale MR (dari dashboard/data/mr_data.json)
2. Per MR: check apakah temuan masih valid (rule belum berubah)
3. Jika valid: re-review dengan AI review v1.5.0, update comment
4. Jika tidak valid (rule changed, false positive): close dengan komentar
5. Update dashboard, dokumentasi lesson learned

**Owner:** QA Platform Team
**Duration:** 1 minggu
**Success criteria:** 5/5 MR resolved (re-review atau close), dashboard updated

**Status:** Not started

---

### 2.5 Field Audit n>=5

**Tujuan:** Validasi AI review precision di production dengan manual cross-check.

**Current state:** Field audit v1.5.0 n=3, 92.9% precision, 1 FP. Target n>=5 untuk statistical confidence.

**Activities:**
1. Select 5 MR (random atau purposive sampling)
2. Per MR: manual review oleh 2 reviewer (independent)
3. Compare manual findings vs AI review findings
4. Calculate precision, recall, F1-score
5. Document discrepancies, root cause analysis
6. Report + rekomendasi

**Owner:** QA Platform Team
**Duration:** 1 minggu
**Success criteria:** n>=5 MR audited, precision >= 90%, report published

**Status:** Not started (n=3 done, butuh 2 lagi)

---

## 3. Priorities

| Workstream | Priority | Dependency | Duration |
|------------|----------|------------|----------|
| Pilot pemakaian nyata + metrik | P1 | None | 5 minggu |
| Tutup qa-web-automation-peruri | P0 | Test Data sheet, staging URL | 2 minggu |
| SAST/CI pilot | P1 | None | 3 minggu |
| Re-review stale MR | P2 | None | 1 minggu |
| Field audit n>=5 | P1 | None | 1 minggu |

**Critical path:** qa-web-automation-peruri (P0, blocked on external data)

---

## 4. Milestones

| # | Milestone | Target | Owner | Status |
|---|-----------|--------|-------|--------|
| 1 | qa-web-automation-peruri business test PASS | Week 2 (jika data tersedia) | QA Platform | Blocked |
| 2 | Field audit n>=5 complete | Week 1 | QA Platform | Not started |
| 3 | Re-review stale MR complete | Week 1 | QA Platform | Not started |
| 4 | Pilot AI review deployed | Week 2 | QA Platform + Dev | Not started |
| 5 | SAST/CI pilot complete | Week 3 | QA Platform | Not started |
| 6 | Pilot metrik report | Week 5 | QA Platform | Not started |
| 7 | Roadmap complete | Week 5 | QA Platform | Not started |

---

## 5. Risks & Mitigations

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| Test Data sheet tidak tersedia | Medium | High (P0 blocked) | Escalate ke Samuel/Pingu, jangan tanya akun langsung |
| Staging URL tidak reachable | Medium | High (P0 blocked) | Infra team confirmation, alternative: structure-only test |
| Developer repo pilot tidak available | Low | Medium | Alternative: dummy repo atau existing test repo |
| AI review precision < 90% | Low | High | Root cause analysis, fix rules, re-audit |
| Samuel lambat review PR | Low | Medium | Batch PR, weekly follow-up |

---

## 6. Out of Scope

- Tambah skill baru (kecuali Samuel buka scope)
- Mobile testing skill
- Fase 3 items (risk matrix, QATM dinamis, lesson learned) — tunggu roadmap ini selesai
- v1.5.1 / tag / pin tanpa approval Samuel

---

## 7. Definition of Done

Roadmap ini **DONE** jika:

- [ ] Pilot AI review deployed di 2-3 repo, metrik 4 minggu terkumpul
- [ ] qa-web-automation-peruri business test PASS (3/3 High priority)
- [ ] SAST/CI pilot complete di 1 repo, metrik terkumpul
- [ ] 5/5 stale MR resolved (re-review atau close)
- [ ] Field audit n>=5 complete, precision >= 90%
- [ ] Semua metrik terdokumentasi, report published
- [ ] Confluence synced, Jira updated

---

## 8. Success Criteria

- **Pilot AI review:** Precision >= 90%, FP rate <= 10%, developer acceptance >= 80%
- **qa-web-automation-peruri:** 3/3 High priority scenarios PASS
- **SAST/CI pilot:** Detection rate >= 85%, FP rate <= 15%
- **Stale MR:** 5/5 resolved
- **Field audit:** n>=5, precision >= 90%

---

## 9. Validation Status (14 Des 2026)

**Samuel menyetujui rekomendasi Pingu 14 Des 2026 20:40 WIB**

| Skill | Version | Status | Priority | Notes |
|-------|---------|--------|----------|-------|
| test-plan-doc | 1.2.0 | PASS | P1 | Evidence retest 6/6, kumulatif 18/18; klaim validasi palsu lama sudah dikoreksi PR#78 |
| test-reporting | 1.1.0 | PASS | P2 | Gap analysis 0 routine gaps |
| qa-skills-testing | 1.2.1 | HOLD/PARTIAL | P1 | Gap rutin: testing loop, dokumentasi SAST/access; jangan klaim PASS |
| qa-web-automation-peruri | 1.0.0 | HOLD | P0 | Business test belum jalan; input dari Test Data (jangan tanya Samuel soal akun/OTP/password); konfirmasi staging URL lewat jalur tim |
| test-manager | 1.1.0 | PASS | P1 | Phase 2 review complete |
| qa-application-review | 1.0.0 | PASS | P1 | Phase 2 review complete |
| ai-review-compliance | 1.1.0 | PASS | P1 | Samuel validation 11 Des 2026 |
| uat-doc | 1.1.0 | PASS | P2 | Phase 2 review complete |
| qatm-content-generator | 1.3.7 | PASS | P2 | Phase 2 review complete |
| qa-web-automation | 1.0.0 | PASS | P2 | Phase 2 review complete |
| document-classifier | 1.0.1 | PASS | P2 | Phase 2 review complete |
| product-knowledge | 1.1.1 | PASS | P2 | Phase 2 review complete |

**Target:** 10/12 PASS, 2 HOLD

---

## 10. Confluence Sync

**Parent page:** 1315242094 (Skills — Daftar & Status)
**Child pages:**
- product-knowledge: 1316749339
- document-classifier: 1319534689

**Read-back:**
- Parent 1315242094: v28, last updated 11 Des 2026
- product-knowledge 1316749339: v3, last updated 13 Des 2026
- document-classifier 1319534689: v2, last updated 13 Des 2026

**Action:** Update parent + child pages dengan validation status dari Section 9.

---

## 11. Notes

- **HB freeze penuh:** MR developer read-only, jangan sentuh 281!466
- **Jangan sentuh** PR#16 sebelum PR baru siap, PR#45-#93, dec9d39, tests/round2
- **Jangan** v1.5.1/tag/pin tanpa approval Samuel
- **PAT rotation** tetap tangan Samuel — catat saja, jangan tanya ulang
- **Jangan klaim PASS** tanpa evidence
- **Terhalang** -> exact error + outbox + lanjut backlog lain, jangan standby

---

**Created:** 14 Desember 2026
**Author:** QA Platform Team (T3 Code)
**Status:** Draft (menunggu approval Samuel)
