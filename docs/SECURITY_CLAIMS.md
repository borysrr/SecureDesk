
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

## CL-03: Centralised Role-Based Access Control

Security Requirement: SEC-03

Responsible Member: Borys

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

Pending.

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

Responsible Member: Borys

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

Pending.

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
