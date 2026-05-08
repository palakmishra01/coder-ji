import os
from google import genai
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def detect_bugs(parsed_chunks):
    all_issues = []

    for chunk in parsed_chunks:
        print(f"\nAnalyzing: {chunk['filename']}...")

        prompt = f"""
You are a senior code reviewer. Analyze this code diff and find issues.

File: {chunk['filename']}

Full diff:
{chunk['patch']}

Find any of these:
- Bugs and logic errors
- Security vulnerabilities (SQL injection, command injection, etc.)
- Bad practices
- Potential crashes or edge cases

For EACH issue found, respond in EXACTLY this format:
ISSUE: <short title>
SEVERITY: <Critical / Warning / Suggestion>
LINE: <line number where issue is>
DESCRIPTION: <what the problem is, 1-2 sentences>
FIX: <the corrected code snippet>
---

If no issues found, just write: NO ISSUES FOUND
"""
 
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        raw = response.text

        issues = parse_gemini_response(raw, chunk["filename"])
        all_issues.extend(issues)

    return all_issues


def parse_gemini_response(raw_text, filename):
    issues = []

    if "NO ISSUES FOUND" in raw_text:
        return issues

    blocks = raw_text.strip().split("---")

    for block in blocks:
        block = block.strip()
        if not block:
            continue

        issue = {"filename": filename}
        current_field = None
        current_value = []

        for line in block.split("\n"):
            if line.startswith("ISSUE:"):
                issue["title"] = line.replace("ISSUE:", "").strip()
                current_field = None
            elif line.startswith("SEVERITY:"):
                issue["severity"] = line.replace("SEVERITY:", "").strip()
                current_field = None
            elif line.startswith("LINE:"):
                issue["line"] = line.replace("LINE:", "").strip()
                current_field = None
            elif line.startswith("DESCRIPTION:"):
                current_value = [line.replace("DESCRIPTION:", "").strip()]
                current_field = "description"
            elif line.startswith("FIX:"):
                # Save previous field if any
                if current_field:
                    issue[current_field] = " ".join(current_value).strip()
                current_value = [line.replace("FIX:", "").strip()]
                current_field = "fix"
            else:
                # Continuation of current field
                if current_field and line.strip():
                    current_value.append(line.strip())

        # Save last field
        if current_field:
            issue[current_field] = " ".join(current_value).strip()

        if "title" in issue and "description" in issue:
            issues.append(issue)

    return issues


if __name__ == "__main__":
    test_chunks = [{
        "filename": "app.py",
        "patch": """@@ -1,3 +1,6 @@
+def get_user(id):
+    query = f"SELECT * FROM users WHERE id={id}"
+    return db.execute(query)
+
+def delete_user(id):
+    os.system(f"rm -rf {id}")
""",
        "added_lines": []
    }]

    issues = detect_bugs(test_chunks)

    print(f"\nFound {len(issues)} issues:\n")
    for issue in issues:
        print(f"[{issue.get('severity', 'Unknown')}] {issue.get('title', 'No title')}")
        print(f"  File: {issue['filename']}, Line: {issue.get('line', '?')}")
        print(f"  {issue.get('description', '')}")
        print(f"  Fix: {issue.get('fix', '')}")
        print()