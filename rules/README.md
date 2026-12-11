# QA Agent Skills — Rules

Single source of truth untuk aturan QA automation. Semua consumer (AI review, code generation, CI) membaca dari sini.

## Struktur

```
rules/
├── qa-generation/          # Aturan generate test (API, Web, Performance)
├── commit-versioning/      # Conventional commit + version bump
├── review-checklist/       # R1-R21 review policy + evidence requirements
├── scenario-generation/    # Generate skenario + PRD review (gerbang sebelum publish QATM)
├── code-quality/           # Centralized config, DRY, assertion quality, trailing newline
├── automation-contract/    # Execution tags, environment config
├── security-privacy/       # Input validation, auth, authorization, data protection, API security
├── frontend-stack/         # Component structure, state management, accessibility, performance, security
└── product-rules/          # Business logic, data integrity, UX, integration patterns
```

## Daftar Rule

Total: **51 rule** dalam **27 file**

### Review Policy (26 rule)
- `review-checklist/r01-r21-review-policy.md` — R1 sampai R26 (severity guidance untuk AI reviewer, termasuk R22-English content, R23-Error handling, R24-Schema validation, R25-Test data management, R26-SQL injection prevention)
- `review-checklist/review-scope.md` — REVIEW-SCOPE (AI review hanya review current diff)

### Code Quality (4 rule)
- `code-quality/centralized-config.md` — CODE-QUAL-001
- `code-quality/dry-principle.md` — CODE-QUAL-002
- `code-quality/assertion-quality.md` — CODE-QUAL-003
- `code-quality/trailing-newline.md` — CODE-QUAL-004 (POSIX standard, trailing newline di akhir file)

### Automation Contract (2 rule)
- `automation-contract/execution-tags.md` — AUTO-CONT-001
- `automation-contract/environment-config.md` — AUTO-CONT-002

### Commit Versioning (1 rule)
- `commit-versioning/conventional-commit.md` — COMMIT-001

### QA Generation (2 rule)
- `qa-generation/api-test-generation.md` — QA-GEN-001
- `qa-generation/test-case-standards.md` — QA-GEN-002

### Scenario Generation (2 rule)
- `scenario-generation/scenario-development-standards.md` — SCENARIO-GEN-001
- `scenario-generation/prd-review-guidelines.md` — SCENARIO-GEN-002

### Security & Privacy (5 rule)
- `security-privacy/input-validation.md` — QA-SEC-001
- `security-privacy/authentication.md` — QA-SEC-002
- `security-privacy/authorization.md` — QA-SEC-003
- `security-privacy/data-protection.md` — QA-SEC-004
- `security-privacy/api-security.md` — QA-SEC-005

### Frontend Stack (5 rule)
- `frontend-stack/component-structure.md` — QA-FE-001
- `frontend-stack/state-management.md` — QA-FE-002
- `frontend-stack/accessibility.md` — QA-FE-003
- `frontend-stack/performance.md` — QA-FE-004
- `frontend-stack/security.md` — QA-FE-005

### Product Rules (4 rule)
- `product-rules/business-logic.md` — QA-PRD-001
- `product-rules/data-integrity.md` — QA-PRD-002
- `product-rules/user-experience.md` — QA-PRD-003
- `product-rules/integration-patterns.md` — QA-PRD-004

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
