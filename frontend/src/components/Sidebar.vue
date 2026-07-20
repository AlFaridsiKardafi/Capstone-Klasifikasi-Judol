<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import { confirmAction } from "../services/notification";

const router = useRouter();

const dataUser = JSON.parse(localStorage.getItem("user") || "{}");

const user = ref({
    nama: dataUser?.nama || "Guest",
    role: dataUser?.role || "User"
});

const initials = user.value.nama
    .split(" ")
    .map(n => n[0])
    .join("")
    .substring(0,2)
    .toUpperCase();

const menu = ref([
    {
        title: "Dashboard",
        icon: "bi bi-grid-1x2-fill",
        route: "/app"
    },
    {
        title: "Prediksi",
        icon: "bi bi-search",
        route: "/app/predict"
    },
    {
        title: "Riwayat",
        icon: "bi bi-clock-history",
        route: "/app/history"
    },

    ...(user.value.role === "admin"
        ? [
            {
                title: "Dataset",
                icon: "bi bi-folder2-open",
                route: "/app/dataset"
            },
            {
                title: "Evaluasi",
                icon: "bi bi-bar-chart-line-fill",
                route: "/app/evaluation"
            }
        ]
        : [])
]);

const logout = async () => {

    const yakin = await confirmAction({
        title: "Keluar dari akun?",
        message: "Anda perlu login kembali untuk mengakses aplikasi.",
        confirmText: "Ya, logout"
    });

    if (yakin) {

        localStorage.removeItem("user");

        router.push("/");

    }

}
</script>

<template>

<div class="sidebar">

    <!-- Logo -->

    <div>

        <div class="logo">

            <div class="logo-icon">

                JD

            </div>

            <div>

                <h4>Judol Detector</h4>

                <small>AlFaridsiKardafi</small>

            </div>

        </div>

        <!-- Menu -->

        <div class="menu">

            <router-link
                v-for="item in menu"
                :key="item.title"
                :to="item.route"
                class="menu-item">

                <i :class="item.icon"></i>

                <span>

                    {{ item.title }}

                </span>

            </router-link>

        </div>

    </div>

    <!-- Footer -->

    <div>

        <div class="profile">

            <div class="avatar">

                {{ initials }}

            </div>

            <div>

                <h6>{{ user.nama }}</h6>

                <small class="text-capitalize">

                    {{ user.role }}

                </small>

            </div>

        </div>

        <button
            class="logout-btn"
            @click="logout">

            <i class="bi bi-box-arrow-right me-2"></i>

            Logout

        </button>

    </div>

</div>

</template>

<style scoped>

.sidebar{

position:fixed;
left:0;
top:0;

width:260px;
height:100vh;

background:#FFFFFF;

display:flex;
flex-direction:column;
justify-content:space-between;

padding:28px;

border-right:1px solid #ECECEC;

box-shadow:0 10px 30px rgba(0,0,0,.05);

}

.logo{

display:flex;
align-items:center;
gap:15px;
margin-bottom:40px;

}

.logo-icon{

width:58px;
height:58px;

background:#111827;

border-radius:18px;

display:flex;
justify-content:center;
align-items:center;

font-size:20px;
font-weight:bold;

color:white;

}

.logo h4{

margin:0;
font-size:18px;
font-weight:700;

}

.logo small{

color:#6B7280;

}

.menu{

display:flex;
flex-direction:column;
gap:10px;

}

.menu-item{

display:flex;
align-items:center;
gap:15px;

padding:15px;

border-radius:14px;

text-decoration:none;

color:#4B5563;

transition:.3s;

font-weight:500;

}

.menu-item:hover{

background:#111827;

color:white;

transform:translateX(5px);

}

.router-link-active{

background:#111827;

color:white;

}

.profile{

display:flex;

align-items:center;

gap:15px;

margin-top:25px;

padding-top:20px;

border-top:1px solid #ECECEC;

}

.avatar{

width:50px;
height:50px;

border-radius:50%;

background:#111827;

display:flex;
justify-content:center;
align-items:center;

color:white;

font-weight:bold;

}

.logout-btn{

margin-top:20px;

width:100%;

height:48px;

border:none;

background:#dc3545;

color:white;

border-radius:12px;

font-weight:600;

transition:.3s;

}

.logout-btn:hover{

background:#bb2d3b;

}

@media(max-width:992px){

.sidebar{

transform:translateX(-100%);

}

}

</style>
