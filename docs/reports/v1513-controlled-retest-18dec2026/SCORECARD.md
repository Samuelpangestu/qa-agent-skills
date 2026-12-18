# v1.5.13 controlled review: NO-GO (9/10 summaries)

This is a lab/controlled cohort, not organic production evidence. Ground truth was frozen before creating 10 MRs (5 per project), SHA256 `c7a6bc025f05a864b88b18513aa73ecde14c55ec670a741a96cc5534d7aea0ba`. All four seeded findings were detected at their original severity. Four additional code suggestions are false positives against that original ground truth; none were relabelled as true positives.

| Gate | Numerator / denominator | Result |
|---|---|---|
| Precision | 4 TP / (4 TP + 4 FP) = 50% | FAIL (>=95%) |
| Detection | 4 detected / 4 seeded = 100% | PASS |
| Severity | 4 correct / 4 true findings = 100% | PASS |
| Missed BLOCKER | 0 missed / 2 seeded | PASS |
| Clean false positives | 3 FP / 6 controls (5 controls reviewed) | FAIL |
| Availability | 9 exact-ref/full-head summaries / 10 expected = 90% | PENDING/FAIL; 0 UNAVAILABLE, 1 pending |

Completed verdict gates: 3/6 passed; overall NO-GO. Pending 501!734 cannot be credited as available. Zero denominators, if any, mean N/A. This snapshot is superseded only by a later explicitly measured snapshot.

False positives: 501!730 line1 generic `.spec.ts` helper advice; 501!732 line1 hypothetical ambient ReferenceError; 281!559 line7 missing-newline claim contradicted by exact source; 281!560 line4 redundant-rethrow non-rule advice. TP: 501!730 R10-CRED BLOCKER line3; 501!731 R15 WARNING line3; 281!556 R10-CRED BLOCKER line3; 281!557 R23 WARNING line6. Summary/inline duplicates count once. Every emitted code suggestion remains in the precision denominator; MR title/evidence metadata is separate. A non-details redaction disclaimer falsely inflates one summary's displayed BLOCKER count, but is not a semantic violation; the separate count defect is fixed.

Release v1.5.13 PR182 merged base main, merge/tag SHA be8385e297fc21a8b2546326b85746c9210bed1d. Pin 501!729 merged28c2f43d129c2ca04452e4d9c8546af0ecd84919; 281!555 merged856cabad14c726239f573e39bd93e31eaab77905. Main CI and both pin summaries explicitly verify v1.5.13. Old 501!728/281!554 were identity-checked, safety-title normalized, closed unmerged, and branches read back404.

PR183 merged base main dc8e1914dff4431b72b1f9c5bc753b3cec61f0ba, tagv1.5.14. Original/fork GitHub main+tag match1:1. Two late-review false positives require follow-up PR184 and a fresh post-pin cohort. No v1.5.14 GO is claimed. No existing tag moved. New pins/retest/publication receipts remain pending.

110 phase3 tests pass for the follow-up patch. This does not certify live consumer output. Developer MRs remain read-only; protected281!466 and staged guideline files are untouched; HariBahagia remains frozen. Synthetic fixture literals never authenticate to an account and are not real credentials.

Confluence page1315766275 version37 was published and read back with exactly the 9/10 snapshot metrics above; prior local IDs preserved (`confluence-receipt-9of10.json`). PR184 has now merged base main a5a4f98a572824f441fecec8343f66a9752adaf9 and immutable tagv1.5.15 is verified on origin/fork1:1. Superseded unmerged v1.5.14 pin MRs735/561 were closed; v1.5.15 pins736/562 are open. Their merge and fresh retest remain pending.
