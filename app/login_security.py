
import hashlib
import secrets
import time

from sqlalchemy import select, func, delete
from werkzeug.security import (
    check_password_hash,
    generate_password_hash,
)

from app import db
from app.models import User


# SEC-01: Login rate limiting configuration

ACCOUNT_LIMIT = 5
IP_LIMIT = 20

WINDOW_SECONDS = 15 * 60
RESTRICTION_SECONDS = 15 * 60


# Used to reduce obvious authentication timing
# differences for nonexistent accounts.

DUMMY_PASSWORD_HASH = generate_password_hash(
    secrets.token_hex(32)
)


# Persistent failed login attempts

class LoginAttempt(db.Model):

    __tablename__ = "login_attempts"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    account_key = db.Column(
        db.String(64),
        nullable=False,
        index=True
    )

    ip_key = db.Column(
        db.String(64),
        nullable=False,
        index=True
    )

    attempted_at = db.Column(
        db.Integer,
        nullable=False,
        index=True
    )


# Persistent temporary restrictions

class LoginRestriction(db.Model):

    __tablename__ = "login_restrictions"

    scope_key = db.Column(
        db.String(80),
        primary_key=True
    )

    blocked_until = db.Column(
        db.Integer,
        nullable=False
    )


# Generate a consistent identifier without
# storing raw submitted emails in the tracker.

def identifier_key(value):

    return hashlib.sha256(
        value.encode("utf-8")
    ).hexdigest()


# Verify credentials and enforce login restrictions.

def authenticate_with_limits(email, password, ip_address):

    email = email.strip().lower()

    account_key = identifier_key(email)
    ip_key = identifier_key(ip_address)

    account_scope = f"account:{account_key}"
    ip_scope = f"ip:{ip_key}"

    attempts = LoginAttempt.__table__
    restrictions = LoginRestriction.__table__
    users = User.__table__

    with db.engine.connect() as connection:

        # SQLite serialises authentication updates
        # to prevent concurrent attempts bypassing
        # the configured thresholds.

        connection.exec_driver_sql("BEGIN IMMEDIATE")

        now = int(time.time())
        cutoff = now - WINDOW_SECONDS

        # Remove expired attempt records.

        connection.execute(
            delete(attempts).where(
                attempts.c.attempted_at <= cutoff
            )
        )

        # Remove expired restrictions.

        connection.execute(
            delete(restrictions).where(
                restrictions.c.blocked_until <= now
            )
        )

        active_restriction = connection.execute(
            select(
                restrictions.c.blocked_until
            ).where(
                restrictions.c.scope_key.in_(
                    [account_scope, ip_scope]
                )
            )
        ).first()

        if active_restriction is not None:

            connection.commit()

            return "restricted", None

        # Retrieve account credentials.

        user = None

        if 0 < len(email) <= 120:

            user = connection.execute(
                select(
                    users.c.id,
                    users.c.password_hash
                ).where(
                    users.c.email == email
                )
            ).first()

        stored_hash = (
            user.password_hash
            if user is not None
            else DUMMY_PASSWORD_HASH
        )

        valid_length = 0 < len(password) <= 128

        password_to_check = (
            password
            if valid_length
            else "invalid-password-length"
        )

        password_valid = check_password_hash(
            stored_hash,
            password_to_check
        )

        if (
            user is not None
            and valid_length
            and password_valid
        ):

            connection.commit()

            return "success", user.id

        # Record unsuccessful authentication.

        connection.execute(
            attempts.insert().values(
                account_key=account_key,
                ip_key=ip_key,
                attempted_at=now
            )
        )

        # Count recent failures for this account.

        account_failures = connection.execute(
            select(func.count())
            .select_from(attempts)
            .where(
                attempts.c.account_key == account_key
            )
        ).scalar_one()

        # Count recent failures from this IP.

        ip_failures = connection.execute(
            select(func.count())
            .select_from(attempts)
            .where(
                attempts.c.ip_key == ip_key
            )
        ).scalar_one()

        # Activate temporary restrictions.

        if account_failures >= ACCOUNT_LIMIT:

            connection.execute(
                restrictions.insert().values(
                    scope_key=account_scope,
                    blocked_until=(
                        now + RESTRICTION_SECONDS
                    )
                )
            )

        if ip_failures >= IP_LIMIT:

            connection.execute(
                restrictions.insert().values(
                    scope_key=ip_scope,
                    blocked_until=(
                        now + RESTRICTION_SECONDS
                    )
                )
            )

        connection.commit()

        return "invalid", None
