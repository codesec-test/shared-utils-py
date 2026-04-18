# shared-utils-py

Shared utilities for codesec-test Python apps. **Contains intentional vulnerabilities for cross-repo taint testing.**

- `database.py` — SQL injection
- `auth.py` — weak crypto (MD5, SHA1)
- `html.py` — XSS (direct write to response)
- `files.py` — command injection (`shell=True`), path traversal, SSRF
