---
id: CODE-QUAL-004
title: "Trailing Newline"
category: code-quality
severity: SUGGESTION
domains: api, web, performance, frontend
public: true
last_updated: 2026-12-06
source: Best practice, POSIX standard
---

# CODE-QUAL-004: Trailing Newline

## Description

Every text file must end with a newline character (`\n`). This is a POSIX standard and ensures consistency across different tools and platforms.

## Rationale

1. **Tool Compatibility**: Many Unix tools (cat, wc, diff, grep) expect files to end with a newline. Files without trailing newlines can cause unexpected behavior.
2. **Git Diffs**: Git shows cleaner diffs when files end with newlines. Without it, Git displays "\ No newline at end of file" warnings.
3. **Concatenation**: When concatenating files, missing trailing newlines can cause lines to merge unexpectedly.
4. **Consistency**: Standard practice in software development, especially for Unix-like systems.

## Scope

This rule applies to all text-based files:
- Markdown files (`.md`)
- Source code files (`.ts`, `.js`, `.java`, `.py`, `.go`, `.rs`, etc.)
- Configuration files (`.yml`, `.yaml`, `.json`, `.toml`, `.ini`, `.env`)
- Documentation files (`.txt`, `.rst`)
- Shell scripts (`.sh`, `.bash`)

**Exceptions:**
- Binary files (images, compiled assets)
- Auto-generated files (lock files, build artifacts)
- Minified files (`.min.js`, `.min.css`)

## Examples

### Good

```typescript
// ✅ File ends with newline
const greeting = "Hello, World!";
console.log(greeting);
// ← newline here
```

```markdown
# README

This is a markdown file.
// ← newline here
```

### Bad

```typescript
// ❌ File ends without newline
const greeting = "Hello, World!";
console.log(greeting);// ← no newline
```

```markdown
# README

This is a markdown file.// ← no newline
```

## Enforcement

### Manual Review

During code review, check that all text files end with a newline. Most modern editors can be configured to automatically add trailing newlines.

### Automated Check

Use linters or pre-commit hooks to enforce trailing newlines:

**ESLint (JavaScript/TypeScript):**
```json
{
  "rules": {
    "eol-last": ["error", "always"]
  }
}
```

**Prettier:**
```json
{
  "endOfLine": "lf"
}
```

**EditorConfig:**
```ini
[*]
insert_final_newline = true
```

**Git pre-commit hook:**
```bash
#!/bin/bash
# Check for files without trailing newlines
for file in $(git diff --cached --name-only --diff-filter=ACM | grep -E '\.(md|ts|js|java|py|yml|yaml|json)$'); do
  if [ -n "$(tail -c1 "$file")" ]; then
    echo "Error: $file does not end with a newline"
    exit 1
  fi
done
```

## Severity

**SUGGESTION** — This is a cosmetic/formatting issue that improves consistency but does not affect functionality.

## Related Rules

- [CODE-QUAL-001: Centralized Configuration](centralized-config.md)
- [CODE-QUAL-002: DRY Principle](dry-principle.md)
- [CODE-QUAL-003: Assertion Quality](assertion-quality.md)

## References

- [POSIX Standard - Line Definition](https://pubs.opengroup.org/onlinepubs/9699919799/basedefs/V1_chap03.html#tag_03_206)
- [Why files should end with a newline](https://stackoverflow.com/questions/729692/why-should-text-files-end-with-a-newline)
