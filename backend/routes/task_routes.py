from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity

from extensions import db
from models.task_model import Task

from utils.responses import (
    success_response,
    error_response
)

from utils.validators import (
    validate_required_fields
)


task_bp = Blueprint(
    "tasks",
    __name__,
    url_prefix="/api/v1/tasks"
)


# Create Task
@task_bp.route("/", methods=["POST"])
@jwt_required()
def create_task():

    data = request.get_json()

    error = validate_required_fields(
        data,
        ["title"]
    )

    if error:
        return error_response(error, 400)

    task = Task(
        title=data["title"],
        description=data.get("description"),
        user_id=get_jwt_identity()
    )

    db.session.add(task)
    db.session.commit()

    return success_response(
        "Task created successfully",
        {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "status": task.status
        },
        201
    )


# Get all tasks of logged-in user
@task_bp.route("/", methods=["GET"])
@jwt_required()
def get_tasks():

    tasks = Task.query.filter_by(
        user_id=get_jwt_identity()
    ).all()

    task_list = [
        {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "status": task.status,
            "created_at": task.created_at
        }
        for task in tasks
    ]

    return success_response(
        "Tasks fetched successfully",
        {
            "count": len(task_list),
            "tasks": task_list
        }
    )


# Get single task
@task_bp.route("/<int:task_id>", methods=["GET"])
@jwt_required()
def get_task(task_id):

    task = Task.query.filter_by(
        id=task_id,
        user_id=get_jwt_identity()
    ).first()

    if not task:
        return error_response(
            "Task not found",
            404
        )

    return success_response(
        "Task fetched successfully",
        {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "status": task.status,
            "created_at": task.created_at
        }
    )


# Update Task
@task_bp.route("/<int:task_id>", methods=["PUT"])
@jwt_required()
def update_task(task_id):

    task = Task.query.filter_by(
        id=task_id,
        user_id=get_jwt_identity()
    ).first()

    if not task:
        return error_response(
            "Task not found",
            404
        )

    data = request.get_json()

    task.title = data.get("title", task.title)
    task.description = data.get(
        "description",
        task.description
    )
    task.status = data.get(
        "status",
        task.status
    )

    db.session.commit()

    return success_response(
        "Task updated successfully",
        {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "status": task.status
        }
    )


# Delete Task
@task_bp.route("/<int:task_id>", methods=["DELETE"])
@jwt_required()
def delete_task(task_id):

    task = Task.query.filter_by(
        id=task_id,
        user_id=get_jwt_identity()
    ).first()

    if not task:
        return error_response(
            "Task not found",
            404
        )

    db.session.delete(task)
    db.session.commit()

    return success_response(
        "Task deleted successfully"
    )