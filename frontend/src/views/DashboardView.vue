<script setup>
import DashboardAdminView from "./DashboardAdminView.vue";
import DashboardUserView from "./DashboardUserView.vue";

const user = JSON.parse(localStorage.getItem("user"));
</script>

<template>
    <DashboardAdminView
        v-if="user?.role === 'admin'"
    />

    <DashboardUserView
        v-else
    />
</template>