<template>

    <section class="panel-aspirante">

        <!-- ENCABEZADO -->

        <header class="encabezado-reserva">

            <RouterLink
                to="/aspirante"
                class="enlace-volver"
            >
                ← Volver a mi panel
            </RouterLink>

            <h1>Mis turnos</h1>

            <p>
                Consultá tu reserva actual y el historial
                de tus turnos.
            </p>

            <button
                class="btn-aspirante btn-secundario"
                :disabled="cargando || guardando"
                @click="cargarTurnos"
            >
                Actualizar turnos
            </button>

        </header>


        <!-- MENSAJES -->

        <p
            v-if="exito"
            class="alerta-exito"
            role="status"
        >
            {{ exito }}
        </p>


        <!-- CARGANDO -->

        <section v-if="cargando" class="tarjeta sin-turno">

            <p>Consultando tus turnos...</p>

        </section>


        <!-- ERROR -->

        <section v-else-if="error" class="tarjeta sin-turno">

            <p class="mensaje-error" role="alert">
                {{ error }}
            </p>

            <button
                class="btn-aspirante"
                @click="cargarTurnos"
            >
                Volver a intentar
            </button>

        </section>


        <template v-else>

            <!-- TURNO ACTUAL -->

            <section class="tarjeta turno-principal">

                <div class="encabezado-turno">

                    <h2>Mi turno actual</h2>

                    <span
                        v-if="turnoPendiente"
                        class="estado-turno pendiente"
                    >
                        Pendiente
                    </span>

                </div>


                <!-- TIENE TURNO -->

                <div
                    v-if="turnoPendiente"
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


                    <!-- PUEDE MODIFICAR -->

                    <div
                        v-if="puedeGestionar"
                        class="acciones-gestion"
                    >

                        <RouterLink
                            :to="{
                                name: 'editar-turno',
                                params: { id: turnoPendiente.id }
                            }"
                            class="btn-aspirante"
                        >
                            Reprogramar turno
                        </RouterLink>

                        <button
                            class="btn-aspirante btn-peligro"
                            @click="solicitarCancelacion(turnoPendiente)"
                        >
                            Cancelar turno
                        </button>

                    </div>


                    <!-- RESTRICCIÓN DE 24 HORAS -->

                    <div v-else class="aviso-restriccion">

                        <strong>
                            El turno ya no puede modificarse ni cancelarse.
                        </strong>

                        <p>
                            Los cambios y cancelaciones deben realizarse
                            con al menos 24 horas de anticipación.
                            Si necesitás asistencia, comunicate con
                            el Departamento de Alumnos.
                        </p>

                    </div>

                </div>


                <!-- NO TIENE TURNO -->

                <div v-else class="sin-turno">

                    <div class="icono-calendario" aria-hidden="true">
                        📅
                    </div>

                    <h3>No tenés un turno pendiente</h3>

                    <p>
                        Podés realizar una nueva reserva
                        cuando lo necesites.
                    </p>

                    <RouterLink
                        to="/aspirante/reservar"
                        class="btn-aspirante"
                    >
                        Reservar turno
                    </RouterLink>

                </div>

            </section>


            <!-- HISTORIAL -->

            <section class="tarjeta">

                <h2>Historial de turnos</h2>

                <p class="descripcion-paso">
                    Consultá tus reservas anteriores.
                </p>

                <div
                    v-if="historial.length === 0"
                    class="sin-turno"
                >
                    <p>Todavía no tenés turnos en tu historial.</p>
                </div>

                <div v-else class="tabla-historial">

                    <table>

                        <thead>

                            <tr>
                                <th>N.º</th>
                                <th>Fecha</th>
                                <th>Horario</th>
                                <th>Estado</th>
                                <th>Acciones</th>
                            </tr>

                        </thead>

                        <tbody>

                            <tr
                                v-for="turno in historial"
                                :key="turno.id"
                            >

                                <td>{{ turno.id }}</td>

                                <td>
                                    {{ formatearFecha(
                                        turno.disponibilidad.fecha
                                    ) }}
                                </td>

                                <td>
                                    {{ turno.disponibilidad.hora }} hs
                                </td>

                                <td>

                                    <span
                                        class="estado-turno"
                                        :class="turno.estado"
                                    >
                                        {{ etiquetasEstado[turno.estado] }}
                                    </span>

                                </td>

                                <td>

                                    <button
                                        class="btn-aspirante btn-secundario"
                                        @click="verDetalle(turno)"
                                    >
                                        Ver detalle
                                    </button>

                                </td>

                            </tr>

                        </tbody>

                    </table>

                </div>

                <p class="total-historial">
                    {{ historial.length }}
                    {{ historial.length === 1
                        ? 'turno en el historial'
                        : 'turnos en el historial' }}
                </p>

            </section>

        </template>


        <!-- MODAL DE DETALLE -->

        <ModalFormulario
            v-if="mostrarDetalle && turnoSeleccionado"
            titulo="Detalle del turno"
            @cerrar="cerrarModal"
        >

            <div class="detalle-historial">

                <p>
                    <strong>Turno N.º {{ turnoSeleccionado.id }}</strong>
                </p>

                <span
                    class="estado-turno"
                    :class="turnoSeleccionado.estado"
                >
                    {{ etiquetasEstado[turnoSeleccionado.estado] }}
                </span>

                <p>
                    <strong>Fecha:</strong>

                    {{ formatearFecha(
                        turnoSeleccionado.disponibilidad.fecha
                    ) }}
                </p>

                <p>
                    <strong>Horario:</strong>
                    {{ turnoSeleccionado.disponibilidad.hora }} hs
                </p>

                <div class="carreras-turno">

                    <h3>Carreras seleccionadas</h3>

                    <ul>

                        <li
                            v-for="carrera in turnoSeleccionado.carreras"
                            :key="carrera.id"
                        >
                            {{ carrera.nombre }}
                        </li>

                    </ul>

                </div>

                <div class="acciones-reserva">

                    <button
                        class="btn-aspirante"
                        @click="cerrarModal"
                    >
                        Cerrar
                    </button>

                </div>

            </div>

        </ModalFormulario>


        <!-- MODAL DE CANCELACIÓN -->

        <ModalFormulario
            v-if="mostrarCancelacion && turnoSeleccionado"
            titulo="Cancelar turno"
            :ocupado="guardando"
            @cerrar="cerrarModal"
        >

            <div class="detalle-historial">

                <div class="aviso-restriccion">

                    <strong>
                        ¿Confirmás la cancelación de tu turno?
                    </strong>

                    <p>
                        Una vez cancelado, el horario podrá ser
                        reservado por otro aspirante.
                    </p>

                </div>

                <p>
                    <strong>Turno N.º {{ turnoSeleccionado.id }}</strong>
                </p>

                <p>
                    Fecha:
                    {{ formatearFecha(
                        turnoSeleccionado.disponibilidad.fecha
                    ) }}
                </p>

                <p>
                    Horario:
                    {{ turnoSeleccionado.disponibilidad.hora }} hs
                </p>

                <p>
                    Podrás realizar una nueva reserva
                    desde tu panel.
                </p>

                <p
                    v-if="errorModal"
                    class="alerta-error"
                    role="alert"
                >
                    {{ errorModal }}
                </p>

                <div class="acciones-reserva">

                    <button
                        class="btn-aspirante btn-secundario"
                        :disabled="guardando"
                        @click="cerrarModal"
                    >
                        Conservar turno
                    </button>

                    <button
                        class="btn-aspirante btn-peligro"
                        :disabled="guardando"
                        @click="cancelarTurno"
                    >
                        {{ guardando
                            ? 'Cancelando...'
                            : 'Confirmar cancelación' }}
                    </button>

                </div>

            </div>

        </ModalFormulario>

    </section>

</template>

<script setup>

import {
    ref,
    computed,
    onMounted,
    onUnmounted
} from 'vue'

import { turnoService } from '../../services/turnoService'

import ModalFormulario from '../../components/ModalFormulario.vue'

import {
    formatearFecha,
    puedeGestionarTurno
} from '../../utils/fechaUtils'


// DATOS

const turnos = ref([])

const turnoSeleccionado = ref(null)


// ESTADOS DE LA INTERFAZ

const cargando = ref(true)

const guardando = ref(false)

const mostrarDetalle = ref(false)

const mostrarCancelacion = ref(false)

const error = ref('')

const errorModal = ref('')

const exito = ref('')


// CONTROL DEL TIEMPO

const ahora = ref(Date.now())

let temporizador = null


// ETIQUETAS DE ESTADOS

const etiquetasEstado = {
    pendiente: 'Pendiente',
    atendido: 'Atendido',
    cancelado: 'Cancelado',
    ausente: 'Ausente'
}


// TURNO ACTUAL

const turnoPendiente = computed(() => {

    return turnos.value.find(
        turno => turno.estado === 'pendiente'
    )

})


// HISTORIAL

const historial = computed(() => {

    return turnos.value.filter(
        turno => turno.estado !== 'pendiente'
    ).sort((a, b) => {

        const fechaA =
            `${a.disponibilidad.fecha}T${a.disponibilidad.hora}`

        const fechaB =
            `${b.disponibilidad.fecha}T${b.disponibilidad.hora}`

        return fechaB.localeCompare(fechaA)

    })

})


// PERMISOS PARA GESTIONAR EL TURNO

const puedeGestionar = computed(() => {

    return puedeGestionarTurno(
        turnoPendiente.value,
        ahora.value
    )

})


// CONSULTAR TURNOS

async function cargarTurnos() {

    cargando.value = true

    error.value = ''

    try {

        turnos.value = await turnoService.listar()

        ahora.value = Date.now()

    } catch (e) {

        error.value = e.response?.data?.mensaje
            || 'No se pudieron consultar tus turnos'

    } finally {

        cargando.value = false

    }

}


// CONSULTAR DETALLE

function verDetalle(turno) {

    turnoSeleccionado.value = turno

    mostrarDetalle.value = true

}


// ABRIR MODAL DE CANCELACIÓN

function solicitarCancelacion(turno) {

    ahora.value = Date.now()

    if (!puedeGestionarTurno(turno, ahora.value)) {

        error.value =
            'La cancelación requiere 24 horas de anticipación'

        return

    }

    turnoSeleccionado.value = turno

    errorModal.value = ''

    mostrarCancelacion.value = true

}


// CERRAR MODALES

function cerrarModal() {

    if (guardando.value) return

    mostrarDetalle.value = false

    mostrarCancelacion.value = false

    turnoSeleccionado.value = null

    errorModal.value = ''

}


// CONFIRMAR CANCELACIÓN

async function cancelarTurno() {

    if (guardando.value || !turnoSeleccionado.value) return

    errorModal.value = ''

    ahora.value = Date.now()

    if (!puedeGestionarTurno(
        turnoSeleccionado.value,
        ahora.value
    )) {

        errorModal.value =
            'Ya no es posible cancelar el turno con menos de 24 horas de anticipación'

        return

    }

    guardando.value = true

    try {

        await turnoService.eliminar(
            turnoSeleccionado.value.id
        )

        mostrarCancelacion.value = false

        turnoSeleccionado.value = null

        exito.value = 'Tu turno fue cancelado correctamente'

        await cargarTurnos()

    } catch (e) {

        errorModal.value = e.response?.data?.mensaje
            || 'No se pudo confirmar la cancelación. Cerrá esta ventana y actualizá tus turnos.'

    } finally {

        guardando.value = false

    }

}


// CICLO DE VIDA

onMounted(() => {

    cargarTurnos()

    temporizador = setInterval(() => {

        ahora.value = Date.now()

    }, 1000)

})


onUnmounted(() => {

    clearInterval(temporizador)

})

</script>

<style scoped src="../../assets/css/aspirante.css"></style>

<style scoped src="../../assets/css/reserva-turno.css"></style>

<style scoped src="../../assets/css/mis-turnos.css"></style>