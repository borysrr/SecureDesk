
from datetime import datetime, timezone

from flask import request, redirect, url_for, flash
from flask_login import current_user

from app import db


# SEC-05: Persistent security audit records

class AuditEvent(db.Model):

    __tablename__ = "audit_events"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
        index=True
    )

    event_type = db.Column(
        db.String(40),
        nullable=False,
        index=True
    )

    outcome = db.Column(
        db.String(20),
        nullable=False
    )

    actor_id = db.Column(
        db.Integer,
        nullable=True
    )

    resource_type = db.Column(
        db.String(20),
        nullable=True
    )

    resource_id = db.Column(
        db.Integer,
        nullable=True
    )

    related_user_id = db.Column(
        db.Integer,
        nullable=True
    )

    detail = db.Column(
        db.String(40),
        nullable=True
    )


# Only recognised event types and outcomes
# can be recorded.

ALLOWED_EVENTS = {
    "login": {"success", "failed", "restricted"},
    "session_revoked": {"success"},
    "session_rejected": {"denied"},
    "access_denied": {"denied", "authentication_required"},
    "resource_unavailable": {"denied_or_missing"},
    "role_change": {"success"},
    "ticket_assignment": {"success"},
    "ticket_deleted": {"success"},
}


ALLOWED_RESOURCES = {
    None,
    "ticket",
    "user",
    "session",
    "admin",
    "audit",
    "dashboard",
}


ALLOWED_DETAILS = {
    None,
    "assigned",
    "unassigned",
    "employee_to_agent",
    "agent_to_employee",
}


# Restrict identifiers to valid integer values.

def safe_identifier(value):

    if isinstance(value, int):

        if 0 < value <= 2**63 - 1:
            return value

    return None


# Create a structured audit record.
# The caller controls the database commit.

def record_audit(
    event_type,
    outcome,
    actor_id=None,
    resource_type=None,
    resource_id=None,
    related_user_id=None,
    detail=None
):

    if outcome not in ALLOWED_EVENTS.get(
        event_type, set()
    ):
        raise ValueError("Invalid audit event.")

    if resource_type not in ALLOWED_RESOURCES:
        raise ValueError("Invalid audit resource.")

    if detail not in ALLOWED_DETAILS:
        raise ValueError("Invalid audit detail.")

    event = AuditEvent(
        event_type=event_type,
        outcome=outcome,
        actor_id=safe_identifier(actor_id),
        resource_type=resource_type,
        resource_id=safe_identifier(resource_id),
        related_user_id=safe_identifier(
            related_user_id
        ),
        detail=detail
    )

    db.session.add(event)


# Determine the resource associated with
# an access denial without logging raw URLs.

def request_resource():

    endpoint = request.endpoint

    ticket_endpoints = {
        "main.view_ticket",
        "main.edit_ticket",
        "main.delete_ticket",
        "main.add_comment",
        "main.update_status",
        "main.assign_ticket",
        "main.create_ticket",
    }

    arguments = request.view_args or {}

    if endpoint in ticket_endpoints:

        return (
            "ticket",
            arguments.get("ticket_id")
        )

    if endpoint == "main.update_user_role":

        return (
            "user",
            arguments.get("user_id")
        )

    resources = {
        "main.admin_dashboard": "admin",
        "main.audit_dashboard": "audit",
        "main.dashboard": "dashboard",
        "main.logout": "session",
    }

    return resources.get(endpoint), None


# Record requests rejected by access controls.

def audit_denied_response(response):

    if response.status_code not in (403, 404):
        return response

    resource_type, resource_id = request_resource()

    # Ignore unrelated missing pages.

    if (
        response.status_code == 404
        and resource_type not in ("ticket", "user")
    ):
        return response

    actor_id = (
        current_user.id
        if current_user.is_authenticated
        else None
    )

    # Discard any unfinished business transaction
    # before recording the denial.

    db.session.rollback()

    if response.status_code == 403:

        event_type = "access_denied"
        outcome = "denied"

    else:

        event_type = "resource_unavailable"
        outcome = "denied_or_missing"

    record_audit(
        event_type,
        outcome,
        actor_id=actor_id,
        resource_type=resource_type,
        resource_id=resource_id
    )

    db.session.commit()

    return response


# Record unauthenticated requests to
# login-required application routes.

def audit_unauthenticated():

    resource_type, resource_id = request_resource()

    record_audit(
        "access_denied",
        "authentication_required",
        resource_type=resource_type,
        resource_id=resource_id
    )

    db.session.commit()

    flash("Please log in to access this page.")

    return redirect(url_for("main.login"))
