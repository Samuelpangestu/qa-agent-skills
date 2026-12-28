# Collection Round 2: 501!786 Audit Data

**Date:** 2026-12-28  
**Status:** Appended to dashboard

## MR Collected

| Field | Value |
|-------|-------|
| MR | 501!786 |
| Title | feat(telkomsign): improve signing and renewal step |
| Author | mfathurahman |
| Branch | telkomsign/fix-update → main |
| Created | 2026-12-28T04:56:05Z |
| Pipeline | running |
| State | opened |

## AI Review Audit

| Metric | Value |
|--------|-------|
| Review Note ID | 94059 |
| Review Date | 2026-12-28T04:57:20Z |
| Rules Version | v1.5.21 |
| Audit Verbatim | QA rules: qa-agent-skills@v1.5.21 (10 rule card(s), 4 knowledge entrie(s)) |
| Reviewed SHA | c31d33a98c24b2271fdb0ff20877f0d570c51f44 |
| Captured Head SHA | 8506ef8394c69d031569879c2aa3d2472c2c7384 |
| SHA Match | ❌ false |
| Review Body SHA256 | adb34f5d1b0fa63a7f0917885fc1b52dda8aaf874e268ebd9d75e527cc5be060 |

## Severity (Reported AI)

| Severity | Count | Status Verbatim |
|----------|-------|-----------------|
| BLOCKER | 0 | > **Status:** 0 code findings |
| WARNING | 1 | > **Status:** 1 code findings |
| SUGGESTION | 3 | > **Status:** 3 code findings |
| **Total** | **4** | |

## Group Classification

**Group: B**  
**Evidence:** No developer-posted review --self output and exit code in captured MR description/author discussion.

## Dashboard State

- Total entries: 63 (was 62)
- Batch: 2026-12-24-batch2
- Collection round: 2

## Git

- Branch: collection/round2-501-786-28dec2026
- Commit: 4ba7703
- PR: https://github.com/Samuelpangestu/qa-agent-skills/pull/236

## Notes

- Review SHA mismatch: AI review triggered on older commit c31d33a9, current head is 8506ef83
- Findings: deep relative import paths (CODE-QUAL-002), prefer getByRole for buttons
- MR description contains test evidence (screenshots)
- AI review status: APPROVED WITH SUGGESTIONS
- Not adjudicated TP/FP; reported AI severity sections only
