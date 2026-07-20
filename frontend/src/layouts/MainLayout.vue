<script setup>
import Sidebar from "../components/Sidebar.vue";
import Navbar from "../components/Navbar.vue";
</script>

<template>

<div class="layout">

    <Sidebar />

    <div class="main">

        <Navbar />

        <main class="content">

            <router-view />

        </main>

    </div>

</div>

</template>

<style scoped>

.layout{
    display:flex;
    min-height:100vh;
    background:#F5F7FA;
}

.main{
    flex:1;
    margin-left:260px;
    display:flex;
    flex-direction:column;
}

.content{
    padding:30px;
}

@media(max-width:992px){

.main{

margin-left:0;

}

.content{

padding:20px;

}

}

</style>