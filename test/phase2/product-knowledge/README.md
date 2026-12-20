# Product Knowledge — Phase 2

Executable contract test:

```bash
python3 test/phase2/product-knowledge/test_product_knowledge_skill.py
```

Current automated contract: **5/5 OK** (one skill contract check and four
negative mutation checks). The metadata contract now requires the existing
Samuel-validated PASS, validator, and validation date, rather than the obsolete
PARTIAL/no-validator state. Skill metadata remains unchanged.

The `.md` files under `positive/`, `negative/`, and `edge/` are scenario fixtures for
manual review. They are not a pass/fail suite; `test_product_knowledge_skill.py` is the
automated evidence.

Current skill: `skills/product-knowledge/SKILL.md` v1.1.1, priority P2,
PASS, validated by Samuel on 13 December 2026. Repository total: **12/12 PASS**,
following Samuel's qa-skills-testing validation on 19 December at 12:05 WIB.
Contract results verify repository consistency; they do not establish new
execution or organic-review evidence.

Fixture identities and issue keys are synthetic. URLs use `example.com` or the
`example` repository namespace. Credential literals in positive cases are
nonfunctional markers that preserve the intentional hardcoding scenario; these
files must not be run against a live service.
