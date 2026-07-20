<script setup>
import { ref } from "vue";

const currentDate = new Date().toLocaleDateString("id-ID", {
  weekday: "long",
  day: "numeric",
  month: "long",
  year: "numeric",
});

// Ambil data user dari LocalStorage
const dataUser = JSON.parse(localStorage.getItem("user"));

const user = ref({
  name: dataUser?.nama || "Guest",
  role: dataUser?.role || "-"
});

// Membuat inisial avatar otomatis
const initials = user.value.name
  .split(" ")
  .map(n => n[0])
  .join("")
  .substring(0,2)
  .toUpperCase();
</script>

<template>

<nav class="navbar-custom">

    <!-- Kiri -->

    <div>

        <h3 class="page-title">
            Dashboard
        </h3>

        <p class="page-subtitle">
            {{ currentDate }}
        </p>

    </div>

    <!-- Kanan -->

    <div class="right-menu">

        <!-- Search -->

        <div class="search-box">

            <i class="bi bi-search"></i>

            <input
                type="text"
                placeholder="Cari..." />

        </div>

        <!-- Notification -->

        <div class="icon-button">

            <i class="bi bi-bell"></i>

        </div>

        <!-- Setting -->

        <div class="icon-button">

            <i class="bi bi-gear"></i>

        </div>

        <!-- User -->

        <div class="user">

            <div class="avatar">

                {{ initials }}

            </div>

            <div>

                <h6>{{ user.name }}</h6>

                <small class="text-capitalize">
                    {{ user.role }}
                </small>

            </div>

        </div>

    </div>

</nav>

</template>

<style scoped>

.navbar-custom{
height:85px;
background:white;
display:flex;
justify-content:space-between;
align-items:center;
padding:0 35px;
box-shadow:0 5px 20px rgba(0,0,0,.04);
border-bottom:1px solid #ECECEC;
}

.page-title{
margin:0;
font-size:28px;
font-weight:700;
color:#111827;
}

.page-subtitle{
margin-top:5px;
color:#6B7280;
font-size:14px;
}

.right-menu{
display:flex;
align-items:center;
gap:18px;
}

.search-box{
width:260px;
height:45px;
display:flex;
align-items:center;
padding:0 18px;
background:#F3F4F6;
border-radius:12px;
}

.search-box i{
color:#6B7280;
}

.search-box input{
flex:1;
margin-left:10px;
border:none;
background:transparent;
outline:none;
font-size:14px;
}

.icon-button{
width:45px;
height:45px;
border-radius:12px;
background:#F3F4F6;
display:flex;
justify-content:center;
align-items:center;
cursor:pointer;
transition:.3s;
}

.icon-button:hover{
background:#111827;
color:white;
}

.user{
display:flex;
align-items:center;
gap:12px;
margin-left:10px;
}

.avatar{
width:48px;
height:48px;
border-radius:50%;
background:#111827;
color:white;
display:flex;
justify-content:center;
align-items:center;
font-weight:bold;
font-size:15px;
}

.user h6{
margin:0;
font-size:15px;
font-weight:600;
}

.user small{
color:#6B7280;
}

@media(max-width:992px){

.search-box{
display:none;
}

.user div:last-child{
display:none;
}

}

</style>