# Contributing to QA Agent Skills

Terima kasih atas minat Anda untuk berkontribusi! Repo ini berisi skill AI agent untuk QA yang dipakai oleh tim QA INADigital dan komunitas yang lebih luas.

## Cara Berkontribusi

### 1. Fork dan Clone

```bash
git clone https://github.com/Samuelpangestu/qa-agent-skills.git
cd qa-agent-skills
```

### 2. Buat Branch Baru

```bash
git checkout -b feature/nama-fitur-atau-perbaikan
```

### 3. Buat atau Perbaiki Skill

- Skill baru: buat folder di `skills/<nama-skill>/SKILL.md`
- Perbaikan: edit SKILL.md yang existing
- Contoh: tambahkan di `examples/<nama-skill>/`

### 4. Ikuti Format SKILL.md

Setiap SKILL.md harus memiliki:

```markdown
---
name: nama-skill
description: Deskripsi satu kalimat kapan skill ini dipakai
---

# Judul Skill

## Kapan Dipakai
...

## Input yang Dibutuhkan
...

## Langkah Kerja
...

## Output yang Diharapkan
...

## Cara Verifikasi
...

## Batasan
...

## Format Laporan Akhir
...

## References
...
```

### 5. Bahasa

- **Bahasa Indonesia** untuk konten utama
- Istilah teknis dalam **Bahasa English** (test plan, test case, defect, severity, dll)
- Keputusan PASS/FAIL dan GO/NO-GO tetap English

### 6. Link Dinamis

- JANGAN menyalin isi template ke SKILL.md
- Tunjuk template lewat link ke `docs/LINKS.md` atau URL raw GitHub
- Bila menambah referensi template, update `docs/LINKS.md`

### 7. Contoh

- Gunakan **placeholder template** (`[Nama Proyek]`, `[Nama Modul]`, dll)
- JANGAN pakai nama proyek fiktif
- Contoh harus konsisten dengan template sumbernya

### 8. Commit dan Push

```bash
git add .
git commit -m "feat: tambah skill nama-skill"
git push origin feature/nama-fitur-atau-perbaikan
```

### 9. Buat Pull Request

- Jelaskan perubahan yang dibuat
- Sebutkan skill mana yang ditambah/diperbaiki
- Pastikan semua link berfungsi (jalankan `scripts/check-links.sh`)

## Checklist Sebelum PR

- [ ] SKILL.md memiliki frontmatter `name` dan `description`
- [ ] Bahasa Indonesia primary, istilah teknis English
- [ ] Link ke template memakai link dinamis (bukan salinan isi)
- [ ] Contoh memakai placeholder (tanpa proyek fiktif)
- [ ] Tidak ada secret/kredensial/akun nyata
- [ ] `scripts/check-links.sh` berjalan sukses
- [ ] README sudah diupdate bila ada skill baru

## Pertanyaan?

Buka issue di repo ini atau hubungi maintainer.
