<template>

    <div class="aplicacion">

        <Navbar />

        <main
            :class="{
                'contenido-publico': !esContenidoCompleto,
                'contenido-autenticacion': esRutaAutenticacion
            }"
        >

            <RouterView />

        </main>

        <Footer />

    </div>

</template>


<script setup>

import { computed } from 'vue'
import { useRoute } from 'vue-router'

import Navbar from './components/Navbar.vue'
import Footer from './components/Footer.vue'

const route = useRoute()

const esRutaAdmin = computed(() => {

    return route.path === '/admin'
        || route.path.startsWith('/admin/')

})

const esRutaInicio = computed(() => {

    return route.path === '/'

})

const esRutaAutenticacion = computed(() => {

    return ['/login', '/registro'].includes(route.path)

})

const esContenidoCompleto = computed(() => {

    return esRutaAdmin.value
        || esRutaInicio.value
        || esRutaAutenticacion.value

})

</script>



<style>

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: var(--fuente-principal);
    background-color: var(--fondo-general);
    color: var(--texto-principal);
}

#app {
    min-height: 100vh;
}

.aplicacion {
    min-height: 100vh;
    display: flex;
    flex-direction: column;
}

.aplicacion > main {
    flex: 1;
    min-width: 0;
}

.contenido-publico {
    width: 100%;
    max-width: 1200px;
    margin: 30px auto;
    padding: 20px;
}

button,
input,
select,
textarea {
    font-family: inherit;
}

h1 {
    color: var(--azul-institucional);
}

@media (max-width: 600px) {

    .contenido-publico {
        margin: 15px auto;
        padding: 15px;
    }

}

</style>