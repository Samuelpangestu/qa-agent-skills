# MR Guideline — Single Source of Truth

> **Purpose:** Ensure every QA team member understands all projects comprehensively through structured code review and knowledge sharing.

**Source:** [Confluence 627769345](https://digitalperuri.atlassian.net/wiki/spaces/213090313/pages/627769345)
**Version:** 2.0 (July 2026)
**Last Synced:** 2026-12-17

---

## Severity Classification

### BLOCKER (Must Fix Before Human Review)
- Invalid conventional commit title format
- Unknown or ambiguous Module-Submodule in title
- Wrong type for changes and version bump

### WARNING (Should Fix or Justify)
- Missing or incorrect label
- Missing assignee (not self-assigned)
- Empty or incomplete description template
- Missing test evidence (for code changes)
- Missing screenshots (for UI changes)
- Reviewer/comment hygiene violations

### SUGGESTION (Optional)
- Minor formatting improvements
- Additional context in description

---

## Rule 1: MR for Every Change

All changes require an MR — no direct commits to main branch.

**Severity:** BLOCKER if direct commit to main detected

---

## Rule 2: Title Format — Conventional Commit

**Format:** `<type>(<scope>): <description>`

### Version Bump Mapping

| Title / Branch Pattern | Version Impact |
|------------------------|----------------|
| `BREAKING CHANGE` or `!:` | MAJOR |
| `feat` / branch `feat/`, `feature/` | MINOR |
| `fix` / branch `fix/`, `bugfix/`, `hotfix/` | PATCH |
| Branch/title contains `ai-prompt` | Skip release |
| Branch/title contains `config` or `rules` | Skip release |
| `docs`, `chore`, `refactor`, etc. | Skip release |

### Module-Submodule Format

**Supported formats:**

| Format | Example |
|--------|---------|
| `type(Module-Submodule): desc` | `feat(COTS-Migrasi CA W2): add signing test` |
| `type(Module/Submodule): desc` | `fix(Deployment/Migrasi CA W2): rollback issue` |
| `[Module-Submodule] desc` | `[INAgov-INAgov 2026] update dashboard test` |

**Valid examples:**
- `feat(COTS-Migrasi CA W2): add signing test`
- `fix(Deployment/Migrasi CA W2): rollback issue`
- `[INAgov-INAgov 2026] update dashboard test`
- `feat(BMKS-BMKS): add transfer scenario`

**Invalid examples:**
- `feat(COTS-Migrasi CA): add test` — partial match, ambiguous between W2 and W3
- `fix(TELKOM): timeout issue` — module/submodule not recognized in QA Platform
- `feat(migrasi-ca-w2): add test` — no module prefix

**Fallback:** Single-word label like `feat(bmks): …` still supported via substring matching for backward compatibility, but `Module-Submodule` format is recommended to avoid ambiguous match.

**Error messages:**
| Message | Cause |
|---------|-------|
| "X" belum dikenal di QA Platform | Module/submodule not in config |
| judulnya cocok ke lebih dari satu submodule | Ambiguous match, need more specific format |
| judulnya belum ada nama submodule | Title lacks prefix/scope |

**Implementation:** `parseModuleSubmodule()` in `src/lib/mr-approval-gate.ts`

**Severity:**
- BLOCKER if title doesn't follow conventional commit format
- BLOCKER if Module-Submodule is unknown or ambiguous
- BLOCKER if type doesn't match actual change (wrong version bump)

---

## Rule 3: Description Template

```markdown
## Summary
Brief overview of what this MR accomplishes and why it's needed.
(Include JIRA ID, e.g. TEST-123)

## Changes
- List of specific changes made
- Include technical details
- Mention any dependencies

## Test Result (mandatory for code changes)
- Command/test executed + status + scope
- Screenshot or command output of test results

## Screenshots
- Include relevant screenshots for UI changes
- Add before/after comparisons when applicable
```

**Test evidence is mandatory** for all code/logic changes.

**Exceptions (no test evidence required):**
- Documentation-only changes
- Config that does not affect test execution
- ai-prompt files
- README/.gitignore
- Cosmetic changes

**Severity:**
- WARNING if description template is empty or incomplete
- WARNING if test evidence is missing for code changes
- WARNING if screenshots are missing for UI changes

---

## Rule 4: Apply One Label

Choose exactly one:
- **New Test** — Adding new test cases
- **Improvement** — Enhancements, refactoring, performance
- **Fix** — Bug fixes, resolving issues

**Severity:** WARNING if no label applied or multiple labels applied

---

## Rule 5: Self-Assign MR

The MR creator is always the assignee.

**Severity:** WARNING if MR is not self-assigned

---

## Rule 6: Review Process (AI + 2 Reviewers)

### Reviewer 0: AI Code Review
- **Focus:** Security, code quality, BDD patterns, MR hygiene, standards consistency
- **Who:** Automated — runs when MR is created/updated
- **Rule:** All BLOCKER findings must be fixed before proceeding to human review. WARNING should be fixed or justified; SUGGESTION is optional.
- **Dispute:** If AI finding is false positive, respond in comment with justification — Lead makes final call.

### Reviewer 1: Project Peer
- **Focus:** Project-specific knowledge
- **Who:** Team member from same project
- **What:** Functionality, test logic, project requirements
- **Approval:** Comment format — `APPROVED BY [NAME] - [DATE]`
- **Notify:** Mention assignee in chat when approved

### Reviewer 2: Lead / Cross-Project QA
- **Focus:** Code quality & cross-project learning
- **Who:** Technical lead or QA from different project
- **What:** Standards, architecture, best practices
- **Approval:** GitLab's official approval button
- **Notify:** Mention group chat when ready to merge

---

## Rule 7: Comment Resolution

**Important:** Only reviewers resolve their own comments.

**Process:**
1. Reviewer adds comments (including AI)
2. Assignee makes fixes and responds
3. Reviewer verifies and resolves their own comment
4. Assignee must NOT resolve reviewer comments

**Severity:** WARNING if assignee resolves reviewer comments

---

## Rule 8: Before Merging

**Mandatory Requirements:**
- All AI BLOCKER findings resolved
- Re-run all affected tests after changes
- Latest test results included in MR description
- Update screenshots if UI changed
- All comments resolved by reviewers
- Both approvals received (comment + official)

**Severity:** BLOCKER if any mandatory requirement not met

---

## Quick Start Checklist

### Creating MR
- [ ] Title: `<type>(<scope>): <description>`
- [ ] Type matches actual change (watch version impact)
- [ ] Template used in description (including JIRA ID)
- [ ] Test evidence included (screenshot/command output)
- [ ] One label applied
- [ ] Self-assigned
- [ ] Tests passing

### Review Process
- [ ] AI review completed, all BLOCKERs fixed
- [ ] 2 reviewers identified (peer + lead)
- [ ] Chat notifications sent
- [ ] Peer approval comment received
- [ ] Lead official approval received
- [ ] All comments resolved by reviewers

### Ready to Merge
- [ ] Tests re-run after changes + evidence updated
- [ ] Lead notified via chat
- [ ] No merge conflicts
- [ ] Branch up-to-date

---

## Valid Module-Submodule List

**Source of Truth:** QA Platform Configuration (Config tab)

**Note:** The valid Module-Submodule list comes from QA Platform configuration, not from a stale repo copy. If configuration access is unavailable, prove the blocker with evidence, don't invent the list.

**Initial Scope:** Repo 501 (web) and 281 (API)

---

## AI-Generated MR Workflow

When AI generates an MR:
1. **Draft first** — title, label, assignee, description template, test evidence
2. **Show draft to human** for review
3. **Create MR in GitLab only after human approval**

**Never auto-create MR without human approval.**

---

## Developer MR Read-Only

**CRITICAL:** Developer MRs are read-only. Do not modify or close developer MRs.

**Exception:** 281!466 is a developer MR — DO NOT TOUCH.

---

## Dummy Cleanup

Dummy test MRs can only be cleaned up by the thread that created them.

**Before closing/deleting any test MR, verify ALL 4 conditions:**
1. Author is test account (not developer account)
2. Title contains "TEST" or "DO NOT MERGE" or "Deep Test"
3. Branch contains "deep-test" or "dummy" or "test-"
4. MR is recorded as created by this thread

**If ANY condition fails:**
- DO NOT close/delete the MR
- Report to Pingu immediately
- Investigate before proceeding

---

## References

- Confluence: [627769345](https://digitalperuri.atlassian.net/wiki/spaces/213090313/pages/627769345)
- Implementation: `src/lib/mr-approval-gate.ts` (parseModuleSubmodule function)
- Test cases: 19 test cases, all passing
- Samuel's decision: 2026-12-17 23:05 WIB — improve existing skills, one shared rule source
