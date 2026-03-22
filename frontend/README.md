# CreativeCloud - Frontend

Welcome to the **CreativeCloud** frontend. This is a modern, high-performance SaaS application built for creative agencies to manage projects, clients, and teams with a sleek, "Gen-Z" friendly aesthetic.

---

## Overview

CreativeCloud provides a unified platform for four distinct user roles, ensuring efficient management from project inception to final delivery:
- **CEO Dashboard**: High-level agency analytics, revenue tracking, and project health overview.
- **Manager Portal**: Day-to-day operations, project planning, client requests, and team/freelancer coordination.
- **Employee/Freelancer Workspace**: Task execution, progress tracking, project history, and collaborative messaging.
- **Client Interface**: Direct transparency on project milestones, request submission, and seamless communication with the agency.

---

## Tech Stack

This project leverages cutting-edge web technologies to deliver a premium user experience:
- **Framework**: [Vue 3](https://vuejs.org/) (Composition API)
- **Build Tool**: [Vite 7](https://vitejs.dev/)
- **Styling**: [Tailwind CSS v4](https://tailwindcss.com/)
- **State Management**: Reactive Auth Store with localStorage persistence
- **Icons**: [Lucide Vue Next](https://lucide.dev/)
- **Charts**: [ApexCharts](https://apexcharts.com/)
- **Routing**: [Vue Router 5](https://router.vuejs.org/)

---

## 🏃 Getting Started

### Prerequisites

- **Node.js**: Version `^20.19.0` or `>=22.12.0`
- **npm**: Version `^10.x` or higher

### Installation

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

### Running for Development

Start the development server with Hot Module Replacement (HMR):
```bash
npm run dev
```
The application will be available at `http://localhost:5173`.

### Production Build

Compile and minify the project for production deployment:
```bash
npm run build
```
The optimized assets will be generated in the `dist/` directory.

### Preview Production Build

To locally preview the production-ready build:
```bash
npm run preview
```

---

## 📂 Project Structure

```text
src/
├── components/          # Reusable UI components
│   ├── ceo/             # CEO-specific analytics components
│   ├── layout/          # Core layout (Sidebar, Navbar, etc.)
│   ├── common/          # Atomic components (Buttons, Inputs, Cards)
│   └── chat/            # Shared messaging components
├── pages/               # Role-based route views
│   ├── ceo/             # CEO Dashboard and Analytics
│   ├── client/          # Client-facing portal pages
│   ├── employee/        # Employee/Freelancer workspace
│   └── manager/         # Agency Manager core pages
├── store/               # Global state (Auth, Notifications)
├── router/              # Route definitions & navigation guards
└── assets/              # Static assets (brand assets, global CSS)
```

---

## 🔑 Authentication (Mock System)

The current version implements a robust dummy authentication system for demonstration and testing. You can use the following credentials to explore different roles:

| Role | Email | Password |
| :--- | :--- | :--- |
| **CEO** | `ceo@creativecloud.ai` | `password123` |
| **Manager** | `manager@creativecloud.ai` | `password123` |
| **Employee** | `employee@creativecloud.ai` | `password123` |
| **Client** | `client@creativecloud.ai` | `password123` |

---

## 🎨 Design Philosophy

CreativeCloud UI is designed to feel alive, modern, and premium:
- **Rich Aesthetics**: Heavy use of glassmorphism (glass effect), smooth gradients, and curated color palettes.
- **Dynamic UX**: Subtle micro-animations and hover effects to guide user interaction.
- **Visual Clarity**: Data-heavy views are balanced with modern typography (Outfit/Inter) and white space.

---

## 📝 Recommended IDE Setup

- [VS Code](https://code.visualstudio.com/)
- [Vue - Official Extension](https://marketplace.visualstudio.com/items?itemName=Vue.volar)
- [Tailwind CSS IntelliSense](https://marketplace.visualstudio.com/items?itemName=bradlc.vscode-tailwindcss)
- [PostCSS Language Support](https://marketplace.visualstudio.com/items?itemName=csstools.postcss)

---
