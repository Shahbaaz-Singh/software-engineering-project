from flask import Blueprint, request, jsonify
from models import db, Project, Task, Comment, User
from routes.auth import token_required
from datetime import datetime, date
import os
try:
    from google import genai
except ImportError:
    genai = None
from werkzeug.utils import secure_filename
try:
    import pypdf
except ImportError:
    None

try:
    from docx import Document
except ImportError:
    None


client_bp = Blueprint("clients", __name__, url_prefix="/api/clients")

# Upload settings
UPLOAD_FOLDER = 'uploads'  # Relative path from backend folder
ALLOWED_EXTENSIONS = {'pdf', 'doc', 'docx', 'txt', 'png', 'jpg', 'jpeg', 'gif'}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

# Create uploads folder if it doesn't exist (in backend directory)
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def extract_text_from_pdf(filepath):
    """Extract text from PDF file"""
    try:
        text = ""
        with open(filepath, 'rb') as file:
            pdf_reader = pypdf.PdfReader(file)
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
        return text.strip()
    except:
        return ""


def extract_text_from_docx(filepath):
    """Extract text from Word document"""
    try:
        doc = Document(filepath)
        text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
        return text.strip()
    except:
        return ""


def extract_text_from_txt(filepath):
    """Extract text from TXT file"""
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            return file.read().strip()
    except:
        return ""


def extract_file_content(filepath, filename):
    """Extract text content from uploaded file"""
    ext = filename.rsplit('.', 1)[1].lower()

    if ext == 'pdf':
        return extract_text_from_pdf(filepath)
    elif ext in ['doc', 'docx']:
        return extract_text_from_docx(filepath)
    elif ext == 'txt':
        return extract_text_from_txt(filepath)
    elif ext in ['png', 'jpg', 'jpeg', 'gif']:
        return "[Image file uploaded - visual content]"
    else:
        return ""


def serialize_project_for_client(p):
    """Serialize project data for client view"""
    return {
        "project_id": p.project_id,
        "title": p.title,
        "description": p.description,
        "status": p.status,
        "priority": p.priority,
        "deadline": p.deadline.isoformat() if p.deadline else None,
        "budget": float(p.budget) if p.budget else None,
        "ai_summary": p.ai_summary,
        "file_path": p.file_path,
        "created_at": p.created_at.isoformat(),
        "completed_at": p.completed_at.isoformat() if p.completed_at else None,
        "manager": {
            "user_id": p.manager.user_id,
            "name": p.manager.name,
            "email": p.manager.email
        } if p.manager else None,
        "task_count": len(p.tasks),
        "total_tasks": len(p.tasks),
        "completed_tasks": len([t for t in p.tasks if t.status == "Done"]),
        "progress": round((len([m for m in p.milestones if m.status.lower() in ["completed", "done", "complete"]]) / len(p.milestones) * 100), 1) if p.milestones else (round((len([t for t in p.tasks if t.status == "Done"]) / len(p.tasks) * 100), 1) if len(p.tasks) > 0 else (100.0 if p.status == "Completed" else 0.0)),
        "milestones": [{
            "title": m.title,
            "status": "completed" if m.status.lower() in ["completed", "done", "complete"] else ("inprogress" if m.status.lower() in ["in-progress", "inprogress", "ongoing"] else "upcoming"),
            "date": m.due_date.isoformat() if m.due_date else None,
            "description": m.description
        } for m in p.milestones],
        "team": [{
            "user_id": u.user_id,
            "name": u.name,
            "role": u.role,
            "email": u.email,
            "avatar": u.name[:2].upper() if u.name else "??"
        } for u in p.team]
    }


# ── GET /api/clients/my-projects ─────────────────────────────────────────────
@client_bp.route("/my-projects", methods=["GET"])
@token_required
def get_my_projects(current_user):
    """Get all projects for the current client"""
    if current_user.role != "Client":
        return jsonify({"error": "This endpoint is for clients only"}), 403

    query = Project.query.filter_by(client_id=current_user.user_id)

    # Optional filters
    if request.args.get("status"):
        query = query.filter_by(status=request.args.get("status"))
    if request.args.get("priority"):
        query = query.filter_by(priority=request.args.get("priority"))

    projects = query.order_by(Project.created_at.desc()).all()
    return jsonify([serialize_project_for_client(p) for p in projects]), 200


# ── POST /api/clients/request-project ────────────────────────────────────────
@client_bp.route("/request-project", methods=["POST"])
@token_required
def request_project(current_user):
    """Client submits project request with DESCRIPTION and/or FILE - Gemini processes BOTH!"""
    if current_user.role != "Client":
        return jsonify({"error": "Only clients can submit project requests"}), 403

    # Get form data (multipart/form-data because we accept files)
    title = request.form.get("title")
    description = request.form.get("description", "")
    priority = request.form.get("priority", "Medium")
    deadline = request.form.get("deadline")
    budget = request.form.get("budget")

    # Validate
    if not title:
        return jsonify({"error": "title is required"}), 400

    # Client must provide EITHER description OR file (or BOTH)
    has_description = description and description.strip()
    has_file = 'file' in request.files and request.files['file'].filename != ''

    if not has_description and not has_file:
        return jsonify({"error": "Please provide either a description or upload a file (or both)"}), 400

    # HANDLE FILE UPLOAD (OPTIONAL)
    file_content = ""
    saved_filename = None

    if has_file:
        file = request.files['file']

        # Validate file
        if not allowed_file(file.filename):
            return jsonify({"error": f"File type not allowed. Allowed: {', '.join(ALLOWED_EXTENSIONS)}"}), 400

        # Check file size
        file.seek(0, os.SEEK_END)
        file_size = file.tell()
        file.seek(0)

        if file_size > MAX_FILE_SIZE:
            return jsonify({"error": "File too large. Maximum 10MB"}), 400

        try:
            # Save file temporarily
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            original_filename = secure_filename(file.filename)
            temp_filename = f"temp_{timestamp}_{original_filename}"
            temp_filepath = os.path.join(UPLOAD_FOLDER, temp_filename)
            file.save(temp_filepath)

            # EXTRACT TEXT from file (PDF, DOCX, TXT)
            file_content = extract_file_content(temp_filepath, original_filename)
            saved_filename = temp_filename

        except Exception as e:
            return jsonify({"error": f"Failed to process file: {str(e)}"}), 500

    # CREATE PROJECT
    project = Project(
        title=title,
        description=description,
        status="Todo",
        priority=priority,
        deadline=date.fromisoformat(deadline) if deadline else None,
        budget=float(budget) if budget else None,
        client_id=current_user.user_id,
        manager_id=None  # Pending approval
    )

    # GEMINI AI SUMMARY - Reads BOTH description + file content!
    try:
        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            raise Exception("No Gemini API key")

        client = genai.Client(api_key=api_key)

        # BUILD COMPREHENSIVE PROMPT with ALL information
        prompt = f"""
You are a professional project manager analyzing a client's project request.
Create a comprehensive, professional executive summary (2-3 sentences, max 100 words).

Project Details:
- Title: {project.title}
- Priority: {project.priority}
- Budget: ${project.budget if project.budget else 'Not specified'}
- Deadline: {project.deadline.isoformat() if project.deadline else 'Not specified'}
"""

        # ADD DESCRIPTION if client provided it
        if has_description:
            prompt += f"\n\nClient's Written Description:\n{description}\n"

        # ADD FILE CONTENT if client uploaded file
        if file_content:
            prompt += f"\n\nContent from Uploaded Document:\n{file_content[:2000]}\n"  # Limit to 2000 chars

        prompt += """

Analyze ALL the information above and create a clear professional summary that:
1. Describes what the client wants to achieve
2. Highlights key requirements and objectives
3. Mentions important constraints (budget, deadline)

Be concise and professional.
"""

        # GENERATE AI SUMMARY
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )
        ai_summary = response.text.strip()

    except Exception as e:
        # FALLBACK if Gemini fails
        print(f"Gemini error: {str(e)}. Using fallback.")

        ai_summary = f"Project '{project.title}' requested with {project.priority.lower()} priority. "

        if has_description:
            snippet = description[:150] + "..." if len(description) > 150 else description
            ai_summary += f"Requirements: {snippet} "

        if file_content:
            ai_summary += "Additional details provided in uploaded document. "

        if project.budget:
            ai_summary += f"Budget: ${float(project.budget):,.2f}. "

        ai_summary += "Pending manager approval."

    # STORE AI SUMMARY
    project.ai_summary = ai_summary

    # SAVE PROJECT
    db.session.add(project)
    db.session.commit()

    # RENAME FILE with proper project_id
    if saved_filename:
        old_path = os.path.join(UPLOAD_FOLDER, saved_filename)
        original_name = saved_filename.split('_', 2)[2]
        final_name = f"{project.project_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{original_name}"
        new_path = os.path.join(UPLOAD_FOLDER, final_name)

        try:
            os.rename(old_path, new_path)
            project.file_path = final_name
            db.session.commit()
        except:
            project.file_path = saved_filename  # Keep temp name if rename fails
            db.session.commit()

    return jsonify({
        "message": "Project request submitted successfully!",
        "project": serialize_project_for_client(project),
        "ai_summary": ai_summary,
        "has_file": saved_filename is not None,
        "sources_used": {
            "description": has_description,
            "file": has_file
        }
    }), 201


# ── GET /api/clients/pending-requests ────────────────────────────────────────
@client_bp.route("/pending-requests", methods=["GET"])
@token_required
def get_pending_requests(current_user):
    """Get all pending project requests for current client"""
    if current_user.role != "Client":
        return jsonify({"error": "This endpoint is for clients only"}), 403

    pending_projects = Project.query.filter_by(
        client_id=current_user.user_id,
        manager_id=None
    ).order_by(Project.created_at.desc()).all()

    return jsonify([serialize_project_for_client(p) for p in pending_projects]), 200


# ── PUT /api/clients/request/:id ──────────────────────────────────────────────
@client_bp.route("/request/<int:project_id>", methods=["PUT"])
@token_required
def update_request(current_user, project_id):
    """Client updates their pending project request"""
    if current_user.role != "Client":
        return jsonify({"error": "This endpoint is for clients only"}), 403

    project = Project.query.get_or_404(project_id)

    if project.client_id != current_user.user_id:
        return jsonify({"error": "You can only update your own requests"}), 403

    if project.manager_id is not None:
        return jsonify({"error": "Cannot update approved projects"}), 403

    data = request.get_json()

    if "title" in data:       project.title = data["title"]
    if "description" in data: project.description = data["description"]
    if "priority" in data:    project.priority = data["priority"]
    if "budget" in data:      project.budget = data["budget"]
    if "deadline" in data:
        project.deadline = date.fromisoformat(data["deadline"]) if data["deadline"] else None

    db.session.commit()
    return jsonify({
        "message": "Request updated successfully",
        "project": serialize_project_for_client(project)
    }), 200


# ── DELETE /api/clients/request/:id ───────────────────────────────────────────
@client_bp.route("/request/<int:project_id>", methods=["DELETE"])
@token_required
def cancel_request(current_user, project_id):
    """Client cancels pending request"""
    if current_user.role != "Client":
        return jsonify({"error": "This endpoint is for clients only"}), 403

    project = Project.query.get_or_404(project_id)

    if project.client_id != current_user.user_id:
        return jsonify({"error": "You can only cancel your own requests"}), 403

    if project.manager_id is not None:
        return jsonify({"error": "Cannot cancel approved projects"}), 403

    db.session.delete(project)
    db.session.commit()
    return jsonify({"message": "Request cancelled successfully"}), 200


# ── GET /api/clients/project/:id ──────────────────────────────────────────────
@client_bp.route("/project/<int:project_id>", methods=["GET"])
@token_required
def get_project_details(current_user, project_id):
    """Get project details"""
    if current_user.role != "Client":
        return jsonify({"error": "This endpoint is for clients only"}), 403

    project = Project.query.get_or_404(project_id)

    if project.client_id != current_user.user_id:
        return jsonify({"error": "You can only view your own projects"}), 403

    return jsonify(serialize_project_for_client(project)), 200


# ── GET /api/clients/project/:id/tasks ────────────────────────────────────────
@client_bp.route("/project/<int:project_id>/tasks", methods=["GET"])
@token_required
def get_project_tasks(current_user, project_id):
    """Get tasks for project"""
    if current_user.role != "Client":
        return jsonify({"error": "This endpoint is for clients only"}), 403

    project = Project.query.get_or_404(project_id)

    if project.client_id != current_user.user_id:
        return jsonify({"error": "You can only view tasks from your own projects"}), 403

    tasks = Task.query.filter_by(project_id=project_id).order_by(Task.created_at.desc()).all()

    return jsonify([{
        "task_id": t.task_id,
        "title": t.title,
        "description": t.description,
        "status": t.status,
        "hours": float(t.hours) if t.hours else None,
        "due_date": t.due_date.isoformat() if t.due_date else None,
        "created_at": t.created_at.isoformat(),
        "assignee": {
            "user_id": t.assignee.user_id,
            "name": t.assignee.name
        } if t.assignee else None
    } for t in tasks]), 200


# ── GET /api/clients/project/:id/comments ─────────────────────────────────────
@client_bp.route("/project/<int:project_id>/comments", methods=["GET"])
@token_required
def get_project_comments(current_user, project_id):
    """Get comments (public only)"""
    if current_user.role != "Client":
        return jsonify({"error": "This endpoint is for clients only"}), 403

    project = Project.query.get_or_404(project_id)

    if project.client_id != current_user.user_id:
        return jsonify({"error": "You can only view comments from your own projects"}), 403

    comments = Comment.query.filter_by(project_id=project_id).order_by(Comment.created_at.asc()).all()
    public_comments = [c for c in comments if not c.is_internal]

    return jsonify([{
        "comment_id": c.comment_id,
        "message": c.message,
        "task_id": c.task_id,
        "created_at": c.created_at.isoformat(),
        "sender": {
            "user_id": c.sender_id,
            "name": c.sender.name if c.sender else "Unknown",
            "role": c.sender.role if c.sender else None
        }
    } for c in public_comments]), 200


# ── POST /api/clients/project/:id/comment ─────────────────────────────────────
@client_bp.route("/project/<int:project_id>/comment", methods=["POST"])
@token_required
def add_comment(current_user, project_id):
    """Add comment to project"""
    if current_user.role != "Client":
        return jsonify({"error": "This endpoint is for clients only"}), 403

    project = Project.query.get_or_404(project_id)

    if project.client_id != current_user.user_id:
        return jsonify({"error": "You can only comment on your own projects"}), 403

    data = request.get_json()
    if not data.get("message"):
        return jsonify({"error": "message is required"}), 400

    comment = Comment(
        project_id=project_id,
        task_id=data.get("task_id"),
        sender_id=current_user.user_id,
        message=data["message"],
        is_internal=False
    )
    db.session.add(comment)
    db.session.commit()

    return jsonify({
        "message": "Comment added successfully",
        "comment": {
            "comment_id": comment.comment_id,
            "message": comment.message,
            "created_at": comment.created_at.isoformat(),
            "sender": {
                "user_id": current_user.user_id,
                "name": current_user.name,
                "role": current_user.role
            }
        }
    }), 201


# ── GET /api/clients/dashboard-stats ──────────────────────────────────────────
@client_bp.route("/dashboard-stats", methods=["GET"])
@token_required
def get_dashboard_stats(current_user):
    """Get dashboard stats"""
    if current_user.role != "Client":
        return jsonify({"error": "This endpoint is for clients only"}), 403

    all_projects = Project.query.filter_by(client_id=current_user.user_id).all()

    total = len(all_projects)
    # A request is pending only if it's not yet completed and has no manager
    pending = len([p for p in all_projects if p.manager_id is None and p.status != "Completed"])
    ongoing = len([p for p in all_projects if p.status == "InProgress"])
    completed = len([p for p in all_projects if p.status == "Completed"])
    total_budget = sum([float(p.budget) if p.budget else 0 for p in all_projects])

    return jsonify({
        "total_projects": total,
        "pending_requests": pending,
        "ongoing_projects": ongoing,
        "completed_projects": completed,
        "total_budget_spent": total_budget
    }), 200


# ── GET /api/clients/activity-feed ────────────────────────────────────────────
# @cliuired
# def get_activity_feed(current_user):
#     """Get recent activity"""
#     if current_user.role != "Client":
#         return jsonify({"error": "This endpoint is for clients only"}), 403

#     project_ids = [p.project_id for p in Project.query.filter_by(client_id=current_user.user_id).all()]

#     recent_comments = Comment.query.filter(
#         Comment.project_id.in_(project_ids),
#         Comment.is_internal == False
#     ).order_by(Comment.created_at.desc()).limit(10).all()

#     activities = []
#     for c in recent_comments:
#         activities.append({
#             "id": c.comment_id,
#             "type": "comment",
#             "message": f"{c.sender.name if c.sender else 'Someone'} commented on {c.project.title if c.project else 'a project'}",
#             "detail": c.message[:100] + "..." if len(c.message) > 100 else c.message,
#             "created_at": c.created_at.isoformat(),
#             "project_id": c.project_id
#         })

#     return jsonify(activities), 200ent_bp.route("/activity-feed", methods=["GET"])
# @token_req