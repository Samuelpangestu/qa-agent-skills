# Independent document review: qa-skills-testing isolated fixtures

- Date: 19 December 2026
- Reviewer: Claude Code review subagent, model Claude Opus 5.5 (`claude-opus-5-5`), provider Anthropic, run through the T3 Code / Claude Code harness. I am not a human reviewer.
- Method: I read each fixture by hand against the six-row rubric in `skills/qa-skills-testing/SKILL.md` ("Document-gap validation criteria", lines 58–74). I checked what each section says, not just whether its heading is present. I did not run or consult the scanner (`scripts/review.py`), and I did not use its outputs (`isolated-scanner.json`, `fixture-scan.json`) or the author's `isolated-audit.json` before reaching my verdicts.
- Ground truth: `docs/reports/qa-skills-scanner-19dec2026/ground-truth.json`, frozen at commit `d514e48`. The working-tree copy matches `d514e48` byte for byte (sha256 `2d805687…2c60`).
- Read-only: I did not change any fixture, label, rubric or scanner. `git diff d514e48` on those paths is empty. This report is the only file I wrote.

## Integrity checks

| Check                                                                            | Result                                                          |
| -------------------------------------------------------------------------------- | --------------------------------------------------------------- |
| All 12 fixture sha256 values match `ground-truth.json`                           | 12/12 OK                                                        |
| Each gap differs from its control only by removed lines (difflib, nothing added) | 6/6 OK                                                          |
| Removed block is exactly one heading plus its body (plus a blank line)           | 6/6 OK                                                          |
| The six controls are distinct documents                                          | **No.** All six share sha256 `39c28ea9…270c` (see objection O1) |

## Per-case structural results (gap fixtures)

Line anchors for the removed section refer to the control. The control is byte-identical across all six pairs.

| Case               | Expected (frozen) | Observed missing requirement                                                                                         | Removed section (control lines)                                                                                                   | Remaining sections in gap (gap lines)                                                | Match        |
| ------------------ | ----------------- | -------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | ------------ |
| methodology-gap.md | methodology       | **methodology**: no `## Testing Methodology` and no substantive method statement                                     | control L6–7 "Compare the generated plan against the six approved structural requirements; inspect execution records separately." | Workflow L6–10, Scope L12–13, Evidence L15–16, Criteria L18–19, Checklist L21–22     | Yes          |
| workflow-gap.md    | workflow          | **workflow**: no `## Workflow Documentation` and no ordered actions or recording step                                | control L9–13 (four numbered steps)                                                                                               | Methodology L6–7, Scope L9–10, Evidence L12–13, Criteria L15–16, Checklist L18–19    | Yes          |
| scope-gap.md       | scope             | **scope**: no `## Scope`, so no skill → TC-DOC-001 mapping and no exclusions                                         | control L15–16                                                                                                                    | Methodology L6–7, Workflow L9–13, Evidence L15–16, Criteria L18–19, Checklist L21–22 | Yes          |
| evidence-gap.md    | evidence          | **evidence**: no `## Test Evidence`, so no SYN-DOC-001 record with revision, command, outcome and verification state | control L18–19                                                                                                                    | Methodology L6–7, Workflow L9–13, Scope L15–16, Criteria L18–19, Checklist L21–22    | Yes (see O3) |
| criteria-gap.md    | criteria          | **criteria**: no `## Success Criteria`, so no measurable 6/6 and 0/6 target                                          | control L21–22                                                                                                                    | Methodology L6–7, Workflow L9–13, Scope L15–16, Evidence L18–19, Checklist L21–22    | Yes          |
| checklist-gap.md   | checklist         | **checklist**: no `## Checklist Update`, so no TC-DOC-001 → outcome mapping                                          | control L24–25                                                                                                                    | Methodology L6–7, Workflow L9–13, Scope L15–16, Evidence L18–19, Criteria L21–22     | Yes          |

Gap result: 6/6 missing requirements identified, and each matches the frozen label. In every gap fixture, the other five sections are substantive and pass their rubric rows. No gap fixture has a second missing requirement.

## Control results

There is one distinct control document. I assessed it against each rubric row:

| Rubric row  | Control anchor | Substantive?                                                                                                  | Verdict           |
| ----------- | -------------- | ------------------------------------------------------------------------------------------------------------- | ----------------- |
| methodology | L6–7           | Says how output is checked (compare against six requirements; inspect execution separately)                   | Pass              |
| workflow    | L9–13          | Four ordered steps; step 4 records the result                                                                 | Pass              |
| scope       | L15–16         | Maps the skill to TC-DOC-001 covering all six areas; states exclusions (consumer execution, organic accuracy) | Pass              |
| evidence    | L18–19         | Names record SYN-DOC-001 with revision, command, outcome and verification UNVERIFIED                          | Pass (structural) |
| criteria    | L21–22         | Measurable target: 6/6 identified, 0/6 false alarms                                                           | Pass              |
| checklist   | L24–25         | TC-DOC-001 mapped to outcome (NOT RUN), evidence and verification state                                       | Pass              |

Control result: 0 structural gaps, applied to all 6 control cases. That is **0/6 false alarms, but from only one distinct sample** (O1). No control has an empty heading or placeholder.

## Execution verification (separate from structure)

| Case set        | Evidence declared                                                                    | Original run/review record inspected  | Tested revision                                     | Command/scope | Verdict        |
| --------------- | ------------------------------------------------------------------------------------ | ------------------------------------- | --------------------------------------------------- | ------------- | -------------- |
| All 12 fixtures | SYN-DOC-001, "synthetic authored fixture", "command not executed", "outcome NOT RUN" | None exists; synthetic by declaration | `fixture-v1` (synthetic label, not a repo revision) | Not executed  | **UNVERIFIED** |

All 12 cases are execution UNVERIFIED, which matches the frozen `execution_verification` field. Passing 6/6 on structure does not verify execution. This review gives **no final skill PASS**, and `qa-skills-testing` stays **PARTIAL**, as the SKILL.md frontmatter and rubric require.

## Objections (flow and standard)

- **O1: the six controls are one control.** All six `*-control.md` files are byte-identical. "0/6 false alarms" is really one control document measured six times. It does not show the absence of false alarms across varied complete documents. Reports should say "1 distinct control × 6 pairs".
- **O2: the rubric's empty-heading and placeholder clause is untested.** SKILL.md says empty headings and placeholders do not satisfy a requirement. In every gap fixture the whole section is deleted, heading included. So a scanner that only checks whether headings exist would score 6/6 and 0/6 on this set. The set cannot tell content inspection apart from heading matching. A fixture with the heading present but an empty or "TBD" body is needed before any claim about content-level detection.
- **O3: evidence and methodology content leaks into other sections.** In evidence-gap, the Checklist Update line (gap L22) still says "evidence SYN-DOC-001 | verification UNVERIFIED". That identifies an evidence record and its verification state. In methodology-gap, Workflow steps 2–3 (gap L8–9) describe the inspection method. My verdicts follow the rubric's section-scoped wording ("Test Evidence identifies…", "Testing Methodology describes…"). Read by content alone, those two cases would be borderline. The rubric should state that it is section-scoped. The upside: the Scope line (which names all six areas) and the leaked phrases make these fixtures resist keyword-only scanners.
- **O4: the title is misleading.** Every gap fixture keeps the H1 "Isolated synthetic document control". Labels come only from file names and `ground-truth.json`. Harmless for scoring, but it invites confusion.
- **O5: the scope is bounded.** These are 12 synthetic cases with one author and one template. As SKILL.md itself says, this is not general document-detector accuracy, and it says nothing about recall on real documents.

## Summary

- Structure: 6/6 gap fixtures show exactly the frozen missing requirement. The single control has 0 structural gaps across all six rubric rows.
- Agreement with frozen ground truth (`d514e48`): 12/12.
- Execution: 12/12 UNVERIFIED (synthetic). No original execution evidence was inspected, because none exists.
- Skill status: PARTIAL. This review does not grant a final PASS.
