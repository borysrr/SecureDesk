
# SecureDesk Architecture and Design

## 1. System Overview

SecureDesk is a role-based IT Helpdesk and
Support Ticket Management System developed
for the DFCS H4013 Application Security
CA3 project at TU Dublin.

The application supports employees, support
agents and administrators through a locally
hosted web interface.

## 2. Baseline Version

Branch: v0-baseline

Tag: v0

Commit:
c6510110761f86e64bf27851b8b2de1d7961ce01

## 3. Architecture Layers

### Presentation Layer

Technologies:
- HTML
- CSS
- Jinja2 templates

Responsible for displaying application
pages, forms, dashboards and ticket data.

### Application Layer

Technologies:
- Python
- Flask
- Flask-Login
- Flask-WTF

Responsible for authentication, session
handling, ticket management, administrative
operations and security enforcement.

### Data Layer

Technologies:
- Flask-SQLAlchemy
- SQLite

Responsible for persistent storage and
database operations.

## 4. Application Components

| Component | Responsibility |
|---|---|
| run.py | Application entry point |
| app/__init__.py | Flask configuration and extension initialisation |
| app/models.py | Database models |
| app/routes.py | Business logic and access restrictions |
| app/templates/ | User interface templates |
| app/static/ | Static application resources |
| instance/securedesk.db | Persistent local database |

## 5. Architecture Diagrams

### Figure 1 - System Architecture

[View System Architecture](diagrams/SYSTEM_ARCHITECTURE.md)

### Figure 2 - Use Case Diagram

[View Use Case Diagram](diagrams/USE_CASE_DIAGRAM.md)

### Figure 3 - Level 1 Data Flow Diagram

[View Level 1 DFD](diagrams/DFD_LEVEL_1.md)

## 6. Critical Business Flow

1. An employee registers and authenticates.
2. The employee creates a support ticket.
3. An administrator assigns the ticket.
4. The support agent views the assigned ticket.
5. The support agent responds and updates its status.
6. The employee reviews the response and resolution.

Each operation must be restricted according
to the application's access control policy.

## 7. Security Architecture

The v0 baseline includes:

- Password hashing
- Authentication
- Signed session cookies
- CSRF protection
- Role-based access restrictions
- Object ownership and assignment checks
- Input validation
- ORM-based database access
- Automatic HTML escaping
- Environment-based secret management

These mechanisms are present in the baseline
implementation but have not yet undergone
formal independent security verification.

## 8. Trust Boundaries and Attack Surface

The primary trust boundary is between
the browser and server-side application.

Relevant attack surfaces include:

- Registration and login forms
- Session cookies
- Ticket creation and editing forms
- Ticket identifiers in HTTP requests
- Comment submission
- Ticket status updates
- Administrative role management
- Ticket assignment operations

These interfaces will be assessed through
the threat modelling and verification phases.

## 9. Planned v1 Security Improvements

SEC-01: Login rate limiting.

SEC-02: Server-side session expiration
and revocation.

SEC-03: Centralised role-based access control.

SEC-04: Action-specific object authorisation.

SEC-05: Persistent security audit logging.

SEC-06: Content Security Policy and browser
security headers.

These are planned requirements, not claims
of implemented or verified functionality.

## 10. Deployment Scope

The application is hosted locally at:

http://127.0.0.1:5001

Only synthetic test accounts and data are used.

Production deployment and third-party
security testing are outside the project scope.

Local HTTP is acceptable within the isolated
academic testing environment but does not
provide encrypted transport. A production
deployment would require HTTPS and additional
deployment security controls.

-----



---

## v1 Security Architecture

The v1 application extends the functional
v0 baseline with six AI-assisted security
implementations.

### Implemented Security Components

| Requirement | Component | Purpose |
|---|---|---|
| SEC-01 | login_security.py | Persistent login rate limiting |
| SEC-02 | session_security.py | Session validation and revocation |
| SEC-03 | authorization.py | Centralised role permissions |
| SEC-04 | authorization.py | Object-level access restrictions |
| SEC-05 | audit_security.py | Persistent security audit logging |
| SEC-06 | browser_security.py | Browser security headers and CSP |

### Updated Architecture Diagrams

- [v1 System Architecture](diagrams/v1-system-architecture.md)
- [v1 Use Case Diagram](diagrams/v1-use-case.md)
- [v1 Level 1 DFD](diagrams/v1-dfd-level-1.md)

### Database Evolution

The v0 database contained three tables:

- users
- tickets
- comments

The v1 implementation introduces:

- login_attempts
- login_restrictions
- server_sessions
- audit_events

### Security Design Limitations

The application is hosted locally using HTTP.

Audit records are not cryptographically
tamper-evident.

SQLite is used for persistent storage,
with potential concurrency and scalability
limitations.

Content Security Policy provides
defence-in-depth rather than complete
protection against all XSS vulnerabilities.

The effectiveness of all six security
implementations remains subject to
independent verification.

### Version Preservation

The original v0 functional baseline remains
preserved separately.

The integrated v1 implementation will be
preserved before formal security verification
and remediation.
