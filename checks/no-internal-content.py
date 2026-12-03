#!/usr/bin/env python3
"""
Check for internal content in rules files.
Ensures no sensitive information leaks to public repository.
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
    
    # Internal URLs (not example.com, localhost, or placeholder patterns)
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
    r'[EMAIL_REDACTED]',  # Redacted emails
    r'[PASSWORD_REDACTED]',  # Redacted passwords
    r'[API_KEY_REDACTED]',  # Redacted API keys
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

def check_file(file_path: Path) -> list[tuple[int, str]]:
    """Check a single file for internal content."""
    violations = []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                line_violations = is_internal_content(line, str(file_path))
                for violation in line_violations:
                    violations.append((line_num, violation, line.strip()))
    except Exception as e:
        print(f"Error reading {file_path}: {e}", file=sys.stderr)
    
    return violations

def main():
    """Main entry point."""
    rules_dir = Path(__file__).parent.parent / 'rules'
    
    if not rules_dir.exists():
        print(f"Rules directory not found: {rules_dir}", file=sys.stderr)
        sys.exit(1)
    
    all_violations = {}
    
    # Check all markdown files in rules/
    for md_file in rules_dir.rglob('*.md'):
        violations = check_file(md_file)
        if violations:
            all_violations[str(md_file)] = violations
    
    # Report results
    if all_violations:
        print("❌ Internal content check FAILED\n")
        for file_path, violations in all_violations.items():
            print(f"File: {file_path}")
            for line_num, violation, line_content in violations:
                print(f"  Line {line_num}: {violation}")
                print(f"    {line_content}")
            print()
        sys.exit(1)
    else:
        print("✅ Internal content check PASSED")
        print("No sensitive information found in rules files.")
        sys.exit(0)

if __name__ == '__main__':
    main()
