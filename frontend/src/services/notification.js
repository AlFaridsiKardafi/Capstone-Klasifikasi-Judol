import { ref } from "vue";

export const notifications = ref([]);
export const confirmation = ref(null);

let nextId = 1;

export function notify(message, type = "info") {
    const id = nextId++;

    notifications.value.push({ id, message, type });

    window.setTimeout(() => dismissNotification(id), 4500);
}

export function dismissNotification(id) {
    notifications.value = notifications.value.filter(
        notification => notification.id !== id
    );
}

export function confirmAction({
    title = "Konfirmasi tindakan",
    message,
    confirmText = "Ya, lanjutkan",
    type = "danger"
}) {
    if (confirmation.value) {
        confirmation.value.resolve(false);
    }

    return new Promise(resolve => {
        confirmation.value = {
            title,
            message,
            confirmText,
            type,
            resolve
        };
    });
}

export function closeConfirmation(confirmed) {
    if (!confirmation.value) {
        return;
    }

    confirmation.value.resolve(confirmed);
    confirmation.value = null;
}
