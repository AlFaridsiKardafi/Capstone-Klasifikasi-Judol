<script setup>

defineProps({

    title:String,

    value:String,

    icon:String,

    color:String

})

</script>

<template>

<div class="card stat-card">

    <div class="card-body">

        <div class="top">

            <div>

                <p class="title">

                    {{ title }}

                </p>

                <h2>

                    {{ value }}

                </h2>

            </div>

            <div
                class="icon"
                :style="{background:color}">

                <i :class="icon"></i>

            </div>

        </div>

    </div>

</div>

</template>

<style scoped>

.stat-card{

border:none;

border-radius:20px;

box-shadow:0 15px 30px rgba(0,0,0,.05);

transition:.3s;

cursor:pointer;

}

.stat-card:hover{

transform:translateY(-8px);

}

.card-body{

padding:25px;

}

.top{

display:flex;

justify-content:space-between;

align-items:center;

}

.title{

margin:0;

font-size:14px;

color:#6B7280;

}

h2{

margin-top:12px;

font-size:34px;

font-weight:700;

color:#111827;

}

.icon{

width:65px;

height:65px;

border-radius:18px;

display:flex;

justify-content:center;

align-items:center;

color:white;

font-size:28px;

}

</style>