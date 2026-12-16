<template>

    <section class="panel-aspirante">

        <!-- BIENVENIDA -->

        <header class="bienvenida">

            <span class="etiqueta-panel">
                PORTAL DEL ASPIRANTE
            </span>

            <h1>

                ¡Te damos la bienvenida, {{ auth.usuario?.nombre }}!

            </h1>

            <p>

                Sistema de turnos del Departamento de Alumnos.

            </p>

            <p class="institucion">

                CURZAS - Universidad Nacional del Comahue

            </p>

        </header>


        <!-- TURNO ACTUAL -->

        <section class="tarjeta turno-principal">

            <div class="encabezado-turno">

                <h2>Mi próximo turno</h2>

                <span
                    v-if="!cargando && !error && turnoPendiente"
                    class="estado-pendiente"
                >

                    Pendiente

                </span>

            </div>


            <!-- CARGANDO -->

            <div
                v-if="cargando"
                class="sin-turno"
            >

                <p>Consultando tus turnos...</p>

            </div>


            <!-- ERROR DE CONEXIÓN -->

            <div
                v-else-if="error"
                class="sin-turno"
            >

                <p class="mensaje-error" role="alert">

                    {{ error }}

                </p>

                <button
                    class="btn-aspirante"
                    @click="cargarTurnos"
                >

                    Volver a intentar

                </button>

            </div>


            <!-- TURNO RESERVADO -->

            <div
                v-else-if="turnoPendiente"
                class="turno-reservado"
            >

                <p class="numero-turno">

                    Turno N.º {{ turnoPendiente.id }}

                </p>

                <div class="datos-turno">

                    <div class="dato-turno">

                        <span>Fecha de atención</span>

                        <strong>

                            {{ formatearFecha(
                                turnoPendiente.disponibilidad.fecha
                            ) }}

                        </strong>

                    </div>

                    <div class="dato-turno">

                        <span>Horario</span>

                        <strong>

                            {{ turnoPendiente.disponibilidad.hora }} hs

                        </strong>

                    </div>

                </div>


                <div class="carreras-turno">

                    <h3>Carreras seleccionadas</h3>

                    <ul>

                        <li
                            v-for="carrera in turnoPendiente.carreras"
                            :key="carrera.id"
                        >

                            {{ carrera.nombre }}

                        </li>

                    </ul>

                </div>


                <div class="acciones-turno">

                    <RouterLink
                        to="/aspirante/turnos"
                        class="btn-aspirante"
                    >

                        Gestionar mi turno

                    </RouterLink>

                </div>

            </div>


            <!-- SIN TURNO RESERVADO -->

            <div
                v-else
                class="sin-turno"
            >

                <div
                    class="icono-calendario"
                    aria-hidden="true"
                >

                    📅

                </div>

                <h3>Todavía no tenés un turno reservado</h3>

                <p>

                    Seleccioná las carreras en las que te
                    preinscribiste y elegí un horario disponible.

                </p>

                <RouterLink
                    to="/aspirante/reservar"
                    class="btn-aspirante"
                >

                    Reservar turno

                </RouterLink>

            </div>

        </section>


        <!-- ACCESOS DIRECTOS -->

        <section class="seccion-accesos">

            <h2>¿Qué querés hacer?</h2>

            <div class="accesos">


                <!-- RESERVAR TURNO -->

                <article class="tarjeta acceso">

                    <div class="icono-acceso" aria-hidden="true">

                        📅

                    </div>

                    <h3>Reservar turno</h3>

                    <p>

                        Seleccioná una o varias carreras y
                        elegí una fecha y horario de atención.

                    </p>

                    <RouterLink
                        v-if="puedeReservar"
                        to="/aspirante/reservar"
                        class="btn-aspirante"
                    >

                        Reservar turno

                    </RouterLink>

                    <button
                        v-else
                        class="btn-aspirante"
                        disabled
                    >

                        {{ cargando
                            ? 'Consultando...'
                            : error
                                ? 'Consulta no disponible'
                                : 'Ya tenés un turno pendiente' }}

                    </button>

                </article>


                <!-- MIS TURNOS -->

                <article class="tarjeta acceso">

                    <div class="icono-acceso" aria-hidden="true">

                        📋

                    </div>

                    <h3>Mis turnos</h3>

                    <p>

                        Consultá tu turno actual, realizá cambios
                        o revisá tu historial de reservas.

                    </p>

                    <span
                        v-if="!cargando && !error"
                        class="contador-turnos"
                    >

                        {{ cantidadTurnos }}

                        {{ cantidadTurnos === 1
                            ? 'turno registrado'
                            : 'turnos registrados' }}

                    </span>

                    <RouterLink
                        to="/aspirante/turnos"
                        class="btn-aspirante"
                    >

                        Ver mis turnos

                    </RouterLink>

                </article>


                <!-- MI PERFIL -->

                <article class="tarjeta acceso">

                    <div class="icono-acceso" aria-hidden="true">

                        👤

                    </div>

                    <h3>Mi perfil</h3>

                    <p>

                        Consultá y actualizá tus datos personales
                        y la contraseña de tu cuenta.

                    </p>

                    <RouterLink
                        to="/perfil"
                        class="btn-aspirante"
                    >

                        Ver mi perfil

                    </RouterLink>

                </article>

            </div>

        </section>


        <!-- INFORMACIÓN IMPORTANTE -->

        <section class="tarjeta informacion-importante">

            <h2>Información importante</h2>

            <div class="horarios-atencion">

                <h3>Horarios de atención</h3>

                <p>Lunes a viernes</p>

                <div class="franjas-horarias">

                    <span>09:00 a 12:00 hs</span>

                    <span>15:00 a 18:00 hs</span>

                </div>

            </div>

            <ul class="recomendaciones">

                <li>

                    Debés haber realizado previamente
                    la preinscripción correspondiente.

                </li>

                <li>

                    Podés seleccionar varias carreras
                    utilizando un único turno.

                </li>

                <li>

                    Solo podés tener un turno pendiente
                    a la vez.

                </li>

                <li>

                    Los cambios y cancelaciones deben realizarse
                    con al menos 24 horas de anticipación.

                </li>

                <li>

                    Recordá presentarte con la documentación
                    requerida para completar tu inscripción.

                </li>

            </ul>

        </section>

    </section>

</template>

<script setup>

import {
    ref,
    computed,
    onMounted
} from 'vue'

import { useAuthStore } from '../../stores/authStore'

import { turnoService } from '../../services/turnoService'

import { formatearFecha } from '../../utils/fechaUtils'


const auth = useAuthStore()


// DATOS DEL ASPIRANTE

const turnos = ref([])


// ESTADOS DE LA INTERFAZ

const cargando = ref(true)

const error = ref('')


// OBTENER TURNO PENDIENTE

const turnoPendiente = computed(() => {

    return turnos.value.find(

        turno => turno.estado === 'pendiente'

    )

})


// COMPROBAR SI PUEDE RESERVAR

const puedeReservar = computed(() => {

    return !cargando.value

        && !error.value

        && !turnoPendiente.value

})


// CANTIDAD DE TURNOS REGISTRADOS

const cantidadTurnos = computed(() => {

    return turnos.value.length

})


// CONSULTAR LOS TURNOS DEL ASPIRANTE

async function cargarTurnos() {

    cargando.value = true

    error.value = ''

    try {

        turnos.value = await turnoService.listar()

    } catch (e) {

        error.value = e.response?.data?.mensaje
            || 'No se pudieron consultar tus turnos'

    } finally {

        cargando.value = false

    }

}


// CICLO DE VIDA

onMounted(() => {

    cargarTurnos()

})

</script>

<style scoped src="../../assets/css/aspirante.css"></style>