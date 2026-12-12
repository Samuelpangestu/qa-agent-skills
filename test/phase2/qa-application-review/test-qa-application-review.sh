#!/bin/bash
# test-qa-application-review.sh
# Phase 2 test runner for qa-application-review skill
# Tests both positive (violations) and negative (compliant) cases

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="/Users/qainadigital/qa-agent-skills"
TEST_DIR="$SCRIPT_DIR"
REPORT_FILE="$TEST_DIR/test-execution-report.md"

echo "# QA Application Review — Phase 2 Test Execution Report" > "$REPORT_FILE"
echo "" >> "$REPORT_FILE"
echo "**Date:** $(date +%Y-%m-%d)" >> "$REPORT_FILE"
echo "**Skill:** qa-application-review v1.0.0" >> "$REPORT_FILE"
echo "**Status:** Not validated by Samuel" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"

TOTAL_TESTS=0
PASSED_TESTS=0
FAILED_TESTS=0

run_test() {
    local test_file="$1"
    local expected_rule="$2"
    local expected_status="$3"
    local test_name=$(basename "$test_file" .ts)
    
    TOTAL_TESTS=$((TOTAL_TESTS + 1))
    
    echo "## Test $TOTAL_TESTS: $test_name" >> "$REPORT_FILE"
    echo "" >> "$REPORT_FILE"
    echo "**File:** \`$test_file\`" >> "$REPORT_FILE"
    echo "**Expected Rule:** $expected_rule" >> "$REPORT_FILE"
    echo "**Expected Status:** $expected_status" >> "$REPORT_FILE"
    echo "" >> "$REPORT_FILE"
    
    # Create temporary directory for test
    TEMP_DIR=$(mktemp -d)
    cp "$test_file" "$TEMP_DIR/test.ts"
    
    # Run PRD validation (scripts write reports to CWD)
    # Use absolute paths and capture exit code
    set +e
    PRD_OUTPUT=$(bash "$SKILL_DIR/scripts/validate-qa-prd-rules.sh" "$TEMP_DIR" 2>&1)
    PRD_RESULT=$?
    
    # Run SEC validation
    SEC_OUTPUT=$(bash "$SKILL_DIR/scripts/validate-qa-sec-rules.sh" "$TEMP_DIR" 2>&1)
    SEC_RESULT=$?
    set -e
    
    # Clean up generated reports from CWD
    rm -f qa-prd-review-report.md qa-sec-review-report.md
    
    # Read generated reports
    PRD_REPORT="$TEMP_DIR/qa-prd-review-report.md"
    SEC_REPORT="$TEMP_DIR/qa-sec-review-report.md"
    
    if [ -f "$PRD_REPORT" ]; then
        echo "### QA-PRD Validation" >> "$REPORT_FILE"
        echo '```' >> "$REPORT_FILE"
        cat "$PRD_REPORT" >> "$REPORT_FILE"
        echo '```' >> "$REPORT_FILE"
        echo "" >> "$REPORT_FILE"
    fi
    
    if [ -f "$SEC_REPORT" ]; then
        echo "### QA-SEC Validation" >> "$REPORT_FILE"
        echo '```' >> "$REPORT_FILE"
        cat "$SEC_REPORT" >> "$REPORT_FILE"
        echo '```' >> "$REPORT_FILE"
        echo "" >> "$REPORT_FILE"
    fi
    
    # Determine actual status
    ACTUAL_STATUS="PASS"
    if [ $PRD_RESULT -ne 0 ] || [ $SEC_RESULT -ne 0 ]; then
        ACTUAL_STATUS="FAIL"
    fi
    
    # Check if test passed
    if [ "$ACTUAL_STATUS" = "$expected_status" ]; then
        echo "**Result:** ✅ PASS" >> "$REPORT_FILE"
        PASSED_TESTS=$((PASSED_TESTS + 1))
    else
        echo "**Result:** ❌ FAIL (Expected: $expected_status, Actual: $ACTUAL_STATUS)" >> "$REPORT_FILE"
        FAILED_TESTS=$((FAILED_TESTS + 1))
    fi
    
    echo "" >> "$REPORT_FILE"
    echo "---" >> "$REPORT_FILE"
    echo "" >> "$REPORT_FILE"
    
    # Cleanup
    rm -rf "$TEMP_DIR"
}

echo "## Test Execution" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"

# Positive tests (should FAIL - detect violations)
echo "### Positive Tests (Violation Detection)" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"

run_test "$TEST_DIR/positive/test-sql-injection.ts" "QA-SEC-001" "FAIL"
run_test "$TEST_DIR/positive/test-hardcoded-credentials.ts" "QA-SEC-002" "FAIL"
run_test "$TEST_DIR/positive/test-no-retry-logic.ts" "QA-PRD-004" "FAIL"
run_test "$TEST_DIR/positive/test-no-transaction.ts" "QA-PRD-002" "FAIL"
run_test "$TEST_DIR/positive/test-no-input-validation.ts" "QA-SEC-001" "FAIL"
run_test "$TEST_DIR/positive/test-xss-vulnerability.ts" "QA-SEC-001" "FAIL"
run_test "$TEST_DIR/positive/test-sensitive-data-logging.ts" "QA-SEC-004" "FAIL"
run_test "$TEST_DIR/positive/test-no-rate-limiting.ts" "QA-SEC-005" "FAIL"
run_test "$TEST_DIR/positive/test-no-auth-middleware.ts" "QA-SEC-003" "FAIL"

# Negative tests (should PASS - compliant code)
echo "### Negative Tests (Compliance Verification)" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"

run_test "$TEST_DIR/negative/test-clean-code.ts" "ALL" "PASS"
run_test "$TEST_DIR/negative/test-compliant-code.ts" "ALL" "PASS"
run_test "$TEST_DIR/negative/test-fully-compliant-app.ts" "ALL" "PASS"

# Edge tests (mixed compliance)
echo "### Edge Tests (Mixed Compliance)" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"

run_test "$TEST_DIR/edge/test-mixed-compliance.ts" "QA-PRD-004,QA-SEC-002,QA-SEC-005" "FAIL"

# Summary
echo "## Summary" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"
echo "| Metric | Value |" >> "$REPORT_FILE"
echo "|--------|-------|" >> "$REPORT_FILE"
echo "| Total Tests | $TOTAL_TESTS |" >> "$REPORT_FILE"
echo "| Passed | $PASSED_TESTS |" >> "$REPORT_FILE"
echo "| Failed | $FAILED_TESTS |" >> "$REPORT_FILE"
echo "| Pass Rate | $((PASSED_TESTS * 100 / TOTAL_TESTS))% |" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"

if [ $FAILED_TESTS -eq 0 ]; then
    echo "**Overall Status:** ✅ ALL TESTS PASSED" >> "$REPORT_FILE"
else
    echo "**Overall Status:** ❌ $FAILED_TESTS TEST(S) FAILED" >> "$REPORT_FILE"
fi

echo "" >> "$REPORT_FILE"
echo "---" >> "$REPORT_FILE"
echo "Generated by qa-application-review Phase 2 test suite" >> "$REPORT_FILE"

echo "Test execution complete. Report: $REPORT_FILE"
echo "Total: $TOTAL_TESTS | Passed: $PASSED_TESTS | Failed: $FAILED_TESTS"

exit $FAILED_TESTS
