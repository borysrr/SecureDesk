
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
        return redirect(url_for("main.dashboard"))

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = db.session.execute(
            db.select(User).filter_by(email=email)
        ).scalar_one_or_none()

        if user and check_password_hash(
            user.password_hash, password
        ):
            login_user(user)
            return redirect(url_for("main.dashboard"))

        flash("Invalid email or password.")

    return render_template("login.html")


# User dashboard


@main.route("/dashboard")
@login_required
def dashboard():

    if current_user.role == "employee":

        tickets = db.session.execute(
            db.select(Ticket)
            .filter_by(created_by=current_user.id)
            .order_by(Ticket.created_at.desc())
        ).scalars().all()

    elif current_user.role == "agent":

        tickets = db.session.execute(
            db.select(Ticket)
            .filter_by(assigned_to=current_user.id)
            .order_by(Ticket.created_at.desc())
        ).scalars().all()

    else:
        abort(403)

    return render_template(
        "dashboard.html",
        tickets=tickets
    )


# User logout
@main.route("/logout", methods=["POST"])
@login_required
def logout():

    logout_user()

    flash("You have been logged out.")

    return redirect(url_for("main.login"))


# Create a support ticket
@main.route("/tickets/create", methods=["GET", "POST"])
@login_required
def create_ticket():

    if current_user.role != "employee":
        abort(403)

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


# Retrieve an employee's own ticket
def get_owned_ticket(ticket_id):

    ticket = db.get_or_404(Ticket, ticket_id)

    if current_user.role != "employee":
        abort(403)

    if ticket.created_by != current_user.id:
        abort(403)

    return ticket


# Check whether a user can access a ticket
def get_accessible_ticket(ticket_id):

    ticket = db.get_or_404(Ticket, ticket_id)

    if current_user.role == "employee":
        if ticket.created_by == current_user.id:
            return ticket

    elif current_user.role == "agent":
        if ticket.assigned_to == current_user.id:
            return ticket

    abort(403)



# View ticket details

@main.route("/tickets/<int:ticket_id>")
@login_required
def view_ticket(ticket_id):

    ticket = get_accessible_ticket(ticket_id)

    comments = db.session.execute(
        db.select(Comment, User.username)
        .join(User, Comment.user_id == User.id)
        .where(Comment.ticket_id == ticket.id)
        .order_by(Comment.created_at.asc(), Comment.id.asc())
    ).all()

    return render_template(
        "view_ticket.html",
        ticket=ticket,
        comments=comments
    )



# Edit a support ticket
@main.route(
    "/tickets/<int:ticket_id>/edit",
    methods=["GET", "POST"]
)
@login_required
def edit_ticket(ticket_id):

    ticket = get_owned_ticket(ticket_id)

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
def delete_ticket(ticket_id):

    ticket = get_owned_ticket(ticket_id)

    # Remove associated comments first
    db.session.execute(
        delete(Comment).where(
            Comment.ticket_id == ticket.id
        )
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
def add_comment(ticket_id):

    ticket = get_accessible_ticket(ticket_id)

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
def update_status(ticket_id):

    if current_user.role != "agent":
        abort(403)

    ticket = get_accessible_ticket(ticket_id)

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

