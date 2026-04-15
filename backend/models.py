from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class User(db.Model):
    __tablename__ = "users"

    user_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    password = db.Column(db.String(255), nullable=False)

    role = db.Column(
        db.Enum('CEO', 'Manager', 'Employee', 'Client', name="role_enum"),
        nullable=False
    )

    is_freelancer = db.Column(db.Boolean, default=False)
    skills = db.Column(db.Text)
    bio = db.Column(db.Text)
    phone = db.Column(db.String(20))
    company = db.Column(db.String(100))
    github = db.Column(db.String(200))
    linkedin = db.Column(db.String(200))
    twitter = db.Column(db.String(200))
    industry = db.Column(db.String(100))
    location = db.Column(db.String(100))
    website = db.Column(db.String(200))
    rating = db.Column(db.Float, default=5.0)
    managed_projects = db.relationship(
        "Project",
        foreign_keys="Project.manager_id",
        backref="manager",
        lazy=True
    )

    client_projects = db.relationship(
        "Project",
        foreign_keys="Project.client_id",
        backref="client",
        lazy=True
    )

    assigned_tasks = db.relationship(
        "Task",
        foreign_keys="Task.assigned_to",
        backref="assignee",
        lazy=True
    )
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    @property
    def active_task_count(self):
        """Count of tasks assigned to this user that are not 'Done'."""
        return sum(1 for task in self.assigned_tasks if task.status != 'Done')

    def __repr__(self):
        return f"<User {self.name}>"

class Agency(db.Model):
    __tablename__ = "agency_details"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    tagline = db.Column(db.String(255))
    address = db.Column(db.Text)
    website = db.Column(db.String(255))
    email = db.Column(db.String(255))
    phone = db.Column(db.String(20))



# Association table for project team members
project_team = db.Table(
    "project_team",
    db.Column("project_id", db.Integer, db.ForeignKey("projects.project_id"), primary_key=True),
    db.Column("user_id", db.Integer, db.ForeignKey("users.user_id"), primary_key=True)
)

class Project(db.Model):
    __tablename__ = "projects"

    project_id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)

    file_path = db.Column(db.String(500))
    ai_summary = db.Column(db.Text)

    client_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), index=True)
    manager_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), index=True)

    status = db.Column(
        db.Enum('Todo', 'InProgress', 'Completed', 'Blocked', name="project_status"),
        nullable=False,
        default='Todo'
    )

    priority = db.Column(
        db.Enum('Low', 'Medium', 'High', name="priority_enum"),
        nullable=False,
        default='Medium'
    )

    deadline = db.Column(db.Date)
    budget = db.Column(db.Numeric(10, 2))

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    completed_at = db.Column(db.DateTime)

    tasks = db.relationship("Task", backref="project", lazy=True, cascade="all, delete-orphan")
    comments = db.relationship("Comment", backref="project", lazy=True, cascade="all, delete-orphan")
    milestones = db.relationship("Milestone", backref="project", lazy=True, cascade="all, delete-orphan")
    
    # Team members (Many-to-Many)
    team = db.relationship("User", secondary=project_team, backref=db.backref("team_projects", lazy=True))

    def __repr__(self):
        return f"<Project {self.title}>"



class Milestone(db.Model):
    __tablename__ = "milestones"
    milestone_id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey("projects.project_id"), nullable=False, index=True)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    status = db.Column(
        db.Enum('upcoming', 'in-progress', 'completed', name="milestone_status"),
        nullable=False,
        default='upcoming'
    )
    due_date = db.Column(db.Date)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Milestone {self.title}>"



class Task(db.Model):
    __tablename__ = "tasks"

    task_id = db.Column(db.Integer, primary_key=True)

    project_id = db.Column(
        db.Integer,
        db.ForeignKey("projects.project_id"),
        nullable=False,
        index=True
    )

    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)

    assigned_to = db.Column(db.Integer, db.ForeignKey("users.user_id"))

    status = db.Column(
        db.Enum(
            'Todo',
            'InProgress',
            'Blocked',
            'Review',
            'Done',
            name="task_status"
        ),
        nullable=False,
        default='Todo'
    )

    hours = db.Column(db.Numeric(5, 2))
    due_date = db.Column(db.Date)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    comments = db.relationship("Comment", backref="task", lazy=True)

    def __repr__(self):
        return f"<Task {self.title}>"



class Comment(db.Model):
    __tablename__ = "comments"

    comment_id = db.Column(db.Integer, primary_key=True)

    project_id = db.Column(
        db.Integer,
        db.ForeignKey("projects.project_id"),
        nullable=False,
        index=True
    )

    task_id = db.Column(
        db.Integer,
        db.ForeignKey("tasks.task_id"),
        nullable=True
    )

    sender_id = db.Column(
        db.Integer,
        db.ForeignKey("users.user_id"),
        nullable=False
    )

    message = db.Column(db.Text, nullable=False)
    is_internal = db.Column(db.Boolean, default=False)

    sender = db.relationship( #some change here
        "User",
        foreign_keys=[sender_id],
        backref="sent_comments",
        lazy=True
    )

    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Comment {self.comment_id}>"