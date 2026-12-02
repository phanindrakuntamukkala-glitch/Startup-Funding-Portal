
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default="user")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    startup = db.relationship(
        "Startup",
        backref="owner",
        uselist=False,
        cascade="all, delete-orphan"
    )


class Startup(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False,
        unique=True
    )
    startup_name = db.Column(db.String(150), nullable=False)
    industry = db.Column(db.String(100), nullable=False)
    stage = db.Column(db.String(50), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    funding_required = db.Column(db.Float, nullable=False)
    team_size = db.Column(db.Integer, default=1)
    description = db.Column(db.Text)


class Scheme(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    ministry = db.Column(db.String(200))
    description = db.Column(db.Text)
    sector = db.Column(db.String(100))
    funding_type = db.Column(db.String(100))
    max_funding = db.Column(db.Float)
    eligible_stages = db.Column(db.String(300))
    eligibility = db.Column(db.Text)
    official_url = db.Column(db.String(500))


class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    scheme_id = db.Column(db.Integer, db.ForeignKey("scheme.id"), nullable=False)
    status = db.Column(db.String(50), default="Interested")
    applied_at = db.Column(db.DateTime, default=datetime.utcnow)

    scheme = db.relationship("Scheme", backref="applications")
    user = db.relationship("User", backref="applications")
