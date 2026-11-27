
# SecureDesk - AI Usage Record

## AI-001: Initial Application Development

Date: 24 November 2026

AI Tool: ChatGPT

Model: GPT-6.2

Development Stage: v0 - Baseline

### Purpose

Generate the initial project structure and
functional Flask homepage for SecureDesk.

### AI-Generated Output

- Flask application factory
- Homepage route
- Application entry point
- Base HTML template
- Homepage HTML template
- CSS stylesheet
- Development environment instructions

### Affected Files

- app/__init__.py
- app/routes.py
- app/templates/base.html
- app/templates/index.html
- app/static/css/style.css
- run.py
- requirements.txt
- .gitignore

### Independent Human Verification

- Created the project structure locally.
- Installed Python dependencies.
- Corrected misplaced project files.
- Executed the Flask application locally.
- Visited http://127.0.0.1:5000.
- Observed successful homepage rendering.
- Observed HTTP 200 responses for the homepage
  and CSS stylesheet.

### Limitations

Only the homepage has been implemented.
Database functionality, authentication, user roles
and ticket management are not yet implemented.

No security controls have been independently
verified at this stage.

### Associated Git Commit

7dbf389



--------------------------------------------





---

## AI-002: Database Implementation

Date: 24 November 2026
AI Tool: ChatGPT
Model: GPT-6.2
Development Stage: v0 - Baseline

### Purpose

Implement persistent SQLite storage using Flask-SQLAlchemy
for the SecureDesk application.

### AI-Generated Output

- SQLite database configuration
- User database model
- Ticket database model
- Comment database model
- Primary and foreign key definitions
- Automatic table creation

### Affected Files

- app/__init__.py
- app/models.py

### Independent Human Verification

- Executed the Flask application locally.
- Confirmed securedesk.db was created.
- Inspected database tables using SQLite.
- Confirmed the existence of users, tickets and comments.
- Inspected the users table schema.
- Confirmed primary key and unique constraints
  were defined in the schema.

### Limitations

Authentication and ticket management are not yet
implemented. Runtime security enforcement has not
been independently verified.

### Associated Git Commit

7dbf389



---------------




---

## AI-003: Authentication Implementation

Date: 24 November 2026
AI Tool: ChatGPT
Model: GPT-6.2
Development Stage: v0 - Baseline

### Purpose

Implement user registration, authentication,
logout, session handling and an employee dashboard.

### AI-Generated Output

- Flask-Login configuration
- Flask-WTF CSRF protection
- Environment-based secret key configuration
- UserMixin integration
- Registration route
- Login and logout routes
- Password hashing and password verification
- Authenticated dashboard
- Registration and login templates
- Navigation and CSS styling

### Affected Files

- app/__init__.py
- app/models.py
- app/routes.py
- app/templates/base.html
- app/templates/register.html
- app/templates/login.html
- app/templates/dashboard.html
- app/static/css/style.css
- requirements.txt

### Independent Human Verification

[Record the actual results of the registration,
login, logout, incorrect password, dashboard
access and database inspection tests.]

### Limitations

Advanced authentication hardening, login rate
limiting and explicit session expiration have
not yet been implemented.

Dedicated security verification remains pending.

### Associated Git Commit

25c0bd2


--------------



---

## AI-004: Ticket Creation Implementation

Date: 24 November 2026
AI Tool: ChatGPT
Model: GPT-6.2
Development Stage: v0 - Baseline

### Purpose

Implement support ticket creation and display
tickets on the authenticated employee dashboard.

### AI-Generated Output

- Ticket creation route
- Employee-specific ticket database query
- Ticket input validation
- Ticket creation form
- Updated dashboard
- Ticket table and priority styling

### Affected Files

- app/routes.py
- app/templates/create_ticket.html
- app/templates/dashboard.html
- app/static/css/style.css

### Independent Human Verification

[Record actual ticket creation, dashboard,
database persistence and ownership test results.]

### Limitations

Ticket viewing, editing, deletion, comments
and support agent functionality are not yet
implemented at this milestone.

Formal security verification remains pending.

### Associated Git Commit

22d8899



-------





---

## AI-005: Ticket CRUD Implementation

Date: 24 November 2026
AI Tool: ChatGPT
Model: GPT-6.2
Development Stage: v0 - Baseline

### Purpose

Implement ticket viewing, editing and deletion
to complete the ticket CRUD functionality.

### AI-Generated Output

- Ticket ownership helper function
- Ticket viewing route
- Ticket editing route
- Ticket deletion route
- Server-side ownership checks
- Ticket details and editing templates
- Dashboard ticket links
- CSS styling

### Affected Files

- app/routes.py
- app/templates/dashboard.html
- app/templates/view_ticket.html
- app/templates/edit_ticket.html
- app/static/css/style.css

### Independent Human Verification

[Insert actual results of viewing, editing,
deletion, ownership and database tests.]

### Limitations

Support agent access, administrator functionality
and ticket communication are not yet implemented.

Formal security verification remains pending.

### Associated Git Commit

bc3ba8c



---------




---

## AI-006: Ticket Comment Implementation

Date: 24 November 2026
AI Tool: ChatGPT
Model: GPT-6.2
Development Stage: v0 - Baseline

### Purpose

Implement communication within support tickets.

### AI-Generated Output

- Comment submission route
- Database query retrieving comments and authors
- Comment input validation
- Ticket conversation interface
- Comment form and CSS styling
- Ticket ownership and author identity checks

### Affected Files

- app/routes.py
- app/templates/view_ticket.html
- app/static/css/style.css

### Independent Human Verification

- Submitted three comments through the application.
- Confirmed comments appeared in the conversation.
- Observed the correct username and timestamps.

[Add any other tests you personally completed.]

### Limitations

Support agent access and administrator functionality
have not yet been implemented.

Formal security verification remains pending.

### Associated Git Commit

5215d58



------




---

## AI-007: Support Agent Implementation

Date: 24 November 2026
AI Tool: ChatGPT
Model: GPT-6.2
Development Stage: v0 - Baseline

### Purpose

Implement support agent functionality and
role-based ticket access within SecureDesk.

### AI-Generated Output

- Role-specific dashboard queries
- Ticket access permission helper
- Support agent dashboard
- Ticket status update route
- Agent commenting functionality
- Role-specific interface controls
- Local test account provisioning instructions

### Affected Files

- app/routes.py
- app/templates/dashboard.html
- app/templates/view_ticket.html
- app/static/css/style.css

### Independent Human Verification

[Insert actual results from the support agent
login, ticket assignment, commenting, status
updates and access-control tests.]

### Limitations

Administrator functionality and dedicated
security hardening remain pending.

Test agent accounts and ticket assignments
were provisioned through local SQLite commands.

### Associated Git Commit

d963e4a

--------



---

## AI-008: Administrator Functionality

Date: 24 November 2026
AI Tool: ChatGPT
Model: GPT-6.2
Development Stage: v0 - Baseline

### Purpose

Implement administrator functionality to complete
the three-role SecureDesk application.

### AI-Generated Output

- Administrator dashboard route
- Administrator permission helper
- Ticket assignment and reassignment route
- User role management route
- Updated ticket access permissions
- Administrator dashboard template
- Ticket assignment interface
- Administrator CSS styling
- Local administrator provisioning instructions

### Affected Files

- app/routes.py
- app/templates/admin_dashboard.html
- app/templates/view_ticket.html
- app/static/css/style.css

### Independent Human Verification

[Record actual administrator login, ticket
assignment, role management and access-control
test results.]

### Limitations

The application contains baseline security
protections, but dedicated security hardening
and formal independent verification remain
pending.

### Associated Git Commit

d982bba


---

## AI-009: Baseline Finalisation

Date: 24 November 2026
AI Tool: ChatGPT
Model: GPT-6.2
Development Stage: v0 - Baseline

### Purpose

Finalise the functional baseline application,
installation documentation and acceptance testing.

### AI-Generated Output

- README installation instructions
- Dependency documentation generation script
- Functional acceptance testing checklist
- Evidence organisation structure
- Development port change from 5000 to 5001

### Affected Files

- README.md
- run.py
- docs/DEPENDENCIES.md
- docs/V0_FUNCTIONAL_TESTS.md

### Independent Human Verification

[Record actual testing results and checks performed.]

### Limitations

The exact cause of the port 5000 access error
was not independently confirmed.

Formal security hardening and independent
security verification remain pending.

### Associated Git Commit

4fee2ce


-------


---

## AI-010: Security Requirements Definition

Date: 24 November 2026
AI Tool: ChatGPT
Model: GPT-6.2
Development Stage: Requirements and Design

### Purpose

Define measurable security requirements for
the transition from v0 to v1.

### AI-Generated Output

- Six proposed security user stories
- Associated security threats
- Measurable acceptance criteria
- Proposed group responsibilities
- Role permission matrix
- Security verification objectives

### Affected Files

- docs/SECURITY_REQUIREMENTS.md

### Independent Human Verification

Pending group review.

Record the requirements reviewed, changes
made and agreed responsibilities here.

### Limitations

The proposed requirements describe intended
security behaviour. They do not establish
that any security control has been implemented
or independently verified.

### Associated Git Commit

2a94a26


-------




---

## AI-011: Architecture and System Design

Date: 26 November 2026
AI Tool: ChatGPT
Model: GPT-6.2
Development Stage: Requirements and Design

### Purpose

Document the SecureDesk baseline architecture,
system actors, business processes, data flows,
trust boundaries and application attack surface.

### AI-Generated Output

- System architecture diagram
- UML-style use case diagram
- Level 1 Data Flow Diagram
- Architecture documentation
- Trust boundary identification
- Critical business flow description
- Initial attack surface identification

### Affected Files

- docs/ARCHITECTURE.md
- docs/diagrams/SYSTEM_ARCHITECTURE.md
- docs/diagrams/USE_CASE_DIAGRAM.md
- docs/diagrams/DFD_LEVEL_1.md

### Independent Human Verification

Pending.

Compare the diagrams against the v0 source
code, database models and application routes.

Confirm that the depicted roles, components
and data flows match the actual implementation.

Check that the Mermaid diagrams render
correctly on GitHub.

Record any corrections following group review.

### Limitations

The diagrams represent the baseline application
and do not establish the effectiveness of
its security mechanisms.

Planned v1 controls have not yet been implemented.

The diagrams use Mermaid to represent logical
architecture, use cases and data flows.

### Associated Git Commit

3525ecc


--------



---

## AI-012: Threat Modelling and Verification Planning

Date: 26 November 2026
AI Tool: ChatGPT
Model: GPT-6.2
Development Stage: Requirements and Design

### Purpose

Identify security threats against SecureDesk
and establish an independent security
verification plan before v1 implementation.

### AI-Generated Output

- STRIDE threat model
- Asset identification
- Threat actor identification
- Trust boundary analysis
- Qualitative risk assessment methodology
- Threat register
- Requirement traceability
- Manual security verification plan
- Automated testing plan
- Regression testing plan
- Security claim documentation template
- Security findings documentation template

### Affected Files

- docs/THREAT_MODEL.md
- docs/VERIFICATION_PLAN.md
- docs/SECURITY_CLAIMS.md
- docs/SECURITY_FINDINGS.md

### Reference Material

Microsoft Threat Modeling Tool threats.

OWASP Threat Modeling Cheat Sheet.

### Independent Human Verification

Pending group review.

Review the proposed threats, risk scores,
security test cases and requirement mappings
against the actual application.

Record agreed changes and group responsibilities.

### Limitations

Threat scores represent proposed qualitative
risk estimates.

Identified threats do not constitute
confirmed vulnerabilities.

The verification plan has not been executed.

No security claims have been independently
verified during this activity.

### Associated Git Commit

530159b

--------





---

## AI-013: Centralised Authorisation Implementation

Date: 26 November 2026
AI Tool: ChatGPT
Model: GPT-6.2
Development Stage: v1 - Security Implementation

### Purpose

Implement SEC-03 and SEC-04 to strengthen
role-based and object-level authorisation
within SecureDesk.

### AI-Generated Output

- Centralised role permission mapping
- Deny-by-default permission enforcement
- Reusable permission decorator
- Permission-scoped database queries
- Action-specific ticket authorisation
- Integration into protected routes
- Consistent object-level denial responses
- Preliminary functional testing checklist
- AI security claims CL-03 and CL-04

### Affected Files

- app/authorization.py
- app/routes.py
- docs/SECURITY_CLAIMS.md

### Independent Human Verification

[Record actual compilation checks, route
checks, functional tests and code review.]

### Limitations

Initial functional checks do not constitute
complete independent security verification.

Formal direct HTTP testing and automated
security analysis remain pending.

Concurrent authorisation and permission
changes have not been fully assessed.

### Associated Git Commit

2ab1593

---

## AI-014: Login Rate Limiting Implementation

Date: 26 November 2026
AI Tool: ChatGPT
Model: GPT-6.2
Development Stage: v1 - Security Implementation

### Purpose

Implement SEC-01 to protect SecureDesk
against repeated password-guessing attempts.

### AI-Generated Output

- Account-based login rate limiting
- Source-IP-based login rate limiting
- Persistent failed login attempt tracking
- Temporary authentication restrictions
- Automatic restriction expiration
- Expired record cleanup
- Dummy password hashing
- Generic authentication error handling
- HTTP 429 responses
- Preliminary testing instructions
- AI security claim CL-01

### Affected Files

- app/login_security.py
- app/routes.py
- docs/SECURITY_CLAIMS.md

### Database Changes

Two additional database tables:

- login_attempts
- login_restrictions

### Independent Human Verification

[Record the actual checks performed,
tester name and observed results.]

### Limitations

Formal independent security verification
remains pending.

Account lockout abuse, shared IP addresses,
authentication timing differences and
concurrent database performance require
further consideration.

### Associated Git Commit

3b55fba


------



---

## AI-015: Secure Session Management Implementation

Date: 26 November 2026
AI Tool: ChatGPT
Model: GPT-6.2
Development Stage: v1 - Security Implementation

### Purpose

Implement SEC-02 to strengthen authenticated
session handling and reduce session replay risks.

### AI-Generated Output

- Persistent server-side session model
- Cryptographically random session identifiers
- Session identifier hashing
- Session creation and rotation
- Server-side session validation
- Inactivity expiration
- Absolute session expiration
- Logout revocation
- Explicit cookie security configuration
- Flask request validation integration
- Login and logout route modifications
- Preliminary testing instructions
- AI security claim CL-02

### Affected Files

- app/session_security.py
- app/__init__.py
- app/routes.py
- docs/SECURITY_CLAIMS.md

### Database Changes

New database table:

server_sessions

### Independent Human Verification

[Record actual tests performed, tester
name and observed results.]

Where shortened session timeouts were used,
record their exact configuration.

### Limitations

Formal session replay verification and
automated security analysis remain pending.

Local HTTP hosting does not provide
encrypted transport.

Concurrent requests, session record retention
and database performance require further
consideration.

### Associated Git Commit

d04d063

------




---

## AI-016: Security Audit Logging Implementation

Date: 26 November 2026
AI Tool: ChatGPT
Model: GPT-6.2
Development Stage: v1 - Security Implementation

### Purpose

Implement SEC-05 to provide persistent security
event recording and administrative accountability
within SecureDesk.

### AI-Generated Output

- Persistent audit event database model
- Allowlisted event types and outcomes
- Structured audit record validation
- Authentication event logging
- Session revocation and rejection logging
- Access denial logging
- User role change logging
- Ticket assignment logging
- Ticket deletion logging
- Transactional audit recording
- Administrator-only audit permission
- Read-only audit dashboard
- HTML template and CSS styling
- Preliminary testing instructions
- AI security claim CL-05

### Affected Files

- app/audit_security.py
- app/__init__.py
- app/routes.py
- app/session_security.py
- app/authorization.py
- app/templates/audit_dashboard.html
- app/templates/admin_dashboard.html
- app/static/css/style.css
- docs/SECURITY_CLAIMS.md

### Database Changes

New database table:

audit_events

### Independent Human Verification

[Record actual checks performed, tester
name, observed results and evidence.]

### Limitations

Formal independent security verification
and automated security analysis remain pending.

Audit records are not cryptographically
tamper-evident.

Direct database access, storage exhaustion,
database failures and record retention
require further consideration.

### Associated Git Commit

d27b9e5


------



---

## AI-017: Content Security Policy and XSS Defence

Date: 26 November 2026
AI Tool: ChatGPT
Model: GPT-6.2
Development Stage: v1 - Security Implementation


### Purpose

Implement SEC-06 to strengthen browser-side
security and reduce cross-site scripting
and clickjacking risks.

### AI-Generated Output

- Browser security Python module
- Enforced Content Security Policy
- Same-origin resource restrictions
- Inline script restrictions
- Inline event handler restrictions
- Clickjacking protection
- MIME-type sniffing protection
- Referrer-Policy configuration
- Permissions-Policy configuration
- External JavaScript event handling
- Template security modifications
- XSS testing instructions
- CSP enforcement testing instructions
- Functional regression testing instructions
- AI security claim CL-06

### Affected Files

- app/browser_security.py
- app/__init__.py
- app/static/js/security.js
- app/templates/base.html
- app/templates/view_ticket.html
- docs/SECURITY_CLAIMS.md

### Independent Human Verification

[Record actual checks performed, tester
name, observed results and evidence.]

### Limitations

CSP does not replace secure output rendering.

Same-origin JavaScript remains trusted.

Formal independent security verification
and automated security analysis remain pending.

The application currently operates within
a local HTTP testing environment.

### Associated Git Commit

3fb8366


-----




---

## AI-018: v1 Architecture Documentation

Date: 26 November 2026
AI Tool: ChatGPT
Model: GPT-6.2
Development Stage: v1 - Final Integration

### Purpose

Update the SecureDesk architecture documentation
to reflect the six implemented security controls
before preserving the v1 application.

### AI-Generated Output

- Updated system architecture diagram
- Updated use case diagram
- Updated Level 1 Data Flow Diagram
- Security component descriptions
- Database evolution documentation
- Security architecture limitations
- Version preservation instructions

### Affected Files

- docs/ARCHITECTURE.md
- docs/diagrams/v1-system-architecture.md
- docs/diagrams/v1-use-case.md
- docs/diagrams/v1-dfd-level-1.md

### Human Review

[Record the group member who compared
the diagrams against the actual source code,
and any corrections made.]

### Limitations

The diagrams represent logical architecture
and selected security relationships.

The AI-generated architecture documentation
does not constitute independent security
verification.

### Associated Git Commit

b9bd9ea

## AI-019 — v2 Server Version Disclosure Remediation

- Date: 27 November 2026
- AI tool: ChatGPT
- Model: GPT-6.2
- Purpose: Remediate confirmed security finding F-01.
- Application version: v2
- Branch: feature/v2-remediation

### Representative Prompt

"Give me exact cmd so I dont do it wrong or in the wrong place."

### AI-Generated Output

AI recommended implementing a custom Werkzeug request
handler that overrides version_string() to prevent
disclosure of Werkzeug and Python version information.
AI also provided implementation and retesting commands.

### Affected File

- run.py

### Associated Commit

5d31df93417b241900fb8af70cf749f2a73ea378

### Independent Human Verification

The group member implemented the suggested remediation
and inspected the changes using git diff.

Python syntax validation completed without errors.

The HTTP response header was independently tested using:

curl -sI http://127.0.0.1:5001/ | grep -i '^Server:'

Before remediation:
Server: Werkzeug/3.1.9 Python/3.12.0

After remediation:
Server: SecureDesk

### Outcome

PASS — Server software version information was no
longer disclosed in the tested HTTP response header.

### Limitations

The remediation applies to the local application
server and does not replace production deployment
security requirements.
