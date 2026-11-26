
from app.audit_security import (
    AuditEvent,
    record_audit
)

from app.login_security import authenticate_with_limits

from app.session_security import (
    start_secure_session,
    revoke_current_session
)

from app.authorization import (
    permission_required,
    ticket_scope,
    get_ticket_for_action
)

from flask import (
    Blueprint, render_template, request,
    redirect, url_for, flash
)

from flask_login import (
    login_user, logout_user,
    login_required, current_user
)

from werkzeug.security import (
    generate_password_hash, check_password_hash
)

from sqlalchemy.exc import IntegrityError

from app import db
from flask import abort
from app.models import User, Ticket, Comment
from sqlalchemy import delete


main = Blueprint("main", __name__)


# Homepage
@main.route("/")
def index():
    return render_template("index.html")


# User registration
@main.route("/register", methods=["GET", "POST"])
def register():

    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not username or len(username) > 80:
            flash("Enter a valid username.")
            return render_template("register.html")

        if "@" not in email or len(email) > 120:
            flash("Enter a valid email address.")
            return render_template("register.html")

        if not 12 <= len(password) <= 128:
            flash("Password must contain 12 to 128 characters.")
            return render_template("register.html")

        user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password),
            role="employee"
        )

        try:
            db.session.add(user)
            db.session.commit()

        except IntegrityError:
            db.session.rollback()
            flash("Username or email already exists.")
            return render_template("register.html")

        flash("Registration successful. Please log in.")

        return redirect(url_for("main.login"))

    return render_template("register.html")


# User login

@main.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:

        return redirect(
            url_for("main.dashboard")
        )

    if request.method == "POST":

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get(
            "password", ""
        )

        ip_address = (
            request.remote_addr or "unknown"
        )

        result, user_id = authenticate_with_limits(
            email,
            password,
            ip_address
        )

        if result == "restricted":

            record_audit(
                "login",
                "restricted"
            )

            db.session.commit()

            flash(
                "Too many login attempts. "
                "Please try again later."
            )

            return render_template(
                "login.html"
            ), 429

        if result == "success":

            user = db.session.get(
            User, user_id
            )

            if user is not None:

                if start_secure_session(user):

                    flash("Login successful.")

                    return redirect(
                        url_for("main.dashboard")
                    )

        record_audit(
            "login",
            "failed"
        )

        db.session.commit()

        flash("Invalid email or password.")

    return render_template("login.html")



# User dashboard


@main.route("/dashboard")
@login_required
@permission_required("dashboard.view")
def dashboard():

    if current_user.role == "admin":

        return redirect(
            url_for("main.admin_dashboard")
        )

    query = ticket_scope("ticket.view")

    tickets = db.session.execute(
        query.order_by(Ticket.created_at.desc())
    ).scalars().all()

    return render_template(
        "dashboard.html",
        tickets=tickets
    )


# User logout

@main.route("/logout", methods=["POST"])
@login_required
def logout():

    revoke_current_session()

    flash("You have been logged out.")

    return redirect(
        url_for("main.login")
    )



# Create a support ticket
@main.route("/tickets/create", methods=["GET", "POST"])
@login_required
@permission_required("ticket.create")
def create_ticket():

    if request.method == "POST":

        title = request.form.get("title", "").strip()

        description = request.form.get(
            "description", ""
        ).strip()

        priority = request.form.get(
            "priority", "Medium"
        )

        if not title or len(title) > 150:
            flash("Enter a valid ticket title.")
            return render_template("create_ticket.html")

        if not description or len(description) > 5000:
            flash("Enter a valid ticket description.")
            return render_template("create_ticket.html")

        if priority not in ["Low", "Medium", "High"]:
            flash("Invalid ticket priority.")
            return render_template("create_ticket.html")

        ticket = Ticket(
            title=title,
            description=description,
            priority=priority,
            status="Open",
            created_by=current_user.id
        )

        db.session.add(ticket)
        db.session.commit()

        flash("Support ticket created successfully.")

        return redirect(url_for("main.dashboard"))

    return render_template("create_ticket.html")


# View ticket details

@main.route("/tickets/<int:ticket_id>")
@login_required
@permission_required("ticket.view")
def view_ticket(ticket_id):

    ticket = get_ticket_for_action(
    ticket_id, "ticket.view"
    )

    comments = db.session.execute(
        db.select(Comment, User.username)
        .join(User, Comment.user_id == User.id)
        .where(Comment.ticket_id == ticket.id)
        .order_by(Comment.created_at.asc(), Comment.id.asc())
    ).all()

    agents = []

    if current_user.role == "admin":

        agents = db.session.execute(
            db.select(User)
            .filter_by(role="agent")
            .order_by(User.username)
        ).scalars().all()

    return render_template(
        "view_ticket.html",
        ticket=ticket,
        comments=comments,
        agents=agents
    )



# Edit a support ticket
@main.route(
    "/tickets/<int:ticket_id>/edit",
    methods=["GET", "POST"]
)
@login_required
@permission_required("ticket.edit")
def edit_ticket(ticket_id):

    ticket = get_ticket_for_action(
    ticket_id, "ticket.edit"
    )

    if request.method == "POST":

        title = request.form.get("title", "").strip()

        description = request.form.get(
            "description", ""
        ).strip()

        priority = request.form.get("priority", "Medium")

        if not title or len(title) > 150:
            flash("Enter a valid ticket title.")
            return render_template(
                "edit_ticket.html", ticket=ticket
            )

        if not description or len(description) > 5000:
            flash("Enter a valid description.")
            return render_template(
                "edit_ticket.html", ticket=ticket
            )

        if priority not in ["Low", "Medium", "High"]:
            flash("Invalid ticket priority.")
            return render_template(
                "edit_ticket.html", ticket=ticket
            )

        ticket.title = title
        ticket.description = description
        ticket.priority = priority

        db.session.commit()

        flash("Ticket updated successfully.")

        return redirect(
            url_for("main.view_ticket", ticket_id=ticket.id)
        )

    return render_template(
        "edit_ticket.html",
        ticket=ticket
    )


# Delete a support ticket
@main.route(
    "/tickets/<int:ticket_id>/delete",
    methods=["POST"]
)
@login_required
@permission_required("ticket.delete")
def delete_ticket(ticket_id):

    ticket = get_ticket_for_action(
    ticket_id, "ticket.delete"
    )

    # Remove associated comments first
    db.session.execute(
        delete(Comment).where(
            Comment.ticket_id == ticket.id
        )
    )

    record_audit(
        "ticket_deleted",
        "success",
        actor_id=current_user.id,
        resource_type="ticket",
        resource_id=ticket.id
    )

    db.session.delete(ticket)
    db.session.commit()

    flash("Ticket deleted successfully.")

    return redirect(url_for("main.dashboard"))


# Add a comment to a support ticket
@main.route(
    "/tickets/<int:ticket_id>/comments",
    methods=["POST"]
)
@login_required
@permission_required("ticket.comment")
def add_comment(ticket_id):

    ticket = get_ticket_for_action(
    ticket_id, "ticket.comment"
    )

    content = request.form.get("content", "").strip()

    if not content or len(content) > 2000:

        flash("Comment must contain 1 to 2000 characters.")

        return redirect(
            url_for("main.view_ticket", ticket_id=ticket.id)
        )

    comment = Comment(
        ticket_id=ticket.id,
        user_id=current_user.id,
        content=content
    )

    db.session.add(comment)
    db.session.commit()

    flash("Comment added successfully.")

    return redirect(
        url_for("main.view_ticket", ticket_id=ticket.id)
    )


# Update ticket status
@main.route(
    "/tickets/<int:ticket_id>/status",
    methods=["POST"]
)
@login_required
@permission_required("ticket.status")
def update_status(ticket_id):

    ticket = get_ticket_for_action(
    ticket_id, "ticket.status"
    )

    status = request.form.get("status", "")

    allowed_statuses = [
        "Open",
        "In Progress",
        "Resolved"
    ]

    if status not in allowed_statuses:
        flash("Invalid ticket status.")

        return redirect(
            url_for("main.view_ticket",
                    ticket_id=ticket.id)
        )

    ticket.status = status

    db.session.commit()

    flash("Ticket status updated successfully.")

    return redirect(
        url_for("main.view_ticket",
                ticket_id=ticket.id)
    )

# Administrator dashboard
@main.route("/admin")
@login_required
@permission_required("admin.dashboard")
def admin_dashboard():

    tickets = db.session.execute(
    ticket_scope("ticket.view")
    .order_by(Ticket.created_at.desc())
    ).scalars().all()

    users = db.session.execute(
        db.select(User)
        .order_by(User.username)
    ).scalars().all()

    user_names = {
        user.id: user.username for user in users
    }

    return render_template(
        "admin_dashboard.html",
        tickets=tickets,
        users=users,
        user_names=user_names
    )


# Assign or unassign a support ticket
@main.route(
    "/admin/tickets/<int:ticket_id>/assign",
    methods=["POST"]
)
@login_required
@permission_required("ticket.assign")
def assign_ticket(ticket_id):

    ticket = get_ticket_for_action(
        ticket_id, "ticket.assign"
    )

    agent_id = request.form.get("agent_id", "")

    if agent_id == "":

        ticket.assigned_to = None

    else:

        try:
            agent_id = int(agent_id)

        except ValueError:
            abort(400)

        if not 0 < agent_id <= 2**63 - 1:
            abort(400)

        agent = db.session.get(User, agent_id)

        if not agent or agent.role != "agent":
            flash("Select a valid support agent.")

            return redirect(
                url_for("main.view_ticket",
                        ticket_id=ticket.id)
            )

        ticket.assigned_to = agent.id

        record_audit(
        "ticket_assignment",
        "success",
        actor_id=current_user.id,
        resource_type="ticket",
        resource_id=ticket.id,
        related_user_id=ticket.assigned_to,
        detail=(
            "assigned"
            if ticket.assigned_to is not None
            else "unassigned"
        )
    )

    db.session.commit()

    flash("Ticket assignment updated successfully.")

    return redirect(
        url_for("main.view_ticket",
                ticket_id=ticket.id)
    )


# Manage employee and agent roles
@main.route(
    "/admin/users/<int:user_id>/role",
    methods=["POST"]
)
@login_required
@permission_required("user.manage_roles")
def update_user_role(user_id):

    if not 0 < user_id <= 2**63 - 1:
        abort(404)

    user = db.get_or_404(User, user_id)

    new_role = request.form.get("role", "")

    if user.role not in ["employee", "agent"]:
        abort(403)

    if new_role not in ["employee", "agent"]:
        abort(400)

    if user.role == new_role:

        flash("User role is unchanged.")

        return redirect(
            url_for("main.admin_dashboard")
        )

    if new_role == "agent":

        owned_ticket = db.session.execute(
            db.select(Ticket.id)
            .where(Ticket.created_by == user.id)
            .limit(1)
        ).scalar_one_or_none()

        if owned_ticket is not None:

            flash(
                "Cannot promote a user who owns tickets."
            )

            return redirect(
                url_for("main.admin_dashboard")
            )

    if new_role == "employee":

        assigned_ticket = db.session.execute(
            db.select(Ticket.id)
            .where(Ticket.assigned_to == user.id)
            .limit(1)
        ).scalar_one_or_none()

        if assigned_ticket is not None:

            flash(
                "Unassign the user's tickets before "
                "changing their role."
            )

            return redirect(
                url_for("main.admin_dashboard")
            )

    old_role = user.role

    user.role = new_role

    if old_role != new_role:

        record_audit(
            "role_change",
            "success",
            actor_id=current_user.id,
            resource_type="user",
            resource_id=user.id,
            detail=f"{old_role}_to_{new_role}"
        )

    db.session.commit()

    flash("User role updated successfully.")

    return redirect(url_for("main.admin_dashboard"))


# SEC-05: Administrator-only audit dashboard

@main.route("/admin/audit")
@login_required
@permission_required("audit.view")
def audit_dashboard():

    events = db.session.execute(
        db.select(AuditEvent)
        .order_by(AuditEvent.id.desc())
        .limit(200)
    ).scalars().all()

    return render_template(
        "audit_dashboard.html",
        events=events
    )

