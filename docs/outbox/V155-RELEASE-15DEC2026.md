# v1.5.5 release verification — 15 December 2026

## 15 Dec 2026 20:39 WIB (cycle v1.5.5-final)

Overall **NO-GO**. `v1.5.5` release (`48448f0`), consumer pins (`501 !674`, `281 !516`), and live controlled dummy retests (`501 !675/!676`, `281 !517/!518`) are complete and verified. All five consumer output/normalization defects exposed in v1.5.4 are fixed live under `qa-agent-skills@v1.5.5`, and all four controlled dummies are closed unmerged with deleted branches (`404`). However, organic v1.5.5 coverage remains `0/7`, organic precision/severity/missed-BLOCKER gates remain unmeasured, and pre-existing Java `R27`/`R28` misses remain.

- **Release & fork sync:** PR #113 merged `48448f020a75bee089770b3bd8b332d697b18e4f`; immutable annotated tag `v1.5.5` (`e8435e932339d8713329e117e8c5522b5822b705`) peels to `48448f0`; origin and GitHub `peruri-qa` fork match 125/125 branch/tag refs (`docs/reports/v155-ref-sync.json`).
- **Offline regressions & lab:** 42/42 unit tests (`test/phase3` + `test_monitor_health`) pass; bounded detection lab passes `31/31` positive, `0` negative control, `R10` regression exit `0` (`docs/reports/v155-local-lab.json`).
- **Consumer pins:** `501 !674` merged `190ddd1d53285f328b3664aa9a294d49db989b43` (`2026-12-15T13:02:36.470Z`, summary `90224`, 3/3 jobs) and `281 !516` merged `e09b0fdaa6e395d0ced10b8f700f6e46d18864ec` (`2026-12-15T13:02:44.490Z`, summary `90226`, 3/3 jobs); both consumer `main` `.gitlab-ci.yml` files read back `QA_RULES_REF="${QA_RULES_REF:-v1.5.5}"` (`docs/reports/v155-pin-receipt.json`).
- **Live controlled dummy retest (`docs/reports/v155-retest-adjudication.md`):**
  - `501 !675` (positive, pipeline `17545`, 3/3 jobs, summary `90239`, inline `90233`-`90238`), `501 !676` (clean, pipeline `17546`, 3/3 jobs, summary `90231`), `281 !517` (positive, pipeline `17547`, 3/3 jobs, summary `90244`, inline `90241`-`90243`), `281 !518` (clean, pipeline `17548`, 3/3 jobs, summary `90246`).
  - Controlled availability `6/6` (2 pins + 4 dummies), `UNAVAILABLE=0`, actual `QA_RULES_REF=qa-agent-skills@v1.5.5` (`10 rule card(s), 4 knowledge entrie(s)`).
  - Scoring: consumer primary `6/8` (`4/4` web, `2/4` Java API) vs strict local `review.py` `5/8` (`4/4` web, `1/4` Java API); web auxiliary `2/2` consumer vs `1/2` strict local; incidental Java `R17` `1/1` consumer; clean controls `0/2` FP (`APPROVED`, `[MR-FORMAT]` metadata only).
  - All 5 PR #113 fixes verified live: `R17` `WARNING` in summary+inline; local/model duplicates coalesced; `R23` fix requires handling/rethrow; unsupported replacement examples stripped; clean controls `0` code findings with `(code only)` Quick Stats.
  - Shared Java misses `R27`/`R28` (`281 !517`) and local Java `R23` gap remain open.
- **Dummy cleanup:** `501 !675`, `501 !676`, `281 !517`, `281 !518` verified `state: closed`, `merged_at: null`, all 4 `dummy/*` branches `404` (`docs/reports/v155-cleanup-receipt.json`). Developer MRs (`!647`, `!663`, `!670`, `!506`, `!458`, `!453`, `!452`) and pin MRs untouched.
- **Confluence & organic monitoring:** Confluence `1315766275` published **v29** (`2026-12-15T13:38:04.765Z`, `canonical_text_match: true`, `docs/reports/v155-confluence-readback.json`). Organic coverage remains `0/7`; adoption/final receipt sent to monitoring thread `feb09255-9774-415f-a97e-79d70805be4c`.
