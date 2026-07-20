<script setup>
import { ref, onMounted, computed } from "vue";
import api from "../services/api";
import { notify } from "../services/notification";

const histories = ref([]);
const loading = ref(false);
const keyword = ref("");

const loadHistory = async () => {

    loading.value = true;

    try {

        const response = await api.get("/history");

        histories.value = response.data;

    } catch (error) {

        console.log(error);

        notify("Gagal mengambil data riwayat.", "error");

    } finally {

        loading.value = false;

    }

}

const filteredHistory = computed(() => {

    if (keyword.value === "") {

        return histories.value;

    }

    return histories.value.filter(item =>

        item.komentar.toLowerCase().includes(keyword.value.toLowerCase())

    );

});

onMounted(() => {

    loadHistory();

});
</script>

<template>

<div>

    <div class="d-flex justify-content-between align-items-center mb-4">

        <div>

            <h2 class="fw-bold">

                Riwayat Prediksi

            </h2>

            <p class="text-secondary">

                Semua hasil klasifikasi komentar Youtube.

            </p>

        </div>

        <button
            class="btn btn-dark"
            @click="loadHistory">

            <i class="bi bi-arrow-repeat me-2"></i>

            Refresh

        </button>

    </div>

    <!-- Search -->

    <div class="card border-0 shadow-sm rounded-4 mb-4">

        <div class="card-body">

            <input

                class="form-control"

                placeholder="Cari komentar..."

                v-model="keyword">

        </div>

    </div>

    <!-- Table -->

    <div class="card border-0 shadow rounded-4">

        <div class="card-body">

            <div
                v-if="loading"
                class="text-center py-5">

                <div class="spinner-border text-primary"></div>

                <p class="mt-3">

                    Memuat data...

                </p>

            </div>

            <div
                v-else-if="filteredHistory.length==0"
                class="text-center py-5">

                <i
                    class="bi bi-folder2-open"
                    style="font-size:60px;color:#9ca3af;">
                </i>

                <h5 class="mt-3">

                    Belum ada data

                </h5>

            </div>

            <table
                v-else
                class="table table-hover align-middle">

                <thead>

                    <tr>

                        <th>No</th>

                        <th>Komentar</th>

                        <th>Hasil</th>

                        <th>Tanggal</th>

                    </tr>

                </thead>

                <tbody>

                    <tr
                        v-for="(item,index) in filteredHistory"
                        :key="item.id">

                        <td>

                            {{ index+1 }}

                        </td>

                        <td style="max-width:500px">

                            {{ item.komentar }}

                        </td>

                        <td>

                            <span
                                class="badge"
                                :class="item.hasil==1 ? 'bg-danger':'bg-success'">

                                {{ item.kategori }}

                            </span>

                        </td>

                        <td>

                            {{ item.tanggal }}

                        </td>

                    </tr>

                </tbody>

            </table>

        </div>

    </div>

</div>

</template>

<style scoped>

.table th{

font-weight:700;

}

.table td{

vertical-align:middle;

}

.form-control{

height:48px;

border-radius:12px;

}

.card{

border-radius:20px;

}

.badge{

padding:10px 15px;

font-size:13px;

}

</style>
