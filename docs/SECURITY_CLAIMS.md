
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

## CL-03: Centralised Role-Based Access Control

Security Requirement: SEC-03

Responsible Member:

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

Responsible Member:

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
