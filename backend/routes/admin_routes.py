from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required

from models.user_model import User
from middleware.role_required import role_required


admin_bp = Blueprint(
    "admin",
    __name__,
    url_prefix="/api/v1/admin"
)


# Admin can view all users
@admin_bp.route("/users", methods=["GET"])
@jwt_required()
@role_required("admin")
def get_all_users():

    users = User.query.all()

    user_list = []

    for user in users:
        user_list.append({
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "role": user.role,
            "created_at": user.created_at
        })

    return jsonify({
        "message": "Users fetched successfully",
        "count": len(user_list),
        "users": user_list
    }), 200