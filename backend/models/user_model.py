from datetime import datetime
from extensions import db


class User(db.Model):
    __tablename__ = "users"

    # Primary Key
    id = db.Column(db.Integer, primary_key=True)

    # User Full Name
    name = db.Column(db.String(100), nullable=False)

    # Email must be unique
    email = db.Column(db.String(120), unique=True, nullable=False)

    # Hashed password
    password = db.Column(db.String(255), nullable=False)

    # Role based access
    role = db.Column(
        db.String(20),
        default="user",
        nullable=False
    )

    # Account creation time
    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    def __repr__(self):
        return f"<User {self.email}>"