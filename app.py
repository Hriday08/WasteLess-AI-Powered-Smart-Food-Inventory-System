from datetime import date

from flask import Flask, render_template
from flask_login import (
    LoginManager,
    login_required,
    current_user
)

from config import Config
from extensions import db

from models import (
    User,
    InventoryItem,
    ExpiryLog,
    WasteLog,
    Recipe
)

from routes.auth import auth
from routes.inventory import inventory
from routes.analytics import analytics
from routes.recipes import recipes


# --------------------------------------------------
# Flask Login
# --------------------------------------------------

login_manager = LoginManager()


# --------------------------------------------------
# Application Factory
# --------------------------------------------------

def create_app():

    app = Flask(__name__)

    # Load configuration
    app.config.from_object(Config)

    # Connect SQLAlchemy to MySQL
    db.init_app(app)

    # --------------------------------------------------
    # Register Blueprints
    # --------------------------------------------------

    app.register_blueprint(auth)
    app.register_blueprint(inventory)
    app.register_blueprint(analytics)
    app.register_blueprint(recipes)

    # --------------------------------------------------
    # Flask-Login Configuration
    # --------------------------------------------------

    login_manager.init_app(app)

    # If a user tries to access a protected page
    # without logging in, send them to login.
    login_manager.login_view = "auth.login"

    @login_manager.user_loader
    def load_user(user_id):

        return db.session.get(
            User,
            int(user_id)
        )

    # --------------------------------------------------
    # Home
    # --------------------------------------------------

    @app.route("/")
    def home():

        return render_template(
            "home.html"
        )

    # --------------------------------------------------
    # Dashboard
    # --------------------------------------------------

    @app.route("/dashboard")
    @login_required
    def dashboard():

        # Get only the current user's food
        items = InventoryItem.query.filter_by(
            user_id=current_user.id
        ).all()

        today = date.today()

        # ----------------------------------------------
        # Inventory statistics
        # ----------------------------------------------

        total_items = len(items)

        safe_items = 0
        expiring_items = 0
        expired_items = 0

        # ----------------------------------------------
        # Calculate expiry status
        # ----------------------------------------------

        for item in items:

            if not item.expiry_date:
                continue

            days_remaining = (
                item.expiry_date - today
            ).days

            if days_remaining < 0:

                expired_items += 1

            elif days_remaining <= 3:

                expiring_items += 1

            else:

                safe_items += 1

        # ----------------------------------------------
        # Items needing attention
        # ----------------------------------------------

        attention_items = []

        for item in items:

            if not item.expiry_date:
                continue

            days_remaining = (
                item.expiry_date - today
            ).days

            if days_remaining <= 3:

                attention_items.append(item)

        # ----------------------------------------------
        # Dashboard
        # ----------------------------------------------

        return render_template(
            "dashboard.html",

            total_items=total_items,

            safe_items=safe_items,

            expiring_items=expiring_items,

            expired_items=expired_items,

            attention_items=attention_items,

            today=today
        )

    # --------------------------------------------------
    # Return Flask application
    # --------------------------------------------------

    return app


# ------------------------------------------------------
# Create application
# ------------------------------------------------------

app = create_app()


# ------------------------------------------------------
# Run application
# ------------------------------------------------------

if __name__ == "__main__":

    with app.app_context():

        try:

            db.session.execute(
                db.text("SELECT 1")
            )

            print()
            print("====================================")
            print(" WasteLess")
            print(" MySQL connection successful!")
            print("====================================")
            print()

        except Exception as e:

            print()
            print("====================================")
            print(" WasteLess")
            print(" MySQL connection failed!")
            print("====================================")
            print()

            print(e)

    app.run(
        debug=True
    )