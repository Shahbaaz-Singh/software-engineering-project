from flask import Blueprint, request, jsonify
from models import db, Project, Task, Comment
from routes.auth import token_required
from datetime import datetime, date

projects_bp = Blueprint("projects", __name__, url_prefix="/api/projects")


def serialize_project(p):
    total_tasks = len(p.tasks)
    completed_tasks = sum(1 for t in p.tasks if t.status == 'Done')
    progress = int((completed_tasks / total_tasks) * 100) if total_tasks > 0 else 0

    return {
        "project_id": p.project_id,
        "title": p.title,
        "description": p.description,
        "status": p.status,
        "progress": progress,
        "priority": p.priority,
        "deadline": p.deadline.isoformat() if p.deadline else None,
        "budget": float(p.budget) if p.budget else None,
        "ai_summary": p.ai_summary,
        "file_path": p.file_path,
        "created_at": p.created_at.isoformat(),
        "completed_at": p.completed_at.isoformat() if p.completed_at else None,
        "client": {
            "user_id": p.client.user_id,
            "name": p.client.name,
            "email": p.client.email
        } if p.client else None,
        "manager": {
            "user_id": p.manager.user_id,
            "name": p.manager.name,
            "email": p.manager.email
        } if p.manager else None,
        "task_count": total_tasks,
        "team": [{
            "user_id": u.user_id,
            "name": u.name,
            "email": u.email,
            "role": u.role
        } for u in p.team],
        "milestones": [{
            "milestone_id": m.milestone_id,
            "title": m.title,
            "description": m.description,
            "status": m.status,
            "due_date": m.due_date.isoformat() if m.due_date else None
        } for m in p.milestones]
    }


# ── GET /api/projects/ ────────────────────────────────────────────────────────

@projects_bp.route("/", methods=["GET"])
@token_required
def get_projects(current_user):
    query = Project.query

    # Employees see projects where they are in the team OR have assigned tasks
    if current_user.role == "Employee":
        rel_ids = list(set(
            [p.project_id for p in current_user.team_projects] + 
            [t.project_id for t in current_user.assigned_tasks]
        ))
        if not rel_ids:
            return jsonify([]), 200
        query = query.filter(Project.project_id.in_(rel_ids))
    
    # Clients only see their own projects (SECURITY FIX)
    elif current_user.role == "Client":
        query = query.filter_by(client_id=current_user.user_id)

    # Optional filters
    if request.args.get("status"):
        status_map = {
            "ongoing": "InProgress",
            "completed": "Completed",
            "pending": "Todo"
        }
        status_val = request.args.get("status")
        status_val = status_map.get(status_val.lower(), status_val)
        query = query.filter_by(status=status_val)
    if request.args.get("priority"):
        query = query.filter_by(priority=request.args.get("priority"))
    if request.args.get("manager_id"):
        query = query.filter_by(manager_id=int(request.args.get("manager_id")))
    if request.args.get("unassigned") == "true":
        query = query.filter(Project.manager_id == None)

    projects = query.order_by(Project.created_at.desc()).all()
    return jsonify([serialize_project(p) for p in projects]), 200


# ── GET /api/projects/stats/overview ─────────────────────────────────────────

@projects_bp.route("/stats/overview", methods=["GET"])
@token_required
def get_stats(current_user):
    query = Project.query
    if current_user.role == "Employee":
        rel_ids = list(set(
            [p.project_id for p in current_user.team_projects] + 
            [t.project_id for t in current_user.assigned_tasks]
        ))
        if not rel_ids:
            return jsonify({"total": 0, "todo": 0, "in_progress": 0, "completed": 0, "blocked": 0}), 200
        query = query.filter(Project.project_id.in_(rel_ids))
    elif current_user.role == "Client":
        query = query.filter_by(client_id=current_user.user_id)

    return jsonify({
        "total": query.count(),
        "todo": query.filter_by(status="Todo").count(),
        "in_progress": query.filter_by(status="InProgress").count(),
        "completed": query.filter_by(status="Completed").count(),
        "blocked": query.filter_by(status="Blocked").count(),
    }), 200


# ── GET /api/projects/<id> ────────────────────────────────────────────────────

@projects_bp.route("/<int:project_id>", methods=["GET"])
@token_required
def get_project(current_user, project_id):
    p = Project.query.get_or_404(project_id)
    
    # Security check: Clients can only view their own projects
    if current_user.role == "Client" and p.client_id != current_user.user_id:
        return jsonify({"error": "You can only view your own projects"}), 403
    
    return jsonify(serialize_project(p)), 200


# ── POST /api/projects/ ───────────────────────────────────────────────────────

@projects_bp.route("/", methods=["POST"])
@token_required
def create_project(current_user):
    if current_user.role not in ["CEO", "Manager"]:
        return jsonify({"error": "Only CEO or Manager can create projects"}), 403

    data = request.get_json()
    if not data.get("title"):
        return jsonify({"error": "title is required"}), 400

    project = Project(
        title=data["title"],
        description=data.get("description"),
        status=data.get("status", "Todo"),
        priority=data.get("priority", "Medium"),
        deadline=date.fromisoformat(data["deadline"]) if data.get("deadline") else None,
        budget=data.get("budget"),
        client_id=data.get("client_id"),
        manager_id=data.get("manager_id", current_user.user_id)
    )
    db.session.add(project)
    db.session.commit()
    return jsonify(serialize_project(project)), 201


# ── PUT /api/projects/<id> ────────────────────────────────────────────────────

@projects_bp.route("/<int:project_id>", methods=["PUT"])
@token_required
def update_project(current_user, project_id):
    if current_user.role not in ["CEO", "Manager"]:
        return jsonify({"error": "Only CEO or Manager can update projects"}), 403

    p = Project.query.get_or_404(project_id)
    data = request.get_json()

    if "title" in data:       p.title = data["title"]
    if "description" in data: p.description = data["description"]
    if "priority" in data:    p.priority = data["priority"]
    if "budget" in data:      p.budget = data["budget"]
    if "manager_id" in data:  p.manager_id = data["manager_id"]
    if "client_id" in data:   p.client_id = data["client_id"]
    if "ai_summary" in data:  p.ai_summary = data["ai_summary"]
    if "deadline" in data:
        p.deadline = date.fromisoformat(data["deadline"]) if data["deadline"] else None
    if "status" in data:
        p.status = data["status"]
        if data["status"] == "Completed" and not p.completed_at:
            p.completed_at = datetime.utcnow()
            # Cascade to milestones
            for m in p.milestones:
                m.status = "completed"
            # Cascade to tasks
            for t in p.tasks:
                t.status = "Done"

    db.session.commit()
    return jsonify(serialize_project(p)), 200


# ── DELETE /api/projects/<id> ─────────────────────────────────────────────────

@projects_bp.route("/<int:project_id>", methods=["DELETE"])
@token_required
def delete_project(current_user, project_id):
    if current_user.role not in ["CEO", "Manager"]:
        return jsonify({"error": "Only CEO or Manager can delete projects"}), 403

    p = Project.query.get_or_404(project_id)
    db.session.delete(p)
    db.session.commit()
    return jsonify({"message": "Project deleted"}), 200


# ── GET /api/projects/<id>/tasks ──────────────────────────────────────────────

@projects_bp.route("/<int:project_id>/tasks", methods=["GET"])
@token_required
def get_project_tasks(current_user, project_id):
    project = Project.query.get_or_404(project_id)
    
    # Security check: Clients can only view tasks from their own projects
    if current_user.role == "Client" and project.client_id != current_user.user_id:
        return jsonify({"error": "You can only view tasks from your own projects"}), 403
    
    tasks = Task.query.filter_by(project_id=project_id).order_by(Task.created_at.desc()).all()
    return jsonify([{
        "task_id": t.task_id,
        "title": t.title,
        "description": t.description,
        "status": t.status,
        "hours": float(t.hours) if t.hours else None,
        "due_date": t.due_date.isoformat() if t.due_date else None,
        "has_unread_feedback": any(not c.is_read for c in t.comments),
        "created_at": t.created_at.isoformat(),
        "assignee": {
            "user_id": t.assignee.user_id,
            "name": t.assignee.name
        } if t.assignee else None
    } for t in tasks]), 200


# ── GET /api/projects/<id>/comments ──────────────────────────────────────────

@projects_bp.route("/<int:project_id>/comments", methods=["GET"])
@token_required
def get_project_comments(current_user, project_id):
    project = Project.query.get_or_404(project_id)
    
    # Security check: Clients can only view comments from their own projects
    if current_user.role == "Client" and project.client_id != current_user.user_id:
        return jsonify({"error": "You can only view comments from your own projects"}), 403
    
    comments = Comment.query.filter_by(project_id=project_id).order_by(Comment.created_at.asc()).all()

    return jsonify([{
        "comment_id": c.comment_id,
        "message": c.message,
        "is_internal": c.is_internal,
        "task_id": c.task_id,
        "created_at": c.created_at.isoformat(),
        "sender": {
            "user_id": c.sender_id,
            "name": c.sender.name if c.sender else "Unknown",
            "role": c.sender.role if c.sender else None
        }
    } for c in comments]), 200


# ── Project Team Management ───────────────────────────────────────────────────

@projects_bp.route("/<int:project_id>/team", methods=["POST"])
@token_required
def add_team_member(current_user, project_id):
    if current_user.role not in ["CEO", "Manager"]:
        return jsonify({"error": "Unauthorized"}), 403
    
    p = Project.query.get_or_404(project_id)
    data = request.get_json()
    user_id = data.get("user_id")
    
    from models import User
    u = User.query.get_or_404(user_id)
    
    if u not in p.team:
        p.team.append(u)
        db.session.commit()
        
    return jsonify(serialize_project(p)), 200

@projects_bp.route("/<int:project_id>/team/<int:user_id>", methods=["DELETE"])
@token_required
def remove_team_member(current_user, project_id, user_id):
    if current_user.role not in ["CEO", "Manager"]:
        return jsonify({"error": "Unauthorized"}), 403
    
    p = Project.query.get_or_404(project_id)
    from models import User
    u = User.query.get_or_404(user_id)
    
    if u in p.team:
        p.team.remove(u)
        db.session.commit()
        
    return jsonify(serialize_project(p)), 200


# ── Milestone Management ──────────────────────────────────────────────────────

@projects_bp.route("/<int:project_id>/milestones", methods=["POST"])
@token_required
def add_milestone(current_user, project_id):
    if current_user.role not in ["CEO", "Manager"]:
        return jsonify({"error": "Unauthorized"}), 403
    
    from models import Milestone
    data = request.get_json()
    m = Milestone(
        project_id=project_id,
        title=data["title"],
        description=data.get("description"),
        status=data.get("status", "upcoming"),
        due_date=date.fromisoformat(data["due_date"]) if data.get("due_date") else None
    )
    db.session.add(m)
    db.session.commit()
    return jsonify({"message": "Milestone added"}), 201

@projects_bp.route("/milestones/<int:milestone_id>", methods=["PUT", "DELETE"])
@token_required
def manage_milestone(current_user, milestone_id):
    from models import Milestone
    m = Milestone.query.get_or_404(milestone_id)
    project = Project.query.get(m.project_id)
    
    # Check permissions
    is_manager = current_user.role in ["CEO", "Manager"]
    is_team_member = current_user in project.team
    
    if not is_manager and not is_team_member:
        return jsonify({"error": "Unauthorized"}), 403
    
    if request.method == "DELETE":
        if not is_manager:
            return jsonify({"error": "Only managers can delete milestones"}), 403
        db.session.delete(m)
        db.session.commit()
        return jsonify({"message": "Milestone deleted"}), 200
    
    data = request.get_json()
    
    # Employees/Freelancers can only update status
    if not is_manager:
        if "status" in data:
            m.status = data["status"]
        else:
            return jsonify({"error": "Employees can only update milestone status"}), 403
    else:
        # Managers have full update access
        if "title" in data: m.title = data["title"]
        if "description" in data: m.description = data["description"]
        if "status" in data: m.status = data["status"]
        if "due_date" in data:
            m.due_date = date.fromisoformat(data["due_date"]) if data["due_date"] else None
        
    db.session.commit()
    return jsonify({"message": "Milestone updated"}), 200