<script setup>
import {
    dismissNotification,
    notifications
} from "../services/notification";

const iconByType = {
    success: "bi-check-circle-fill",
    error: "bi-x-circle-fill",
    warning: "bi-exclamation-triangle-fill",
    info: "bi-info-circle-fill"
};
</script>

<template>
    <div class="toast-container position-fixed top-0 end-0 p-3">
        <TransitionGroup name="toast">
            <div
                v-for="notification in notifications"
                :key="notification.id"
                class="app-toast"
                :class="`app-toast--${notification.type}`"
                role="alert"
            >
                <i :class="['bi', iconByType[notification.type] || iconByType.info]"></i>
                <span>{{ notification.message }}</span>
                <button
                    type="button"
                    class="btn-close"
                    aria-label="Tutup notifikasi"
                    @click="dismissNotification(notification.id)"
                ></button>
            </div>
        </TransitionGroup>
    </div>
</template>

<style scoped>
.toast-container {
    z-index: 1100;
}

.app-toast {
    display: flex;
    align-items: center;
    gap: .75rem;
    width: min(360px, calc(100vw - 2rem));
    margin-bottom: .75rem;
    padding: 1rem;
    border-radius: .9rem;
    background: #fff;
    box-shadow: 0 12px 32px rgba(15, 23, 42, .16);
    color: #1e293b;
}

.app-toast > i {
    font-size: 1.25rem;
}

.app-toast > span {
    flex: 1;
}

.app-toast--success > i { color: #16a34a; }
.app-toast--error > i { color: #dc2626; }
.app-toast--warning > i { color: #d97706; }
.app-toast--info > i { color: #2563eb; }

.toast-enter-active,
.toast-leave-active {
    transition: all .25s ease;
}

.toast-enter-from,
.toast-leave-to {
    opacity: 0;
    transform: translateX(24px);
}
</style>
