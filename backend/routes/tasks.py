from flask import Blueprint, request, jsonify
from models import db, Task, Project
from routes.auth import token_required
from datetime import date

tasks_bp = Blueprint("tasks", __name__, url_prefix="/api/tasks")


def serialize_task(t):
    return {
        "task_id": t.task_id,
        "project_id": t.project_id,
        "title": t.title,
        "description": t.description,
        "status": t.status,
        "hours": float(t.hours) if t.hours else None,
        "due_date": t.due_date.isoformat() if t.due_date else None,
        "created_at": t.created_at.isoformat(),
        "assignee": {
            "user_id": t.assignee.user_id,
            "name": t.assignee.name,
            "email": t.assignee.email
        } if t.assignee else None
    }


# ── POST /api/tasks/ ──────────────────────────────────────────────────────────

@tasks_bp.route("/", methods=["POST"])
@token_required
def create_task(current_user):
    if current_user.role not in ["CEO", "Manager"]:
        return jsonify({"error": "Only CEO or Manager can create tasks"}), 403

    data = request.get_json()
    if not data.get("title"):
        return jsonify({"error": "title is required"}), 400
    if not data.get("project_id"):
        return jsonify({"error": "project_id is required"}), 400

    Project.query.get_or_404(data["project_id"])

    task = Task(
        project_id=data["project_id"],
        title=data["title"],
        description=data.get("description"),
        assigned_to=data.get("assigned_to"),
        status=data.get("status", "Todo"),
        hours=data.get("hours"),
        due_date=date.fromisoformat(data["due_date"]) if data.get("due_date") else None
    )
    db.session.add(task)
    db.session.commit()
    return jsonify(serialize_task(task)), 201


# ── GET /api/tasks/<id> ───────────────────────────────────────────────────────

@tasks_bp.route("/<int:task_id>", methods=["GET"])
@token_required
def get_task(current_user, task_id):
    task = Task.query.get_or_404(task_id)
    return jsonify(serialize_task(task)), 200


# ── PUT /api/tasks/<id> ───────────────────────────────────────────────────────

@tasks_bp.route("/<int:task_id>", methods=["PUT"])
@token_required
def update_task(current_user, task_id):
    task = Task.query.get_or_404(task_id)
    data = request.get_json()

    if current_user.role == "Employee":
        if task.assigned_to != current_user.user_id:
            return jsonify({"error": "You can only update tasks assigned to you"}), 403
        if "status" in data:
            task.status = data["status"]
    else:
        if "title" in data:       task.title = data["title"]
        if "description" in data: task.description = data["description"]
        if "status" in data:      task.status = data["status"]
        if "assigned_to" in data: task.assigned_to = data["assigned_to"]
        if "hours" in data:       task.hours = data["hours"]
        if "due_date" in data:
            task.due_date = date.fromisoformat(data["due_date"]) if data["due_date"] else None

    db.session.commit()
    return jsonify(serialize_task(task)), 200


# ── DELETE /api/tasks/<id> ────────────────────────────────────────────────────

@tasks_bp.route("/<int:task_id>", methods=["DELETE"])
@token_required
def delete_task(current_user, task_id):
    if current_user.role not in ["CEO", "Manager"]:
        return jsonify({"error": "Only CEO or Manager can delete tasks"}), 403

    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return jsonify({"message": "Task deleted"}), 200


# ── PATCH /api/tasks/<id>/status ─────────────────────────────────────────────

@tasks_bp.route("/<int:task_id>/status", methods=["PATCH"])
@token_required
def update_task_status(current_user, task_id):
    task = Task.query.get_or_404(task_id)

    if current_user.role == "Employee" and task.assigned_to != current_user.user_id:
        return jsonify({"error": "You can only update tasks assigned to you"}), 403

    data = request.get_json()
    valid = ["Todo", "InProgress", "Blocked", "Review", "Done"]
    if not data.get("status") or data["status"] not in valid:
        return jsonify({"error": f"status must be one of {valid}"}), 400

    task.status = data["status"]
    db.session.commit()
    return jsonify({"message": "Status updated", "status": task.status}), 200