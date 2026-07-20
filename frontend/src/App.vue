<template>
    <router-view />
    <ToastNotifications />
    <ConfirmationModal />
</template>

<script setup>
import ToastNotifications from "./components/ToastNotifications.vue";
import ConfirmationModal from "./components/ConfirmationModal.vue";
</script>
