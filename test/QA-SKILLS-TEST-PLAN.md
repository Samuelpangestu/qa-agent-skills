# QA Skills Testing Plan

**Version:** 1.1
**Date:** 2026-12-09
**Tester:** Pingu (QA Agent)
**Status:** Evidence ready, menunggu Pingu execute
**Repo:** qa-agent-skills @ 6692ca2 (main)
**Baseline:** test/SKILL-TESTING-EVIDENCE-v1.0.0.md

## Overview

Testing plan untuk **11 skill** di qa-agent-skills repository. Tujuan: memverifikasi setiap skill berfungsi sesuai spesifikasi dan menghasilkan output yang compliant. Skill team (Claude) sudah menyediakan evidence/build. Pingu executes tests.

## Test Strategy

### Test Types per Skill

1. **Static Analysis** - Review SKILL.md, cek completeness, cek contoh
2. **Functional Test** - Execute skill dengan input nyata, verify output
3. **Compliance Test** - Verify output mematuhi rule yang relevan (R1-R21 untuk automation)
4. **Integration Test** - Verify skill bekerja dengan tools lain (Playwright, review.py, dll)

### Test Environment

- OS: macOS (darwin)
- Node.js: v22.19.0
- Python: 3.x
- Playwright: 1.65.1
- Browser: Chromium (installed)

---

## Skill 1: test-plan-doc

### Test Cases

#### TC-TPD-001: Generate Test Plan dari Requirements
- **Input:** requirements-login.md (dari newbie test)
- **Expected Output:** Test Plan dengan struktur lengkap (sections 1-7)
- **Compliance:** Semua mandatory fields terisi, traceability requirement → test case
- **Status:** EVIDENCE READY — Pingu to execute

#### TC-TPD-002: Verify Template Fetch
- **Input:** Template URL dari docs/LINKS.md
- **Expected Output:** Template berhasil di-fetch, struktur sesuai
- **Status:** EVIDENCE READY — Pingu to execute

#### TC-TPD-003: Verify Minimum Viable Test Plan
- **Input:** Small project (< 10 test cases)
- **Expected Output:** Test Plan 1-2 halaman dengan mandatory fields saja
- **Status:** EVIDENCE READY — Pingu to execute

### Acceptance Criteria
- [ ] Test Plan memiliki sections: Tujuan, Scope, Entry/Exit Criteria, Test Cases, Risk, Timeline
- [ ] Traceability requirement → test case jelas
- [ ] Entry/Exit criteria terukur (angka, persentase)
- [ ] Tidak ada fabrikasi data (gunakan `[Perlu dikonfirmasi]` jika perlu)

---

## Skill 2: uat-doc

### Test Cases

#### TC-UAT-001: Generate UAT Report dari Requirements
- **Input:** requirements-login.md
- **Expected Output:** UAT Report dengan acceptance criteria per journey
- **Compliance:** sourceQuote verbatim dari requirement, tidak ada fabrikasi
- **Status:** EVIDENCE READY — Pingu to execute

#### TC-UAT-002: Verify Sign-off Section
- **Input:** UAT Report dengan stakeholder
- **Expected Output:** Sign-off section dengan placeholder `[Perlu dikonfirmasi]`
- **Status:** EVIDENCE READY — Pingu to execute

### Acceptance Criteria
- [ ] Acceptance criteria spesifik dan terukur
- [ ] Setiap skenario memiliki sourceQuote verbatim
- [ ] Tidak ada fabrikasi requirement, UI elements, kredensial, endpoint
- [ ] Status skenario jujur (`[Belum dieksekusi]` jika belum dijalankan)

---

## Skill 3: test-manager

### Test Cases

#### TC-TM-001: Generate Monitoring Report dari Execution Data
- **Input:** qatm-execution.md (dari newbie test)
- **Expected Output:** Monitoring report dengan metrik terhitung benar
- **Compliance:** Pass rate, coverage, defect by severity akurat
- **Status:** EVIDENCE READY — Pingu to execute

#### TC-TM-002: Generate GO/NO-GO Recommendation
- **Input:** Monitoring report + exit criteria
- **Expected Output:** Rekomendasi GO/NO-GO berbasis bukti
- **Compliance:** Fakta terpisah dari rekomendasi, keputusan traceable
- **Status:** EVIDENCE READY — Pingu to execute

### Acceptance Criteria
- [ ] Metrik dihitung benar (pass rate, coverage, defect by severity)
- [ ] Fakta (section 6) terpisah dari rekomendasi (section 7)
- [ ] Keputusan GO/NO-GO berdasarkan exit criteria yang terukur
- [ ] Tidak ada fabrikasi angka atau status

---

## Skill 4: test-reporting

### Test Cases

#### TC-TR-001: Generate SIT Report dari Execution Data
- **Input:** qatm-execution.md
- **Expected Output:** SIT Report dengan metrik dan progress
- **Compliance:** Metrik traceable ke data eksekusi
- **Status:** EVIDENCE READY — Pingu to execute

#### TC-TR-002: Generate Test Execution Summary
- **Input:** qatm-execution.md
- **Expected Output:** Executive summary dengan rekomendasi GO/NO-GO
- **Compliance:** Angka sesuai data, rekomendasi traceable
- **Status:** EVIDENCE READY — Pingu to execute

### Acceptance Criteria
- [ ] Metrik (coverage, pass rate, defect) traceable ke data eksekusi
- [ ] Progress aktual vs rencana jelas
- [ ] Tidak ada angka karangan
- [ ] Rekomendasi GO/NO-GO berdasarkan fakta

---

## Skill 5: qa-web-automation

### Test Cases

#### TC-QWA-001: Generate Spec dari Requirements
- **Input:** requirements-login.md
- **Expected Output:** login.spec.ts dengan locator stabil, web-first assertion
- **Compliance:** R1-R21 (no hardcoded credentials, proper tags, test.step usage)
- **Status:** EVIDENCE READY — Pingu to execute

#### TC-QWA-002: Run Spec Against Demo App
- **Input:** login.spec.ts + demo app (localhost:3000)
- **Expected Output:** Semua test HIJAU (pass)
- **Compliance:** Playwright best practices
- **Status:** EVIDENCE READY — Pingu to execute

#### TC-QWA-003: Verify Example Spec
- **Input:** examples/qa-web-automation/login-success.spec.ts
- **Expected Output:** Example compliant dengan skill guidelines
- **Status:** EVIDENCE READY — Pingu to execute

### Acceptance Criteria
- [ ] Spec menggunakan locator stabil (getByRole, getByLabel)
- [ ] Web-first assertion (toHaveURL, toBeVisible, toContainText)
- [ ] Tidak ada waitForTimeout atau test.only
- [ ] Tidak ada hardcoded credentials (gunakan process.env)
- [ ] Tag lengkap: @positive/@negative, severity, feature, TC ID
- [ ] test.step() untuk setiap langkah (jika > 3 actions)
- [ ] Demo app test semua HIJAU

---

## Skill 6: qa-web-automation-peruri

### Test Cases

#### TC-QWAP-001: Generate Speed Spec dari Requirements
- **Input:** requirements-login.md
- **Expected Output:** speed-login-success.spec.ts dengan pola Speed
- **Compliance:** Path sesuai pola, tagging Speed, ENV pattern
- **Status:** EVIDENCE READY — Pingu to execute

#### TC-QWAP-002: Verify Example Spec
- **Input:** examples/qa-web-automation-peruri/login-success.spec.ts
- **Expected Output:** Example compliant dengan Speed lane guidelines
- **Status:** EVIDENCE READY — Pingu to execute

#### TC-QWAP-003: Dry-Run Spec (Mock)
- **Input:** speed-login-success.spec.ts
- **Expected Output:** Spec bisa di-parse oleh Playwright (meski tidak bisa run tanpa repo internal)
- **Status:** EVIDENCE READY — Pingu to execute

### Acceptance Criteria
- [ ] Path mengikuti pola: tests/speed/<project>/<module>/<submodule>/<feature>/<scenario>.spec.ts
- [ ] Tagging: @speed @positive/@negative @severity @<project>-<module>-smoke-<env>
- [ ] ENV pattern: {BASE_URL_<PROJECT>}, {ACCOUNT_<PROJECT>_USERNAME}, {ACCOUNT_<PROJECT>_PASSWORD}
- [ ] Import resolveUtils dari @peruri-qa/web-test-core
- [ ] Locator stabil + web-first assertion
- [ ] Tidak ada hardcoded credentials

### Limitations
- Live run membutuhkan repo internal INADigital + test data sheet + akses staging
- Test ini hanya verifikasi static compliance, bukan execution

---

## Skill 7: ai-review-compliance

### Test Cases

#### TC-ARC-001: Run review.py Against Bad Spec
- **Input:** spec-bad.spec.ts (dari newbie test)
- **Expected Output:** BLOCKER 1, WARNING 4, SUGGESTION 0, exit code 1
- **Compliance:** review.py mendeteksi hardcoded credentials, URLs, vacuous assertion, locator issues
- **Status:** EVIDENCE READY — Pingu to execute

#### TC-ARC-002: Run review.py Against Good Spec
- **Input:** spec-good.spec.ts (dari newbie test)
- **Expected Output:** No issues found, exit code 0
- **Status:** EVIDENCE READY — Pingu to execute

#### TC-ARC-003: Run review.py Against Feature File
- **Input:** login-daily.feature (dari newbie test)
- **Expected Output:** WARNING 1 (execution tag), exit code 0
- **Status:** EVIDENCE READY — Pingu to execute

#### TC-ARC-004: Verify Path Not Found Handling
- **Input:** TIDAK-ADA.spec.ts (file tidak ada)
- **Expected Output:** Error message "Path not found", exit code 1
- **Status:** EVIDENCE READY — Pingu to execute

#### TC-ARC-005: Verify --diff Flag
- **Input:** diff file dengan path
- **Expected Output:** review.py memeriksa file yang listed di diff
- **Status:** EVIDENCE READY — Pingu to execute

#### TC-ARC-006: Verify --self Flag
- **Input:** Directory path
- **Expected Output:** review.py memeriksa semua .ts/.js/.feature files di directory
- **Status:** EVIDENCE READY — Pingu to execute

#### TC-ARC-007: Verify SKILL.md Documentation
- **Input:** SKILL.md
- **Expected Output:** SKILL.md menyebutkan review.py, cara pakai, exit codes
- **Status:** EVIDENCE READY — Pingu to execute

### Acceptance Criteria
- [ ] review.py mendeteksi hardcoded credentials (BLOCKER)
- [ ] review.py mendeteksi hardcoded URLs (WARNING)
- [ ] review.py mendeteksi vacuous assertions (WARNING)
- [ ] review.py mendeteksi locator issues (WARNING)
- [ ] review.py mendeteksi boilerplate duplication (WARNING)
- [ ] review.py mendeteksi execution tag issues (WARNING)
- [ ] review.py mendeteksi test.step() usage (SUGGESTION)
- [ ] review.py handle path not found dengan exit code 1
- [ ] review.py --diff flag berfungsi
- [ ] review.py --self flag berfungsi
- [ ] SKILL.md mendokumentasikan review.py

---

## Test Execution Order

1. **test-plan-doc** (TC-TPD-001 → TC-TPD-003)
2. **uat-doc** (TC-UAT-001 → TC-UAT-002)
3. **test-manager** (TC-TM-001 → TC-TM-002)
4. **test-reporting** (TC-TR-001 → TC-TR-002)
5. **qa-web-automation** (TC-QWA-001 → TC-QWA-003)
6. **qa-web-automation-peruri** (TC-QWAP-001 → TC-QWAP-003)
7. **ai-review-compliance** (TC-ARC-001 → TC-ARC-007)

## Test Data

- **requirements-login.md:** /tmp/qa-skills-newbie-test-output/requirements-login.md (jika ada) atau buat baru
- **qatm-execution.md:** /tmp/qa-skills-newbie-test-output/qatm-execution.md (jika ada) atau buat baru
- **spec-bad.spec.ts:** /tmp/qa-skills-newbie-samples/spec-bad.spec.ts
- **spec-good.spec.ts:** /tmp/qa-skills-newbie-samples/spec-good.spec.ts
- **login-daily.feature:** /tmp/qa-skills-newbie-samples/login-daily.feature
- **Demo app:** examples/qa-web-automation/demo-app/

## Test Reports

Setiap test case akan menghasilkan:
- **Command yang dijalankan**
- **Output verbatim**
- **Expected vs Actual**
- **Status:** PASS / FAIL / SKIPPED
- **Evidence:** Screenshot atau log jika perlu

## Defect Management

Jika ditemukan defect:
1. Catat di test report dengan severity (Critical / Major / Minor)
2. Buat issue di qa-agent-skills repository
3. Fix defect (jika dalam scope)
4. Re-test
5. Update test report

## Sign-off

**Test Plan Approved By:** [Perlu dikonfirmasi]
**Date:** [Perlu dikonfirmasi]
