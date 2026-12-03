# Fase 3 Plan: Expansion & Measurement

**Target Start:** After Fase 2 completion (v0.3.0 merged)  
**Duration:** 6-8 weeks  
**Owner:** Samuel  
**Status:** Approved by Samuel (2026-12-04)

---

## 1. Objective

Expand AI review coverage to frontend and security domains, activate AI review in app repos (advisory mode), establish KPI tracking, and define exit criteria for measuring success.

---

## 2. Scope

### 2.1 New Rule Domains

Add 3 new rule domains to qa-agent-skills:

#### Domain 1: security-privacy (Priority: FIRST)
**Target:** OWASP Top 10, data protection, authentication/authorization patterns

**Example Rules:**
- `QA-SEC-001`: Input validation (sanitize all user input, parameterized queries)
- `QA-SEC-002`: Authentication (password hashing, session management, MFA)
- `QA-SEC-003`: Authorization (role-based access control, principle of least privilege)
- `QA-SEC-004`: Data protection (PII encryption, secure storage, GDPR compliance)
- `QA-SEC-005`: API security (rate limiting, JWT validation, CORS configuration)

**Source:** OWASP Top 10, QA-GEN-002 security testing matrix, internal security guidelines (public-safe extraction)

**Rationale:** Highest impact domain, addresses critical security concerns first.

#### Domain 2: frontend-stack
**Target:** React/Vue/Angular best practices, component design, state management, accessibility (WCAG 2.1)

**Example Rules:**
- `QA-FE-001`: Component structure (props validation, default values, prop-types)
- `QA-FE-002`: State management (avoid prop drilling, use context/redux appropriately)
- `QA-FE-003`: Accessibility (ARIA labels, keyboard navigation, color contrast)
- `QA-FE-004`: Performance (memoization, lazy loading, bundle size)
- `QA-FE-005`: Security (XSS prevention in React, dangerouslySetInnerHTML warnings)

**Source:** Extract from web-test-core review prompts, WCAG 2.1 guidelines

#### Domain 3: product-rules
**Target:** Product-specific patterns, domain-driven design, business logic validation

**Example Rules:**
- `QA-PRD-001`: Business logic validation (edge cases in workflows, state transitions)
- `QA-PRD-002`: Data integrity (foreign key constraints, cascade rules, audit trails)
- `QA-PRD-003`: User experience (error messages, loading states, empty states)
- `QA-PRD-004`: Integration patterns (third-party API resilience, retry logic, circuit breakers)

**Source:** Extract from PRD review guidelines, common product patterns (public-safe only)

---

### 2.2 AI Review in App Repos

**Goal:** Activate AI review in 2-3 app repos (not just test-core repos)

**Target Repos:**
1. `api-test-automation` (GitLab) - API test scenarios
2. `web-test-automation` (GitLab) - Web test scenarios
3. `mobile-test-automation` (GitLab) - Mobile test scenarios (if exists)

**Implementation:**
- Add `.gitlab-ci.yml` job that runs AI review on MR
- Use qa-agent-skills v0.3.0 rules (pinned)
- Advisory mode only (no blocking, comments only)
- Same review prompt structure as test-core repos

**Configuration:**
```yaml
ai-review:
  stage: review
  script:
    - python3 scripts/ai_review_inline.py --mr-id $CI_MERGE_REQUEST_IID
  rules:
    - if: $CI_MERGE_REQUEST_IID
  allow_failure: true  # Advisory mode
```

**Success Criteria:**
- AI review runs on every MR
- Findings posted as comments (not blocking)
- Developer feedback collected (useful? noise?)

---

### 2.3 KPI Trend Dashboard

**Goal:** Visualize AI review effectiveness over time

**Metrics to Track:**
1. **Findings per MR** (BLOCKER / WARNING / SUGGESTION)
   - Trend: should decrease over time as developers learn
   - Target: 50% reduction in BLOCKER over 3 months

2. **Fix rate** (percentage of findings fixed in same MR)
   - Trend: should increase as developers internalize rules
   - Target: 80% fix rate by month 3

3. **False positive rate** (findings marked as "not applicable")
   - Trend: should decrease as rules are refined
   - Target: <10% false positive rate

4. **Time to resolve** (hours from MR creation to all findings resolved)
   - Trend: should decrease as developers learn
   - Target: <4 hours average by month 3

5. **Rule coverage** (percentage of rules with 0 violations in last 30 days)
   - Trend: should increase as rules are refined
   - Target: 70% of rules have 0 violations by month 3

**Dashboard Tool:** Static HTML (chosen by Samuel)
- Simplest approach, no infrastructure dependency
- Can migrate to Grafana + PostgreSQL later if needed

**Data Collection:**
- Parse AI review comments from GitHub/GitLab API
- Extract finding counts, fix status, resolution time
- Store in JSON/CSV, generate HTML report weekly

---

### 2.4 Exit Criteria

**Goal:** Define when AI review is "successful" and can be considered production-ready

**Exit Criteria (all must be met):**

1. **Findings per MR trend:**
   - BLOCKER findings per MR decrease for 2 consecutive months
   - WARNING findings per MR decrease for 2 consecutive months
   - Measurement period: 3 months minimum

2. **Developer adoption:**
   - 80% of MRs have 0 BLOCKER findings after AI review
   - 60% of MRs have 0 WARNING findings after AI review
   - Measurement period: Last 30 days

3. **False positive rate:**
   - <10% of findings marked as "not applicable" or "false positive"
   - Measurement period: Last 30 days

4. **Rule stability:**
   - No rule redefined or removed in last 60 days
   - Only additive changes (new rules) allowed
   - Ensures rules are stable and well-tested

5. **A/B test results:**
   - Group A (with self-check) has ≥50% fewer BLOCKER than Group B
   - Group A has ≥30% fewer WARNING than Group B
   - Sample size: 5 MRs per group minimum

**If exit criteria met:**
- AI review considered "production-ready"
- Can expand to more repos
- Can consider making BLOCKER findings mandatory (no advisory mode)

**If exit criteria not met after 6 months:**
- Re-evaluate rule quality
- Refine review prompts
- Extend measurement period
- Consider alternative approaches

---

## 3. Timeline

### Week 1-2: Rule Domain Expansion
- [ ] Extract security-privacy rules from OWASP + QA-GEN-002 (PRIORITY)
- [ ] Extract frontend-stack rules from web-test-core prompts
- [ ] Extract product-rules from PRD guidelines
- [ ] Write 15 new rules (5 per domain)
- [ ] Update qa-agent-skills to v0.4.0

### Week 3-4: App Repo Integration
- [ ] Add AI review job to api-test-automation
- [ ] Add AI review job to web-test-automation
- [ ] Test advisory mode (comments only, no blocking)
- [ ] Collect developer feedback

### Week 5-6: KPI Dashboard
- [ ] Design data collection script (GitHub/GitLab API)
- [ ] Build static HTML report generator
- [ ] Generate first dashboard (baseline)
- [ ] Share with team

### Week 7-8: Measurement & Reporting
- [ ] Collect 2 weeks of data
- [ ] Analyze trends
- [ ] Generate progress report
- [ ] Decide: continue, refine, or exit

---

## 4. Risks & Mitigation

### Risk 1: Rule Quality
**Risk:** New rules have high false positive rate  
**Mitigation:** Test rules on 5 MRs before publishing, iterate based on feedback

### Risk 2: Developer Resistance
**Risk:** Developers ignore AI review comments  
**Mitigation:** Start with advisory mode, collect feedback, refine rules to reduce noise

### Risk 3: Measurement Complexity
**Risk:** KPI tracking requires too much manual work  
**Mitigation:** Automate data collection with scripts, start simple (static HTML)

### Risk 4: Scope Creep
**Risk:** Fase 3 expands beyond 6-8 weeks  
**Mitigation:** Time-box each phase, prioritize rule quality over quantity

---

## 5. Success Metrics

**Quantitative:**
- 15 new rules published (5 per domain)
- 2-3 app repos with AI review active
- KPI dashboard operational
- Exit criteria defined and measurable

**Qualitative:**
- Developer feedback positive (AI review is helpful, not noisy)
- Rules are clear and actionable
- Dashboard provides useful insights
- Exit criteria are realistic and achievable

---

## 6. Dependencies

- **Fase 2 completion:** v0.3.0 merged in both cores
- **A/B test results:** Need data from 10 MRs (5 Group A, 5 Group B)
- **Developer availability:** Need feedback from 2-3 developers
- **Infrastructure:** GitHub/GitLab API access for data collection

---

## 7. Open Questions (Resolved 2026-12-04)

All questions answered by Samuel:

1. **Which app repos to target first?** ✅ DECIDED: api-test-automation
   - Rationale: Most active repo, easiest to integrate first
   
2. **Dashboard tool preference?** ✅ DECIDED: Static HTML
   - Rationale: Simplest approach, no infrastructure dependency
   
3. **Exit criteria timeline?** ✅ DECIDED: 3 months minimum, 6 months maximum
   - Rationale: Sufficient time to measure trends without over-committing
   
4. **Rule priority?** ✅ DECIDED: security-privacy → frontend-stack → product-rules
   - Rationale: Security has highest impact, addresses critical concerns first

---

## 8. Next Steps

1. **Week 1: security-privacy rules** (DeepSeek)
   - Extract from OWASP Top 10 + QA-GEN-002 security testing matrix
   - Write 5 rules: QA-SEC-001 through QA-SEC-005
   - Validate against existing codebase
   
2. **Week 2: frontend-stack + product-rules** (DeepSeek)
   - Extract frontend-stack from web-test-core prompts
   - Extract product-rules from PRD guidelines
   - Write 10 rules total, update to v0.4.0
   
3. **Week 3: api-test-automation integration** (DeepSeek + Samuel)
   - Add AI review job to GitLab CI
   - Test advisory mode
   - Collect developer feedback
   
4. **Week 4-6: KPI dashboard** (DeepSeek)
   - Build static HTML report generator
   - Parse GitHub/GitLab API for metrics
   - Generate baseline dashboard
   
5. **Week 7-8: Measurement & reporting** (Samuel + DeepSeek)
   - Analyze trends
   - Generate progress report
   - Decide: continue, refine, or exit

---

**Document Version:** 1.0  
**Created:** 2026-12-04  
**Author:** DeepSeek Agent  
**Status:** Draft - awaiting Samuel review  
**Owner:** Samuel
