#!/usr/bin/env python3
"""
review.py — Self-check CLI for AI review compliance

Usage:
    python3 review.py --self <file_or_dir>    # Check local files before MR
    python3 review.py --diff <diff_file>      # Check files listed in a diff/patch
    python3 review.py --help

This script runs the same checks as the MR reviewer, allowing developers
to catch violations before opening a merge request.

Exit codes:
    0 — no BLOCKER found
    1 — at least one BLOCKER found, or input error (path not found, etc.)
    2 — argument parse error

Note: this script performs pattern-based checks only. It does not cover all
R1-R21 rules and does not validate the full Automation Contract. Severity
of some pattern checks may differ from the review policy.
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


def check_test_step_usage(content: str, filepath: str) -> List[Finding]:
    """SUGGESTION: Check for tests with many steps that could use test.step()"""
    findings = []
    
    test_pattern = re.compile(r'(test|it)\s*\([^,]+,\s*async\s*\([^)]*\)\s*=>\s*\{', re.IGNORECASE)
    
    for match in test_pattern.finditer(content):
        start = match.end()
        end = content.find('\n});', start)
        if end == -1:
            end = start + 2000
        
        test_body = content[start:end]
        action_count = test_body.count('await page.') + test_body.count('await page\n')
        
        if action_count >= 3 and 'test.step(' not in test_body:
            line_num = content[:match.start()].count('\n') + 1
            findings.append(Finding(
                rule_id="SUGGEST-001",
                severity=SUGGESTION,
                title="Consider using test.step() for better readability",
                location=f"{filepath}:{line_num}",
                evidence=f"Test has {action_count} page actions without test.step() grouping",
                impact="Tests with many actions are harder to read and debug without step grouping",
                suggestion="Group related actions with test.step('description', async () => { ... })"
            ))
    
    return findings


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


def check_speed_path_structure(filepath: str) -> List[Finding]:
    """Speed Lane: Check if file path follows Speed structure"""
    findings = []
    
    # Speed path pattern: tests/speed/<project>/<module>/<submodule>/<feature>/<scenario>.spec.ts
    speed_path_pattern = re.compile(r'tests/speed/[^/]+/[^/]+/[^/]+/[^/]+/[^/]+\.spec\.ts$')
    
    if not speed_path_pattern.search(filepath):
        findings.append(Finding(
            rule_id="SPEED-PATH",
            severity=WARNING,
            title="File path does not follow Speed lane structure",
            location=filepath,
            evidence=f"Current path: {filepath}",
            impact="Speed lane tests must follow structure: tests/speed/<project>/<module>/<submodule>/<feature>/<scenario>.spec.ts",
            suggestion="Move file to: tests/speed/<project>/<module>/<submodule>/<feature>/<scenario>.spec.ts"
        ))
    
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
    
    # R4: Check for missing execution tags in test definitions
    test_pattern = re.compile(r'(test|it)\s*\([^,]+,\s*async\s*\([^)]*\)\s*=>\s*\{', re.IGNORECASE)
    
    for match in test_pattern.finditer(content):
        # Get the test title (first argument)
        start = match.start()
        title_end = content.find(',', start)
        if title_end == -1:
            continue
        
        test_title = content[start:title_end]
        
        # Check if test title contains execution tags
        has_execution_tag = any(tag in test_title for tag in ['@e2e', '@regression', '@smoke', '@sanity', '@api', '@web', '@mobile', '@speed'])
        
        if not has_execution_tag:
            line_num = content[:match.start()].count('\n') + 1
            findings.append(Finding(
                rule_id="R4",
                severity=WARNING,
                title="Missing execution tag in test",
                location=f"{filepath}:{line_num}",
                evidence=f"Test definition: {test_title[:100]}...",
                impact="Tests should have execution tags (@e2e, @regression, @smoke, etc.) for proper test categorization and filtering",
                suggestion="Add execution tag to test title: test('@e2e should login successfully', async ({ page }) => { ... })"
            ))
    
    return findings


def check_non_english_comments(content: str, filepath: str) -> List[Finding]:
    """R22: Check for non-English comments"""
    findings = []
    
    # Pattern to match single-line comments (// or #)
    comment_pattern = re.compile(r'(//|#)\s*(.+)', re.MULTILINE)
    
    # Non-ASCII character pattern (detects non-English characters)
    non_ascii_pattern = re.compile(r'[^\x00-\x7F]')
    
    # Common emojis used for visual marking (allowed)
    allowed_emojis = {
        '✅', '❌', '⚠️', '🔴', '🟡', '🟢', '🔵', '🟣', '🟠', '⚫', '⚪',
        '👍', '👎', '🎯', '🚀', '💡', '📝', '🔧', '🔨', '⚡', '🎨',
        '📌', '📎', '🔗', '💻', '🖥️', '📱', '🌐', '🔒', '🔓', '⭐'
    }
    
    for match in comment_pattern.finditer(content):
        comment_text = match.group(2).strip()
        
        # Skip empty comments
        if not comment_text:
            continue
        
        # Check for non-ASCII characters
        if non_ascii_pattern.search(comment_text):
            # Filter out allowed emojis
            non_emoji_chars = []
            for char in comment_text:
                if non_ascii_pattern.match(char) and char not in allowed_emojis:
                    non_emoji_chars.append(char)
            
            # Only report if there are actual non-English text characters
            if non_emoji_chars:
                line_num = content[:match.start()].count('\n') + 1
                sample = ''.join(non_emoji_chars[:20]) + '...' if len(non_emoji_chars) > 20 else ''.join(non_emoji_chars)
                
                findings.append(Finding(
                    rule_id="R22",
                    severity=SUGGESTION,
                    title="Non-English comment detected",
                    location=f"{filepath}:{line_num}",
                    evidence=f"Comment contains non-English text: {sample}",
                    impact="Repository content should be in English for better accessibility and maintainability",
                    suggestion="Translate comment to English. Exception: domain-specific terms, user quotes, or templates that must remain in original language"
                ))
    
    return findings


def check_test_manager_metrics(content: str, filepath: str) -> List[Finding]:
    """Test Manager: Check for required metrics and evidence"""
    findings = []
    
    # Check for missing GO/NO-GO evidence (no metrics backing decision)
    if 'Recommendation' in content and 'GO' in content:
        # Extract recommendation section
        rec_start = content.find('## Recommendation')
        if rec_start != -1:
            rec_end = content.find('##', rec_start + 1)
            if rec_end == -1:
                rec_end = len(content)
            rec_section = content[rec_start:rec_end]
            
            # Check if recommendation section contains metrics
            if 'pass rate' not in rec_section.lower() and 'coverage' not in rec_section.lower() and 'defect' not in rec_section.lower():
                findings.append(Finding(
                    rule_id="TM-001",
                    severity=WARNING,
                    title="GO/NO-GO decision lacks evidence in recommendation",
                    location=filepath,
                    evidence="Recommendation section present but no supporting metrics",
                    impact="GO/NO-GO decisions must be backed by measurable metrics in the recommendation",
                    suggestion="Add metrics to recommendation: 'GO: exit criteria met, pass rate 97%, 0 open Critical'"
                ))
    
    # Check for unmeasurable exit criteria
    vague_patterns = ['testing is done', 'system works well', 'ready for release', 'no major issues']
    for pattern in vague_patterns:
        if pattern.lower() in content.lower():
            findings.append(Finding(
                rule_id="TM-002",
                severity=WARNING,
                title=f"Unmeasurable exit criteria detected: '{pattern}'",
                location=filepath,
                evidence=f"Found vague phrase: {pattern}",
                impact="Exit criteria must be measurable (e.g., '0 open Critical', 'pass rate >= 95%')",
                suggestion="Replace with measurable criteria: '0 open Critical defects', 'Pass rate >= 95%'"
            ))
            break
    
    # Check for missing risk mitigation (look for Risks section without Mitigation section)
    has_risks_section = '## Risks' in content or '## Risk' in content
    has_mitigation_section = '## Mitigation' in content or '## Mitigations' in content
    if has_risks_section and not has_mitigation_section:
        findings.append(Finding(
            rule_id="TM-003",
            severity=WARNING,
            title="Risks listed without mitigation plans",
            location=filepath,
            evidence="Risks section present but no mitigation strategies",
            impact="Each identified risk must have a mitigation plan",
            suggestion="Add mitigation for each risk: Risk: X, Mitigation: Y"
        ))
    
    # Check for missing monitoring metrics
    required_metrics = ['Pass rate', 'Requirement coverage', 'Defect density']
    missing_metrics = [m for m in required_metrics if m not in content]
    if len(missing_metrics) >= 2:
        findings.append(Finding(
            rule_id="TM-004",
            severity=WARNING,
            title="Missing monitoring metrics",
            location=filepath,
            evidence=f"Missing metrics: {', '.join(missing_metrics)}",
            impact="Test management reports must include key metrics for monitoring",
            suggestion="Add metrics: Pass rate, Requirement coverage, Defect density"
        ))
    
    # Check for missing scope definition (look for Scope section header)
    has_scope_section = '## Scope' in content or '## Test Scope' in content
    if not has_scope_section:
        findings.append(Finding(
            rule_id="TM-005",
            severity=WARNING,
            title="Missing scope definition",
            location=filepath,
            evidence="No scope section found",
            impact="Test management reports must define what is and is not tested",
            suggestion="Add Scope section: 'Scope: [modules/features tested]. Out of Scope: [not tested + reason]'"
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
    findings.extend(check_non_english_comments(content, filepath))
    findings.extend(check_test_step_usage(content, filepath))
    
    # Speed lane specific checks
    if 'qa-web-automation-peruri' in filepath or '/speed/' in filepath:
        findings.extend(check_speed_path_structure(filepath))
    
    # Test manager specific checks
    if 'test-manager' in filepath:
        findings.extend(check_test_manager_metrics(content, filepath))
    
    return findings


def review_path(path: str) -> List[Finding]:
    """Review a file or all files in a directory"""
    path_obj = Path(path)
    findings = []
    
    if not path_obj.exists():
        return [Finding("ERROR", BLOCKER, f"Path not found: {path}", path, "", "", "")]
    
    if path_obj.is_file():
        findings.extend(review_file(str(path_obj)))
    elif path_obj.is_dir():
        # Review common test file extensions
        for ext in ['*.ts', '*.js', '*.feature', '*.java', '*.md']:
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


def extract_paths_from_diff(diff_file: str) -> List[str]:
    """Extract file paths from a unified diff or patch file"""
    paths = []
    try:
        with open(diff_file, 'r', encoding='utf-8') as f:
            for line in f:
                if line.startswith('+++ b/') or line.startswith('+++ '):
                    path = line.split('+++ ', 1)[1].strip()
                    if path.startswith('b/'):
                        path = path[2:]
                    if path != '/dev/null':
                        paths.append(path)
                elif line.startswith('--- a/') or line.startswith('--- '):
                    path = line.split('--- ', 1)[1].strip()
                    if path.startswith('a/'):
                        path = path[2:]
                    if path != '/dev/null' and path not in paths:
                        paths.append(path)
    except Exception as e:
        return [f"ERROR: Cannot read diff file: {e}"]
    return paths


def main():
    parser = argparse.ArgumentParser(description="AI Review Self-Check CLI")
    parser.add_argument("--self", dest="self_check", metavar="PATH", help="Check local files/directory before MR")
    parser.add_argument("--diff", dest="diff_file", metavar="DIFF_FILE", help="Check files listed in a diff/patch file")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--quiet", "-q", action="store_true", help="Only show summary")
    
    args = parser.parse_args()
    
    if not args.self_check and not args.diff_file:
        parser.print_help()
        sys.exit(1)
    
    findings = []
    
    if args.self_check:
        findings.extend(review_path(args.self_check))
    
    if args.diff_file:
        diff_paths = extract_paths_from_diff(args.diff_file)
        for p in diff_paths:
            if p.startswith("ERROR:"):
                findings.append(Finding("ERROR", BLOCKER, p, args.diff_file, "", "", ""))
            else:
                findings.extend(review_path(p))
    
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
