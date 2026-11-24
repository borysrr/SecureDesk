
# SecureDesk Security Requirements

## 1. Introduction

This document defines the security requirements
for SecureDesk as part of the DFCS H4013
Application Security CA3 project at TU Dublin.

The requirements establish the security controls
to be implemented during the transition from
v0 (functional baseline) to v1 (AI-secured
application).

Each requirement includes a security user story,
associated threats, acceptance criteria and
an assigned owner.

All requirements must be independently verified
through source code inspection, positive and
negative security testing, and relevant
automated security analysis.

## 2. Baseline Reference

Version: v0-baseline

Git Tag: v0

Commit:
c6510110761f86e64bf27851b8b2de1d7961ce01

The baseline application already implements
password hashing, authentication, basic session
handling, CSRF protection, input validation,
automatic HTML escaping and role-based access
restrictions.

The following requirements strengthen these
existing protections and introduce additional
security mechanisms.

## 3. Security Objectives

- Protect the confidentiality of user and ticket data.
- Prevent unauthorised access and modification.
- Protect user accounts against authentication attacks.
- Reduce the risk of session hijacking and replay.
- Maintain accountability for security-sensitive actions.
- Reduce the impact of malicious browser-side content.
- Support evidence-based security verification.

---

## SEC-01: Login Rate Limiting

Owner: [Member 1 Name]

Priority: High

### Security User Story

As a registered SecureDesk user, I want the
application to restrict repeated unsuccessful
login attempts so that my account is protected
against password-guessing attacks.

### Baseline Limitation

The v0 login route validates credentials but
does not implement dedicated login rate limiting.

### Associated Threats

- Brute-force attacks
- Credential stuffing
- Password guessing
- Account enumeration

### Acceptance Criteria

AC-01.1:
Five unsuccessful login attempts against an
account identifier within 15 minutes must trigger
a temporary login restriction.

AC-01.2:
Twenty unsuccessful attempts from the same
source IP address within 15 minutes must
trigger a source-based restriction.

AC-01.3:
Restricted login attempts must not create
an authenticated session.

AC-01.4:
The restrictions must expire automatically
after the configured restriction period
of 15 minutes.

AC-01.5:
Valid users must be able to authenticate
normally when no restriction is active.

AC-01.6:
Authentication responses must not disclose
whether a submitted account exists.

AC-01.7:
Attempt tracking must persist across normal
application restarts.

### Expected Verification

Test normal authentication, repeated invalid
credentials, account-based and source-based
restrictions, application restart behaviour
and recovery after expiration.

---

## SEC-02: Secure Session Management

Owner: [Member 1 Name]

Priority: High

### Security User Story

As an authenticated SecureDesk user, I want
my session to expire and become invalid after
logout so that an old or stolen session cannot
be reused indefinitely.

### Baseline Limitation

The baseline uses signed Flask session cookies
and Flask-Login, without a dedicated server-side
session revocation mechanism.

### Associated Threats

- Session hijacking
- Session replay
- Session fixation
- Unauthorised access using abandoned sessions

### Acceptance Criteria

AC-02.1:
A unique, cryptographically random session
identifier must be generated after successful
authentication.

AC-02.2:
Authenticated sessions must be validated
against server-side session records.

AC-02.3:
Sessions must expire after 15 minutes
of inactivity.

AC-02.4:
Sessions must have an absolute maximum
lifetime of eight hours.

AC-02.5:
Logout must invalidate the corresponding
server-side session record.

AC-02.6:
Reusing an expired or revoked session cookie
must not grant access to protected resources.

AC-02.7:
Session cookies must use HttpOnly and
SameSite protections. The Secure attribute
must be enabled for HTTPS deployments.

### Expected Verification

Test valid sessions, inactivity expiration,
absolute expiration, session identifier rotation
and replay of a revoked session.

Production timeout values may be tested using
shorter, explicitly documented test settings.

---

## SEC-03: Centralised Role-Based Access Control

Owner: [Member 2 Name]

Priority: High

### Security User Story

As a SecureDesk administrator, I want
role-based permissions to be enforced
consistently across protected operations so
that users cannot perform actions beyond
their assigned responsibilities.

### Baseline Limitation

The baseline implements role checks within
individual routes and permission helpers.

This distributed approach may increase the
risk of inconsistent enforcement as the
application grows.

### Associated Threats

- Vertical privilege escalation
- Broken access control
- Unauthorised administrative operations
- Forced browsing

### Acceptance Criteria

AC-03.1:
Protected operations must use a reusable,
centralised role permission mechanism.

AC-03.2:
Access must be denied by default when
no appropriate permission exists.

AC-03.3:
Only employees may create, edit and delete
employee-owned support tickets, subject
to ownership restrictions.

AC-03.4:
Support agents may update ticket status
only where object-level access is permitted.

AC-03.5:
Only administrators may manage user roles
and ticket assignments.

AC-03.6:
Direct HTTP requests must not bypass
role restrictions enforced by the server.

AC-03.7:
Invalid roles and unauthorised role changes
must be rejected without modifying user
records.

### Expected Verification

Inspect the central permission mechanism and
test authorised and unauthorised requests
using employee, agent and administrator accounts.

---

## SEC-04: Object-Level Authorisation

Owner: [Member 2 Name]

Priority: High

### Security User Story

As a SecureDesk employee, I want access to
individual support tickets to be restricted
to authorised users so that other users cannot
read or modify confidential support information.

### Baseline Limitation

The baseline includes ticket ownership and
agent assignment checks.

The security improvement will establish a
consistent, action-specific object permission
policy across all ticket operations.

### Associated Threats

- Insecure Direct Object References (IDOR)
- Horizontal privilege escalation
- Unauthorised ticket modification
- Unauthorised information disclosure

### Acceptance Criteria

AC-04.1:
Employees may view, edit, delete and comment
only on tickets that they own.

AC-04.2:
Support agents may view, comment on and
update the status of assigned tickets only.

AC-04.3:
Administrators may view, comment on, assign
and update the status of all tickets.

AC-04.4:
Agents and administrators must not use
employee-only ticket editing or deletion
operations.

AC-04.5:
All ticket operations must enforce
action-specific object permissions before
disclosing or modifying ticket data.

AC-04.6:
Changing a ticket identifier in an HTTP
request must not grant unauthorised access.

AC-04.7:
After reassignment, the previous agent must
lose access and the newly assigned agent
must receive the appropriate access.

AC-04.8:
Role and assignment changes must be reflected
in subsequent authorisation decisions.

AC-04.9:
Denied requests must not disclose protected
ticket contents or modify database records.

### Expected Verification

Use multiple employee and agent accounts
to test cross-user access, identifier
manipulation, unauthorised modifications,
ticket reassignment and role changes.

---

## SEC-05: Security Audit Logging

Owner: [Member 3 Name]

Priority: High

### Security User Story

As a SecureDesk administrator, I want
security-sensitive activity to be recorded
in protected audit records so that suspicious
activity and unauthorised actions can be
investigated.

### Baseline Limitation

The baseline does not maintain dedicated,
persistent security audit records.

### Associated Threats

- Undetected authentication attacks
- Repudiation of user actions
- Unauthorised privilege changes
- Sensitive information exposure through logs
- Audit record manipulation

### Acceptance Criteria

AC-05.1:
Successful and failed authentication
attempts must be recorded.

AC-05.2:
Session revocations, access denials,
role changes, ticket assignments and
ticket deletions must be recorded.

AC-05.3:
Audit records must contain timestamps,
event types, outcomes, actor identifiers
where available and relevant resource IDs.

AC-05.4:
Audit records must persist after restarting
the application.

AC-05.5:
Passwords, secret keys, session tokens
and full confidential ticket contents
must not appear in audit records.

AC-05.6:
Only authorised administrators may view
security audit records through the application.

AC-05.7:
Application users must not be able to modify
or delete existing audit records through
application endpoints.

AC-05.8:
User-controlled input must not create
forged audit entries or corrupt their
structure.

### Expected Verification

Generate security-sensitive events,
inspect the resulting records and test
unauthorised access, modification attempts,
log injection and sensitive-data exclusion.

---

## SEC-06: Content Security Policy and XSS Defence

Owner: [Member 3 Name]

Priority: High

### Security User Story

As a SecureDesk user, I want malicious
browser-side content to be prevented from
executing so that my session and sensitive
information are protected against
cross-site scripting attacks.

### Baseline Limitation

The baseline uses Jinja2 automatic HTML
escaping but does not implement a dedicated
Content Security Policy.

### Associated Threats

- Stored cross-site scripting
- Reflected cross-site scripting
- Malicious script execution
- Clickjacking
- Content-type confusion

### Acceptance Criteria

AC-06.1:
Application responses must include an
enforced Content-Security-Policy header.

AC-06.2:
Script execution must be restricted to
approved same-origin resources.

AC-06.3:
Inline scripts and inline JavaScript event
handlers must not be permitted by the policy.

AC-06.4:
User-controlled ticket titles, descriptions
and comments must be rendered safely
without executing embedded scripts.

AC-06.5:
The CSP frame-ancestors directive must
prevent unauthorised framing of the application.

AC-06.6:
Responses must include X-Content-Type-Options
with the nosniff directive.

AC-06.7:
Normal application functionality must remain
operational after enabling the security policy.

### Expected Verification

Inspect HTTP response headers, review
templates and test stored XSS payloads
using synthetic ticket data.

Verify browser enforcement of the security
policy and confirm legitimate functionality.

---

## 4. Verification Requirements

Every security requirement must be mapped
to documented verification tests.

Testing must include:

- Positive security tests
- Negative security tests
- Source code inspection
- Static Application Security Testing (SAST)
- Dynamic Application Security Testing (DAST)
- Regression testing where applicable

Each group member must personally conduct
and document at least two substantive
manual security tests.

Each security requirement will receive
one of the following verification verdicts:

- Verified
- Failed
- Inconclusive

Actual results must be supported by
reproducible evidence.

AI-generated security claims must not
be treated as independently verified
findings without supporting evidence.

## 5. Scope and Limitations

Testing will be conducted against locally
hosted SecureDesk instances using synthetic
accounts and support tickets.

Testing third-party systems is outside
the authorised project scope.

Security conclusions will be limited to
the controls, conditions and application
versions actually tested.

## 6. Approval

Status: Draft - Pending group review

Member 1: Tom
Member 2: Borys
Member 3: Lilly

Review Date: 24/11/2026

--------

## 7. Role Permission Matrix

| Operation | Employee | Agent | Administrator |
|---|---|---|---|
| Create ticket | Allowed | Denied | Denied |
| View ticket | Own only | Assigned only | All |
| Edit ticket | Own only | Denied | Denied |
| Delete ticket | Own only | Denied | Denied |
| Post comment | Own only | Assigned only | All |
| Update status | Denied | Assigned only | All |
| Assign ticket | Denied | Denied | Allowed |
| Manage roles | Denied | Denied | Allowed |
| View audit logs (v1) | Denied | Denied | Allowed |

All unlisted protected operations are denied
unless explicitly authorised.

Permission enforcement must occur on the
server side and must not rely solely on
the visibility of interface elements.

Administrator accounts cannot be modified
through application role management.

Employee promotion and agent demotion remain
subject to the ticket consistency restrictions
established in v0.

