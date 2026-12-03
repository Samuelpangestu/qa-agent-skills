# QA Agent Skills

Repo public berisi **skill AI agent untuk QA** yang bisa dipakai langsung oleh tim QA. Skill ini adalah panduan agent untuk membuat, memperbaiki, dan menjalankan test automation serta dokumentasi test (Test Plan, SIT Report, UAT Report, dll).

## Daftar Skill

| Skill | Deskripsi |
|-------|-----------|
| `qa-web-automation` | Playwright automation umum — buat/perbaiki/jalankan test web automation yang stabil dan mudah dirawat |
| `qa-web-automation-peruri` | Playwright automation spesifik Peruri Speed lane — mengikuti standar penamaan, tagging, dan helper INADigital |
| `test-manager` | Perencanaan dan monitoring pengujian sesuai ISTQB CTAL-TM — scope, jadwal, risiko, defect, GO/NO-GO |
| `test-plan-doc` | Generator dokumen Test Plan dari template 01_TEST_PLAN.md — isi tiap section dengan data proyek dan traceability |
| `uat-doc` | Generator dokumen UAT dari template 03_UAT_REPORT.md — acceptance criteria, skenario, bukti eksekusi, sign-off |
| `test-reporting` | Generator laporan SIT Report (template 02) + Test Execution Summary (template 05) + pelacakan eksekusi QATM |
| `ai-review-compliance` | Memastikan code mematuhi rule AI review (R1-R21) sehingga minim feedback dari AI reviewer |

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
   # Pastikan ada file SKILL.md
   ```

4. Agent AI (Claude Code, Codex, Cursor, dll) akan otomatis membaca SKILL.md saat bekerja di project tersebut.

5. Gunakan skill dengan memberikan instruksi yang sesuai, misalnya:
   - "Buatkan test plan untuk fitur login"
   - "Generate UAT report dari hasil testing"
   - "Buat test automation untuk halaman checkout"

### Format 2: Plugin

1. Install sebagai plugin (untuk agent yang mendukung format plugin):
   ```bash
   # Contoh untuk Claude Code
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

3. Agent akan membaca manifest di `plugins/plugin.json` dan memuat skill yang sesuai.

4. Verifikasi plugin sudah ter-load dengan mengecek daftar skill yang tersedia:
   ```bash
   # Cek apakah skill sudah terdaftar
   cat .qa-agent-skills/plugins/plugin.json | grep -A 5 '"skills"'
   ```

5. Gunakan skill dengan memberikan instruksi yang sesuai, misalnya:
   - "Buatkan SIT report dari hasil testing"
   - "Generate execution summary"
   - "Buat test plan untuk modul payment"

## Template Dokumen

Semua skill dokumen (test-plan-doc, uat-doc, test-reporting) menunjuk ke template di repo terpisah:

📄 **[qa-document-templates](https://github.com/Samuelpangestu/qa-document-templates)** — template standar untuk Test Plan, SIT Report, UAT Report, dll (Bahasa Indonesia, terstandar).

Registry link dinamis ada di [`docs/LINKS.md`](docs/LINKS.md).

## Bahasa

- **Bahasa Indonesia** untuk semua konten skill dan dokumentasi
- Istilah teknis tetap dalam **Bahasa English** (misal: test plan, test case, defect, severity)
- Keputusan PASS/FAIL dan GO/NO-GO tetap dalam English

## Kontribusi

Lihat [CONTRIBUTING.md](CONTRIBUTING.md) untuk panduan kontribusi.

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
