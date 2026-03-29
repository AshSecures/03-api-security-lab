🔐 API Security Lab — Build, Exploit, and Harden

This project demonstrates how common API vulnerabilities arise in real-world applications and how to fix them through practical implementation.

Instead of only studying theory, this lab follows a hands-on approach:

Build → Exploit → Understand → Harden

📌 Overview

A deliberately vulnerable Flask API was built to simulate common security issues, then progressively hardened to follow secure design principles.

🔍 Vulnerabilities Covered
SSRF (Server-Side Request Forgery)
IDOR (Insecure Direct Object Reference)
Broken Authorization

🧱 Project Structure
03-api-security-lab/
│
├── vulnerable/
│   └── app.py
│
├── hardened/
│   └── app.py
│
├── diagrams/
│   └── ssrf-flow.png
│
└── README.md

⚠️ Vulnerable Endpoints

1. /fetch — SSRF
url = request.args.get("url")
response = requests.get(url)
❌ Issue

User-controlled URL is fetched directly by the server.

💥 Exploit
http://127.0.0.1:5000/fetch?url=http://127.0.0.1:5000/user/1
🚨 Impact
Internal service access
Cloud metadata exposure
Credential leakage

2. /user/<id> — IDOR
return users.get(id)
❌ Issue

No authorization check.

💥 Exploit
/user/1
/user/2
🚨 Impact
Unauthorized data access
Privacy violations

3. /admin — Broken Authorization
role = request.headers.get("Role")
if role == "admin":

❌ Issue
Trusts client-controlled headers.

💥 Exploit
curl -H "Role: admin" http://127.0.0.1:5000/admin

🚨 Impact
Privilege escalation
Admin access bypass

🛡️ Hardened Implementation

✅ SSRF Protection
URL parsing and validation
Blocking private/internal IP ranges
Preventing localhost access

✅ Authorization Fix
Replace client headers with server-side validation
Use secure tokens

✅ IDOR Fix
Enforce user identity checks
Restrict access to owned resources only

🧠 Key Learnings
Never trust user input
Always validate access at the server
Internal services must never be exposed
Security failures often come from design flaws, not complex bugs

▶️ How to Run

1. Clone the repository
git clone https://github.com/<your-username>/api-security-lab.git
cd api-security-lab

2. Install dependencies
pip install flask requests

3. Run vulnerable version
cd vulnerable
python app.py

4. Run hardened version
cd ../hardened
python app.py

🧪 Testing Examples
SSRF
http://127.0.0.1:5000/fetch?url=http://127.0.0.1:5000/user/1
Admin Access
curl -H "Role: admin" http://127.0.0.1:5000/admin

