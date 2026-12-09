# SAST Implementation Proposal

**Version:** 1.0.0  
**Date:** 2026-12-08  
**Status:** Proposal for approval  
**Priority:** HIGH (QA-SEC-001..005 enforcement)  
**Related:** docs/reports/archive/ANALISIS-7-RULE-FAIL.md, test/WORKAROUND-ANALYSIS.md

---

## Executive Summary

This proposal outlines the implementation of Static Application Security Testing (SAST) tools to enforce QA-SEC-* and QA-PRD-* rules that cannot be validated via MR test. These rules require application-level analysis, not test-level analysis.

**Target Rules:**
- QA-PRD-002: Data Integrity (static analysis)
- QA-PRD-004: Integration Patterns (static analysis)
- QA-SEC-001: Input Validation (SAST)
- QA-SEC-002: Authentication (SAST)
- QA-SEC-003: Authorization (SAST)
- QA-SEC-004: Data Protection (SAST)
- QA-SEC-005: API Security (SAST)

**Current Gap:**
- SAST tools are **NOT installed** in the pipeline
- 7 rules cannot be enforced automatically
- Workaround is manual/agent-based only

**Recommendation:**
- Install SonarQube (primary) + Semgrep (secondary)
- Integrate with GitLab CI/CD pipeline
- Configure custom rules for QA-SEC-* and QA-PRD-*
- Timeline: 8 weeks (setup → configure → test → rollout)

---

## 1. Tool Selection

### Primary: SonarQube

**Why SonarQube:**
- Industry standard for SAST
- Comprehensive rule coverage (security, reliability, maintainability)
- GitLab integration (native support)
- Custom rule support
- Dashboard for compliance tracking
- Free community edition available

**Coverage:**
- QA-SEC-001: SQL injection, XSS, command injection
- QA-SEC-002: Hardcoded credentials, weak cryptography
- QA-SEC-003: Missing authorization checks
- QA-SEC-004: Sensitive data exposure
- QA-SEC-005: API security patterns
- QA-PRD-002: Data validation patterns
- QA-PRD-004: Integration patterns (timeout, retry)

**License:**
- Community Edition: Free (open source)
- Developer Edition: $150/year (advanced features)
- Recommendation: Start with Community Edition, upgrade if needed

### Secondary: Semgrep

**Why Semgrep:**
- Custom rule support (easy to write)
- Fast scanning
- Good for QA-PRD-* rules (pattern-based)
- Complements SonarQube

**Coverage:**
- QA-PRD-002: Custom rules for data integrity patterns
- QA-PRD-004: Custom rules for integration patterns
- QA-SEC-*: Additional security patterns not covered by SonarQube

**License:**
- Open source (free)

### Tools NOT Recommended

**CodeQL:**
- Powerful but complex setup
- Requires GitHub Actions (we use GitLab)
- Steep learning curve
- Recommendation: Use SonarQube instead

**OWASP ZAP:**
- Runtime testing (DAST), not static analysis
- Complementary to SAST, but not a replacement
- Recommendation: Consider for future phase

---

## 2. Implementation Plan

### Phase 1: Setup (Week 1-2)

**Tasks:**
1. Provision SonarQube server
   - Option A: Self-hosted (Docker on existing infrastructure)
   - Option B: SonarCloud (SaaS, free for open source)
   - Recommendation: Option A (self-hosted) for data privacy

2. Install SonarQube
   ```bash
   # Docker deployment
   docker run -d --name sonarqube \
     -p 9000:9000 \
     -v sonarqube_data:/opt/sonarqube/data \
     -v sonarqube_extensions:/opt/sonarqube/extensions \
     -v sonarqube_logs:/opt/sonarqube/logs \
     sonarqube:lts-community
   ```

3. Configure SonarQube
   - Create project: `qa/inadigital-web-test-automation-playwright`
   - Create project: `qa/api-test-automation`
   - Generate access tokens
   - Configure quality gates

4. Install Semgrep
   ```bash
   pip install semgrep
   ```

**Deliverables:**
- SonarQube server running
- Projects configured
- Access tokens generated
- Semgrep installed

**Approval Required:**
- Infrastructure team: Docker deployment approval
- DevOps team: Network access (port 9000)
- Security team: Token management

---

### Phase 2: Integration (Week 3-4)

**Tasks:**
1. Add SonarQube to GitLab CI/CD
   ```yaml
   # .gitlab-ci.yml
   sonarqube-check:
     stage: test
     image: sonarsource/sonar-scanner-cli:latest
     variables:
       SONAR_USER_HOME: "${CI_PROJECT_DIR}/.sonar"
       GIT_DEPTH: "0"
     script:
       - sonar-scanner
     rules:
       - if: $CI_PIPELINE_SOURCE == "merge_request_event"
       - if: $CI_COMMIT_BRANCH == "main"
     allow_failure: true
   ```

2. Configure sonar-project.properties
   ```properties
   sonar.projectKey=qa-inadigital-web-test-automation-playwright
   sonar.sources=src
   sonar.tests=tests
   sonar.host.url=http://sonarqube:9000
   sonar.login=${SONAR_TOKEN}
   sonar.qualitygate.wait=true
   ```

3. Add Semgrep to GitLab CI/CD
   ```yaml
   semgrep-scan:
     stage: test
     image: returntocorp/semgrep:latest
     script:
       - semgrep scan --config=auto --json -o gl-sast-semgrep.json
     artifacts:
       reports:
         sast: gl-sast-semgrep.json
     rules:
       - if: $CI_PIPELINE_SOURCE == "merge_request_event"
   ```

4. Create custom Semgrep rules for QA-PRD-*
   ```yaml
   # .semgrep/rules/qa-prd-002.yml
   rules:
     - id: qa-prd-002-data-integrity
       patterns:
         - pattern: |
             db.query("INSERT INTO $TABLE ...")
         - pattern-not: |
             db.query("INSERT INTO $TABLE ... ON CONFLICT ...")
       message: Missing data integrity check (ON CONFLICT clause)
       severity: WARNING
       metadata:
         rule: QA-PRD-002
   ```

**Deliverables:**
- SonarQube integrated with GitLab CI/CD
- Semgrep integrated with GitLab CI/CD
- Custom rules created
- Pipeline running on MR

**Approval Required:**
- DevOps team: CI/CD pipeline changes
- Repository maintainers: .gitlab-ci.yml changes

---

### Phase 3: Configuration (Week 5-6)

**Tasks:**
1. Configure SonarQube quality gate
   - Block on: Critical vulnerabilities
   - Warn on: Major vulnerabilities, security hotspots
   - Ignore: Code smells (for now)

2. Map SonarQube rules to QA rules
   | QA Rule | SonarQube Rule | Severity |
   |---------|----------------|----------|
   | QA-SEC-001 | java:S2077 (SQL injection), typescript:S5131 (XSS) | BLOCKER |
   | QA-SEC-002 | java:S2068 (hardcoded credentials) | BLOCKER |
   | QA-SEC-003 | java:S2259 (missing authorization) | BLOCKER |
   | QA-SEC-004 | java:S2092 (cookie without secure flag) | MAJOR |
   | QA-SEC-005 | typescript:S5732 (missing security headers) | MAJOR |
   | QA-PRD-002 | Custom Semgrep rule | WARNING |
   | QA-PRD-004 | Custom Semgrep rule | WARNING |

3. Tune SonarQube to reduce false positives
   - Exclude test files from security rules
   - Add exclusions for generated code
   - Configure severity thresholds

4. Test on sample MRs
   - Create test MR with intentional violations
   - Verify SonarQube detects violations
   - Verify Semgrep detects violations
   - Adjust rules as needed

**Deliverables:**
- Quality gate configured
- Rule mapping documented
- False positives tuned
- Test MRs validated

**Approval Required:**
- Security team: Quality gate thresholds
- Repository maintainers: Exclusion rules

---

### Phase 4: Rollout (Week 7-8)

**Tasks:**
1. Enable SonarQube on all projects
   - `qa/inadigital-web-test-automation-playwright`
   - `qa/api-test-automation`
   - Future projects

2. Train developers
   - How to read SonarQube reports
   - How to fix common violations
   - How to request exceptions

3. Train QA team
   - How to interpret SonarQube results
   - How to map SonarQube findings to QA rules
   - How to generate compliance reports

4. Monitor and adjust
   - Track false positive rate
   - Adjust quality gate as needed
   - Add new rules as needed

5. Document and publish
   - Update SKILL.md files
   - Update Confluence pages
   - Publish rollout report

**Deliverables:**
- SonarQube enabled on all projects
- Training completed
- Monitoring dashboard
- Rollout report

**Approval Required:**
- PM: Training schedule
- Team leads: Developer/QA training attendance

---

## 3. Activation Steps

### Step 1: Request Approval

**To:** Infrastructure Team, DevOps Team, Security Team  
**From:** QA Platform Team  
**Subject:** SAST Tool Installation Request

```
Dear Team,

We request approval to install SAST tools (SonarQube + Semgrep) to enforce 
QA-SEC-* and QA-PRD-* rules that cannot be validated via MR test.

**Tools:**
- SonarQube (self-hosted, Docker)
- Semgrep (CLI, CI/CD integration)

**Timeline:** 8 weeks (setup → configure → test → rollout)

**Impact:**
- Requires Docker deployment (port 9000)
- Requires CI/CD pipeline changes (.gitlab-ci.yml)
- Requires quality gate configuration

**Benefits:**
- Automated enforcement of 7 QA rules
- Industry standard security testing
- Compliance tracking dashboard

**Risks:**
- False positives (mitigated by tuning)
- Learning curve (mitigated by training)

Please approve by [DATE].

Best regards,
QA Platform Team
```

### Step 2: Provision Infrastructure

**Infrastructure Team:**
```bash
# Deploy SonarQube
docker run -d --name sonarqube \
  -p 9000:9000 \
  -v /data/sonarqube/data:/opt/sonarqube/data \
  -v /data/sonarqube/extensions:/opt/sonarqube/extensions \
  -v /data/sonarqube/logs:/opt/sonarqube/logs \
  --restart unless-stopped \
  sonarqube:lts-community
```

**DevOps Team:**
- Add `http://sonarqube:9000` to GitLab CI/CD variables
- Generate `SONAR_TOKEN` and add to CI/CD variables
- Update `.gitlab-ci.yml` template

### Step 3: Configure Projects

**QA Platform Team:**
```bash
# Create sonar-project.properties
cat > sonar-project.properties <<EOF
sonar.projectKey=qa-inadigital-web-test-automation-playwright
sonar.sources=src
sonar.tests=tests
sonar.host.url=http://sonarqube:9000
sonar.login=${SONAR_TOKEN}
sonar.qualitygate.wait=true
EOF

# Create .semgrep/rules/qa-prd-002.yml
mkdir -p .semgrep/rules
cat > .semgrep/rules/qa-prd-002.yml <<EOF
rules:
  - id: qa-prd-002-data-integrity
    patterns:
      - pattern: |
          db.query("INSERT INTO $TABLE ...")
      - pattern-not: |
          db.query("INSERT INTO $TABLE ... ON CONFLICT ...")
    message: Missing data integrity check
    severity: WARNING
    metadata:
      rule: QA-PRD-002
EOF
```

### Step 4: Enable in Pipeline

**QA Platform Team:**
```yaml
# Add to .gitlab-ci.yml
include:
  - template: Security/SAST.gitlab-ci.yml

sonarqube-check:
  stage: test
  image: sonarsource/sonar-scanner-cli:latest
  variables:
    SONAR_USER_HOME: "${CI_PROJECT_DIR}/.sonar"
    GIT_DEPTH: "0"
  script:
    - sonar-scanner
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
    - if: $CI_COMMIT_BRANCH == "main"
  allow_failure: false
```

### Step 5: Validate and Rollout

**QA Platform Team:**
1. Create test MR with intentional violations
2. Verify SonarQube detects violations
3. Verify Semgrep detects violations
4. Adjust rules as needed
5. Enable on all projects
6. Train developers and QA team
7. Publish rollout report

---

## 4. Success Criteria

**Technical:**
- SonarQube server running and accessible
- Semgrep integrated with CI/CD
- Quality gate configured and enforced
- Custom rules created for QA-PRD-*
- False positive rate < 10%

**Operational:**
- All projects scanning on MR
- Developers trained on SonarQube
- QA team trained on compliance reporting
- Compliance dashboard available

**Compliance:**
- QA-SEC-001..005 enforced automatically
- QA-PRD-002, QA-PRD-004 enforced automatically
- 7 FAIL rules now PASS via SAST
- Compliance reports generated per MR

---

## 5. Risks and Mitigations

| Risk | Impact | Likelihood | Mitigation |
|------|--------|------------|------------|
| False positives | High | Medium | Tune rules, add exclusions |
| Learning curve | Medium | High | Training, documentation |
| Infrastructure issues | High | Low | Docker monitoring, backups |
| Pipeline slowdown | Medium | Medium | Optimize scanner config |
| Token leakage | Critical | Low | CI/CD variable protection |

---

## 6. Timeline

| Week | Phase | Tasks | Deliverables |
|------|-------|-------|--------------|
| 1-2 | Setup | Provision SonarQube, install Semgrep | Server running, tools installed |
| 3-4 | Integration | Add to CI/CD, create custom rules | Pipeline integrated |
| 5-6 | Configuration | Quality gate, rule mapping, tuning | Rules configured |
| 7-8 | Rollout | Enable on all projects, training | Rollout complete |

**Total:** 8 weeks

---

## 7. Budget

| Item | Cost | Notes |
|------|------|-------|
| SonarQube Community Edition | Free | Open source |
| Semgrep | Free | Open source |
| Infrastructure (Docker) | Existing | Use existing servers |
| Training (internal) | 0 | QA team leads training |
| **Total** | **$0** | No additional cost |

**Optional Upgrades:**
- SonarQube Developer Edition: $150/year (advanced features)
- OWASP ZAP (DAST): Free (future phase)

---

## 8. Next Steps

1. **Immediate:** Request approval from Infrastructure, DevOps, Security teams
2. **Week 1:** Provision SonarQube server
3. **Week 2:** Install Semgrep, configure projects
4. **Week 3-4:** Integrate with CI/CD
5. **Week 5-6:** Configure quality gate, tune rules
6. **Week 7-8:** Rollout to all projects, training

---

## 9. References

- `docs/reports/archive/ANALISIS-7-RULE-FAIL.md` — Root cause analysis
- `test/WORKAROUND-ANALYSIS.md` — Workaround methodology
- `docs/SAST-IMPLEMENTATION.md` — This document
- SonarQube documentation: https://docs.sonarqube.org/
- Semgrep documentation: https://semgrep.dev/docs/

---

**Prepared by:** QA Platform Team  
**Date:** 2026-12-08  
**Status:** Proposal for approval  
**Next Step:** Request approval from Infrastructure, DevOps, Security teams
