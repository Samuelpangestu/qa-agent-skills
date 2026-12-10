---
name: product-knowledge
description: Panduan untuk menyusun, memelihara, dan menempatkan dokumentasi product knowledge produk-produk QA/Peruri di Confluence. Gunakan saat mengumpulkan informasi produk, membuat dokumen baru, memperbarui dokumen yang ada, atau mencari product knowledge yang sudah ada.
version: 1.1.0
author: QA Platform Team
last_updated: 2026-12-07
status: Belum divalidasi Samuel
priority: Belum ditentukan
validated_by: Samuel
---

# Product Knowledge Documentation

Skill ini memandu agent untuk mengumpulkan, menyusun, memperbarui, dan menempatkan product knowledge agar mudah ditemukan, memiliki sumber yang jelas, serta sesuai struktur Confluence Quality Assurance.

## Kapan Dipakai / Kapan Gunakan Skill Ini

- Mengumpulkan informasi tentang produk/proyek QA
- Membuat dokumen product knowledge baru
- Memperbarui dokumen product knowledge yang sudah ada
- Mencari product knowledge yang sudah ada sebelum membuat dokumen baru
- Memastikan dokumentasi mengikuti struktur dan standar Confluence QA

## Kapan TIDAK Dipakai

- Saat perlu generate test code — gunakan `qa-web-automation` atau `qa-web-automation-peruri`
- Saat perlu generate skenario QATM — gunakan `qatm-content-generator`
- Saat perlu membuat Test Plan atau laporan test — gunakan `test-plan-doc` atau `test-reporting`
- Saat perlu review code compliance — gunakan `ai-review-compliance`

## Prinsip Utama

1. **Satu topik, satu halaman utama** — mudah ditemukan, tidak ada duplikasi
2. **Sumber jelas** — tautkan Jira, PRD, commit, dan evidence
3. **Fakta vs rencana** — bedakan dengan tegas, jangan mengarang
4. **Keamanan** — jangan cantumkan credential, token, OTP, data pelanggan
5. **Verifikasi struktur** — panduan dan folder dapat berubah, selalu periksa terbaru
6. **Visual wajib** — setiap dokumen HARUS punya diagram/visual/matriks. Teks saja tidak cukup. Pembaca harus bisa memahami arsitektur, alur, dan hubungan antar komponen dari visual tanpa membaca semua teks. Dokumen tanpa diagram/visual dianggap BELUM SELESAI.

## Langkah Kerja

1. **Cari Dokumen Existing** — Cek Confluence untuk duplikasi atau halaman terkait
2. **Pilih Folder** — Tentukan lokasi berdasarkan jenis konten (Standards, Products, Test Results, dll)
3. **Kumpulkan Informasi** — PRD, Jira, commit history, diagram arsitektur
4. **Buat Diagram/Visual** — Wajib ada minimal 1 diagram (archify, mermaid, atau gambar)
5. **Tulis Dokumen** — Ikuti template yang sesuai (Product Overview, Feature, Integration)
6. **Verifikasi Struktur** — Pastikan 7 field minimum terpenuhi
7. **Tambahkan Referensi** — Link ke Jira, PRD, commit, dan evidence
8. **Laporkan** — Beritahu tim bahwa dokumentasi sudah siap

## Alur Wajib Sebelum Membuat Halaman

### 1. Cari Dokumen yang Sudah Ada

**Sebelum membuat dokumen baru, WAJIB mencari:**

```
Langkah pencarian:
1. Cari judul, sinonim, nama produk, fitur, dan nomor Jira di space Confluence
2. Periksa isi dan parent halaman kandidat, termasuk arsip bila relevan
3. Jika halaman yang sama sudah ada:
   - Perbarui halaman itu, atau
   - Tambahkan bagian dan tautan, atau
   - Buat halaman anak bila topik memerlukan dokumen mandiri
4. Hindari duplikasi lintas folder
```

**Contoh pencarian:**
- Nama produk: "QA Platform", "Speed Agent", "Automation Portal"
- Fitur: "AI Review", "Test Generator", "Execution Dashboard"
- Nomor Jira: "TEST-3452", "TEST-7409"
- Sinonim: "dokumentasi produk", "panduan agent", "product knowledge"

### 2. Pilih Folder Berdasarkan Jenis Konten

**Peta penempatan (VERIFIKASI TERBARU sebelum memilih):**

| Folder | Jenis Konten | Contoh |
|--------|--------------|--------|
| **Standards & Templates** | Standar lintas produk, guideline, template, referensi reusable | Guidelines, Template, Skills |
| **Products & Projects** | Informasi produk/proyek, dokumentasi aplikasi, timeline | App Information, cabang produk |
| **Test Results & Reviews** | Hasil pelaksanaan, laporan, analisis, review pengujian | Test Result, Test Result Review |
| **Releases, Incidents & Support** | Deployment, release, RCA insiden, troubleshooting | Deployment, RCA |
| **Team Knowledge & Improvement** | Lesson learned, retrospective, sharing session, meeting notes, research | Lesson Learned, Meeting Notes |

**Aturan klasifikasi:**
- Dokumen spesifik produk → cabang produk yang tepat
- SOP dan standar lintas tim → Standards & Templates terlebih dahulu
- Lesson learned → Team Knowledge & Improvement
- Hasil tes dan report → Test Results & Reviews
- Rilis dan insiden → Releases, Incidents & Support
- Dokumen QA Platform → telusuri Products & Projects, tautkan epic TEST-3452

### 3. Periksa Parent dan Subfolder

**Sebelum memilih parent:**
- Periksa subfolder yang paling spesifik
- Jangan menaruh dokumen biasa di root space
- Baca isi dan batas akses parent
- Ikuti instruksi space dan aturan organisasi
- Jangan memperluas akses atau memindahkan konten massal tanpa instruksi

### 4. Jika Ambigu, Minta Arahan

Jika pilihan masih ambigu:
- Periksa index/halaman terkait dan owner
- Jika tidak dapat dipastikan, **minta arahan pemilik**
- **Jangan menebak atau membuat folder paralel**

## Informasi yang Harus Dikumpulkan

Saat menyusun product knowledge, kumpulkan informasi berikut:

### Identitas dan Tujuan
- [ ] Nama produk/proyek
- [ ] Tujuan produk (mengapa produk ini ada)
- [ ] Audiens target (siapa yang menggunakan)
- [ ] Owner/PIC (jika diketahui)

### Konteks Bisnis
- [ ] Masalah yang diselesaikan
- [ ] Value proposition
- [ ] Stakeholder terkait
- [ ] Prioritas dan timeline

### Fitur dan Kapabilitas
- [ ] Daftar fitur utama
- [ ] Fungsionalitas inti
- [ ] Integrasi dengan sistem lain
- [ ] Limitasi dan constraint

### Arsitektur dan Teknis
- [ ] Stack teknologi
- [ ] Environment (staging, production)
- [ ] Dependency eksternal
- [ ] Konfigurasi penting

### Alur Utama
- [ ] User journey / workflow utama
- [ ] Aktor/role yang terlibat
- [ ] Decision points
- [ ] Error handling

### Data dan State
- [ ] Model data utama
- [ ] State transitions
- [ ] Data flow
- [ ] Storage dan persistence

### Risiko dan Mitigasi
- [ ] Risiko teknis
- [ ] Risiko bisnis
- [ ] Mitigasi yang sudah ada
- [ ] Known issues

### Cakupan QA
- [ ] Test coverage saat ini
- [ ] Test strategy
- [ ] Environment testing
- [ ] Test data requirements

### Sumber dan Evidence
- [ ] Tautan Jira (epic, story, task)
- [ ] Tautan PRD/dokumen requirements
- [ ] Tautan repository/code
- [ ] Tautan deployment
- [ ] Tautan test results
- [ ] Tanggal dan versi informasi
- [ ] Status informasi (Draft, In Review, Approved, Archived)

## Diagram & Visual Wajib

Setiap dokumen product knowledge **WAJIB** menyertakan diagram/visual/matriks yang relevan. Teks saja tidak cukup — pembaca harus bisa memahami arsitektur, alur, dan hubungan antar komponen dari visual.

### Pemetaan Diagram per Jenis Dokumen

| Jenis Dokumen | Diagram WAJIB (minimal) | Matriks WAJIB (tabel Confluence) |
|---|---|---|
| Product Overview | 1. Architecture diagram (komponen + integrasi + boundary) 2. User journey / flowchart alur utama | Capability matrix (fitur × status/pemilik) |
| Feature Documentation | 1. Workflow flowchart ATAU sequence diagram alur fitur | Input/Output matrix + Error matrix |
| Integration Documentation | 1. Dataflow diagram (sistem A → B, format, protokol) 2. Sequence diagram 1 alur representatif | Endpoint matrix (method, URL, auth, rate limit) |
| Test Report / Review | 1. Test coverage visual (tabel + chart sederhana bila ada data) | Hasil test matrix (kasus × status) |
| RCA / Incident | 1. Timeline kejadian 2. Cause-effect / fishbone sederhana | Dampak matrix |

### Aturan Diagram

- Setiap diagram **HARUS** punya judul + sumber data (dari mana faktanya: repo, Jira, observasi) + tanggal
- **JANGAN** gambar diagram dari tebakan. Bila fakta arsitektur/alur belum terverifikasi, tulis "belum terverifikasi — diagram menyusul" dan JANGAN mengarang node/relasi
- Bila satu halaman butuh >3 diagram, pisahkan diagram detail ke halaman anak dan tautkan

### Alat Pembuat Diagram

**Utama — Archify** (repo trending tt-a1i/archify, Apache-2.0). Menghasilkan diagram tervalidasi (architecture, workflow, sequence, dataflow, lifecycle, ERD, class, tree, timeline, waterfall) sebagai HTML standalone + export gambar (PNG/SVG/WebM).
- Skill Archify tersedia di `~/.agents/skills/archify/SKILL.md`
- Jalankan `node bin/archify.mjs finalize <type> <candidate.json> <output.html> --quality showcase --json`
- **WAJIB** lolos validasi Archify (finalize) sebelum diagram dipakai
- Export ke PNG/SVG, lalu lampirkan (attach) ke halaman Confluence sebagai gambar — Confluence TIDAK bisa menampilkan HTML standalone Archify secara langsung

**Fallback — Mermaid.** Untuk diagram sederhana yang harus tetap bisa diedit di Confluence, tulis Mermaid (flowchart, sequenceDiagram, erDiagram, stateDiagram, classDiagram) dalam blok kode Mermaid di halaman (makro Mermaid Confluence merendernya). Pakai Mermaid bila diagramnya sederhana dan tim perlu mengeditnya langsung di Confluence.

**Matriks:** pakai tabel Confluence biasa (bukan gambar), supaya bisa dicari dan diedit.

## Template Dokumen Product Knowledge

### Template 1: Product Overview

```markdown
# [Nama Produk] — Overview

**Status:** Draft | In Review | Approved | Archived  
**Owner:** [Nama PIC/Team]  
**Last Updated:** YYYY-MM-DD  
**Version:** [versi jika ada]

## Tujuan

[Deskripsi singkat mengapa produk ini ada dan masalah apa yang diselesaikan]

## Audiens

[Siapa yang menggunakan produk ini]

## Fitur Utama

- Fitur 1
- Fitur 2
- Fitur 3

## Arsitektur

[Stack teknologi, integrasi, dependency]

## Alur Utama

[User journey atau workflow utama]

## Environment

- **Staging:** [URL atau akses]
- **Production:** [URL atau akses]
- **Repository:** [link repo]

## Cakupan QA

- **Test Coverage:** [persentase atau deskripsi]
- **Test Strategy:** [jenis test yang dilakukan]
- **Test Environment:** [environment yang digunakan]

## Risiko dan Known Issues

- Risiko 1
- Known issue 1

## Sumber Terkait

- **Epic Jira:** [TEST-XXXX]
- **PRD:** [link dokumen]
- **Repository:** [link repo]
- **Deployment:** [link deployment]

## Catatan

[Informasi tambahan, disclaimer, atau catatan penting]
```

### Template 2: Feature Documentation

```markdown
# [Nama Fitur] — [Nama Produk]

**Status:** Draft | In Review | Approved  
**Owner:** [Nama PIC/Team]  
**Last Updated:** YYYY-MM-DD  
**Jira:** [TEST-XXXX]

## Deskripsi

[Apa fungsi fitur ini dan mengapa diperlukan]

## User Stories

- Sebagai [role], saya ingin [aksi], sehingga [tujuan]

## Alur Kerja

1. Langkah 1
2. Langkah 2
3. Langkah 3

## Input/Output

**Input:**
- [Parameter 1]
- [Parameter 2]

**Output:**
- [Hasil 1]
- [Hasil 2]

## Validasi dan Error Handling

- **Validasi:** [aturan validasi]
- **Error:** [jenis error dan pesan]

## Dependency

- [Dependency 1]
- [Dependency 2]

## Test Coverage

- **Unit Test:** [status]
- **Integration Test:** [status]
- **E2E Test:** [status]

## Screenshots/Demo

[Screenshot atau link demo jika ada]

## Catatan

[Informasi tambahan atau limitasi]
```

### Template 3: Integration Documentation

```markdown
# Integrasi [Nama Sistem] — [Nama Produk]

**Status:** Draft | Approved  
**Owner:** [Nama PIC/Team]  
**Last Updated:** YYYY-MM-DD

## Overview

[Deskripsi integrasi dan tujuannya]

## Sistem Terkait

- **Sistem A:** [deskripsi]
- **Sistem B:** [deskripsi]

## Protokol dan Format

- **Protokol:** REST API | GraphQL | gRPC | dll
- **Format Data:** JSON | XML | dll
- **Authentication:** [metode auth]

## Endpoint

### Endpoint 1

**Method:** POST  
**URL:** `/api/v1/endpoint`  
**Deskripsi:** [fungsi endpoint]

**Request:**
```json
{
  "field1": "value1",
  "field2": "value2"
}
```

**Response:**
```json
{
  "status": "success",
  "data": {}
}
```

## Error Codes

| Code | Message | Description |
|------|---------|-------------|
| 400 | Bad Request | [deskripsi] |
| 401 | Unauthorized | [deskripsi] |
| 500 | Internal Error | [deskripsi] |

## Rate Limiting

- [Limit per menit/jam]
- [Quota per user]

## Testing

- **Test Environment:** [environment]
- **Test Data:** [cara mendapatkan test data]
- **Test Cases:** [link test cases]

## Troubleshooting

[Common issues dan solusinya]

## Catatan

[Informasi tambahan atau limitasi]
```

## Aturan Penulisan

### Penamaan Halaman

**Pola yang benar:**
- ✅ `[QA Platform] Panduan AI Speed Agent`
- ✅ `[Nama Produk] Laporan Performance Test — 2026-12-07`
- ✅ `[Automation Portal] API Integration Guide`

**Hindari:**
- ❌ Judul generik seperti "Dokumentasi" atau "Info"
- ❌ Nomor acak seperti "Doc 123"
- ❌ Salinan bertanda "final" berulang

### Isi Minimum Setiap Dokumen

Setiap dokumen **WAJIB** mencantumkan:

1. **Tujuan** — mengapa dokumen ini ada
2. **Cakupan** — apa yang dibahas dan tidak dibahas
3. **Audiens** — siapa yang seharusnya membaca
4. **Owner/PIC** — jika diketahui
5. **Status** — Draft, In Review, Approved, Archived
6. **Tanggal pembaruan** — kapan terakhir diupdate
7. **Tautan sumber/Jira** — referensi dan evidence

### Evidence dan Verifikasi

**Untuk implementasi dan pengujian:**
- ✅ Sertakan versi/commit
- ✅ Sertakan environment
- ✅ Sertakan langkah atau cakupan
- ✅ Sertakan waktu eksekusi
- ✅ Sertakan hasil pass/fail/blocked
- ✅ Sertakan keterbatasan
- ✅ Tautkan ke artefak/evidence
- ❌ Jika tidak tersedia, tulis "belum diverifikasi"

**Untuk rencana/keputusan:**
- ✅ Pisahkan rencana dari keputusan yang telah disetujui
- ✅ Sertakan tindakan dan penanggung jawab
- ✅ Sertakan tindak lanjut
- ❌ Jangan mengubah inferensi menjadi keputusan

**Untuk meeting/laporan berkala:**
- ✅ Sertakan tanggal dan konteks
- ✅ Perbarui indeks induk bila tersedia
- ✅ Ikuti label dan template yang sudah berlaku

### Keamanan dan Privasi

**JANGAN cantumkan:**
- ❌ Password
- ❌ Token
- ❌ OTP
- ❌ Service account key
- ❌ Data pelanggan
- ❌ Informasi sensitif lainnya

**Gunakan:**
- ✅ Referensi aman (link ke vault/secret manager)
- ✅ Ringkasan yang disanitasi
- ✅ Contoh data dummy
- ✅ Patuhi klasifikasi dan akses organisasi

### Membedakan Fakta dan Inferensi

**Fakta (dengan evidence):**
- ✅ "Commit abc123 di-deploy ke staging pada 2026-12-07 10:00 WIB"
- ✅ "Test suite X memiliki 95% coverage"
- ✅ "API endpoint /users mengembalikan 200 OK"

**Rencana (belum terjadi):**
- ✅ "Rencananya fitur X akan dirilis minggu depan"
- ✅ "Akan ada migrasi database bulan depan"

**Inferensi (kesimpulan dari data):**
- ✅ "Berdasarkan log, kemungkinan ada memory leak"
- ⚠️ Tandai dengan jelas bahwa ini inferensi, bukan fakta

**Dilarang:**
- ❌ Mengarang status, tanggal, PIC, angka KPI
- ❌ Menyatakan pass/rilis tanpa evidence
- ❌ Mengubah inferensi menjadi keputusan

## Memperbarui Dokumen yang Ada

### Sebelum Mengubah

1. **Baca versi terbaru** — jangan menimpa pekerjaan orang lain
2. **Pertahankan informasi yang masih relevan** — jangan hapus tanpa alasan
3. **Jelaskan perubahan** — gunakan version control atau changelog
4. **Hormati kontributor lain** — jangan hapus lampiran/komentar tanpa diminta

### Saat Mengubah

1. **Satu sumber utama** — jangan buat salinan yang harus disinkronkan
2. **Riwayat perubahan** — catat apa yang berubah dan mengapa
3. **Kontribusi orang lain** — pertahankan dan hormati
4. **Verifikasi setelah mengubah** — buka kembali halaman dan pastikan isi serta tautan terbaca

### Setelah Mengubah

1. **Laporkan:**
   - URL halaman
   - Lokasi (parent folder)
   - Perubahan yang dibuat
   - Bagian yang belum terverifikasi
   - Tautan ke evidence jika ada

## Pemeriksaan Sebelum Selesai

**Checklist akhir:**

- [ ] Parent dan tautan sesuai
- [ ] Judul unik dan deskripsi mudah ditemukan
- [ ] Cakupan, status, owner, tanggal sudah diisi
- [ ] Environment serta bukti dan batasan sudah dicantumkan
- [ ] Halaman sudah dibuka kembali dan isi serta tautan terbaca
- [ ] Tidak ada credential atau informasi sensitif
- [ ] Fakta dan inferensi sudah dibedakan dengan jelas
- [ ] Sumber dan evidence sudah ditautkan

## Keterbatasan Skill Ini

**Skill ini TIDAK:**
- ❌ Mengubah struktur folder Confluence secara otomatis
- ❌ Memindahkan atau menghapus dokumen lama tanpa otorisasi
- ❌ Mengakses dokumen yang memerlukan permission khusus
- ❌ Menjamin panduan selalu terbaru (selalu verifikasi langsung)

**Skill ini MEMBUTUHKAN:**
- ✅ Akses ke Confluence Quality Assurance space
- ✅ Permission untuk membaca dan menulis di folder yang sesuai
- ✅ Verifikasi manual struktur terbaru sebelum membuat dokumen
- ✅ Otorisasi dari pemilik untuk perubahan besar

## Detail Skill

### Siapa Pengguna

| Pengguna | Fungsi skill ini untuk mereka |
|----------|------------------------------|
| QA Engineer | Menyusun dan memperbarui dokumentasi produk yang menjadi tanggung jawabnya |
| QA Lead / PIC | Memastikan semua produk punya dokumentasi lengkap dan terstandarisasi |
| Onboarding QA baru | Mempelajari produk melalui dokumentasi yang terstruktur |
| Agent lain | Dipanggil agent lain saat perlu mencari atau membuat product knowledge |

### Input — Apa yang Dibutuhkan

| Input | Wajib/Opsional | Sumber |
|-------|---------------|--------|
| Nama produk/fitur yang akan didokumentasikan | Wajib | User |
| Akses ke Confluence QA space | Wajib | Environment agent |
| Informasi produk (tujuan, fitur, arsitektur, dll) | Wajib | Jira, repo, PRD, wawancara |
| Diagram/visual | Wajib (Prinsip 6) | Archify (`~/.agents/skills/archify/`) atau Mermaid |
| Jira epic/story terkait | Opsional — sangat disarankan | Jira |
| Repository URL | Opsional — sangat disarankan | Git provider |

### Workflow — Langkah Detail

1. **Cari existing**: cari judul, sinonim, nama produk, fitur, nomor Jira di Confluence — jangan buat duplikat
2. **Verifikasi struktur folder**: baca panduan `MULAI DI SINI` dan struktur folder terbaru di Confluence
3. **Pilih folder**: ikuti peta penempatan (Standards & Templates / Products & Projects / Test Results & Reviews / Releases, Incidents & Support / Team Knowledge & Improvement)
4. **Kumpulkan informasi**: identitas produk, konteks bisnis, fitur, arsitektur, alur utama, data, risiko, cakupan QA, sumber
5. **Buat diagram**: Archify untuk diagram kompleks (validasi `finalize`), Mermaid untuk diagram sederhana, tabel Confluence untuk matriks
6. **Tulis dokumen**: ikuti template (Product Overview / Feature Documentation / Integration Documentation)
7. **Verifikasi**: checklist akhir — parent, judul, cakupan, status, owner, tanggal, evidence, keamanan, fakta vs inferensi
8. **Laporkan**: URL halaman, lokasi, perubahan, bagian belum terverifikasi, tautan evidence

### Output — Apa yang Dihasilkan

| Output | Format |
|--------|--------|
| Halaman Confluence baru atau terupdate | Markdown Confluence |
| Diagram/visual (minimal 1 per dokumen) | PNG/SVG (Archify) atau Mermaid |
| Matriks (tabel Confluence) | Tabel Confluence biasa |
| Laporan perubahan | URL + lokasi + perubahan + bagian belum terverifikasi |

### Rule/Standar yang Ditegakkan

| Standar | Deskripsi | Sumber |
|---------|-----------|--------|
| 6 Prinsip Utama | Satu topik satu halaman, sumber jelas, fakta vs rencana, keamanan, verifikasi struktur, visual wajib | SKILL.md § Prinsip Utama |
| Aturan Penamaan | `[Nama Produk] Judul Deskriptif` | SKILL.md § Penamaan Halaman |
| Isi Minimum 7 Field | Tujuan, cakupan, audiens, owner, status, tanggal, tautan sumber | SKILL.md § Isi Minimum |
| Keamanan | NO credential, token, OTP, service account key, data pelanggan | SKILL.md § Keamanan |
| Fakta vs Inferensi | Bedakan tegas: fakta (dengan evidence), rencana (belum terjadi), inferensi (kesimpulan) | SKILL.md § Membedakan Fakta |
| Diagram Wajib | Setiap dokumen HARUS punya diagram — teks saja = BELUM SELESAI | SKILL.md § Diagram & Visual Wajib |
| Evidence untuk implementasi | Versi/commit, environment, langkah, waktu, hasil, batasan, tautan artefak | SKILL.md § Evidence |

### Contoh Hasil

**Dokumen Product Overview yang compliant:**
```markdown
# [QA Platform] Product Overview

**Status:** Approved
**Owner:** QA Platform Team
**Last Updated:** 2026-12-07

## Tujuan
Platform automation testing untuk tim QA Peruri — menyediakan AI review, test generator, dan execution dashboard.

## Audiens
QA Engineer, QA Lead, Developer yang menulis test automation

## Fitur Utama
- AI Code Review (R1-R21)
- Test Generator (API, Web, Performance)
- Execution Dashboard & Reporting

## Arsitektur
[Archify diagram: komponen + integrasi]

## Environment
- Staging: https://qa-platform.staging.peruri.digital
- Repository: https://github.com/Samuelpangestu/qa-agent-skills

## Cakupan QA
- Test Coverage: 78% (unit + integration)
- Test Strategy: Unit test per rule, integration test per skill, MR test di consumer

## Sumber Terkait
- Epic Jira: TEST-3452
- Repository: https://github.com/Samuelpangestu/qa-agent-skills
```

### Batasan

| Batasan | Keterangan |
|---------|-----------|
| Tidak mengubah struktur folder | Skill ini hanya memandu penempatan, tidak otomatis membuat/memindahkan folder |
| Tidak menghapus/memindahkan dokumen | Perlu otorisasi pemilik untuk perubahan besar |
| Tidak mengakses dokumen terbatas | Dokumen dengan permission khusus tidak bisa diakses |
| Panduan bisa berubah | Struktur folder dan aturan organisasi dapat berubah — selalu verifikasi langsung |
| Tidak mengarang | Bila informasi tidak tersedia, tulis eksplisit "belum diverifikasi" atau "[Perlu dikonfirmasi]" |

### Pemetaan ke Template & Referensi

| Komponen Skill | Template/Referensi | Lokasi |
|---------------|-------------------|--------|
| Panduan Dokumentasi QA | `MULAI DI SINI` (1315209328) | Confluence QA space |
| Epic QA Platform | TEST-3452 | Jira |
| Diagram Archify | `~/.agents/skills/archify/SKILL.md` | Local agent skills |
| Template Product Overview | § Template 1 | SKILL.md ini |
| Template Feature Documentation | § Template 2 | SKILL.md ini |
| Template Integration Documentation | § Template 3 | SKILL.md ini |
| Struktur folder | Peta penempatan 5 folder | SKILL.md § Pilih Folder |

## Referensi

- **Panduan Dokumentasi QA:** https://digitalperuri.atlassian.net/wiki/spaces/TEST/pages/1315209328/MULAI+DI+SINI+Panduan+Dokumentasi+QA
- **Epic QA Platform:** https://digitalperuri.atlassian.net/browse/TEST-3452
- **Struktur folder dapat berubah** — selalu verifikasi langsung di Confluence

## Contoh Penggunaan

### Skenario 1: Membuat Dokumen Produk Baru

```
User: "Buat dokumentasi untuk produk QA Platform"

Agent:
1. Cari "QA Platform" di Confluence → tidak menemukan dokumen overview
2. Periksa Products & Projects → ada folder App Information
3. Kumpulkan informasi:
   - Tujuan: Platform automation testing
   - Fitur: AI review, test generator, execution dashboard
   - Owner: QA Platform Team
   - Jira: TEST-3452
4. Buat halaman "[QA Platform] Product Overview" di Products & Projects/App Information
5. Isi template Product Overview dengan informasi yang dikumpulkan
6. Tambahkan tautan ke Jira, repository, deployment
7. Laporkan URL dan lokasi ke user
```

### Skenario 2: Memperbarui Dokumen yang Ada

```
User: "Update dokumentasi Speed Agent dengan fitur baru"

Agent:
1. Cari "Speed Agent" di Confluence → menemukan halaman existing
2. Baca versi terbaru → dokumentasi last updated 2026-11-15
3. Kumpulkan informasi fitur baru dari Jira dan repository
4. Update halaman existing:
   - Tambahkan bagian "Fitur Baru"
   - Update tanggal pembaruan
   - Tambahkan tautan ke Jira tiket fitur baru
5. Verifikasi halaman setelah update
6. Laporkan perubahan ke user
```

### Skenario 3: Mencari Product Knowledge

```
User: "Cari dokumentasi tentang AI Review"

Agent:
1. Cari "AI Review" di Confluence → menemukan 3 halaman
2. Daftar hasil:
   - "[QA Platform] AI Review Agent Guide" di Products & Projects
   - "AI Review Test Results — 2026-12-01" di Test Results & Reviews
   - "AI Review Integration Pattern" di Standards & Templates
3. Berikan daftar ke user dengan URL dan deskripsi singkat
4. Tanyakan apakah perlu membuat dokumen baru atau update yang existing
```

### Skenario 4: Panduan Tidak Dapat Diakses

```
User: "Buat dokumentasi produk X"

Agent:
1. Coba akses panduan dokumentasi QA → GAGAL (network error / permission denied)
2. Jelaskan keterbatasan:
   "Maaf, saya tidak dapat mengakses panduan dokumentasi QA saat ini.
    Saya tidak dapat memastikan struktur folder dan aturan terbaru.
    
    Opsi:
    1. Coba lagi nanti
    2. Berikan akses ke panduan
    3. Saya buat dokumen di lokasi yang saya ketahui, tapi perlu verifikasi manual
    
    Saya TIDAK akan mengarang lokasi atau aturan."
3. Tunggu arahan dari user
```
