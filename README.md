# coder-ji
# 🤖 Autonomous Code Review Agent

An AI-powered code review agent that automatically analyzes GitHub Pull Requests, detects bugs and security vulnerabilities using Google Gemini, and posts structured review comments — triggered automatically via GitHub Actions on every PR.

## 🚀 What It Does

- Fetches PR diffs directly from GitHub API
- Parses changed files and extracts added lines with exact line numbers
- Sends code to Gemini AI for deep analysis — bugs, security issues, bad practices
- Posts inline review comments with severity ratings directly on the PR
- Posts a summary comment with an overall health score
- Triggers automatically on every PR open or update via GitHub Actions

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| AI Model | Google Gemini 2.5 Flash |
| GitHub Integration | PyGithub |
| Automation | GitHub Actions |
| Language | Python 3.11 |
| Config | python-dotenv |
 
## 📁 Project Structure

    coder-ji/
    ├── agent/
    │   ├── review_agent.py      # Main pipeline entry point
    │   ├── diff_parser.py       # Parses raw PR diffs into structured chunks
    │   ├── bug_detector.py      # Gemini AI analysis and issue detection
    │   └── comment_poster.py    # Posts review comments to GitHub
    ├── github_integration/
    │   └── pr_fetcher.py        # Fetches PR metadata and diffs
    ├── .github/
    │   └── workflows/
    │       └── ai-review.yml    # GitHub Actions workflow
    └── requirements.txt



## ⚙️ Setup

### 1. Clone the repo
```bash
git clone https://github.com/palakmishra01/coder-ji.git
cd coder-ji
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/Scripts/activate  # Windows
source venv/bin/activate       # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
Create a `.env` file in the root:
GITHUB_TOKEN=your_github_token
GEMINI_API_KEY=your_gemini_api_key
REPO_NAME=your-username/your-repo
PR_NUMBER=1

### 5. Run manually
```bash
python agent/review_agent.py
```

## 🤖 Automatic Trigger via GitHub Actions

Add these two secrets to your repo:
Settings → Secrets and variables → Actions → New repository secret
GEMINI_API_KEY = your_gemini_api_key

`GITHUB_TOKEN` is provided automatically by GitHub.

After adding secrets, every PR you open will be reviewed automatically within 30-60 seconds.

## 📊 Sample Output
==================================================
AI Code Review Agent Starting...
[1/3] Fetching PR diff from GitHub... ✅
[2/3] Parsing diff... ✅
[3/3] Analyzing with Gemini... ✅
[4/4] Posting comments to GitHub... ✅
REVIEW COMPLETE — 2 issues found
🔴 [Critical] SQL Injection Vulnerability
File: app.py, Line: 2
User input directly interpolated into SQL query
🟡 [Warning] Missing Import
File: app.py, Line: 6
os module used but not imported

## 🔮 Planned Extensions

- RAG pipeline for codebase-aware reviews
- FastAPI backend with webhook support
- React dashboard for analytics
- Docker sandbox for fix verification

## 👩‍💻 Author

Made by Palakmishra01 — B.Tech Electrical Engineering, IIT Jodhpur
