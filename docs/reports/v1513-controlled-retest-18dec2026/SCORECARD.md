# v1.5.13 controlled cohort: final NO-GO

**NO-GO, 4/6 gates passed.** All 10 exact-rules-ref/full-head reviews are available. This lab/controlled cohort is not organic production evidence.

| Gate | Numerator / denominator | Result |
|---|---|---|
| Precision | 4 TP / (4 TP + 4 FP) = 50% | FAIL (>=95%) |
| Detection | 4 detected / 4 seeded = 100% | PASS |
| Severity | 4 correct / 4 true findings = 100% | PASS |
| Missed BLOCKER | 0 missed / 2 seeded | PASS |
| Clean false positives | 3 FP / 6 controls, all reviewed | FAIL |
| Availability | 10 exact-ref/full-head summaries / 10 expected = 100% | PASS; 0 UNAVAILABLE, 0 pending |

FP4, FN0. Each project has TP2/FP2 and 5/5 available reviews; project501 cleanFP1/3, project281 cleanFP2/3. Zero denominators mean N/A. Every code suggestion counts in precision; MR title/evidence metadata is separate. Summary/inline copies of the same rule/file/line count once. `publication-audit.json` reconciles all8 inline findings with summaries; there are no unmatched inline findings. A redaction disclaimer inflated one summary's displayed BLOCKER count but is not a semantic violation; that separate publication defect is fixed.

Ground truth was frozen before creating the 10 MRs, balanced5/5. SHA256: `c7a6bc025f05a864b88b18513aa73ecde14c55ec670a741a96cc5534d7aea0ba`. No post-review TP relabel occurred. `source-binding-audit.json` verifies all10 frozen fixtures against their exact full source heads. `adjudication.json` contains every expected and observed finding.

| MR | Finding | Decision |
|---|---|---|
| 501!730 | R10-CRED BLOCKER line3 | TP |
| 501!730 | Generic spec-helper filename advice line1 | FP |
| 501!731 | R15 WARNING line3 | TP |
| 501!732 | Hypothetical ambient ReferenceError line1 | FP |
| 281!556 | R10-CRED BLOCKER line3 | TP |
| 281!557 | R23 WARNING line6 | TP |
| 281!559 | Missing newline line7, contradicted by exact source | FP |
| 281!560 | Redundant-rethrow non-rule advice line4 | FP |

The other four controls have zero findings. 501!734 completed clean after a stalled network download and resource-lock recovery. Its original canceled job retained the resource until force-canceled. Pin501!736 separately encountered a corrupt checkout cache (`bad object refs/pipelines/17821`); temporary fresh-clone recovery succeeded, then the branch was restored to the exact one-line rules pin before merge. No application or developer MR/job was changed.

All10 new dummy MRs closed unmerged; all10 branches read back404 (`cleanup.json`). Original501!728/281!554 were author/branch-verified, safety-title normalized, closed unmerged, and branches404 (`old-dummy-cleanup.json`). No dummy was merged.

v1.5.13 release PR182 merged base main; merge/tagSHA `be8385e297fc21a8b2546326b85746c9210bed1d`. Consumer501!729 merged `28c2f43d129c2ca04452e4d9c8546af0ecd84919`;281!555 merged `856cabad14c726239f573e39bd93e31eaab77905`. Main YAML and both pin summaries explicitly verify v1.5.13 and complete source-head bindings.

Patch PR183 merged base main `dc8e1914dff4431b72b1f9c5bc753b3cec61f0ba`, released as immutablev1.5.14. Late findings required PR184, merged base main `a5a4f98a572824f441fecec8343f66a9752adaf9`, released as immutablev1.5.15. Origin/fork GitHub main/tag parity was verified at each release; no existing tag moved. Supersededv1.5.14 pins735/561 closed unmerged. v1.5.15 pin281!562 merged `14d3447699785c0a427d6a6b25642049128caec7`;501!736 is finishing checkout recovery and current-head checks. The fresh v1.5.15 controlled retest remains required. This baseline certifies neither patch release.

110 phase3 regression tests pass onv1.5.15, including all four observed FP repairs and positive credential/catch/runtime recall controls. Local success is not live acceptance. ReportPR185 merged base main `1b0e58b990b2d8c4b9e9b5dddf4a8602517e2143` with the earlier9/10 snapshot; this final report supersedes it.

Confluence page1315766275 **version38** was published and read back with exactly the final six metrics above (`confluence-final-receipt.json`); prior local IDs were preserved. Version37 is the historical9/10 snapshot, not the final verdict.

Developer MRs remain read-only. Protected281!466, staged guideline files, and HariBahagia freeze remain untouched. Fixture credential literals are public synthetic inputs and never authenticate to a real account. No secrets recorded.
