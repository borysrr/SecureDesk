
import hashlib
import secrets
import time

from flask import (
    current_app,
    session,
    request,
    redirect,
    url_for,
    flash,
)

from flask_login import (
    current_user,
    login_user,
    logout_user,
)

from app import db
from app.audit_security import record_audit


# SEC-02: Persistent server-side sessions

class ServerSession(db.Model):

    __tablename__ = "server_sessions"

    token_hash = db.Column(
        db.String(64),
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    created_at = db.Column(
        db.Integer,
        nullable=False
    )

    last_seen_at = db.Column(
        db.Integer,
        nullable=False
    )

    revoked_at = db.Column(
        db.Integer,
        nullable=True
    )


# Hash session identifiers before database storage.

def hash_session_token(token):

    return hashlib.sha256(
        token.encode("utf-8")
    ).hexdigest()


# Create a new authenticated session.

def start_secure_session(user):

    session.clear()

    if not login_user(user, remember=False):
        return False

    token = secrets.token_hex(32)

    now = int(time.time())

    record = ServerSession(
        token_hash=hash_session_token(token),
        user_id=user.id,
        created_at=now,
        last_seen_at=now,
        revoked_at=None
    )

    try:

        db.session.add(record)

        record_audit(
            "login",
            "success",
            actor_id=user.id,
            resource_type="user",
            resource_id=user.id
        )

        db.session.commit()

    except Exception:

        db.session.rollback()
        session.clear()
        logout_user()
        raise

    session["auth_session"] = token
    session.permanent = True

    return True


# Revoke the currently authenticated session.


def revoke_current_session():

    token = session.get("auth_session")

    if (
        current_user.is_authenticated
        and isinstance(token, str)
        and len(token) == 64
    ):

        table = ServerSession.__table__

        result = db.session.execute(
            table.update()
            .where(
                table.c.token_hash ==
                hash_session_token(token),

                table.c.user_id ==
                current_user.id,

                table.c.revoked_at.is_(None)
            )
            .values(
                revoked_at=int(time.time())
            )
        )

        if result.rowcount == 1:

            record_audit(
                "session_revoked",
                "success",
                actor_id=current_user.id,
                resource_type="session"
            )

        db.session.commit()

    session.clear()
    logout_user()



# Clear an invalid browser session.


def reject_invalid_session():

    actor_id = (
        current_user.id
        if current_user.is_authenticated
        else None
    )

    record_audit(
        "session_rejected",
        "denied",
        actor_id=actor_id,
        resource_type="session"
    )

    db.session.commit()

    session.clear()
    logout_user()

    flash(
        "Your session has expired or is invalid. "
        "Please log in again."
    )

    return redirect(url_for("main.login"))



# Validate authenticated requests before
# allowing application functionality.

def validate_secure_session():

    if request.endpoint == "static":
        return None

    if not current_user.is_authenticated:
        return None

    token = session.get("auth_session")

    if not isinstance(token, str):
        return reject_invalid_session()

    if len(token) != 64:
        return reject_invalid_session()

    now = int(time.time())

    idle_timeout = current_app.config[
        "SESSION_IDLE_SECONDS"
    ]

    absolute_timeout = current_app.config[
        "SESSION_ABSOLUTE_SECONDS"
    ]

    table = ServerSession.__table__

    # Validate and update activity in one
    # conditional database operation.

    result = db.session.execute(
        table.update()
        .where(
            table.c.token_hash ==
            hash_session_token(token),

            table.c.user_id ==
            current_user.id,

            table.c.revoked_at.is_(None),

            table.c.last_seen_at >
            now - idle_timeout,

            table.c.created_at >
            now - absolute_timeout
        )
        .values(
            last_seen_at=now
        )
    )

    valid_session = result.rowcount == 1

    db.session.commit()

    if not valid_session:
        return reject_invalid_session()

    return None
