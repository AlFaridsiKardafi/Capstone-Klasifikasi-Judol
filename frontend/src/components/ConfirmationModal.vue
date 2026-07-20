<script setup>
import {
    closeConfirmation,
    confirmation
} from "../services/notification";
</script>

<template>
    <Teleport to="body">
        <Transition name="modal">
            <div
                v-if="confirmation"
                class="confirmation-backdrop"
                @click.self="closeConfirmation(false)"
            >
                <section
                    class="confirmation-modal"
                    role="dialog"
                    aria-modal="true"
                    :aria-label="confirmation.title"
                >
                    <div class="confirmation-icon" :class="`confirmation-icon--${confirmation.type}`">
                        <i class="bi bi-exclamation-lg"></i>
                    </div>

                    <h3>{{ confirmation.title }}</h3>
                    <p>{{ confirmation.message }}</p>

                    <div class="confirmation-actions">
                        <button
                            type="button"
                            class="btn btn-light"
                            @click="closeConfirmation(false)"
                        >
                            Batal
                        </button>
                        <button
                            type="button"
                            class="btn"
                            :class="confirmation.type === 'danger' ? 'btn-danger' : 'btn-primary'"
                            @click="closeConfirmation(true)"
                        >
                            {{ confirmation.confirmText }}
                        </button>
                    </div>
                </section>
            </div>
        </Transition>
    </Teleport>
</template>

<style scoped>
.confirmation-backdrop {
    position: fixed;
    inset: 0;
    z-index: 1200;
    display: grid;
    place-items: center;
    padding: 1rem;
    background: rgba(15, 23, 42, .5);
}

.confirmation-modal {
    width: min(420px, 100%);
    padding: 2rem;
    border-radius: 1.25rem;
    background: #fff;
    box-shadow: 0 24px 60px rgba(15, 23, 42, .28);
    text-align: center;
}

.confirmation-icon {
    display: grid;
    width: 3.5rem;
    height: 3.5rem;
    place-items: center;
    margin: 0 auto 1rem;
    border-radius: 50%;
    font-size: 1.5rem;
}

.confirmation-icon--danger {
    background: #fee2e2;
    color: #dc2626;
}

h3 {
    margin: 0 0 .5rem;
    font-size: 1.25rem;
    font-weight: 700;
}

p {
    margin: 0;
    color: #64748b;
}

.confirmation-actions {
    display: flex;
    justify-content: center;
    gap: .75rem;
    margin-top: 1.75rem;
}

.confirmation-actions .btn {
    min-width: 110px;
    border-radius: .65rem;
    font-weight: 600;
}

.modal-enter-active,
.modal-leave-active {
    transition: opacity .2s ease;
}

.modal-enter-active .confirmation-modal,
.modal-leave-active .confirmation-modal {
    transition: transform .2s ease;
}

.modal-enter-from,
.modal-leave-to {
    opacity: 0;
}

.modal-enter-from .confirmation-modal,
.modal-leave-to .confirmation-modal {
    transform: scale(.95) translateY(10px);
}
</style>
