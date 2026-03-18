import { createRouter, createWebHistory } from "vue-router";
import signin from "../pages/SigninForm.vue";
import signup from "../pages/SignupForm.vue";

const router = createRouter({
    history: createWebHistory(),
    routes: [
        {
            path: "/login",
            name: "Login",
            component: signin,
        },
        {
            path: "/signup",
            name: "Signup",
            component: signup,
        },
        {
            path: "/dashboard",
            name: "Dashboard",
            component: () => import("../pages/manager/ManagerDashboard.vue"),
        },
        {
            path: "/requests",
            name: "ClientRequests",
            component: () => import("../pages/manager/ClientRequests.vue"),
        },
        {
            path: "/requests/:id",
            name: "RequestDetails",
            component: () => import("../pages/manager/RequestDetails.vue"),
        },
        {
            path: "/projects",
            name: "Projects",
            component: () => import("../pages/manager/Projects.vue"),
        },
        {
            path: "/projects/:id",
            name: "ProjectDetails",
            component: () => import("../pages/manager/ProjectDetails.vue"),
        },
        {
            path: "/team",
            name: "TeamMembers",
            component: () => import("../pages/manager/TeamMembers.vue"),
        },
        {
            path: "/freelancers",
            name: "Freelancers",
            component: () => import("../pages/manager/Freelancers.vue"),
        },
        {
            path: "/messages",
            name: "Messages",
            component: () => import("../pages/manager/Messages.vue"),
        },
        {
            path: "/settings",
            name: "Settings",
            component: () => import("../pages/manager/Settings.vue"),
        },
        {
            path: "/notifications",
            name: "Notifications",
            component: () => import("../pages/manager/Notifications.vue"),
        },
        {
            path: "/notifications/:id",
            name: "NotificationDetails",
            component: () => import("../pages/manager/NotificationDetails.vue"),
        },
        // Employee & Freelancer Routes
        {
            path: "/employee/dashboard",
            name: "EmployeeDashboard",
            component: () => import("../pages/employee/Dashboard.vue"),
        },
        {
            path: "/employee/projects",
            name: "EmployeeProjects",
            component: () => import("../pages/employee/ProjectList.vue"),
        },
        {
            path: "/employee/projects/:id",
            name: "EmployeeProjectDetails",
            component: () => import("../pages/employee/ProjectDetails.vue"),
        },
        {
            path: "/employee/messages",
            name: "EmployeeMessages",
            component: () => import("../pages/employee/Messages.vue"),
        },
        {
            path: "/employee/history",
            name: "EmployeeHistory",
            component: () => import("../pages/employee/History.vue"),
        },
        {
            path: "/employee/profile",
            name: "EmployeeProfile",
            component: () => import("../pages/employee/Profile.vue"),
        },
        // Client Routes
        {
            path: "/client/dashboard",
            name: "ClientDashboard",
            component: () => import("../pages/client/ClientDashboard.vue"),
        },
        {
            path: "/client/projects",
            name: "ClientProjects",
            component: () => import("../pages/client/ClientProjects.vue"),
        },
        {
            path: "/client/projects/:id",
            name: "ClientProjectDetails",
            component: () => import("../pages/client/ClientProjectDetails.vue"),
        },
        {
            path: "/client/messages",
            name: "ClientMessages",
            component: () => import("../pages/client/ClientMessages.vue"),
        },
        {
            path: "/client/request",
            name: "NewRequest",
            component: () => import("../pages/client/NewRequest.vue"),
        },
        {
            path: "/client/profile",
            name: "ClientProfile",
            component: () => import("../pages/client/ClientProfile.vue"),
        },
        {
            path: "/",
            redirect: "/dashboard",
        },
    ],
});

export default router;