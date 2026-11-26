
# SecureDesk AI Security Claims

## Purpose

This document records security claims
associated with AI-generated implementations.

Claims will be documented during v1
implementation and independently evaluated
during security verification.

A claim must not be treated as a verified
finding until supported by technical evidence.

## Claim Register

| Claim ID | Requirement | AI Security Claim | Implementation Commit | Verification Tests | Verdict |
|---|---|---|---|---|---|
| CL-01 | SEC-01 | Pending implementation | Pending | T-01 to T-06 | Not assessed |
| CL-02 | SEC-02 | Pending implementation | Pending | T-07 to T-11 | Not assessed |
| CL-03 | SEC-03 | Pending implementation | Pending | T-12 to T-16 | Not assessed |
| CL-04 | SEC-04 | Pending implementation | Pending | T-17 to T-23 | Not assessed |
| CL-05 | SEC-05 | Pending implementation | Pending | T-24 to T-30 | Not assessed |
| CL-06 | SEC-06 | Pending implementation | Pending | T-31 to T-36 | Not assessed |

Individual claims may be subdivided into
more specific claims when implementation
details become available.

## Claim Documentation Template

Claim ID:

Security requirement:

Responsible group member:

AI tool and model:

Representative prompt:

AI-generated security claim:

Affected files:

Implementation commit:

Independent code inspection:

Verification tests:

Actual results:

Evidence references:

Verdict:

Limitations:


----


<<<<<<< HEAD
---

## CL-01: Login Rate Limiting

Security Requirement: SEC-01

Responsible Member:

### AI-Generated Security Claim

The implementation provides persistent
account-based and source-IP-based login
rate limiting.

Five unsuccessful login attempts against
an account within 15 minutes trigger a
temporary authentication restriction.

Twenty unsuccessful attempts from one
source IP address within 15 minutes
trigger a source-based restriction.

Active restrictions prevent authentication
even when valid credentials are submitted.

Restrictions expire automatically after
15 minutes.

Failed attempts and restrictions are stored
in SQLite and are designed to persist
across application restarts.

Generic authentication errors and dummy
password hashing reduce obvious account
enumeration differences.

### Affected Files

- app/login_security.py
- app/routes.py

### Preliminary Implementation Testing

[Record actual observed test results.]

### Verification Tests

T-01 to T-06.

### Implementation Commit

3b55fba

### Verification Verdict

Not assessed - formal verification pending.

### Limitations

Account restrictions may be deliberately
triggered against legitimate users.

Users sharing an IP address may affect
one another.

SQLite write transactions during password
verification may affect concurrent
authentication performance.

Dummy password hashing does not guarantee
complete resistance to account enumeration.

Rate limiting is not a complete defence
against distributed denial-of-service attacks.


---




---

## CL-02: Secure Session Management

Security Requirement: SEC-02

Responsible Member:


### AI-Generated Security Claim

The implementation introduces persistent
server-side session records to strengthen
the existing Flask authentication mechanism.

A cryptographically random 256-bit session
identifier is generated after successful login.

Only the SHA-256 hash of the session identifier
is stored in the server-side database.

Authenticated application requests are validated
against the corresponding server-side session.

Sessions expire after 15 minutes of inactivity
or an absolute lifetime of eight hours.

Logout revokes the corresponding server-side
session record.

Previously revoked or expired session cookies
are designed to be rejected.

Session cookies explicitly use HttpOnly and
SameSite=Lax attributes.

The Secure attribute is configurable for
HTTPS deployments.

### Affected Files

- app/session_security.py
- app/__init__.py
- app/routes.py

### Database Changes

New table: server_sessions

### Preliminary Implementation Testing

[Record actual login, logout, session record,
cookie attribute and expiration test results.]

Shortened timeout configuration, if used:

- Inactivity timeout: 10 seconds
- Absolute lifetime: 30 seconds

Normal configuration:

- Inactivity timeout: 15 minutes
- Absolute lifetime: 8 hours

### Verification Tests

T-07 to T-11.

### Implementation Commit

d04d063

### Verification Verdict

Not assessed - formal verification pending.

### Limitations

A stolen active session may remain usable
until expiration or revocation.

Server-side validation introduces additional
database operations.

Expired session records require an appropriate
retention and cleanup policy.

The local HTTP environment does not provide
encrypted transport.

Shortened timeout tests do not constitute
real-time testing of the full timeout periods.

Formal session replay testing remains pending.




------

=======

---

>>>>>>> feature/authorization
## CL-03: Centralised Role-Based Access Control

Security Requirement: SEC-03

<<<<<<< HEAD
Responsible Member:
=======
Responsible Member: Borys
>>>>>>> feature/authorization

### AI-Generated Security Claim

The proposed implementation centralises role
permissions using a reusable permission
decorator and a deny-by-default policy.

Protected routes reject authenticated users
who do not possess the required permission.

Unknown roles and unrecognised permissions
are denied.

### Affected Files

- app/authorization.py
- app/routes.py

### Verification Tests

T-12 to T-16.

### Implementation Commit

2ab1593

### Verification Verdict

Not assessed.

### Limitations

The effectiveness of the permission mechanism
depends on correct integration into protected
routes.

Formal independent verification is required.

---

## CL-04: Object-Level Authorisation

Security Requirement: SEC-04

<<<<<<< HEAD
Responsible Member:
=======
Responsible Member: Borys
>>>>>>> feature/authorization

### AI-Generated Security Claim

The proposed implementation restricts ticket
database queries according to the current
user's role, ownership and assignment.

Ticket operations enforce action-specific
permissions before retrieving protected
ticket records.

Inaccessible and nonexistent tickets return
HTTP 404 where the operation itself is
permitted.

Subsequent requests evaluate current
role and assignment information.

### Affected Files

- app/authorization.py
- app/routes.py

### Verification Tests

T-17 to T-23.

### Implementation Commit

2ab1593

### Verification Verdict

Not assessed.

### Limitations

Formal verification must assess direct
HTTP requests, database state, reassignment
and role changes.

The implementation does not establish
atomic authorisation across concurrent
requests and permission changes.

No claim of complete vulnerability
elimination is made.


-----



---

## CL-05: Security Audit Logging

Security Requirement: SEC-05

Responsible Member:

### AI-Generated Security Claim

The implementation introduces persistent,
structured security audit logging within
SecureDesk.

Security-sensitive events are recorded
in a dedicated SQLite database table.

Recorded events include:

- Successful authentication
- Failed authentication
- Restricted authentication
- Session revocation
- Invalid session rejection
- Unauthorised access attempts
- User role changes
- Ticket assignment and unassignment
- Ticket deletion

Audit records contain timestamps, event types,
outcomes, actor identifiers and affected
resource identifiers where available.

Predefined event types, outcomes and details
reduce the risk of log injection.

Passwords, session tokens, secret keys and
confidential ticket contents are excluded
from the audit record structure.

Administrative and ticket modification events
are committed within the same transaction as
the corresponding business operation.

The audit dashboard is protected by the
centralised role-based access control mechanism.

Only administrators have the audit.view
permission.

No application endpoints are provided for
editing or deleting audit records.

### Affected Files

- app/audit_security.py
- app/__init__.py
- app/routes.py
- app/session_security.py
- app/authorization.py
- app/templates/audit_dashboard.html
- app/templates/admin_dashboard.html
- app/static/css/style.css

### Database Changes

New table: audit_events

### Preliminary Implementation Testing

[Record actual tests, observed results,
tester name and evidence references.]

### Verification Tests

T-24 to T-30.

### Implementation Commit

d27b9e5

### Verification Verdict

Not assessed - formal verification pending.

### Limitations

Audit records are not cryptographically
tamper-evident.

Users with direct database access could
modify or delete records.

Database failures may prevent audit recording.

No automatic retention or archival mechanism
is currently implemented.

Not every application error or security event
is covered by the audit mechanism.

The dashboard displays the latest 200 records.

Audit logging introduces additional database
storage and processing requirements.


----



---

## CL-06: Content Security Policy and XSS Defence

Security Requirement: SEC-06

Responsible Member:

### AI-Generated Security Claim

SecureDesk implements an enforced Content
Security Policy to restrict browser-side
execution of unapproved content.

Scripts and stylesheets are restricted
to same-origin resources.

Inline JavaScript event handlers are blocked.

The policy does not permit unsafe-inline
or unsafe-eval.

Existing inline event handlers have been
replaced with external JavaScript.

Jinja automatic HTML escaping is retained
to protect the rendering of untrusted
ticket titles, descriptions and comments.

The frame-ancestors directive and
X-Frame-Options header provide protection
against clickjacking.

X-Content-Type-Options prevents MIME-type
sniffing.

Additional Referrer-Policy and
Permissions-Policy headers restrict
unnecessary information disclosure
and browser capabilities.

### Affected Files

- app/browser_security.py
- app/__init__.py
- app/static/js/security.js
- app/templates/base.html
- app/templates/view_ticket.html

### Preliminary Implementation Testing

[Record actual tests performed, tester
name, observed results and evidence.]

Testing includes:

- Security response header inspection
- Stored XSS input in ticket titles
- Stored XSS input in descriptions
- Stored XSS input in comments
- Inline script blocking
- Inline event handler blocking
- External JavaScript functionality
- Ticket deletion confirmation
- Existing application functionality

### Verification Tests

T-31 to T-36.

### Implementation Commit

Pending.

### Verification Verdict

Not assessed - formal verification pending.

### Limitations

Content Security Policy is a defence-in-depth
mechanism and does not eliminate every
possible XSS vulnerability.

Same-origin scripts remain trusted.

Incorrect future template modifications
could introduce unsafe output rendering.

Local HTTP hosting does not provide
encrypted transport.

Formal independent verification and
automated security analysis remain pending.
