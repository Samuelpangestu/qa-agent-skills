---
id: COMMIT-001
title: "Conventional Commit & Version Bump"
category: commit-versioning
severity: WARNING
domains: api, web
public: true
last_updated: 2026-12-03
source: api-test-core/README.md
---

# COMMIT-001: Conventional Commit & Version Bump

## Deskripsi

Semua commit harus mengikuti format conventional commit untuk menentukan version bump otomatis. Pipeline CI/CD hanya berjalan saat merge ke `main`.

## Kapan Berlaku

- Setiap commit ke branch `feat/`, `fix/`, `hotfix/`, `refactor/`, `docs/`, `chore/`, `ai-prompt/`
- Setiap PR ke `main`

## Cara Patuh

### 1. Format Commit Message

```
<type>(<scope>): <description>

[optional body]

[optional footer(s)]
```

**Contoh:**
```
feat(auth): add token refresh mechanism

Implement automatic token refresh when expired.
Uses refresh token from environment config.

Closes #123
```

### 2. Type Mapping ke Version Bump

| Commit Keyword / Pattern | Level | Target |
|-------------------------|-------|--------|
| `BREAKING CHANGE` atau `!:` | **MAJOR** | `x.0.0` |
| `feat` | **MINOR** | `0.x.0` |
| `fix` | **PATCH** | `0.0.x` |
| `Merge pull request` (dari branch `feat/` / `feature/`) | **MINOR** | `0.x.0` |
| `Merge pull request` (dari branch `fix/` / `hotfix/`) | **PATCH** | `0.0.x` |
| `Merge pull request` (dari branch `ai-prompt/` atau prefix `ai-prompt`) | - | ❌ Skip |
| `docs` / `chore` / `refactor` / lainnya | - | ❌ Skip |

### 3. Merge Commit Handling

Jika commit message adalah default merge dari GitHub (`Merge pull request #...`), pipeline akan cek nama source branch:
- Branch `feat/` atau `feature/` → **MINOR**
- Branch `fix/`, `bugfix/`, atau `hotfix/` → **PATCH**
- Branch dengan prefix `ai-prompt` → **Skip release/version bump**
- Others → **PATCH** (fallback)

### 4. Branching Standard

| Branch Prefix | Purpose | Version Intent | Example |
|----------------|---------|----------------|---------|
| `feat/` atau `feature/` | New backward-compatible capability | MINOR | `feat/token-refresh` |
| `fix/`, `bugfix/`, atau `hotfix/` | Bug fix | PATCH | `fix/request-timeout` |
| `refactor/` | Internal restructuring without behavior change | Skip by title, unless release intent says otherwise | `refactor/env-config` |
| `docs/` atau `chore/` | Documentation, CI, maintenance | Skip | `chore/update-ci` |
| `ai-prompt/` | AI review prompt/config only | Skip | `ai-prompt/update-review-guidance` |

### 5. PR Standard

- Semua perubahan harus melalui PR ke `main`
- PR title harus mengikuti conventional commit format: `<type>(<scope>): <description>`
- Source branch intent harus match PR title intent, terutama `feat/` vs `fix/`
- PR description harus include:
  - Impact
  - Affected consumers/scenarios
  - Latest test evidence
- CI otomatis menjalankan static checks dan mengirim notifikasi Google Chat
- Jika CI gagal, PR menjadi draft
- PR hanya bisa di-merge setelah review & approval

### 6. Checklist Before Merge

- [ ] PR title mengikuti conventional commit format
- [ ] Branch prefix match release intent
- [ ] Static checks pass
- [ ] AI review tidak ada unresolved blocker
- [ ] PR description includes latest test evidence atau alasan jelas kenapa test execution tidak applicable
- [ ] Consumer impact didokumentasikan saat shared core behavior berubah

## Contoh

### ❌ Tidak Patuh

```bash
# Commit message tidak jelas
git commit -m "update code"

# Branch name tidak match dengan perubahan
git checkout -b docs/fix-auth-bug

# PR title tidak conventional
"Fix some stuff"
```

### ✅ Patuh

```bash
# Conventional commit dengan scope
git commit -m "fix(auth): handle expired token gracefully"

# Branch name match dengan intent
git checkout -b feat/add-token-refresh

# Breaking change dengan footer
git commit -m "feat(api): change response format

BREAKING CHANGE: response now uses camelCase instead of snake_case

Closes #456"

# PR title conventional
"feat(auth): add automatic token refresh mechanism"
```

## Severity

- **WARNING**: Commit message tidak mengikuti conventional commit format
- **WARNING**: Branch prefix tidak match dengan perubahan
- **WARNING**: PR title tidak conventional
- **BLOCKER**: Breaking change tidak didokumentasikan dengan `BREAKING CHANGE` footer

## Referensi

- [Conventional Commits](https://www.conventionalcommits.org/)
- [api-test-core README](https://github.com/peruri-qa/api-test-core/blob/main/README.md)
- [web-test-core README](https://github.com/peruri-qa/web-test-core/blob/main/README.md)
