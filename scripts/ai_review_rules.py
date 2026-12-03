#!/usr/bin/env python3
"""
Fetch and parse QA rules from qa-agent-skills repository.
This script downloads rules from GitHub and makes them available to AI review.
"""

import os
import re
import yaml
import requests
from typing import Dict, List, Optional
from pathlib import Path

QA_RULES_REPO = "Samuelpangestu/qa-agent-skills"
QA_RULES_REF = os.getenv("QA_RULES_REF", "v0.3.0")
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

# Rule domains and their severities
RULE_DOMAINS = {
    "security-privacy": "BLOCKER",
    "frontend-stack": "WARNING",
    "product-rules": "WARNING",
    "review-checklist": "INFO",
}

def fetch_rules_from_github() -> List[Dict]:
    """Fetch all rules from qa-agent-skills repository."""
    if not GITHUB_TOKEN:
        print("Warning: GITHUB_TOKEN not set, cannot fetch QA rules")
        return []

    rules = []
    
    for domain, default_severity in RULE_DOMAINS.items():
        try:
            # Fetch directory listing
            url = f"https://api.github.com/repos/{QA_RULES_REPO}/contents/rules/{domain}?ref={QA_RULES_REF}"
            headers = {
                "Authorization": f"Bearer {GITHUB_TOKEN}",
                "Accept": "application/vnd.github.v3+json"
            }
            
            response = requests.get(url, headers=headers, timeout=10)
            if response.status_code != 200:
                print(f"Warning: Could not fetch {domain} rules: {response.status_code}")
                continue
            
            files = response.json()
            
            # Fetch each rule file
            for file_info in files:
                if file_info["name"].endswith(".md"):
                    rule = fetch_single_rule(domain, file_info["name"], file_info["download_url"])
                    if rule:
                        rules.append(rule)
        
        except Exception as e:
            print(f"Warning: Error fetching {domain} rules: {e}")
            continue
    
    return rules

def fetch_single_rule(domain: str, filename: str, download_url: str) -> Optional[Dict]:
    """Fetch and parse a single rule file."""
    try:
        headers = {
            "Authorization": f"Bearer {GITHUB_TOKEN}",
            "Accept": "application/vnd.github.raw"
        }
        
        response = requests.get(download_url, headers=headers, timeout=10)
        if response.status_code != 200:
            return None
        
        content = response.text
        
        # Parse YAML frontmatter
        frontmatter_match = re.match(r"^---\n(.*?)\n---\n(.*)$", content, re.DOTALL)
        if not frontmatter_match:
            return None
        
        frontmatter_text = frontmatter_match.group(1)
        body = frontmatter_match.group(2)
        
        try:
            frontmatter = yaml.safe_load(frontmatter_text)
        except yaml.YAMLError as e:
            print(f"Warning: Could not parse frontmatter in {filename}: {e}")
            return None
        
        return {
            "id": frontmatter.get("id"),
            "title": frontmatter.get("title"),
            "category": frontmatter.get("category"),
            "severity": frontmatter.get("severity", RULE_DOMAINS.get(domain, "INFO")),
            "domains": frontmatter.get("domains", []),
            "public": frontmatter.get("public", True),
            "last_updated": frontmatter.get("last_updated"),
            "source": frontmatter.get("source"),
            "description": body.strip(),
            "filename": filename,
            "domain": domain,
        }
    
    except Exception as e:
        print(f"Warning: Error parsing {filename}: {e}")
        return None

def get_rules_by_domain(domain: str) -> List[Dict]:
    """Get all rules for a specific domain."""
    rules = fetch_rules_from_github()
    return [r for r in rules if r.get("domain") == domain]

def get_rules_by_severity(severity: str) -> List[Dict]:
    """Get all rules with a specific severity."""
    rules = fetch_rules_from_github()
    return [r for r in rules if r.get("severity") == severity]

def format_rules_for_prompt(rules: List[Dict]) -> str:
    """Format rules for inclusion in AI review prompt."""
    if not rules:
        return ""
    
    sections = []
    
    # Group by severity
    blockers = [r for r in rules if r.get("severity") == "BLOCKER"]
    warnings = [r for r in rules if r.get("severity") == "WARNING"]
    infos = [r for r in rules if r.get("severity") == "INFO"]
    
    if blockers:
        sections.append("## 🔴 BLOCKER Rules (Must Fix)")
        for rule in blockers:
            sections.append(f"### {rule['id']}: {rule['title']}")
            sections.append(f"**Category:** {rule.get('category', 'N/A')}")
            sections.append(f"**Domains:** {', '.join(rule.get('domains', []))}")
            sections.append(f"\n{rule['description']}\n")
    
    if warnings:
        sections.append("## 🟡 WARNING Rules (Should Fix)")
        for rule in warnings:
            sections.append(f"### {rule['id']}: {rule['title']}")
            sections.append(f"**Category:** {rule.get('category', 'N/A')}")
            sections.append(f"**Domains:** {', '.join(rule.get('domains', []))}")
            sections.append(f"\n{rule['description']}\n")
    
    if infos:
        sections.append("## 🔵 INFO Rules (Suggestions)")
        for rule in infos:
            sections.append(f"### {rule['id']}: {rule['title']}")
            sections.append(f"**Category:** {rule.get('category', 'N/A')}")
            sections.append(f"**Domains:** {', '.join(rule.get('domains', []))}")
            sections.append(f"\n{rule['description']}\n")
    
    return "\n".join(sections)

def get_applicable_rules(file_paths: List[str]) -> List[Dict]:
    """Get rules applicable to the given file paths."""
    all_rules = fetch_rules_from_github()
    applicable = []
    
    for rule in all_rules:
        domains = rule.get("domains", [])
        category = rule.get("category", "")
        
        # Check if any file path matches the rule's domains or category
        for path in file_paths:
            path_lower = path.lower()
            
            # Domain matching
            if "web" in domains and any(x in path_lower for x in [".ts", ".tsx", ".js", ".jsx", "playwright"]):
                applicable.append(rule)
                break
            if "api" in domains and any(x in path_lower for x in [".java", "api", "rest", "endpoint"]):
                applicable.append(rule)
                break
            if "mobile" in domains and any(x in path_lower for x in [".kt", ".swift", "appium", "mobile"]):
                applicable.append(rule)
                break
            
            # Category matching
            if category and category.lower() in path_lower:
                applicable.append(rule)
                break
    
    # Remove duplicates
    seen = set()
    unique = []
    for rule in applicable:
        rule_id = rule.get("id")
        if rule_id and rule_id not in seen:
            seen.add(rule_id)
            unique.append(rule)
    
    return unique

if __name__ == "__main__":
    # Test: fetch and print all rules
    rules = fetch_rules_from_github()
    print(f"Fetched {len(rules)} rules from qa-agent-skills@{QA_RULES_REF}")
    
    for rule in rules:
        print(f"  {rule['id']}: {rule['title']} ({rule['severity']})")
