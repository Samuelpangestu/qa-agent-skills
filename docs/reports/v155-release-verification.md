# v1.5.5 release verification — 15 December 2026

Overall **NO-GO**. Release `v1.5.5`, consumer pins, and live controlled dummy retests are complete and verified: all five consumer output/normalization defects exposed in v1.5.4 are fixed live under `qa-agent-skills@v1.5.5`, and all four controlled dummies are closed unmerged with deleted branches (`404`). However, organic v1.5.5 coverage remains `0/7`, organic precision/severity/missed-BLOCKER gates are unmeasured, and pre-existing Java `R27`/`R28` misses remain.

## Release & Fork Verification

- **PR #113 merged:** `48448f020a75bee089770b3bd8b332d697b18e4f` (`fix: reconcile consumer rule IDs and file-scoped findings`), 3/3 CI checks green (`check-internal-content`, `detector-tests`, `sync`).
- **Immutable annotated tag `v1.5.5`:** tag object `e8435e932339d8713329e117e8c5522b5822b705` peels to `48448f020a75bee089770b3bd8b332d697b18e4f`.
- **Origin / GitHub `peruri-qa` fork sync 1:1:** 125/125 branch and tag refs verified identical (`docs/reports/v155-ref-sync.json`), including `v1.5.5` tag object and target commit.
- **Parser & detector regressions:** 42/42 `test/phase3` + `test_monitor_health` unit tests pass; bounded detection lab passes `31/31` positive, `0` negative control, `R10` regression exit `0` (`docs/reports/v155-local-lab.json`).

## Consumer Pins (`main` `.gitlab-ci.yml`)

- **`501 !674` (`chore/pin-qa-rules-v1.5.5`):** source SHA `4a68ef41a8feae11980fee1fbdf83d78282d0375`, merged `190ddd1d53285f328b3664aa9a294d49db989b43` at `2026-12-15T13:02:36.470Z`, pipeline `17543` (`3/3` jobs `success`), summary `90224` exact `qa-agent-skills@v1.5.5` + source SHA.
- **`281 !516` (`chore/pin-qa-rules-v1.5.5`):** source SHA `9339d55ddb18670b23c5efbef674e461e90c4c62`, merged `e09b0fdaa6e395d0ced10b8f700f6e46d18864ec` at `2026-12-15T13:02:44.490Z`, pipeline `17544` (`3/3` jobs `success`), summary `90226` exact `qa-agent-skills@v1.5.5` + source SHA.
- **Main read-back:** both `501` and `281` `main` `.gitlab-ci.yml` files verified at `export QA_RULES_REF="${QA_RULES_REF:-v1.5.5}"` (`docs/reports/v155-pin-receipt.json`).

## Live Controlled Dummy Retest (`v1.5.5`)

- **Controlled MRs:** `501 !675` (positive, pipeline `17545`), `501 !676` (clean, pipeline `17546`), `281 !517` (positive, pipeline `17547`), `281 !518` (clean, pipeline `17548`); author `samuel.gonggom`, `[TEST][DO NOT MERGE]`, `dummy/*` branches.
- **Availability (controlled only):** `12/12` MR jobs `success`, `4/4` summaries exact `qa-agent-skills@v1.5.5` (`10 rule card(s), 4 knowledge entrie(s)`) + exact head SHA, `UNAVAILABLE=0`. Combined with the 2 pin reviews, controlled availability is `6/6` (not organic precision/availability).
- **Per-finding scoring (`docs/reports/v155-retest-adjudication.md`):**
  - Live consumer primary detection: **6/8** (`4/4` web `501 !675`, `2/4` Java API `281 !517`).
  - Strict local detector (`scripts/review.py`): **5/8** (`4/4` web, `1/4` Java API). Consumer `+1` is Java `R23` (`DummyV155CatchTest.java:7`) caught by LLM prompt.
  - Web auxiliary targets (`501 !675`): **2/2** live consumer (`R23` comment-only `WARNING`, `R17` self-comparison `WARNING`) vs **1/2** strict local (`R17` self-comparison missed locally).
  - Incidental Java `R17` (`281 !517`, `DummyV155NestedTest.java:9`): **1/1** live consumer (`WARNING` in summary + inline, unsupported replacement example stripped) vs **0/1** strict local; not credited as `R28`.
  - Clean controls (`501 !676`, `281 !518`): **0/2** code FP (`0` BLOCKER/WARNING/SUGGESTION, `APPROVED`, `0 inline`, `[MR-FORMAT]` isolated to metadata).
  - Shared Java misses (`281 !517`): `R27` (`DummyV155NameTest.java`) and `R28` (`DummyV155NestedTest.java`) remain FN in both strict local and consumer LLM.
- **Cleanup verified:** all 4 dummy MRs (`501 !675/!676`, `281 !517/!518`) verified `state: closed`, `merged_at: null`, and all 4 `dummy/*` source branches verified HTTP `404 Branch Not Found` (`docs/reports/v155-cleanup-receipt.json`). Developer MRs (`501 !647/!663/!670`, `281 !452/!453/!458/!506`) and pin MRs were untouched.

## Organic Monitoring & NO-GO Verdict

- **Organic v1.5.5 coverage:** `0/7` (web `0/3`: `!647`, `!663`, `!670`; API `0/4`: `!452`, `!453`, `!458`, `!506`), separate from historical v1.5.4 `0/7` (`docs/reports/v155-organic-adoption.md`, `docs/reports/v155-organic-measured.json`).
- **Verdict:** **NO-GO** until organic coverage, organic precision/severity/missed-BLOCKER gates, and round semantic lab certification pass.
