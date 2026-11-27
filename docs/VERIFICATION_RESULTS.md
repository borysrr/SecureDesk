
# SecureDesk - Independent Security Verification

## Testing Environment

Application version: v1

Commit:
65a07bfa290bf8595f325a2500ef8b8de76eeaf3

Testing directory: SecureDesk-v1-test

Hosting: Local HTTP, 127.0.0.1:5001

Database: Isolated SQLite database

Data: Synthetic accounts and tickets

Testing methodology:
- Manual security testing
- Independent source code inspection
- Static application security testing
- Dynamic application security testing

## Independent Testing Allocation

| Requirement | Implementer | Independent Tester |
|---|---|---|
| SEC-01 | Member 1 | Member 3 |
| SEC-02 | Member 1 | Member 3 |
| SEC-03 | Member 2 | Member 1 |
| SEC-04 | Member 2 | Member 1 |
| SEC-05 | Member 3 | Member 2 |
| SEC-06 | Member 3 | Member 2 |

## Verification Summary

| Requirement | Claim | Verdict | Evidence |
|---|---|---|---|
| SEC-01 | CL-01 | Manual testing passed | T-01–T-06; evidence/v1/manual/ |
| SEC-02 | CL-02 | Manual testing passed | T-07–T-11; evidence/v1/manual/ |
| SEC-03 | CL-03 | Manual testing passed | evidence/v1/manual/ |
| SEC-04 | CL-04 | Manual testing passed | evidence/v1/manual/ |
| SEC-05 | CL-05 | Manual testing passed | evidence/v1/manual/ |
| SEC-06 | CL-06 | Manual testing passed | evidence/v1/manual/ |

## Manual Security Test Results

Individual test results will be recorded
below following actual human execution.

## SEC-01 — Login Rate Limiting

**Security Claim:** CL-01  
**Application Version:** v1  
**Commit:** 65a07bfa290bf8595f325a2500ef8b8de76eeaf3  
**Independent Tester:** [Member Name]  
**Testing Dates:** 26–27 November 2026  

### Objective

Verify that SecureDesk prevents repeated password-guessing
attempts using persistent account-based and source-IP
rate limiting.

### Testing Methodology

Manual security testing was performed against the isolated
SecureDesk v1 application using synthetic accounts and a
separate SQLite database.

### Verification Results

| Test ID | Test Method | Expected Result | Actual Result | Outcome |
|---|---|---|---|---|
| T-01 | Login using valid credentials | Access granted | Dashboard accessed | PASS |
| T-02 | Login using incorrect credentials and an unregistered email | Generic error message | Both attempts rejected with identical messages | PASS |
| T-03 | Submit five incorrect passwords, followed by the correct password | HTTP 429 restriction | Correct credentials rejected with HTTP 429 | PASS |
| T-04 | Restart Flask during an active restriction | Restriction persists | Authentication remained restricted | PASS |
| T-05 | Attempt login after restriction expires | Access restored | Successful authentication | PASS |
| T-06 | Submit 20 failed attempts using different email addresses from the same IP | IP-based restriction | Multiple accounts restricted with HTTP 429 | PASS |

### Supporting Evidence

Evidence directory: evidence/v1/manual/

### Source Code Inspection

Files reviewed:
- app/login_security.py
- app/routes.py

Review scope:
- Account threshold: 5 failed attempts.
- IP threshold: 20 failed attempts.
- Authentication window: 15 minutes.
- Restriction duration: 15 minutes.
- Persistent SQLite storage.
- Generic authentication errors.
- HTTP 429 response handling.

Reviewer: [Member Name]

Review observations: [Confirm actual code inspection findings.]

### Limitations

- Legitimate accounts may be deliberately locked out.
- IP restrictions may affect legitimate users sharing an IP.
- Distributed attacks and timing-based enumeration were not tested.

### Verification Conclusion

All six manual tests passed according to the tester's
reported observations. Account-based and source-IP
restrictions operated as expected, persisted across
restarts and expired automatically.

**Manual Testing Outcome:** PASS

**Verification Verdict:** Pending completion of code review
and automated security analysis.

### AI Assistance

ChatGPT (GPT-6.2) assisted with test preparation and
documentation. Tests were performed by the group,
and reported outcomes require human confirmation.

---


## SEC-02 — Secure Session Management

**Security Claim:** CL-02
**Application Version:** v1
**Commit:** 65a07bfa290bf8595f325a2500ef8b8de76eeaf3
**Independent Tester:** [Member Name]
**Testing Date:** 27 November 2026

### Objective

Verify that authenticated sessions are securely created,
validated, revoked and expired by the server.

### Testing Methodology

Manual browser testing, session cookie replay,
SQLite database inspection and source code review.

### Verification Results

| Test ID | Test Method | Expected Result | Actual Result | Outcome |
|---|---|---|---|---|
| T-07 | Login with valid credentials | Dashboard access granted | Dashboard accessed successfully | PASS |
| T-08 | Restore an old session cookie after logout | Session rejected | Redirected to login | PASS |
| T-09 | Remain inactive for 12 seconds using shortened timeout | Session expires | Redirected to login | PASS |
| T-10 | Refresh regularly for over 30 seconds using shortened absolute timeout | Session expires despite activity | Session expired | PASS |
| T-11 | Inspect session rotation and cookie attributes | New session identifiers and required security flags | Distinct session records and expected cookie attributes observed | PASS |

### Supporting Evidence

Evidence directory: evidence/v1/manual/

### Source Code Inspection

Files reviewed:
- app/session_security.py
- app/__init__.py
- app/routes.py

Review scope:
- Cryptographically random session identifiers.
- SHA-256 session identifier hashing.
- Server-side session validation.
- Logout revocation.
- Inactivity timeout: 15 minutes.
- Absolute lifetime: 8 hours.
- HttpOnly, SameSite and conditional Secure attributes.

Reviewer: [Member Name]

Review observations: [Record actual code inspection findings.]

### Limitations

- Shortened timeouts of 10 and 30 seconds were used
  to test expiration logic.
- Full-duration timeout testing was not performed.
- Local HTTP hosting does not provide encrypted transport.
- A stolen active session may remain usable before revocation.
- Expired session records require a retention policy.

### Verification Conclusion

All manual session management tests passed according
to the tester's reported observations.

Previously revoked session cookies were rejected,
and sessions expired as expected during inactivity
and absolute lifetime testing.

**Manual Testing Outcome:** PASS

**Verification Verdict:** Pending completion of code review
and automated security analysis.

### AI Assistance

ChatGPT (GPT-6.2) assisted with test preparation
and documentation. Testing was performed by the group.

---


## SEC-03 — Role-Based Access Control

**Security Claim:** CL-03
**Application Version:** v1
**Independent Tester:** [Member Name]
**Testing Date:** 27 November 2026

### Objective

Verify that protected application operations are restricted
according to the authenticated user's role.

### Verification Results

| Test | Method | Expected Result | Actual Result | Outcome |
|---|---|---|---|---|
| Administrator access | Open admin dashboard as administrator | Access granted | Dashboard accessed | PASS |
| Employee access | Open admin dashboard as employee | HTTP 403 | Access denied | PASS |
| Agent access | Open admin dashboard as agent | HTTP 403 | Access denied | PASS |
| Direct POST | Attempt administrator-only ticket assignment as employee | HTTP 403 and unchanged assignment | Request rejected; assignment unchanged | PASS |

### Supporting Evidence

Evidence directory: evidence/v1/manual/

### Source Code Inspection

Files: app/authorization.py and app/routes.py

Review scope: Centralised role permissions, deny-by-default
enforcement and protected route decorators.

Reviewer: [Member Name]

Review observations: [Record actual observations.]

### Limitations

Testing covered the selected roles and protected operations.
It does not establish the absence of every authorisation flaw.

### Verification Conclusion

The reported manual tests support the claim that role-based
access restrictions are enforced on the server.

**Manual Testing Outcome:** PASS

**Verification Verdict:** Pending final review.

### AI Assistance

ChatGPT (GPT-6.2) assisted with test preparation
and documentation. Testing was performed by the group.

---


## SEC-04 — Object-Level Authorisation

**Security Claim:** CL-04
**Application Version:** v1
**Independent Tester:** [Member Name]
**Testing Date:** 27 November 2026

### Objective

Verify that users cannot access or modify tickets
outside their authorised ownership or assignment.

### Verification Results

| Test | Method | Expected Result | Actual Result | Outcome |
|---|---|---|---|---|
| Own ticket access | Employee opens own ticket | Access granted | Ticket displayed | PASS |
| Cross-user access | Employee changes ticket ID in URL | HTTP 404 | Access denied | PASS |
| Agent access | Agent attempts to view another agent's ticket | HTTP 404 | Access denied | PASS |
| Administrator access | Administrator opens both tickets | Access granted | Both tickets displayed | PASS |
| Unauthorised modification | Employee attempts to modify another user's ticket | Access denied and data unchanged | Modification prevented | PASS |

### Supporting Evidence

Evidence directory: evidence/v1/manual/

### Source Code Inspection

Files: app/authorization.py and app/routes.py

Review scope: ticket_scope(), get_ticket_for_action(),
ownership checks and assignment restrictions.

Reviewer: [Member Name]

Review observations: [Record actual observations.]

### Limitations

Testing covered selected ticket access and modification
operations using synthetic accounts.

Concurrent permission and assignment changes were
not assessed.

### Verification Conclusion

The reported manual tests support the claim that
object-level authorisation prevents unauthorised
ticket access and modification.

**Manual Testing Outcome:** PASS

**Verification Verdict:** Pending final review.

### AI Assistance

ChatGPT (GPT-6.2) assisted with test preparation
and documentation. Testing was performed by the group.

---



## SEC-05 — Security Audit Logging

**Security Claim:** CL-05
**Application Version:** v1
**Independent Tester:** [Member Name]
**Testing Date:** 27 November 2026

### Objective

Verify that security-sensitive events are recorded
persistently and that audit records are accessible
only to administrators.

### Verification Results

| Test | Method | Expected Result | Actual Result | Outcome |
|---|---|---|---|---|
| Authentication logging | Successful and failed login attempts | Events recorded | Both events recorded | PASS |
| Restricted access | Employee and agent open audit dashboard | HTTP 403 | Access denied | PASS |
| Administrator access | Administrator opens audit dashboard | Access granted | Audit records displayed | PASS |
| Session logging | Log out of an authenticated account | Revocation recorded | Event recorded | PASS |
| Administrative activity | Assign tickets and change user roles | Actions recorded | Events recorded | PASS |
| Ticket deletion | Create and delete a test ticket | Deletion recorded | Event recorded | PASS |
| Persistence | Restart Flask | Existing audit records retained | Records retained | PASS |

### Supporting Evidence

Evidence directory: evidence/v1/manual/

### Source Code Inspection

Files: app/audit_security.py, app/authorization.py
and app/routes.py

Review scope: Structured audit records, sensitive data
exclusion, administrator permissions and persistent storage.

Reviewer: [Member Name]

Review observations: [Record actual observations.]

### Limitations

- Audit records are not cryptographically tamper-evident.
- Direct database access could allow record modification.
- No automatic retention policy is implemented.

### Verification Conclusion

The reported manual tests support the claim that
security-sensitive events are persistently recorded
and restricted to administrators.

**Manual Testing Outcome:** PASS

**Verification Verdict:** Pending final review.

### AI Assistance

ChatGPT (GPT-6.2) assisted with test preparation
and documentation. Testing was performed by the group.

---



## SEC-06 — Content Security Policy and XSS Defence

**Security Claim:** CL-06
**Application Version:** v1
**Independent Tester:** [Member Name]
**Testing Date:** 27 November 2026

### Objective

Verify that untrusted content is safely rendered and
that browser security policies prevent unauthorised
script execution.

### Verification Results

| Test | Method | Expected Result | Actual Result | Outcome |
|---|---|---|---|---|
| Stored XSS | Submit JavaScript in ticket fields and comments | Content displayed as text | No script execution | PASS |
| Security headers | Inspect HTTP response headers | Required headers present | Headers confirmed | PASS |
| CSP enforcement | Attempt inline JavaScript execution | Execution blocked | CSP violations reported | PASS |
| Normal functionality | Cancel and confirm ticket deletion | Legitimate JavaScript works | Functionality retained | PASS |

### Supporting Evidence

- SEC-06-xss-blocked.png
- SEC-06-security-headers.png
- SEC-06-csp-enforcement.png

Evidence directory: evidence/v1/manual/

### Source Code Inspection

Files: app/browser_security.py, app/static/js/security.js
and relevant HTML templates.

Review scope: CSP directives, HTML escaping and external
JavaScript event handling.

Reviewer: [Member Name]

Review observations: [Record actual observations.]

### Limitations

- CSP does not eliminate every possible XSS vulnerability.
- Same-origin scripts remain trusted.
- Local HTTP hosting does not provide encrypted transport.

### Verification Conclusion

The reported manual tests support the claim that
untrusted content is safely rendered and unauthorised
inline JavaScript execution is blocked.

**Manual Testing Outcome:** PASS

**Verification Verdict:** Pending final review.

### AI Assistance

ChatGPT (GPT-6.2) assisted with test preparation
and documentation. Testing was performed by the group.

---


## Independent Code Inspection

Pending.

## Static Application Security Testing

### Bandit Static Security Analysis

**Application Version:** v1
**Testing Date:** 27 November 2026
**Tester:** [Member Name]
**Tool:** Bandit

### Objective

Identify potentially insecure programming patterns
within the Python source code.

### Method

bandit -r app run.py

### Results

| Metric | Result |
|---|---|
| Lines of code scanned | 1230 |
| High severity issues | 0 |
| Medium severity issues | 0 |
| Low severity issues | 0 |
| Files skipped | 0 |
| Suppressed lines | 0 |

### Analysis

Bandit identified no security issues within the
scanned Python source code.

No findings required remediation from this scan.

### Limitations

Bandit cannot identify every vulnerability,
particularly business logic flaws, broken access
control and runtime security issues.

The absence of findings does not establish that
the application is completely secure.

### Evidence

- evidence/v1/sast/bandit-v1.json
- evidence/v1/sast/SAST-v1-bandit-results.png

**Outcome:** No issues identified.

----

### Dependency Vulnerability Analysis — pip-audit

**Application Version:** v1
**Testing Date:** 27 November 2026
**Tester:** [Member Name]
**Tool:** pip-audit 2.10.1

### Objective

Identify known security vulnerabilities in third-party
Python dependencies used by SecureDesk.

### Method

pip-audit -r requirements.txt

### Results

| Metric | Result |
|---|---|
| Known vulnerabilities | 0 |
| Vulnerable dependencies reported | 0 |
| Remediation required from scan | None |

### Analysis

No known vulnerabilities were identified in the
dependencies listed in requirements.txt.

### Limitations

The scan depends on available vulnerability databases
and cannot detect undisclosed vulnerabilities or
insecure dependency usage.

### Evidence

- evidence/v1/sast/pip-audit-v1.json
- evidence/v1/sast/SAST-v1-pip-audit-results.png

**Outcome:** No known vulnerabilities found.

## Dynamic Application Security Testing

### Dynamic Application Security Testing — OWASP ZAP

**Application Version:** v1
**Testing Date:** 27 November 2026
**Tester:** [Member Name]
**Tool:** ZAP 2.17.0
**Target:** http://127.0.0.1:5001

### Objective

Identify security weaknesses within the running
SecureDesk application.

### Methodology

Automated dynamic security scanning and manual
investigation of reported alerts.

### Results

| Risk Level | Alert Categories |
|---|---|
| High | 0 |
| Medium | 0 |
| Low | 1 |
| Informational | 3 |

### Findings Analysis

| Finding | Risk | Assessment |
|---|---|---|
| Server version disclosure | Low | Confirmed |
| Authentication request identified | Informational | Expected behaviour |
| Session management response identified | Informational | Expected behaviour |
| Potential XSS through HTML attributes (/login) | Informational | Inconclusive |

### Confirmed Finding

Finding ID: F-01

The HTTP Server response header disclosed:

Server: Werkzeug/3.1.9 Python/3.12.0

This was independently confirmed using curl.

Exposing software versions may assist attackers
in identifying relevant vulnerabilities.

Remediation: Remove unnecessary server version
information in v2 and repeat the test.

### Limitations

No high or medium-risk alerts were reported.

The potential XSS alert did not establish exploitability.
Previous manual XSS tests passed, but the specific
flagged HTML attribute was not conclusively assessed.

Complete authenticated scanning coverage was not
established.

### Evidence

- DAST-v1-zap-alerts.png
- DAST-v1-server-disclosure.png

Evidence directory: evidence/v1/dast/

**Outcome:** One confirmed low-risk information
disclosure finding requiring remediation.

## Security Findings

Pending.

## Final Verification Conclusion

Pending.


## v2 Regression Testing

### Objective

Verify that the remediation resolves F-01 without
introducing regressions into existing security controls.

### Regression Results

| Test | Result |
|---|---|
| R-01 Authentication | PASS |
| R-02 Session security | PASS |
| R-03 Role-based access | PASS |
| R-04 Ticket ownership | PASS |
| R-05 Audit logging | PASS |
| R-06 XSS protection | PASS |
| R-07 Ticket CRUD | PASS |
| Bandit | PASS - 0 issues |
| pip-audit | PASS - 0 known vulnerabilities |
| Server header inspection | PASS |
| ZAP server disclosure retest | PASS |

### Remediation Verification

The v1 application disclosed Werkzeug and Python
versions in its HTTP Server response header.

Following remediation, the header returned SecureDesk.

A repeated OWASP ZAP scan confirmed that the original
server version disclosure alert was no longer reported.

### Conclusion

F-01 was successfully remediated and retested.

F-02 remains inconclusive because exploitability
was not conclusively established.

### Evidence

Evidence directory: evidence/v2/regression/

