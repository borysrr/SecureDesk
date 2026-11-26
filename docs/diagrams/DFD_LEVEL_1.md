
# Figure 3 - SecureDesk Level 1 Data Flow Diagram

Version: v0-baseline

```mermaid
flowchart LR

    E[Employee]
    A[Support Agent]
    AD[Administrator]

    subgraph APP["SecureDesk Application Trust Boundary"]

        P1(["1.0 Registration and Authentication"])
        P2(["2.0 Ticket Management"])
        P3(["3.0 Comment Management"])
        P4(["4.0 User Role Management"])
        P5(["5.0 Assignment and Status Management"])

        D1[(D1 Users)]
        D2[(D2 Tickets)]
        D3[(D3 Comments)]

        P1 -->|Registration data and password hash| D1
        D1 -->|Account records and password hashes| P1

        D1 -->|User identifiers and current roles| P2
        D2 -->|Ticket records| P2
        P2 -->|Ticket creation, updates and deletion| D2
        D3 -->|Ticket comments| P2
        P2 -->|Delete comments for deleted ticket| D3

        D1 -->|User and role information| P3
        D2 -->|Ticket owner and assignment| P3
        P3 -->|New comment and author ID| D3

        D1 -->|User accounts and roles| P4
        D2 -->|Ownership and assignment information| P4
        P4 -->|Updated user role| D1

        D1 -->|Agent identities and roles| P5
        D2 -->|Current ticket and assignment| P5
        P5 -->|Updated assignment or status| D2

    end

    E -->|Registration, login and logout requests| P1
    A -->|Login and logout requests| P1
    AD -->|Login and logout requests| P1

    P1 -->|Authentication result and session cookie| E
    P1 -->|Authentication result and session cookie| A
    P1 -->|Authentication result and session cookie| AD

    E -->|Session cookie and ticket requests| P2
    P2 -->|Own ticket records and operation results| E

    A -->|Session cookie and assigned ticket requests| P2
    P2 -->|Assigned ticket records| A

    AD -->|Session cookie and ticket queries| P2
    P2 -->|All ticket records| AD

    E -->|Session cookie and comment content| P3
    A -->|Session cookie and comment content| P3
    AD -->|Session cookie and comment content| P3

    P3 -->|Comment submission result| E
    P3 -->|Comment submission result| A
    P3 -->|Comment submission result| AD

    AD -->|Session cookie and role management request| P4
    P4 -->|User records and role change result| AD

    A -->|Session cookie and status update| P5
    P5 -->|Status update result| A

    AD -->|Session cookie and assignment or status update| P5
    P5 -->|Assignment or status update result| AD
```

## External Entities

- Employee
- Support Agent
- Administrator

## Processes

### 1.0 Registration and Authentication

Processes account registration, login and logout.
Validates credentials and manages authenticated
browser sessions.

### 2.0 Ticket Management

Processes dashboard queries and ticket
creation, viewing, editing and deletion.

Ticket access is restricted according to
the current role, ownership and assignment.

### 3.0 Comment Management

Processes comments associated with authorised
support tickets.

### 4.0 User Role Management

Processes administrator requests to manage
employee and agent roles.

### 5.0 Assignment and Status Management

Processes administrator ticket assignments
and authorised ticket status changes.

## Data Stores

D1: User accounts, email addresses,
password hashes and roles.

D2: Support ticket descriptions, priorities,
statuses, ownership and agent assignments.

D3: Ticket comments, author identifiers
and timestamps.

These are logical stores implemented as
tables within the same SQLite database.

## Trust Boundary

The primary trust boundary exists between
the user's browser and the server-side
application.

Incoming credentials, identifiers, session
cookies and user-generated content must
be treated as untrusted.

Protected processes must validate authentication,
authorisation and relevant input before
accessing or modifying stored data.

The ORM and local database are within the
server-side environment. The database is
not directly exposed to browser users.

State-changing browser requests also carry
CSRF tokens, omitted from individual diagram
labels for readability.

The initial administrator is provisioned
through a trusted local operator procedure,
outside normal browser-based data flows.

The v0 application uses signed browser
session cookies rather than a dedicated
server-side session database.

## Scope

This diagram describes the functional v0
baseline. Planned v1 security controls and
additional storage will be documented after
implementation.

The diagram represents logical data flows
rather than individual SQL statements.
