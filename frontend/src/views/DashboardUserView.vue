<script setup>
import { useRouter } from "vue-router";

const router = useRouter();

const user = JSON.parse(localStorage.getItem("user"));

const mulaiPrediksi = () => {

    router.push("/app/predict");

};
</script>

<template>

<div class="container-fluid">

    <div class="card border-0 shadow rounded-4">

        <div class="card-body text-center py-5">

            <div class="display-1 mb-3">

                🤖

            </div>

            <h2 class="fw-bold">

                Selamat Datang {{ user.nama }}

            </h2>

            <p class="text-secondary mt-3">

                Judol Detector AI merupakan sistem klasifikasi komentar YouTube
                menggunakan metode <b>Support Vector Machine (SVM)</b>
                dengan pembobotan <b>TF-IDF</b>.

            </p>

            <button
                class="btn btn-dark btn-lg mt-3"
                @click="mulaiPrediksi">

                <i class="bi bi-search me-2"></i>

                Mulai Prediksi

            </button>

        </div>

    </div>

    <div class="row mt-4">

        <div class="col-lg-4">

            <div class="card shadow border-0">

                <div class="card-body text-center">

                    <i class="bi bi-cpu display-5 text-success"></i>

                    <h5 class="mt-3">

                        Model

                    </h5>

                    <p>

                        Support Vector Machine

                    </p>

                </div>

            </div>

        </div>

        <div class="col-lg-4">

            <div class="card shadow border-0">

                <div class="card-body text-center">

                    <i class="bi bi-bar-chart-line display-5 text-primary"></i>

                    <h5 class="mt-3">

                        Akurasi

                    </h5>

                    <h3 class="text-success">

                        96.14%

                    </h3>

                </div>

            </div>

        </div>

        <div class="col-lg-4">

            <div class="card shadow border-0">

                <div class="card-body text-center">

                    <i class="bi bi-shield-check display-5 text-warning"></i>

                    <h5 class="mt-3">

                        Status

                    </h5>

                    <span class="badge bg-success fs-6">

                        Aktif

                    </span>

                </div>

            </div>

        </div>

    </div>

</div>

</template>