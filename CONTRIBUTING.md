# Contributing to QA Agent Skills

This repository contains QA agent skills for INADigital and the wider community.

## Contribution workflow

1. Fork and clone the repository.
2. Create a feature or fix branch.
3. Add or update `skills/<skill-name>/SKILL.md`; put examples under `examples/<skill-name>/`.
4. Include `name` and `description` frontmatter, then document when to use the skill, inputs, workflow, outputs, verification, limitations, final report format, and references.
5. Check links with `scripts/check-links.sh`, review the diff, commit, push, and open a pull request describing the affected skills and validation.

## Language policy

English is the primary language for new and updated repository documentation,
skills, contribution guidance, and examples. Preserve exact source quotations,
product UI labels, and domain terms when translation would change their meaning.
PASS/FAIL and GO/NO-GO decisions use English. Existing historical records retain
their original wording; this policy does not require a bulk translation.

Samuel approved this policy on 20 December 2026 at 16:51 WIB.

## Templates and examples

Link to templates through `docs/LINKS.md` or their raw GitHub URLs instead of
copying template contents into skills. Update `docs/LINKS.md` when adding a
reference. Use placeholders such as `[Project Name]` and `[Module Name]`, and
keep examples consistent with their source templates. Never include real
secrets, credentials, or accounts.

## Pull request checklist

- [ ] Skill frontmatter includes `name` and `description`.
- [ ] Primary content is English, with source-specific wording preserved where needed.
- [ ] Template references use links, and examples use placeholders.
- [ ] No real secrets, credentials, or accounts are included.
- [ ] `scripts/check-links.sh` succeeds.
- [ ] README is updated when adding a skill.

Open an issue for questions.
