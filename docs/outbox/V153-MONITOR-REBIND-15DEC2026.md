# Monitoring v1.5.3 binding recovery — 15 December 2026

Scheduled-task12dec545 rebound from failed Dept QA thread to `mcp:launch:4d73b50c85ed33fb77374df4e297319ad5491b17cde754acf39426de824eb3bb` in the same project. New thread provider `codex_60a73c5f-cff9-41f3-b120-69d89066fcda`, modelgpt-6.1-sol,reasoningEffortmedium. New thread read-back:idle,itemCount0,runCount0,no latest/active run. Existing full strictv153 prompt retained in scheduled task; first scheduled run supplies it to the empty thread.

Only scheduled_tasks.thread_id,model_selection_json,updated_at were updated transactionally. Compare-before/after verified prompt,enabled,thread_modecontinue,schedule_json and next_run_at unchanged. Server list_scheduled_tasks independently returned the new binding and same schedule. No restart required for this read-back; actual execution has not yet occurred and is not claimed successful. Last failure remains recorded.

Next2026-12-15T13:14:23.695Z =20:14:23.695 WIB,interval3600000ms. The request's20:14:23Z conflicts with its20:14WIB; preserved original instant13:14Z rather than moving the schedule seven hours.

PR109 merged ataf6a206a81c13015095e0cd4b3c2f65251dd19ef after3/3 checks. API dummy511/512 and web668/669 already closed never merged with branch404; all scoring in v153-retest-adjudication.md. Consumer4/8 vs local5/8,organic0/6,NO-GO. No developer MR/core/HB changes.

Confluence1315766275 version25 published2026-12-15T12:26:16.620Z;independent published read-back canonical scorecard text matches repository,including recovered monitor binding status.
