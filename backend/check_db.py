from app import app
from models import db, User, Project

with app.app_context():
    users = User.query.all()
    projects = Project.query.all()
    print(f"Total Users: {len(users)}")
    print(f"Total Projects: {len(projects)}")
    for user in users:
        print(f"User: {user.name}, Role: {user.role}, Email: {user.email}")
