from flask import Flask
from flask_cors import CORS
from models import db
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

# Configure CORS more explicitly to avoid issues with preflight requests
CORS(app, resources={r"/api/*": {"origins": ["http://localhost:5173", "http://localhost:5174"]}}, supports_credentials=True)

# Register blueprints
from routes.auth import auth_bp
from routes.projects import projects_bp
from routes.tasks import tasks_bp
from routes.users import users_bp
from routes.comments import comments_bp
from routes.clients import client_bp
from routes.ceo import ceo_bp
from routes.manager import manager_bp
from routes.search import search_bp

app.register_blueprint(auth_bp)
app.register_blueprint(projects_bp)
app.register_blueprint(tasks_bp)
app.register_blueprint(users_bp)
app.register_blueprint(comments_bp)
app.register_blueprint(client_bp)
app.register_blueprint(ceo_bp)
app.register_blueprint(manager_bp)
app.register_blueprint(search_bp)

from models import User, Project, Task, Comment

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)