from flask import Blueprint, jsonify, request
from models import db, User, Project, Task, Comment, Agency
from routes.auth import token_required
from sqlalchemy import func
from datetime import datetime, timedelta

manager_bp = Blueprint("manager", __name__, url_prefix="/api/manager")

@manager_bp.route("/dashboard", methods=["GET"])
@token_required
def get_dashboard(current_user):
    # Both Managers and CEOs should be able to see this view
    if current_user.role not in ["Manager", "CEO"]:
        return jsonify({"error": "Access denied"}), 403

    # Stats logic
    total_projects = Project.query.count()
    active_projects = Project.query.filter(Project.status.in_(["Todo", "InProgress"])).count()
    pending_requests = Project.query.filter(Project.manager_id == None).count()
    team_members_count = User.query.filter(User.role.in_(["Employee", "Manager"])).count()

    stats = [
        { "label": "Total Projects", "value": str(total_projects), "trend": "+0%", "trendType": "neutral" },
        { "label": "Active Projects", "value": str(active_projects), "trend": "+0", "trendType": "neutral" },
        { "label": "Pending Requests", "value": str(pending_requests), "trend": "+0", "trendType": "neutral" },
        { "label": "Team Members", "value": str(team_members_count), "trend": "0%", "trendType": "neutral" },
    ]

    # Recent Client Requests (manager_id is None)
    recent_requests_objs = Project.query.filter(Project.manager_id == None).order_by(Project.created_at.desc()).limit(5).all()
    recent_requests = [{
        "id": p.project_id,
        "title": p.title,
        "client": p.client.name if p.client else "Unknown",
        "budget": f"₹{int(p.budget):,}" if p.budget else "N/A",
        "priority": p.priority,
        "created_at": p.created_at.strftime("%b %d"),
        "status": p.status
    } for p in recent_requests_objs]

    # Project Progress (Active projects)
    progress_projects_objs = Project.query.filter(Project.status == "InProgress").limit(5).all()
    project_progress = []
    for p in progress_projects_objs:
        total_tasks = len(p.tasks)
        completed_tasks = len([t for t in p.tasks if t.status == "Done"])
        progress = round((completed_tasks / total_tasks * 100), 1) if total_tasks > 0 else 0
        project_progress.append({
            "id": p.project_id,
            "name": p.title,
            "progress": progress,
            "status": p.status,
            "deadline": p.deadline.strftime("%b %d") if p.deadline else "No date"
        })

    # Activity Feed (Recent comments and project creations)
    activities = []
    
    # Recent comments
    recent_comments = Comment.query.order_by(Comment.created_at.desc()).limit(5).all()
    for c in recent_comments:
        activities.append({
            "id": f"comment_{c.comment_id}",
            "type": "comment",
            "title": f"New Comment on {c.project.title if c.project else 'Project'}",
            "description": f"{c.sender.name}: {c.message[:50]}...",
            "timestamp": c.created_at.strftime("%H:%M %p"),
            "icon_type": "message-square"
        })

    # Recent projects
    recent_projects = Project.query.order_by(Project.created_at.desc()).limit(5).all()
    for p in recent_projects:
        activities.append({
            "id": f"project_{p.project_id}",
            "type": "project",
            "title": f"New Project Request: {p.title}",
            "description": f"From {p.client.name if p.client else 'Client'}",
            "timestamp": p.created_at.strftime("%H:%M %p"),
            "icon_type": "briefcase"
        })

    # Sort activities by timestamp (ignoring the exact time for this mock, but ideally we'd use raw datetime)
    # For now, let's just return them
    activities = activities[:8]

    return jsonify({
        "stats": stats,
        "recent_requests": recent_requests,
        "project_progress": project_progress,
        "activity_feed": activities
    }), 200

@manager_bp.route("/agency", methods=["GET"])
@token_required
def get_agency(current_user):
    if current_user.role not in ["Manager", "CEO"]:
        return jsonify({"error": "Access denied"}), 403
    agency = Agency.query.first()
    if not agency:
        # Create default agency if none exists
        agency = Agency(name="Antigravity Agency", tagline="The Future of Work")
        db.session.add(agency)
        db.session.commit()
    
    return jsonify({
        "name": agency.name,
        "tagline": agency.tagline,
        "address": agency.address,
        "website": agency.website,
        "email": agency.email,
        "phone": agency.phone
    }), 200

@manager_bp.route("/agency", methods=["PUT"])
@token_required
def update_agency(current_user):
    if current_user.role not in ["Manager", "CEO"]:
        return jsonify({"error": "Access denied"}), 403
    agency = Agency.query.first()
    if not agency:
        agency = Agency(name="New Agency")
        db.session.add(agency)
    
    data = request.get_json()
    if "name" in data: agency.name = data["name"]
    if "tagline" in data: agency.tagline = data["tagline"]
    if "address" in data: agency.address = data["address"]
    if "website" in data: agency.website = data["website"]
    if "email" in data: agency.email = data["email"]
    if "phone" in data: agency.phone = data["phone"]
    
    db.session.commit()
    return jsonify({"message": "Agency updated"}), 200
