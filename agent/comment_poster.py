import os
from github import Github
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

def post_review_comments(issues):
    gh_token = os.getenv("GITHUB_TOKEN")
    repo_name = os.getenv("REPO_NAME")
    pr_number = int(os.getenv("PR_NUMBER"))

    g = Github(gh_token)
    repo = g.get_repo(repo_name)
    pr = repo.get_pull(pr_number)

    if not issues:
        print("No issues found — nothing to post.")
        return

    # Post individual inline comments per issue
    posted = 0
    skipped = 0

    for issue in issues:
        severity = issue.get("severity", "Suggestion")
        emoji = "🔴" if severity == "Critical" else "🟡" if severity == "Warning" else "🟢"

        body = f"""{emoji} **[{severity}] {issue.get('title', 'Issue Found')}**

**File:** `{issue.get('filename', 'unknown')}`
**Line:** {issue.get('line', 'N/A')}

**Description:**
{issue.get('description', 'No description provided.')}

**Suggested Fix:**
{issue.get('fix', 'No fix provided.')}

---
*Posted by AI Code Review Agent*"""

        try:
            pr.create_issue_comment(body=body)
            print(f"✅ Posted: {issue.get('title', 'Issue')}")
            posted += 1

        except Exception as e:
            print(f"❌ Failed to post: {issue.get('title')} — {e}")
            skipped += 1

    # Post summary comment
    post_summary(pr, issues)

    print(f"\nDone — {posted} comments posted, {skipped} skipped")


def post_summary(pr, issues):
    critical = len([i for i in issues if i.get("severity") == "Critical"])
    warnings  = len([i for i in issues if i.get("severity") == "Warning"])
    suggestions = len([i for i in issues if i.get("severity") == "Suggestion"])

    # Health score — simple formula
    score = max(0, 100 - (critical * 30) - (warnings * 10) - (suggestions * 2))

    summary = f"""## 🤖 AI Code Review Summary

| Severity | Count |
|----------|-------|
| 🔴 Critical | {critical} |
| 🟡 Warning | {warnings} |
| 🟢 Suggestion | {suggestions} |
| **Total** | **{len(issues)}** |

**Health Score: {score}/100**

{"⛔ Critical issues found — please fix before merging." if critical > 0 else "✅ No critical issues found."}

---
*Powered by AI Code Review Agent + Gemini*"""

    try:
        pr.create_issue_comment(body=summary)
        print("✅ Posted summary comment")
    except Exception as e:
        print(f"❌ Failed to post summary — {e}")


if __name__ == "__main__":
    # Test with fake issue
    test_issues = [{
        "filename": "README.md",
        "title": "Incomplete README Content",
        "severity": "Suggestion",
        "line": "1",
        "description": "The README contains only 'test pr' which is not descriptive.",
        "fix": "Add project description, setup instructions, and usage examples."
    }]

    post_review_comments(test_issues)