
# SecureDesk v1 - System Architecture

```mermaid
flowchart TB

    E[Employee]
    A[Support Agent]
    AD[Administrator]

    subgraph Client["Client / Untrusted Browser"]
        B[Web Browser]
        UI[HTML, CSS and JavaScript]
        B --- UI
    end

    E --> B
    A --> B
    AD --> B

    B <-->|Local HTTP and signed cookies| F

    subgraph Server["Trusted Application Boundary"]

        F[Flask Application]

        CSRF[CSRF Protection]
        LS[SEC-01: Login Rate Limiting]
        SS[SEC-02: Session Validation]
        RB[SEC-03: Role-Based Access Control]
        OA[SEC-04: Object-Level Authorisation]
        RT[Application Route Handlers]
        AU[SEC-05: Audit Logging]
        JT[Jinja Template Rendering]
        CSP[SEC-06: Browser Security Headers]
        ORM[SQLAlchemy ORM]

        F --> CSRF
        CSRF --> SS
        SS --> RT
        RT --> LS
        RT --> RB
        RT --> OA
        RT --> AU
        SS --> AU

        RB --> OA
        OA --> ORM
        LS --> ORM
        SS --> ORM
        AU --> ORM
        RT --> ORM

        RT --> JT
        JT --> CSP
        CSP --> F
    end

    subgraph Storage["Persistent Storage"]
        DB[(SQLite Database)]
    end

    ORM <--> DB
```

## Architecture Description

SecureDesk uses a three-tier architecture:

1. Presentation layer: Browser-based HTML,
   CSS and JavaScript interface.

2. Application layer: Flask application,
   security modules, business logic and
   Jinja template rendering.

3. Data layer: SQLite database accessed
   through SQLAlchemy.

## Trust Boundaries

The browser is treated as an untrusted client.

Authentication and authorisation decisions
are enforced within the server-side application.

Database access is mediated through the
application and SQLAlchemy.

The current deployment uses local HTTP
and does not provide encrypted transport.

The diagram represents logical component
relationships rather than every execution path.
