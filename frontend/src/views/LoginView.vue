<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import api from "../services/api";
import { notify } from "../services/notification";

const router = useRouter();

const username = ref("");
const password = ref("");
const loading = ref(false);
const errorMessage = ref("");

const login = async () => {

    errorMessage.value = "";

    if (username.value == "" || password.value == "") {

        notify("Username dan Password wajib diisi!", "warning");

        return;

    }

    loading.value = true;

    try {

        const response = await api.post("/login", {

            username: username.value,

            password: password.value

        });

        localStorage.setItem(
            "user",
            JSON.stringify(response.data.user)
        );

        router.push("/app");

    } catch (err) {

        console.log(err);

        if (err.response) {

            errorMessage.value = err.response.data.message;

        } else {

            errorMessage.value = "Tidak dapat terhubung ke server.";

        }

    } finally {

        loading.value = false;

    }

}
</script>

<template>

<div class="login-page">

    <div class="login-card">

        <h2>

            Judol Detector AI

        </h2>

        <p>

            Artificial Intelligence Detection System

        </p>

        <hr>

        <div class="mb-3">

            <label>

                Username

            </label>

            <input
                type="text"
                class="form-control"
                v-model="username">

        </div>

        <div class="mb-4">

            <label>

                Password

            </label>

            <input
                type="password"
                class="form-control"
                v-model="password">
                <p
                    v-if="errorMessage"
                    class="text-danger mt-2 mb-0 small">

                    <i class="bi bi-exclamation-circle-fill me-1"></i>

                    {{ errorMessage }}

                </p>

        </div>
        

        <button
            class="btn btn-dark w-100"
            @click="login"
            :disabled="loading">

            <span v-if="loading">

                <span class="spinner-border spinner-border-sm me-2"></span>

                Login...

            </span>

            <span v-else>

                Login

            </span>

        </button>

        <div class="text-center mt-4">

            Belum punya akun?

            <router-link to="/register">

                Register

            </router-link>

        </div>

    </div>

</div>

</template>

<style scoped>

.login-page{

height:100vh;

display:flex;

justify-content:center;

align-items:center;

background:#f5f7fa;

}

.login-card{

width:430px;

background:white;

padding:40px;

border-radius:20px;

box-shadow:0 15px 40px rgba(0,0,0,.08);

}

h2{

font-weight:bold;

text-align:center;

}

p{

text-align:center;

color:gray;

margin-bottom:20px;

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

</style>
