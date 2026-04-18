import { createRouter, createWebHistory } from "vue-router";
import signin from "../pages/SigninForm.vue";
import { authState } from "../store/auth";

const routes = [
  {
    path: "/login",
    name: "Login",
    component: signin,
  },
  {
    path: "/create-user",
    name: "CreateUser",
    component: () => import("../pages/CreateUserPage.vue"),
    meta: { requiresAuth: true }
  },
  // Manager Routes
  {
    path: "/dashboard",
    name: "Dashboard",
    component: () => import("../pages/manager/ManagerDashboard.vue"),
    meta: { requiresAuth: true, role: 'manager' }
  },
  {
    path: "/requests",
    name: "ClientRequests",
    component: () => import("../pages/manager/ClientRequests.vue"),
    meta: { requiresAuth: true, role: ['manager', 'ceo'] }
  },
  {
    path: "/requests/:id",
    name: "RequestDetails",
    component: () => import("../pages/manager/RequestDetails.vue"),
    meta: { requiresAuth: true, role: ['manager', 'ceo'] }
  },
  {
    path: "/projects",
    name: "Projects",
    component: () => import("../pages/manager/Projects.vue"),
    meta: { requiresAuth: true, role: ['manager', 'ceo'] }
  },
  {
    path: "/projects/:id",
    name: "ProjectDetails",
    component: () => import("../pages/manager/ProjectDetails.vue"),
    meta: { requiresAuth: true, role: ['manager', 'ceo'] }
  },
  {
    path: "/team",
    name: "TeamMembers",
    component: () => import("../pages/manager/TeamMembers.vue"),
    meta: { requiresAuth: true, role: ['manager', 'ceo'] }
  },
  {
    path: "/freelancers",
    name: "Freelancers",
    component: () => import("../pages/manager/Freelancers.vue"),
    meta: { requiresAuth: true, role: ['manager', 'ceo'] }
  },
  {
    path: "/messages",
    name: "Messages",
    component: () => import("../pages/manager/Messages.vue"),
    meta: { requiresAuth: true, role: ['manager', 'ceo'] }
  },
  {
    path: "/settings",
    name: "Settings",
    component: () => import("../pages/manager/Settings.vue"),
    meta: { requiresAuth: true, role: ['manager', 'ceo'] }
  },
  {
    path: "/notifications",
    name: "Notifications",
    component: () => import("../pages/manager/Notifications.vue"),
    meta: { requiresAuth: true, role: ['manager', 'ceo'] }
  },
  {
    path: "/notifications/:id",
    name: "NotificationDetails",
    component: () => import("../pages/manager/NotificationDetails.vue"),
    meta: { requiresAuth: true, role: ['manager', 'ceo'] }
  },
  // Employee & Freelancer Routes
  {
    path: "/employee/dashboard",
    name: "EmployeeDashboard",
    component: () => import("../pages/employee/Dashboard.vue"),
    meta: { requiresAuth: true, role: 'employee' }
  },
  {
    path: "/employee/projects",
    name: "EmployeeProjects",
    component: () => import("../pages/employee/ProjectList.vue"),
    meta: { requiresAuth: true, role: 'employee' }
  },
  {
    path: "/employee/projects/:id",
    name: "EmployeeProjectDetails",
    component: () => import("../pages/employee/ProjectDetails.vue"),
    meta: { requiresAuth: true, role: 'employee' }
  },
  {
    path: "/employee/messages",
    name: "EmployeeMessages",
    component: () => import("../pages/employee/Messages.vue"),
    meta: { requiresAuth: true, role: 'employee' }
  },
  {
    path: "/employee/history",
    name: "EmployeeHistory",
    component: () => import("../pages/employee/History.vue"),
    meta: { requiresAuth: true, role: 'employee' }
  },
  {
    path: "/employee/profile",
    name: "EmployeeProfile",
    component: () => import("../pages/employee/Profile.vue"),
    meta: { requiresAuth: true, role: 'employee' }
  },
  // Client Routes
  {
    path: "/client/dashboard",
    name: "ClientDashboard",
    component: () => import("../pages/client/ClientDashboard.vue"),
    meta: { requiresAuth: true, role: 'client' }
  },
  {
    path: "/client/projects",
    name: "ClientProjects",
    component: () => import("../pages/client/ClientProjects.vue"),
    meta: { requiresAuth: true, role: 'client' }
  },
  {
    path: "/client/projects/:id",
    name: "ClientProjectDetails",
    component: () => import("../pages/client/ClientProjectDetails.vue"),
    meta: { requiresAuth: true, role: 'client' }
  },
  {
    path: "/client/messages",
    name: "ClientMessages",
    component: () => import("../pages/client/ClientMessages.vue"),
    meta: { requiresAuth: true, role: 'client' }
  },
  {
    path: "/client/request",
    name: "NewRequest",
    component: () => import("../pages/client/NewRequest.vue"),
    meta: { requiresAuth: true, role: 'client' }
  },
  {
    path: "/client/profile",
    name: "ClientProfile",
    component: () => import("../pages/client/ClientProfile.vue"),
    meta: { requiresAuth: true, role: 'client' }
  },
  // CEO Routes
  {
    path: "/ceo/dashboard",
    name: "CEODashboard",
    component: () => import("../pages/ceo/CEODashboard.vue"),
    meta: { requiresAuth: true, role: 'ceo' }
  },
  {
    path: "/",
    redirect: (to) => {
      if (!authState.isLoggedIn || !authState.user) return "/login";
      const role = authState.user.role?.toLowerCase();
      if (role === 'manager') return "/dashboard";
      if (role === 'ceo') return "/ceo/dashboard";
      if (role === 'employee' || role === 'freelancer') return "/employee/dashboard";
      if (role === 'client') return "/client/dashboard";
      return "/login";
    },
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

// REPLACE the entire beforeEach block:
router.beforeEach((to, from, next) => {
  const isLoggedIn = authState.isLoggedIn;
  const userRole = authState.user?.role?.toLowerCase();

  // 1. Auth Guard
  if (to.meta.requiresAuth && !isLoggedIn) {
    return next({ name: "Login" });
  }

  // 2. Role Guard (Security Lock)
  if (to.meta.role) {
    const allowedRoles = Array.isArray(to.meta.role) ? to.meta.role : [to.meta.role];
    if (!allowedRoles.includes(userRole)) {
      if (userRole === 'client') return next({ name: "ClientDashboard" });
      if (userRole === 'manager') return next({ name: "Dashboard" });
      return next({ name: "Login" });
    }
  }

  // 3. Prevent logged in users from seeing Login page
  if (to.name === "Login" && isLoggedIn) {
    if (userRole === 'manager') return next({ name: "Dashboard" });
    if (userRole === 'ceo') return next({ name: "CEODashboard" });
    if (userRole === 'client') return next({ name: "ClientDashboard" });
    return next();
  }

  next();
});

// WITH THIS:
router.beforeEach((to, from) => {
  const isLoggedIn = authState.isLoggedIn;
  const userRole = authState.user?.role?.toLowerCase();

  // 1. Auth Guard
  if (to.meta.requiresAuth && !isLoggedIn) {
    return { name: "Login" };
  }

  // 2. Role Guard (Security Lock)
  if (to.meta.role) {
    const allowedRoles = Array.isArray(to.meta.role) ? to.meta.role : [to.meta.role];
    if (!allowedRoles.includes(userRole)) {
      if (userRole === 'client') return { name: "ClientDashboard" };
      if (userRole === 'manager') return { name: "Dashboard" };
      return { name: "Login" };
    }
  }

  // 3. Prevent logged in users from seeing Login page
  if (to.name === "Login" && isLoggedIn) {
    if (userRole === 'manager') return { name: "Dashboard" };
    if (userRole === 'ceo') return { name: "CEODashboard" };
    if (userRole === 'client') return { name: "ClientDashboard" };
  }

  // Allow navigation
  return true;
});

export default router;