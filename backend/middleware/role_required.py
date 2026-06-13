from functools import wraps
from flask import jsonify
from flask_jwt_extended import get_jwt


def role_required(required_role):
    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):

            # Get JWT data
            claims = get_jwt()

            # Check user role
            if claims.get("role") != required_role:
                return jsonify({
                    "message": "Access denied. Admin permission required."
                }), 403

            return func(*args, **kwargs)

        return wrapper

    return decorator