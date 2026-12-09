# QA Agent Skills

Repo public berisi **skill AI agent untuk QA** yang bisa dipakai langsung oleh tim QA. Skill ini adalah panduan agent untuk membuat, memperbaiki, dan menjalankan test automation serta dokumentasi test (Test Plan, SIT Report, UAT Report, dll).

## Prasyarat

| Kebutuhan | Versi Minimum | Untuk Skill |
|-----------|---------------|-------------|
| Node.js | v18+ | `qa-web-automation`, `qa-web-automation-peruri` |
| Playwright | v1.40+ | `qa-web-automation`, `qa-web-automation-peruri` |
| Python | v3.8+ | `ai-review-compliance` (review.py) |
| Git | v2.30+ | Semua skill |

**Catatan penting:** Skill automation (`qa-web-automation`) menyediakan aplikasi demo login sederhana di `examples/qa-web-automation/demo-app/` untuk testing end-to-end. Untuk proyek nyata, QA harus menyediakan aplikasi sendiri.

## Decision Tree — Mau Apa? Pakai Skill Ini

```
Apakah kamu perlu...

├─ 📄 DOKUMEN PERENCANAAN
│  ├─ Buat Test Plan baru dari nol?
│  │  └─ → pakai test-plan-doc
│  └─ Kelola scope, jadwal, risiko, monitoring test?
│     └─ → pakai test-manager
│
├─ 🎯 SKENARIO / TEST CASE QATM
│  └─ Generate skenario/test case siap QATM dari PRD/AC/requirement?
│     └─ → pakai qatm-content-generator
│
├─ 📚 PRODUCT KNOWLEDGE
│  └─ Dokumentasi product knowledge (architecture, user journey, capability matrix)?
│     └─ → pakai product-knowledge
│
├─ 📊 LAPORAN & DOKUMEN EKSEKUSI
│  ├─ Buat SIT Report dari hasil testing?
│  ├─ Buat Execution Summary?
│  │  └─ → pakai test-reporting
│  └─ Buat UAT Report untuk user acceptance?
│     └─ → pakai uat-doc
│
├─ 🤖 TEST AUTOMATION (PLAYWRIGHT)
│  ├─ Proyek umum (bukan INADigital)?
│  │  └─ → pakai qa-web-automation
│  └─ Repo INADigital dengan Speed lane?
│     └─ → pakai qa-web-automation-peruri
│
├─ ✅ REVIEW & COMPLIANCE
│  ├─ Cek code sebelum MR agar minim feedback AI reviewer?
│  │  └─ → pakai ai-review-compliance
│  └─ Review application code untuk security & data integrity?
│     └─ → pakai qa-application-review
│
└─ 🧪 TESTING SKILL
   └─ Validasi & testing skill QA agent (loop MR, verifikasi)?
      └─ → pakai qa-skills-testing
```

## Perbedaan Skill yang Sering Membingungkan

### qatm-content-generator vs test-manager

| Aspek | qatm-content-generator | test-manager |
|-------|------------------------|--------------|
| **Fokus** | Generate baris skenario QATM dari PRD/AC | Perencanaan + monitoring + GO/NO-GO |
| **Output** | Tabel markdown siap copy-paste ke TC_Master/API_Master | Laporan monitoring & rekomendasi |
| **Kapan pakai** | "Generate skenario login dari PRD ini" | "Apakah kita siap release? GO/NO-GO?" |
| **Hubungan** | Menghasilkan INPUT untuk QATM | Membaca QATM untuk monitoring & keputusan |

### test-plan-doc vs test-manager

| Aspek | test-plan-doc | test-manager |
|-------|---------------|--------------|
| **Fokus** | Generate dokumen Test Plan | Perencanaan + monitoring + GO/NO-GO |
| **Output** | File markdown (Test Plan) | Laporan monitoring & rekomendasi |
| **Kapan pakai** | Butuh dokumen Test Plan dari template | Butuh analisis metrik, risiko, keputusan |
| **Contoh** | "Buatkan test plan untuk fitur login" | "Apakah kita siap release? GO/NO-GO?" |

### qa-web-automation vs qa-web-automation-peruri

| Aspek | qa-web-automation | qa-web-automation-peruri |
|-------|-------------------|--------------------------|
| **Scope** | Proyek apa pun | Khusus repo INADigital Speed lane |
| **Helper** | Playwright standar | `@peruri-qa/web-test-core` + resolveUtils |
| **Struktur** | Bebas | `tests/speed/<project>/<module>/<submodule>/<feature>/<scenario>.spec.ts` |
| **Prasyarat** | Node.js + Playwright | Akses repo internal INADigital + package internal |
| **Demo app** | Ada (examples/qa-web-automation/demo-app/) | Tidak ada (butuh repo internal) |

## Quick Start — End-to-End

### Skenario: QA baru mendapat fitur login untuk di-test

**Langkah 1: Buat Test Plan**
```
Prompt: "Buatkan test plan untuk fitur login berdasarkan requirement ini: [paste requirement]"
Skill yang dipakai: test-plan-doc
```

**Langkah 2: Buat Test Automation**
```
Prompt: "Buatkan test automation Playwright untuk skenario login di test plan"
Skill yang dipakai: qa-web-automation
```

**Langkah 3: Jalankan Test**
```bash
# Setup demo app (untuk latihan)
cd examples/qa-web-automation/demo-app && npm install && npm start &

# Jalankan test
cd examples/qa-web-automation && npm install && npx playwright test
```

**Langkah 4: Review Code Sebelum Commit**
```bash
python3 scripts/review.py --self tests/
```

**Langkah 5: Buat Laporan**
```
Prompt: "Buatkan SIT report dari hasil testing ini: [paste hasil]"
Skill yang dipakai: test-reporting
```

**Langkah 6: Monitoring & GO/NO-GO**
```
Prompt: "Berdasarkan hasil testing, apakah kita siap release?"
Skill yang dipakai: test-manager
```

## Daftar Skill

| Skill | Deskripsi | Output |
|-------|-----------|--------|
| `qa-web-automation` | Playwright automation umum — buat/perbaiki/jalankan test web automation | Source code `.spec.ts` |
| `qa-web-automation-peruri` | Playwright automation spesifik Peruri Speed lane | Source code `.spec.ts` |
| `qatm-content-generator` | Generate content untuk semua 12 tab QATM dari PRD/AC/API doc | Baris TC_Master, API_Master, BugReport, VAPT, dll (tabel markdown) |
| `test-manager` | Perencanaan dan monitoring pengujian sesuai ISTQB CTAL-TM | Laporan monitoring + GO/NO-GO |
| `test-plan-doc` | Generator dokumen Test Plan dari template | File Test Plan markdown |
| `uat-doc` | Generator dokumen UAT dari template | File UAT Report markdown |
| `test-reporting` | Generator SIT Report + Execution Summary | File laporan markdown |
| `ai-review-compliance` | Rule AI review (R1-R21) + CLI self-check (review.py) | Code compliant + laporan review |
| `qa-application-review` | Static analysis application-level QA rules (QA-PRD-002/004, QA-SEC-001..005) | Compliance report markdown |
| `product-knowledge` | Dokumentasi product knowledge dengan visual wajib (architecture, user journey, capability matrix) | File dokumentasi markdown + diagram |
| `qa-skills-testing` | Validasi & testing skill QA agent — loop MR test per rule | Test report + checklist |

## Cara Pakai

### Format 1: Agent Skills (SKILL.md)

1. Clone repo ini:
   ```bash
   git clone https://github.com/Samuelpangestu/qa-agent-skills.git
   ```

2. Copy skill yang dibutuhkan ke project kamu:
   ```bash
   cp -r qa-agent-skills/skills/test-manager /path/to/your-project/.agents/skills/
   ```

3. Verifikasi skill sudah ter-copy dengan benar:
   ```bash
   ls /path/to/your-project/.agents/skills/test-manager/
   ```

4. Agent AI (Claude Code, Codex, Cursor, dll) akan otomatis membaca SKILL.md saat bekerja di project tersebut.

5. Gunakan skill dengan memberikan instruksi yang sesuai, misalnya:
   - "Buatkan test plan untuk fitur login"
   - "Generate UAT report dari hasil testing"
   - "Buat test automation untuk halaman checkout"

### Format 2: Plugin

1. Install sebagai plugin:
   ```bash
   cd /path/to/your-project
   git clone https://github.com/Samuelpangestu/qa-agent-skills.git .qa-agent-skills
   ```

2. Konfigurasi plugin di file konfigurasi agent (jika diperlukan):
   ```json
   {
     "plugins": [
       {
         "name": "qa-agent-skills",
         "path": ".qa-agent-skills/plugins/plugin.json"
       }
     ]
   }
   ```

3. Verifikasi plugin sudah ter-load:
   ```bash
   cat .qa-agent-skills/plugins/plugin.json | grep -A 5 '"skills"'
   ```

## Self-Check CLI (review.py)

Untuk memeriksa code test sebelum MR:

```bash
# Check file atau direktori
python3 scripts/review.py --self <path>

# Check file dari diff
python3 scripts/review.py --diff <file-diff>

# Output ringkas
python3 scripts/review.py --self <path> --quiet

# Output JSON
python3 scripts/review.py --self <path> --json
```

Exit code: 0 = clean, 1 = ada BLOCKER atau error.

## Template Dokumen

Semua skill dokumen menunjuk ke template di repo terpisah:

📄 **[qa-document-templates](https://github.com/Samuelpangestu/qa-document-templates)** — template standar untuk Test Plan, SIT Report, UAT Report, dll.

Registry link dinamis ada di [`docs/LINKS.md`](docs/LINKS.md).

## Contoh Dokumen

Contoh dokumen terisi ada di folder `examples/`:
- [`examples/test-plan-contoh.md`](examples/test-plan-contoh.md) — contoh Test Plan
- [`examples/uat-contoh.md`](examples/uat-contoh.md) — contoh UAT Report
- [`examples/sit-report-contoh.md`](examples/sit-report-contoh.md) — contoh SIT Report
- [`examples/execution-summary-contoh.md`](examples/execution-summary-contoh.md) — contoh Execution Summary
- [`examples/qa-web-automation/login-success.spec.ts`](examples/qa-web-automation/login-success.spec.ts) — contoh spec Playwright general
- [`examples/qa-web-automation-peruri/login-success.spec.ts`](examples/qa-web-automation-peruri/login-success.spec.ts) — contoh spec Speed lane

## Bahasa

- **Bahasa Indonesia** untuk semua konten skill dan dokumentasi
- Istilah teknis tetap dalam **Bahasa English** (misal: test plan, test case, defect, severity)
- Keputusan PASS/FAIL dan GO/NO-GO tetap dalam English

## Dokumentasi Lengkap

Peta dokumentasi lengkap ada di [`docs/README.md`](docs/README.md) — mulai dari arsitektur, skills, rules, templates, testing evidence, reports/archive, measurement, sampai kontribusi. Baca peta itu dulu untuk navigasi penuh.

## Versioning

Repo ini mengikuti [SemVer 2.0.0](https://semver.org/spec/v2.0.0.html). Kebijakan versioning lengkap (kapan bump MAJOR/MINOR/PATCH, hubungan tag vs plugin.json vs versi per skill, checklist release + consumer pin) ada di [`docs/VERSIONING.md`](docs/VERSIONING.md).

**Current:** v1.0.0 (tag v1.0.0@7272423) | Plugin: v1.0.0 | Rules: v0.7.0 | Skills: 8x v1.0.0, 2x v1.1.0

## Changelog

- [CHANGELOG.md](CHANGELOG.md) — Repo-level changelog
- [rules/CHANGELOG.md](rules/CHANGELOG.md) — Rule-level changelog

## Status

11 skills: 10 DONE, 1 PARTIAL (qa-web-automation-peruri). Detail lengkap di [`docs/reports/_AGGREGATOR.md`](docs/reports/_AGGREGATOR.md).

## Lisensi

[MIT License](LICENSE) — Copyright (c) 2026 Samuel Pangestu

## Referensi

Skill di repo ini diadaptasi dari berbagai sumber dengan lisensi MIT:
- [lackeyjb/playwright-skill](https://github.com/lackeyjb/playwright-skill) — Playwright automation umum
- [fugazi/test-automation-skills-agents](https://github.com/fugazi/test-automation-skills-agents) — ISTQB-based test automation
- [testdino-hq/playwright-skill](https://github.com/testdino-hq/playwright-skill) — Playwright best practices
- [currents-dev/playwright-best-practices-skill](https://github.com/currents-dev/playwright-best-practices-skill) — Playwright best practices
- [LambdaTest/agent-skills](https://github.com/LambdaTest/agent-skills) — Test automation skill registry

Tiap SKILL.md mencantumkan sumber referensinya di bagian References.
