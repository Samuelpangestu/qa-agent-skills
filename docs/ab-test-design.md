# A/B Test Design: Self-Check Impact Analysis

## Overview

This document describes the methodology for measuring the impact of the `review --self` CLI tool on AI review findings. The test compares MRs that use self-check before submission vs MRs that don't, to quantify the reduction in BLOCKER/WARNING findings.

## Test Objective

**Primary Question:** Does using `review --self` before opening an MR reduce the number of AI review findings?

**Hypothesis:** MRs that pass self-check will have significantly fewer WARNING and SUGGESTION findings from AI review compared to MRs without self-check. BLOCKER findings serve as a guardrail (must remain at 0).

## Test Design

### Group A: With Self-Check (5 MRs)
- Developer runs `python3 scripts/review.py --self <files>` before creating MR
- All BLOCKER findings must be fixed before MR creation
- WARNING findings should be reviewed and fixed where reasonable
- MR is created only after self-check passes (exit code 0)

### Group B: Without Self-Check (5 MRs)
- Developer creates MR without running self-check
- Standard workflow: code → commit → push → create MR
- AI review runs as usual on the MR

### Success Metrics

1. **WARNING Count**: Number of WARNING findings per MR (primary metric)
2. **SUGGESTION Count**: Number of SUGGESTION findings per MR (secondary metric)
3. **BLOCKER Count**: Number of BLOCKER findings per MR (guardrail - must remain 0)
4. **Total Findings**: Sum of all findings per MR
5. **Fix Rate**: Percentage of findings that are fixed in subsequent commits

### Target Results

| Metric | Group A (With Self-Check) | Group B (Without Self-Check) | Expected Improvement |
|--------|---------------------------|------------------------------|----------------------|
| WARNING | ≤0.56 per MR | 0.8 per MR (baseline) | ≥30% reduction |
| SUGGESTION | ≤1.12 per MR | 1.4 per MR (baseline) | ≥20% reduction |
| BLOCKER | 0 per MR | 0 per MR | Guardrail (no increase) |

## Data Collection

### What to Track

For each MR, record:

1. **MR Metadata**
   - MR number and title
   - Developer name
   - Date created
   - Files changed (count and types)
   - Lines added/removed

2. **Self-Check Results (Group A only)**
   - Command run: `python3 scripts/review.py --self <files>`
   - Exit code (0 = pass, 1 = fail)
   - Number of BLOCKER findings before fix
   - Number of WARNING findings before fix
   - Number of BLOCKER findings after fix (should be 0)
   - Number of WARNING findings after fix

3. **AI Review Results (Both groups)**
   - Number of BLOCKER findings
   - Number of WARNING findings
   - Number of SUGGESTION findings
   - List of rule IDs violated (R1-R21)
   - Categories of violations (automation-contract, code-quality, etc.)

4. **Post-Review Actions**
   - Number of fix-up commits
   - Time from MR creation to first AI review
   - Time from first AI review to all findings resolved

### Data Collection Template

Create a spreadsheet with the following columns:

```
MR# | Group | Developer | Date | Files Changed | Lines +/- | 
Self-Check BLOCKER (before) | Self-Check WARNING (before) | 
Self-Check BLOCKER (after) | Self-Check WARNING (after) |
AI Review BLOCKER | AI Review WARNING | AI Review SUGGESTION |
Rule IDs Violated | Fix-up Commits | Time to Resolve (hours)
```

## Execution Plan

### Phase 1: Preparation (Week 1)

1. **Tool Deployment**
   - Ensure `review.py` is available in qa-agent-skills repository
   - Document usage instructions for developers
   - Create quick reference guide

2. **Developer Training**
   - Brief developers on self-check tool
   - Demonstrate how to run and interpret results
   - Explain the importance of fixing BLOCKERs before MR

3. **Baseline Measurement**
   - Review last 10 MRs (without self-check) to establish baseline
   - Calculate average BLOCKER/WARNING/SUGGESTION counts
   - Identify common violation patterns

### Phase 2: Test Execution (Weeks 2-3)

1. **Group A MRs (5 MRs)**
   - Select 5 upcoming MRs for self-check testing
   - Developers run self-check before creating MR
   - Record all metrics in tracking spreadsheet
   - Ensure BLOCKERs are fixed before MR creation

2. **Group B MRs (5 MRs)**
   - Select 5 MRs for control group (no self-check)
   - Standard workflow without self-check
   - Record all metrics in tracking spreadsheet

3. **Monitoring**
   - Track progress weekly
   - Identify any issues with tool usage
   - Adjust process if needed

### Phase 3: Analysis (Week 4)

1. **Data Compilation**
   - Collect all data from tracking spreadsheet
   - Calculate averages and standard deviations
   - Compare Group A vs Group B

2. **Statistical Analysis**
   - Calculate percentage reduction in findings
   - Determine statistical significance (if sample size allows)
   - Identify patterns in violation types

3. **Report Generation**
   - Create summary report with key findings
   - Include charts/graphs showing comparison
   - Document lessons learned

## Sample Size Justification

**Why 5 MRs per group?**

- Practical constraint: Limited number of MRs in typical development cycle
- Minimum viable sample: 5 provides enough data to identify trends
- Time-boxed: 2-3 weeks of data collection is manageable
- Iterative approach: Can expand sample size if results are inconclusive

**Statistical Power:**

With n=5 per group, we can detect:
- Large effect sizes (Cohen's d > 1.0) with 80% power
- Medium effect sizes (Cohen's d > 0.8) with ~60% power
- Small effect sizes require larger sample (future iteration)

## Risk Mitigation

### Risk 1: Developer Non-Compliance
**Mitigation:** 
- Make self-check mandatory for Group A
- Provide support and troubleshooting
- Track compliance rate

### Risk 2: Inconsistent MR Complexity
**Mitigation:**
- Track files changed and lines added/removed
- Normalize findings by MR size (findings per 100 lines)
- Compare similar complexity MRs

### Risk 3: Tool Bugs or False Positives
**Mitigation:**
- Test tool thoroughly before A/B test
- Allow developers to report false positives
- Fix tool issues quickly

### Risk 4: External Factors
**Mitigation:**
- Run test in same time period (control for project phase)
- Use same developers in both groups (control for skill level)
- Document any external factors (deadlines, urgent fixes)

## Success Criteria

The A/B test is considered successful if:

1. **Primary Success:** Group A has ≥30% fewer WARNING findings than Group B (baseline: 0.8 per MR → target: ≤0.56 per MR)
2. **Secondary Success:** Group A has ≥20% fewer SUGGESTION findings than Group B (baseline: 1.4 per MR → target: ≤1.12 per MR)
3. **Guardrail:** BLOCKER findings remain at 0 in both groups (no increase)
4. **Adoption Success:** Developers report positive experience with self-check tool

**Decision Basis:** Samuel chose Option A on 2026-12-03. Since baseline BLOCKER is already 0, the test shifts focus to WARNING/SUGGESTION reduction where self-check can demonstrate value.

## Next Steps After Test

### If Successful:
1. Make self-check mandatory for all MRs
2. Integrate self-check into CI/CD pipeline
3. Expand tool coverage (more rules, more file types)
4. Share results with team and stakeholders

### If Inconclusive:
1. Increase sample size (10 MRs per group)
2. Refine self-check rules (reduce false positives)
3. Improve developer training
4. Re-run test

### If Unsuccessful:
1. Analyze root causes
2. Gather developer feedback
3. Improve tool usability
4. Consider alternative approaches

## Appendix: Example Data Entry

```
MR# | Group | Developer | Date | Files | Lines +/- | SC BLOCKER (before) | SC WARNING (before) | SC BLOCKER (after) | SC WARNING (after) | AI BLOCKER | AI WARNING | AI SUGGESTION | Rule IDs | Fix Commits | Time to Resolve
----|-------|-----------|------|-------|-----------|---------------------|---------------------|--------------------|--------------------|------------|------------|---------------|----------|-------------|----------------
#120| A     | John      | 12/4 | 3     | +150/-20  | 2                   | 4                   | 0                  | 1                  | 0          | 1          | 3             | R10, R15 | 1           | 2
#121| B     | Jane      | 12/5 | 2     | +80/-10   | N/A                 | N/A                 | N/A                | N/A                | 2          | 5          | 4             | R10, R17 | 3           | 6
```

## References

- [review.py CLI documentation](../scripts/review.py)
- [QA Agent Skills Rules](../rules/)
- [Rule Proposal Flow](../rules/rule-proposal-flow.md)

---

**Document Version:** 1.0  
**Created:** 2026-12-03  
**Author:** DeepSeek Agent  
**Status:** Ready for execution  
**Owner:** Samuel (approval required before execution)
