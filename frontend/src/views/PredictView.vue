<script setup>
import { ref } from "vue";
import api from "../services/api";
import { notify } from "../services/notification";

const komentar = ref("");
const hasil = ref(null);
const loading = ref(false);

const contohKomentar = [
  "slot gacor maxwin hari ini",
  "deposit 10 ribu langsung WD",
  "video ini sangat bagus",
  "terima kasih atas informasinya"
];

const isiContoh = (text) => {
  komentar.value = text;
};

const resetForm = () => {
  komentar.value = "";
  hasil.value = null;
};

const prediksi = async () => {
  if (!komentar.value.trim()) {
    notify("Masukkan komentar terlebih dahulu.", "warning");
    return;
  }

  loading.value = true;
  hasil.value = null;

  try {
    const response = await api.post("/predict", {
      komentar: komentar.value
    });

    hasil.value = response.data;
  } catch (err) {
    console.error(err);
    notify("Gagal melakukan prediksi.", "error");
  } finally {
    loading.value = false;
  }
};
</script>

<template>
<div class="container-fluid">

  <div class="mb-4">
    <h2 class="fw-bold">Prediksi Komentar</h2>
    <p class="text-secondary">
      Analisis komentar YouTube menggunakan model Support Vector Machine (SVM).
    </p>
  </div>

  <div class="card shadow border-0 rounded-4">
    <div class="card-body p-4">

      <label class="form-label fw-semibold">Masukkan Komentar</label>

      <textarea
        v-model="komentar"
        rows="6"
        class="form-control"
        placeholder="Masukkan komentar YouTube...">
      </textarea>

      <div class="mt-3">
        <small class="text-muted">Contoh komentar</small>

        <div class="d-flex flex-wrap gap-2 mt-2">
          <span
            v-for="item in contohKomentar"
            :key="item"
            class="badge bg-light text-dark border contoh"
            @click="isiContoh(item)">
            {{ item }}
          </span>
        </div>
      </div>

      <div class="d-flex justify-content-end gap-2 mt-4">
        <button
          class="btn btn-outline-secondary"
          @click="resetForm"
          :disabled="loading">
          Reset
        </button>

        <button
          class="btn btn-dark"
          @click="prediksi"
          :disabled="loading">

          <span v-if="loading">
            <span class="spinner-border spinner-border-sm me-2"></span>
            Sedang Menganalisis...
          </span>

          <span v-else>
            <i class="bi bi-search me-2"></i>
            Prediksi
          </span>

        </button>
      </div>

    </div>
  </div>

  <div
    v-if="hasil"
    class="card shadow border-0 rounded-4 mt-4">

    <div class="card-body p-4">

      <h4 class="fw-bold mb-4">
        Hasil Prediksi
      </h4>

      <div
        class="hasil-box"
        :class="hasil.hasil == 1 ? 'danger' : 'success'">

        <h2
          :class="hasil.hasil == 1 ? 'text-danger' : 'text-success'">

          {{ hasil.kategori }}

        </h2>

        <hr>

        <p>
          <strong>Komentar :</strong><br>
          {{ hasil.komentar }}
        </p>

        <div class="row mt-4">

          <div class="col-md-6">
            <strong>Model</strong>
            <p>Support Vector Machine (SVM)</p>
          </div>

          <div class="col-md-6">
            <strong>Vectorizer</strong>
            <p>TF-IDF</p>
          </div>

        </div>

      </div>

    </div>

  </div>

</div>
</template>

<style scoped>
.card{
    border-radius:20px;
}
.form-control{
    border-radius:12px;
}
.contoh{
    cursor:pointer;
    transition:.2s;
}
.contoh:hover{
    background:#0d6efd!important;
    color:#fff!important;
}
.hasil-box{
    border-radius:16px;
    padding:24px;
}
.success{
    background:#ecfdf5;
}
.danger{
    background:#fef2f2;
}
</style>
