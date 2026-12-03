#!/usr/bin/env python3
"""
KPI Dashboard Data Collector

Collects AI review metrics from GitHub and GitLab repositories.
Data is saved to JSON files for dashboard generation.
"""

import json
import os
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

import requests


class DataCollector:
    def __init__(self, github_token=None, gitlab_token=None):
        self.github_token = github_token or os.getenv("GITHUB_TOKEN")
        self.gitlab_token = gitlab_token or os.getenv("GITLAB_TOKEN")
        self.github_api = "https://api.github.com"
        self.gitlab_api = "https://git.inadigital.co.id/api/v4"
        
        # Repositories to monitor
        self.github_repos = [
            "peruri-qa/api-test-core",
            "peruri-qa/web-test-core",
        ]
        self.gitlab_repos = [
            "qa/api-test-automation",
            "qa/web-test-automation",
        ]
        
        self.data_dir = Path(__file__).parent / "data"
        self.data_dir.mkdir(exist_ok=True)

    def collect_github_mr(self, repo, mr_number):
        """Collect metrics from a GitHub MR"""
        headers = {"Authorization": f"token {self.github_token}"}
        
        # Get MR details
        mr_url = f"{self.github_api}/repos/{repo}/pulls/{mr_number}"
        mr_response = requests.get(mr_url, headers=headers)
        if mr_response.status_code != 200:
            print(f"  Warning: Could not fetch MR #{mr_number} from {repo}")
            return None
        
        mr_data = mr_response.json()
        
        # Get comments to find AI review
        comments_url = f"{self.github_api}/repos/{repo}/issues/{mr_number}/comments"
        comments_response = requests.get(comments_url, headers=headers)
        comments = comments_response.json() if comments_response.status_code == 200 else []
        
        # Parse AI review comment
        ai_review = None
        for comment in comments:
            if "AI Review Summary" in comment.get("body", ""):
                ai_review = comment
                break
        
        if not ai_review:
            return None
        
        # Parse findings from AI review
        body = ai_review["body"]
        
        # Extract counts
        blocker_match = re.search(r"🔴\s*BLOCKER.*?(\d+)", body)
        warning_match = re.search(r"🟡\s*WARNING.*?(\d+)", body)
        suggestion_match = re.search(r"🟢\s*SUGGESTION.*?(\d+)", body)
        
        blockers = int(blocker_match.group(1)) if blocker_match else 0
        warnings = int(warning_match.group(1)) if warning_match else 0
        suggestions = int(suggestion_match.group(1)) if suggestion_match else 0
        
        # Extract time to resolve (from MR creation to last commit)
        created_at = datetime.fromisoformat(mr_data["created_at"].replace("Z", "+00:00"))
        merged_at = datetime.fromisoformat(mr_data["merged_at"].replace("Z", "+00:00")) if mr_data.get("merged_at") else None
        
        if merged_at:
            time_to_resolve = (merged_at - created_at).total_seconds() / 3600  # hours
        else:
            time_to_resolve = None
        
        # Extract rule violations
        rules_violated = re.findall(r"QA-[A-Z]+-\d+", body)
        
        return {
            "mr_number": mr_number,
            "repo": repo,
            "platform": "github",
            "created_at": mr_data["created_at"],
            "merged_at": mr_data.get("merged_at"),
            "author": mr_data["user"]["login"],
            "blockers": blockers,
            "warnings": warnings,
            "suggestions": suggestions,
            "total_findings": blockers + warnings + suggestions,
            "time_to_resolve_hours": time_to_resolve,
            "rules_violated": list(set(rules_violated)),
            "mr_url": mr_data["html_url"],
        }

    def collect_gitlab_mr(self, project_path, mr_iid):
        """Collect metrics from a GitLab MR"""
        headers = {"PRIVATE-TOKEN": self.gitlab_token}
        
        # URL encode project path
        project_id = project_path.replace("/", "%2F")
        
        # Get MR details
        mr_url = f"{self.gitlab_api}/projects/{project_id}/merge_requests/{mr_iid}"
        mr_response = requests.get(mr_url, headers=headers)
        if mr_response.status_code != 200:
            print(f"  Warning: Could not fetch MR !{mr_iid} from {project_path}")
            return None
        
        mr_data = mr_response.json()
        
        # Get notes to find AI review
        notes_url = f"{self.gitlab_api}/projects/{project_id}/merge_requests/{mr_iid}/notes"
        notes_response = requests.get(notes_url, headers=headers)
        notes = notes_response.json() if notes_response.status_code == 200 else []
        
        # Parse AI review note
        ai_review = None
        for note in notes:
            if "AI Review Summary" in note.get("body", ""):
                ai_review = note
                break
        
        if not ai_review:
            return None
        
        # Parse findings from AI review
        body = ai_review["body"]
        
        # Extract counts
        blocker_match = re.search(r"🔴\s*BLOCKER.*?(\d+)", body)
        warning_match = re.search(r"🟡\s*WARNING.*?(\d+)", body)
        suggestion_match = re.search(r"🟢\s*SUGGESTION.*?(\d+)", body)
        
        blockers = int(blocker_match.group(1)) if blocker_match else 0
        warnings = int(warning_match.group(1)) if warning_match else 0
        suggestions = int(suggestion_match.group(1)) if suggestion_match else 0
        
        # Extract time to resolve
        created_at = datetime.fromisoformat(mr_data["created_at"].replace("Z", "+00:00"))
        merged_at = datetime.fromisoformat(mr_data["merged_at"].replace("Z", "+00:00")) if mr_data.get("merged_at") else None
        
        if merged_at:
            time_to_resolve = (merged_at - created_at).total_seconds() / 3600
        else:
            time_to_resolve = None
        
        # Extract rule violations
        rules_violated = re.findall(r"QA-[A-Z]+-\d+", body)
        
        return {
            "mr_number": mr_iid,
            "repo": project_path,
            "platform": "gitlab",
            "created_at": mr_data["created_at"],
            "merged_at": mr_data.get("merged_at"),
            "author": mr_data["author"]["username"],
            "blockers": blockers,
            "warnings": warnings,
            "suggestions": suggestions,
            "total_findings": blockers + warnings + suggestions,
            "time_to_resolve_hours": time_to_resolve,
            "rules_violated": list(set(rules_violated)),
            "mr_url": mr_data["web_url"],
        }

    def get_recent_mrs_github(self, repo, days=30):
        """Get recent merged MRs from GitHub"""
        headers = {"Authorization": f"token {self.github_token}"}
        
        since = (datetime.now() - timedelta(days=days)).isoformat()
        
        url = f"{self.github_api}/repos/{repo}/pulls"
        params = {
            "state": "closed",
            "sort": "updated",
            "direction": "desc",
            "per_page": 100,
        }
        
        response = requests.get(url, headers=headers, params=params)
        if response.status_code != 200:
            return []
        
        mrs = response.json()
        
        # Filter merged MRs in date range
        merged_mrs = []
        for mr in mrs:
            if mr.get("merged_at"):
                merged_at = datetime.fromisoformat(mr["merged_at"].replace("Z", "+00:00"))
                if merged_at >= datetime.fromisoformat(since.replace("Z", "+00:00")):
                    merged_mrs.append(mr["number"])
        
        return merged_mrs

    def get_recent_mrs_gitlab(self, project_path, days=30):
        """Get recent merged MRs from GitLab"""
        headers = {"PRIVATE-TOKEN": self.gitlab_token}
        
        project_id = project_path.replace("/", "%2F")
        since = (datetime.now() - timedelta(days=days)).isoformat()
        
        url = f"{self.gitlab_api}/projects/{project_id}/merge_requests"
        params = {
            "state": "merged",
            "updated_after": since,
            "per_page": 100,
        }
        
        response = requests.get(url, headers=headers, params=params)
        if response.status_code != 200:
            return []
        
        mrs = response.json()
        return [mr["iid"] for mr in mrs]

    def collect_all(self, days=30):
        """Collect data from all repositories"""
        print(f"Collecting data from last {days} days...")
        
        all_data = []
        
        # Collect from GitHub
        print("\nGitHub repositories:")
        for repo in self.github_repos:
            print(f"  Fetching {repo}...")
            mr_numbers = self.get_recent_mrs_github(repo, days)
            print(f"    Found {len(mr_numbers)} merged MRs")
            
            for mr_number in mr_numbers:
                data = self.collect_github_mr(repo, mr_number)
                if data:
                    all_data.append(data)
                    print(f"    ✓ MR #{mr_number}: {data['total_findings']} findings")
        
        # Collect from GitLab
        print("\nGitLab repositories:")
        for repo in self.gitlab_repos:
            print(f"  Fetching {repo}...")
            mr_iids = self.get_recent_mrs_gitlab(repo, days)
            print(f"    Found {len(mr_iids)} merged MRs")
            
            for mr_iid in mr_iids:
                data = self.collect_gitlab_mr(repo, mr_iid)
                if data:
                    all_data.append(data)
                    print(f"    ✓ MR !{mr_iid}: {data['total_findings']} findings")
        
        # Save to JSON
        output_file = self.data_dir / "mr_data.json"
        with open(output_file, "w") as f:
            json.dump(all_data, f, indent=2)
        
        print(f"\n✓ Data saved to {output_file}")
        print(f"  Total MRs collected: {len(all_data)}")
        
        return all_data


if __name__ == "__main__":
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    
    collector = DataCollector()
    collector.collect_all(days)
