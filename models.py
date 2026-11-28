from datetime import datetime, timezone

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.sql import func
from flask_login import UserMixin
from werkzeug.security import (
    generate_password_hash,
    check_password_hash,
)

db = SQLAlchemy()


def _utcnow():
    return datetime.now(timezone.utc).replace(tzinfo=None)


# =====================================================
# CONTACT MODEL - EXISTING POSTGRESQL CONTACTS TABLE
# =====================================================

class Contact(db.Model):
    __tablename__ = "contacts"

    id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    name = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(254),
        nullable=False
    )

    phone = db.Column(db.String(25))

    company = db.Column(db.String(150))

    category = db.Column(
        db.String(50),
        nullable=False,
        server_default="Other"
    )

    notes = db.Column(db.Text)

    hospital_name = db.Column(db.String(150))

    department = db.Column(db.String(100))

    location = db.Column(db.String(150))

    created_at = db.Column(
        db.DateTime,
        server_default=func.now()
    )

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "company": self.company,
            "category": self.category,
            "notes": self.notes,
            "hospital_name": self.hospital_name,
            "department": self.department,
            "location": self.location,
            "created_at": (
                self.created_at.isoformat()
                if self.created_at
                else None
            )
        }


# =====================================================
# USER MODEL - AUTHENTICATION
# =====================================================

class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    full_name = db.Column(
        db.String(120),
        nullable=False
    )

    username = db.Column(
        db.String(50),
        nullable=False,
        unique=True,
        index=True
    )

    email = db.Column(
        db.String(254),
        nullable=False,
        unique=True,
        index=True
    )

    password_hash = db.Column(
        db.String(512),
        nullable=False
    )

    role = db.Column(
        db.String(30),
        nullable=False,
        server_default="member"
    )

    is_active = db.Column(
        db.Boolean,
        nullable=False,
        server_default=db.true()
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=func.now()
    )

    # =================================================
    # PASSWORD HASHING
    # =================================================

    def set_password(self, password):
        if not isinstance(password, str) or not password:
            raise ValueError("Password must be a non-empty string")

        self.password_hash = generate_password_hash(
            password,
            method="scrypt"
        )

    # =================================================
    # PASSWORD VERIFICATION
    # =================================================

    def check_password(self, password):
        if not isinstance(password, str) or not password:
            return False

        if not self.password_hash:
            return False

        return check_password_hash(
            self.password_hash,
            password
        )

    # =================================================
    # PUBLIC USER RESPONSE
    # =================================================

    def to_public_dict(self):
        return {
            "id": self.id,
            "full_name": self.full_name,
            "username": self.username,
            "email": self.email,
            "role": self.role,
            "is_active": self.is_active,
            "created_at": (
                self.created_at.isoformat()
                if self.created_at
                else None
            )
        }


# =====================================================
# APPOINTMENT MODEL - AI DRAFT -> REVIEW -> SEND
# =====================================================

class Appointment(db.Model):
    __tablename__ = "appointments"

    id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # No foreign key on purpose: the history stays correct
    # even if the contact is later edited or deleted.
    doctor_id = db.Column(db.Integer, nullable=False)

    doctor_name = db.Column(db.String(100), nullable=False)

    doctor_email = db.Column(db.String(254), nullable=False)

    requested_at = db.Column(db.DateTime, nullable=False)

    reason = db.Column(db.String(300), nullable=False)

    subject = db.Column(db.String(150), nullable=False)

    body = db.Column(db.Text, nullable=False)

    # sent, confirmed, cancelled, failed
    status = db.Column(
        db.String(20),
        nullable=False,
        default="sent"
    )

    error_message = db.Column(db.String(255))

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=_utcnow
    )

    sent_at = db.Column(db.DateTime)