from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash
from models import db, User
from routes.auth import token_required

users_bp = Blueprint("users", __name__, url_prefix="/api/users")


def serialize_user(u, include_private=False):
    return {
        "user_id": u.user_id,
        "name": u.name,
        "email": u.email,
        "role": u.role,
        "is_freelancer": u.is_freelancer,
        "skills": u.skills,
        "bio": u.bio,
        "rating": float(u.rating) if u.rating else 5.0,
        "phone": u.phone if include_private else None,
        "company": u.company,
        "industry": u.industry,
        "location": u.location,
        "website": u.website,
        "github": u.github,
        "linkedin": u.linkedin,
        "twitter": u.twitter,
        "active_task_count": u.active_task_count,
        "project_count": len(set(
            [p.project_id for p in u.team_projects] + 
            [p.project_id for p in u.managed_projects] + 
            [t.project_id for t in u.assigned_tasks]
        )),
        "created_at": u.created_at.isoformat(),
        "last_active": "Active now" # Mocking for now, could be derived from tasks/comments
    }


# ── GET /api/users/ ───────────────────────────────────────────────────────────

@users_bp.route("/", methods=["GET"])
@token_required
def get_users(current_user):
    if current_user.role not in ["CEO", "Manager"]:
        return jsonify({"error": "Access denied"}), 403

    query = User.query
    if request.args.get("role"):
        query = query.filter_by(role=request.args.get("role"))
    if request.args.get("is_freelancer") is not None:
        query = query.filter_by(is_freelancer=(request.args.get("is_freelancer").lower() == "true"))

    return jsonify([serialize_user(u) for u in query.order_by(User.name).all()]), 200


# ── GET /api/users/team ───────────────────────────────────────────────────────

@users_bp.route("/team", methods=["GET"])
@token_required
def get_team(current_user):
    if current_user.role not in ["CEO", "Manager"]:
        return jsonify({"error": "Access denied"}), 403

    team = User.query.filter(
        User.role.in_(["Employee", "Manager", "CEO"]),
        User.is_freelancer == False
    ).order_by(User.name).all()
    return jsonify([serialize_user(u) for u in team]), 200


# ── GET /api/users/freelancers ────────────────────────────────────────────────

@users_bp.route("/freelancers", methods=["GET"])
@token_required
def get_freelancers(current_user):
    if current_user.role not in ["CEO", "Manager"]:
        return jsonify({"error": "Access denied"}), 403

    freelancers = User.query.filter_by(is_freelancer=True).order_by(User.name).all()
    return jsonify([serialize_user(u) for u in freelancers]), 200


# ── GET /api/users/clients ────────────────────────────────────────────────────

@users_bp.route("/clients", methods=["GET"])
@token_required
def get_clients(current_user):
    if current_user.role not in ["CEO", "Manager"]:
        return jsonify({"error": "Access denied"}), 403

    clients = User.query.filter_by(role="Client").order_by(User.name).all()
    return jsonify([serialize_user(u) for u in clients]), 200


# ── GET /api/users/<id> ───────────────────────────────────────────────────────

@users_bp.route("/<int:user_id>", methods=["GET"])
@token_required
def get_user(current_user, user_id):
    if current_user.user_id != user_id and current_user.role not in ["CEO", "Manager"]:
        return jsonify({"error": "Access denied"}), 403

    user = User.query.get_or_404(user_id)
    is_self = current_user.user_id == user_id
    return jsonify(serialize_user(user, include_private=is_self or current_user.role in ["CEO", "Manager"])), 200


# ── PUT /api/users/<id> ───────────────────────────────────────────────────────

@users_bp.route("/<int:user_id>", methods=["PUT"])
@token_required
def update_user(current_user, user_id):
    if current_user.user_id != user_id and current_user.role != "CEO":
        return jsonify({"error": "Access denied"}), 403

    user = User.query.get_or_404(user_id)
    data = request.get_json()

    if "name" in data:     user.name = data["name"]
    if "phone" in data:    user.phone = data["phone"]
    if "skills" in data:   user.skills = data["skills"]
    if "bio" in data:      user.bio = data["bio"]
    if "company" in data:  user.company = data["company"]
    if "industry" in data: user.industry = data["industry"]
    if "location" in data: user.location = data["location"]
    if "website" in data:  user.website = data["website"]
    if "github" in data:   user.github = data["github"]
    if "linkedin" in data: user.linkedin = data["linkedin"]
    if "twitter" in data:  user.twitter = data["twitter"]
    if "password" in data: user.password = generate_password_hash(data["password"])

    if current_user.role == "CEO":
        if "role" in data:          user.role = data["role"]
        if "is_freelancer" in data: user.is_freelancer = data["is_freelancer"]

    db.session.commit()
    return jsonify(serialize_user(user, include_private=True)), 200


# ── DELETE /api/users/<id> ────────────────────────────────────────────────────

@users_bp.route("/<int:user_id>", methods=["DELETE"])
@token_required
def delete_user(current_user, user_id):
    if current_user.role != "CEO":
        return jsonify({"error": "Only CEO can delete users"}), 403

    user = User.query.get_or_404(user_id)
    if user.user_id == current_user.user_id:
        return jsonify({"error": "Cannot delete yourself"}), 400

    db.session.delete(user)
    db.session.commit()
    return jsonify({"message": "User deleted"}), 200