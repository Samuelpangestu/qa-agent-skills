#!/usr/bin/env python3
"""
Test suite for no-internal-content.py

Validates that the script correctly:
1. Detects internal URLs, product names, and emails in prose
2. Skips code blocks (``` fenced sections) to avoid false positives
3. Allows example.com, localhost, and redacted patterns
"""

import importlib.util
import sys
from pathlib import Path

# Import the check function from the main script (filename has hyphens, use importlib)
check_path = Path(__file__).parent.parent / 'no-internal-content.py'
spec = importlib.util.spec_from_file_location("no_internal_content", check_path)
no_internal_content = importlib.util.module_from_spec(spec)
spec.loader.exec_module(no_internal_content)
check_file = no_internal_content.check_file


def test_fixture(filename: str, should_fail: bool) -> bool:
    """Test a fixture file and verify expected result."""
    fixture_path = Path(__file__).parent / 'fixtures' / filename
    violations = check_file(fixture_path)

    has_violations = len(violations) > 0
    passed = has_violations == should_fail

    status = "✓ PASS" if passed else "✗ FAIL"
    expected = "should FAIL" if should_fail else "should PASS"
    actual = f"found {len(violations)} violation(s)"

    print(f"{status}: {filename} ({expected}, {actual})")

    if not passed:
        print(f"  Expected: {'violations' if should_fail else 'no violations'}")
        print(f"  Actual: {len(violations)} violation(s)")
        if violations:
            for line_num, violation, line_content in violations[:3]:
                print(f"    Line {line_num}: {violation}")

    return passed


def main():
    """Run all fixture tests."""
    print("Testing no-internal-content.py behavior\n")

    tests = [
        # (filename, should_fail)
        ("test-internal-url.md", True),
        ("test-allowed-url.md", False),
        ("test-code-block-skip.md", False),
        ("test-product-names.md", True),
        ("test-product-names-code-block.md", False),
        ("test-internal-email.md", True),
        ("test-clean.md", False),
    ]

    results = []
    for filename, should_fail in tests:
        results.append(test_fixture(filename, should_fail))

    print(f"\n{'='*60}")
    passed = sum(results)
    total = len(results)
    print(f"Results: {passed}/{total} tests passed")

    if passed == total:
        print("✓ All tests passed")
        return 0
    else:
        print("✗ Some tests failed")
        return 1


if __name__ == '__main__':
    sys.exit(main())
