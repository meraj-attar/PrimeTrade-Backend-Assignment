from flask import Blueprint, request
from flask_jwt_extended import create_access_token

from models.user_model import User
from extensions import db, bcrypt

from utils.validators import (
    validate_email,
    validate_password,
    validate_required_fields
)

from utils.responses import (
    success_response,
    error_response
)


auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/api/v1/auth"
)


# Register User
@auth_bp.route("/register", methods=["POST"])
def register():

    data = request.get_json()

    # Check required fields
    error = validate_required_fields(
        data,
        ["name", "email", "password"]
    )

    if error:
        return error_response(error, 400)


    # Validate email
    if not validate_email(data["email"]):
        return error_response(
            "Invalid email format",
            400
        )


    # Validate password
    if not validate_password(data["password"]):
        return error_response(
            "Password must contain 8 characters, uppercase, lowercase and number",
            400
        )


    # Check duplicate email
    existing_user = User.query.filter_by(
        email=data["email"]
    ).first()


    if existing_user:
        return error_response(
            "Email already registered",
            409
        )


    # Encrypt password
    hashed_password = bcrypt.generate_password_hash(
        data["password"]
    ).decode("utf-8")


    # Create user
    user = User(
        name=data["name"],
        email=data["email"],
        password=hashed_password,
        role="user"
    )


    db.session.add(user)
    db.session.commit()


    return success_response(
        "User registered successfully",
        {
            "user_id": user.id,
            "email": user.email
        },
        201
    )


# Login User
@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json()


    # Check required fields
    error = validate_required_fields(
        data,
        ["email", "password"]
    )

    if error:
        return error_response(
            error,
            400
        )


    # Find user
    user = User.query.filter_by(
        email=data["email"]
    ).first()


    if not user:
        return error_response(
            "Invalid email or password",
            401
        )


    # Verify password
    if not bcrypt.check_password_hash(
        user.password,
        data["password"]
    ):
        return error_response(
            "Invalid email or password",
            401
        )


    # Generate JWT token
    token = create_access_token(
        identity=str(user.id),
        additional_claims={
            "role": user.role
        }
    )


    return success_response(
        "Login successful",
        {
            "token": token,
            "user": {
                "id": user.id,
                "name": user.name,
                "email": user.email,
                "role": user.role
            }
        },
        200
    )