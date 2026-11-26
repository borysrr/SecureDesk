
# SecureDesk v1 - Level 1 Data Flow Diagram

```mermaid
flowchart TB

    E[Employee]
    A[Support Agent]
    AD[Administrator]

    subgraph Application["SecureDesk Application Boundary"]

        P1([1.0 Authentication and Registration])
        P2([2.0 Session Management])
        P3([3.0 Authorisation])
        P4([4.0 Ticket and Comment Management])
        P5([5.0 User and Assignment Administration])
        P6([6.0 Security Audit Logging])
        P7([7.0 Secure Response Rendering])

        D1[(D1 Users)]
        D2[(D2 Tickets)]
        D3[(D3 Comments)]
        D4[(D4 Login Attempts)]
        D5[(D5 Login Restrictions)]
        D6[(D6 Server Sessions)]
        D7[(D7 Audit Events)]

        P1 <-->|Account details and hashes| D1
        P1 <-->|Attempt records| D4
        P1 <-->|Restriction records| D5

        P1 -->|Authenticated user| P2

        P2 <-->|Session state| D6
        P2 -->|Validated identity| P3

        P3 <-->|Current roles| D1
        P3 <-->|Ownership and assignment| D2

        P3 -->|Authorised ticket operation| P4
        P3 -->|Authorised admin operation| P5
        P3 -->|Authorised audit request| P6

        P4 <-->|Ticket records| D2
        P4 <-->|Comment records| D3

        P5 <-->|User role records| D1
        P5 <-->|Assignment records| D2

        P1 -->|Authentication events| P6
        P2 -->|Session events| P6
        P3 -->|Access denials| P6
        P4 -->|Deletion events| P6
        P5 -->|Administrative events| P6

        P6 <-->|Structured audit records| D7

        P1 -->|Authentication result| P7
        P2 -->|Session rejection| P7
        P3 -->|Access denial| P7
        P4 -->|Ticket response data| P7
        P5 -->|Administrative response| P7
        P6 -->|Authorised audit data| P7

    end

    E -->|Registration and credentials| P1
    A -->|Credentials| P1
    AD -->|Credentials| P1

    E -->|Session cookie and ticket request| P2
    A -->|Session cookie and assigned ticket request| P2
    AD -->|Session cookie and admin request| P2

    P7 -->|Escaped HTML and security headers| E
    P7 -->|Escaped HTML and security headers| A
    P7 -->|Escaped HTML and security headers| AD
```

## Data Stores

- D1: users
- D2: tickets
- D3: comments
- D4: login_attempts
- D5: login_restrictions
- D6: server_sessions
- D7: audit_events

All seven logical data stores are implemented
as tables within the SQLite database.

## Sensitive Data Handling

Passwords are processed during authentication
and stored as password hashes.

Server-side session identifiers are stored
as SHA-256 hashes.

Audit records exclude passwords, session
tokens, secret keys and full ticket contents.

Access to ticket data and security audit
records is controlled by server-side
authorisation.

Untrusted HTML content is escaped during
template rendering.

Security response headers restrict browser
content execution.
