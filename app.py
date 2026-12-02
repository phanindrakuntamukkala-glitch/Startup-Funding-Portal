
from flask import (
    Flask, render_template, request,
    redirect, url_for, flash, session
)
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from datetime import datetime

from models import db, User, Startup, Scheme, Application
from utils.recommender import get_recommendations


# ==========================================
# FLASK CONFIGURATION
# ==========================================

app = Flask(__name__)

app.config["SECRET_KEY"] = "startup-portal-secret-key-change-this"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///startup_portal.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


# ==========================================
# LOGIN REQUIRED DECORATOR
# ==========================================

def login_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):

        if "user_id" not in session:
            flash("Please login first.", "warning")
            return redirect(url_for("login"))

        return func(*args, **kwargs)

    return wrapper


# ==========================================
# HOME PAGE
# ==========================================

@app.route("/")
def home():

    return render_template("index.html")


# ==========================================
# USER REGISTRATION
# ==========================================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        role = request.form.get("role", "founder")

        if not name or not email or not password:
            flash("Please fill in all required fields.", "danger")
            return redirect(url_for("register"))

        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            flash("Email already registered.", "danger")
            return redirect(url_for("register"))

        hashed_password = generate_password_hash(password)

        new_user = User(
            name=name,
            email=email,
            password=hashed_password,
            role=role
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Registration successful! Please login.", "success")

        return redirect(url_for("login"))

    return render_template("register.html")


# ==========================================
# USER LOGIN
# ==========================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):

            session.clear()
            session["user_id"] = user.id
            session["user_name"] = user.name
            session["user_role"] = user.role

            flash("Login successful!", "success")

            return redirect(url_for("dashboard"))

        flash("Invalid email or password.", "danger")

    return render_template("login.html")


# ==========================================
# USER LOGOUT
# ==========================================

@app.route("/logout")
def logout():

    session.clear()

    flash("You have been logged out.", "info")

    return redirect(url_for("login"))


# ==========================================
# DASHBOARD
# ==========================================

@app.route("/dashboard")
@login_required
def dashboard():

    user = User.query.get(session["user_id"])

    total_schemes = Scheme.query.count()

    applications = Application.query.filter_by(
        user_id=user.id
    ).all()

    total_applications = len(applications)

    startup = Startup.query.filter_by(
        user_id=user.id
    ).first()

    return render_template(
        "dashboard.html",
        user=user,
        startup=startup,
        total_schemes=total_schemes,
        total_applications=total_applications,
        applications=applications
    )


# ==========================================
# VIEW ALL GOVERNMENT SCHEMES
# ==========================================

@app.route("/schemes")
@login_required
def schemes():

    all_schemes = Scheme.query.order_by(
        Scheme.id.desc()
    ).all()

    return render_template(
        "schemes.html",
        schemes=all_schemes
    )


# ==========================================
# VIEW SINGLE SCHEME
# ==========================================

@app.route("/scheme/<int:scheme_id>")
@login_required
def scheme_detail(scheme_id):

    scheme = Scheme.query.get_or_404(scheme_id)

    return render_template(
        "scheme_detail.html",
        scheme=scheme
    )


# ==========================================
# APPLY FOR GOVERNMENT SCHEME
# ==========================================

@app.route("/apply/<int:scheme_id>", methods=["GET", "POST"])
@login_required
def apply_scheme(scheme_id):

    user_id = session["user_id"]

    scheme = Scheme.query.get_or_404(scheme_id)

    startup = Startup.query.filter_by(
        user_id=user_id
    ).first()

    if not startup:
        flash("Please complete your startup profile first.", "warning")
        return redirect(url_for("startup_profile"))

    existing_application = Application.query.filter_by(
        user_id=user_id,
        scheme_id=scheme_id
    ).first()

    if existing_application:
        flash("You have already applied for this scheme.", "info")
        return redirect(url_for("applications"))

    if request.method == "POST":

        application = Application(
            user_id=user_id,
            scheme_id=scheme_id,
            status="Pending"
        )

        db.session.add(application)
        db.session.commit()

        flash("Your application has been submitted successfully!", "success")

        return redirect(url_for("applications"))

    return render_template(
        "apply.html",
        scheme=scheme
    )


# ==========================================
# MY APPLICATIONS
# ==========================================

@app.route("/applications")
@login_required
def applications():

    user_applications = Application.query.filter_by(
        user_id=session["user_id"]
    ).order_by(
        Application.applied_at.desc()
    ).all()

    return render_template(
        "applications.html",
        applications=user_applications
    )


# ==========================================
# STARTUP PROFILE
# ==========================================

@app.route("/startup-profile", methods=["GET", "POST"])
@login_required
def startup_profile():

    user_id = session["user_id"]

    startup = Startup.query.filter_by(
        user_id=user_id
    ).first()

    if request.method == "POST":

        startup_name = request.form.get("startup_name", "").strip()
        industry = request.form.get("industry", "").strip()
        stage = request.form.get("stage", "").strip()
        location = request.form.get("location", "").strip()
        description = request.form.get("description", "").strip()

        if not startup_name or not industry or not stage:
            flash("Please fill in the required startup details.", "danger")
            return redirect(url_for("startup_profile"))

        try:
            funding_required = float(
                request.form.get("funding_required", 0)
            )

            team_size = int(
                request.form.get("team_size", 1)
            )

            if funding_required < 0 or team_size < 1:
                raise ValueError

        except (ValueError, TypeError):
            flash("Enter valid funding and team size values.", "danger")
            return redirect(url_for("startup_profile"))

        if startup:

            startup.startup_name = startup_name
            startup.industry = industry
            startup.stage = stage
            startup.location = location
            startup.funding_required = funding_required
            startup.team_size = team_size
            startup.description = description

        else:

            startup = Startup(
                user_id=user_id,
                startup_name=startup_name,
                industry=industry,
                stage=stage,
                location=location,
                funding_required=funding_required,
                team_size=team_size,
                description=description
            )

            db.session.add(startup)

        db.session.commit()

        flash("Startup profile saved successfully!", "success")

        return redirect(url_for("dashboard"))

    return render_template(
        "startup_profile.html",
        startup=startup
    )


# ==========================================
# AI-POWERED FUNDING RECOMMENDATIONS
# ==========================================

@app.route("/recommendations")
@login_required
def recommendations():

    user_id = session["user_id"]

    # Get current user's startup
    startup = Startup.query.filter_by(
        user_id=user_id
    ).first()

    if not startup:

        flash(
            "Please complete your startup profile to get AI recommendations.",
            "warning"
        )

        return redirect(url_for("startup_profile"))

    # Get all government funding schemes
    all_schemes = Scheme.query.all()

    if not all_schemes:

        flash("No funding schemes available currently.", "info")

        return render_template(
            "recommendations.html",
            startup=startup,
            recommendations=[]
        )

    # Generate AI-based recommendations
    recommended_schemes = get_recommendations(
        startup,
        all_schemes
    )

    return render_template(
        "recommendations.html",
        startup=startup,
        recommendations=recommended_schemes
    )


# ==========================================
# ERROR HANDLERS
# ==========================================

@app.errorhandler(404)
def page_not_found(error):

    return render_template(
        "404.html"
    ), 404


@app.errorhandler(500)
def internal_server_error(error):

    db.session.rollback()

    return "Internal Server Error. Please check your application logs.", 500


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

with app.app_context():
    db.create_all()


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    app.run(
        debug=True,
        port=5000
    )
