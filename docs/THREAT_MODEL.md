
# SecureDesk STRIDE Threat Model

## 1. Introduction

This document identifies and evaluates potential
security threats against SecureDesk using the
STRIDE threat modelling methodology.

The analysis is based on the functional v0
application, its architecture, use case diagram
and Level 1 Data Flow Diagram.

The identified threats inform the security
requirements and planned v1 security controls.

Threat identification does not establish that
a vulnerability has been independently confirmed.

## 2. Baseline Reference

Branch: v0-baseline
Tag: v0

Commit:
c6510110761f86e64bf27851b8b2de1d7961ce01

## 3. Methodology

STRIDE categorises threats into:

- Spoofing
- Tampering
- Repudiation
- Information Disclosure
- Denial of Service
- Elevation of Privilege

The analysis considers external actors,
application processes, data stores,
data flows and trust boundaries.

## 4. Assets

| Asset ID | Asset | Security Objective |
|---|---|---|
| AS-01 | User credentials | Confidentiality |
| AS-02 | Session cookies | Confidentiality and integrity |
| AS-03 | User accounts and roles | Integrity |
| AS-04 | Support tickets | Confidentiality and integrity |
| AS-05 | Ticket comments | Confidentiality and integrity |
| AS-06 | Ticket assignments | Integrity |
| AS-07 | SQLite database | Confidentiality, integrity and availability |
| AS-08 | Flask secret key | Confidentiality |
| AS-09 | Planned security audit records | Integrity and accountability |
| AS-10 | Application services | Availability |

## 5. Threat Actors

### Unauthenticated Attacker

An individual without an authenticated account
who attempts to access protected functionality
or compromise user credentials.

### Malicious Employee

An authenticated employee attempting to access
other users' tickets or administrative functions.

### Malicious Support Agent

An authenticated support agent attempting to
access tickets outside their assignment or
perform unauthorised administrative actions.

### Compromised Administrator

An administrator account controlled by an
unauthorised individual.

### Local Attacker

An individual with unauthorised access to
the host computer, application files or
local SQLite database.

## 6. Trust Boundaries

### TB-01: Browser to Application

All incoming HTTP requests, identifiers,
credentials, cookies and user-generated
content must be treated as untrusted.

### TB-02: Application to Database

Database operations are mediated by
server-side application logic and SQLAlchemy.

Direct database access is outside normal
browser-user permissions.

### TB-03: User Privilege Boundary

Employee, support agent and administrator
privileges must remain logically separated.

Authentication alone must not grant access
to every application operation.

### TB-04: Host Environment Boundary

Application files, environment variables
and SQLite storage depend on the security
of the local operating system.

## 7. Risk Assessment Method

Likelihood:

1 - Low: Requires unusual conditions or
significant access.

2 - Medium: Feasible under realistic
application conditions.

3 - High: Easily attempted through exposed
application functionality.

Impact:

1 - Low: Limited effect on application
functionality or data.

2 - Medium: Partial disclosure, modification
or disruption.

3 - High: Account compromise, privilege
escalation, significant data exposure
or loss of availability.

Risk Score = Likelihood x Impact

Risk Classification:

1-2: Low
3-4: Medium
6-9: High

The scores are qualitative group estimates,
not experimentally measured probabilities.

The threat register considers existing v0
protections but does not assume those
protections have been independently verified.

## 8. STRIDE Threat Register

| Threat ID | STRIDE | Threat | DFD Component | Likelihood | Impact | Score | Risk | Treatment |
|---|---|---|---|---|---|---|---|---|
| TH-01 | S | Repeated password guessing | P1 | 3 | 3 | 9 | High | SEC-01 |
| TH-02 | S | Reuse of a revoked or stolen session | P1, TB-01 | 2 | 3 | 6 | High | SEC-02 |
| TH-03 | T | Unauthorised modification or deletion of tickets | P2, D2 | 2 | 3 | 6 | High | SEC-03, SEC-04 |
| TH-04 | R | Denial of responsibility for role or assignment changes | P4, P5 | 3 | 2 | 6 | High | SEC-05 |
| TH-05 | I | Unauthorised access to another user's tickets | P2, D2 | 2 | 3 | 6 | High | SEC-04 |
| TH-06 | D | Repeated login requests consuming resources | P1 | 3 | 2 | 6 | High | SEC-01, partial mitigation |
| TH-07 | E | Employee accessing administrator operations | P4, P5 | 2 | 3 | 6 | High | SEC-03 |
| TH-08 | T, I | Stored cross-site scripting through ticket content | P2, P3 | 2 | 3 | 6 | High | SEC-06 |
| TH-09 | I | Sensitive credentials or tokens exposed through audit records | Planned audit subsystem | 2 | 3 | 6 | High | SEC-05 |
| TH-10 | T, R | Unauthorised modification or forgery of audit records | Planned audit subsystem | 2 | 3 | 6 | High | SEC-05 |
| TH-11 | T | Cross-site request forgery against protected operations | TB-01 | 1 | 3 | 3 | Medium | Existing CSRF control; regression testing |
| TH-12 | T, I | SQL injection through application inputs | P1-P5, D1-D3 | 1 | 3 | 3 | Medium | Existing ORM usage; regression testing |
| TH-13 | I | Disclosure of database files or Flask secret key | TB-04 | 1 | 3 | 3 | Medium | Local isolation and secret management |
| TH-14 | E, I | Previous agent retains access after ticket reassignment | P2, P3, P5 | 2 | 3 | 6 | High | SEC-04 |
| TH-15 | D | Deliberate triggering of account login restrictions | Planned rate limiter | 2 | 2 | 4 | Medium | SEC-01; review lockout limitations |
| TH-16 | T | Clickjacking against authenticated operations | TB-01 | 2 | 2 | 4 | Medium | SEC-06 |

## 9. Threat Analysis

### TH-01: Password Guessing

The baseline login endpoint does not contain
dedicated login rate limiting.

An attacker could attempt multiple combinations
of account identifiers and passwords.

Potential consequences include account compromise
and unauthorised access to support information.

Planned mitigation: SEC-01.

### TH-02: Session Replay

The baseline uses signed browser session cookies.

Without dedicated server-side revocation,
a previously issued cookie may remain usable
under certain conditions after logout.

This possibility requires independent testing.

Planned mitigation: SEC-02.

### TH-03 and TH-07: Unauthorised Operations

The baseline implements role restrictions
within individual routes and helper functions.

Inconsistent enforcement could permit an
authenticated user to perform operations
outside their assigned role.

Planned mitigation: SEC-03 and SEC-04.

### TH-05 and TH-14: Object-Level Access

Ticket identifiers are included in application
URLs and are therefore user-controllable.

The server must evaluate current ownership,
role and assignment information before
allowing access to individual tickets.

Previous permissions must not remain valid
after relevant role or assignment changes.

Planned mitigation: SEC-04.

### TH-04 and TH-10: Accountability

Without dedicated security audit records,
security-sensitive actions may be difficult
to reconstruct.

Persistent audit records can improve
accountability, but their access and
integrity must also be protected.

Planned mitigation: SEC-05.

### TH-08: Cross-Site Scripting

Ticket titles, descriptions and comments
contain user-controlled content.

The baseline uses automatic HTML escaping.

A restrictive Content Security Policy will
provide an additional defensive layer if
unsafe rendering is introduced.

Planned mitigation: SEC-06.

### TH-06 and TH-15: Availability

Repeated authentication requests can consume
application resources.

Rate limiting can reduce some authentication
abuse, but account-based restrictions may
also be deliberately triggered against
legitimate users.

Rate limiting is not a complete defence
against denial-of-service attacks.

Planned mitigation: SEC-01, with documented
availability limitations.

## 10. Requirement Traceability

| Requirement | Associated Threats |
|---|---|
| SEC-01 | TH-01, TH-06, TH-15 |
| SEC-02 | TH-02 |
| SEC-03 | TH-03, TH-07 |
| SEC-04 | TH-03, TH-05, TH-14 |
| SEC-05 | TH-04, TH-09, TH-10 |
| SEC-06 | TH-08, TH-16 |

TH-11 and TH-12 will be assessed through
baseline security regression testing.

TH-13 is managed through local isolation
and configuration controls within the
academic project scope.

## 11. Residual Risks and Scope Limitations

Potential residual risks include:

- Compromise of the host operating system.
- Direct access to local database files.
- Exposure of the Flask secret key.
- Abuse of legitimately granted privileges.
- Compromise of administrator credentials.
- Distributed denial-of-service attacks.
- Unknown third-party dependency vulnerabilities.
- Rate limiting being used to disrupt
  legitimate user access.

The application uses local HTTP rather than
HTTPS. Encrypted transport is required
for an appropriate production deployment.

Application-level audit protection cannot
guarantee that someone with direct database
access cannot alter audit records.

These risks must be reconsidered after
v1 implementation and independent verification.