
import os
from datetime import timedelta

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect

db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()


def create_app():
    app = Flask(__name__)

    # Secret key configuration
    app.config["SECRET_KEY"] = os.environ.get(
        "SECUREDESK_SECRET_KEY"
    )

    if not app.config["SECRET_KEY"]:
        raise RuntimeError(
            "SECUREDESK_SECRET_KEY is not configured."
        )

    # Database configuration
    app.config["SQLALCHEMY_DATABASE_URI"] = (
        "sqlite:///securedesk.db"
    )

    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


    # SEC-02: Secure session configuration

    app.config["SESSION_IDLE_SECONDS"] = 15 * 60

    app.config["SESSION_ABSOLUTE_SECONDS"] = 8 * 60 * 60

    app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(
        hours=8
    )

    app.config["SESSION_REFRESH_EACH_REQUEST"] = False

    app.config["SESSION_COOKIE_HTTPONLY"] = True

    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

    app.config["SESSION_COOKIE_SECURE"] = (
        os.environ.get("SECUREDESK_HTTPS") == "1"
    )


    # Initialise extensions
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    login_manager.login_view = "main.login"

    # Load authenticated users
    from app.models import User

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    from app.session_security import validate_secure_session

    app.before_request(validate_secure_session)

    from app.audit_security import (
        audit_denied_response,
        audit_unauthenticated
    )

    app.after_request(audit_denied_response)

        # SEC-06: Browser security headers

    from app.browser_security import (
        apply_security_headers
    )

    app.after_request(apply_security_headers)

    login_manager.unauthorized_handler(
        audit_unauthenticated
    )
    
    # Register routes
    from app.routes import main
    app.register_blueprint(main)

    # Create database tables
    with app.app_context():
        db.create_all()

    return app
