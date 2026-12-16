<template>

    <section class="panel-aspirante">

        <!-- ENCABEZADO -->

        <header class="encabezado-reserva">

            <RouterLink
                to="/aspirante/turnos"
                class="enlace-volver"
            >
                ← Volver a mis turnos
            </RouterLink>

            <h1>Reprogramar turno</h1>

            <p>
                Modificá las carreras seleccionadas,
                la fecha o el horario de tu reserva.
            </p>

        </header>


        <!-- CARGANDO -->

        <section v-if="cargando" class="tarjeta sin-turno">

            <p>Consultando información del turno...</p>

        </section>


        <!-- ERROR DE CARGA -->

        <section
            v-else-if="errorCarga"
            class="tarjeta sin-turno"
        >

            <h2>No se pudo consultar el turno</h2>

            <p class="mensaje-error" role="alert">
                {{ errorCarga }}
            </p>

            <RouterLink
                to="/aspirante/turnos"
                class="btn-aspirante"
            >
                Volver a mis turnos
            </RouterLink>

        </section>


        <!-- MODIFICACIÓN EXITOSA -->

        <section
            v-else-if="turnoActualizado"
            class="tarjeta reserva-exitosa"
        >

            <div class="icono-exito" aria-hidden="true">
                ✓
            </div>

            <h2>¡Tu turno fue modificado correctamente!</h2>

            <div class="comprobante">

                <span>Número de turno</span>

                <strong>
                    N.º {{ turnoActualizado.id }}
                </strong>

                <span>Fecha de atención</span>

                <strong>
                    {{ formatearFecha(
                        turnoActualizado.disponibilidad.fecha
                    ) }}
                </strong>

                <span>Horario</span>

                <strong>
                    {{ turnoActualizado.disponibilidad.hora }} hs
                </strong>

            </div>

            <div class="carreras-turno">

                <h3>Carreras seleccionadas</h3>

                <ul>

                    <li
                        v-for="carrera in turnoActualizado.carreras"
                        :key="carrera.id"
                    >
                        {{ carrera.nombre }}
                    </li>

                </ul>

            </div>

            <RouterLink
                to="/aspirante/turnos"
                class="btn-aspirante"
            >
                Ver mis turnos
            </RouterLink>

        </section>


        <!-- TURNO NO EDITABLE -->

        <section
            v-else-if="!puedeEditar && !guardando"
            class="tarjeta sin-turno"
        >

            <h2>Este turno no puede modificarse</h2>

            <p v-if="error" class="mensaje-error">
                {{ error }}
            </p>

            <p>
                Solo pueden modificarse los turnos pendientes
                con al menos 24 horas de anticipación.
            </p>

            <RouterLink
                to="/aspirante/turnos"
                class="btn-aspirante"
            >
                Volver a mis turnos
            </RouterLink>

        </section>


        <!-- FORMULARIO DE EDICIÓN -->

        <template v-else>

            <!-- DATOS ORIGINALES -->

            <section class="tarjeta turno-original">

                <h2>Tu reserva actual</h2>

                <p>
                    Turno N.º {{ turnoOriginal.id }}
                </p>

                <div class="datos-turno">

                    <div class="dato-turno">

                        <span>Fecha actual</span>

                        <strong>
                            {{ formatearFecha(
                                turnoOriginal.disponibilidad.fecha
                            ) }}
                        </strong>

                    </div>

                    <div class="dato-turno">

                        <span>Horario actual</span>

                        <strong>
                            {{ turnoOriginal.disponibilidad.hora }} hs
                        </strong>

                    </div>

                </div>

            </section>


            <!-- FORMULARIO -->

            <section class="tarjeta formulario-reserva">

                <p
                    v-if="error"
                    class="alerta-error"
                    role="alert"
                >
                    {{ error }}
                </p>

                <form @submit.prevent="guardarCambios">

                    <!-- MODIFICAR CARRERAS -->

                    <section class="bloque-edicion">

                        <h2>1. Carreras seleccionadas</h2>

                        <p class="descripcion-paso">
                            Conservá o modificá las carreras
                            asociadas a tu turno.
                        </p>

                        <div class="lista-carreras">

                            <label
                                v-for="carrera in carreras"
                                :key="carrera.id"
                                class="opcion-carrera"
                                :class="{
                                    seleccionada:
                                        carrerasSeleccionadas.includes(
                                            carrera.id
                                        )
                                }"
                            >

                                <input
                                    type="checkbox"
                                    :value="carrera.id"
                                    v-model="carrerasSeleccionadas"
                                    :disabled="guardando"
                                >

                                <span>{{ carrera.nombre }}</span>

                            </label>


                            <!-- CARRERAS DESACTIVADAS -->

                            <label
                                v-for="carrera in carrerasInactivas"
                                :key="carrera.id"
                                class="opcion-carrera"
                            >

                                <input
                                    type="checkbox"
                                    :value="carrera.id"
                                    v-model="carrerasSeleccionadas"
                                    :disabled="
                                        guardando
                                        || !carrerasSeleccionadas.includes(
                                            carrera.id
                                        )
                                    "
                                >

                                <span>

                                    {{ carrera.nombre }}

                                    <small class="carrera-no-disponible">
                                        (Actualmente no disponible)
                                    </small>

                                </span>

                            </label>

                        </div>

                        <p class="contador-seleccion">

                            {{ carrerasSeleccionadas.length }}
                            {{ carrerasSeleccionadas.length === 1
                                ? 'carrera seleccionada'
                                : 'carreras seleccionadas' }}

                        </p>

                        <div
                            v-if="carrerasInactivas.length"
                            class="aviso-reserva"
                        >
                            Algunas carreras de tu reserva ya no están
                            habilitadas. Podés conservar la selección
                            original. Si modificás las carreras, la nueva
                            selección deberá contener únicamente carreras
                            activas.
                        </div>

                    </section>


                    <!-- MODIFICAR HORARIO -->

                    <section class="bloque-edicion">

                        <h2>2. Fecha y horario</h2>

                        <label class="opcion-conservar">

                            <input
                                type="radio"
                                name="modalidad"
                                :value="true"
                                v-model="conservarHorario"
                                :disabled="guardando"
                                @change="cambiarModalidad"
                            >

                            Conservar mi horario actual

                        </label>

                        <label class="opcion-conservar">

                            <input
                                type="radio"
                                name="modalidad"
                                :value="false"
                                v-model="conservarHorario"
                                :disabled="guardando"
                                @change="cambiarModalidad"
                            >

                            Seleccionar otro horario

                        </label>


                        <template v-if="!conservarHorario">

                            <div
                                v-if="fechasDisponibles.length === 0"
                                class="aviso-reserva"
                            >
                                No hay nuevos horarios disponibles.
                                Podés conservar tu horario actual.
                            </div>

                            <template v-else>

                                <div class="campo-fecha">

                                    <label for="fecha">
                                        Nueva fecha de atención
                                    </label>

                                    <select
                                        id="fecha"
                                        v-model="fechaSeleccionada"
                                        :disabled="guardando"
                                        @change="cambiarFecha"
                                    >

                                        <option
                                            v-for="fecha in fechasDisponibles"
                                            :key="fecha"
                                            :value="fecha"
                                        >
                                            {{ formatearFecha(fecha) }}
                                        </option>

                                    </select>

                                </div>


                                <!-- MAÑANA -->

                                <section class="franja-reserva">

                                    <h3>Turno mañana</h3>

                                    <div class="grilla-horarios">

                                        <button
                                            v-for="horario in horariosManana"
                                            :key="horario.id"
                                            type="button"
                                            class="horario"
                                            :class="{
                                                seleccionado:
                                                    disponibilidadSeleccionada
                                                    === horario.id
                                            }"
                                            :aria-pressed="
                                                disponibilidadSeleccionada
                                                === horario.id
                                            "
                                            :disabled="guardando"
                                            @click="seleccionarHorario(horario)"
                                        >
                                            {{ horario.hora }}
                                        </button>

                                    </div>

                                    <p v-if="!horariosManana.length">
                                        No hay horarios disponibles.
                                    </p>

                                </section>


                                <!-- TARDE -->

                                <section class="franja-reserva">

                                    <h3>Turno tarde</h3>

                                    <div class="grilla-horarios">

                                        <button
                                            v-for="horario in horariosTarde"
                                            :key="horario.id"
                                            type="button"
                                            class="horario"
                                            :class="{
                                                seleccionado:
                                                    disponibilidadSeleccionada
                                                    === horario.id
                                            }"
                                            :aria-pressed="
                                                disponibilidadSeleccionada
                                                === horario.id
                                            "
                                            :disabled="guardando"
                                            @click="seleccionarHorario(horario)"
                                        >
                                            {{ horario.hora }}
                                        </button>

                                    </div>

                                    <p v-if="!horariosTarde.length">
                                        No hay horarios disponibles.
                                    </p>

                                </section>

                            </template>

                        </template>

                    </section>


                    <!-- RESUMEN -->

                    <section class="bloque-edicion">

                        <h2>3. Resumen de la modificación</h2>

                        <div
                            v-if="horarioElegido"
                            class="seleccion-horario"
                        >

                            <strong>
                                {{ formatearFecha(
                                    horarioElegido.fecha
                                ) }}

                                a las {{ horarioElegido.hora }} hs
                            </strong>

                        </div>

                        <div class="aviso-reserva">

                            <p>
                                Horario:
                                {{ cambioHorario
                                    ? 'Modificado'
                                    : 'Sin cambios' }}
                            </p>

                            <p>
                                Carreras:
                                {{ cambiaronCarreras
                                    ? 'Modificadas'
                                    : 'Sin cambios' }}
                            </p>

                            <p>
                                El número de tu turno
                                permanecerá igual.
                            </p>

                        </div>

                    </section>


                    <!-- ACCIONES -->

                    <footer class="acciones-reserva">

                        <RouterLink
                            v-if="!guardando"
                            to="/aspirante/turnos"
                            class="btn-aspirante btn-secundario"
                        >
                            Descartar cambios
                        </RouterLink>

                        <button
                            type="submit"
                            class="btn-aspirante btn-confirmar"
                            :disabled="!puedeGuardar"
                        >
                            {{ guardando
                                ? 'Guardando cambios...'
                                : 'Confirmar modificación' }}
                        </button>

                    </footer>

                </form>

            </section>

        </template>

    </section>

</template>

<script setup>

import {
    ref,
    computed,
    onMounted,
    onUnmounted
} from 'vue'

import { useRoute } from 'vue-router'

import { turnoService } from '../../services/turnoService'

import { carreraService } from '../../services/carreraService'

import { disponibilidadService } from '../../services/disponibilidadService'

import {
    formatearFecha,
    puedeGestionarTurno
} from '../../utils/fechaUtils'


const route = useRoute()


// DATOS ORIGINALES

const turnoOriginal = ref(null)

const carreras = ref([])

const disponibilidades = ref([])


// FORMULARIO

const carrerasSeleccionadas = ref([])

const conservarHorario = ref(true)

const fechaSeleccionada = ref('')

const disponibilidadSeleccionada = ref(null)


// ESTADOS DE LA INTERFAZ

const cargando = ref(true)

const guardando = ref(false)

const errorCarga = ref('')

const error = ref('')

const turnoActualizado = ref(null)


// CONTROL DEL TIEMPO

const ahora = ref(Date.now())

let temporizador = null


// VALIDAR PERMISOS

const puedeEditar = computed(() => {

    return puedeGestionarTurno(
        turnoOriginal.value,
        ahora.value
    )

})


// FECHAS DISPONIBLES

const fechasDisponibles = computed(() => {

    return [...new Set(
        disponibilidades.value.map(
            disponibilidad => disponibilidad.fecha
        )
    )].sort()

})


// HORARIOS DISPONIBLES

const horariosDisponibles = computed(() => {

    return disponibilidades.value.filter(

        disponibilidad =>
            disponibilidad.fecha === fechaSeleccionada.value

    ).sort((a, b) => a.hora.localeCompare(b.hora))

})


const horariosManana = computed(() => {

    return horariosDisponibles.value.filter(
        horario => horario.hora < '12:00'
    )

})


const horariosTarde = computed(() => {

    return horariosDisponibles.value.filter(
        horario => horario.hora >= '15:00'
    )

})


// HORARIO ELEGIDO

const horarioElegido = computed(() => {

    if (conservarHorario.value) {

        return turnoOriginal.value?.disponibilidad

    }

    return horariosDisponibles.value.find(

        horario =>
            horario.id === disponibilidadSeleccionada.value

    )

})


// CARRERAS ORIGINALES INACTIVAS

const carrerasInactivas = computed(() => {

    if (!turnoOriginal.value) return []

    return turnoOriginal.value.carreras.filter(

        carreraOriginal => !carreras.value.some(

            carrera => carrera.id === carreraOriginal.id

        )

    )

})


// DETECTAR CAMBIOS EN LAS CARRERAS

const cambiaronCarreras = computed(() => {

    if (!turnoOriginal.value) return false

    const originales = turnoOriginal.value.carreras.map(
        carrera => carrera.id
    )

    return originales.length !== carrerasSeleccionadas.value.length

        || originales.some(

            id => !carrerasSeleccionadas.value.includes(id)

        )

})


// DETECTAR CAMBIO DE HORARIO

const cambioHorario = computed(() => {

    return !!horarioElegido.value

        && horarioElegido.value.id !==
            turnoOriginal.value?.disponibilidad.id

})


// VALIDAR FORMULARIO

const puedeGuardar = computed(() => {

    const seleccionValida = carrerasSeleccionadas.value.length > 0

        && carrerasSeleccionadas.value.every(

            id => carreras.value.some(
                carrera => carrera.id === id
            )

        )

    return puedeEditar.value

        && !cargando.value

        && !errorCarga.value

        && !guardando.value

        && !turnoActualizado.value

        && !!horarioElegido.value

        && (
            cambiaronCarreras.value
                ? seleccionValida
                : true
        )

        && (
            cambioHorario.value
            || cambiaronCarreras.value
        )

})


// CARGAR DATOS

async function cargarDatos() {

    cargando.value = true

    errorCarga.value = ''

    error.value = ''

    try {

        turnoOriginal.value = await turnoService.obtener(
            route.params.id
        )

        ahora.value = Date.now()

        if (!puedeEditar.value) return


        const [listaCarreras, listaDisponibilidades] =
            await Promise.all([

                carreraService.listar(),

                disponibilidadService.listar()

            ])


        carreras.value = listaCarreras.filter(
            carrera => carrera.activa
        )

        disponibilidades.value = listaDisponibilidades.filter(

            disponibilidad =>
                disponibilidad.habilitada
                && !disponibilidad.ocupada

        )


        carrerasSeleccionadas.value =
            turnoOriginal.value.carreras.map(
                carrera => carrera.id
            )


        conservarHorario.value = true

        fechaSeleccionada.value =
            fechasDisponibles.value[0] || ''

        disponibilidadSeleccionada.value = null

    } catch (e) {

        errorCarga.value = e.response?.data?.mensaje
            || 'No se pudo consultar la información del turno'

    } finally {

        cargando.value = false

    }

}


// CAMBIAR FECHA

function cambiarFecha() {

    disponibilidadSeleccionada.value = null

    error.value = ''

}


// CAMBIAR MODALIDAD DE HORARIO

function cambiarModalidad() {

    disponibilidadSeleccionada.value = null

    error.value = ''

}


// SELECCIONAR HORARIO

function seleccionarHorario(horario) {

    disponibilidadSeleccionada.value = horario.id

    error.value = ''

}


// GUARDAR MODIFICACIONES

async function guardarCambios() {

    ahora.value = Date.now()

    if (!puedeGuardar.value) return

    error.value = ''

    guardando.value = true

    try {

        const datos = {}


        // Enviar únicamente los datos modificados.

        if (cambioHorario.value) {

            datos.disponibilidad_id =
                horarioElegido.value.id

        }

        if (cambiaronCarreras.value) {

            datos.carreras_ids =
                [...carrerasSeleccionadas.value]

        }


        turnoActualizado.value =
            await turnoService.modificar(
                turnoOriginal.value.id,
                datos
            )

    } catch (e) {

        const mensaje = e.response?.data?.mensaje

            || e.response?.data?.msg

            || 'No se pudo confirmar la modificación. Consultá tus turnos antes de volver a intentarlo.'


        if ([400, 403, 404, 409].includes(e.response?.status)) {

            await cargarDatos()

        }

        error.value = mensaje

    } finally {

        guardando.value = false

    }

}


// CICLO DE VIDA

onMounted(() => {

    cargarDatos()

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