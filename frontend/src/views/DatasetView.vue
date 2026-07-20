<script setup>
import { ref, computed, onMounted } from "vue";
import api from "../services/api";
import { confirmAction, notify } from "../services/notification";

const loading = ref(false);
const showModal = ref(false);
const editMode = ref(false);

const keyword = ref("");
const selectedId = ref(null);
const selectedFile = ref(null);

const datasets = ref([]);
const user = JSON.parse(localStorage.getItem("user"));

const form = ref({
    komentar: "",
    label: 0,
});

const loadDataset = async () => {

    loading.value = true;

    try {

        const response = await api.get("/dataset");
        datasets.value = response.data;
        console.log(datasets.value);

    } catch (error) {

        console.error(error);
        notify("Gagal mengambil dataset.", "error");

    } finally {

        loading.value = false;

    }

};

const filteredDataset = computed(() => {

    if (!keyword.value) {
        return datasets.value;
    }

    return datasets.value.filter(item =>
        item.komentar.toLowerCase().includes(keyword.value.toLowerCase())
    );

});

const openTambah = () => {

    editMode.value = false;
    selectedId.value = null;

    form.value = {
        komentar: "",
        label: 0,
    };

    showModal.value = true;

};

const openEdit = (item) => {

    editMode.value = true;
    selectedId.value = item.id;

    form.value = {
        komentar: item.komentar,
        label: item.label,
    };

    showModal.value = true;

};

const closeModal = () => {

    showModal.value = false;

    form.value = {
        komentar: "",
        label: 0,
    };

};

const simpanDataset = async () => {

    try {

        if (editMode.value) {

            await api.put(
                `/dataset/${selectedId.value}`,
                form.value,
                {
                    headers: {
                        Role: user.role
                    }
                }
            );

            notify("Dataset berhasil diperbarui.", "success");

        } else {

            await api.post(
                "/dataset",
                form.value,
                {
                    headers: {
                        Role: user.role
                    }
                }
            );

            notify("Dataset berhasil ditambahkan.", "success");

        }

        closeModal();
        loadDataset();

    } catch (error) {

        console.error(error);
        notify("Gagal menyimpan data.", "error");

    }

}

const hapusDataset = async (id) => {

    const yakin = await confirmAction({
        title: "Hapus dataset?",
        message: "Data dataset ini akan dihapus secara permanen.",
        confirmText: "Ya, hapus"
    });

    if (!yakin) {
        return;
    }

    try {

        await api.delete(
    `/dataset/${id}`,
    {
        headers: {
            Role: user.role
        }
    }
);
        notify("Dataset berhasil dihapus.", "success");

        loadDataset();

    } catch (error) {

        console.error(error);
        notify("Gagal menghapus data.", "error");

    }

};

const hapusSemuaDataset = async () => {

    if (datasets.value.length === 0) {
        return;
    }

    const yakin = await confirmAction({
        title: "Hapus semua dataset?",
        message: `${datasets.value.length} dataset akan dihapus permanen dan tidak dapat dikembalikan.`,
        confirmText: "Ya, hapus semua"
    });

    if (!yakin) {
        return;
    }

    try {

        const response = await api.delete("/dataset", {
            headers: {
                Role: user.role
            }
        });

        notify(response.data.message, "success");
        keyword.value = "";
        loadDataset();

    } catch (error) {

        console.error(error);
        notify(error.response?.data?.message || "Gagal menghapus seluruh dataset.", "error");

    }

};

const pilihFile = (event) => {

    selectedFile.value = event.target.files[0];

    console.log(selectedFile.value);

}

const uploadCSV = async () => {

    console.log("UPLOAD DIMULAI");

    if (!selectedFile.value) {

        notify("Belum memilih file", "warning");
        return;

    }

    const formData = new FormData();
    formData.append("file", selectedFile.value);

    fetch("http://127.0.0.1:5000/api/dataset/upload", {
    method: "POST",
    headers: {
        Role: user.role
    },
    body: formData
})
    .then(res => res.json())
    .then(data => {

        console.log(data);

        notify(data.message || "Upload berhasil", "success");

        loadDataset();

    })
    .catch(err => {

        console.log(err);

        notify("Upload gagal", "error");

    });

}

onMounted(loadDataset);
</script>

<template>
    <div class="container-fluid">

        <!-- Header -->
        <div class="d-flex justify-content-between align-items-center mb-4">

            <div>
                <h2 class="fw-bold">Dataset Komentar</h2>
                <p class="text-secondary">
                    Kelola dataset komentar untuk klasifikasi.
                </p>
            </div>

            <div class="d-flex gap-2">

                <button class="btn btn-success" @click="openTambah">
                    <i class="bi bi-plus-circle me-2"></i>
                    Tambah
                </button>

                <label class="btn btn-primary mb-0">
                    <i class="bi bi-upload me-2"></i>
                    Upload CSV

                    <input
                        hidden
                        type="file"
                        accept=".csv"
                        @change="pilihFile"
                    >
                </label>

                <button
                    class="btn btn-dark"
                    @click="uploadCSV"
                >
                    Upload
                </button>

                <button
                    class="btn btn-outline-danger"
                    :disabled="datasets.length === 0"
                    @click="hapusSemuaDataset"
                >
                    <i class="bi bi-trash3 me-2"></i>
                    Hapus Semua
                </button>

            </div>

        </div>

        <!-- Search -->
        <div class="card shadow-sm border-0 rounded-4 mb-4">
            <div class="card-body">

                <div class="input-group">
                    <span class="input-group-text bg-white">
                        <i class="bi bi-search"></i>
                    </span>

                    <input
                        class="form-control"
                        placeholder="Cari komentar..."
                        v-model="keyword"
                    >
                </div>

            </div>
        </div>

        <!-- Table -->
        <div class="card shadow-sm border-0 rounded-4">
            <div class="card-body">

                <div v-if="loading" class="text-center py-5">

    <div class="spinner-border"></div>

</div>

<div
    v-else-if="filteredDataset.length == 0"
    class="text-center py-5 text-secondary"
>

    Dataset kosong

</div>

<table
    v-else
    class="table table-hover align-middle"
>

    <thead>

        <tr>

            <th>No</th>
            <th>Komentar</th>
            <th>Kategori</th>
            <th>Tanggal</th>
            <th width="170">Aksi</th>

        </tr>

    </thead>

    <tbody>

        <tr
            v-for="(item,index) in filteredDataset"
            :key="item.id"
        >

            <td>{{ index+1 }}</td>

            <td>{{ item.komentar }}</td>

            <td>

                <span
                    class="badge"
                    :class="item.label==1 ? 'bg-danger' : 'bg-success'"
                >

                    {{ item.kategori }}

                </span>

            </td>

            <td>{{ item.tanggal }}</td>

            <td>

                <button
                    class="btn btn-warning btn-sm me-2"
                    @click="openEdit(item)"
                >

                    Edit

                </button>

                <button
                    class="btn btn-danger btn-sm"
                    @click="hapusDataset(item.id)"
                >

                    Hapus

                </button>

            </td>

        </tr>

    </tbody>

</table>

            </div>
        </div>
        <!-- Modal Tambah / Edit -->
<div
    v-if="showModal"
    class="modal-bg"
>

    <div class="modal-box">

        <h4 class="fw-bold mb-4">

            {{ editMode ? "Edit Dataset" : "Tambah Dataset" }}

        </h4>

        <div class="mb-3">

            <label class="form-label">
                Komentar
            </label>

            <textarea
                class="form-control"
                rows="4"
                v-model="form.komentar"
            ></textarea>

        </div>

        <div class="mb-4">

            <label class="form-label">
                Label
            </label>

            <select
                class="form-select"
                v-model="form.label"
            >

                <option :value="0">
                    Non Judi
                </option>

                <option :value="1">
                    Judi Online
                </option>

            </select>

        </div>

        <div class="d-flex justify-content-end gap-2">

            <button
                class="btn btn-secondary"
                @click="closeModal"
            >
                Batal
            </button>

            <button
                class="btn btn-success"
                @click="simpanDataset"
            >
                {{ editMode ? "Update" : "Simpan" }}
            </button>

        </div>

    </div>

</div>

    </div>
</template>

<style scoped>
.card {
    border-radius: 20px;
}

.table th {
    background: #f8fafc;
    font-weight: 700;
}

.table td {
    vertical-align: middle;
}

.input-group {
    border: 1px solid #e5e7eb;
    border-radius: 12px;
    overflow: hidden;
}

.input-group-text,
.form-control {
    border: none;
    box-shadow: none;
}

textarea.form-control {
    border: 1px solid #e5e7eb;
}

.badge {
    padding: 8px 12px;
}

.modal-bg {
    position: fixed;
    inset: 0;
    background: rgba(0, 0, 0, .45);
    display: flex;
    align-items: center;
    justify-content: center;
    z-index: 9999;
}

.modal-box {
    width: 520px;
    background: #fff;
    padding: 30px;
    border-radius: 20px;
    box-shadow: 0 15px 40px rgba(0, 0, 0, .2);
}
</style>
