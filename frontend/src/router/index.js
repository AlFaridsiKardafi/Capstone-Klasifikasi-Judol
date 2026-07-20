import { createRouter, createWebHistory } from "vue-router";

import MainLayout from "../layouts/MainLayout.vue";

import LoginView from "../views/LoginView.vue";
import RegisterView from "../views/RegisterView.vue";
import DashboardView from "../views/DashboardView.vue";
import PredictView from "../views/PredictView.vue";
import HistoryView from "../views/HistoryView.vue";
import DatasetView from "../views/DatasetView.vue";
import EvaluationView from "../views/EvaluationView.vue";
import { notify } from "../services/notification";

const routes = [

    {
        path: "/",
        name: "login",
        component: LoginView
    },

    {
        path: "/register",
        name: "register",
        component: RegisterView
    },

    {
        path: "/app",
        component: MainLayout,

        children: [

            {
                path: "",
                name: "dashboard",
                component: DashboardView
            },

            {
                path: "predict",
                name: "predict",
                component: PredictView
            },

            {
                path: "history",
                name: "history",
                component: HistoryView
            },

            {
                path: "dataset",
                name: "dataset",
                component: DatasetView
            },

            {
                path: "evaluation",
                name: "evaluation",
                component: EvaluationView
            }

        ]

    }

];

const router = createRouter({

    history: createWebHistory(),

    routes

});

router.beforeEach((to, from, next) => {

    const user = JSON.parse(localStorage.getItem("user"));

    // Belum login
    if (to.path.startsWith("/app") && !user) {
        return next("/");
    }

    // User biasa tidak boleh membuka Dataset
    if (
        user &&
        user.role !== "admin" &&
        (
            to.path === "/app/dataset" ||
            to.path === "/app/evaluation"
        )
    ) {
        notify("Anda tidak memiliki hak akses ke halaman ini.", "warning");
        return next("/app");
    }

    next();

});

export default router;
