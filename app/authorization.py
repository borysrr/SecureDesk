
from functools import wraps

from flask import abort
from flask_login import current_user

from app import db
from app.models import Ticket


# SEC-03: Centralised role permissions
ROLE_PERMISSIONS = {
    "employee": frozenset({
        "dashboard.view",
        "ticket.create",
        "ticket.view",
        "ticket.edit",
        "ticket.delete",
        "ticket.comment",
    }),

    "agent": frozenset({
        "dashboard.view",
        "ticket.view",
        "ticket.comment",
        "ticket.status",
    }),

        "admin": frozenset({
        "dashboard.view",
        "admin.dashboard",
        "ticket.view",
        "ticket.comment",
        "ticket.status",
        "ticket.assign",
        "user.manage_roles",
        "audit.view",
    }),
}


# Enforce permissions using a deny-by-default policy
def require_permission(permission):

    if not current_user.is_authenticated:
        abort(401)

    role = current_user.role

    allowed_permissions = ROLE_PERMISSIONS.get(
        role, frozenset()
    )

    if permission not in allowed_permissions:
        abort(403)

    return role


# Reusable route permission decorator
def permission_required(permission):

    def decorator(function):

        @wraps(function)
        def wrapper(*args, **kwargs):

            require_permission(permission)

            return function(*args, **kwargs)

        return wrapper

    return decorator


# SEC-04: Action-specific ticket authorisation
TICKET_OBJECT_ACTIONS = frozenset({
    "ticket.view",
    "ticket.edit",
    "ticket.delete",
    "ticket.comment",
    "ticket.status",
    "ticket.assign",
})


# Restrict database queries to authorised tickets
def ticket_scope(action):

    if action not in TICKET_OBJECT_ACTIONS:
        abort(403)

    role = require_permission(action)

    query = db.select(Ticket)

    if role == "employee":

        return query.where(
            Ticket.created_by == current_user.id
        )

    if role == "agent":

        return query.where(
            Ticket.assigned_to == current_user.id
        )

    if role == "admin":

        return query

    abort(403)


# Retrieve a ticket only when access is permitted
def get_ticket_for_action(ticket_id, action):

    query = ticket_scope(action)

    if not 0 < ticket_id <= 2**63 - 1:
        abort(404)

    query = query.where(
        Ticket.id == ticket_id
    )

    ticket = db.session.execute(
        query
    ).scalar_one_or_none()

    if ticket is None:
        abort(404)

    return ticket
