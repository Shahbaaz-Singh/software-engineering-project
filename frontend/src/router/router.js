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
        {
            path: "/",
            redirect: "/dashboard",
        },
    ],
});

export default router;