<template>

    <article class="tarjeta">

        <h2>{{ titulo }}</h2>

        <p class="cantidad">

            {{ cantidad === null ? '—' : cantidad }}

        </p>

        <p class="descripcion">

            {{ descripcion }}

        </p>

        <RouterLink
            :to="ruta"
            class="enlace"
        >

            Gestionar →

        </RouterLink>

    </article>

</template>

<script setup>

defineProps({

    titulo: {
        type: String,
        required: true
    },

    cantidad: {
        type: Number,
        default: null
    },

    descripcion: {
        type: String,
        required: true
    },

    ruta: {
        type: String,
        required: true
    }

})

</script>


<style scoped>

.tarjeta {
    background-color: white;
    border-radius: 10px;
    padding: 25px;
    border: 1px solid #e0e5eb;
    border-top: 4px solid #174a6e;
    box-shadow: 0 3px 8px rgba(0, 0, 0, 0.06);
    transition: transform 0.2s, box-shadow 0.2s;
}

.tarjeta:hover {
    transform: translateY(-3px);
    box-shadow: 0 6px 15px rgba(0, 0, 0, 0.1);
}

h2 {
    color: #174a6e;
    font-size: 20px;
    margin-top: 0;
}

.cantidad {
    font-size: 42px;
    font-weight: bold;
    color: #174a6e;
    margin: 15px 0;
}

.descripcion {
    color: #667085;
    font-size: 15px;
    margin-bottom: 25px;
}

.enlace {
    display: inline-block;
    background-color: #174a6e;
    color: white;
    text-decoration: none;
    padding: 10px 18px;
    border-radius: 5px;
}

.enlace:hover {
    background-color: #245c83;
}

</style>