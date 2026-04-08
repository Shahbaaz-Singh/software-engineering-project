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
    meta: { requiresAuth: true, role: 'manager' }
  },
  {
    path: "/requests/:id",
    name: "RequestDetails",
    component: () => import("../pages/manager/RequestDetails.vue"),
    meta: { requiresAuth: true, role: 'manager' }
  },
  {
    path: "/projects",
    name: "Projects",
    component: () => import("../pages/manager/Projects.vue"),
    meta: { requiresAuth: true, role: 'manager' }
  },
  {
    path: "/projects/:id",
    name: "ProjectDetails",
    component: () => import("../pages/manager/ProjectDetails.vue"),
    meta: { requiresAuth: true, role: 'manager' }
  },
  {
    path: "/team",
    name: "TeamMembers",
    component: () => import("../pages/manager/TeamMembers.vue"),
    meta: { requiresAuth: true, role: 'manager' }
  },
  {
    path: "/freelancers",
    name: "Freelancers",
    component: () => import("../pages/manager/Freelancers.vue"),
    meta: { requiresAuth: true, role: 'manager' }
  },
  {
    path: "/messages",
    name: "Messages",
    component: () => import("../pages/manager/Messages.vue"),
    meta: { requiresAuth: true, role: 'manager' }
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
    meta: { requiresAuth: true, role: 'manager' }
  },
  {
    path: "/notifications/:id",
    name: "NotificationDetails",
    component: () => import("../pages/manager/NotificationDetails.vue"),
    meta: { requiresAuth: true, role: 'manager' }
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
      if (!authState.isLoggedIn) return "/login";
      if (authState.user.role === 'manager') return "/dashboard";
      if (authState.user.role === 'ceo') return "/ceo/dashboard";
      if (authState.user.role === 'employee' || authState.user.role === 'freelancer') return "/employee/dashboard";
      if (authState.user.role === 'client') return "/client/dashboard";
      return "/login";
    },
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

router.beforeEach((to, from, next) => {
  if (to.meta.requiresAuth && !authState.isLoggedIn) {
    next({ name: "Login" });
  } else if (to.name === "Login" && authState.isLoggedIn) {
    if (authState.user.role === 'manager') next({ name: "Dashboard" });
    else if (authState.user.role === 'ceo') next({ name: "CEODashboard" });
    else if (authState.user.role === 'employee' || authState.user.role === 'freelancer') next({ name: "EmployeeDashboard" });
    else if (authState.user.role === 'client') next({ name: "ClientDashboard" });
    else next();
  } else {
    next();
  }
});

export default router;