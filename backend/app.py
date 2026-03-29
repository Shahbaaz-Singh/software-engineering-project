from flask import Flask
from flask_cors import CORS
from models import db
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
CORS(app)

# Register blueprints
from routes.auth import auth_bp
from routes.projects import projects_bp
from routes.tasks import tasks_bp
from routes.users import users_bp
from routes.comments import comments_bp
from routes.clients import clients_bp

app.register_blueprint(auth_bp)
app.register_blueprint(projects_bp)
app.register_blueprint(tasks_bp)
app.register_blueprint(users_bp)
app.register_blueprint(comments_bp)
app.register_blueprint(clients_bp)

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)