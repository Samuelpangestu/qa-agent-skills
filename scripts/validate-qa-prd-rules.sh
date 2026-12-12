#!/bin/bash
# validate-qa-prd-rules.sh
# Static analysis for QA-PRD-002 (Data Integrity) and QA-PRD-004 (Integration Patterns)
# Usage: ./scripts/validate-qa-prd-rules.sh [source-directory]

SOURCE_DIR="${1:-src}"
REPORT_FILE="qa-prd-review-report.md"

echo "# QA-PRD Rules Validation Report" > "$REPORT_FILE"
echo "" >> "$REPORT_FILE"
echo "**Source Directory:** $SOURCE_DIR" >> "$REPORT_FILE"
echo "**Date:** $(date +%Y-%m-%d)" >> "$REPORT_FILE"
echo "**Rules Version:** qa-agent-skills v0.7.0" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"

# Initialize counters
QA_PRD_002_VIOLATIONS=0
QA_PRD_004_VIOLATIONS=0

echo "## QA-PRD-002: Data Integrity" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"

# Check for FK constraints in SQL files
echo "### Foreign Key Constraints" >> "$REPORT_FILE"
if [ -d "$SOURCE_DIR" ]; then
    SQL_FILES=$(find "$SOURCE_DIR" -name "*.sql" 2>/dev/null | wc -l | tr -d '[:space:]')
    FK_COUNT=$(find "$SOURCE_DIR" -name "*.sql" -exec grep -l "FOREIGN KEY" {} + 2>/dev/null | wc -l | tr -d '[:space:]')
    CASCADE_COUNT=$(find "$SOURCE_DIR" -name "*.sql" -exec grep -l "ON DELETE" {} + 2>/dev/null | wc -l | tr -d '[:space:]')
    
    echo "- SQL files found: $SQL_FILES" >> "$REPORT_FILE"
    echo "- Foreign key definitions found: $FK_COUNT" >> "$REPORT_FILE"
    echo "- CASCADE/RESTRICT rules found: $CASCADE_COUNT" >> "$REPORT_FILE"
    
    if [ "$SQL_FILES" != "0" ] && [ "$FK_COUNT" = "0" ]; then
        echo "" >> "$REPORT_FILE"
        echo "**VIOLATION:** No foreign key constraints found in SQL files" >> "$REPORT_FILE"
        QA_PRD_002_VIOLATIONS=$((QA_PRD_002_VIOLATIONS + 1))
    fi
fi
echo "" >> "$REPORT_FILE"

# Check for transactions in application code
echo "### Transaction Management" >> "$REPORT_FILE"
if [ -d "$SOURCE_DIR" ]; then
    TX_COUNT=$(grep -rE "beginTransaction|BEGIN TRANSACTION|@Transactional|transaction\(|\.query\('BEGIN|\.query\('COMMIT|\.query\('ROLLBACK" --include="*.ts" --include="*.js" --include="*.java" "$SOURCE_DIR" 2>/dev/null | wc -l | tr -d '[:space:]')
    
    echo "- Transaction usage found: $TX_COUNT" >> "$REPORT_FILE"
    
    if [ "$TX_COUNT" = "0" ]; then
        echo "" >> "$REPORT_FILE"
        echo "**WARNING:** No transaction management detected. Multi-step operations may lack atomicity." >> "$REPORT_FILE"
        QA_PRD_002_VIOLATIONS=$((QA_PRD_002_VIOLATIONS + 1))
    fi
fi
echo "" >> "$REPORT_FILE"

# Check for data validation
echo "### Data Validation" >> "$REPORT_FILE"
if [ -d "$SOURCE_DIR" ]; then
    VALIDATION_COUNT=$(grep -rE "validate|isValid|schema\.validate|Joi\.|Zod\.|z\.object|z\.string|z\.number|class-validator|safeParse" --include="*.ts" --include="*.js" "$SOURCE_DIR" 2>/dev/null | wc -l | tr -d '[:space:]')
    
    echo "- Validation patterns found: $VALIDATION_COUNT" >> "$REPORT_FILE"
    
    if [ "$VALIDATION_COUNT" = "0" ]; then
        echo "" >> "$REPORT_FILE"
        echo "**WARNING:** No data validation patterns detected" >> "$REPORT_FILE"
        QA_PRD_002_VIOLATIONS=$((QA_PRD_002_VIOLATIONS + 1))
    fi
fi
echo "" >> "$REPORT_FILE"

echo "## QA-PRD-004: Integration Patterns" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"

# Check for retry logic
echo "### Retry Logic" >> "$REPORT_FILE"
if [ -d "$SOURCE_DIR" ]; then
    RETRY_COUNT=$(grep -rE "retry|Retry|exponential.*backoff|backoff.*exponential" --include="*.ts" --include="*.js" "$SOURCE_DIR" 2>/dev/null | wc -l | tr -d '[:space:]')
    
    echo "- Retry patterns found: $RETRY_COUNT" >> "$REPORT_FILE"
    
    if [ "$RETRY_COUNT" = "0" ]; then
        echo "" >> "$REPORT_FILE"
        echo "**WARNING:** No retry logic detected for external API calls" >> "$REPORT_FILE"
        QA_PRD_004_VIOLATIONS=$((QA_PRD_004_VIOLATIONS + 1))
    fi
fi
echo "" >> "$REPORT_FILE"

# Check for timeout configuration
echo "### Timeout Configuration" >> "$REPORT_FILE"
if [ -d "$SOURCE_DIR" ]; then
    TIMEOUT_COUNT=$(grep -rE "timeout|AbortController|setTimeout.*fetch|fetch.*timeout" --include="*.ts" --include="*.js" "$SOURCE_DIR" 2>/dev/null | wc -l | tr -d '[:space:]')
    
    echo "- Timeout patterns found: $TIMEOUT_COUNT" >> "$REPORT_FILE"
    
    if [ "$TIMEOUT_COUNT" = "0" ]; then
        echo "" >> "$REPORT_FILE"
        echo "**WARNING:** No timeout configuration detected for HTTP requests" >> "$REPORT_FILE"
        QA_PRD_004_VIOLATIONS=$((QA_PRD_004_VIOLATIONS + 1))
    fi
fi
echo "" >> "$REPORT_FILE"

# Check for circuit breaker
echo "### Circuit Breaker" >> "$REPORT_FILE"
if [ -d "$SOURCE_DIR" ]; then
    CB_COUNT=$(grep -rE "CircuitBreaker|circuit.*breaker|opossum|cockatiel" --include="*.ts" --include="*.js" "$SOURCE_DIR" 2>/dev/null | wc -l | tr -d '[:space:]')
    
    echo "- Circuit breaker patterns found: $CB_COUNT" >> "$REPORT_FILE"
    
    if [ "$CB_COUNT" = "0" ]; then
        echo "" >> "$REPORT_FILE"
        echo "**INFO:** No circuit breaker detected (recommended for critical services)" >> "$REPORT_FILE"
    fi
fi
echo "" >> "$REPORT_FILE"

# Check for graceful degradation
echo "### Graceful Degradation" >> "$REPORT_FILE"
if [ -d "$SOURCE_DIR" ]; then
    FALLBACK_COUNT=$(grep -rE "fallback|cache.*first|default.*value|catch.*return" --include="*.ts" --include="*.js" "$SOURCE_DIR" 2>/dev/null | wc -l | tr -d '[:space:]')
    
    echo "- Fallback patterns found: $FALLBACK_COUNT" >> "$REPORT_FILE"
    
    if [ "$FALLBACK_COUNT" = "0" ]; then
        echo "" >> "$REPORT_FILE"
        echo "**INFO:** No graceful degradation patterns detected (recommended for critical services)" >> "$REPORT_FILE"
    fi
fi
echo "" >> "$REPORT_FILE"

# Summary
echo "## Summary" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"
echo "| Rule | Status | Violations |" >> "$REPORT_FILE"
echo "|------|--------|------------|" >> "$REPORT_FILE"

if [ "$QA_PRD_002_VIOLATIONS" -eq 0 ]; then
    echo "| QA-PRD-002 | ✅ PASS | 0 |" >> "$REPORT_FILE"
else
    echo "| QA-PRD-002 | ❌ FAIL | $QA_PRD_002_VIOLATIONS |" >> "$REPORT_FILE"
fi

if [ "$QA_PRD_004_VIOLATIONS" -eq 0 ]; then
    echo "| QA-PRD-004 | ✅ PASS | 0 |" >> "$REPORT_FILE"
else
    echo "| QA-PRD-004 | ❌ FAIL | $QA_PRD_004_VIOLATIONS |" >> "$REPORT_FILE"
fi

echo "" >> "$REPORT_FILE"

TOTAL_VIOLATIONS=$((QA_PRD_002_VIOLATIONS + QA_PRD_004_VIOLATIONS))
if [ "$TOTAL_VIOLATIONS" -eq 0 ]; then
    echo "**Overall Status:** ✅ PASS" >> "$REPORT_FILE"
else
    echo "**Overall Status:** ❌ FAIL ($TOTAL_VIOLATIONS violations)" >> "$REPORT_FILE"
fi

echo "" >> "$REPORT_FILE"
echo "---" >> "$REPORT_FILE"
echo "Generated by qa-agent-skills v0.7.0" >> "$REPORT_FILE"

echo "Report generated: $REPORT_FILE"
echo "QA-PRD-002 violations: $QA_PRD_002_VIOLATIONS"
echo "QA-PRD-004 violations: $QA_PRD_004_VIOLATIONS"

exit $TOTAL_VIOLATIONS
