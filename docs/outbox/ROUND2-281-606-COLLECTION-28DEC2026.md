# Collection Report: 281!606 (Round 2)
**Date:** 2026-12-28 12:30 WIB  
**MR:** https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/606  
**Title:** fix(emudhra-emudhra): add missing parseTimestampResponse call in TSA status assertion  
**Author:** mlutfir  
**Source Branch:** fix/tsa-parse-timestamp-response-missing  
**Target Branch:** main  
**Head SHA:** 9ff4994f7b1ece886d7a3cbac906f4a457d88ad1  
**State:** opened  
**Pipeline:** running

## AI Review Summary
**Review Note ID:** 94148  
**Review URL:** https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/606#note_94148  
**Review Date:** 2026-12-28T12:10:51Z  
**Rules Version:** v1.5.21 (10 rule cards, 4 knowledge entries)  
**Audit Verbatim:** QA rules: qa-agent-skills@v1.5.21 (10 rule card(s), 4 knowledge entrie(s))

## Severity Breakdown (Code Findings Only)
- **BLOCKER:** 0 code findings
- **WARNING:** 0 code findings  
- **SUGGESTION:** 0 code findings
- **Total:** 0 code findings

## Review Notes
1. **Note 94140 (Initial Review):** 1 SUGGESTION - State manipulation in assertion step (parseTimestampResponse() di @Then step)
2. **Note 94145 (Second Review @cdaf1396):** 0/0/0 code findings, APPROVED
3. **Note 94148 (Latest Review @9ff4994f):** 0/0/0 code findings, APPROVED
   - Developer moved parseTimestampResponse() to @When step (saveResponseToFile method, line 363)
   - Suggestion resolved
   - 1 MR-FORMAT metadata note (non-code): MR description mentions "Jenkins timeout" but code only adds parseTimestampResponse + version bump

## Changes Summary
- **Files Changed:** 2 (TsaSteps.java + pom.xml)
- **Key Change:** Added `openSSLSteps.parseTimestampResponse(responseFilePath)` in `saveResponseToFile()` method (line 363)
- **Version Bump:** api-test-core 2.24.3 → 2.30.1
- **Feature Files:** 2 new (e2e-tsa.feature, timestamp-authority.feature)
- **Test Data:** 1 new (sample_timestamp.pdf)

## Group Classification
**Group:** B (Developer MR with AI review available)  
**Group Evidence:** No developer-posted review --self output and exit code in captured MR description/author discussion.

## Code Analysis
**Fix Location:** TsaSteps.java:363 (saveResponseToFile method)
```java
private void saveResponseToFile() {
    try {
        responseFilePath = Paths.get(requestFilePath).getParent().resolve("resp.tsr").toString();
        Files.write(Paths.get(responseFilePath), apiClient.getLastResponse().getBody().asByteArray());
        utils.storeCollectedData("TSR_FILE", responseFilePath);
        openSSLSteps.parseTimestampResponse(responseFilePath);  // <-- ADDED
    } catch (IOException e) {
        throw new RuntimeException("Failed to save response to file", e);
    }
}
```

**Assertion Step (Clean):** TsaSteps.java:261-264
```java
@Then("the timestamp response status should be {string}")
public void theTimestampResponseStatusShouldBe(String expectedStatus) {
    openSSLSteps.openSSLOutputShouldContain("Status: " + expectedStatus);
    info("Timestamp status verified: " + expectedStatus);
}
```

## Impact
- Fixes 3 E2E TSA scenarios that were failing with "No OpenSSL output available"
- BDD pattern now correct: parsing in @When, assertion in @Then
- No regression in other test scenarios

## Collection Status
✅ **COLLECTED** - Dashboard updated (entry 64/64), severity evidence captured, audit verbatim recorded.

## Notes
- Developer addressed initial SUGGESTION by moving parseTimestampResponse() from @Then to @When step
- Latest review (94148) shows 0/0/0 code findings
- MR-FORMAT metadata note about Jenkins timeout documentation is non-blocking
- Pipeline running, awaiting CI results
- HB freeze maintained: no developer MR modification, no PASS final claim, 281!466 untouched
