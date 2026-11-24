
# SecureDesk

## Project Overview

SecureDesk is an IT Helpdesk and Support Ticket
Management System developed for the DFCS H4013
Application Security CA3 project at TU Dublin.

The project follows a Secure Software Development
Life Cycle (S-SDLC), using generative AI for
application development and security implementation,
with independent human security verification.

## Technology Stack

- Python 3.12
- Flask
- Flask-SQLAlchemy
- Flask-Login
- Flask-WTF
- SQLite
- Jinja2
- HTML and CSS
- Git and GitHub

## User Roles

### Employee

- Register and log in
- Create support tickets
- View, edit and delete own tickets
- Participate in ticket conversations

### Support Agent

- View assigned tickets
- Respond to employee comments
- Update ticket status

### Administrator

- View all users and tickets
- Assign and reassign tickets
- Manage employee and agent roles
- Update ticket status
- Participate in ticket conversations

## Installation (macOS/Linux)

Clone the repository and enter the SecureDesk folder.

Create a virtual environment:

    python3 -m venv .venv

Activate the virtual environment:

    source .venv/bin/activate

Install dependencies:

    python -m pip install -r requirements.txt

Generate a local secret key:

    export SECUREDESK_SECRET_KEY="$(python3 -c 'import secrets; print(secrets.token_hex(32))')"

Start the application:

    python3 run.py

Open the following URL in a web browser:

    http://127.0.0.1:5001

The SQLite database is created automatically
inside the instance directory.

The secret key must be configured again when
using a new terminal session.

## Test Account Setup

Register synthetic employee accounts using
the application registration page.

To provision an initial local administrator,
register an account with the email address
admin1@example.com.

Stop the application and run:

    sqlite3 instance/securedesk.db "UPDATE users SET role='admin' WHERE email='admin1@example.com' AND role='employee';"

Restart the application and log in using
the administrator account.

Additional support agents can be provisioned
through the administrator dashboard.

## Application Versions

- v0-baseline: Functional AI-generated application
- v1-ai-secured: Planned security-hardened application
- v2-remediated: Planned verified and remediated application

## AI Usage

AI-assisted development is documented in:

    docs/AI_USAGE.md

## Scope and Limitations

SecureDesk is an academic application intended
for isolated local development and authorised
security testing using synthetic data.

It is not intended for production deployment.

Baseline security protections do not constitute
a guarantee of application security.
