#!/usr/bin/env python3
"""
Check for internal content in rules files.
Ensures no sensitive information leaks to public repository.

Code-block skip behavior:
- Lines between ``` fences are treated as code blocks and skipped entirely.
- This prevents false positives from example code, placeholder URLs,
  and technical documentation that intentionally references internal
  systems for educational purposes.
- Only content outside code blocks (prose, documentation text) is scanned.
"""

import os
import re
import sys
from pathlib import Path

# Patterns that indicate internal content
INTERNAL_PATTERNS = [
    # Credentials and secrets
    r'(?i)(password|passwd|pwd)\s*[:=]\s*["\'][^"\']+["\']',
    r'(?i)(api[_-]?key|apikey)\s*[:=]\s*["\'][^"\']+["\']',
    r'(?i)(secret|token)\s*[:=]\s*["\'][^"\']+["\']',

    # Internal URLs — detect company-domain URLs in prose/documentation
    # (not example.com, localhost, or placeholder patterns)
    r'(?i)(https?://)(?!example\.com|localhost|127\.0\.0\.1|\{[A-Z_]+\})[a-z0-9.-]+\.(inadigital|peruri|inagov)\.(com|co\.id|id)',

    # Internal email addresses (not example.com or placeholder patterns)
    r'(?i)[a-z0-9._%+-]+@(inadigital|peruri|inagov)\.(com|co\.id|id)',

    # Internal IP addresses (not private ranges or placeholders)
    r'\b(10\.\d{1,3}\.\d{1,3}\.\d{1,3}|172\.(1[6-9]|2[0-9]|3[0-1])\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3})\b',

    # Internal product names (specific to company)
    r'(?i)\b(inagov|inaku|inapas|sbu|peruri-id|meterai|e-meterai|sibangkom|digitrust|telkomsign|scm|metel|cmp)\b',

    # Internal system names
    r'(?i)\b(qatm|qa[-_]?platform|jira|jenkins|gitlab)\b(?!.*\{.*\})',

    # Specific internal account patterns (not generic placeholders)
    r'ACCOUNT_(DEV|STAGING|PROD)_[A-Z_]+',

    # Internal file paths
    r'(?i)(/Users/[a-z]+/|C:\\Users\\[a-z]+\\|/home/[a-z]+/)',

    # Internal database names
    r'(?i)(database|db|schema)\s*[:=]\s*["\'][^"\']+(inadigital|peruri|inagov)[^"\']*["\']',
]

# Allowed patterns (exceptions)
ALLOWED_PATTERNS = [
    r'\{[A-Z_]+\}',  # Placeholder variables
    r'example\.com',
    r'localhost',
    r'127\.0\.0\.1',
    r'\[EMAIL_REDACTED\]',  # Redacted emails
    r'\[PASSWORD_REDACTED\]',  # Redacted passwords
    r'\[PASSWORD_QUOTED_REDACTED\]',  # Redacted quoted passwords
    r'\[API_KEY_REDACTED\]',  # Redacted API keys
]


def is_internal_content(line: str, file_path: str) -> list[str]:
    """Check if a line contains internal content."""
    violations = []

    # Skip comments and documentation
    if line.strip().startswith('#') or line.strip().startswith('//'):
        return violations

    # Skip allowed patterns
    for pattern in ALLOWED_PATTERNS:
        if re.search(pattern, line):
            return violations

    # Check for internal patterns
    for pattern in INTERNAL_PATTERNS:
        matches = re.finditer(pattern, line)
        for match in matches:
            violations.append(f"Found internal content: {match.group()}")

    return violations


def check_file(file_path: Path) -> list[tuple[int, str, str]]:
    """
    Check a single file for internal content.

    Code-block skip behavior:
    Lines between ``` fences are treated as code blocks. The script
    tracks code-block state and skips all lines inside code blocks.
    This prevents false positives from example code, configuration
    snippets, or placeholder URLs that intentionally reference
    internal systems for educational/demonstration purposes.
    """
    violations = []
    in_code_block = False

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                # Track code blocks
                if line.strip().startswith('```'):
                    in_code_block = not in_code_block
                    continue

                # Skip content inside code blocks
                if in_code_block:
                    continue

                line_violations = is_internal_content(line, str(file_path))
                for violation in line_violations:
                    violations.append((line_num, violation, line.strip()))
    except Exception as e:
        print(f"Error reading {file_path}: {e}", file=sys.stderr)

    return violations


def get_changed_files():
    """Get list of changed files in PR context (GitHub Actions)."""
    import subprocess

    # GitHub Actions provides these environment variables for PRs
    if os.environ.get('GITHUB_EVENT_NAME') == 'pull_request':
        base_sha = os.environ.get('GITHUB_BASE_SHA', 'main')
        try:
            result = subprocess.run(
                ['git', 'diff', '--name-only', f'{base_sha}...HEAD', '--', 'rules/'],
                capture_output=True,
                text=True,
                check=True
            )
            return [f for f in result.stdout.strip().split('\n') if f.endswith('.md')]
        except subprocess.CalledProcessError:
            return None
    return None


def main():
    """Main entry point."""
    rules_dir = Path(__file__).parent.parent / 'rules'

    if not rules_dir.exists():
        print(f"Rules directory not found: {rules_dir}", file=sys.stderr)
        sys.exit(1)

    # Check if we're in PR context and should only check changed files
    changed_files = get_changed_files()

    if changed_files is not None:
        # PR context: only check changed files
        files_to_check = [Path(f) for f in changed_files if Path(f).exists()]
        if not files_to_check:
            print("\u2705 Internal content check PASSED")
            print("No rules files changed in this PR.")
            sys.exit(0)
    else:
        # Local context or no PR: check all files
        files_to_check = list(rules_dir.rglob('*.md'))

    all_violations = {}

    # Check markdown files
    for md_file in files_to_check:
        violations = check_file(md_file)
        if violations:
            all_violations[str(md_file)] = violations

    # Report results
    if all_violations:
        print("\u274c Internal content check FAILED\n")
        for file_path, violations in all_violations.items():
            print(f"File: {file_path}")
            for line_num, violation, line_content in violations:
                print(f"  Line {line_num}: {violation}")
                print(f"    {line_content}")
            print()
        sys.exit(1)
    else:
        print("\u2705 Internal content check PASSED")
        print("No sensitive information found in rules files.")
        sys.exit(0)


if __name__ == '__main__':
    main()
