from datetime import datetime
from extensions import db


class Task(db.Model):
    __tablename__ = "tasks"

    # Primary Key
    id = db.Column(db.Integer, primary_key=True)

    # Task title
    title = db.Column(
        db.String(150),
        nullable=False
    )

    # Optional task description
    description = db.Column(
        db.Text,
        nullable=True
    )

    # Task status
    status = db.Column(
        db.String(20),
        default="pending",
        nullable=False
    )

    # Task creation timestamp
    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    # Foreign Key (Task belongs to a User)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    def __repr__(self):
        return f"<Task {self.title}>"