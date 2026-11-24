Final v0 acceptance tests

Authentication

Register a new employee
Reject duplicate registration
Log in with correct credentials
Reject incorrect credentials
Log out
Reject unauthenticated dashboard access


Employee functionality

Create a ticket
View ticket details
Edit a ticket
Delete a temporary ticket
Post comments
Reject access to another employee's ticket


Support agent functionality

View assigned tickets
Post a response
Update ticket status
Reject access to unassigned tickets
Reject employee-only ticket editing


Administrator functionality

View all users and tickets
Assign and reassign tickets
Unassign tickets
Manage employee and agent roles
Reject invalid role changes
Reject non-administrator access


Application consistency

Database persists after restarting Flask
All three roles can complete their normal workflow
Application runs using README instructions
Database and secret keys are excluded from Git
