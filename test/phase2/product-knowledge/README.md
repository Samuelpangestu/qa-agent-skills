# Product Knowledge — Phase 2

Executable contract test:

```bash
python3 test/phase2/product-knowledge/test_product_knowledge_skill.py
```

Historical Phase 2 result: **5/5 OK** (1 positive contract check + 4 negative
mutation checks). At baseline `8122307`, the suite reports **4/5 OK**: its
metadata contract still requires `status: PARTIAL` and no `validated_by`, while
the skill metadata has since changed. This fixture cleanup does not change the
contract or decide Samuel's validation milestone.

The `.md` files under `positive/`, `negative/`, and `edge/` are scenario fixtures for
manual review. They are not a pass/fail suite; `test_product_knowledge_skill.py` is the
automated evidence.

Phase 2 review status: `PARTIAL`, priority `P2`, ready for Samuel validation.
For current metadata, read `skills/product-knowledge/SKILL.md`; the historical
Phase 2 result above is not a current skill validation verdict.

Fixture identities and issue keys are synthetic. URLs use `example.com` or the
`example` repository namespace. Credential literals in positive cases are
nonfunctional markers that preserve the intentional hardcoding scenario; these
files must not be run against a live service.
