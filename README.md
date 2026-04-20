# CreativeColab

A unified business operations platform built for small-to-medium digital marketing agencies. It replaces the fragmented patchwork of email, WhatsApp and spreadsheets with a single source of truth for project intake, task allocation and client communication.

<br/>

## Key Features

### 1. For Clients
**Structured Intake**: Submit project requests through a formal form that captures all requirements, budgets and files upfront — no more chasing details over email.

**Live Transparency**: A real-time dashboard to track project status without needing to ping a manager for updates.

### 2. For Project Managers
**AI-Assisted Planning**: Automatically break down complex client briefs into actionable tasks across design, copy, SEO and ads using GenAI.

**Skill-Based Routing**: A team directory that lets you assign employees and freelancers based on their specific expertise and current bandwidth.

**Automated Workload Tracking**: Capacity updates in real-time as tasks are assigned, preventing team burnout before it happens.

### 3. For Employees & Freelancers
**Focused Dashboards**: A personalised view of assigned tasks, priorities and full project context so you can start working immediately.

**Secure Access**: Freelancers get full context for their assigned work but remain isolated from sensitive agency data and other client lists.

**Instant Feedback Loops**: Get notified the moment work is reviewed, with inline feedback to cut idle time.

### 4. For the CEO
**Agency Oversight**: A bird's-eye view of all active projects, deadlines and resource utilisation across the agency.

**Data-Driven Decisions**: Use actual capacity data to decide when to hire full-time staff versus bringing on freelancers.  

<br/>

## Tech Stack

**Backend:** Python, Flask, Flask-RESTful, SQLite, JWT  
**Frontend:** Vue.js 3, Vue Router, Tailwind CSS  

<br/>

## Instructions to Run

Navigate to the project root directory, then run the following commands on the terminsal:

### Backend
```bash
cd backend
pip install -r requirements.txt
python seed.py   #seeds the CEO account - use it to set up  agency profile & create other users
python app.py
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```
