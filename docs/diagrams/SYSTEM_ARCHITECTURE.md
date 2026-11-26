
# Figure 1 - SecureDesk System Architecture

Version: v0-baseline

```mermaid
flowchart TD

    E[Employee]
    A[Support Agent]
    AD[Administrator]

    E --> B
    A --> B
    AD --> B

    B[Web Browser - HTML, CSS and Cookies]

    subgraph SERVER["Local Server Trust Boundary"]

        F[Flask Application]

        R[Application Routes and Business Logic]

        T[Jinja2 Templates]

        subgraph SECURITY["Baseline Security Controls"]
            L[Flask-Login]
            C[Flask-WTF CSRF Protection]
            P[Password Hashing]
            RB[Role and Object Permission Checks]
            V[Input Validation]
        end

        O[SQLAlchemy ORM]

        DB[(SQLite Database)]

        U[Users Table]
        TK[Tickets Table]
        CM[Comments Table]

        S[Environment Secret Key]

        F --> R
        R --> T
        F --> L
        F --> C
        R --> P
        R --> RB
        R --> V

        R --> O
        O <--> DB

        DB --- U
        DB --- TK
        DB --- CM

        S --> F

    end

    B <-->|Local HTTP Requests and Responses| F
```

## Description

SecureDesk uses a three-layer web application
architecture consisting of presentation,
application and persistent storage layers.

Users interact with the Flask application
through a web browser.

The application processes authentication,
ticket management, comments and administrative
operations using server-side business logic.

SQLAlchemy provides access to the SQLite
database containing users, tickets and comments.

Baseline security controls include password
hashing, CSRF protection, authentication,
input validation and authorisation checks.

The Flask secret key is supplied through an
environment variable and excluded from Git.

The application is hosted locally using
127.0.0.1:5001 for authorised academic testing.

The diagram represents logical components
and dependencies rather than the precise
execution order of every HTTP request.
