<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import api from "../services/api";
import { notify } from "../services/notification";

const router = useRouter();

const nama = ref("");
const username = ref("");
const email = ref("");
const password = ref("");

const loading = ref(false);

const register = async () => {

    if(
        nama.value=="" ||
        username.value=="" ||
        email.value=="" ||
        password.value==""
    ){
        notify("Semua data wajib diisi", "warning");
        return;
    }

    loading.value=true;

    try{

        await api.post("/register",{

            nama:nama.value,
            username:username.value,
            email:email.value,
            password:password.value

        });

        notify("Register berhasil", "success");

        router.push("/");

    }

    catch(err){

        console.log(err);

        notify(err.response?.data?.message || "Register gagal. Coba lagi.", "error");

    }

    finally{

        loading.value=false;

    }

}
</script>

<template>

<div class="register-page">

    <div class="register-card">

        <h2>Judol Detector AI</h2>

        <p>Daftar akun baru</p>

        <hr>

        <div class="mb-3">

            <label>Nama</label>

            <input
                class="form-control"
                v-model="nama">

        </div>

        <div class="mb-3">

            <label>Username</label>

            <input
                class="form-control"
                v-model="username">

        </div>

        <div class="mb-3">

            <label>Email</label>

            <input
                type="email"
                class="form-control"
                v-model="email">

        </div>

        <div class="mb-4">

            <label>Password</label>

            <input
                type="password"
                class="form-control"
                v-model="password">

        </div>

        <button
            class="btn btn-primary w-100"
            @click="register"
            :disabled="loading">

            <span v-if="loading">

                <span class="spinner-border spinner-border-sm me-2"></span>

                Register...

            </span>

            <span v-else>

                Register

            </span>

        </button>

        <div class="text-center mt-4">

            Sudah punya akun?

            <router-link to="/">

                Login

            </router-link>

        </div>

    </div>

</div>

</template>

<style scoped>

.register-page{

height:100vh;

display:flex;

justify-content:center;

align-items:center;

background:#f4f6fb;

}

.register-card{

width:450px;

background:white;

padding:40px;

border-radius:20px;

box-shadow:0 15px 40px rgba(0,0,0,.08);

}

.form-control{

height:50px;

border-radius:12px;

}

.btn{

height:50px;

border-radius:12px;

font-weight:bold;

}

h2{

text-align:center;

font-weight:bold;

}

p{

text-align:center;

color:gray;

margin-bottom:20px;

}

</style>
