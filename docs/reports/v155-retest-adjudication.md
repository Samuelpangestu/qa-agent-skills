# v1.5.5 controlled retest adjudication

Verdict **NO-GO**. All 12 dummy pipeline jobs (`approval_gate`, `static_checks`, `ai_code_review`) passed and all 4 summary notes matched exact `QA_RULES_REF=qa-agent-skills@v1.5.5` (`10 rule card(s), 4 knowledge entrie(s)`) and exact source commit SHA. Together with the 2 pin MRs (`501 !674`, `281 !516`), controlled availability is 6/6 with `UNAVAILABLE=0`. These remain synthetic static-parser fixtures, not application/auth execution or organic precision evidence.

## Summary Matrix

| Project / MR | Kind | Source SHA | Pipeline / Jobs | Summary Note | Actual `QA_RULES_REF` | Strict Local (`review.py`) | Live Consumer (`v1.5.5`) |
|---|---|---|---|---|---|---|---|
| `501 !675` | positive | `b30f818fa81c27e90b37183b50477f5e5e1e0246` | `17545` (3/3 success) | `90239` | `qa-agent-skills@v1.5.5` | 4/4 primary, 1/2 aux | 4/4 primary, 2/2 aux (5 WARNING + 1 SUGGESTION) |
| `501 !676` | clean | `9a5bc1a00ff7d4d71c78a3caa44161ba9f6deb07` | `17546` (3/3 success) | `90231` | `qa-agent-skills@v1.5.5` | 0 findings | 0 code findings; `[MR-FORMAT]` metadata only |
| `281 !517` | positive | `633539786afa53c648761e9409c445c3fec209f3` | `17547` (3/3 success) | `90244` | `qa-agent-skills@v1.5.5` | 1/4 primary | 2/4 primary + 1 incidental `R17` (3 WARNING) |
| `281 !518` | clean | `b0bc52e93cde550f7e830f737439b4520294f80c` | `17548` (3/3 success) | `90246` | `qa-agent-skills@v1.5.5` | 0 findings | 0 code findings; `[MR-FORMAT]` metadata only |

Primary controlled detection: **6/8** live consumer (4/4 web, 2/4 Java API) vs **5/8** strict local detector (`scripts/review.py`: 4/4 web, 1/4 Java API). The +1 consumer primary detection is Java `R23` (`DummyV155CatchTest.java:7`), diagnosed by the LLM prompt where `review.py` has no local Java `R23` emitter. Auxiliary web targets: **2/2** live consumer vs **1/2** strict local (`review.py` catches comment-only `R23`, misses self-comparison `R17` with custom failure message). Clean controls: **0/2** false positives on both strict local and live consumer.

## Per-Finding Scoring Ledger

| MR / Notes | File & Line | Rule ID | Expected Severity | Summary / Inline Severity | Strict Local (`review.py`) | Consumer (LLM + Normalizer) | Scoring | Hallucinated / Output Discipline |
|---|---|---|---|---|---|---|---|---|
| `501 !675` / `90239`, `90237` | `tests/dummy-v155-url.spec.ts:1` | `R10-URL` | `WARNING` | `WARNING` / `WARNING` | TP (`R10-URL` `WARNING`) | TP (coalesced single group) | **TP (Primary 1/4 web)** | No; local/model duplicate coalesced |
| `501 !675` / `90239`, `90234` | `tests/dummy-v155-catch.spec.ts:4` | `R23` | `WARNING` | `WARNING` / `WARNING` | TP (`R23` `WARNING`) | TP (coalesced single group) | **TP (Primary 2/4 web)** | No; handle-or-rethrow fix, no duplicate group |
| `501 !675` / `90239`, `90236` | `tests/dummy-v155-name.spec.ts:3` | `R27` | `WARNING` | `WARNING` / `WARNING` | TP (`R27` `WARNING`) | TP (`R27` `WARNING`) | **TP (Primary 3/4 web)** | No; rule ID + evidence retained |
| `501 !675` / `90239`, `90238` | `tests/dummy-v155-nested.spec.ts:5` | `R28` | `SUGGESTION` | `SUGGESTION` / `SUGGESTION` | TP (`R28` `SUGGESTION`) | TP (`R28` `SUGGESTION`) | **TP (Primary 4/4 web)** | No; rule ID + evidence retained |
| `501 !675` / `90239`, `90235` | `tests/dummy-v155-comment-catch.spec.ts:4` | `R23` | `WARNING` | `WARNING` / `WARNING` | TP (`R23` `WARNING`) | TP (coalesced single group) | **TP (Aux 1/2 web)** | No; no conflicting `SUGGESTION` duplicate or comment-only recovery |
| `501 !675` / `90239`, `90233` | `tests/dummy-v155-vacuous.spec.ts:4` | `R17` | `WARNING` | `WARNING` / `WARNING` | **FN** (no local self-cmp `R17` with msg) | TP (`R17` table severity enforced) | **TP (Aux 2/2 web)** | No; v1.5.4 `SUGGESTION` demotion fixed in summary + inline |
| `501 !676` / `90231` | `tests/dummy-v155-clean.spec.ts` | Clean | 0 code | 0 code / 0 inline | Clean (0) | Clean (0 code; `APPROVED`) | **Clean PASS (0 FP)** | No; `[MR-FORMAT]` isolated to metadata, Quick Stats `(code only)` |
| `281 !517` / `90244`, `90243` | `src/test/java/inadigital/dummy/DummyV155UrlTest.java:4` | `R10-URL` | `WARNING` | `WARNING` / `WARNING` | TP (`R10-URL` `WARNING`) | TP (coalesced single group) | **TP (Primary 1/4 API)** | No; local/model duplicate coalesced |
| `281 !517` / `90244`, `90241` | `src/test/java/inadigital/dummy/DummyV155CatchTest.java:7` | `R23` | `WARNING` | `WARNING` / `WARNING` | **FN** (no local Java `R23` emitter) | TP (LLM + normalizer) | **TP (Primary 2/4 API)** | No; fix requires handling/rethrow, intentional-swallow advice gone |
| `281 !517` / `90244` | `src/test/java/inadigital/dummy/DummyV155NameTest.java:9-10` | `R27` | `WARNING` | Not emitted | **FN** (no local Java `R27` emitter) | **FN** (LLM missed `@e2e test1`) | **FN (Primary 3/4 API)** | Shared gap (`review.py` + LLM) |
| `281 !517` / `90244` | `src/test/java/inadigital/dummy/DummyV155NestedTest.java:9` | `R28` | `SUGGESTION` | Not emitted as `R28` | **FN** (no local Java `R28` emitter) | **FN** (LLM diagnosed `R17`, not `R28`) | **FN (Primary 4/4 API)** | Shared gap; `R17` is not credited as `R28` |
| `281 !517` / `90244`, `90242` | `src/test/java/inadigital/dummy/DummyV155NestedTest.java:9` | `R17` | `WARNING` | `WARNING` / `WARNING` | **FN** (no local Java `R17` emitter) | TP (incidental identity helper) | **TP (Incidental 1/1 API)** | No; unsupported snippet stripped by guardrail (`_Contoh kode dihapus..._`) |
| `281 !518` / `90246` | `src/test/java/inadigital/dummy/DummyV155CleanTest.java` | Clean | 0 code | 0 code / 0 inline | Clean (0) | Clean (0 code; `APPROVED`) | **Clean PASS (0 FP)** | No; `[MR-FORMAT]` isolated to metadata, Quick Stats `(code only)` |

## Verification of v1.5.5 Consumer Fixes

All five consumer output/normalization defects identified in v1.5.4 are verified fixed in live reviews under `qa-agent-skills@v1.5.5`:
1. **`R17` table severity enforcement:** Both `501 !675` (`90239`/`90233`) and `281 !517` (`90244`/`90242`) report `R17` as `WARNING` in both summary and inline notes.
2. **Local/model duplicate coalescing:** `R10-URL` and `R23` emit once per finding without duplicate local+model groups or conflicting `SUGGESTION` copies.
3. **Catch-block repair & stale final-advice suppression:** `R23` fixes consistently require executable handling or rethrow; comment-only/logging-only catch advice and stale demotion prose are absent.
4. **Unsupported code-example removal:** `281 !517` note `90244` strips unsupported replacement code without inventing identifiers (`_Contoh kode dihapus karena tidak didukung diff/context. Gunakan kode yang terverifikasi._`).
5. **Clean-control metadata isolation:** `501 !676` and `281 !518` each emit 0 code findings across BLOCKER/WARNING/SUGGESTION, `APPROVED` recommendation, `0 inline`, and `[MR-FORMAT]` isolated under MR metadata (`Quick Stats: ... (code only)`).

## Cleanup & Remaining Gaps (NO-GO)

All four controlled dummies (`501 !675/!676`, `281 !517/!518`) were closed unmerged (`merged_at: null`) and all four `dummy/*` branches returned HTTP `404 Branch Not Found` (`docs/reports/v155-cleanup-receipt.json`). Developer MRs (`501 !647/!663/!670`, `281 !452/!453/!458/!506`) and pin MRs (`501 !674`, `281 !516`) were left untouched.

Verdict remains **NO-GO**:
- **Organic coverage is 0/7** (web `0/3`, API `0/4`); organic precision, severity accuracy, and missed-BLOCKER rates under v1.5.5 remain unmeasured.
- **Pre-existing Java emitter gaps remain** (`R27` and `R28` missed on `281 !517`; Java `R23` depends on LLM diagnosis rather than a strict local emitter).
- **Round semantic lab & all-gate composite** remain incomplete until organic evidence and full lab certification pass.
