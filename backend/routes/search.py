from flask import Blueprint, request, jsonify
from models import db, Project, User
from routes.auth import token_required

search_bp = Blueprint("search", __name__, url_prefix="/api/search")

@search_bp.route("/", methods=["GET"])
@token_required
def search_all(current_user):
    q = request.args.get("q", "").strip()
    if not q:
        return jsonify({"projects": [], "clients": [], "team": []}), 200

    # Search Projects
    project_query = Project.query.filter(Project.title.ilike(f"%{q}%"))
    if current_user.role == "Client":
        project_query = project_query.filter_by(client_id=current_user.user_id)
    elif current_user.role == "Employee":
        assigned_ids = [t.project_id for t in current_user.assigned_tasks]
        project_query = project_query.filter(Project.project_id.in_(assigned_ids))

    projects = project_query.limit(5).all()

    # Search Users (Clients/Team) - only for CEO/Manager
    clients = []
    team = []
    if current_user.role in ["CEO", "Manager"]:
        clients = User.query.filter(
            User.role == "Client",
            (User.name.ilike(f"%{q}%")) | (User.email.ilike(f"%{q}%"))
        ).limit(5).all()

        team = User.query.filter(
            User.role.in_(["Employee", "Manager"]),
            (User.name.ilike(f"%{q}%")) | (User.email.ilike(f"%{q}%"))
        ).limit(5).all()

    return jsonify({
        "projects": [{
            "id": p.project_id,
            "name": p.title,
            "status": p.status,
            "type": "Project",
            "link": f"/projects/{p.project_id}"
        } for p in projects],
        "clients": [{
            "id": c.user_id,
            "name": c.name,
            "email": c.email,
            "type": "Client",
            "link": "/team" # Or dedicated client page if exists
        } for c in clients],
        "team": [{
            "id": t.user_id,
            "name": t.name,
            "role": t.role,
            "type": "Team Member",
            "link": "/team"
        } for t in team]
    }), 200
