#!/usr/bin/env python3
"""
review.py — Self-check CLI for AI review compliance

Usage:
    python3 review.py --self <file_or_dir>    # Check local files before MR
    python3 review.py --diff <diff_file>      # Check a diff file
    python3 review.py --help

This script runs the same checks as the MR reviewer, allowing developers
to catch violations before opening a merge request.
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple


# Severity levels
BLOCKER = "BLOCKER"
WARNING = "WARNING"
SUGGESTION = "SUGGESTION"


class Finding:
    def __init__(self, rule_id: str, severity: str, title: str, location: str, evidence: str, impact: str, suggestion: str):
        self.rule_id = rule_id
        self.severity = severity
        self.title = title
        self.location = location
        self.evidence = evidence
        self.impact = impact
        self.suggestion = suggestion

    def to_dict(self) -> Dict:
        return {
            "rule": self.rule_id,
            "severity": self.severity,
            "title": self.title,
            "location": self.location,
            "evidence": self.evidence,
            "impact": self.impact,
            "suggestion": self.suggestion,
        }

    def __str__(self) -> str:
        return f"[{self.severity}] {self.rule_id}: {self.title}\n  Location: {self.location}\n  Evidence: {self.evidence}\n  Impact: {self.impact}\n  Suggestion: {self.suggestion}\n"


def check_hardcoded_urls(content: str, filepath: str) -> List[Finding]:
    """R10: Check for hardcoded URLs, credentials, timeouts"""
    findings = []
    
    # Pattern for hardcoded URLs (excluding localhost for dev)
    url_pattern = re.compile(r'https?://(?!localhost|127\.0\.0\.1)[a-zA-Z0-9.-]+\.(com|net|org|io|co\.id)[^\s\'"]*', re.IGNORECASE)
    
    for match in url_pattern.finditer(content):
        url = match.group(0)
        # Skip if it's in a comment or example
        line_start = content.rfind('\n', 0, match.start()) + 1
        line = content[line_start:content.find('\n', match.end())]
        if line.strip().startswith('//') or line.strip().startswith('#') or 'example.com' in url:
            continue
        
        line_num = content[:match.start()].count('\n') + 1
        findings.append(Finding(
            rule_id="R10",
            severity=WARNING,
            title="Hardcoded URL detected",
            location=f"{filepath}:{line_num}",
            evidence=f"URL: {url}",
            impact="URLs should come from centralized config (environment variables, config files) to support multiple environments (dev/staging/prod)",
            suggestion=f"Replace with environment variable or config: const baseUrl = process.env.BASE_URL_API; await page.request.get(`${{baseUrl}}/path`)"
        ))
    
    return findings


def check_hardcoded_credentials(content: str, filepath: str) -> List[Finding]:
    """R10: Check for hardcoded credentials"""
    findings = []
    
    # Pattern for hardcoded passwords/secrets
    cred_patterns = [
        (r'password\s*[:=]\s*[\'"][^\'"]+[\'"]', "Hardcoded password"),
        (r'secret\s*[:=]\s*[\'"][^\'"]+[\'"]', "Hardcoded secret"),
        (r'api[_-]?key\s*[:=]\s*[\'"][^\'"]+[\'"]', "Hardcoded API key"),
        (r'token\s*[:=]\s*[\'"][^\'"]+[\'"]', "Hardcoded token"),
    ]
    
    for pattern, desc in cred_patterns:
        for match in re.finditer(pattern, content, re.IGNORECASE):
            # Skip if it's a placeholder or env var reference
            matched_text = match.group(0)
            if 'process.env' in matched_text or '${' in matched_text or 'placeholder' in matched_text.lower():
                continue
            
            line_num = content[:match.start()].count('\n') + 1
            findings.append(Finding(
                rule_id="R10",
                severity=BLOCKER,
                title=desc,
                location=f"{filepath}:{line_num}",
                evidence=matched_text[:50] + "..." if len(matched_text) > 50 else matched_text,
                impact="Credentials must never be hardcoded. They should come from environment variables or secure secret management",
                suggestion="Use environment variable: const password = process.env.TEST_PASSWORD;"
            ))
    
    return findings


def check_vacuous_assertion(content: str, filepath: str) -> List[Finding]:
    """R17: Check for tests without meaningful assertions"""
    findings = []
    
    # Find test functions - match test/it with name and async function
    # Handles both: test('name', async ({ page }) => { and test('name', async () => {
    test_pattern = re.compile(r'(test|it)\s*\([^,]+,\s*async\s*\([^)]*\)\s*=>\s*\{', re.IGNORECASE)
    
    for match in test_pattern.finditer(content):
        # Find the end of this test function (simplified: next 50 lines)
        start = match.end()
        end = content.find('\n});', start)
        if end == -1:
            end = start + 2000  # Fallback
        
        test_body = content[start:end]
        
        # Check for assertions
        has_assertion = (
            'expect(' in test_body or
            'await expect(' in test_body or
            'assert(' in test_body or
            '.should(' in test_body
        )
        
        if not has_assertion:
            line_num = content[:match.start()].count('\n') + 1
            findings.append(Finding(
                rule_id="R17",
                severity=WARNING,
                title="Vacuous assertion — test has no meaningful assertion",
                location=f"{filepath}:{line_num}",
                evidence="Test function contains no expect() or assert() calls",
                impact="Test will pass regardless of actual behavior, providing false confidence",
                suggestion="Add assertion that proves the business goal: await expect(page).toHaveURL('/dashboard'); await expect(page.locator('h1')).toHaveText('Welcome');"
            ))
    
    return findings


def check_locator_uniqueness(content: str, filepath: str) -> List[Finding]:
    """R15: Check for locators that may not be unique"""
    findings = []
    
    # Pattern for generic class selectors without specificity
    generic_class_pattern = re.compile(r'\.locator\s*\(\s*[\'"]\.([a-zA-Z-]+)[\'"]\s*\)')
    
    for match in generic_class_pattern.finditer(content):
        class_name = match.group(1)
        # Skip if it's clearly unique (id, specific name)
        if 'id' in class_name.lower() or len(class_name) > 20:
            continue
        
        line_num = content[:match.start()].count('\n') + 1
        findings.append(Finding(
            rule_id="R15",
            severity=WARNING,
            title=f"Locator may not be unique: .{class_name}",
            location=f"{filepath}:{line_num}",
            evidence=f"Generic class selector '.{class_name}' may match multiple elements",
            impact="Test may fail or interact with wrong element if multiple elements match",
            suggestion=f"Use more specific selector: form#login .{class_name} or getByRole('button', {{ name: 'Submit' }})"
        ))
    
    return findings


def check_boilerplate_duplication(content: str, filepath: str) -> List[Finding]:
    """R7: Check for repeated boilerplate code"""
    findings = []
    
    # Split into lines and look for repeated blocks
    lines = content.split('\n')
    
    # Simple heuristic: count repeated 3-line sequences
    seen_blocks = {}
    for i in range(len(lines) - 2):
        block = tuple(line.strip() for line in lines[i:i+3] if line.strip())
        if len(block) == 3 and block[0].startswith(('await', 'const', 'let', 'var')):
            if block in seen_blocks:
                seen_blocks[block] += 1
            else:
                seen_blocks[block] = 1
    
    for block, count in seen_blocks.items():
        if count >= 3:
            findings.append(Finding(
                rule_id="R7",
                severity=WARNING,
                title="Boilerplate code repeated 3+ times",
                location=f"{filepath}",
                evidence=f"Code block repeated {count} times:\n" + "\n".join(f"  {line}" for line in block),
                impact="Code duplication increases maintenance burden and risk of inconsistency",
                suggestion="Extract to helper function to follow DRY principle"
            ))
            break  # Only report once per file
    
    return findings


def check_execution_tag(content: str, filepath: str) -> List[Finding]:
    """R4/R5: Check for execution tag issues"""
    findings = []
    
    # Check for @daily tag (should be more specific)
    if '@daily' in content and '@' in content:
        # Find the line with @daily
        for i, line in enumerate(content.split('\n'), 1):
            if '@daily' in line and 'Scenario:' in line:
                findings.append(Finding(
                    rule_id="R4",
                    severity=WARNING,
                    title="Execution tag may not follow Automation Contract",
                    location=f"{filepath}:{i}",
                    evidence=line.strip(),
                    impact="Tag should match Automation Contract format: @scope-environment (e.g., @cots-telkomGroup-daily-staging)",
                    suggestion="Verify tag matches Automation Contract for this test scope"
                ))
    
    return findings


def review_file(filepath: str) -> List[Finding]:
    """Run all checks on a single file"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        return [Finding("ERROR", BLOCKER, f"Cannot read file: {e}", filepath, "", "", "")]
    
    findings = []
    findings.extend(check_hardcoded_urls(content, filepath))
    findings.extend(check_hardcoded_credentials(content, filepath))
    findings.extend(check_vacuous_assertion(content, filepath))
    findings.extend(check_locator_uniqueness(content, filepath))
    findings.extend(check_boilerplate_duplication(content, filepath))
    findings.extend(check_execution_tag(content, filepath))
    
    return findings


def review_path(path: str) -> List[Finding]:
    """Review a file or all files in a directory"""
    path_obj = Path(path)
    findings = []
    
    if path_obj.is_file():
        findings.extend(review_file(str(path_obj)))
    elif path_obj.is_dir():
        # Review common test file extensions
        for ext in ['*.ts', '*.js', '*.feature', '*.java']:
            for file_path in path_obj.rglob(ext):
                # Skip node_modules, dist, build
                if any(part in str(file_path) for part in ['node_modules', 'dist', 'build', '.git']):
                    continue
                findings.extend(review_file(str(file_path)))
    
    return findings


def format_report(findings: List[Finding]) -> str:
    """Format findings as a report"""
    if not findings:
        return "✅ No issues found. Code is compliant with AI review rules.\n"
    
    # Group by severity
    blockers = [f for f in findings if f.severity == BLOCKER]
    warnings = [f for f in findings if f.severity == WARNING]
    suggestions = [f for f in findings if f.severity == SUGGESTION]
    
    report = []
    report.append("### AI Review Self-Check Report\n")
    report.append(f"**Status:** Ditemukan {len(findings)} issue\n")
    report.append(f"- 🔴 BLOCKER: {len(blockers)}")
    report.append(f"- 🟡 WARNING: {len(warnings)}")
    report.append(f"- 🟢 SUGGESTION: {len(suggestions)}\n")
    
    if blockers:
        report.append("---\n")
        report.append("### 🔴 BLOCKER - Harus Diperbaiki\n")
        for f in blockers:
            report.append(str(f))
    
    if warnings:
        report.append("---\n")
        report.append("### 🟡 WARNING - Disarankan Diperbaiki\n")
        for f in warnings:
            report.append(str(f))
    
    if suggestions:
        report.append("---\n")
        report.append("### 🟢 SUGGESTION - Opsional\n")
        for f in suggestions:
            report.append(str(f))
    
    return "\n".join(report)


def main():
    parser = argparse.ArgumentParser(description="AI Review Self-Check CLI")
    parser.add_argument("--self", dest="self_check", metavar="PATH", help="Check local files/directory before MR")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--quiet", "-q", action="store_true", help="Only show summary")
    
    args = parser.parse_args()
    
    if not args.self_check:
        parser.print_help()
        sys.exit(1)
    
    # Run checks
    findings = review_path(args.self_check)
    
    # Output
    if args.json:
        print(json.dumps([f.to_dict() for f in findings], indent=2))
    elif args.quiet:
        blockers = sum(1 for f in findings if f.severity == BLOCKER)
        warnings = sum(1 for f in findings if f.severity == WARNING)
        suggestions = sum(1 for f in findings if f.severity == SUGGESTION)
        print(f"BLOCKER: {blockers}, WARNING: {warnings}, SUGGESTION: {suggestions}")
    else:
        print(format_report(findings))
    
    # Exit code: 1 if blockers, 0 otherwise
    sys.exit(1 if any(f.severity == BLOCKER for f in findings) else 0)


if __name__ == "__main__":
    main()
