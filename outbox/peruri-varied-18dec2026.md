# Peruri varied MR measurements — awaiting Samuel validation

PR: https://github.com/Samuelpangestu/qa-agent-skills/pull/200 (draft, not merged). Confluence: https://digitalperuri.atlassian.net/wiki/spaces/TEST/pages/1315143769 v15, full published read-back verified preserving prior visible text/local IDs.

Four own dummy MRs web501!768/769,API281!593/594; five source revisions reviewed, all exactSHA/v1.5.19; initial4MRtrigger4/4, allrevisiontrigger5/5. Initial4MRs rawcode1B3W3S; TP4/5seeds, uniqueprecision4/5(80%), rawpublication4/7(57.14%); two duplicate summaryentries, one unsupported APIWARNING, R19S missed, R15inlineS vs expectedW. Correct policyIDs4/7rawentries. Source-text hallucinations0; unsupported causal claims2(code leak/metadataCI). Localdetector4TP1FP1FN distinct from LLM0incrementalTP. Metadata corrections separate. Scope not freshly registry-verified; gateQAlead bypass.

Actual runtime web2passed/Speeddoctor+checkpass; APIfailedexpected200actual404 thenfixed2passed. Docs-only and finalwebcode0/0/0. Metadata-onlyedit: no newpipeline/review observed26.44seconds, bounded claim. Conflictflagsfalse4/4. Cleanup4/4closedunmerged+4branchGET404, author/title/branch/ownershipchecked; allwatchesstopped.

Flow/standard findings already escalatedPingu; no detector/severity/core/standard/skillfix or merge before Samuel decision. HBfreeze/developerMR/281!466/v1.5.19/protectedPR/test-code-v1.4.4 untouched. Full perMR/percomment table + immutableGT + logs at docs/reports/peruri-varied-18dec2026/REPORT.md. No finalPASS/GO.
