from flask import Blueprint, request, jsonify
from models import db, Comment, Project, Task
from routes.auth import token_required

comments_bp = Blueprint("comments", __name__, url_prefix="/api/comments")


def serialize_comment(c):
    return {
        "comment_id": c.comment_id,
        "project_id": c.project_id,
        "task_id": c.task_id,
        "message": c.message,
        "is_internal": c.is_internal,
        "created_at": c.created_at.isoformat(),
        "sender": {
            "user_id": c.sender_id,
            "name": c.sender.name if c.sender else "Unknown",
            "role": c.sender.role if c.sender else None
        }
    }


# ── POST /api/comments/ ───────────────────────────────────────────────────────

@comments_bp.route("/", methods=["POST"])
@token_required
def create_comment(current_user):
    data = request.get_json()

    if not data.get("message"):
        return jsonify({"error": "message is required"}), 400
    if not data.get("project_id"):
        return jsonify({"error": "project_id is required"}), 400

    project = Project.query.get_or_404(data["project_id"])
    
    # Security check: Clients can only comment on their own projects
    if current_user.role == "Client" and project.client_id != current_user.user_id:
        return jsonify({"error": "You can only comment on your own projects"}), 403

    task_id = data.get("task_id")
    if task_id:
        Task.query.get_or_404(task_id)

    # Clients cannot mark comments as internal
    is_internal = data.get("is_internal", False)
    if current_user.role == "Client" and is_internal:
        return jsonify({"error": "Clients cannot post internal comments"}), 403

    comment = Comment(
        project_id=data["project_id"],
        task_id=task_id,
        sender_id=current_user.user_id,
        message=data["message"],
        is_internal=is_internal
    )
    db.session.add(comment)
    db.session.commit()
    return jsonify(serialize_comment(comment)), 201


# ── GET /api/comments/project/<project_id> ────────────────────────────────────

@comments_bp.route("/project/<int:project_id>", methods=["GET"])
@token_required
def get_project_comments(current_user, project_id):
    Project.query.get_or_404(project_id)
    comments = Comment.query.filter_by(project_id=project_id).order_by(Comment.created_at.asc()).all()

    if current_user.role == "Client":
        comments = [c for c in comments if not c.is_internal]

    return jsonify([serialize_comment(c) for c in comments]), 200


# ── GET /api/comments/task/<task_id> ─────────────────────────────────────────

@comments_bp.route("/task/<int:task_id>", methods=["GET"])
@token_required
def get_task_comments(current_user, task_id):
    Task.query.get_or_404(task_id)
    comments = Comment.query.filter_by(task_id=task_id).order_by(Comment.created_at.asc()).all()

    if current_user.role == "Client":
        comments = [c for c in comments if not c.is_internal]

    return jsonify([serialize_comment(c) for c in comments]), 200


# ── DELETE /api/comments/<id> ─────────────────────────────────────────────────

@comments_bp.route("/<int:comment_id>", methods=["DELETE"])
@token_required
def delete_comment(current_user, comment_id):
    comment = Comment.query.get_or_404(comment_id)

    if comment.sender_id != current_user.user_id and current_user.role not in ["CEO", "Manager"]:
        return jsonify({"error": "Access denied"}), 403

    db.session.delete(comment)
    db.session.commit()
    return jsonify({"message": "Comment deleted"}), 200