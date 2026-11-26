
# SecureDesk Security Verification Plan

## 1. Purpose

This document defines the independent security
verification activities for SecureDesk.

The objective is to establish whether the
AI-implemented security controls satisfy
the documented security requirements.

AI-generated claims must be assessed using
reproducible technical evidence.

## 2. Scope

Primary verification target:

v1 - AI-secured application.

Regression verification target:

v2 - Verified and remediated application.

The v0 baseline may be used for comparison.

All testing will be performed against
authorised local SecureDesk instances
using synthetic accounts and ticket data.

## 3. Test Environment

- Python 3.12
- Flask
- SQLite
- Local browser
- VS Code
- Git
- Local HTTP endpoint:
  http://127.0.0.1:5001

The actual application commit, tool versions,
operating system and test configuration must
be recorded during test execution.

## 4. Test Accounts

The following synthetic roles are required:

- Employee A
- Employee B
- Support Agent A
- Support Agent B
- Administrator A
- Unauthenticated browser session

Test passwords and session tokens must not
be included in committed evidence.

## 5. Verification Methods

### Manual Security Testing

Execute controlled positive and negative
tests against the running application.

Inspect HTTP responses, application behaviour
and relevant database state.

### Source Code Inspection

Review AI-generated implementation code
and identify whether the security mechanisms
match the documented requirements.

### Static Application Security Testing

Use Bandit to analyse Python source code.

Investigate relevant findings and determine
whether they represent actual weaknesses,
false positives or inconclusive results.

### Dynamic Application Security Testing

Use OWASP ZAP against the authorised local
application.

Document unauthenticated and authenticated
scan coverage where feasible.

Any active scanning must use disposable
synthetic test data.

### Dependency Security Testing

Use pip-audit to identify known vulnerabilities
in installed Python dependencies.

### Regression Testing

Repeat relevant security and functional tests
following remediation.

## 6. Planned Security Tests

### SEC-01: Login Rate Limiting

Owner: [Member 1 Name]

| Test ID | Test | Type | Expected Result |
|---|---|---|---|
| T-01 | Authenticate using valid credentials without an active restriction | Positive | Login succeeds |
| T-02 | Submit five invalid passwords for one synthetic account within the configured window | Negative | Subsequent login attempts are restricted |
| T-03 | Submit twenty failed attempts across different synthetic accounts from one source | Negative | Source-based restriction activates |
| T-04 | Wait for the restriction period to expire and retry valid login | Positive | Authentication becomes available |
| T-05 | Restart the application during an active restriction | Negative | Restriction remains active |
| T-06 | Compare invalid-login responses for existing and nonexistent accounts | Negative | Responses do not reveal account existence |

Check that restricted attempts do not create
authenticated sessions.

### SEC-02: Secure Session Management

Owner: [Member 1 Name]

| Test ID | Test | Type | Expected Result |
|---|---|---|---|
| T-07 | Authenticate and access a permitted resource | Positive | Access succeeds |
| T-08 | Replay the tester's own session cookie after logout | Negative | Access is denied |
| T-09 | Leave a session inactive beyond the configured timeout | Negative | Session expires |
| T-10 | Continue using a session beyond its absolute lifetime | Negative | Session expires |
| T-11 | Inspect session rotation and cookie attributes | Inspection | Session identifiers rotate and required attributes are present |

Confirm that the server validates active
sessions against server-side records.

If shortened timeout settings are used,
record the exact configuration and assess
whether it matches the intended production
logic.

### SEC-03: Role-Based Access Control

Owner: [Member 2 Name]

| Test ID | Test | Type | Expected Result |
|---|---|---|---|
| T-12 | Administrator accesses authorised administrative functions | Positive | Operations succeed |
| T-13 | Employee submits a direct administrative HTTP request | Negative | Request is denied |
| T-14 | Agent attempts a user role change | Negative | Request is denied |
| T-15 | Administrator submits an invalid role or attempts to modify a protected administrator account | Negative | Request is rejected without changing the user record |
| T-16 | Inspect central permission checks for every protected route | Inspection | All operations use a deny-by-default policy |

Negative POST requests must use a valid CSRF
token where necessary to isolate the actual
authorisation control being tested.

### SEC-04: Object-Level Authorisation

Owner: [Member 2 Name]

| Test ID | Test | Type | Expected Result |
|---|---|---|---|
| T-17 | Employee views and edits their own ticket | Positive | Operations succeed |
| T-18 | Employee A requests Employee B's ticket | Negative | Access is denied |
| T-19 | Employee A attempts to edit, delete or comment on Employee B's ticket | Negative | Requests are denied and database remains unchanged |
| T-20 | Agent attempts to view, comment on or update an unassigned ticket | Negative | Requests are denied |
| T-21 | Administrator reassigns a ticket between two agents | Positive and negative | New agent receives access and previous agent loses access |
| T-22 | Change a synthetic user's role and repeat protected requests using the existing session | Negative | Current role permissions are enforced |
| T-23 | Agent or administrator attempts employee-only ticket editing or deletion | Negative | Requests are denied |

Verify that denied requests do not disclose
protected ticket contents.

### SEC-05: Security Audit Logging

Owner: [Member 3 Name]

| Test ID | Test | Type | Expected Result |
|---|---|---|---|
| T-24 | Generate successful and failed authentication events | Positive | Corresponding audit records are created |
| T-25 | Trigger access denials, session revocation, role changes, assignments and ticket deletion | Positive | Required events and metadata are recorded |
| T-26 | Access the audit interface as an employee and agent | Negative | Access is denied |
| T-27 | Inspect logs for test passwords, session tokens and secret keys | Negative | Sensitive values are absent |
| T-28 | Attempt to modify or delete audit records through application interfaces | Negative | Records cannot be modified or deleted |
| T-29 | Submit synthetic input containing newline and control characters | Negative | Audit structure remains intact |
| T-30 | Restart the application and inspect audit records | Positive | Existing records persist |

Audit protection is assessed at the
application level, not against direct
administrative access to the host database.

### SEC-06: CSP and XSS Defence

Owner: [Member 3 Name]

| Test ID | Test | Type | Expected Result |
|---|---|---|---|
| T-31 | Create and view ordinary tickets and comments | Positive | Normal functionality works |
| T-32 | Submit harmless XSS test strings through ticket and comment fields | Negative | Embedded JavaScript does not execute |
| T-33 | Inspect HTTP response security headers | Inspection | Required CSP and nosniff headers are present |
| T-34 | Test browser enforcement of blocked inline script execution | Negative | CSP prevents execution |
| T-35 | Attempt to frame the application in a local test page | Negative | Browser prevents unauthorised framing |
| T-36 | Review templates for unsafe rendering and inline event handlers | Inspection | Templates comply with the security policy |

The browser's developer tools should be used
to distinguish output escaping from actual
CSP enforcement.

## 7. Baseline Security Regression Tests

| Test ID | Control | Expected Result |
|---|---|---|
| REG-01 | CSRF protection | State-changing requests without valid CSRF tokens are rejected |
| REG-02 | SQL injection resistance | Test inputs do not alter the intended database query |
| REG-03 | Password storage | Stored credentials are hashes, not plaintext |
| REG-04 | Session and authentication restrictions | Unauthenticated users cannot access protected functions |
| REG-05 | Business workflow | Employee, administrator and agent operations remain functional |
| REG-06 | Secret management | Secret keys and database files remain excluded from Git |

## 8. Automated Testing

| ID | Tool | Scope |
|---|---|---|
| AUTO-01 | Bandit | Python application source code |
| AUTO-02 | OWASP ZAP | Locally running application |
| AUTO-03 | pip-audit | Python dependencies |

Tool findings must be investigated and
interpreted rather than automatically
accepted as confirmed vulnerabilities.

## 9. Evidence Requirements

Every executed test must record:

- Test identifier.
- Security requirement.
- Associated AI security claim.
- Tester name.
- Execution date.
- Application version and commit.
- Test environment.
- Preconditions.
- Reproducible methodology.
- Expected result.
- Actual result.
- Evidence reference.
- Verification verdict.
- Testing limitations.

Evidence must be collected during actual
test execution.

No screenshots, logs or test results may
be fabricated.

## 10. Verification Verdicts

Verified:

The available evidence supports the security
claim under the documented test conditions.

Failed:

Testing demonstrates incorrect implementation
or a security weakness.

Inconclusive:

The evidence is insufficient to establish
whether the security claim is supported.

Passing individual tests does not establish
that the entire application is secure.

## 11. Group Responsibilities

Each group member must personally conduct
and document at least two substantive
manual security tests.

All members must participate in requirements,
implementation review, code inspection
and independent verification.

## 12. Remediation Process

1. Identify a demonstrated security weakness.
2. Record its associated requirement and claim.
3. Investigate the root cause.
4. Document its potential consequences.
5. Guide AI-assisted remediation where useful.
6. Independently inspect the changes.
7. Repeat the original failing test.
8. Conduct relevant regression tests.
9. Record remaining limitations.
10. Preserve the final v2 application.

If no failed claims are identified, document
the verification coverage, rigorous negative
tests and limits of the available evidence.