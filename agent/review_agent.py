import sys
import os
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from github_integration.pr_fetcher import fetch_pr_diff
from agent.diff_parser import parse_diff
from agent.bug_detector import detect_bugs
from agent.comment_poster import post_review_comments  # ← add this

def run_review():
    print("=" * 50)
    print("AI Code Review Agent Starting...")
    print("=" * 50)

    # Step 1 - Fetch PR diff
    print("\n[1/3] Fetching PR diff from GitHub...")
    changed_files = fetch_pr_diff()
    print(f"✅ Fetched {len(changed_files)} changed files")

    # Step 2 - Parse diff
    print("\n[2/3] Parsing diff...")
    parsed_chunks = parse_diff(changed_files)
    print(f"✅ Parsed {len(parsed_chunks)} files")

    # Step 3 - Detect bugs
    print("\n[3/3] Analyzing with Gemini...")
    issues = detect_bugs(parsed_chunks)

    # Step 4 - Post comments        # ← add this
    print("\n[4/4] Posting comments to GitHub...")
    post_review_comments(issues)

    # Print results
    print("\n" + "=" * 50)
    print(f"REVIEW COMPLETE — {len(issues)} issues found")
    print("=" * 50)

    for issue in issues:
        severity = issue.get("severity", "Unknown")
        emoji = "🔴" if severity == "Critical" else "🟡" if severity == "Warning" else "🟢"
        print(f"\n{emoji} [{severity}] {issue.get('title', 'No title')}")
        print(f"   File: {issue['filename']}, Line: {issue.get('line', '?')}")
        print(f"   {issue.get('description', '')}")
        print(f"   Fix: {issue.get('fix', '')}")

    return issues

if __name__ == "__main__":
    run_review()