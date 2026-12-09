# Versioning Policy

**Repo:** qa-agent-skills  
**Current:** v1.0.0 (tag v1.0.0@7272423)  

---

## SemVer (Semantic Versioning)

Repo follows [SemVer 2.0.0](https://semver.org/spec/v2.0.0.html): `MAJOR.MINOR.PATCH`

| Bump | Trigger |
|------|---------|
| **MAJOR** | Breaking change in consumer-facing paths (skills/, rules/, prompts/), removed skill, changed rule IDs, or incompatible consumer pin upgrade |
| **MINOR** | New skill added, new rule domain, new template, new script — backward compatible |
| **PATCH** | Doc fix, link fix, typo, report update, non-breaking clarification |

---

## Version Sources (Single Source of Truth)

| Source | Tracks | Sync |
|--------|--------|------|
| **Git tag** (`git tag -l v*`) | Repo release version | Authoritative |
| **plugins/plugin.json** | Per-skill version + repo version | Must match tag |
| **rules/CHANGELOG.md** | Rule-level version (independent cadence) | Rules can version independently |
| **CHANGELOG.md** (root) | Repo-level changelog | Matches tag |
| **SKILL.md** (per skill) | No version field; version lives in plugin.json | N/A |

### Version Consistency Rules

1. `plugin.json` top-level `version` must equal the latest git tag
2. `plugin.json` per-skill `version` tracks the skill's own version (may differ from repo tag)
3. `rules/CHANGELOG.md` versioning is independent — rules can be added/changed without a repo tag
4. Tag creation requires Samuel/Pingu approval

---

## Release Checklist

- [ ] All 11 skills listed in plugin.json
- [ ] `plugin.json` top-level version matches intended tag
- [ ] `CHANGELOG.md` (root) updated with new version section
- [ ] `rules/CHANGELOG.md` updated if rules changed
- [ ] `scripts/validate-repo.sh` passes
- [ ] `scripts/check-links.sh` passes (external links resolve)
- [ ] CI workflow `no-internal-content.yml` passes
- [ ] Consumer 501/281 pins updated if breaking change
- [ ] Confluence parent page updated with new tag
- [ ] Git tag created: `git tag -a vX.Y.Z -m "vX.Y.Z" && git push origin vX.Y.Z`

---

## Consumer Pin

Consumers pin to a specific tag in their CI/agent config:

| Consumer | Repo | Pin Field |
|----------|------|-----------|
| 501 | inadigital-web-test-automation-playwright | `QA_RULES_REF` |
| 281 | api-test-automation | `QA_RULES_REF` |

**Current pin:** v1.0.0 (@ 7272423)

Pin upgrade requires:
1. MR in consumer repo changing `QA_RULES_REF`  
2. AI review pass (qa-agent-skills@target-version loaded)
3. Samuel/Pingu approval
4. Merge

---

## Skill Version vs Repo Version

Example: repo tag v1.0.0, but qa-skills-testing is v1.1.0 in plugin.json.  
This means the skill had a MINOR update independent of the repo release cycle.  
The skill's own CHANGELOG (if any) tracks that independently.

---

## Historical Tags

| Tag | Date | Notes |
|-----|------|-------|
| v1.0.0 | 2026-12-09 | Phase 1 CLEAR, 11 skills, consumers pinned |
| v0.7.0 | 2026-12-07 | ai-review-compliance, 47 rules |
| v0.6.0 | 2026-12-06 | Initial 6 skills |
| v0.5.0 | 2026-12-05 | Repo bootstrap |
| v0.4.0 | 2026-12-04 | Security/privacy rules |
| v0.3.0 | 2026-12-03 | QA-GEN-002, REVIEW-SCOPE |
| v0.2.0 | 2026-12-03 | Magic-string fix |
| v0.1.0 | 2026-12-03 | Initial rules release |
