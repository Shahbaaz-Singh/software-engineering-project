from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import jwt
import datetime
from models import db, User
from config import Config

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


# ── JWT helpers ───────────────────────────────────────────────────────────────

def create_token(user):
    payload = {
        "user_id": user.user_id,
        "role": user.role,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(days=7)
    }
    return jwt.encode(payload, Config.JWT_SECRET_KEY, algorithm="HS256")


def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get("Authorization", "").replace("Bearer ", "")
        if not token:
            return jsonify({"error": "Token missing"}), 401
        try:
            data = jwt.decode(token, Config.JWT_SECRET_KEY, algorithms=["HS256"])
            current_user = User.query.get(data["user_id"])
            if not current_user:
                return jsonify({"error": "User not found"}), 401
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "Token expired"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"error": "Invalid token"}), 401
        return f(current_user, *args, **kwargs)
    return decorated


# ── POST /api/auth/create_user ───────────────────────────────────────────────────

@auth_bp.route("/create_user", methods=["POST"])
@token_required
def create_user(current_user):
    data = request.get_json()

    for field in ["name", "email", "password", "role"]:
        if not data.get(field):
            return jsonify({"error": f"{field} is required"}), 400

    new_role = data["role"].title()
    if new_role.lower() == "ceo":
        new_role = "CEO"
    elif new_role.lower() == "employee" and data.get("is_freelancer"):
        pass # Handle freelancer mapping below
        
    frontend_role = data["role"].lower()
    
    # Map frontend requested role to DB schema
    db_role = "Employee" if frontend_role == "freelancer" else ("CEO" if frontend_role == "ceo" else frontend_role.title())
    is_freelancer = True if frontend_role == "freelancer" else False

    if db_role not in ["CEO", "Manager", "Employee", "Client"]:
        return jsonify({"error": "Invalid role"}), 400

    # Role checks
    current_role = current_user.role.lower()
    allowed_from_ceo = ["manager", "employee", "freelancer", "client"]
    allowed_from_manager = ["employee", "freelancer", "client"]
    
    if current_role == "ceo":
        if frontend_role not in allowed_from_ceo:
            return jsonify({"error": "CEO cannot create this role"}), 403
    elif current_role == "manager":
        if frontend_role not in allowed_from_manager:
            return jsonify({"error": "Manager cannot create this role"}), 403
    else:
        return jsonify({"error": "Unauthorized to create users"}), 403

    if User.query.filter_by(email=data["email"]).first():
        return jsonify({"error": "Email already registered"}), 409

    user = User(
        name=data["name"],
        email=data["email"],
        password=generate_password_hash(data["password"]),
        role=db_role,
        is_freelancer=is_freelancer,
        skills=data.get("skills"),
        phone=data.get("phone")
    )
    db.session.add(user)
    db.session.commit()

    return jsonify({
        "message": "User created successfully",
        "user": {
            "user_id": user.user_id,
            "name": user.name,
            "email": user.email,
            "role": frontend_role, # return the frontend expected role
            "is_freelancer": user.is_freelancer
        }
    }), 201


# ── POST /api/auth/login ──────────────────────────────────────────────────────

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    if not data.get("email") or not data.get("password"):
        return jsonify({"error": "Email and password required"}), 400

    user = User.query.filter_by(email=data["email"]).first()

    if not user or not check_password_hash(user.password, data["password"]):
        return jsonify({"error": "Invalid credentials"}), 401

    return jsonify({
        "message": "Login successful",
        "token": create_token(user),
        "user": {
            "user_id": user.user_id,
            "name": user.name,
            "email": user.email,
            "role": user.role.lower(),
            "is_freelancer": user.is_freelancer
        }
    }), 200


# ── GET /api/auth/me ──────────────────────────────────────────────────────────

@auth_bp.route("/me", methods=["GET"])
@token_required
def me(current_user):
    return jsonify({
        "user_id": current_user.user_id,
        "name": current_user.name,
        "email": current_user.email,
        "role": current_user.role.lower(),
        "is_freelancer": current_user.is_freelancer,
        "skills": current_user.skills,
        "phone": current_user.phone,
        "created_at": current_user.created_at.isoformat()
    }), 200