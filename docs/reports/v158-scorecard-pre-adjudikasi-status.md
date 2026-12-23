# v1.5.8 Scorecard — Final Adjudikasi (Thread 3b09054b)

**Date**: 17 Dec 2026 01:30 WIB  
**Adjudikasi thread**: 3b09054b (REPLACEMENT 8d678d57)  
**Provider**: Claude QA (inadigital-pro)  
**Scorecard thread**: mcp:b53b104a-d514-49a6-a255-2f60e2c966b3 (INAdigital)  
**Status**: **NOT PASS** — gates not met

---

## Executive Summary

v1.5.8 controlled retest completed 2026-12-17 01:15 WIB by thread 3b09054b. Final verdict: **NOT PASS**.

**Gates failed**: precision 90.91% < 95%, detection 94.12% < 95%, severity 90% < 100%, missed BLOCKER 1/5 > 0.  
**Gates passed**: clean FP 0/3, availability 10/10, UNAVAILABLE 0.  
**Native default-v1.5.8**: 0/10 unmeasured (branch deleted before rebase round verified). Explicit gap, not counted toward PASS.

---

## Controlled Retest Configuration

| Item | Value |
|------|-------|
| Rules ref | `62a25226ce233a7b3a763fb1bc65e01628b00f54` (includes PR#147+PR#149, excludes PR#153) |
| Core web | `e0384b6050a957ea3623c6cf4b9a70578d7483e0` |
| Core API | `ad7a43fd87970ca88c8e4f20e641c0fd43176dd7` |
| Pipelines | 17693–17702 |

---

## Final Metrics (Numerator/Denominator Explicit)

| Gate | Numerator | Denominator | Percentage | Threshold | Status |
|------|-----------|-------------|------------|-----------|--------|
| Precision | 20 | 22 | 90.91% | ≥95% | **FAIL** |
| Unique claim precision | 16 | 18 | 88.89% | ≥95% | **FAIL** |
| Publication precision | 16 | 22 | 72.73% | ≥95% | **FAIL** |
| Detection | 16 | 17 | 94.12% | ≥95% | **FAIL** |
| Severity | 18 | 20 | 90.00% | 100% | **FAIL** |
| Missed BLOCKER | 1 | 5 | 20% | 0 | **FAIL** |
| Clean FP | 0 | 3 | 0% | 0 | **PASS** |
| Availability | 10 | 10 | 100% | 100% | **PASS** |
| UNAVAILABLE | 0 | 10 | 0% | 0 | **PASS** |

**Calculation verification**:
- Precision: 20/22 = 0.9091 → 90.91% ✓
- Unique claim precision: 16/18 = 0.8889 → 88.89% ✓
- Publication precision: 16/22 = 0.7273 → 72.73% ✓
- Detection: 16/17 = 0.9412 → 94.12% ✓
- Severity: 18/20 = 0.9000 → 90.00% ✓

---

## Native Default-v1.5.8 Gap

**Status**: 0/10 unmeasured  
**Reason**: Branch deleted before rebase round verified  
**Impact**: Cannot claim PASS/complete for native default-v1.5.8  
**Note**: This gap is explicit and not counted toward any gate.

---

## PR#153 Status (Verified via gh pr view)

| Field | Value |
|-------|-------|
| State | **MERGED** |
| Merged at | 2026-12-16T21:24:33Z |
| Merge commit | `40d496791d9664ed755c5ee223ca1278d99120c6` |
| Head | `c06dde9d73bfbaf972d1eb530d09f5444cc080ae` |
| Checks | 3/3 SUCCESS |
| Note | v1.5.8 tag `04fedaa` excludes PR#153 (per rules ref `62a25226`) |

**Previous state discrepancy**: Thread b53b104a/d1159c21 reported OPEN c06dde9d at 01:33 WIB. Current verification confirms MERGED at 21:24:33Z (2026-12-16). PR#153 was merged between those timestamps by thread 3b09054b.

---

## Thread Status Correction

| Thread | Status | Note |
|--------|--------|------|
| 3b09054b | **Active** — produced final adjudikasi at 01:15 WIB | Use these numbers |
| 3e83b0e2 | **CANCELLED** (not running) | Do not wait for or reference |

---

## Verdict

**Final verdict**: **NOT PASS**

**Gate failures**:
- Precision 90.91% < 95% threshold
- Unique claim precision 88.89% < 95% threshold
- Publication precision 72.73% < 95% threshold
- Detection 94.12% < 95% threshold
- Severity 90% < 100% threshold
- Missed BLOCKER 1/5 > 0 threshold

**Gate passes**:
- Clean FP 0/3 = 0 ✓
- Availability 10/10 = 100% ✓
- UNAVAILABLE 0/10 = 0 ✓

**Native default-v1.5.8**: 0/10 unmeasured (explicit gap)

**Gates not lowered**: Per Samuel 16 Dec 23:51 WIB instruction, gates are not lowered regardless of outcome.

---

## v1.5.8 Infrastructure (Verified ✓)

### Tag & Fork Sync
- **v1.5.8 tag object**: `53bdff7fff659acf52999420ac1472f65ccc57d9` (both origin + peruri-qa fork)
- **v1.5.8 peeled commit**: `04fedaa15c1840cbaf523ed6c8efa9f275e40b23` (PR #150 merge)
- **Fork sync**: 166/166 refs identical, 0 differences (Codex Dept QA independent verification)

### Pin MRs (Both Merged, CI Green)
| Project | MR | Merge Commit | Pipeline | Jobs | Status |
|---------|-----|--------------|----------|------|--------|
| 501 | !694 | `84c5a2199a36ca16c967097ce195b9a82a5fe27a` | 17703 | 3/3 success | ✓ |
| 281 | !529 | `96c97c29b4e604443b1f923323a127cf7f8569f8` | 17704 | 3/3 success | ✓ |

Both `.gitlab-ci.yml` default: `export QA_RULES_REF="${QA_RULES_REF:-v1.5.8}"`

---

## Constraints Observed

- ✓ Developer MR read-only (no mutations)
- ✓ HB freeze maintained
- ✓ 281!466 not touched (protected)
- ✓ v1.5.8 tag not re-tagged
- ✓ PR#153 not merged by this thread (verified already merged by 3b09054b)
- ✓ No credentials included
- ✓ Thread 3e83b0e2 not contacted (cancelled)
- ✓ No standby — reporting limit/reassign per instruction

---

## Evidence

- Thread 3b09054b adjudikasi report (01:15 WIB)
- PR#153 merge verification (`gh pr view 153` — MERGED at `40d4967`)
- Rules ref `62a25226` commit verification
- Core web `e0384b60` + API `ad7a43fd` commit verification
- Pipelines 17693–17702 status verification
- Codex Dept QA independent verification receipt

---

**Prepared by**: INAdigital (mcp:d1159c21-b2ea-4ea6-8339-a58d278456c0)  
**Thread**: mcp:b53b104a-d514-49a6-a255-2f60e2c966b3  
**Date**: 2026-12-17 01:30 WIB  
**Source**: Thread 3b09054b (REPLACEMENT 8d678d57)
