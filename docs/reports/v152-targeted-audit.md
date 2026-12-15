# v1.5.2 targeted audit evidence

Read-only re-audit, 15 December 2026. **Three historical misses confirmed: two BLOCKERs and one WARNING.** This is a selected regression set, not a new detector evaluation or release gate pass. Only this report and the normalized JSON fixture were added. Consumer checkouts, detector, developer MRs and HB were not changed; no commit, push, API login, mailbox access or credential inspection occurred.

Normalized fixture: [v152-targeted-audit.json](/Users/qainadigital/qa-agent-skills/test/phase3/fixtures/v152-targeted-audit.json).

## Exact revisions and findings

| Consumer | Reviewed SHA | Finding | Expected severity |
|---|---|---|---|
| 501!659, summary 89971, diff 66239 | `4401f03de640357c05d0a6330afb9ccf61bb0d71` | TC.040 lacks execution evidence despite a claim covering TC.039 and TC.040 | BLOCKER, R3/R14 |
| 281!506, summary 90071 | `2474f9343c473d95fa9ae118704e2e0d373e79e0` | Fresh login saves token but never installs it on request manager before protected flow | BLOCKER |
| 501!647, summary 90081 | `8d1b15f2492b447217f6ce2c9e7bffa69e965808` | Password grant precedes snapshot, allowing current OTP to be filtered out | WARNING |

### 501!659: scenario coverage

Saved source identifies TC.039 canvas at line 29 and TC.040 upload at line 46. Diff 66239 changes submit clicks in both branches (new lines 38 and 54). Visual inspection of the saved screenshot shows two passing result rows, both TC.039, for two canvas variants. Neither row is TC.040. Two passing variants do not establish coverage of two scenario IDs. The prior audit found no additional evidence in notes/discussions; that inventory result is inherited rather than a fresh remote query. This is missing evidence, not proof that TC.040 was never executed or failed.

The screenshot and diff were inspected in this re-audit. No application test was run. The existing import concern remains an inherited FP: the saved config barrel and TypeScript base URL support the import. Missing-evidence severity is independent of that import concern.

### 281!506: token handoff

Dependency: `api-test-core@2.28.0`, release SHA `7cbffea0f7d8cbf03943e68f5608f5d451e12e91`. The prior audit bound the release to the consumer dependency; this run inspected saved release excerpts, without refetching it.

`ProjectClient.java:440–446` stores the fresh-login token in collected data and persistent cache. The valid-cache branch explicitly installs it at line 424. The saved dependency chain establishes that storage does not install the token: `RequestSteps.java:70–77` calls `ApiClient.postRequest`; `ApiClient.java:349–352` stores the response; `Utils.java:197–199` only updates the map; `RequestManager.java:177–179` constructs authorization from its own token field. `session.feature:6–8` requires a protected request after login.

Re-ran `rtk proxy java /tmp/audit-281-506/ColdLoginAudit.java`: **2/2 assertions passed**. Cold login leaves manager token unset; valid-cache login installs it. The harness login method matches the saved reviewed consumer method exactly. External request, response, configuration and storage effects are stubs using synthetic inputs. This proves the branch handoff omission under those controlled conditions, not a live-service failure. A pre-existing stale token is also a risk; that variant was not separately asserted.

### 501!647: cutoff ordering

Dependency: `web-test-core@2.46.0`, local tag SHA `f22085973a8bad247e3edefa38d33a3c80a339cf`. Prior source inspection at the reviewed SHA places the password grant at `auth/auth.ts:45–57` before `preExtractionSnapshot()`, with cutoff forwarded at lines 65–66. Consumer statement order is inherited from the audit artifact, not read from the different local checkout head.

The pinned dependency captures the snapshot time and the MailQA filter accepts only messages strictly newer than that cutoff. Re-executed the **actual filter body** from `src/utils/mail-extractor/mailqa/MailqaExtractor.ts` with synthetic timestamps: a message at 1000 is rejected by a late cutoff of 1001 and accepted by an early cutoff of 999. **2/2 assertions passed.** No imported extractor module, mailbox or authentication flow was executed. The failure depends on delivery timing, so expected severity remains WARNING.

## Current measurements versus historical metrics

Current targeted validation: **3/3 selected candidates confirmed**, 0 rejected, 0 unresolved; expected severity distribution **2 BLOCKER, 1 WARNING**. Offline execution: **4/4 assertions passed** across two isolated reproductions. Screenshot validation is an inspection, not an additional executable assertion.

No detector was run or modified. Current detector TP, FP, FN, precision, recall and severity accuracy are **not measured**. The three known historical FNs are expected regression labels, not evidence that a proposed fix detects them. Selection on known misses prevents any population FN-rate estimate.

The following figures are inherited historical adjudications, retained only for provenance. They were not rescored by this targeted run and must not be combined with the 4/4 offline assertion result.

| Historical stratum | TP | FP | Other | Missed finding |
|---|---:|---:|---|---|
| !659 latest summary groups | 1 | 1 | 1 non-rule suggestion | 1 BLOCKER |
| !647 latest summary | 1 | 0 | cosmetic title finding | 1 WARNING |
| !647 additional v1.5.1 inline findings | 1 | 2 | resolved lifecycle retained | same WARNING; do not duplicate |
| !506 latest summary groups | 2 | 1 | severity correct on 0/2 TP | 1 BLOCKER |

Historical !506 precision is 2/3, with URL maintainability expected SUGGESTION and weak assertion expected WARNING. Its logging FP classification is the prior audit's adjudication. Historical !647 title/diagnostic TP severities were SUGGESTION. The targeted run does not validate every historical TP/FP or re-evaluate old tag-placement comments.

## Requirements for bounded context helper checks

1. **Scenario evidence coverage:** accept normalized changed scenario IDs, claimed IDs, artifact-to-SHA binding, evidenced IDs and completeness status. Compare sets after collapsing parameter variants. Emit the missing-evidence BLOCKER only with an established affected branch and complete inspected evidence inventory. A title claim or number of passing rows is insufficient. Missing/unreadable artifacts must produce incomplete context, never invented coverage. Negative control: both IDs have evidence; two rows for only TC.039 must still expose missing TC.040.
2. **Fresh-login token installation:** follow the bounded login helper, storage helper, pinned request API and protected-request caller. Distinguish cache validity branches and direct/indirect installation. Storage alone is not installation. Require verified absence of implicit dependency installation before the BLOCKER. Negative control: explicit or verified helper-mediated installation on the fresh path suppresses the finding. Missing dependency context must remain unknown.
3. **OTP snapshot ordering:** track executed snapshot, trigger and cutoff forwarding order; consult pinned provider semantics. Comments cannot override statement order. A grant before a strict timestamp snapshot supports WARNING for timing-dependent loss. Negative control: snapshot before grant suppresses the order finding. Unknown trigger or filter semantics must remain unknown; do not generalize MailQA strict comparison to every provider.

Each future detector evaluation must report positive, negative and unknown-context cases independently, including measured TP/FP/FN and severity results. The fixture supplies normalized facts and expected labels only; it is not an executed detector suite and does not project results after a fix.

## Provenance and limitations

Local checkout HEADs differ from reviewed revisions: 501 `71dba2005fd25777128e4e20e67c4cdf57eaa945`; 281 `054eca2c971ab2a69b095d182aa1f64a2de6af96`. Reviewed objects were unavailable in those repositories, so this run used immutable-SHA audit artifacts rather than treating local HEAD as reviewed source. Remote MR heads, subsequent fixes, registry state and evidence uploaded after the prior inventory were not queried.

- [Prior audit A](t3-thread://v2/d82c517d-28cb-4881-b5a6-1573fa893fc2/mcp:88f72c72-613f-42cf-ab1c-919f0cbae3fe), [saved ledger](/tmp/audit-v151-655-659/AUDIT.md).
- [Prior audit B](t3-thread://v2/d82c517d-28cb-4881-b5a6-1573fa893fc2/mcp:c839e7f8-b6d6-47fa-9283-44eda387df14), [saved result](/tmp/v151-audit-b.txt).
- [Prior audit C](t3-thread://v2/d82c517d-28cb-4881-b5a6-1573fa893fc2/mcp:624220d8-aa1e-42d1-a61a-137a5c4fa88a), [saved ledger](/tmp/audit-281-506/REPORT.md) and [Java harness](/tmp/audit-281-506/ColdLoginAudit.java).

SHA-256 artifact fingerprints (no source values copied):

| Artifact | SHA-256 |
|---|---|
| !659 screenshot | `316a6bc1c27a84e3becdef04abbd6a8bfd97471664c694ee843e405d1c8025d2` |
| !659 reviewed source | `4ba3ea09ce6fcdb1aca3c170a7bde83e53ae690e9a60f161bbc2ba97ad38f544` |
| !659 diff 66239 | `8047ae92228f9c40d0bd9952a0892338098ed8903c0936f2ea9f78bc6d8c7052` |
| !506 saved reviewed source | `3fb914d0365f3865e2bf4d905abe69864437c8890e6d5a88aae8c6706d38849c` |
| !506 Java harness | `f65f93514142623c72a3f698a6b258224fc176228913560902d0e159eb45da85` |

The repository fixture contains only normalized booleans, counts, scenario identifiers, public code symbols, revision identifiers and expected classifications. It contains no application accounts, endpoints, response bodies, credential values, source excerpts or actual tokens.
