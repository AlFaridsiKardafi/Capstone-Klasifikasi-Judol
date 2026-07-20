<script setup>
import { ref, onMounted } from "vue";
import api from "../services/api";

const evaluation = ref(null);
const confusion = ref(null);
const loading = ref(true);

const loadEvaluation = async () => {

    try {

        const response = await api.get("/evaluation");

        evaluation.value = response.data.evaluation;
        confusion.value = response.data.confusion;

    } catch (err) {

        console.log(err);

    } finally {

        loading.value = false;

    }

}

onMounted(loadEvaluation);
</script>

<template>

<div class="container-fluid">

    <div class="d-flex justify-content-between align-items-center mb-4">

        <div>

            <h2 class="fw-bold">

                Evaluasi Model Machine Learning

            </h2>

            <p class="text-secondary">

                Perbandingan performa Support Vector Machine dan Random Forest.

            </p>

        </div>

    </div>

    <div
        v-if="loading"
        class="text-center py-5">

        <div class="spinner-border text-primary"></div>

    </div>

    <template v-else>

        <!-- PERBANDINGAN MODEL -->

        <div class="card shadow border-0 rounded-4 mb-4">

            <div class="card-body">

                <h4 class="fw-bold mb-4">

                    Perbandingan Model

                </h4>

                <table class="table table-hover align-middle text-center">

                    <thead class="table-light">

                        <tr>

                            <th>Model</th>
                            <th>Accuracy</th>
                            <th>Precision</th>
                            <th>Recall</th>
                            <th>F1 Score</th>
                            <th>Status</th>

                        </tr>

                    </thead>

                    <tbody>

                        <tr>

                            <td class="text-start">

                                <b>Support Vector Machine</b>

                            </td>

                            <td>

                                {{ evaluation.svm.accuracy }}%

                            </td>

                            <td>

                                {{ (evaluation.svm.weighted_avg.precision*100).toFixed(2) }}%

                            </td>

                            <td>

                                {{ (evaluation.svm.weighted_avg.recall*100).toFixed(2) }}%

                            </td>

                            <td>

                                {{ (evaluation.svm.weighted_avg["f1-score"]*100).toFixed(2) }}%

                            </td>

                            <td>

                                <span class="badge bg-success">

                                    Digunakan

                                </span>

                            </td>

                        </tr>

                        <tr>

                            <td class="text-start">

                                <b>Random Forest</b>

                            </td>

                            <td>

                                {{ evaluation.random_forest.accuracy }}%

                            </td>

                            <td>

                                {{ (evaluation.random_forest.weighted_avg.precision*100).toFixed(2) }}%

                            </td>

                            <td>

                                {{ (evaluation.random_forest.weighted_avg.recall*100).toFixed(2) }}%

                            </td>

                            <td>

                                {{ (evaluation.random_forest.weighted_avg["f1-score"]*100).toFixed(2) }}%

                            </td>

                            <td>

                                <span class="badge bg-secondary">

                                    Pembanding

                                </span>

                            </td>

                        </tr>

                    </tbody>

                </table>

                <div class="alert alert-success mt-3">

                    <b>Kesimpulan :</b>
                    Berdasarkan hasil evaluasi,
                    <b>Support Vector Machine</b>
                    memperoleh akurasi
                    <b>{{ evaluation.svm.accuracy }}%</b>,
                    lebih tinggi dibandingkan
                    <b>Random Forest ({{ evaluation.random_forest.accuracy }}%)</b>,
                    sehingga model SVM dipilih sebagai model yang digunakan pada sistem.

                </div>

            </div>

        </div>

        <!-- INFORMASI MODEL -->

        <div class="card shadow border-0 rounded-4 mb-4">

            <div class="card-body">

                <h4 class="fw-bold mb-4">

                    Informasi Model

                </h4>

                <div class="row">

                    <div class="col-md-3">

                        <h6 class="text-secondary">

                            Model

                        </h6>

                        <h5>

                            Support Vector Machine

                        </h5>

                    </div>

                    <div class="col-md-3">

                        <h6 class="text-secondary">

                            Feature Extraction

                        </h6>

                        <h5>

                            TF-IDF

                        </h5>

                    </div>

                    <div class="col-md-3">

                        <h6 class="text-secondary">

                            Data Testing

                        </h6>

                        <h5>

                            {{ evaluation.svm.weighted_avg.support }}

                        </h5>

                    </div>

                    <div class="col-md-3">

                        <h6 class="text-secondary">

                            Status

                        </h6>

                        <span class="badge bg-success">

                            Active

                        </span>

                    </div>

                </div>

            </div>

        </div>
                <!-- CONFUSION MATRIX -->

        <div class="card shadow border-0 rounded-4 mb-4">

            <div class="card-body">

                <h4 class="fw-bold mb-4">

                    Confusion Matrix (SVM)

                </h4>

                <table class="table table-bordered text-center align-middle">

                    <thead class="table-light">

                        <tr>

                            <th></th>

                            <th>Prediksi Non Judi</th>

                            <th>Prediksi Judi</th>

                        </tr>

                    </thead>

                    <tbody>

                        <tr>

                            <th>Actual Non Judi</th>

                            <td class="bg-success text-white fw-bold">

                                {{ confusion.tn }}

                            </td>

                            <td class="bg-danger text-white fw-bold">

                                {{ confusion.fp }}

                            </td>

                        </tr>

                        <tr>

                            <th>Actual Judi</th>

                            <td class="bg-danger text-white fw-bold">

                                {{ confusion.fn }}

                            </td>

                            <td class="bg-success text-white fw-bold">

                                {{ confusion.tp }}

                            </td>

                        </tr>

                    </tbody>

                </table>

            </div>

        </div>

        <!-- CLASSIFICATION REPORT -->

        <div class="card shadow border-0 rounded-4 mb-4">

            <div class="card-body">

                <h4 class="fw-bold mb-4">

                    Classification Report (SVM)

                </h4>

                <table class="table table-hover align-middle">

                    <thead class="table-light">

                        <tr>

                            <th>Kelas</th>
                            <th>Precision</th>
                            <th>Recall</th>
                            <th>F1 Score</th>
                            <th>Support</th>

                        </tr>

                    </thead>

                    <tbody>

                        <tr>

                            <td>Non Judi</td>

                            <td>{{ (evaluation.svm.non_judi.precision*100).toFixed(2) }}%</td>

                            <td>{{ (evaluation.svm.non_judi.recall*100).toFixed(2) }}%</td>

                            <td>{{ (evaluation.svm.non_judi["f1-score"]*100).toFixed(2) }}%</td>

                            <td>{{ evaluation.svm.non_judi.support }}</td>

                        </tr>

                        <tr>

                            <td>Judi Online</td>

                            <td>{{ (evaluation.svm.judi_online.precision*100).toFixed(2) }}%</td>

                            <td>{{ (evaluation.svm.judi_online.recall*100).toFixed(2) }}%</td>

                            <td>{{ (evaluation.svm.judi_online["f1-score"]*100).toFixed(2) }}%</td>

                            <td>{{ evaluation.svm.judi_online.support }}</td>

                        </tr>

                    </tbody>

                </table>

            </div>

        </div>

        <!-- INTERPRETASI -->

        <div class="card shadow border-0 rounded-4">

            <div class="card-body">

                <h4 class="fw-bold mb-4">

                    Interpretasi Hasil

                </h4>

                <ul class="list-group">

                    <li class="list-group-item">

                        ✅ Model SVM memiliki akurasi
                        <b>{{ evaluation.svm.accuracy }}%</b>

                    </li>

                    <li class="list-group-item">

                        ✅ True Positive :
                        <b>{{ confusion.tp }}</b>
                        komentar judi berhasil dikenali.

                    </li>

                    <li class="list-group-item">

                        ✅ True Negative :
                        <b>{{ confusion.tn }}</b>
                        komentar non judi berhasil dikenali.

                    </li>

                    <li class="list-group-item">

                        ⚠ False Positive :
                        <b>{{ confusion.fp }}</b>
                        komentar non judi salah diprediksi sebagai judi.

                    </li>

                    <li class="list-group-item">

                        ⚠ False Negative :
                        <b>{{ confusion.fn }}</b>
                        komentar judi gagal dikenali.

                    </li>

                </ul>

            </div>

        </div>

    </template>

</div>

</template>

<style scoped>

.card{

    border-radius:20px;

}

.table th{

    font-weight:700;

    background:#f8fafc;

}

.badge{

    font-size:14px;

    padding:8px 14px;

}

.list-group-item{

    border:none;

    padding:14px 18px;

}

</style>