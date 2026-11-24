
# SecureDesk - AI Usage Record

## AI-001: Initial Application Development

Date: 24 November 2026

AI Tool: ChatGPT

Model: GPT-6.2

Development Stage: v0 - Baseline

Responsible Member: [Your name]

### Purpose

Generate the initial project structure and
functional Flask homepage for SecureDesk.

### Representative Prompt

"Okay thats done. We will go with this idea.
Now help us create it first. Step by step."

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
Responsible Member: [Your name]

### Purpose

Implement persistent SQLite storage using Flask-SQLAlchemy
for the SecureDesk application.

### Representative Prompt

Continuation of the request to develop SecureDesk
from scratch, step by step.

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
Responsible Member: [Your name]

### Purpose

Implement user registration, authentication,
logout, session handling and an employee dashboard.

### Representative Prompt

Continuation of the step-by-step development
of the SecureDesk application, focusing on
registration and authentication.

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
Responsible Member: [Your name]

### Purpose

Implement support ticket creation and display
tickets on the authenticated employee dashboard.

### Representative Prompt

Continuation of the SecureDesk development,
focusing on ticket creation and management.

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
Responsible Member: [Your name]

### Purpose

Implement ticket viewing, editing and deletion
to complete the ticket CRUD functionality.

### Representative Prompt

Continuation of SecureDesk development following
successful implementation of ticket creation.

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
Responsible Member: [Your name]

### Purpose

Implement communication within support tickets.

### Representative Prompt

Continuation of SecureDesk development following
successful implementation of ticket CRUD operations.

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
Responsible Member: [Your name]

### Purpose

Implement support agent functionality and
role-based ticket access within SecureDesk.

### Representative Prompt

Continuation of SecureDesk development following
successful implementation of ticket comments.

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
Responsible Member: [Your name]

### Purpose

Implement administrator functionality to complete
the three-role SecureDesk application.

### Representative Prompt

Continuation of SecureDesk development following
successful implementation of support agent
functionality.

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
Responsible Member: [Your name]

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

Pending.
