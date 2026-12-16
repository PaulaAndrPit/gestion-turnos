<template>

    <div class="admin-layout">

        <AdminSidebar />

        <section class="contenido">

            <RouterView />

        </section>

    </div>

</template>

<script setup>

import AdminSidebar from '../components/AdminSidebar.vue'

</script>


<style scoped>

.admin-layout {
    display: flex;
    min-height: calc(100vh - 90px);
    background-color: #f4f6f9;
}

.contenido {
    flex: 1;
    min-width: 0;
    padding: 30px;
    box-sizing: border-box;
}

@media (max-width: 768px) {

    .admin-layout {
        flex-direction: column;
    }

    .contenido {
        padding: 15px;
    }

}

</style>