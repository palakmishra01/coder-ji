import os
from github import Github
from dotenv import load_dotenv

load_dotenv("E:/coder-ji/.env")  # absolute path directly

print("PR_NUMBER =", os.getenv("PR_NUMBER"))
print("REPO_NAME =", os.getenv("REPO_NAME"))

def fetch_pr_diff():
    # Connect to GitHub
    gh_token = os.getenv("GITHUB_TOKEN")
    repo_name = os.getenv("REPO_NAME")
    pr_number = int(os.getenv("PR_NUMBER"))

    g = Github(gh_token)
    repo = g.get_repo(repo_name)
    pr = repo.get_pull(pr_number)

    print(f"PR Title: {pr.title}")
    print(f"PR Author: {pr.user.login}")
    print(f"Files changed: {pr.changed_files}")
    print("─" * 50)

    # Get all changed files
    changed_files = []

    for file in pr.get_files():
        print(f"\nFile: {file.filename}")
        print(f"Status: {file.status}")       # added / modified / deleted
        print(f"Additions: {file.additions}")
        print(f"Deletions: {file.deletions}")
        print(f"\nDiff:\n{file.patch}")       # actual line-by-line diff
        print("─" * 50)

        changed_files.append({
            "filename": file.filename,
            "status": file.status,
            "patch": file.patch,         # the diff text
            "additions": file.additions,
            "deletions": file.deletions
        })

    return changed_files


if __name__ == "__main__":
    files = fetch_pr_diff()
    print(f"\nTotal files fetched: {len(files)}")