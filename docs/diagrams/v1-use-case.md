
# SecureDesk v1 - Use Case Diagram

```mermaid
flowchart LR

    E[Employee]
    A[Support Agent]
    AD[Administrator]

    subgraph SD["SecureDesk System"]

        UC1([Register Employee Account])
        UC2([Authenticate])
        UC3([Logout])
        UC4([Create Ticket])
        UC5([View Own Tickets])
        UC6([Edit Own Ticket])
        UC7([Delete Own Ticket])
        UC8([Add Authorised Comment])
        UC9([View Assigned Tickets])
        UC10([Update Ticket Status])
        UC11([View All Tickets])
        UC12([Assign or Unassign Tickets])
        UC13([Manage User Roles])
        UC14([View Security Audit Logs])

        S1([Apply Login Rate Limiting])
        S2([Validate Server-Side Session])
        S3([Enforce Role Permissions])
        S4([Enforce Object Permissions])
        S5([Record Security Audit Events])
        S6([Apply Browser Security Policy])

    end

    E --- UC1
    E --- UC2
    E --- UC3
    E --- UC4
    E --- UC5
    E --- UC6
    E --- UC7
    E --- UC8

    A --- UC2
    A --- UC3
    A --- UC8
    A --- UC9
    A --- UC10

    AD --- UC2
    AD --- UC3
    AD --- UC8
    AD --- UC10
    AD --- UC11
    AD --- UC12
    AD --- UC13
    AD --- UC14

    UC2 -.-> S1
    UC2 -.-> S5
    UC3 -.-> S5
    UC5 -.-> S4
    UC6 -.-> S4
    UC7 -.-> S4
    UC7 -.-> S5
    UC9 -.-> S4
    UC12 -.-> S5
    UC13 -.-> S5
    UC14 -.-> S3
```

## Security Constraints

All protected business operations require
a valid authenticated session.

Role-based permissions restrict the
operations available to each actor.

Object-level authorisation restricts
ticket access according to ownership
and assignment.

Selected security-sensitive operations
produce persistent audit records.

Browser security headers apply to
application responses.

This Mermaid diagram represents system
actors, use cases and selected security
dependencies. It is not strict UML notation.
