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

            <h1>Reservar turno</h1>

            <p>

                Solicitá un turno para presentar tu documentación
                en el Departamento de Alumnos.

            </p>

        </header>


        <!-- ESTADO DE CARGA -->

        <section v-if="cargando" class="tarjeta sin-turno">

            <p>Consultando información disponible...</p>

        </section>


        <!-- ERROR DE CARGA -->

        <section
            v-else-if="errorCarga"
            class="tarjeta sin-turno"
        >

            <h2>No pudimos cargar la información</h2>

            <p class="mensaje-error" role="alert">

                {{ errorCarga }}

            </p>

            <button
                class="btn-aspirante"
                :disabled="guardando"
                @click="cargarDatos"
            >

                Volver a intentar

            </button>

        </section>


        <!-- RESERVA EXITOSA -->

        <section
            v-else-if="turnoCreado"
            class="tarjeta reserva-exitosa"
        >

            <div class="icono-exito" aria-hidden="true">

                ✓

            </div>

            <h2>¡Tu turno fue reservado correctamente!</h2>

            <p>

                Ya tenés un turno asignado para presentar
                tu documentación.

            </p>

            <div class="comprobante">

                <span>Número de turno</span>

                <strong>N.º {{ turnoCreado.id }}</strong>

                <span>Fecha de atención</span>

                <strong>

                    {{ formatearFecha(
                        turnoCreado.disponibilidad.fecha
                    ) }}

                </strong>

                <span>Horario</span>

                <strong>

                    {{ turnoCreado.disponibilidad.hora }} hs

                </strong>

            </div>

            <div class="carreras-turno">

                <h3>Carreras seleccionadas</h3>

                <ul>

                    <li
                        v-for="carrera in turnoCreado.carreras"
                        :key="carrera.id"
                    >

                        {{ carrera.nombre }}

                    </li>

                </ul>

            </div>

            <p class="aviso-reserva">

                Recordá presentarte con la documentación requerida.

            </p>

            <div class="acciones-reserva">

                <RouterLink
                    to="/aspirante"
                    class="btn-aspirante btn-secundario"
                >

                    Volver a mi panel

                </RouterLink>

                <RouterLink
                    to="/aspirante/turnos"
                    class="btn-aspirante"
                >

                    Ver mis turnos

                </RouterLink>

            </div>

        </section>


        <!-- YA TIENE UN TURNO -->

        <section
            v-else-if="turnoPendiente"
            class="tarjeta sin-turno"
        >

            <div class="icono-calendario" aria-hidden="true">

                📅

            </div>

            <h2>Ya tenés un turno pendiente</h2>

            <p>

                Solo podés tener un turno pendiente a la vez.

                Podés consultar tu reserva desde Mis turnos.

            </p>

            <RouterLink
                to="/aspirante/turnos"
                class="btn-aspirante"
            >

                Gestionar mi turno

            </RouterLink>

            <RouterLink
                to="/aspirante"
                class="enlace-volver"
            >

                Volver a mi panel

            </RouterLink>

        </section>


        <!-- FORMULARIO DE RESERVA -->

        <template v-else>


            <!-- INDICADOR DE PASOS -->

            <ol class="indicador-pasos">

                <li
                    v-for="(paso, indice) in pasos"
                    :key="paso"
                    class="paso"
                    :class="{
                        actual: pasoActual === indice + 1,
                        completado: pasoActual > indice + 1
                    }"
                    :aria-current="
                        pasoActual === indice + 1
                            ? 'step'
                            : undefined
                    "
                >

                    <span class="numero-paso">

                        {{ pasoActual > indice + 1
                            ? '✓'
                            : indice + 1 }}

                    </span>

                    <span class="nombre-paso">

                        {{ paso }}

                    </span>

                </li>

            </ol>


            <!-- CONTENIDO DEL FORMULARIO -->

            <section class="tarjeta formulario-reserva">


                <!-- MENSAJE DE ERROR -->

                <p
                    v-if="error"
                    class="alerta-error"
                    role="alert"
                >

                    {{ error }}

                </p>


                <!-- PASO 1: CARRERAS -->

                <div v-if="pasoActual === 1">

                    <h2>Seleccioná tus carreras</h2>

                    <p class="descripcion-paso">

                        Elegí todas las carreras en las que
                        realizaste tu preinscripción.

                        No necesitás reservar un turno por cada carrera.

                    </p>

                    <div
                        v-if="carreras.length === 0"
                        class="aviso-reserva"
                    >

                        Actualmente no hay carreras habilitadas.

                    </div>

                    <div v-else class="lista-carreras">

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
                            >

                            <span>

                                {{ carrera.nombre }}

                            </span>

                        </label>

                    </div>

                    <p class="contador-seleccion">

                        {{ carrerasSeleccionadas.length }}

                        {{ carrerasSeleccionadas.length === 1
                            ? 'carrera seleccionada'
                            : 'carreras seleccionadas' }}

                    </p>

                </div>


                <!-- PASO 2: FECHA Y HORA -->

                <div v-else-if="pasoActual === 2">

                    <h2>Elegí la fecha y el horario</h2>

                    <p class="descripcion-paso">

                        Seleccioná el día y el horario
                        en el que podés acercarte a la Universidad.

                    </p>

                    <div
                        v-if="fechasDisponibles.length === 0"
                        class="aviso-reserva"
                    >

                        No hay horarios disponibles en este momento.

                        Volvé a consultar más adelante.

                    </div>

                    <template v-else>

                        <div class="campo-fecha">

                            <label for="fecha">

                                Fecha de atención

                            </label>

                            <select
                                id="fecha"
                                v-model="fechaSeleccionada"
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


                        <!-- HORARIOS DE MAÑANA -->

                        <section class="franja-reserva">

                            <h3>Turno mañana</h3>

                            <p>09:00 a 12:00 hs</p>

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
                                    @click="seleccionarHorario(horario)"
                                >

                                    {{ horario.hora }}

                                </button>

                            </div>

                            <p
                                v-if="horariosManana.length === 0"
                                class="sin-horarios"
                            >

                                No hay horarios disponibles por la mañana.

                            </p>

                        </section>


                        <!-- HORARIOS DE TARDE -->

                        <section class="franja-reserva">

                            <h3>Turno tarde</h3>

                            <p>15:00 a 18:00 hs</p>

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
                                    @click="seleccionarHorario(horario)"
                                >

                                    {{ horario.hora }}

                                </button>

                            </div>

                            <p
                                v-if="horariosTarde.length === 0"
                                class="sin-horarios"
                            >

                                No hay horarios disponibles por la tarde.

                            </p>

                        </section>


                        <!-- HORARIO ELEGIDO -->

                        <div
                            v-if="horarioSeleccionado"
                            class="seleccion-horario"
                        >

                            Horario seleccionado:

                            <strong>

                                {{ formatearFecha(fechaSeleccionada) }}

                                a las {{ horarioSeleccionado.hora }} hs

                            </strong>

                        </div>

                    </template>

                </div>


                <!-- PASO 3: CONFIRMACIÓN -->

                <div v-else-if="pasoActual === 3">

                    <h2>Confirmá tu reserva</h2>

                    <p class="descripcion-paso">

                        Revisá que todos los datos sean correctos
                        antes de confirmar el turno.

                    </p>

                    <section class="resumen-reserva">

                        <h3>Datos del aspirante</h3>

                        <div class="dato-resumen">

                            <span>Nombre y apellido</span>

                            <strong>

                                {{ auth.usuario?.nombre }}

                                {{ auth.usuario?.apellido }}

                            </strong>

                        </div>

                        <div class="dato-resumen">

                            <span>Correo electrónico</span>

                            <strong>

                                {{ auth.usuario?.email }}

                            </strong>

                        </div>

                    </section>


                    <div class="datos-turno">

                        <div class="dato-turno">

                            <span>Fecha de atención</span>

                            <strong>

                                {{ formatearFecha(fechaSeleccionada) }}

                            </strong>

                        </div>

                        <div class="dato-turno">

                            <span>Horario</span>

                            <strong>

                                {{ horarioSeleccionado?.hora }} hs

                            </strong>

                        </div>

                    </div>


                    <section class="carreras-turno">

                        <h3>Carreras seleccionadas</h3>

                        <ul>

                            <li
                                v-for="carrera in detalleCarreras"
                                :key="carrera.id"
                            >

                                {{ carrera.nombre }}

                            </li>

                        </ul>

                    </section>


                    <div class="aviso-reserva">

                        <strong>Información importante</strong>

                        <p>

                            Recordá presentarte con la documentación
                            requerida para completar tu inscripción.

                            Los cambios y cancelaciones deben realizarse
                            con al menos 24 horas de anticipación.

                        </p>

                    </div>

                </div>


                <!-- BOTONES DE NAVEGACIÓN -->

                <footer class="acciones-reserva">

                    <RouterLink
                        v-if="pasoActual === 1"
                        to="/aspirante"
                        class="btn-aspirante btn-secundario"
                    >

                        Cancelar

                    </RouterLink>

                    <button
                        v-else
                        class="btn-aspirante btn-secundario"
                        :disabled="guardando"
                        @click="pasoAnterior"
                    >

                        ← Anterior

                    </button>


                    <button
                        v-if="pasoActual < 3"
                        class="btn-aspirante"
                        :disabled="!puedeContinuar"
                        @click="siguientePaso"
                    >

                        Continuar →

                    </button>


                    <button
                        v-else
                        class="btn-aspirante btn-confirmar"
                        :disabled="!puedeConfirmar"
                        @click="confirmarReserva"
                    >

                        {{ guardando
                            ? 'Confirmando reserva...'
                            : 'Confirmar reserva' }}

                    </button>

                </footer>

            </section>

        </template>

    </section>

</template>

<script setup>

import {
    ref,
    computed,
    onMounted
} from 'vue'

import { useAuthStore } from '../../stores/authStore'

import { carreraService } from '../../services/carreraService'

import { disponibilidadService } from '../../services/disponibilidadService'

import { turnoService } from '../../services/turnoService'

import { formatearFecha } from '../../utils/fechaUtils'


const auth = useAuthStore()


// PASOS DEL FORMULARIO

const pasoActual = ref(1)

const pasos = [
    'Carreras',
    'Fecha y hora',
    'Confirmación'
]


// DATOS OBTENIDOS DE LA API

const carreras = ref([])

const disponibilidades = ref([])

const turnoPendiente = ref(null)


// DATOS SELECCIONADOS

const carrerasSeleccionadas = ref([])

const fechaSeleccionada = ref('')

const disponibilidadSeleccionada = ref(null)


// ESTADOS DE LA INTERFAZ

const cargando = ref(true)

const guardando = ref(false)

const errorCarga = ref('')

const error = ref('')

const turnoCreado = ref(null)


// CARRERAS ELEGIDAS

const detalleCarreras = computed(() => {

    return carreras.value.filter(carrera =>

        carrerasSeleccionadas.value.includes(carrera.id)

    )

})


// FECHAS DISPONIBLES

const fechasDisponibles = computed(() => {

    const fechas = disponibilidades.value.map(

        disponibilidad => disponibilidad.fecha

    )

    return [...new Set(fechas)].sort()

})


// HORARIOS DE LA FECHA SELECCIONADA

const horariosDisponibles = computed(() => {

    return disponibilidades.value.filter(

        disponibilidad =>
            disponibilidad.fecha === fechaSeleccionada.value

    ).sort((a, b) => a.hora.localeCompare(b.hora))

})


// HORARIOS DE LA MAÑANA

const horariosManana = computed(() => {

    return horariosDisponibles.value.filter(

        disponibilidad => disponibilidad.hora < '12:00'

    )

})


// HORARIOS DE LA TARDE

const horariosTarde = computed(() => {

    return horariosDisponibles.value.filter(

        disponibilidad => disponibilidad.hora >= '15:00'

    )

})


// DETALLE DEL HORARIO ELEGIDO

const horarioSeleccionado = computed(() => {

    return horariosDisponibles.value.find(

        disponibilidad =>
            disponibilidad.id === disponibilidadSeleccionada.value

    )

})


// VALIDAR SI PUEDE CONTINUAR

const puedeContinuar = computed(() => {

    if (pasoActual.value === 1) {

        return carrerasSeleccionadas.value.length > 0

    }

    if (pasoActual.value === 2) {

        return !!horarioSeleccionado.value

    }

    return false

})


// VALIDAR SI PUEDE CONFIRMAR

const puedeConfirmar = computed(() => {

    return pasoActual.value === 3

        && !cargando.value

        && !errorCarga.value

        && !turnoPendiente.value

        && !turnoCreado.value

        && carrerasSeleccionadas.value.length > 0

        && detalleCarreras.value.length ===
            carrerasSeleccionadas.value.length

        && !!horarioSeleccionado.value

        && !guardando.value

})


// CARGAR DATOS INICIALES

async function cargarDatos() {

    cargando.value = true

    errorCarga.value = ''

    error.value = ''

    try {

        const turnos = await turnoService.listar()

        turnoPendiente.value = turnos.find(

            turno => turno.estado === 'pendiente'

        ) || null


        // Si ya tiene un turno, no necesitamos
        // consultar carreras ni disponibilidades.

        if (turnoPendiente.value) {

            return

        }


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


        // Conservar únicamente las carreras
        // que continúan disponibles.

        carrerasSeleccionadas.value =
            carrerasSeleccionadas.value.filter(id =>

                carreras.value.some(carrera => carrera.id === id)

            )


        // Seleccionar la primera fecha disponible.

        fechaSeleccionada.value =
            fechasDisponibles.value[0] || ''


        disponibilidadSeleccionada.value = null

        pasoActual.value = 1

    } catch (e) {

        errorCarga.value = e.response?.data?.mensaje

            || 'No se pudieron cargar los datos de la reserva'

    } finally {

        cargando.value = false

    }

}


// CAMBIAR FECHA

function cambiarFecha() {

    disponibilidadSeleccionada.value = null

    error.value = ''

}


// SELECCIONAR HORARIO

function seleccionarHorario(disponibilidad) {

    disponibilidadSeleccionada.value = disponibilidad.id

    error.value = ''

}


// AVANZAR AL SIGUIENTE PASO

function siguientePaso() {

    if (!puedeContinuar.value || guardando.value) {

        return

    }

    error.value = ''

    if (pasoActual.value < 3) {

        pasoActual.value++

    }

}


// REGRESAR AL PASO ANTERIOR

function pasoAnterior() {

    if (guardando.value) {

        return

    }

    error.value = ''

    if (pasoActual.value > 1) {

        pasoActual.value--

    }

}


// CONFIRMAR RESERVA

async function confirmarReserva() {

    if (!puedeConfirmar.value) {

        return

    }

    error.value = ''

    guardando.value = true

    try {

        const datos = {

            disponibilidad_id:
                disponibilidadSeleccionada.value,

            carreras_ids:
                [...carrerasSeleccionadas.value]

        }

        turnoCreado.value = await turnoService.crear(datos)

    } catch (e) {

        const estado = e.response?.status

        const mensaje = e.response?.data?.mensaje

            || e.response?.data?.msg


        // Si otro aspirante ocupó el horario
        // o existe otro conflicto, actualizamos los datos.

        if (estado === 409 || estado === 404) {

            await cargarDatos()

            error.value = mensaje

                || 'La disponibilidad cambió. Revisá los datos nuevamente.'

        } else {

            error.value = mensaje

                || 'No se pudo confirmar la reserva. Consultá Mis turnos antes de volver a intentarlo.'

        }

    } finally {

        guardando.value = false

    }

}


// CICLO DE VIDA

onMounted(() => {

    cargarDatos()

})

</script>

<style scoped src="../../assets/css/aspirante.css"></style>

<style scoped src="@/assets/css/reserva-turno.css"></style>