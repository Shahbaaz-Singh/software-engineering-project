from app import app, db
from models import User, Agency, Project, Task, Comment
from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta

with app.app_context():
    # Make sure all models are created
    db.create_all()
    
    # Check if Agency empty
    if Agency.query.count() == 0:
        agency = Agency(
            name="CreativeCloud AI",
            tagline="The Future of Digital Experiences",
            address="Level 15, Cyber Hub, Bengaluru, India",
            website="https://creativecloud.ai",
            email="contact@creativecloud.ai",
            phone="+91 80 4455 6677"
        )
        db.session.add(agency)
        db.session.commit()
        print("Seeded agency details.")

    # Check if empty before seeding
    if User.query.count() == 0:
        # User seeding logic...
        ceo = User(
            name="Vikram Malhotra",
            email="ceo@creativecloud.com",
            password=generate_password_hash("password123"),
            role="CEO",
            rating=5.0
        )
        # manager = User(
        #     name="Arjun Sharma",
        #     email="manager@creativecloud.com",
        #     password=generate_password_hash("password123"),
        #     role="Manager",
        #     rating=4.8,
        #     location="Bengaluru, India"
        # )
        # employee = User(
        #     name="Rohan Verma",
        #     email="employee@creativecloud.com",
        #     password=generate_password_hash("password123"),
        #     role="Employee",
        #     skills="Vue 3, Tailwind, Node.js",
        #     bio="Full-stack developer with a passion for clean code and responsive design.",
        #     rating=4.9,
        #     location="Mumbai, India"
        # )
        # freelancer = User(
        #     name="Naval Ravikant",
        #     email="freelancer@creativecloud.com",
        #     password=generate_password_hash("password123"),
        #     role="Employee",
        #     is_freelancer=True,
        #     skills="Architecture, Strategy, Angel Investing",
        #     bio="Specialist in high-level system architecture and early-stage strategy.",
        #     rating=4.7,
        #     location="Remote",
        #     company="AirChat"
        # )
        # client = User(
        #     name="Priya Singh",
        #     email="client@creativecloud.com",
        #     password=generate_password_hash("password123"),
        #     role="Client"
        # )
        
        db.session.add_all([ceo])
        db.session.commit()
        print("Successfully seeded dummy users with ratings and profiles.")
    else:
        print("Database already contains users. Skipping seed.")

    # # Seed Projects if empty
    # if Project.query.count() == 0:
    #     client = User.query.filter_by(role="Client").first()
    #     manager = User.query.filter_by(role="Manager").first()
    #     employee = User.query.filter_by(role="Employee").first()

        # p1 = Project(
        #     title="E-commerce Platform Redesign",
        #     description="Complete overhaul of the existing e-commerce dashboard and mobile app.",
        #     client_id=client.user_id,
        #     manager_id=manager.user_id,
        #     status="InProgress",
        #     priority="High",
        #     budget=500000.00,
        #     deadline=datetime.utcnow().date() + timedelta(days=30)
        # )

        # p2 = Project(
        #     title="Mobile Banking App",
        #     description="Developing a secure mobile banking application with biometric auth.",
        #     client_id=client.user_id,
        #     manager_id=manager.user_id,
        #     status="Todo",
        #     priority="Medium",
        #     budget=850000.00,
        #     deadline=datetime.utcnow().date() + timedelta(days=45)
        # )

        # p3 = Project(
        #     title="AI Chatbot Integration",
        #     description="Integrating a GPT-based chatbot into the customer support portal.",
        #     client_id=client.user_id,
        #     manager_id=None, # Pending Request
        #     status="Todo",
        #     priority="Low",
        #     budget=150000.00,
        #     deadline=datetime.utcnow().date() + timedelta(days=15)
        # )

        # db.session.add_all([p1, p2, p3])
        # db.session.commit()

        # Seed Tasks for p1
        # t1 = Task(
        #     project_id=p1.project_id,
        #     title="UI/UX Wireframes",
        #     description="Create high-fidelity wireframes for the home page.",
        #     assigned_to=employee.user_id,
        #     status="Done",
        #     due_date=datetime.utcnow().date() + timedelta(days=5)
        # )
        # t2 = Task(
        #     project_id=p1.project_id,
        #     title="Database Schema Design",
        #     description="Design the new product and user models.",
        #     assigned_to=employee.user_id,
        #     status="InProgress",
        #     due_date=datetime.utcnow().date() + timedelta(days=10)
        # )
        # t3 = Task(
        #     project_id=p1.project_id,
        #     title="API Integration",
        #     description="Connect the frontend to the payment gateway.",
        #     assigned_to=None,
        #     status="Todo",
        #     due_date=datetime.utcnow().date() + timedelta(days=20)
        # )

        # db.session.add_all([t1, t2, t3])
        
        # # Seed Comments
        # c1 = Comment(
        #     project_id=p1.project_id,
        #     sender_id=client.user_id,
        #     message="Looking forward to the new designs!"
        # )
        # c2 = Comment(
        #     project_id=p1.project_id,
        #     sender_id=manager.user_id,
        #     message="Team is working on the wireframes currently.",
        #     is_internal=True
        # )

        # db.session.add_all([c1, c2])
        # db.session.commit()
        print("Successfully seeded projects, tasks, and comments.")
    # else:
    #     print("Database already contains projects. Skipping project seed.")
from datetime import timedelta
