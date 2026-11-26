
# Figure 2 - SecureDesk Use Case Diagram

Version: v0-baseline

```mermaid
flowchart LR

    E["«actor» Employee"]
    A["«actor» Support Agent"]
    AD["«actor» Administrator"]

    subgraph SYSTEM["SecureDesk System"]

        UC1([Register Account])
        UC2([Log In])
        UC3([Log Out])
        UC4([View Dashboard])
        UC5([Create Ticket])
        UC6([View Authorised Tickets])
        UC7([Edit Own Ticket])
        UC8([Delete Own Ticket])
        UC9([Post Comments])
        UC10([Update Ticket Status])
        UC11([View All Users and Tickets])
        UC12([Assign or Reassign Tickets])
        UC13([Manage Employee and Agent Roles])

    end

    E --- UC1
    E --- UC2
    E --- UC3
    E --- UC4
    E --- UC5
    E --- UC6
    E --- UC7
    E --- UC8
    E --- UC9

    A --- UC2
    A --- UC3
    A --- UC4
    A --- UC6
    A --- UC9
    A --- UC10

    AD --- UC2
    AD --- UC3
    AD --- UC4
    AD --- UC6
    AD --- UC9
    AD --- UC10
    AD --- UC11
    AD --- UC12
    AD --- UC13
```

## Actor Descriptions

### Employee

An employee registers an account, authenticates
and manages their own IT support tickets.

Employees may create, view, edit and delete
their own tickets and participate in ticket
conversations.

### Support Agent

A support agent handles assigned tickets,
communicates with employees and updates
ticket statuses.

Access is limited to assigned tickets.

### Administrator

An administrator oversees all users and
support tickets.

Administrators manage employee and agent
roles, assign tickets, update ticket statuses
and participate in ticket conversations.

## Access Restrictions

Users must authenticate before accessing
protected functionality.

Authorisation is enforced by the server.

Administrator accounts are provisioned locally
and cannot be created through public registration
or application role management.

Role changes are subject to the ticket
consistency restrictions implemented in v0.

Employees who own tickets cannot be promoted
to support agents.

Support agents with assigned tickets cannot
be demoted until their tickets are unassigned.

## Diagram Notation

This diagram uses Mermaid to represent
UML-style actors, use cases, associations
and the system boundary.
