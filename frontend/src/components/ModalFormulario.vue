<template>

    <Teleport to="body">

        <div
            class="fondo-modal"
            @click.self="!ocupado && emit('cerrar')"
        >

            <section
                class="modal"
                role="dialog"
                aria-modal="true"
                :aria-label="titulo"
            >

                <header class="encabezado-modal">

                    <h2>{{ titulo }}</h2>

                    <button
                        type="button"
                        class="cerrar"
                        aria-label="Cerrar formulario"
                        :disabled="ocupado"
                        @click="emit('cerrar')"
                    >
                        ×
                    </button>

                </header>


                <div class="contenido-modal">

                    <slot />

                </div>

            </section>

        </div>

    </Teleport>

</template>

<script setup>

defineProps({

    titulo: {
        type: String,
        required: true
    },

    ocupado: {
        type: Boolean,
        default: false
    }

})


const emit = defineEmits(['cerrar'])

</script>


<style scoped>

.fondo-modal {
    position: fixed;
    inset: 0;
    background-color: rgba(0, 0, 0, 0.5);
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 20px;
    z-index: 1000;
}

.modal {
    width: 100%;
    max-width: 550px;
    max-height: 90vh;
    overflow-y: auto;
    background-color: white;
    border-radius: 10px;
    box-shadow: 0 10px 35px rgba(0, 0, 0, 0.2);
}

.encabezado-modal {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 15px;
    background-color: #174a6e;
    color: white;
    padding: 18px 25px;
}

h2 {
    margin: 0;
    font-size: 21px;
}

.cerrar {
    background: none;
    border: none;
    color: white;
    font-size: 30px;
    cursor: pointer;
}

.cerrar:disabled {
    opacity: 0.5;
    cursor: not-allowed;
}

.contenido-modal {
    padding: 25px;
}

</style>