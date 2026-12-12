# Product Knowledge — Phase 2

Executable contract test:

```bash
python3 test/phase2/product-knowledge/test_product_knowledge_skill.py
```

Expected result: **5/5 OK** (1 positive contract check + 4 negative mutation checks).

The `.md` files under `positive/`, `negative/`, and `edge/` are scenario fixtures for
manual review. They are not a pass/fail suite; `test_product_knowledge_skill.py` is the
automated evidence.

Current skill: `skills/product-knowledge/SKILL.md` v1.1.1 (2026-12-13), status
`PARTIAL`, priority `P2`, awaiting Samuel validation.