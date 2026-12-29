#!/usr/bin/env python3
"""
review.py — Self-check CLI for AI review compliance

Usage:
    python3 review.py --self <file_or_dir>    # Check local files before MR
    python3 review.py --diff <diff_file>      # Check files listed in a diff/patch
    python3 review.py --help

This script runs a bounded subset of pattern checks for developers before MR.
Execution evidence requires --mr-context with an inspected complete inventory;
source-only scans do not establish evidence completeness or dependency behavior.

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
from urllib.parse import urlsplit
from typing import Dict, List, Tuple, Optional


# Severity levels
BLOCKER = "BLOCKER"
WARNING = "WARNING"
SUGGESTION = "SUGGESTION"

# Playwright methods that mutate/interact with an element, as opposed to reading it
# (toBeVisible, innerText, count, ...). Shared by the R15 action-locator checks.
ACTION_METHODS = ['click', 'fill', 'check', 'uncheck', 'selectOption', 'press', 'type',
                   'hover', 'focus', 'dblclick', 'tap', 'dragTo']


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
    url_pattern = re.compile(r'https?://(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}[^\s\'"]*', re.IGNORECASE)
    
    for match in url_pattern.finditer(content):
        url = match.group(0)
        # Skip if it's in a comment or example
        line_start = content.rfind('\n', 0, match.start()) + 1
        line_end = content.find('\n', match.end())
        line = content[line_start:line_end if line_end >= 0 else len(content)]
        host = urlsplit(url).hostname or ''
        if line.strip().startswith(('//', '#')) or host in {'localhost', '127.0.0.1', 'example.com'} or host.endswith('.example.com'):
            continue
        
        # Skip if URL is inside resolveUtils.resolvedValue() or similar env resolver
        if 'resolveUtils.resolvedValue' in line or 'resolveUtils.resolveUrlParts' in line:
            continue
        
        # Skip if URL is inside template literal with env variable
        if '${' in line and ('process.env' in line or 'BASE_URL' in line):
            continue
        
        line_num = content[:match.start()].count('\n') + 1
        findings.append(Finding(
            rule_id="R10-URL",
            severity=WARNING,
            title="Hardcoded URL detected",
            location=f"{filepath}:{line_num}",
            evidence=f"URL: {url}",
            impact="URLs should come from centralized config (environment variables, config files) to support multiple environments (dev/staging/prod)",
            suggestion=f"Replace with environment variable or config: const baseUrl = process.env.BASE_URL_API; await page.request.get(`${{baseUrl}}/path`)"
        ))
    
    return findings


def _credential_value_is_exempt(value: str) -> bool:
    """Config references, gateway redactions and deliberate invalid auth data
    are not evidence of a literal credential."""
    if not value or '${' in value or re.fullmatch(r'\{[A-Z][A-Z0-9_]*\}|<[\w]+>', value):
        return True
    # Format placeholders filled from the environment at runtime (adjudication
    # 281!506: password was only "%s") and textual env lookups are not literals.
    # A value that is only format specifiers/separators carries no secret text;
    # any literal characters alongside a placeholder still count as a literal.
    if re.fullmatch(r'(?:%(?:\d+\$)?[-+ 0,(#]*\d*(?:\.\d+)?[a-zA-Z%]|[\s:;,|/-])+', value):
        return True
    if re.fullmatch(r'(?:process\.env\.[A-Za-z_]\w*|System\.getenv\(\\?"[^"]*\\?"\)|'
                    r'os\.environ(?:\.get)?\([^)]*\)|getenv\(\\?"[^"]*\\?"\))', value):
        return True
    if re.fullmatch(r'\[?(?:[A-Z_]*REDACTED)\]?|\*{3}|<redacted>', value, re.IGNORECASE):
        return True
    if value.lower() in {'wrong-password', 'invalid', 'expired-token', 'dummy-token', 'fake-api-key', 'placeholder'}:
        return True
    return False


def check_hardcoded_credentials(content: str, filepath: str) -> List[Finding]:
    """R10-CRED: Scan assignments, JSON keys and UI .fill() calls without exposing values."""
    findings = []
    credential = re.compile(
        r'''(?<![\w])(?P<key_quote>["']?)(?P<key>password|secret|api[_-]?key|token)'''
        r'''(?P=key_quote)\s*(?::\s*string\s*)?[:=]\s*(?P<quote>["'])(?P<value>(?:\\.|(?!(?P=quote))[^\\\n])*)(?P=quote)''',
        re.IGNORECASE,
    )
    for match in credential.finditer(content):
        value = match.group('value')
        line_start = content.rfind('\n', 0, match.start()) + 1
        if content[line_start:match.start()].lstrip().startswith(('//', '#', '*')):
            continue
        if _credential_value_is_exempt(value):
            continue
        line_num = content[:match.start()].count('\n') + 1
        findings.append(Finding(
            rule_id="R10-CRED",
            severity=BLOCKER,
            title="Hardcoded credential",
            location=f"{filepath}:{line_num}",
            evidence=f"{match.group('key')}: non-empty literal in original source (value withheld)",
            impact="Credentials must come from environment variables or secure secret management",
            suggestion="Use the existing credential resolver or environment lookup",
        ))

    # UI-fill pattern: page.fill('#password', 'literal') / locator.fill('literal') into a
    # credential-named field is as much a hardcoded credential as a `const password = "..."`
    # assignment; the regex above only matches key:value/key= assignment shapes and misses it.
    fill_credential = re.compile(
        r'''\.fill\s*\(\s*(?P<lq>["'])(?P<locator>(?:\\.|(?!(?P=lq))[^\\\n])*)(?P=lq)'''
        r'''\s*,\s*(?P<vq>["'])(?P<value>(?:\\.|(?!(?P=vq))[^\\\n])*)(?P=vq)\s*\)''',
        re.IGNORECASE,
    )
    credential_locator = re.compile(r'password|secret|token|api[_-]?key', re.IGNORECASE)
    for match in fill_credential.finditer(content):
        if not credential_locator.search(match.group('locator')):
            continue
        value = match.group('value')
        line_start = content.rfind('\n', 0, match.start()) + 1
        if content[line_start:match.start()].lstrip().startswith(('//', '#', '*')):
            continue
        if _credential_value_is_exempt(value):
            continue
        line_num = content[:match.start()].count('\n') + 1
        findings.append(Finding(
            rule_id="R10-CRED",
            severity=BLOCKER,
            title="Hardcoded credential",
            location=f"{filepath}:{line_num}",
            evidence="fill(): non-empty literal filled into a credential-named field in original source (value withheld)",
            impact="Credentials must come from environment variables or secure secret management",
            suggestion="Use the existing credential resolver or environment lookup",
        ))
    return findings


def check_vacuous_assertion(content: str, filepath: str) -> List[Finding]:
    """R17: Check for tests without meaningful assertions.
    
    A test is vacuous if it has NO assertion calls at all (expect, assert, should).
    Tests with meaningful assertions (toBeGreaterThan, toEqual, toBe, etc.) are NOT vacuous.
    """
    findings = []
    
    code = _mask_usage_sites(content)
    test_pattern = re.compile(r'\b(test|it)\s*\([^,]+,\s*async\s*\([^)]*\)\s*=>\s*\{', re.IGNORECASE)

    for match in test_pattern.finditer(code):
        start = match.end()
        end = _balanced_close(code, start - 1)
        if end < 0:
            continue
        test_body = code[start:end]
        has_assertion = bool(re.search(r'\b(?:expect|assert)\s*\(|\.should\s*\(', test_body))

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


def _locator_chain_has_action(content: str, lines: List[str], match_end: int, line_idx: int) -> bool:
    """True when a generic-class locator call is chained to, or later used by, an action method.

    A locator read only for assertions/snapshots (toBeVisible, innerText, count, ...) is not
    an action locator and must not be flagged by the generic-class R15 check — only the
    specific `.first()`/`.nth()` action-locator patterns are always-WARNING regardless of
    this chain check (see check_first_action_locator).
    """
    action_alternation = '|'.join(re.escape(m) for m in ACTION_METHODS)
    statement_end = content.find(';', match_end)
    statement_end = len(content) if statement_end == -1 else statement_end
    chain_tail = content[match_end:statement_end]
    if re.search(rf'\.(?:{action_alternation})\s*\(', chain_tail):
        return True

    line = lines[line_idx] if 0 <= line_idx < len(lines) else ''
    var_match = re.search(r'(?:const|let|var)\s+(\w+)\s*=', line)
    if not var_match:
        return False
    var_name = var_match.group(1)
    context_end = min(len(lines), line_idx + 15)
    for j in range(line_idx, context_end):
        if re.search(rf'\b{re.escape(var_name)}\s*\.(?:{action_alternation})\s*\(', lines[j]):
            return True
    return False


def check_locator_uniqueness(content: str, filepath: str) -> List[Finding]:
    """R15: Check for locators that may not be unique"""
    findings = []

    # Pattern for generic class selectors without specificity
    generic_class_pattern = re.compile(r'\.locator\s*\(\s*[\'"]\.([a-zA-Z-]+)[\'"]\s*\)')
    lines = content.split('\n')
    code = _mask_usage_sites(content)

    for match in generic_class_pattern.finditer(content):
        if code[match.start():match.start() + 8] != '.locator':
            continue
        class_name = match.group(1)
        # Skip if it's clearly unique (id, specific name)
        if 'id' in class_name.lower() or len(class_name) > 20:
            continue

        line_num = content[:match.start()].count('\n') + 1
        if not _locator_chain_has_action(content, lines, match.end(), line_num - 1):
            continue

        findings.append(Finding(
            rule_id="R15",
            severity=WARNING,
            title=f"Locator may not be unique: .{class_name}",
            location=f"{filepath}:{line_num}",
            evidence=f"Generic class selector '.{class_name}' may match multiple elements",
            impact="Test may fail or interact with wrong element if multiple elements match",
            suggestion=f"Use more specific selector: form#login .{class_name} or getByRole('button', {{ name: 'Submit' }})"
        ))
    
    # Page-wide icon structure supplies no identity or container constraint.
    # Check executable actions only; a visibility read does not select a target.
    masked = mask_js_literals(content)
    pattern = re.compile(
        r"\b(?P<locator>page\s*\.locator\s*\(\s*(?P<quote>['\"])"
        r"button:has\(svg\.[\w-]+\)(?P=quote)\s*\))"
        r"\s*\.(?:click|dblclick|tap|hover|focus|press)\s*\(")
    for match in pattern.finditer(content):
        if masked[match.start():match.start() + 4] != 'page':
            continue
        locator = match.group('locator')
        # An explicit count assertion in the same straight-line block proves uniqueness.
        prefix = content[:match.start()]
        boundary = max(prefix.rfind('{'), prefix.rfind('}'))
        proof = re.search(r'expect\(\s*' + re.escape(locator) + r'(?:\s*,[^;]+)?\s*\)\s*\.toHaveCount\(\s*1\s*\)\s*;\s*await\s*$', prefix[boundary + 1:])
        if proof and masked[boundary + 1 + proof.start():].lstrip().startswith('expect'):
            continue
        line = content[:match.start()].count('\n') + 1
        findings.append(Finding(
            rule_id="R15", severity=WARNING,
            title="Page-wide action locator has unverified uniqueness",
            location=f"{filepath}:{line}", evidence=match.group(0),
            impact="Uniqueness is unverified; this does not establish an actual strict-mode failure",
            suggestion="Provide DOM/count evidence of uniqueness or scope to the verified form/dialog; do not guess an accessible name or add first()",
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


def check_speed_path_structure(filepath: str, content: Optional[str] = None) -> List[Finding]:
    """Check Speed test entrypoints, without applying spec paths to support files."""
    if content is None:
        if not filepath.endswith('.spec.ts'):
            return []
    else:
        # Fixtures may export an extended `test`, and helpers may even retain a
        # .spec.ts suffix. Neither defines a scenario merely by its filename.
        # Mask prose so documentation/examples cannot turn helpers into specs.
        code = mask_js_literals(content)
        if not re.search(r'(?<![\w$.])(?:test|it)(?:\.(?:only|skip|fixme))?\s*\(\s*'
                         r'(?:x|[A-Za-z_$][\w$]*)\s*,', code):
            return []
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
                    severity=SUGGESTION,
                    title="Execution tag may not follow Automation Contract",
                    location=f"{filepath}:{i}",
                    evidence=line.strip(),
                    impact="Tag should match Automation Contract format: @scope-environment (e.g., @cots-telkomGroup-daily-staging)",
                    suggestion="Verify tag matches Automation Contract for this test scope"
                ))
    
    # R4: Check for missing execution tags in test definitions
    # Match test('name', async ...) or test("name", async ...)
    test_pattern = re.compile(r'(test|it)\s*\(\s*[\'"]([^\'"]+)[\'"]\s*,\s*async', re.IGNORECASE)
    
    code = _mask_usage_sites(content)
    for match in test_pattern.finditer(content):
        if code[match.start():match.start() + len(match.group(1))] != match.group(1):
            continue
        test_title = match.group(2)
        
        # Check if test title contains execution tags
        has_execution_tag = any(tag in test_title for tag in ['@e2e', '@regression', '@smoke', '@sanity', '@api', '@web', '@mobile', '@speed'])
        
        if not has_execution_tag:
            line_num = content[:match.start()].count('\n') + 1
            findings.append(Finding(
                rule_id="R4",
                severity=SUGGESTION,
                title="Missing execution tag in test",
                location=f"{filepath}:{line_num}",
                evidence=f"Test title: '{test_title}'",
                impact="Execution tag is absent; registry/contract is unavailable, so pipeline impact is unverified",
                suggestion="Verify the registered execution contract before choosing a tag; do not infer it from the folder"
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


def check_thread_sleep_java(content: str, filepath: str) -> List[Finding]:
    """R4: Check for hardcoded Thread.sleep() without polling loop in Java"""
    findings = []
    
    if not filepath.endswith('.java'):
        return findings
    
    lines = content.split('\n')
    
    for i, line in enumerate(lines, 1):
        # Skip comment lines
        stripped = line.strip()
        if stripped.startswith('//') or stripped.startswith('*') or stripped.startswith('/*'):
            continue
        
        if 'Thread.sleep(' in line:
            # Check if it's inside a polling loop with deadline
            # Look for while loop with timeout/elapsed pattern in surrounding context
            context_start = max(0, i - 20)
            context_end = min(len(lines), i + 5)
            context = '\n'.join(lines[context_start:context_end])
            
            # Polling loop indicators
            is_polling = any([
                'while' in context and ('elapsed' in context or 'timeout' in context),
                'for' in context and ('attempt' in context or 'retry' in context),
                'AssertionError' in context or 'assertThat' in context,
                'deadline' in context.lower(),
            ])
            
            if not is_polling:
                findings.append(Finding(
                    rule_id="R4",
                    severity=SUGGESTION,
                    title="Hardcoded Thread.sleep() without polling loop",
                    location=f"{filepath}:{i}",
                    evidence=line.strip(),
                    impact="Thread.sleep() without polling loop and deadline can cause flaky tests. Consider using wait conditions or assertions with timeout.",
                    suggestion="Use polling loop with deadline: while (elapsed < timeout) { check(); if (ok) break; Thread.sleep(pollInterval); } with AssertionError if timeout"
                ))
    
    return findings


def check_missing_step_annotation(content: str, filepath: str) -> List[Finding]:
    """R9: Check for public methods in *Steps.java without @Step annotation.

    Cucumber glue is exempt: @Step is a Serenity step-library annotation and
    does not apply to step-definition methods bound with @Given/@When/@Then/
    @And/@But (adjudication 281!458, 281!600 — 135 false positives). A file
    importing io.cucumber.* is glue; genuine Serenity methods in files without
    Cucumber imports/annotations are still flagged.
    """
    findings = []

    if not filepath.endswith('Steps.java'):
        return findings

    if re.search(r'^\s*import\s+(?:static\s+)?io\.cucumber\.', content, re.MULTILINE):
        return findings

    lines = content.split('\n')
    cucumber_annotation = re.compile(
        r'@(?:io\.cucumber\.java\.en\.)?(?:Given|When|Then|And|But)\b')

    for i, line in enumerate(lines, 1):
        # Match public methods (not constructors, not static main)
        if re.search(r'^\s*public\s+(?!class|static\s+void\s+main)\w+\s+\w+\s*\(', line):
            # Collect the contiguous annotation block directly above the method.
            annotations = []
            prev_line_idx = i - 2
            while prev_line_idx >= 0:
                prev = lines[prev_line_idx].strip()
                if prev == '' and not annotations:
                    prev_line_idx -= 1
                    continue
                if prev.startswith('@'):
                    annotations.append(prev)
                    prev_line_idx -= 1
                    continue
                break

            has_step = any('@Step' in annotation for annotation in annotations)
            if any(cucumber_annotation.search(annotation) for annotation in annotations):
                continue

            if not has_step:
                method_match = re.search(r'public\s+\w+\s+(\w+)\s*\(', line)
                method_name = method_match.group(1) if method_match else 'unknown'
                
                findings.append(Finding(
                    rule_id="R9",
                    severity=SUGGESTION,
                    title=f"Public method '{method_name}' missing @Step annotation",
                    location=f"{filepath}:{i}",
                    evidence=line.strip(),
                    impact="Public methods in Steps classes should have @Step annotation for better test reporting and traceability",
                    suggestion="Add @Step annotation: @Step(\"Method description\")"
                ))
    
    return findings


def check_empty_catch_typescript(content: str, filepath: str) -> List[Finding]:
    """R23: Empty catch blocks; R11 is reserved for exact error messages."""
    if not filepath.endswith(('.ts', '.tsx', '.js', '.java')):
        return []
    findings = []
    for match in re.finditer(r'\bcatch\s*(\([^)]*\))?\s*\{\s*\}', mask_js_literals(content)):
        line = content[:match.start()].count('\n') + 1
        findings.append(Finding(
            rule_id="R23", severity=WARNING, title="Empty catch block detected",
            location=f"{filepath}:{line}", evidence="catch block contains no executable handling",
            impact="Empty catch blocks silently swallow errors and hide test failures",
            suggestion="Handle the error or re-throw it",
        ))
    return findings


def check_first_action_locator(content: str, filepath: str) -> List[Finding]:
    """R15: Check for .first() on action locators (click, fill, check) — single-line + multi-line variable pattern"""
    findings = []
    
    if not (filepath.endswith('.ts') or filepath.endswith('.tsx')):
        return findings
    
    lines = content.split('\n')
    code_lines = _mask_usage_sites(content).split('\n')
    action_methods = ACTION_METHODS

    for i, line in enumerate(code_lines, 1):
        if '.first()' not in line:
            continue
        
        stripped = lines[i-1].strip()
        if stripped.startswith('//') or stripped.startswith('/*') or stripped.startswith('*'):
            continue
        
        # Single-line pattern: .first().action()
        for method in action_methods:
            if re.search(rf'\.first\(\)\s*\.{re.escape(method)}\s*\(', line):
                if ('// first-row-allow' in lines[i-1] or
                    (i >= 2 and '// first-row-allow' in lines[i-2])):
                    continue
                findings.append(Finding(
                    rule_id="R15",
                    severity=WARNING,
                    title=f"Action locator uses .first().{method}() - may not be unique",
                    location=f"{filepath}:{i}",
                    evidence=stripped,
                    impact="Using .first() on action locators may interact with wrong element if multiple match. Locator should be unique or scoped.",
                    suggestion="Use more specific selector or scope to container: page.locator('form#login .submit-button').click() or getByRole('button', { name: 'Submit' }).click()"
                ))
                break
        
        # Multi-line pattern: variable = page.locator(...).first(); await variable.action()
        var_match = re.search(r'(?:const|let|var)\s+(\w+)\s*=\s*.+\.first\(\)', line)
        if var_match:
            var_name = var_match.group(1)
            if ('// first-row-allow' in line or
                (i >= 2 and '// first-row-allow' in lines[i-2]) or
                (i >= 1 and '// first-row-allow' in lines[i-1])):
                continue
            context_end = min(len(lines), i + 15)
            for j in range(i, context_end):
                ctx_line = code_lines[j].strip()
                if ctx_line.startswith('//'):
                    continue
                for method in action_methods:
                    if re.search(rf'{re.escape(var_name)}\s*\.{re.escape(method)}\s*\(', ctx_line):
                        findings.append(Finding(
                            rule_id="R15",
                            severity=WARNING,
                            title=f"Action locator '{var_name}' uses .first() then .{method}() on line {j+1} - may not be unique",
                            location=f"{filepath}:{i}",
                            evidence=f"line {i}: {stripped}\nline {j+1}: {lines[j].strip()}",
                            impact="Using .first() on action locators may interact with wrong element if multiple match. Locator should be unique or scoped.",
                            suggestion="Use more specific selector or scope to container"
                        ))
                        break
    
    return findings


def check_missing_return_type(content: str, filepath: str) -> List[Finding]:
    """R9: Check for exported functions without return type in TypeScript"""
    findings = []
    
    if not (filepath.endswith('.ts') or filepath.endswith('.tsx')):
        return findings
    
    lines = content.split('\n')
    
    for i, line in enumerate(lines, 1):
        # Match exported async functions without return type
        if re.search(r'^\s*export\s+(async\s+)?function\s+\w+\s*\([^)]*\)\s*\{', line):
            # Check if line has return type annotation (:) before opening brace
            if not re.search(r'\)\s*:\s*\w+', line):
                func_match = re.search(r'function\s+(\w+)', line)
                func_name = func_match.group(1) if func_match else 'unknown'
                
                findings.append(Finding(
                    rule_id="R9",
                    severity=SUGGESTION,
                    title=f"Exported function '{func_name}' missing return type",
                    location=f"{filepath}:{i}",
                    evidence=line.strip(),
                    impact="Exported functions should have explicit return types for better type safety and API documentation",
                    suggestion="Add return type: export async function myFunction(): Promise<void> { ... }"
                ))
    
    return findings


def check_unused_imports_typescript(content: str, filepath: str) -> List[Finding]:
    """CODE-QUAL-001: Check for unused imports in TypeScript files.
    
    Framework imports like 'expect', 'test', 'describe' from test frameworks are NOT unused
    if they are used in assertions or test definitions. Count actual usage in code.
    """
    findings = []
    
    if not (filepath.endswith('.ts') or filepath.endswith('.tsx')):
        return findings
    
    lines = content.split('\n')
    
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        
        if stripped.startswith('//') or stripped.startswith('/*') or stripped.startswith('*'):
            continue
        
        named_import_match = re.search(r'import\s+(?:type\s+)?{([^}]+)}\s+from', line)
        if named_import_match:
            imports = [imp.strip() for imp in named_import_match.group(1).split(',')]
            
            content_without_import = '\n'.join(lines[:i-1] + lines[i:])
            
            for imp in imports:
                if not imp or imp.startswith('type '):
                    continue
                
                clean_imp = imp.split(' as ')[0].strip() if ' as ' in imp else imp.strip()
                if not clean_imp:
                    continue
                
                import_pattern = re.compile(r'\b' + re.escape(clean_imp) + r'\b')
                usage_count = len(import_pattern.findall(content_without_import))
                
                if usage_count == 0:
                    findings.append(Finding(
                        rule_id="CODE-QUAL-001",
                        severity=SUGGESTION,
                        title=f"Unused import: '{clean_imp}'",
                        location=f"{filepath}:{i}",
                        evidence=f"import {{ {imp} }} from '...'",
                        impact="Unused imports increase bundle size and reduce code clarity",
                        suggestion=f"Remove unused import: '{clean_imp}'"
                    ))
        
        default_import_match = re.search(r'import\s+(\w+)\s+from\s+[\'"]', line)
        if default_import_match and not named_import_match:
            default_imp = default_import_match.group(1)
            
            if default_imp in ['type', 'React']:
                continue
            
            content_without_import = '\n'.join(lines[:i-1] + lines[i:])
            
            import_pattern = re.compile(r'\b' + re.escape(default_imp) + r'\b')
            usage_count = len(import_pattern.findall(content_without_import))
            
            if usage_count == 0:
                findings.append(Finding(
                    rule_id="CODE-QUAL-001",
                    severity=SUGGESTION,
                    title=f"Unused import: '{default_imp}'",
                    location=f"{filepath}:{i}",
                    evidence=f"import {default_imp} from '...'",
                    impact="Unused imports increase bundle size and reduce code clarity",
                    suggestion=f"Remove unused import: '{default_imp}'"
                ))
    
    return findings


def _mask_usage_sites(content: str) -> str:
    """Blank comments and plain strings, keep code and template expressions (length-preserving)."""
    chars = list(content)
    n = len(content)
    i = 0
    while i < n:
        ch = content[i]
        if ch == '/' and i + 1 < n and content[i + 1] == '/':
            end = content.find('\n', i)
            end = n if end < 0 else end
            for k in range(i, end):
                chars[k] = ' '
            i = end
            continue
        if ch == '/' and i + 1 < n and content[i + 1] == '*':
            end = content.find('*/', i + 2)
            end = n if end < 0 else end + 2
            for k in range(i, end):
                if chars[k] != '\n':
                    chars[k] = ' '
            i = end
            continue
        if ch in ("'", '"'):
            quote = ch
            i += 1
            while i < n:
                if content[i] == '\\':
                    i += 2
                    continue
                if content[i] == quote:
                    i += 1
                    break
                if chars[i] != '\n':
                    chars[i] = ' '
                i += 1
            continue
        if ch == '`':
            i += 1
            while i < n:
                if content[i] == '\\':
                    i += 2
                    continue
                if content[i] == '$' and i + 1 < n and content[i + 1] == '{':
                    chars[i] = ' '
                    chars[i + 1] = ' '
                    i += 2
                    depth = 1
                    while i < n and depth:
                        if content[i] == '{':
                            depth += 1
                        elif content[i] == '}':
                            depth -= 1
                            if depth == 0:
                                chars[i] = ' '
                                i += 1
                                break
                        i += 1
                    continue
                if content[i] == '`':
                    i += 1
                    break
                if chars[i] != '\n':
                    chars[i] = ' '
                i += 1
            continue
        i += 1
    return ''.join(chars)


def _balanced_close(code: str, start: int, open_char: str = '{', close_char: str = '}') -> int:
    depth = 0
    for i in range(start, len(code)):
        if code[i] == open_char:
            depth += 1
        elif code[i] == close_char:
            depth -= 1
            if depth == 0:
                return i
    return -1


def _enclosing_brace(code: str, pos: int) -> Tuple[int, int]:
    best = None
    for i in range(pos):
        if code[i] == '{':
            close = _balanced_close(code, i)
            if close >= pos:
                best = (i, close)
    return best if best else (0, len(code))


def _following_body_brace(code: str, pos: int) -> Tuple[int, int]:
    i = code.find('{', pos)
    while i >= 0:
        close = _balanced_close(code, i)
        if close > i:
            return (i, close)
        i = code.find('{', i + 1)
    return (0, len(code))


def _split_top_level(text: str) -> List[Tuple[str, int]]:
    parts = []
    depth = 0
    start = 0
    pairs = {'(': ')', '[': ']', '{': '}'}
    closers = set(pairs.values())
    for i, ch in enumerate(text):
        if ch in pairs:
            depth += 1
        elif ch in closers:
            depth -= 1
        elif ch == ',' and depth == 0:
            parts.append((text[start:i], start))
            start = i + 1
    parts.append((text[start:], start))
    return parts


def check_ignored_destructured_option(content: str, filepath: str) -> List[Finding]:
    """CODE-QUAL-001 / code.unusedDeclaration: destructured option with a default that is never referenced.

    A documented option is dead when its binding is declared in a destructuring with a
    default but never read in the enclosing scope, so the downstream call necessarily
    uses a literal or a derived value instead. Catches three replacement shapes that a
    literal-only check misses: a derived call (`detectMailProvider(...)`), a literal
    equal to the default, and an `undefined` default replaced by a literal `undefined`.
    """
    findings = []
    if not (filepath.endswith('.ts') or filepath.endswith('.tsx')):
        return findings

    structural = mask_js_literals(content)
    usage = _mask_usage_sites(content)

    for match in re.finditer(r'\bconst\s*\{|\(\s*\{', structural):
        open_brace = structural.find('{', match.start())
        if open_brace < 0:
            continue
        close_brace = _balanced_close(structural, open_brace)
        if close_brace < 0:
            continue

        block = structural[open_brace + 1:close_brace]
        parsed = []
        has_default = False
        for part_text, part_offset in _split_top_level(block):
            part = part_text.strip()
            if not part:
                continue
            binding = re.match(
                r'^\s*([A-Za-z_$][\w$]*)\s*(?::\s*([A-Za-z_$][\w$]*))?\s*(?:=\s*([\s\S]+))?$',
                part,
            )
            if not binding:
                parsed = []
                break
            name = binding.group(2) or binding.group(1)
            default = binding.group(3)
            part_start = open_brace + 1 + part_offset
            leading = len(part_text) - len(part_text.lstrip())
            parsed.append((name, default, part_start, len(part_text), leading))
            if default is not None and default.strip():
                has_default = True

        if not has_default or not parsed:
            continue

        is_const = structural[match.start():open_brace].strip().startswith('const')
        if is_const:
            scope_start, scope_end = _enclosing_brace(structural, match.start())
        else:
            scope_start, scope_end = _following_body_brace(structural, close_brace + 1)
        scope = usage[scope_start:scope_end]

        for name, default, part_start, part_len, leading in parsed:
            if default is None or not default.strip() or name.startswith('_'):
                continue
            if is_const:
                relative = part_start - scope_start
                if relative < 0 or relative + part_len > len(scope):
                    continue
                usage_code = scope[:relative] + (' ' * part_len) + scope[relative + part_len:]
            else:
                usage_code = scope
            if re.search(r'\b' + re.escape(name) + r'\b', usage_code):
                continue
            line = content[:part_start + leading].count('\n') + 1
            findings.append(Finding(
                rule_id="code.unusedDeclaration",
                severity=WARNING,
                title=f"Ignored destructured option: '{name}'",
                location=f"{filepath}:{line}",
                evidence=f"'{name}' declared with a default in destructuring but never referenced in the enclosing scope",
                impact="Callers cannot override the documented option; the downstream call uses a literal or derived value instead",
                suggestion=f"Forward '{name}' to the downstream call, or remove it from the options interface",
            ))

    return findings


def check_type_only_reexport(content: str, filepath: str) -> List[Finding]:
    """CODE-QUAL-002: Check for type-only re-exports flagged as runtime exports"""
    findings = []
    
    if not (filepath.endswith('.ts') or filepath.endswith('.tsx')):
        return findings
    
    lines = content.split('\n')
    
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        
        # Check for export * from './types' or similar
        if re.search(r'export\s+\*\s+from\s+[\'"]\./types[\'"]', line):
            # This is a type-only re-export, should not be flagged as runtime export
            # No finding needed - this is correct behavior
            pass
    
    return findings


def check_tag_path_consistency(content: str, filepath: str) -> List[Finding]:
    """AUTO-CONT-001: Check for tag-path consistency"""
    findings = []
    
    if not filepath.endswith('.spec.ts'):
        return findings
    
    # Extract immediate parent folder (the feature folder, e.g. 'digidoc-neo')
    path_parts = filepath.split('/')
    # Find the feature folder: the folder just before the .spec.ts file
    feature_folder = path_parts[-2] if len(path_parts) >= 2 else ''
    
    ancestor_names = {part.lower().replace('-', '').replace('_', '') for part in path_parts[:-1]}

    # Normalize folder name for comparison (e.g. 'digidoc-neo' -> 'digidocneo')
    feature_normalized = feature_folder.lower().replace('-', '').replace('_', '')
    
    # Look for test tags in content
    test_pattern = re.compile(r'(test|it)\s*\([^,]+,\s*async\s*\([^)]*\)\s*=>\s*\{', re.IGNORECASE)
    
    for match in test_pattern.finditer(content):
        start = match.start()
        title_end = content.find(',', start)
        if title_end == -1:
            continue
        
        test_title = content[start:title_end]
        
        # Extract tags from test title
        tags = re.findall(r'@([a-zA-Z0-9_-]+)', test_title)
        
        for tag in tags:
            if 'daily' in tag:
                # Extract project from tag (e.g., @cots-automationPortal-daily-staging)
                tag_parts = tag.split('-')
                if len(tag_parts) >= 2:
                    project = tag_parts[1].lower().replace('-', '').replace('_', '')
                    
                    # Check if tag project matches feature folder
                    if project not in ancestor_names and feature_normalized:
                        line_num = content[:match.start()].count('\n') + 1
                        findings.append(Finding(
                            rule_id="AUTO-CONT-001",
                            severity=SUGGESTION,
                            title=f"Tag '@{tag}' project '{tag_parts[1]}' may not match folder '{feature_folder}'",
                            location=f"{filepath}:{line_num}",
                            evidence=f"Test tag: @{tag}, folder: {feature_folder}",
                            impact="Tags should match folder structure for proper test organization and filtering",
                            suggestion=f"Verify tag project matches folder: expected '{feature_folder}' or similar"
                        ))
    
    return findings


def check_breaking_export_removal(content: str, filepath: str, is_diff: bool = False) -> List[Finding]:
    """QA-PRD-003: Check for breaking changes in index.ts files"""
    findings = []
    
    if not filepath.endswith('index.ts') and not filepath.endswith('index.tsx'):
        return findings
    
    if is_diff:
        lines = content.split('\n')
        removed_exports = 0
        added_exports = 0
        
        for line in lines:
            if line.startswith('-') and 'export' in line:
                removed_exports += 1
            elif line.startswith('+') and 'export' in line:
                added_exports += 1
        
        if removed_exports >= 3 and added_exports == 0:
            findings.append(Finding(
                rule_id="QA-PRD-003",
                severity=WARNING,
                title="Breaking change: All exports removed from index file",
                location=filepath,
                evidence=f"Removed {removed_exports} export statements",
                impact="Removing all exports from index files breaks downstream consumers",
                suggestion="Add deprecation notices or provide migration path before removing exports"
            ))
    else:
        export_count = len(re.findall(r'^\s*export\s+', content, re.MULTILINE))
        if export_count == 0:
            findings.append(Finding(
                rule_id="QA-PRD-003",
                severity=WARNING,
                title="Index file has no exports",
                location=filepath,
                evidence="File is empty or has no export statements",
                impact="Index files should export modules for consumers",
                suggestion="Add export statements or delete the index file"
            ))
    
    return findings


def check_deep_import_paths(content: str, filepath: str) -> List[Finding]:
    """CODE-QUAL-002: Check for deep relative imports (>4 levels)"""
    findings = []
    
    if not (filepath.endswith('.ts') or filepath.endswith('.tsx') or filepath.endswith('.js')):
        return findings
    
    lines = content.split('\n')
    
    for i, line in enumerate(lines, 1):
        import_match = re.search(r'from\s+[\'"](\.\.?/[^\'"]+)[\'"]', line)
        if not import_match:
            continue
        
        import_path = import_match.group(1)
        depth = import_path.count('../')
        
        if depth > 4:
            findings.append(Finding(
                rule_id="CODE-QUAL-002",
                severity=SUGGESTION,
                title=f"Deep relative import path ({depth} levels)",
                location=f"{filepath}:{i}",
                evidence=f"import ... from '{import_path}'",
                impact="Deep relative imports are fragile and hard to maintain. Refactoring can break many imports.",
                suggestion="Use absolute imports with path aliases (e.g., @/fixtures/...) or restructure to reduce nesting"
            ))
    
    return findings


def check_english_content(content: str, filepath: str) -> List[Finding]:
    """R22: Check for non-English content in comments and documentation"""
    findings = []
    
    # Only check code and documentation files
    if not any(filepath.endswith(ext) for ext in ['.ts', '.tsx', '.js', '.jsx', '.java', '.md', '.py']):
        return findings
    
    lines = content.split('\n')
    
    # Common non-English character patterns (simplified detection)
    # Detects common non-ASCII characters that indicate non-English text
    non_english_patterns = [
        r'[áéíóúüñÁÉÍÓÚÜÑ]',  # Spanish/Portuguese accents
        r'[àèìòùÀÈÌÒÙ]',  # Italian/French accents
        r'[âêîôûÂÊÎÔÛ]',  # French circumflex
        r'[äëïöüÄËÏÖÜ]',  # German umlauts
        r'[çÇ]',  # French cedilla
        r'[åÅøØæÆ]',  # Scandinavian
        r'[čďěňřšťůžČĎĚŇŘŠŤŮŽ]',  # Czech
        r'[ąćęłńóśźżĄĆĘŁŃÓŚŹŻ]',  # Polish
        r'[бвгджзйклмнптфхцчшщъыьэюяБВГДЖЗЙКЛМНПТФХЦЧШЩЪЫЬЭЮЯ]',  # Russian/Cyrillic
        r'[αβγδεζηθικλμνξοπρστυφχψωΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩ]',  # Greek
        r'[\u4e00-\u9fff]',  # Chinese characters
        r'[\u3040-\u309f]',  # Japanese Hiragana
        r'[\u30a0-\u30ff]',  # Japanese Katakana
        r'[\uac00-\ud7af]',  # Korean Hangul
        r'[\u0600-\u06ff]',  # Arabic
        r'[\u0980-\u09ff]',  # Bengali
        r'[\u0900-\u097f]',  # Devanagari (Hindi)
        r'[\u0e00-\u0e7f]',  # Thai
    ]
    
    for i, line in enumerate(lines, 1):
        # Skip lines that are purely code (no comments)
        stripped = line.strip()
        if not stripped:
            continue
        
        # Check comments (// or # or /* */ or /** */)
        comment_match = re.search(r'(//|#|/\*+|\*+)\s*(.+)', line)
        if not comment_match:
            continue
        
        comment_text = comment_match.group(2)
        
        # Skip if comment is too short (likely just symbols)
        if len(comment_text) < 3:
            continue
        
        # Check for non-English characters
        for pattern in non_english_patterns:
            if re.search(pattern, comment_text):
                findings.append(Finding(
                    rule_id="R22",
                    severity=SUGGESTION,
                    title="Non-English content detected in comment",
                    location=f"{filepath}:{i}",
                    evidence=stripped[:100],
                    impact="Repository content should be in English for better accessibility and maintainability",
                    suggestion="Translate comment to English. Exceptions: domain-specific terms (QATM, Peruri), user quotes, or templates that must remain in original language"
                ))
                break  # Only report once per line
    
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


def check_error_handling(content: str, filepath: str) -> List[Finding]:
    """R23: Check for error handling issues in test code"""
    findings = []
    
    if not (filepath.endswith('.ts') or filepath.endswith('.tsx') or filepath.endswith('.js')):
        return findings
    
    lines = content.split('\n')
    
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        
        # Skip comment lines
        if stripped.startswith('//') or stripped.startswith('/*') or stripped.startswith('*'):
            continue
        
        # Pattern 2: Catch with only console.log (no re-throw or recovery)
        if re.search(r'catch\s*\([^)]*\)\s*\{\s*console\.log\([^)]*\)\s*\}', line):
            findings.append(Finding(
                rule_id="R23",
                severity=WARNING,
                title="Catch block only logs error without re-throw or recovery",
                location=f"{filepath}:{i}",
                evidence=line.strip(),
                impact="Error is logged but not handled or re-thrown, potentially hiding failures",
                suggestion="Add re-throw or recovery: catch (error) { console.error(error); throw error; }"
            ))
        
        # Pattern 3: Try-catch around assertions (hides test failures)
        # Only flag if: try block contains expect() AND catch block does NOT re-throw AND catch block is not empty (empty = Pattern 1)
        if 'try' in line and '{' in line and i < len(lines):
            try_start = i - 1
            brace_depth = 0
            try_block_end = -1
            catch_start = -1
            catch_block_end = -1
            
            # Find try block end and catch start
            for j in range(try_start, min(len(lines), try_start + 30)):
                for ch in lines[j]:
                    if ch == '{':
                        brace_depth += 1
                    elif ch == '}':
                        brace_depth -= 1
                        if brace_depth == 0 and j > try_start:
                            if try_block_end == -1:
                                try_block_end = j
                            elif catch_start != -1:
                                catch_block_end = j
                                break
                if 'catch' in lines[j] and try_block_end != -1 and catch_start == -1:
                    catch_start = j
                if catch_block_end != -1:
                    break
            
            if try_block_end != -1 and catch_start != -1:
                try_content = '\n'.join(lines[try_start:try_block_end + 1])
                catch_content = '\n'.join(lines[catch_start:catch_block_end + 1]) if catch_block_end != -1 else '\n'.join(lines[catch_start:catch_start + 10])
                
                has_expect_in_try = 'expect(' in try_content
                has_rethrow_in_catch = bool(re.search(r'throw\s+(error|e|ex|err)', catch_content))
                catch_is_empty = bool(re.search(r'catch\s*\([^)]*\)\s*\{\s*\}', catch_content))
                
                if has_expect_in_try and not has_rethrow_in_catch and not catch_is_empty:
                    findings.append(Finding(
                        rule_id="R23",
                        severity=WARNING,
                        title="Try-catch around assertion may hide test failures",
                        location=f"{filepath}:{i}",
                        evidence="Try-catch block contains expect() assertion without re-throw",
                        impact="Catching assertion errors hides test failures and provides false confidence",
                        suggestion="Remove try-catch around assertions, or add explicit error handling that re-throws"
                    ))
    
    return findings


def check_schema_validation(content: str, filepath: str) -> List[Finding]:
    """R24: Check for missing schema validation in API tests"""
    findings = []
    
    # Only check TypeScript/JavaScript/Java files
    if not (filepath.endswith('.ts') or filepath.endswith('.tsx') or filepath.endswith('.java')):
        return findings
    
    lines = content.split('\n')
    
    # Check each API call individually
    for i, line in enumerate(lines, 1):
        # Detect API calls
        if 'request.get(' in line or 'request.post(' in line or 'request.put(' in line or 'request.delete(' in line:
            # Look ahead 10 lines to see if there's schema validation
            context = '\n'.join(lines[i-1:min(i+10, len(lines))])
            
            # Check if this specific API call has schema validation
            has_validation = 'toMatchJsonSchema' in context or 'matchesJsonSchema' in context or 'matchesSchema' in context
            
            if not has_validation:
                findings.append(Finding(
                    rule_id="R24",
                    severity=WARNING,
                    title="API response not validated against JSON schema",
                    location=f"{filepath}:{i}",
                    evidence=line.strip(),
                    impact="API responses should be validated against schema to ensure contract compliance",
                    suggestion="Add schema validation: await expect(response).toMatchJsonSchema(schema)"
                ))
    
    return findings


def check_test_data_management(content: str, filepath: str) -> List[Finding]:
    """R25: Check for hardcoded test data"""
    findings = []
    
    if not (filepath.endswith('.ts') or filepath.endswith('.tsx') or filepath.endswith('.js')):
        return findings
    
    lines = content.split('\n')
    
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        
        # Skip comment lines
        if stripped.startswith('//') or stripped.startswith('/*') or stripped.startswith('*'):
            continue
        
        # Pattern 1: Hardcoded email addresses (not from env/fixture)
        if re.search(r'[\'"][a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}[\'"]', line):
            # Skip if it's from env or fixture
            emails = re.findall(r'[\'"]([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})[\'"]', line)
            # Reserved example domains are static input data, not tenant configuration.
            domains = [email.rsplit('@', 1)[1].lower() for email in emails]
            if domains and all(domain in {'example.com', 'example.org', 'example.net'} or
                               any(domain.endswith('.' + root) for root in ('example.com', 'example.org', 'example.net'))
                               for domain in domains):
                continue
            if 'process.env' not in line and 'fixture' not in line.lower() and 'test-data' not in line.lower():
                findings.append(Finding(
                    rule_id="R25",
                    severity=WARNING,
                    title="Hardcoded email address in test",
                    location=f"{filepath}:{i}",
                    evidence=line.strip(),
                    impact="Hardcoded test data should come from fixtures or environment variables for reusability",
                    suggestion="Use fixture or environment variable: const email = process.env.TEST_EMAIL || fixture.email"
                ))
        
        # Pattern 2: Hardcoded phone numbers
        if re.search(r'[\'"]\+?[0-9]{10,15}[\'"]', line):
            if 'process.env' not in line and 'fixture' not in line.lower():
                findings.append(Finding(
                    rule_id="R25",
                    severity=WARNING,
                    title="Hardcoded phone number in test",
                    location=f"{filepath}:{i}",
                    evidence=line.strip(),
                    impact="Hardcoded test data should come from fixtures or environment variables",
                    suggestion="Use fixture or environment variable: const phone = process.env.TEST_PHONE || fixture.phone"
                ))
        
        # Pattern 3: Hardcoded IDs (alphanumeric codes like "A001", "12345")
        if re.search(r'[\'"][A-Z][0-9]{3,}[\'"]', line) or re.search(r'[\'"][0-9]{5,}[\'"]', line):
            if 'process.env' not in line and 'fixture' not in line.lower():
                findings.append(Finding(
                    rule_id="R25",
                    severity=WARNING,
                    title="Hardcoded ID in test",
                    location=f"{filepath}:{i}",
                    evidence=line.strip(),
                    impact="Hardcoded IDs should come from fixtures or environment variables",
                    suggestion="Use fixture or environment variable: const id = process.env.TEST_ID || fixture.id"
                ))
    
    return findings


def check_sql_injection(content: str, filepath: str) -> List[Finding]:
    """R26: Require dynamic SQL syntax reaching a recognized query sink."""
    if not filepath.endswith(('.ts', '.tsx', '.js', '.java')):
        return []
    code = mask_js_literals(content)
    sql = re.compile(
        r'\b(?:SELECT\b[\s\S]*?\bFROM|DELETE\s+FROM|INSERT\s+INTO|'
        r'UPDATE\s+\w+\s+SET|(?:DROP|CREATE)\s+TABLE)\b', re.I)
    literals = r"//[^\n]*|/\*[\s\S]*?\*/|\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`"

    def dynamic_sql(expression):
        strings = [m.group() for m in re.finditer(literals, expression)
                   if not m.group().startswith('/')]
        has_sql = any(sql.search(value[1:-1]) for value in strings)
        dynamic = any(value.startswith('`') and '${' in value for value in strings)
        outside_strings = re.sub(literals, lambda m: ' ' * len(m.group()), expression)
        dynamic |= bool(re.search(r'\+\s*[A-Za-z_$]', outside_strings))
        return has_sql and dynamic

    findings = []
    reported = set()
    sinks = r'\.\s*(?:query|execute|executeQuery|executeUpdate|prepareStatement|createQuery|raw)\s*\('
    for sink in re.finditer(sinks, code):
        parsed = call_arguments(code, sink.end() - 1)
        if parsed is None or not parsed[1]:
            continue
        start, end = parsed[1][0]
        expression = content[start:end]
        source_start = start
        variable = expression.strip()
        if re.fullmatch(r'[A-Za-z_$]\w*', variable):
            # shortcut: one local assignment, no aliases or control-flow joins.
            boundary = max(code.rfind('{', 0, sink.start()), code.rfind('}', 0, sink.start()))
            assignments = list(re.finditer(r'\b' + re.escape(variable) + r'\s*=(?!=)',
                                            code[boundary + 1:sink.start()]))
            if not assignments:
                continue
            assignment = assignments[-1]
            source_start = boundary + 1 + assignment.end()
            source_end = code.find(';', source_start, sink.start())
            if source_end < 0:
                continue
            expression = content[source_start:source_end]
        if not dynamic_sql(expression):
            continue
        source_start += len(expression) - len(expression.lstrip())
        line = content[:source_start].count('\n') + 1
        # One finding per (file, sink line) and per source expression line:
        # derivative findings for the same sink are duplicates of the umbrella
        # finding (adjudication 281!458: 3 duplicate BLOCKERs, same sink).
        sink_line = content[:sink.start()].count('\n') + 1
        if line in reported or ('sink', sink_line) in reported:
            continue
        reported.add(line)
        reported.add(('sink', sink_line))
        findings.append(Finding(
            rule_id="R26", severity=BLOCKER,
            title="Dynamic SQL reaches a query execution sink",
            location=f"{filepath}:{line}", evidence=expression.strip(),
            impact="Interpolated or concatenated SQL can execute input as SQL syntax",
            suggestion="Use a parameterized query or PreparedStatement with bound values",
        ))
    return findings


def check_non_descriptive_test_name(content: str, filepath: str) -> List[Finding]:
    """R27: Check for non-descriptive test names (e.g. 'test1', 'should work')"""
    findings = []

    non_descriptive_patterns = [
        r'test\d*',
        r'should work\b',
        r'should pass\b',
        r'foo\b',
        r'bar\b',
        r'untitled',
        r'new test',
        r'my test',
        r'test case',
        r'scenario \d+',
        r'todo',
        r'wip',
    ]

    is_java = filepath.endswith('.java')
    
    if is_java:
        java_test_pattern = re.compile(
            r'(?:@(?:\w+\.)*\w+(?:\s*\(\s*"(?:\\.|[^"\\])*"\s*\))?\s+)*'
            r'@Test\b(?:\s|/\*.*?\*/|//[^\n]*\n|'
            r'@(?:\w+\.)*\w+(?:\s*\(\s*"(?:\\.|[^"\\])*"\s*\))?)*'
            r'(?:public\s+)?void\s+(\w+)\s*\(', re.MULTILINE | re.DOTALL)
        for match in java_test_pattern.finditer(content):
            if not re.search(r'@Test\b', mask_js_literals(content)[match.start():match.end()]):
                continue
            method_name = match.group(1)
            display = re.search(r'@(?:\w+\.)*DisplayName\(\s*"((?:\\.|[^"\\])*)"\s*\)', match.group())
            name = display.group(1) if display else method_name
            test_name = ' '.join(re.sub(r'(?<!\S)@[\w:-]+\b', '', name).lower().split())
            
            for pattern in non_descriptive_patterns:
                if re.fullmatch(pattern, test_name, re.IGNORECASE):
                    line_num = content[:match.start()].count('\n') + 1
                    findings.append(Finding(
                        rule_id="R27",
                        severity=WARNING,
                        title=f"Non-descriptive test name: '{name}'",
                        location=f"{filepath}:{line_num}",
                        evidence=f"@Test void {method_name}()",
                        impact="Non-descriptive test names make debugging and test reports harder to understand",
                        suggestion="Use descriptive name: testValidLoginFlow, shouldReturnErrorForInvalidEmail"
                    ))
                    break
    else:
        test_pattern = re.compile(r"(test|it)\s*\(\s*['\"]([^'\"]+)['\"]", re.IGNORECASE)
        for match in test_pattern.finditer(content):
            test_name = re.sub(r'(?<!\S)@[\w:-]+\b', '', match.group(2))
            test_name = ' '.join(test_name.lower().split())

            for pattern in non_descriptive_patterns:
                if re.fullmatch(pattern, test_name, re.IGNORECASE):
                    line_num = content[:match.start()].count('\n') + 1
                    findings.append(Finding(
                        rule_id="R27",
                        severity=WARNING,
                        title=f"Non-descriptive test name: '{match.group(2)}'",
                        location=f"{filepath}:{line_num}",
                        evidence=f"test('{match.group(2)}', ...)",
                        impact="Non-descriptive test names make debugging and test reports harder to understand",
                        suggestion="Use descriptive name: test('@e2e should show error message for invalid email', ...)"
                    ))
                    break

    return findings


def mask_js_literals(content: str) -> str:
    """Keep offsets and delimiters while hiding comments and string contents."""
    pattern = r"//[^\n]*|/\*[\s\S]*?\*/|\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`"
    def mask(match):
        value = match.group()
        hidden = ''.join('\n' if char == '\n' else ' ' for char in value)
        # A literal remains an argument even when it contains only punctuation.
        return hidden if value.startswith(('/',)) else 'x' + hidden[1:]
    return re.sub(pattern, mask, content)


def call_arguments(code: str, start: int):
    """Return the closing offset and top-level argument spans of a balanced call."""
    stack = [')']
    parts = []
    part = start + 1
    pairs = {'(': ')', '[': ']', '{': '}'}
    for offset in range(start + 1, len(code)):
        char = code[offset]
        if char in pairs:
            stack.append(pairs[char])
        elif char in ')]}':
            if char != stack.pop():
                return None
            if not stack:
                if code[part:offset].strip():
                    parts.append((part, offset))
                return offset, parts
        elif char == ',' and len(stack) == 1:
            parts.append((part, offset))
            part = offset + 1
    return None


def check_assertion_without_message(content: str, filepath: str) -> List[Finding]:
    """R28: Inspect expect's arguments separately from nested calls and matchers."""
    is_java = filepath.endswith('.java')
    
    if is_java:
        return _check_java_assertion_without_message(content, filepath)
    
    if not filepath.endswith(('.ts', '.tsx', '.js')):
        return []
    
    findings = []
    code = mask_js_literals(content)
    for match in re.finditer(r'\bexpect(?:\.soft)?\s*\(', code):
        parsed = call_arguments(code, match.end() - 1)
        if parsed is None:
            continue
        end, args = parsed
        matcher = re.match(r'\s*\.(?:(?:not|resolves|rejects)\s*\.\s*)*to[A-Za-z]+\s*\(', code[end + 1:])
        if not matcher or len(args) != 1:
            continue
        line = content[:match.start()].count('\n') + 1
        findings.append(Finding(
            rule_id="R28", severity=SUGGESTION, title="Assertion missing custom failure message",
            location=f"{filepath}:{line}", evidence="expect has one argument and a matcher",
            impact="Assertions without custom messages make failures harder to diagnose",
            suggestion="Add the message as expect's second argument: expect(value, 'Expected result').toBe(expected)",
        ))
    return findings


def _check_java_assertion_without_message(content: str, filepath: str) -> List[Finding]:
    """R28 for Java: Check JUnit assertions missing custom failure messages."""
    findings = []
    java_assertion_methods = [
        'assertEquals', 'assertTrue', 'assertFalse',
        'assertNotNull', 'assertNull', 'assertSame', 'assertNotEquals',
    ]
    pattern = re.compile(
        r'\b(' + '|'.join(java_assertion_methods) + r')\s*\('
    )
    for match in pattern.finditer(content):
        method = match.group(1)
        paren_start = match.end() - 1
        depth = 0
        arg_count = 1
        i = paren_start + 1
        while i < len(content):
            ch = content[i]
            if ch == '(':
                depth += 1
            elif ch == ')':
                if depth == 0:
                    break
                depth -= 1
            elif ch == ',' and depth == 0:
                arg_count += 1
            elif ch == '"' or ch == "'":
                quote = ch
                i += 1
                while i < len(content) and content[i] != quote:
                    if content[i] == '\\':
                        i += 1
                    i += 1
            i += 1
        has_message = (arg_count >= 3) if method == 'assertEquals' or method == 'assertNotEquals' else (arg_count >= 2)
        if not has_message:
            line_num = content[:match.start()].count('\n') + 1
            findings.append(Finding(
                rule_id="R28", severity=SUGGESTION, title="Assertion missing custom failure message",
                location=f"{filepath}:{line_num}", evidence=f"{method}() without message parameter",
                impact="Assertions without custom messages make failures harder to diagnose",
                suggestion=f"Add message parameter: {method}(..., \"descriptive message\")",
            ))
    return findings


def check_duplicate_test_steps(content: str, filepath: str) -> List[Finding]:
    """R29: Compare adjacent complete steps without crossing a state transition."""
    findings = []
    code = mask_js_literals(content)
    previous = None
    offset = 0
    for line_num, line in enumerate(content.splitlines(keepends=True), 1):
        visible = code[offset:offset + len(line)].strip()
        offset += len(line)
        if not visible:
            continue
        # shortcut: only complete single-line await statements; semantic reuse needs model review.
        complete = (visible.startswith('await ') and visible.endswith(';')
                    and visible.count('(') == visible.count(')')
                    and visible.count('[') == visible.count(']')
                    and visible.count('{') == visible.count('}'))
        if not complete:
            previous = None
            continue
        step = line.strip()
        if previous and previous[0] == step:
            findings.append(Finding(
                rule_id="R29", severity=SUGGESTION,
                title=f"Consecutive repeated test step (also at line {previous[1]})",
                location=f"{filepath}:{line_num}", evidence=step[:80],
                impact="Consecutive identical steps may be redundant; UI effects still require review",
                suggestion="Verify both steps have the same purpose and state before removing or extracting",
            ))
        previous = (step, line_num)
    return findings


def check_execution_evidence(context: dict) -> List[Finding]:
    """Evaluate a collector-supplied complete MR evidence inventory, never image presence."""
    if not isinstance(context, dict) or context.get("inventory_complete") is not True:
        raise ValueError("Execution evidence inventory is incomplete; no coverage verdict is possible")
    sha, branch = context["head_sha"], context["branch"]
    scope, runs = context["impacted_scope"], context["runs"]
    if not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{40}", sha) or not isinstance(branch, str) or not branch.strip():
        raise ValueError("Full current head SHA and source branch are required")
    if not isinstance(scope, list) or not scope or not all(isinstance(x, str) and x.strip() for x in scope):
        raise ValueError("Explicit impacted scenario/helper-branch scope is required")
    if not isinstance(runs, list) or not all(isinstance(run, dict) for run in runs):
        raise ValueError("Runs must be an inspected evidence inventory")
    covered = set()
    for run in runs:
        if (run.get("tested_sha") == sha and run.get("branch") == branch
                and isinstance(run.get("command"), str) and run["command"].strip()
                and run.get("result") == "PASS" and run.get("kind") == "scenario_execution"
                and isinstance(run.get("scope"), list)
                and all(isinstance(x, str) for x in run["scope"])):
            covered.update(run["scope"])
    missing = sorted(set(scope) - covered)
    if not missing:
        return []
    return [Finding(
        "R3", BLOCKER, "R3/R14 execution evidence is not bound to current impacted scope",
        "MR evidence", "Missing current-head command/testedSHA/branch/result binding for: " + ", ".join(missing),
        "Evidence completeness is unproven; this does not demonstrate a failed scenario run",
        "Provide inspected scenario execution evidence binding command, full tested SHA, branch, result and affected scope",
    )]


def check_unescaped_literal_regex(content: str, filepath: str) -> List[Finding]:
    """Bounded literal-to-regex check: a string option also passed to a literal-value action."""
    # shortcut: direct properties at fill/rejectRenewal only; aliases and other sinks need contextual review.
    if not filepath.endswith((".ts", ".tsx", ".js")):
        return []
    code = mask_js_literals(content)
    findings = []
    for match in re.finditer(r"\bnew\s+RegExp\s*\(", code):
        parsed = call_arguments(code, match.end() - 1)
        if not parsed or not parsed[1]:
            continue
        start, end = parsed[1][0]
        expression = code[start:end].strip()
        direct = re.fullmatch(r"([A-Za-z_$]\w*)\.([A-Za-z_$]\w*)\s*(?:\?\?\s*x\s*)?", expression)
        if not direct:
            continue
        owner, field = direct.groups()
        # Require string typing and a second, literal-value use, not an explicit regex API.
        if not re.search(r"\b" + re.escape(field) + r"\??\s*:\s*string\b", code):
            continue
        literal_use = False
        for action in re.finditer(r"\.(?:fill|rejectRenewal)\s*\(", code):
            call = call_arguments(code, action.end() - 1)
            if call and any(re.fullmatch(re.escape(owner + "." + field) + r"\s*(?:\?\?\s*x\s*)?", code[a:b].strip()) for a, b in call[1]):
                literal_use = True
                break
        if not literal_use:
            continue
        line = content[:match.start()].count("\n") + 1
        findings.append(Finding(
            "R17", WARNING, "Literal string value is interpreted as an unescaped regular expression",
            f"{filepath}:{line}", content[start:end].strip(),
            "Regex metacharacters can change the expected literal match or throw SyntaxError, weakening the test oracle",
            "Escape the literal value before constructing RegExp, or use a literal string comparison",
        ))
    return findings


def review_file(filepath: str) -> List[Finding]:
    """Run all checks on a single file"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        return [Finding("ERROR", BLOCKER, f"Cannot read file: {e}", filepath, "", "", "")]
    
    return review_content(content, filepath)


def check_snapshot_assertions(content: str, filepath: str) -> List[Finding]:
    """R19: bounded Playwright locator snapshots used by value assertions."""
    if not filepath.endswith(('.ts', '.tsx', '.js')):
        return []
    code = mask_js_literals(content)
    locator = r'(?:page\s*\.\s*(?:getBy\w+|locator)\s*\([^;\n]+|[A-Za-z_$][\w$]*)'
    aliases = set(re.findall(r'\b(?:const|let)\s+(\w+)\s*=\s*page\.(?:getBy\w+|locator)\(', code))
    pattern = re.compile(r'\b(?:const|let)\s+(\w+)\s*=\s*await\s+(' + locator
                         + r')\.(count|innerText|textContent)\s*\(\s*\)\s*;')
    direct = re.compile(r'\bexpect\s*\(\s*await\s+(' + locator
                        + r')\.(count|innerText|textContent)\s*\(\s*\)')
    findings = []
    matches = [(m, m.group(2), m.group(1)) for m in pattern.finditer(code)]
    matches += [(m, m.group(1), None) for m in direct.finditer(code)]
    for match, receiver, binding in matches:
        receiver = receiver.strip()
        if not receiver.startswith('page') and receiver not in aliases:
            continue
        # The nearest enclosing block prevents borrowing assertions from another test.
        stack = []
        for offset, char in enumerate(code[:match.start()]):
            if char == '{': stack.append(offset)
            elif char == '}' and stack: stack.pop()
        start = stack[-1] + 1 if stack else 0
        depth, end = 1, len(code)
        for offset in range(start, len(code)):
            if code[offset] == '{': depth += 1
            elif code[offset] == '}':
                depth -= 1
                if depth == 0:
                    end = offset
                    break
        after = code[match.end():end]
        if binding and not re.search(r'\bexpect\s*\(\s*' + re.escape(binding) + r'\b', after):
            continue
        before = code[start:match.start()]
        original_before = content[start:match.start()]
        web_assertion = r'await\s+expect\s*\(\s*page\.(?:getBy\w+|locator)\([\s\S]*?\)\s*\.to(?:HaveText|BeVisible|HaveCount)\s*\('
        intentional_completed_process = (
            re.search(r'speed-check-allow', original_before)
            and re.search(r'payment|processing|quota', original_before, re.I)
            and re.search(web_assertion, before)
            and re.search(web_assertion, after))
        if intentional_completed_process:
            continue
        line = content[:match.start()].count('\n') + 1
        findings.append(Finding('R19', SUGGESTION, 'Locator snapshot assertion',
                                f'{filepath}:{line}', content.splitlines()[line - 1].strip(),
                                'Prefer a web-first locator assertion; no race or flakiness is proven.',
                                'Use toHaveCount/toHaveText on the verified locator.'))
    return findings


def review_content(content: str, filepath: str) -> List[Finding]:
    """Run the same local checks on source fetched at the reviewed commit."""
    findings = []
    findings.extend(check_hardcoded_urls(content, filepath))
    findings.extend(check_hardcoded_credentials(content, filepath))
    findings.extend(check_vacuous_assertion(content, filepath))
    findings.extend(check_unescaped_literal_regex(content, filepath))
    findings.extend(check_snapshot_assertions(content, filepath))
    findings.extend(check_locator_uniqueness(content, filepath))
    findings.extend(check_boilerplate_duplication(content, filepath))
    findings.extend(check_execution_tag(content, filepath))
    findings.extend(check_non_english_comments(content, filepath))
    
    # New checks for R4/R9/R11/R15/R22
    findings.extend(check_thread_sleep_java(content, filepath))
    findings.extend(check_missing_step_annotation(content, filepath))
    findings.extend(check_empty_catch_typescript(content, filepath))
    findings.extend(check_first_action_locator(content, filepath))
    findings.extend(check_missing_return_type(content, filepath))
    findings.extend(check_unused_imports_typescript(content, filepath))
    findings.extend(check_ignored_destructured_option(content, filepath))
    findings.extend(check_breaking_export_removal(content, filepath, is_diff=False))
    findings.extend(check_deep_import_paths(content, filepath))
    findings.extend(check_english_content(content, filepath))
    findings.extend(check_type_only_reexport(content, filepath))
    findings.extend(check_tag_path_consistency(content, filepath))
    
    # R23-R26 checks
    findings.extend(check_error_handling(content, filepath))
    findings.extend(check_schema_validation(content, filepath))
    findings.extend(check_test_data_management(content, filepath))
    findings.extend(check_sql_injection(content, filepath))

    # R27-R29 semantic detectors
    findings.extend(check_non_descriptive_test_name(content, filepath))
    findings.extend(check_assertion_without_message(content, filepath))
    findings.extend(check_duplicate_test_steps(content, filepath))
    
    # Speed lane specific checks
    if 'qa-web-automation-peruri' in filepath or '/speed/' in filepath:
        findings.extend(check_speed_path_structure(filepath, content))
    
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
    parser.add_argument("--mr-context", metavar="JSON", help="Inspected complete MR evidence inventory (command/tested SHA/branch/scope)")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--quiet", "-q", action="store_true", help="Only show summary")
    
    args = parser.parse_args()
    
    if not args.self_check and not args.diff_file and not args.mr_context:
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
    
    if args.mr_context:
        try:
            with open(args.mr_context, encoding="utf-8") as evidence_file:
                findings.extend(check_execution_evidence(json.load(evidence_file)))
        except (OSError, ValueError, KeyError, TypeError) as error:
            parser.error(str(error))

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
