# QA Agent Skills — Rules

Single source of truth untuk aturan QA automation. Semua consumer (AI review, code generation, CI) membaca dari sini.

## Struktur

```
rules/
├── qa-generation/          # Aturan generate test (API, Web, Performance)
├── commit-versioning/      # Conventional commit + version bump
├── review-checklist/       # R1-R21 review policy + evidence requirements
├── scenario-generation/    # Generate skenario + PRD review (gerbang sebelum publish QATM)
├── code-quality/           # Centralized config, DRY, assertion quality
└── automation-contract/    # Execution tags, environment config
```

## Format File Aturan

Setiap file aturan memakai format Markdown dengan YAML frontmatter:

```yaml
---
id: RULE-ID
title: Judul Aturan
category: qa-generation | commit-versioning | review-checklist | scenario-generation | code-quality | automation-contract
severity: BLOCKER | WARNING | SUGGESTION | INFO
domains: api | web | performance | all
public: true | false
last_updated: YYYY-MM-DD
source: PromptBuilder.java | ai_mr_api_automation_prompt.md | manual
---
```

## Cara Pakai

### Untuk AI Review
- Baca `review-checklist/r01-r21-review-policy.md` untuk severity dan kriteria
- Baca `qa-generation/` untuk aturan spesifik domain (API/Web/Performance)
- Baca `automation-contract/` untuk validasi execution tags

### Untuk Code Generation
- Baca `qa-generation/` untuk aturan generate test
- Baca `commit-versioning/` untuk format commit message
- Baca `scenario-generation/` untuk generate skenario dari PRD

### Untuk CI/CD
- Baca `automation-contract/` untuk validasi execution tags
- Baca `commit-versioning/` untuk validasi commit message

## Versioning

Rules memakai versioning semver terpisah dari repo:
- MAJOR: perubahan breaking (hapus/ubah aturan existing)
- MINOR: tambah aturan baru
- PATCH: koreksi typo/klarifikasi

Lihat `CHANGELOG.md` untuk riwayat perubahan.

## Kontribusi

1. Buat aturan baru di domain yang sesuai
2. Update `CHANGELOG.md`
3. Pastikan aturan aman-publik (tidak ada nama produk internal, kredensial, data nyata)
4. Submit PR untuk review

## Sumber Kanonik

- API test: `peruri-qa/api-test-core` (GitHub)
- Web test: `peruri-qa/web-test-core` (GitHub)
- QA Platform: `qa/website-internal/qa-engineering-productivity-platform` (GitLab internal)
