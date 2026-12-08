#!/bin/bash
# validate-qa-sec-rules.sh
# Static analysis for QA-SEC-001..005 (Security rules)
# Usage: ./scripts/validate-qa-sec-rules.sh [source-directory]

set -euo pipefail

SOURCE_DIR="${1:-src}"
REPORT_FILE="qa-sec-review-report.md"

echo "# QA-SEC Rules Validation Report" > "$REPORT_FILE"
echo "" >> "$REPORT_FILE"
echo "**Source Directory:** $SOURCE_DIR" >> "$REPORT_FILE"
echo "**Date:** $(date +%Y-%m-%d)" >> "$REPORT_FILE"
echo "**Rules Version:** qa-agent-skills v0.7.0" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"

QA_SEC_001=0
QA_SEC_002=0
QA_SEC_003=0
QA_SEC_004=0
QA_SEC_005=0

echo "## QA-SEC-001: Input Validation" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"

if [ -d "$SOURCE_DIR" ]; then
    SQL_INJECT=$(grep -rE "SELECT.*\+.*req\.|INSERT.*\+.*req\.|UPDATE.*\+.*req\.|f\"SELECT.*\{|f\"INSERT.*\{" --include="*.ts" --include="*.js" --include="*.py" --include="*.java" "$SOURCE_DIR" 2>/dev/null | wc -l || echo "0")
    PARAM_QUERIES=$(grep -rE "query\(\".*\?\"|query\(\".*:.*\"|prepareStatement" --include="*.ts" --include="*.js" --include="*.java" "$SOURCE_DIR" 2>/dev/null | wc -l || echo "0")
    XSS=$(grep -rE "innerHTML|outerHTML|document\.write" --include="*.ts" --include="*.js" "$SOURCE_DIR" 2>/dev/null | wc -l || echo "0")
    VALIDATION=$(grep -rE "validate|isValid|schema\.validate|Joi\.|Zod\." --include="*.ts" --include="*.js" "$SOURCE_DIR" 2>/dev/null | wc -l || echo "0")

    echo "- SQL injection patterns: $SQL_INJECT" >> "$REPORT_FILE"
    echo "- Parameterized queries: $PARAM_QUERIES" >> "$REPORT_FILE"
    echo "- XSS patterns: $XSS" >> "$REPORT_FILE"
    echo "- Validation patterns: $VALIDATION" >> "$REPORT_FILE"

    if [ "$SQL_INJECT" -gt 0 ]; then
        echo "" >> "$REPORT_FILE"
        echo "**BLOCKER:** Potential SQL injection detected" >> "$REPORT_FILE"
        grep -rEn "SELECT.*\+.*req\.|INSERT.*\+.*req\.|UPDATE.*\+.*req\.|f\"SELECT.*\{|f\"INSERT.*\{" --include="*.ts" --include="*.js" --include="*.py" --include="*.java" "$SOURCE_DIR" 2>/dev/null | head -5 >> "$REPORT_FILE" || true
        QA_SEC_001=$((QA_SEC_001 + 1))
    fi

    if [ "$XSS" -gt 0 ]; then
        echo "" >> "$REPORT_FILE"
        echo "**WARNING:** Potential XSS patterns detected" >> "$REPORT_FILE"
        QA_SEC_001=$((QA_SEC_001 + 1))
    fi

    if [ "$VALIDATION" -eq 0 ]; then
        echo "" >> "$REPORT_FILE"
        echo "**WARNING:** No input validation patterns detected" >> "$REPORT_FILE"
        QA_SEC_001=$((QA_SEC_001 + 1))
    fi
fi
echo "" >> "$REPORT_FILE"

echo "## QA-SEC-002: Authentication" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"

if [ -d "$SOURCE_DIR" ]; then
    HASHING=$(grep -rE "bcrypt|argon2|pbkdf2|scrypt" --include="*.ts" --include="*.js" --include="*.java" "$SOURCE_DIR" 2>/dev/null | wc -l || echo "0")
    PLAIN_PW=$(grep -rE "password.*=.*req\.body" --include="*.ts" --include="*.js" "$SOURCE_DIR" 2>/dev/null | wc -l || echo "0")
    SESSION=$(grep -rE "secure:.*true|httpOnly:.*true|sameSite:.*strict" --include="*.ts" --include="*.js" "$SOURCE_DIR" 2>/dev/null | wc -l || echo "0")
    JWT=$(grep -rE "jwt\.sign|jwt\.verify|expiresIn|issuer|audience" --include="*.ts" --include="*.js" "$SOURCE_DIR" 2>/dev/null | wc -l || echo "0")

    echo "- Password hashing: $HASHING" >> "$REPORT_FILE"
    echo "- Plain text password patterns: $PLAIN_PW" >> "$REPORT_FILE"
    echo "- Secure session config: $SESSION" >> "$REPORT_FILE"
    echo "- JWT patterns: $JWT" >> "$REPORT_FILE"

    if [ "$PLAIN_PW" -gt 0 ]; then
        echo "" >> "$REPORT_FILE"
        echo "**BLOCKER:** Plain text password handling detected" >> "$REPORT_FILE"
        QA_SEC_002=$((QA_SEC_002 + 1))
    fi

    if [ "$HASHING" -eq 0 ]; then
        echo "" >> "$REPORT_FILE"
        echo "**WARNING:** No password hashing detected" >> "$REPORT_FILE"
        QA_SEC_002=$((QA_SEC_002 + 1))
    fi
fi
echo "" >> "$REPORT_FILE"

echo "## QA-SEC-003: Authorization" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"

if [ -d "$SOURCE_DIR" ]; then
    AUTHZ=$(grep -rE "requirePermission|requireRole|authorize|@PreAuthorize|@Secured" --include="*.ts" --include="*.js" --include="*.java" "$SOURCE_DIR" 2>/dev/null | wc -l || echo "0")
    OWNERSHIP=$(grep -rE "user_id.*===.*current_user|resource\.owner.*===|checkOwnership" --include="*.ts" --include="*.js" "$SOURCE_DIR" 2>/dev/null | wc -l || echo "0")
    RBAC=$(grep -rE "role.*permission|RBAC|access.*control" --include="*.ts" --include="*.js" "$SOURCE_DIR" 2>/dev/null | wc -l || echo "0")

    echo "- Authorization middleware: $AUTHZ" >> "$REPORT_FILE"
    echo "- Ownership validation: $OWNERSHIP" >> "$REPORT_FILE"
    echo "- RBAC patterns: $RBAC" >> "$REPORT_FILE"

    if [ "$AUTHZ" -eq 0 ] && [ "$RBAC" -eq 0 ]; then
        echo "" >> "$REPORT_FILE"
        echo "**WARNING:** No authorization patterns detected" >> "$REPORT_FILE"
        QA_SEC_003=$((QA_SEC_003 + 1))
    fi
fi
echo "" >> "$REPORT_FILE"

echo "## QA-SEC-004: Data Protection" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"

if [ -d "$SOURCE_DIR" ]; then
    ENCRYPT=$(grep -rE "AES|crypto\.createCipher|pgcrypto|encrypted" --include="*.ts" --include="*.js" --include="*.java" "$SOURCE_DIR" 2>/dev/null | wc -l || echo "0")
    TLS=$(grep -rE "https:|tls:|ssl:" --include="*.ts" --include="*.js" "$SOURCE_DIR" 2>/dev/null | wc -l || echo "0")
    MASK=$(grep -rE "mask|redact|sanitize.*log" --include="*.ts" --include="*.js" "$SOURCE_DIR" 2>/dev/null | wc -l || echo "0")
    LEAK=$(grep -rE "console\.log.*password|console\.log.*credit.*card|logger\.info.*ssn" --include="*.ts" --include="*.js" "$SOURCE_DIR" 2>/dev/null | wc -l || echo "0")

    echo "- Encryption patterns: $ENCRYPT" >> "$REPORT_FILE"
    echo "- TLS/HTTPS patterns: $TLS" >> "$REPORT_FILE"
    echo "- Data masking patterns: $MASK" >> "$REPORT_FILE"
    echo "- Sensitive data leaks: $LEAK" >> "$REPORT_FILE"

    if [ "$LEAK" -gt 0 ]; then
        echo "" >> "$REPORT_FILE"
        echo "**BLOCKER:** Sensitive data logging detected" >> "$REPORT_FILE"
        QA_SEC_004=$((QA_SEC_004 + 1))
    fi

    if [ "$ENCRYPT" -eq 0 ]; then
        echo "" >> "$REPORT_FILE"
        echo "**INFO:** No encryption patterns detected" >> "$REPORT_FILE"
    fi
fi
echo "" >> "$REPORT_FILE"

echo "## QA-SEC-005: API Security" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"

if [ -d "$SOURCE_DIR" ]; then
    RATE=$(grep -rE "rate.*limit|RateLimiter|express-rate-limit|throttle" --include="*.ts" --include="*.js" "$SOURCE_DIR" 2>/dev/null | wc -l || echo "0")
    CORS=$(grep -rE "cors\(|CORS|allowedOrigins|Access-Control" --include="*.ts" --include="*.js" "$SOURCE_DIR" 2>/dev/null | wc -l || echo "0")
    HEADERS=$(grep -rE "X-Frame-Options|X-Content-Type-Options|Content-Security-Policy|Strict-Transport-Security" --include="*.ts" --include="*.js" "$SOURCE_DIR" 2>/dev/null | wc -l || echo "0")

    echo "- Rate limiting: $RATE" >> "$REPORT_FILE"
    echo "- CORS config: $CORS" >> "$REPORT_FILE"
    echo "- Security headers: $HEADERS" >> "$REPORT_FILE"

    if [ "$RATE" -eq 0 ]; then
        echo "" >> "$REPORT_FILE"
        echo "**WARNING:** No rate limiting detected" >> "$REPORT_FILE"
        QA_SEC_005=$((QA_SEC_005 + 1))
    fi

    if [ "$HEADERS" -eq 0 ]; then
        echo "" >> "$REPORT_FILE"
        echo "**WARNING:** No security headers detected" >> "$REPORT_FILE"
        QA_SEC_005=$((QA_SEC_005 + 1))
    fi
fi
echo "" >> "$REPORT_FILE"

echo "## Summary" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"
echo "| Rule | Status | Violations |" >> "$REPORT_FILE"
echo "|------|--------|------------|" >> "$REPORT_FILE"

for rule in "QA-SEC-001:$QA_SEC_001" "QA-SEC-002:$QA_SEC_002" "QA-SEC-003:$QA_SEC_003" "QA-SEC-004:$QA_SEC_004" "QA-SEC-005:$QA_SEC_005"; do
    name="${rule%%:*}"
    count="${rule##*:}"
    if [ "$count" -eq 0 ]; then
        echo "| $name | ✅ PASS | 0 |" >> "$REPORT_FILE"
    else
        echo "| $name | ❌ FAIL | $count |" >> "$REPORT_FILE"
    fi
done

echo "" >> "$REPORT_FILE"

TOTAL=$((QA_SEC_001 + QA_SEC_002 + QA_SEC_003 + QA_SEC_004 + QA_SEC_005))
if [ "$TOTAL" -eq 0 ]; then
    echo "**Overall Status:** ✅ PASS" >> "$REPORT_FILE"
else
    echo "**Overall Status:** ❌ FAIL ($TOTAL violations)" >> "$REPORT_FILE"
fi

echo "" >> "$REPORT_FILE"
echo "---" >> "$REPORT_FILE"
echo "Generated by qa-agent-skills v0.7.0" >> "$REPORT_FILE"

echo "Report generated: $REPORT_FILE"
echo "QA-SEC-001: $QA_SEC_001 | QA-SEC-002: $QA_SEC_002 | QA-SEC-003: $QA_SEC_003 | QA-SEC-004: $QA_SEC_004 | QA-SEC-005: $QA_SEC_005"

exit $TOTAL
