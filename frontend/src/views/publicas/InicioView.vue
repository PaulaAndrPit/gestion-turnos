<template>

    <div class="pagina-inicio">

        <!-- PORTADA INSTITUCIONAL -->

        <section class="portada">

            <div class="contenido-portada">

                <span class="etiqueta-institucional">
                    Universidad Nacional del Comahue
                </span>

                <h1>
                    Sistema de<br>
                    Gestión de Turnos
                </h1>

                <h2>Departamento de Alumnos</h2>

                <p class="nombre-complejo">
                    Complejo Universitario Regional
                    Zona Atlántica y Sur
                </p>

                <div class="separador"></div>

                <p class="descripcion-portada">

                    Reservá tu turno de atención de manera
                    sencilla, organizada y sin esperas
                    innecesarias.

                </p>

                <div class="acciones-portada">

                    <template v-if="!auth.estaAutenticado">

                        <RouterLink
                            to="/login"
                            class="boton-portada principal"
                        >
                            Iniciar sesión →
                        </RouterLink>

                        <RouterLink
                            to="/registro"
                            class="boton-portada alternativo"
                        >
                            Crear una cuenta
                        </RouterLink>

                    </template>

                    <RouterLink
                        v-else
                        :to="rutaPanel"
                        class="boton-portada principal"
                    >
                        Ir a mi panel →
                    </RouterLink>

                </div>

            </div>

        </section>


        <!-- INFORMACIÓN DEL SISTEMA -->

        <section class="como-funciona">

            <span class="etiqueta-seccion">
                Atención a aspirantes
            </span>

            <h2>¿Cómo funciona?</h2>

            <p class="descripcion-seccion">
                Gestioná tu turno en tres simples pasos.
            </p>

            <div class="grilla-pasos">

                <article class="tarjeta-paso">

                    <span class="numero-paso">01</span>

                    <h3>Registrate</h3>

                    <p>
                        Creá tu cuenta con tus datos personales
                        y tu número de preinscripción.
                    </p>

                </article>

                <article class="tarjeta-paso">

                    <span class="numero-paso">02</span>

                    <h3>Reservá tu turno</h3>

                    <p>
                        Seleccioná las carreras, la fecha
                        y el horario disponible que mejor
                        se adapte a tus necesidades.
                    </p>

                </article>

                <article class="tarjeta-paso">

                    <span class="numero-paso">03</span>

                    <h3>Presentate en Alumnos</h3>

                    <p>
                        Acercate al Departamento de Alumnos
                        en la fecha y horario de tu reserva,
                        con la documentación correspondiente.
                    </p>

                </article>

            </div>

        </section>


        <!-- INFORMACIÓN IMPORTANTE -->

        <section class="informacion-institucional">

            <div>

                <h2>Organizá tu atención</h2>

                <p>
                    Podés consultar, modificar o cancelar
                    tu reserva desde el panel del aspirante.
                    Recordá que los cambios y cancelaciones
                    requieren al menos 24 horas de anticipación.
                </p>

            </div>

            <a
                href="https://web.curza.uncoma.edu.ar/"
                target="_blank"
                rel="noopener noreferrer"
                class="enlace-institucional"
            >
                Sitio web del CURZAS ↗
            </a>

        </section>

    </div>

</template>

<script setup>

import { computed } from 'vue'
import { useAuthStore } from '../../stores/authStore'

const auth = useAuthStore()

const rutaPanel = computed(() => {

    return auth.esAdministrador
        ? '/admin'
        : '/aspirante'

})

</script>


<style scoped src="../../assets/css/inicio.css"></style>