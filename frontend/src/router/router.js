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
    ],
});

export default router;