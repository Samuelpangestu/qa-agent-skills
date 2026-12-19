# Consumer pin rollout evidence — 19 December 2026
To: Pingu / parent agent

Initial latest-main verification: both 501 and 281 pinned v1.5.19. Both actual repository checkouts were clean.
Created separate branches chore/qa-rules-v1.5.21 from origin/main, committed and pushed exactly one changed line in .gitlab-ci.yml per repository. git diff --check passed. Both MRs immediately linked in T3.

501 MR: https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/774
Head: ce4bec03d224687591a9a24a097b8e05308be219
Pipeline 17943 running. One-shot jobs: static_checks success; ai_code_review and approval_gate running.
Job 32881 trace: 2026-12-19T03:34:11.573578Z QA rules version: v1.5.21.

281 MR: https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/598
Head: 89e25064fcb64ed9f6eb643ceb0b38f986827e28
Pipeline 17944 running. One-shot jobs initially pending.
Job 32884 trace: 2026-12-19T03:34:25.469477Z QA rules version: v1.5.21.

Concurrent change discovered during final readback: BOTH remote main files now pin v1.5.21, confirmed by GitLab raw API and fresh git fetch origin main + git show. Our MRs still report opened, no merge_commit_sha, CI running. Thus another actor updated main during this task; do not attribute those main changes to these MRs. Parent should reconcile potentially superseded MRs before merge. No merge attempted with CI running; no polling/watch started.

No changes to developer MRs, 281!466, scanner files, core, tags, reviewers, or dummy data. Existing approval gates preserved. Progress and final receipts written to repository outbox and Pingu mailbox outbox.
