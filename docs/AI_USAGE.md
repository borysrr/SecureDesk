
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

Pending.
