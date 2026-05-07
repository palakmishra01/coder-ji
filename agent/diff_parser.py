import re

def parse_diff(changed_files):
    """
    Takes raw changed_files from pr_fetcher
    Returns structured list of chunks ready for Gemini
    """
    parsed_chunks = []

    for file in changed_files:
        filename = file["filename"]
        patch = file["patch"]
        status = file["status"]

        # Skip deleted files — nothing to review
        if status == "deleted":
            continue

        # Skip binary files — they have no patch
        if patch is None:
            continue

        # Extract only the added lines with their line numbers
        added_lines = []
        current_line = 0

        for line in patch.split("\n"):
            # @@ -old_start,old_count +new_start,new_count @@
            # This tells us which line number we're at
            if line.startswith("@@"):
                match = re.search(r"\+(\d+)", line)
                if match:
                    current_line = int(match.group(1))

            elif line.startswith("+") and not line.startswith("+++"):
                # This is an added line
                added_lines.append({
                    "line_number": current_line,
                    "content": line[1:]  # remove the + prefix
                })
                current_line += 1

            elif not line.startswith("-"):
                # Unchanged line — still increment counter
                current_line += 1

        parsed_chunks.append({
            "filename": filename,
            "status": status,
            "patch": patch,           # full diff for context
            "added_lines": added_lines  # structured added lines
        })

    return parsed_chunks


if __name__ == "__main__":
    # Test with fake data
    test_files = [{
        "filename": "test.py",
        "status": "modified",
        "patch": """@@ -1,3 +1,6 @@
 def get_user(id):
+    query = f"SELECT * FROM users WHERE id={id}"
+    return db.execute(query)
+
+def delete_user(id):
+    os.system(f"rm -rf {id}")
 """,
        "additions": 5,
        "deletions": 0
    }]

    chunks = parse_diff(test_files)
    for chunk in chunks:
        print(f"File: {chunk['filename']}")
        print(f"Added lines:")
        for line in chunk["added_lines"]:
            print(f"  Line {line['line_number']}: {line['content']}")