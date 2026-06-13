from models.user_model import User
from extensions import db, bcrypt


def register_user(data):
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    # Check existing user
    existing_user = User.query.filter_by(email=email).first()

    if existing_user:
        return {
            "message": "Email already registered"
        }, 409


    # Hash password
    hashed_password = bcrypt.generate_password_hash(
        password
    ).decode("utf-8")


    # Create new user
    user = User(
        name=name,
        email=email,
        password=hashed_password,
        role="user"
    )

    db.session.add(user)
    db.session.commit()


    return {
        "message": "User registered successfully"
    }, 201