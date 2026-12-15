# v1.5.1 organic finding audit: 15 December 2026

Evaluator Codex/T3 Code agent; Samuel has not validated this verdict. Fixed cohort n10 from PR102 metadata ledger (501!655–663,281!506); no dummy counted. NO-GO: two confirmed FP among16 latest-summary finding groups imply precision upper bound14/16=87.5%, below95%, even if all unresolved groups prove TP. This is an upper bound for this fixed cohort, NOT measured final precision or a comment-instance denominator. Do not drop inconvenient findings or mix re-review duplicates into this denominator.

## Latest-summary adjudication ledger

All notes/source dates/reviewed SHA recorded in SCORECARD-V151-ORGANIC-15DEC2026.md. Numbered rows correspond to summary group order. Inline copies of the same issue are deduplicated. PENDING rows are excluded from measured TP/(TP+FP), and no final precision is asserted from the selected completed subset.

|MR / summary note / group|Adjudication|Actual / expected severity|Evidence and limit|
|---|---|---|---|
|501!655 /89939 /1 title|TP|SUGGESTION/SUGGESTION|Title contains space before colon; R7/R9 cosmetic. Scope guess not independently validated.|
|501!655 /89939 /2 import spacing|TP|SUGGESTION/SUGGESTION|Reviewed diff adds import without inner spaces; surrounding imports spaced. Cosmetic suggestion, not lint failure.|
|501!656 /89946 /1 title|TP|SUGGESTION/SUGGESTION|Space before colon and repeated fix visible; scope claim not independently validated.|
|501!656 /89946 /2 import spacing|TP|SUGGESTION/SUGGESTION|New TIMEOUTS import unspaced, cosmetic R7/R9.|
|501!657 /89951 /1 description typo|PENDING|SUGGESTION/unadjudicated|Need original description formatting at note time; underscores may be Markdown emphasis rather than identifier typo.|
|501!658 /89962 /1 repeated title word|TP|SUGGESTION/SUGGESTION|Repeated fix is observable naming suggestion R7/R9.|
|501!659 /89971 /1 title|TP|SUGGESTION/SUGGESTION|Repeated fix visible in title; cosmetic.|
|501!659 /89971 /2 config import|PENDING|SUGGESTION/unadjudicated|tsconfig at4401f03d has baseUrl dot and config import is used elsewhere. Must verify root config module; no proven resolution failure.|
|501!659 /89971 /3 click timeout|PENDING|SUGGESTION/unadjudicated|Conditional actionability advice; no evidence actual post-click network failure. Need classify advice vs unsupported issue without inflating TP.|
|501!660 /89923 /1 registry verification|TP|SUGGESTION/SUGGESTION|R5 permits verify unknown registry key. Conditional suggestion does not prove key invalid.|
|501!660 /89923 /2 missing business assertions|FP|SUGGESTION/no finding in current diff|MR changes execution tags only; assertions/helpers unchanged. REVIEW-SCOPE prohibits pre-existing code findings. Helper assertions also must count. No claim all helpers have been audited.|
|501!662 /89934 /1 replacement contract key|FP|SUGGESTION/verification only allowed|R4/R5 explicitly prohibit inventing prefix from folder. Finding demands cots-automationPortal-smoke-staging from path, without registry proof. Severity downgrade does not repair unsupported claim.|
|501!663 /90098 /1 unused constant|TP|SUGGESTION/SUGGESTION|At6ad98ecc MAIL_PROVIDER declared, both provider calls use detectMailProvider. Distinct from previous90054 provider inconsistency now fixed.|
|281!506 /90071 /1 URL manipulation|TP maintainability concern|WARNING/SUGGESTION|Literal path replace is real; no demonstrated current failing endpoint. R7/R9 requires concrete impact for WARNING, hypothetical future path change supports cosmetic/maintainability suggestion only.|
|281!506 /90071 /2 catch logging|PENDING|SUGGESTION/unadjudicated|Catch logs message plus Throwable and returns false for explicit login recovery. R23 silent swallow is not established; need inspect logger implementation before calling missing class/context TP.|
|281!506 /90071 /3 weak assertions|PENDING|SUGGESTION/unadjudicated|Raw feature lines confirm status-only at decode214,qr810,seal1002; other cited lines and original vs latest diff scope need checking. Do not assert required error.code without API contract; decode214 expects200, not400.|

Count latest groups: TP9, FP2, PENDING5 =16. Completed-group severity on TP rows8/9 correct; 1/9 mismatch (URL concern WARNING vs SUGGESTION). This is a partial-audit denominator, not severity gate PASS. MR501!661 has no latest-summary finding; zero findings does not prove zero FN.

## Historical inline BLOCKER: 281!506 note90021

Discussion API position head_sha=dcfd279673aa330b9c360689a53dff2212b855f0, seal.feature new_line8; resolved=false at audit. Raw file at that SHA: combined daily-dev tag only at Feature line1, scenario tags line7 lack combined tag. Execution-tags policy requires scenario-level combined tag: historical detection TP/BLOCKER under written placement rule. Latest2474f934: combined tag moved to scenario line7 and26; latest summary90071 no BLOCKER. This issue is fixed on current SHA but old thread still unresolved. Count once in historical lifecycle ledger, not an extra FP/latest summary finding. Retention violates R12 revalidation expectation; do not resolve or comment from this read-only audit.

## FN and full-lab limits / handoff

Diff inspection completed for small timeout changes501!655–659, tag-only changes!660–662, current reset-password!663 and Java changes281!506. Full API feature/schema/asset diff and all helper implementations have NOT been fully audited. No zero-FN claim; missed rate and missed-BLOCKER assurance remain unmeasured. New token/header-prefix logging in281!506 deserves security-policy check (only path/line metadata, never log token values in this report); it is not classified as hardcoded literal credential merely because a gateway redaction marker exists.

Next: finish5 pending groups using original-note-time metadata and helper/contract evidence; inspect every changed feature/schema and security-sensitive Java addition; audit all historical inline comments against position SHA and resolution status; recalculate finding-instance denominator separately from summary-group denominator. Keep availability/coverage snapshot10/10 distinct from quality gates. Full lab not replaced by10/10 dummy instances. All Samuel gates remain availability100%,precision>=95%,lab detection>=95%,severity100%,missed<=10% without missedBLOCKER,coverage>=95%,composite>=90 AND all gates. NO-GO remains; hourly audit continues.

Sources: GitLab notes/changes/discussions/raw files at ledger SHAs; qa-agent-skills tagv1.5.1 rules/review-checklist/review-scope.md and r01-r21-review-policy.md R4/R5/R7/R9/R12/R23; rules/automation-contract/execution-tags.md. HB frozen; developer MR untouched. Docs-only correction, no code/skill fix or standard change authorized by this audit.
