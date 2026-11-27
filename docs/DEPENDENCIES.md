# SecureDesk Software Dependencies

## 1. Application Runtime

| Software | Version | Licence |
|---|---|---|
| Python | 3.12.0 | PSF Licence |
| SQLite | 3.42.0 | Public Domain |

Sources:
- https://www.python.org/
- https://www.sqlite.org/

## 2. Python Package Dependencies

Source: Installed Python package metadata.
Versions confirmed on 27 November 2026 using pip list.

| Package | Version | Licence |
|---|---|---|
| blinker | 1.9.0 | MIT |
| click | 8.5.1 | BSD-3-Clause |
| Flask | 3.1.3 | BSD-3-Clause |
| Flask-Login | 0.6.3 | MIT |
| Flask-SQLAlchemy | 3.1.1 | BSD |
| Flask-WTF | 1.3.0 | BSD |
| itsdangerous | 2.2.0 | BSD |
| Jinja2 | 3.1.6 | BSD |
| MarkupSafe | 3.0.4 | BSD-3-Clause |
| pip | 26.3 | MIT |
| SQLAlchemy | 2.1.9 | MIT |
| typing_extensions | 4.16.0 | PSF-2.0 |
| Werkzeug | 3.1.9 | BSD-3-Clause |
| WTForms | 3.3.2 | BSD |

Package source: https://pypi.org/

## 3. Main Application Dependencies

- Flask: Web application framework.
- Flask-Login: Authentication and login session integration.
- Flask-SQLAlchemy: Database integration.
- SQLAlchemy: Database queries and object-relational mapping.
- Flask-WTF: Form handling and CSRF protection.
- WTForms: Form processing and validation.
- Werkzeug: Password hashing, HTTP handling and local hosting.
- Jinja2: HTML template rendering and automatic escaping.
- SQLite: Persistent storage of users, tickets, comments,
  login attempts, restrictions, sessions and audit records.

The remaining Python packages provide supporting functionality.
pip is used for package installation and management.

## 4. Frontend Technologies

- HTML5: Application structure.
- CSS3: Application styling.
- JavaScript: Browser-side functionality and confirmation
  event handling.

No additional third-party frontend framework was required.

## 5. Security Verification Tools

### Bandit

- Version: 1.9.4
- Licence: Apache-2.0
- Purpose: Static application security testing (SAST).
- Source: https://github.com/PyCQA/bandit

### pip-audit

- Version: 2.10.1
- Licence: Apache-2.0
- Purpose: Identification of known Python dependency
  vulnerabilities.
- Source: https://github.com/pypa/pip-audit

### ZAP (Zed Attack Proxy)

- Version: 2.17.0
- Licence: Apache-2.0
- Purpose: Dynamic application security testing (DAST).
- Source: https://www.zaproxy.org/

### curl

- Version: 8.7.1
- Licence: curl licence
- Purpose: HTTP response inspection, security header
  verification and remediation retesting.
- Source: https://curl.se/

### Google Chrome Developer Tools

- Purpose: HTTP response inspection, session cookie
  testing, browser console inspection and Content
  Security Policy verification.
- Source: https://developer.chrome.com/docs/devtools/

### SQLite Command-Line Interface

- Purpose: Database inspection and verification of
  persistent security records.
- Licence: Public Domain
- Source: https://www.sqlite.org/cli.html

## 6. Development and Version Control

### Visual Studio Code

- Purpose: Source code development, inspection,
  terminal execution and documentation.
- Source: https://code.visualstudio.com/

### Git

- Version: 2.56.1
- Licence: GPL-2.0
- Purpose: Source code version control, feature branches,
  commit history and preservation of v0, v1 and v2.
- Source: https://git-scm.com/

### GitHub

- Purpose: Private remote repository, source code
  storage and project version history.
- Repository: https://github.com/borysrr/SecureDesk

### Python Virtual Environments

- Python version: 3.12.0
- Purpose: Isolation of application dependencies
  and security verification tools.
- Application environment: SecureDesk/.venv
- Security tools environment: SecureDesk-security-tools
- Source: https://docs.python.org/3/library/venv.html

## 7. Development and Testing Environment

- Operating system: macOS
- Terminal shell: zsh
- Programming language: Python 3.12.0
- Database engine: SQLite 3.42.0
- Local application server: Werkzeug 3.1.9
- Local application address: http://127.0.0.1:5001
- Testing data: Synthetic accounts and support tickets

Security testing was conducted against isolated local
application instances.

## 8. AI Assistance

### ChatGPT

- Provider: OpenAI
- Model: GPT-6.2
- Purpose: AI-assisted application development,
  security requirements, security implementation,
  test preparation, remediation and documentation.
- Source: https://chatgpt.com/

AI-generated implementations were evaluated through
manual security testing and automated security analysis.

Independent source code inspection observations are
recorded separately by the responsible group members.

Detailed AI usage is documented in docs/AI_USAGE.md.

## 9. Dependency Security Verification

pip-audit 2.10.1 was executed against requirements.txt
during v1 verification and v2 regression testing.

| Application Version | Known Vulnerabilities |
|---|---|
| v1 | 0 reported |
| v2 | 0 reported |

Bandit 1.9.4 was also executed against the Python
application source code.

| Application Version | Bandit Issues |
|---|---|
| v1 | 0 reported |
| v2 | 0 reported |

The absence of reported vulnerabilities does not
guarantee that the application or its dependencies
are free from security weaknesses.

## 10. Version Verification

Software versions were confirmed on 27 November 2026
using the following commands:

- python3 --version
- python3 -c "import sqlite3; print(sqlite3.sqlite_version)"
- pip list
- git --version
- curl --version
- bandit --version
- pip-audit --version

The ZAP version was recorded during dynamic
application security testing.