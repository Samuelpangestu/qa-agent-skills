# UAT Report - [Nama Proyek]

**Nomor Dokumen:** UAT/[KodeProyek]/[Modul]/2026  
**Versi:** 1.0  
**Periode UAT:** [DD-MM-YYYY] s/d [DD-MM-YYYY]  
**Tanggal Report:** [DD-MM-YYYY]  
**Status:** [APPROVED / CONDITIONAL / REJECTED]

---

## Persetujuan UAT

| Role | Nama | Keputusan |
|------|------|-----------|
| Business Owner | [Nama] | [x] Approved / [x] Rejected |
| Product Manager | [Nama] | [x] Approved / [x] Rejected |
| Stakeholder | [Nama] | [x] Approved / [x] Rejected |

---

## 1. Pendahuluan

### 1.1 Tujuan Dokumen
Dokumen ini mencatat hasil User Acceptance Testing (UAT) untuk modul [Nama Modul] pada proyek [Nama Proyek]. UAT dilakukan untuk memastikan fitur memenuhi kebutuhan bisnis sebelum rilis ke Production.

### 1.2 Tujuan UAT
1. Memastikan kesesuaian fitur dengan PRD
   - Validasi semua requirement bisnis terpenuhi
2. Memvalidasi business flow end-to-end
   - Pastikan alur bisnis berjalan sesuai ekspektasi
3. Menentukan kelayakan rilis ke Production
   - Keputusan GO/NO-GO berdasarkan metrik UAT

### 1.3 Partisipan UAT
| Role | Nama | Tanggung Jawab |
|------|------|----------------|
| Business Owner | [Nama] | Final approval |
| Product Manager | [Nama] | Requirement clarification |
| End User Representative | [Nama] | User perspective validation |
| QA Lead | [Nama] | Test coordination |
| QA Engineer | [Nama] | Test execution |

---

## 2. Scope UAT

### 2.1 In Scope
| No | Feature | Sub-Feature | User Role | Prioritas |
|----|---------|-------------|-----------|-----------|
| 1 | [Feature 1] | [Sub-Feature 1.1] | [Role] | Critical |
| 2 | [Feature 1] | [Sub-Feature 1.2] | [Role] | High |
| 3 | [Feature 2] | [Sub-Feature 2.1] | [Role] | Medium |

### 2.2 Business Flow
**Flow [Nama Flow]:**
1. [Step 1: Buka aplikasi]
2. [Step 2: Masukkan kredensial]
3. [Step 3: Klik Login]
4. [Expected Outcome: Masuk dashboard]

### 2.3 User Roles
- [x] Super Admin
- [x] Admin
- [x] User
- [ ] Guest

### 2.4 Out of Scope
| Feature | Alasan |
|---------|--------|
| Performance Testing | Sudah covered di Perf Test Report |
| Security Testing | Sudah covered di VAPT Report |

---

## 3. Detail Pelaksanaan

### 3.1 Periode Pelaksanaan
| Tanggal | Sesi | Durasi | Tester |
|---------|------|--------|--------|
| [DD-MM-YYYY] | Sesi 1 | [X jam] | [Nama] |
| [DD-MM-YYYY] | Sesi 2 | [X jam] | [Nama] |

**Total Hari:** [X hari]  
**Total Sesi:** [X sesi]

### 3.2 Environment
| Environment | URL | Database | VPN Required |
|-------------|-----|----------|--------------|
| Staging | [URL] | [DB Name] | [Yes/No] |

### 3.3 Device & Browser
| Jenis | Model | Versi OS | Resolusi | Browser | Versi |
|-------|-------|----------|----------|---------|-------|
| Desktop | MacBook Pro | macOS 14 | 2560x1600 | Chrome | 120 |
| Desktop | Windows PC | Windows 11 | 1920x1080 | Chrome | 120 |

### 3.4 Test Accounts
| Role | Username | Password | Tujuan |
|------|----------|----------|--------|
| Admin | [Username] | [Password] | Testing admin flow |
| User | [Username] | [Password] | Testing user flow |

---

## 4. Risiko UAT

| No | Deskripsi Risiko | Probabilitas | Dampak | Mitigasi |
|----|------------------|--------------|--------|----------|
| 1 | Kegagalan UAT karena defect kritis | Low | High | Fix defect sebelum UAT lanjut |
| 2 | Environment tidak stabil | Medium | Medium | Backup environment ready |
| 3 | Perubahan requirement mendadak | Low | High | Change freeze selama UAT |
| 4 | Participant tidak available | Medium | Medium | Backup participant assigned |
| 5 | Misalignment PRD vs Implementation | Low | High | Clarification session dengan PM |

---

## 5. Entry & Exit Criteria

### 5.1 Entry Criteria
- [x] Development selesai 100%
- [x] SIT Report status = PASS
- [x] Open Blocker = 0
- [x] Test scenarios approved oleh stakeholder
- [x] Environment ready dan accessible
- [x] Participants ready dan available

### 5.2 Exit Criteria (Mandatory)
- [x] Semua scenario dieksekusi (100%)
- [x] Pass rate >= 95%
- [x] Zero critical bugs open
- [x] Medium/high bugs ada workaround
- [x] Stakeholder approval diperoleh

### 5.3 Exit Criteria (Conditional)
- Low bugs bisa defer dengan approval
- Max 3 low bugs open dengan workaround documented

---

## 6. Hasil Testing

### 6.1 Ringkasan Keseluruhan
| Metric | Count | Percentage |
|--------|-------|------------|
| Total Scenario | [X] | 100% |
| Dieksekusi | [X] | 100% |
| Passed | [X] | [X%] |
| Failed | [X] | [X%] |
| Blocked | [X] | [X%] |
| **Pass Rate** | **[X%]** | — |

### 6.2 Hasil per Feature
| Feature | Total | Passed | Failed | Blocked | Pass Rate | Status |
|---------|-------|--------|--------|---------|-----------|--------|
| [Feature 1] | [X] | [X] | [X] | [X] | [X%] | [PASS/FAIL] |
| [Feature 2] | [X] | [X] | [X] | [X] | [X%] | [PASS/FAIL] |

### 6.3 Hasil per Prioritas
| Priority | Total | Passed | Failed | Blocked | Pass Rate | Status |
|----------|-------|--------|--------|---------|-----------|--------|
| Critical | [X] | [X] | [X] | [X] | [X%] | [PASS/FAIL] |
| High | [X] | [X] | [X] | [X] | [X%] | [PASS/FAIL] |
| Medium | [X] | [X] | [X] | [X] | [X%] | [PASS/FAIL] |

---

## 7. Ringkasan Bug

### 7.1 Statistik Bug
| Metric | Count |
|--------|-------|
| Total Bug | [X] |
| Resolved | [X] |
| Open | [X] |

### 7.2 Distribusi per Severity
| Severity | Ditemukan | Resolved | Open |
|----------|-----------|----------|------|
| Critical | [X] | [X] | [X] |
| High | [X] | [X] | [X] |
| Medium | [X] | [X] | [X] |
| Low | [X] | [X] | [X] |

### 7.3 Distribusi per Feature
| Feature | Critical | High | Medium | Low | Total | Open |
|---------|----------|------|--------|-----|-------|------|
| [Feature 1] | [X] | [X] | [X] | [X] | [X] | [X] |
| [Feature 2] | [X] | [X] | [X] | [X] | [X] | [X] |

### 7.4 Bug Critical & High
**BUG-001: [Judul Bug]**
- **Severity:** Critical
- **Status:** [Open/Resolved]
- **Deskripsi:** [Deskripsi detail bug]
- **Dampak UAT:** [Dampak ke business flow]
- **Resolusi:** [Resolusi atau workaround]

---

## 8. Feedback & Issues

### 8.1 Feedback Positif
- [Feedback positif 1]
- [Feedback positif 2]

### 8.2 Issues & Concerns
- [Issue 1] — Severity: [High/Medium] — Action: [Action item]
- [Issue 2] — Severity: [High/Medium] — Action: [Action item]

### 8.3 Improvement Suggestions
- [Saran 1] — Priority: [High/Medium/Low]
- [Saran 2] — Priority: [High/Medium/Low]

---

## 9. Kesimpulan & Keputusan

### 9.1 Status UAT
**Status:** [APPROVED / CONDITIONAL / REJECTED]

**Alasan:**
- Pass rate: [X%] (threshold: 95%)
- Critical bugs open: [X] (threshold: 0)
- [Alasan lainnya berdasarkan metrik]

### 9.2 Kondisi (jika CONDITIONAL)
- [ ] [Syarat 1] — PIC: [Nama] — Deadline: [DD-MM-YYYY]
- [ ] [Syarat 2] — PIC: [Nama] — Deadline: [DD-MM-YYYY]

### 9.3 Tindak Lanjut
| Action Item | PIC | Timeline |
|-------------|-----|----------|
| Deploy ke Production | [Nama] | [DD-MM-YYYY] |
| Monitor post-deploy | [Nama] | [DD-MM-YYYY] |

---

## 10. Lampiran

### 10.1 Evidence
- [Link ke screenshot bukti eksekusi]
- [Link ke video recording]
- [Link ke log file]

### 10.2 Dokumen Terkait
- [Link ke PRD]
- [Link ke Test Plan]
- [Link ke SIT Report]
- [Link ke QATM]

### 10.3 Sign-off
- [Scan tanda tangan Business Owner]
- [Scan tanda tangan Product Manager]
- [Scan tanda tangan QA Lead]

---

**Catatan:** Dokumen ini adalah contoh template. Semua field yang ditandai dengan `[...]` harus diisi sesuai dengan proyek yang sebenarnya. Jangan menggunakan data fiktif.
