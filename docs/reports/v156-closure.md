# v1.5.6 closed NO-GO

Release rollout remains historical evidence, not a quality approval. Final v1.5.6 verdict is **NO-GO**. The !678/!679 current-head two-summary stratum has precision53/58=91.38%, bounded detection53/56=94.64%, missed3/56 including two missed R3/R14 BLOCKERs, severity52/53=98.11%. Do not combine these denominators with the later !685/!458 supplement: that supplement independently records two newly adjudicated missed BLOCKERs and different units.

Controlled v1.5.6 live detection7/8 and later offline repaired8/8 remain separate. Historical metrics are not retroactively repaired by v1.5.7. Fresh v1.5.7 organic n=0; availability, precision, detection, severity, missed rate, coverage and composite are unmeasured until independently evidenced. N/A never PASS.

Unchanged gates: availability100%, precision>=95%, detection>=95%, severity100%, missed<=10% with no missed BLOCKER, coverage>=95%, composite>=90 and all gates proven. Two HOLD skills remain HOLD; R17/R24 WARNING; R10 CI non-required without Pro/public; HB full freeze. Developer MRs GET-only, protected281!466 excluded.

Sources: [current-head ledger](v156-678-679/adjudication.md), [late supplement !685](mr685-93261146/audit.md), [late supplement !458](mr458-d0fefb93/audit.md), [v1.5.6 rollout](v156-release-verification.md).
