<script setup>
import { ref, onMounted } from "vue";
import api from "../services/api";
import StatCard from "../components/StatCard.vue";
import { notify } from "../services/notification";

const komentar = ref("");
const loading = ref(false);
const hasil = ref(null);
const dashboard = ref({

    dataset: 0,

    prediksi: 0,

    judi: 0,

    non_judi: 0,

    accuracy: 0

});

const klasifikasi = async () => {

    if (komentar.value.trim() === "") {
        notify("Masukkan komentar terlebih dahulu!", "warning");
        return;
    }

    loading.value = true;

    try {

        const response = await api.post("/predict", {
            komentar: komentar.value
        });

        hasil.value = response.data;

    } catch (err) {

        console.log(err);
        notify("Gagal terhubung ke server.", "error");

    } finally {

        loading.value = false;

    }

}

const resetForm = () => {

    komentar.value = "";
    hasil.value = null;

}
const loadDashboard = async () => {

    try {

        const response = await api.get("/dashboard");

        dashboard.value = response.data;

    }

    catch(err){

        console.log(err);

    }

}
onMounted(() => {

    loadDashboard();

});
</script>

<template>

<div>

    <!-- HEADER -->

    <div class="mb-4">

        <h2 class="fw-bold">
            Halo 👋
        </h2>

        <p class="text-secondary">
            Selamat datang di Dashboard Judol Detector AI
        </p>

    </div>

    <!-- CARD -->

    <div class="row g-4">

        <div class="col-lg-4">

            <StatCard
                title="Total Dataset"
                :value="dashboard.dataset"
                icon="bi bi-folder2-open"
                color="#3B82F6"
            />

        </div>

        <div class="col-lg-4">

            <StatCard
                title="Akurasi SVM"
                :value="dashboard.accuracy + '%'"
                icon="bi bi-cpu"
                color="#10B981"
            />

        </div>

        <div class="col-lg-4">

            <StatCard
                title="Total Prediksi"
                :value="dashboard.prediksi"
                icon="bi bi-bar-chart-line-fill"
                color="#F59E0B"
            />

        </div>
        <div class="col-lg-4">

            <StatCard
                title="Komentar Judi"
                :value="dashboard.judi"
                icon="bi bi-exclamation-triangle-fill"
                color="#EF4444"
            />

        </div>

        <div class="col-lg-4">

            <StatCard
                title="Komentar Non Judi"
                :value="dashboard.non_judi"
                icon="bi bi-check-circle-fill"
                color="#22C55E"
            />

        </div>
        <div class="row mt-4">

    <div class="col-lg-8">

        <div class="card border-0 shadow rounded-4">

            <div class="card-body p-4">

                <h4 class="fw-bold">

                    Ringkasan Sistem

                </h4>

                <hr>

                <div class="row">

                    <div class="col-md-6 mb-4">

                        <h6 class="text-secondary">

                            Model Machine Learning

                        </h6>

                        <h4>

                            Support Vector Machine

                        </h4>

                    </div>

                    <div class="col-md-6 mb-4">

                        <h6 class="text-secondary">

                            Vectorizer

                        </h6>

                        <h4>

                            TF-IDF

                        </h4>

                    </div>

                    <div class="col-md-6">

                        <h6 class="text-secondary">

                            Accuracy

                        </h6>

                        <h4 class="text-success">

                            {{ dashboard.accuracy }}%

                        </h4>

                    </div>

                    <div class="col-md-6">

                        <h6 class="text-secondary">

                            Status Sistem

                        </h6>

                        <span class="badge bg-success fs-6">

                            Aktif

                        </span>

                    </div>

                </div>

            </div>

        </div>

    </div>

    <div class="col-lg-4">

 <div class="card shadow-sm border-0 rounded-4 h-100">

    <div class="card-body">

        <h3 class="fw-bold mb-4">
            Informasi Sistem
        </h3>

        <table class="table table-borderless align-middle mb-0">

            <tbody>

                <tr>
                    <td class="text-secondary">Model</td>
                    <td class="text-end fw-semibold">
                        Support Vector Machine
                    </td>
                </tr>

                <tr>
                    <td class="text-secondary">Model Pembanding</td>
                    <td class="text-end fw-semibold">
                        Random Forest
                    </td>
                </tr>

                <tr>
                    <td class="text-secondary">Feature Extraction</td>
                    <td class="text-end fw-semibold">
                        TF-IDF
                    </td>
                </tr>

                <tr>
                    <td class="text-secondary">Training Data</td>
                    <td class="text-end fw-semibold text-primary">
                        8.184
                    </td>
                </tr>

                <tr>
                    <td class="text-secondary">Testing Data</td>
                    <td class="text-end fw-semibold text-primary">
                        2.046
                    </td>
                </tr>

                <tr>
                    <td class="text-secondary">Status Model</td>
                    <td class="text-end">
                        <span class="badge bg-success px-3 py-2">
                            Active
                        </span>
                    </td>
                </tr>

            </tbody>

        </table>

    </div>

</div>

    </div>

</div>

    </div>

</div>

</template>
