from flask import Blueprint, jsonify
from models import db, User, Project, Task, Comment
from routes.auth import token_required
from sqlalchemy import func
from datetime import datetime, timedelta

ceo_bp = Blueprint("ceo", __name__, url_prefix="/api/ceo")

@ceo_bp.route("/dashboard", methods=["GET"])
@token_required
def get_dashboard(current_user):
    if current_user.role != "CEO":
        return jsonify({"error": "Access denied"}), 403

    # Metrics
    total_clients = User.query.filter_by(role="Client").count()
    active_projects = Project.query.filter(Project.status.in_(["Todo", "InProgress"])).count()
    completed_projects = Project.query.filter_by(status="Completed").count()
    
    # Revenue (Sum of budget for completed projects)
    total_revenue_result = db.session.query(func.sum(Project.budget)).filter_by(status="Completed").scalar()
    total_revenue = float(total_revenue_result) if total_revenue_result else 0.0

    # Monthly growth: compare completed revenue this month against last month
    now = datetime.utcnow()
    current_month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    previous_month_end = current_month_start - timedelta(seconds=1)
    previous_month_start = previous_month_end.replace(day=1, hour=0, minute=0, second=0, microsecond=0)

    current_month_revenue = db.session.query(func.coalesce(func.sum(Project.budget), 0)).filter(
        Project.status == 'Completed',
        Project.completed_at >= current_month_start,
        Project.completed_at <= now
    ).scalar() or 0.0

    previous_month_revenue = db.session.query(func.coalesce(func.sum(Project.budget), 0)).filter(
        Project.status == 'Completed',
        Project.completed_at >= previous_month_start,
        Project.completed_at <= previous_month_end
    ).scalar() or 0.0

    if previous_month_revenue == 0:
        if current_month_revenue == 0:
            monthly_growth_value = '0%'
            monthly_growth_type = 'neutral'
        else:
            monthly_growth_value = 'New'
            monthly_growth_type = 'up'
    else:
        growth_percent = ((current_month_revenue - previous_month_revenue) / previous_month_revenue) * 100
        monthly_growth_value = f"{growth_percent:+.0f}%"
        monthly_growth_type = 'up' if growth_percent > 0 else 'down' if growth_percent < 0 else 'neutral'
    
    metrics = [
        {
            "label": "Total Revenue",
            "value": f"₹{int(total_revenue):,}",
            "trend": "",
            "trendType": "neutral",
            "iconName": "DollarSign"
        },
        {
            "label": "Monthly Growth",
            "value": monthly_growth_value,
            "trend": "",
            "trendType": monthly_growth_type,
            "iconName": "TrendingUp"
        },
        {
            "label": "Active Projects",
            "value": str(active_projects),
            "trend": "",
            "trendType": "neutral",
            "iconName": "Layers"
        },
        {
            "label": "Total Clients",
            "value": str(total_clients),
            "trend": "",
            "trendType": "neutral",
            "iconName": "Users"
        }
    ]

    # Project Health
    blocked_projects = Project.query.filter_by(status="Blocked").count()
    project_health = {
        "series": [active_projects, completed_projects, blocked_projects],
        "labels": ["Active", "Completed", "Delayed"]
    }

    # Team Workload (Top 6 employees)
    employees = User.query.filter_by(role="Employee").limit(6).all()
    team_labels = []
    completed_tasks = []
    ongoing_tasks = []
    for emp in employees:
        team_labels.append(emp.name.split()[0])
        completed = Task.query.filter_by(assigned_to=emp.user_id, status="Done").count()
        ongoing = Task.query.filter(Task.assigned_to == emp.user_id, Task.status.in_(["Todo", "InProgress", "Review"])).count()
        completed_tasks.append(completed)
        ongoing_tasks.append(ongoing)

    team_workload = {
        "categories": team_labels if team_labels else ["No Team Data"],
        "series": [
            {
                "name": "Completed Tasks",
                "data": completed_tasks if completed_tasks else [0]
            },
            {
                "name": "Ongoing Tasks",
                "data": ongoing_tasks if ongoing_tasks else [0]
            }
        ]
    }

    # Recent Activity (Mocked using real latest projects)
    latest_projects = Project.query.order_by(Project.created_at.desc()).limit(5).all()
    recent_activity = []
    for i, proj in enumerate(latest_projects):
        recent_activity.append({
            "id": proj.project_id,
            "type": "project_created",
            "title": f"Project: {proj.title}",
            "timestamp": proj.created_at.strftime("%b %d, %Y"),
            "iconName": "PlusCircle",
            "color": "text-emerald-500 bg-emerald-500/10",
            "description": f"Status: {proj.status}, Budget: ${proj.budget or 0}"
        })
    if not recent_activity:
        recent_activity = [
            {
             "id": 1,
             "type": "placeholder",
             "title": "No Activity Yet",
             "timestamp": "Now",
             "iconName": "Clock",
             "color": "text-slate-500 bg-slate-500/10",
             "description": "Start by creating projects or users."
            }
        ]

    # Compute Real Revenue Chart
    # Group completed projects by month for the current year
    current_year = datetime.utcnow().year
    projects_this_year = Project.query.filter(
        func.extract('year', Project.completed_at) == current_year,
        Project.status == "Completed"
    ).all()
    
    monthly_revenue = {month: 0 for month in range(1, 13)}
    for p in projects_this_year:
        month = p.completed_at.month
        monthly_revenue[month] += float(p.budget or 0)
        
    revenue_chart = {
        "categories": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
        "series": [
            {"name": "Revenue (INR)", "data": [monthly_revenue[m] for m in range(1, 13)]}
        ]
    }

    # Client Insights Section
    month_start = datetime.utcnow().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    new_clients_this_month = User.query.filter(User.role == "Client", User.created_at >= month_start).count()
    
    # Calculate active vs inactive clients correctly
    # Active if they have a project that is Todo or InProgress
    active_clients_count = db.session.query(Project.client_id).filter(Project.status.in_(["Todo", "InProgress"])).distinct().count()
    inactive_clients_count = total_clients - active_clients_count
    retention_rate = int((active_clients_count / total_clients) * 100) if total_clients > 0 else 100

    client_insights = {
        "new_clients": new_clients_this_month,
        "active_clients": active_clients_count,
        "inactive_clients": inactive_clients_count,
        "retention_rate": f"{retention_rate}%"
    }

    return jsonify({
        "metrics": metrics,
        "project_health": project_health,
        "team_workload": team_workload,
        "recent_activity": recent_activity,
        "revenue_chart": revenue_chart,
        "client_insights": client_insights
    }), 200
