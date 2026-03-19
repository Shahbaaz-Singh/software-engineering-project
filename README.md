
# CreativeColab

A unified business operations platform built for small-to-medium digital marketing agencies. It replaces the fragmented patchwork of email, WhatsApp and spreadsheets with a single source of truth for project intake, task allocation and client communication.

## Key Features


### For Clients

**Structured Intake**: Submit project requests through a formal form that captures all requirements, budgets and files upfront (no more chasing details via email).

**Live Transparency**: A real-time dashboard to track project status without needing to ping a manager for updates every single time.


### For Project Managers

**AI-Assisted Planning**: Automatically break down complex client briefs into actionable tasks for design, copy, SEO or ads etc using GenAI.

**Skill-Based Routing**: A team directory that lets you assign employees & freelancers to projects based on their specific expertise and current bandwidth.

**Automated Workload Tracking**: Capacity sheets update in real-time as tasks are assigned, preventing team burnout before it happens.


### For Employees & Freelancers

**Focused Dashboards**: A personalized view of assigned tasks, priorities and full project context so you can start working immediately.

**Secure Access**: Freelancers get full project context for their assigned work but remain isolated from sensitive agency data or other client lists.

**Instant Feedback Loops**: Get notified the second work is reviewed with inline feedback to reduce idle time.


### For the CEO

**Agency Oversight**: A bird’s-eye view of all active projects, deadlines and resource utilization.

**Data-Driven Decisions**: Use actual capacity data to decide when to hire full-time staff versus bringing on more freelancers.


## Project Structure

/backend: Flask REST API with RBAC. SQLite database. 

/frontend: Vue.js 3 single-page application for the user interface. 


## Quick Start

Backend: Navigate to /backend, run `pip install -r requirements.txt` and run `python app.py`. 

Frontend: Navigate to /frontend, run `npm install` then `npm run dev`.
