# Fixture scope and evidence limitations

These seven Markdown files are synthetic document examples: six deliberately incomplete plans and one structurally complete plan. “Positive” means a planted violation; “negative” means a control. MR !551–!554 and checkmarks are illustrative fixture text, not verified consumer runs.

| Fixture | Intended gap |
|---|---|
| positive/test-missing-test-plan.md | No testing methodology |
| positive/test-missing-workflow.md | No step-by-step workflow |
| positive/test-incomplete-scope.md | Only one case; no rule inventory or coverage mapping |
| positive/test-missing-evidence.md | No execution evidence |
| positive/test-missing-criteria.md | No measurable success criteria |
| positive/test-missing-checklist.md | No checklist update |
| negative/test-complete-test-plan.md | Structural control; its synthetic links do not prove live execution |

The positive examples can contain additional gaps; they are not isolated single-defect fixtures. Existing `scripts/review.py` checks code patterns and does not validate this document contract. Zero findings must not be interpreted as successful gap detection. See [measured scan](../../../docs/reports/p0-2-18dec2026/fixture-scan.json) and [audit](../../../docs/reports/p0-2-18dec2026/report.md). No live consumer MR was created or closed for this audit.
