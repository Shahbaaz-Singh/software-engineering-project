from app import app, db
from models import User, Agency
from werkzeug.security import generate_password_hash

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
            role="CEO"
        )
        manager = User(
            name="Arjun Sharma",
            email="manager@creativecloud.com",
            password=generate_password_hash("password123"),
            role="Manager"
        )
        employee = User(
            name="Rohan Verma",
            email="employee@creativecloud.com",
            password=generate_password_hash("password123"),
            role="Employee"
        )
        freelancer = User(
            name="Naval Ravikant",
            email="freelancer@creativecloud.com",
            password=generate_password_hash("password123"),
            role="Employee",
            is_freelancer=True
        )
        client = User(
            name="Priya Singh",
            email="client@creativecloud.com",
            password=generate_password_hash("password123"),
            role="Client"
        )
        
        db.session.add_all([ceo, manager, employee, freelancer, client])
        db.session.commit()
        print("Successfully seeded dummy users (CEO, Manager, Employee, Freelancer, Client) into standard DB schema.")
    else:
        print("Database already contains users. Skipping seed.")
