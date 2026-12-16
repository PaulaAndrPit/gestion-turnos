<template>

    <section class="pagina">

        <!-- ENCABEZADO -->

        <header class="encabezado">

            <div>

                <h1>Gestión de turnos</h1>

                <p class="subtitulo">

                    Consultá y administrá los turnos de inscripción.

                </p>

            </div>

            <button
                class="btn primario"
                :disabled="cargando || guardando"
                @click="cargarTurnos"
            >

                Actualizar turnos

            </button>

        </header>


        <!-- MENSAJES -->

        <p v-if="exito" class="mensaje exito">

            {{ exito }}

        </p>

        <p v-if="error" class="mensaje error">

            {{ error }}

        </p>


        <!-- INDICADORES -->

        <div class="indicadores">

            <article class="indicador indicador-pendiente">

                <span>Turnos pendientes</span>

                <strong>{{ cantidadPendientes }}</strong>

            </article>

            <article class="indicador indicador-atendido">

                <span>Turnos atendidos</span>

                <strong>{{ cantidadAtendidos }}</strong>

            </article>

            <article class="indicador indicador-cancelado">

                <span>Turnos cancelados</span>

                <strong>{{ cantidadCancelados }}</strong>

            </article>

            <article class="indicador indicador-ausente">

                <span>Turnos ausentes</span>

                <strong>{{ cantidadAusentes }}</strong>

            </article>

        </div>


        <!-- CONTENEDOR DEL LISTADO -->

        <div class="contenedor-tabla">

            <!-- FILTROS -->

            <div class="filtros">

                <div class="campo campo-busqueda">

                    <label for="busqueda">

                        Buscar aspirante

                    </label>

                    <input
                        id="busqueda"
                        type="search"
                        v-model="busqueda"
                        placeholder="Nombre, apellido, DNI o preinscripción"
                    >

                </div>


                <div class="campo">

                    <label for="fecha">

                        Fecha

                    </label>

                    <input
                        id="fecha"
                        type="date"
                        v-model="filtroFecha"
                    >

                </div>


                <div class="campo">

                    <label for="estado">

                        Estado

                    </label>

                    <select
                        id="estado"
                        v-model="filtroEstado"
                    >

                        <option value="todos">

                            Todos

                        </option>

                        <option value="pendiente">

                            Pendientes

                        </option>

                        <option value="atendido">

                            Atendidos

                        </option>

                        <option value="cancelado">

                            Cancelados

                        </option>

                        <option value="ausente">

                            Ausentes

                        </option>

                    </select>

                </div>


                <div class="campo campo-carrera">

                    <label for="carrera">

                        Carrera

                    </label>

                    <select
                        id="carrera"
                        v-model="filtroCarrera"
                    >

                        <option value="todas">

                            Todas las carreras

                        </option>

                        <option
                            v-for="carrera in carrerasDisponibles"
                            :key="carrera.id"
                            :value="carrera.id"
                        >

                            {{ carrera.nombre }}

                        </option>

                    </select>

                </div>


                <button
                    class="btn secundario"
                    @click="limpiarFiltros"
                >

                    Limpiar filtros

                </button>

            </div>


            <!-- INFORMACIÓN DEL LISTADO -->

            <p class="jornada">

                {{ filtroFecha
                    ? `Turnos del ${formatearFecha(filtroFecha)}`
                    : 'Historial de turnos' }}

            </p>


            <!-- ESTADO DE CARGA -->

            <p v-if="cargando" class="informacion">

                Cargando turnos...

            </p>


            <!-- TABLA -->

            <div v-else class="tabla-responsive">

                <table>

                    <thead>

                        <tr>

                            <th>ID</th>

                            <th>Aspirante</th>

                            <th>Fecha</th>

                            <th>Hora</th>

                            <th>Carreras</th>

                            <th>Estado</th>

                            <th>Acciones</th>

                        </tr>

                    </thead>


                    <tbody>

                        <tr
                            v-for="turno in turnosFiltrados"
                            :key="turno.id"
                        >

                            <td>

                                {{ turno.id }}

                            </td>


                            <td>

                                <div class="datos-aspirante">

                                    <strong>

                                        {{ turno.usuario.apellido }},
                                        {{ turno.usuario.nombre }}

                                    </strong>

                                    <small>

                                        DNI: {{ turno.usuario.dni }}

                                    </small>

                                </div>

                            </td>


                            <td class="fecha-tabla">

                                {{ formatearFecha(
                                    turno.disponibilidad.fecha
                                ) }}

                            </td>


                            <td>

                                {{ turno.disponibilidad.hora }}

                            </td>


                            <td>

                                <ul class="lista-carreras">

                                    <li
                                        v-for="carrera in turno.carreras"
                                        :key="carrera.id"
                                    >

                                        {{ carrera.nombre }}

                                    </li>

                                </ul>

                            </td>


                            <td>

                                <span
                                    class="estado"
                                    :class="turno.estado"
                                >

                                    {{ etiquetasEstado[turno.estado] }}

                                </span>

                            </td>


                            <td>

                                <button
                                    class="btn editar"
                                    :disabled="guardando"
                                    @click="verDetalle(turno)"
                                >

                                    Ver detalle

                                </button>

                            </td>

                        </tr>


                        <tr v-if="turnosFiltrados.length === 0">

                            <td
                                colspan="7"
                                class="sin-resultados"
                            >

                                No se encontraron turnos.

                            </td>

                        </tr>

                    </tbody>

                </table>

            </div>


            <p v-if="!cargando" class="total">

                Mostrando {{ turnosFiltrados.length }}
                de {{ turnos.length }} turnos registrados

            </p>

        </div>


        <!-- MODAL DE DETALLE -->

        <ModalFormulario
            v-if="mostrarModal"
            titulo="Detalle del turno"
            :ocupado="guardando || cargandoDetalle"
            @cerrar="cerrarDetalle"
        >

            <p v-if="cargandoDetalle" class="informacion">

                Cargando información del turno...

            </p>


            <div
                v-else-if="turnoSeleccionado"
                class="detalle-turno"
            >

                <!-- ESTADO ACTUAL -->

                <div class="encabezado-detalle">

                    <strong>

                        Turno N.º {{ turnoSeleccionado.id }}

                    </strong>

                    <span
                        class="estado"
                        :class="turnoSeleccionado.estado"
                    >

                        {{ etiquetasEstado[turnoSeleccionado.estado] }}

                    </span>

                </div>


                <!-- DATOS DEL ASPIRANTE -->

                <section class="bloque-detalle">

                    <h3>Datos del aspirante</h3>

                    <div class="dato">

                        <span>Nombre y apellido</span>

                        <strong>

                            {{ turnoSeleccionado.usuario.nombre }}
                            {{ turnoSeleccionado.usuario.apellido }}

                        </strong>

                    </div>


                    <div class="dato">

                        <span>DNI</span>

                        <strong>

                            {{ turnoSeleccionado.usuario.dni }}

                        </strong>

                    </div>


                    <div class="dato">

                        <span>N.º de preinscripción</span>

                        <strong>

                            {{ turnoSeleccionado.usuario.numero_preinscripcion }}

                        </strong>

                    </div>

                </section>


                <!-- DATOS DEL TURNO -->

                <section class="bloque-detalle">

                    <h3>Horario de atención</h3>

                    <div class="dato">

                        <span>Fecha</span>

                        <strong>

                            {{ formatearFecha(
                                turnoSeleccionado.disponibilidad.fecha
                            ) }}

                        </strong>

                    </div>


                    <div class="dato">

                        <span>Hora</span>

                        <strong>

                            {{ turnoSeleccionado.disponibilidad.hora }} hs

                        </strong>

                    </div>

                </section>


                <!-- CARRERAS -->

                <section class="bloque-detalle">

                    <h3>

                        Carreras seleccionadas
                        ({{ turnoSeleccionado.carreras.length }})

                    </h3>

                    <ul class="carreras-detalle">

                        <li
                            v-for="carrera in turnoSeleccionado.carreras"
                            :key="carrera.id"
                        >

                            {{ carrera.nombre }}

                        </li>

                    </ul>

                </section>


                <!-- ACCIONES ADMINISTRATIVAS -->

                <section
                    v-if="turnoSeleccionado.estado === 'pendiente'"
                    class="bloque-detalle"
                >

                    <h3>Gestionar atención</h3>

                    <p
                        v-if="!llegoHorario(turnoSeleccionado)"
                        class="aviso"
                    >

                        Todavía no ha llegado el horario del turno.
                        Las opciones de atención se habilitarán
                        cuando corresponda.

                    </p>


                    <div class="acciones-atencion">

                        <button
                            class="btn reactivar"
                            :disabled="guardando
                                || !llegoHorario(turnoSeleccionado)"
                            @click="cambiarEstado('atendido')"
                        >

                            Marcar atendido

                        </button>


                        <button
                            class="btn secundario"
                            :disabled="guardando
                                || !llegoHorario(turnoSeleccionado)"
                            @click="cambiarEstado('ausente')"
                        >

                            Marcar ausente

                        </button>


                        <button
                            class="btn peligro"
                            :disabled="guardando"
                            @click="cancelarTurno"
                        >

                            Cancelar turno

                        </button>

                    </div>

                </section>


                <p v-else class="aviso">

                    Este turno forma parte del historial y
                    no admite nuevas modificaciones.

                </p>

            </div>


            <!-- ERRORES DEL MODAL -->

            <p
                v-if="errorDetalle"
                class="mensaje error"
            >

                {{ errorDetalle }}

            </p>


            <div class="acciones-formulario">

                <button
                    class="btn secundario"
                    :disabled="guardando || cargandoDetalle"
                    @click="cerrarDetalle"
                >

                    Cerrar

                </button>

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
    obtenerFechaHoraActual
} from '../../utils/fechaUtils'


// DATOS DEL LISTADO

const turnos = ref([])

const busqueda = ref('')

const filtroFecha = ref('')

const filtroEstado = ref('todos')

const filtroCarrera = ref('todas')


// ESTADOS DE LA INTERFAZ

const cargando = ref(false)

const cargandoDetalle = ref(false)

const guardando = ref(false)

const error = ref('')

const exito = ref('')

const errorDetalle = ref('')


// MODAL DE DETALLE

const mostrarModal = ref(false)

const turnoSeleccionado = ref(null)


// CONTROL DEL TIEMPO

const ahora = ref(obtenerFechaHoraActual())

let temporizador = null


// ETIQUETAS DE LOS ESTADOS

const etiquetasEstado = {

    pendiente: 'Pendiente',

    atendido: 'Atendido',

    cancelado: 'Cancelado',

    ausente: 'Ausente'

}


// OBTENER CARRERAS PRESENTES EN LOS TURNOS

const carrerasDisponibles = computed(() => {

    const carreras = new Map()

    for (const turno of turnos.value) {

        for (const carrera of turno.carreras) {

            carreras.set(carrera.id, carrera)

        }

    }

    return Array.from(carreras.values()).sort(

        (a, b) => a.nombre.localeCompare(b.nombre, 'es')

    )

})


// FILTRAR POR ASPIRANTE, FECHA Y CARRERA

const turnosBase = computed(() => {

    const texto = busqueda.value.trim().toLowerCase()

    return turnos.value.filter(turno => {

        const nombreCompleto =
            `${turno.usuario.nombre} ${turno.usuario.apellido}`

        const apellidoNombre =
            `${turno.usuario.apellido} ${turno.usuario.nombre}`

        const coincideBusqueda =

            nombreCompleto.toLowerCase().includes(texto)

            || apellidoNombre.toLowerCase().includes(texto)

            || turno.usuario.dni.includes(texto)

            || String(
                turno.usuario.numero_preinscripcion || ''
            ).toLowerCase().includes(texto)


        const coincideFecha =

            !filtroFecha.value

            || turno.disponibilidad.fecha === filtroFecha.value


        const coincideCarrera =

            filtroCarrera.value === 'todas'

            || turno.carreras.some(

                carrera =>
                    carrera.id === Number(filtroCarrera.value)

            )


        return coincideBusqueda
            && coincideFecha
            && coincideCarrera

    })

})


// FILTRAR POR ESTADO Y ORDENAR

const turnosFiltrados = computed(() => {

    return turnosBase.value.filter(turno => {

        return filtroEstado.value === 'todos'

            || turno.estado === filtroEstado.value

    }).sort((a, b) => {

        const fechaHoraA =
            `${a.disponibilidad.fecha}T${a.disponibilidad.hora}`

        const fechaHoraB =
            `${b.disponibilidad.fecha}T${b.disponibilidad.hora}`

        return fechaHoraA.localeCompare(fechaHoraB)

    })

})


// INDICADORES

const cantidadPendientes = computed(() => {

    return turnosBase.value.filter(

        turno => turno.estado === 'pendiente'

    ).length

})


const cantidadAtendidos = computed(() => {

    return turnosBase.value.filter(

        turno => turno.estado === 'atendido'

    ).length

})


const cantidadCancelados = computed(() => {

    return turnosBase.value.filter(

        turno => turno.estado === 'cancelado'

    ).length

})


const cantidadAusentes = computed(() => {

    return turnosBase.value.filter(

        turno => turno.estado === 'ausente'

    ).length

})


// LISTAR TURNOS

async function cargarTurnos() {

    cargando.value = true

    error.value = ''

    ahora.value = obtenerFechaHoraActual()

    try {

        turnos.value = await turnoService.listar()

    } catch (e) {

        error.value = e.response?.data?.mensaje
            || 'No se pudieron cargar los turnos'

    } finally {

        cargando.value = false

    }

}


// LIMPIAR FILTROS

function limpiarFiltros() {

    busqueda.value = ''

    filtroFecha.value = ''

    filtroEstado.value = 'todos'

    filtroCarrera.value = 'todas'

}


// CONSULTAR DETALLE DEL TURNO

async function verDetalle(turno) {

    turnoSeleccionado.value = null

    errorDetalle.value = ''

    exito.value = ''

    mostrarModal.value = true

    cargandoDetalle.value = true

    try {

        turnoSeleccionado.value =
            await turnoService.obtener(turno.id)

    } catch (e) {

        errorDetalle.value = e.response?.data?.mensaje
            || 'No se pudo obtener el detalle del turno'

    } finally {

        cargandoDetalle.value = false

    }

}


// CERRAR MODAL

function cerrarDetalle() {

    if (guardando.value || cargandoDetalle.value) {

        return

    }

    mostrarModal.value = false

    turnoSeleccionado.value = null

    errorDetalle.value = ''

}


// COMPROBAR SI LLEGÓ EL HORARIO DEL TURNO

function llegoHorario(turno) {

    const fechaHora =
        `${turno.disponibilidad.fecha}T${turno.disponibilidad.hora.slice(0, 5)}:00`

    return fechaHora <= ahora.value

}


// CAMBIAR ESTADO DEL TURNO

async function cambiarEstado(nuevoEstado) {

    if (guardando.value || !turnoSeleccionado.value) {

        return

    }

    const turno = turnoSeleccionado.value

    if (turno.estado !== 'pendiente') {

        errorDetalle.value =
            'Solamente se pueden modificar turnos pendientes'

        return

    }

    ahora.value = obtenerFechaHoraActual()

    if (!llegoHorario(turno)) {

        errorDetalle.value =
            'Todavía no ha llegado el horario del turno'

        return

    }

    const confirmar = window.confirm(

        `¿Querés marcar el turno como ${nuevoEstado}?`

    )

    if (!confirmar) {

        return

    }

    guardando.value = true

    errorDetalle.value = ''

    try {

        turnoSeleccionado.value =
            await turnoService.modificar(

                turno.id,

                {
                    estado: nuevoEstado
                }

            )

        exito.value =
            `Turno marcado como ${nuevoEstado} correctamente`

        mostrarModal.value = false

        turnoSeleccionado.value = null

        await cargarTurnos()

    } catch (e) {

        errorDetalle.value = e.response?.data?.mensaje
            || 'No se pudo modificar el estado del turno'

    } finally {

        guardando.value = false

    }

}


// CANCELAR TURNO

async function cancelarTurno() {

    if (guardando.value || !turnoSeleccionado.value) {

        return

    }

    const turno = turnoSeleccionado.value

    if (turno.estado !== 'pendiente') {

        errorDetalle.value =
            'Solamente se pueden cancelar turnos pendientes'

        return

    }

    const confirmar = window.confirm(

        `¿Querés cancelar el turno de ${turno.usuario.nombre} ${turno.usuario.apellido}?`

    )

    if (!confirmar) {

        return

    }

    guardando.value = true

    errorDetalle.value = ''

    try {

        await turnoService.eliminar(turno.id)

        exito.value = 'Turno cancelado correctamente'

        mostrarModal.value = false

        turnoSeleccionado.value = null

        await cargarTurnos()

    } catch (e) {

        errorDetalle.value = e.response?.data?.mensaje
            || 'No se pudo cancelar el turno'

    } finally {

        guardando.value = false

    }

}


// CICLO DE VIDA

onMounted(() => {

    cargarTurnos()

    temporizador = setInterval(() => {

        ahora.value = obtenerFechaHoraActual()

    }, 30000)

})


onUnmounted(() => {

    clearInterval(temporizador)

})

</script>

<style scoped src="../../assets/css/admin-crud.css"></style>


<style scoped>

.indicadores {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 20px;
    margin-bottom: 25px;
}

.indicador {
    background-color: white;
    border: 1px solid #e0e5eb;
    border-left: 5px solid #174a6e;
    border-radius: 8px;
    padding: 20px;
    display: flex;
    flex-direction: column;
    gap: 12px;
    box-shadow: 0 3px 8px rgba(0, 0, 0, 0.05);
}

.indicador span {
    color: #667085;
    font-size: 14px;
}

.indicador strong {
    font-size: 32px;
    color: #174a6e;
}

.indicador-pendiente {
    border-left-color: #d97706;
}

.indicador-atendido {
    border-left-color: #16a34a;
}

.indicador-cancelado {
    border-left-color: #dc2626;
}

.indicador-ausente {
    border-left-color: #64748b;
}

.campo-busqueda {
    flex: 1;
    min-width: 230px;
}

.campo-carrera {
    flex: 1;
    min-width: 200px;
    max-width: 100%;
}

.campo-carrera select {
    max-width: 350px;
}

.jornada {
    font-weight: bold;
    color: #174a6e;
    margin-bottom: 20px;
}

.datos-aspirante {
    display: flex;
    flex-direction: column;
    gap: 6px;
    min-width: 130px;
}

.fecha-tabla {
    white-space: nowrap;
}

.lista-carreras {
    padding-left: 18px;
    margin: 0;
    font-size: 14px;
    line-height: 1.6;
    min-width: 180px;
}

.lista-carreras li {
    margin-bottom: 5px;
}

.detalle-turno {
    display: flex;
    flex-direction: column;
    gap: 20px;
}

.encabezado-detalle {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 15px;
    padding: 15px;
    background-color: #e4eff7;
    border-radius: 6px;
    color: #174a6e;
}

.bloque-detalle {
    border: 1px solid #e0e5eb;
    border-radius: 6px;
    padding: 15px;
}

.bloque-detalle h3 {
    color: #174a6e;
    font-size: 17px;
    margin: 0 0 15px;
}

.dato {
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 10px;
    padding: 10px 0;
    border-bottom: 1px solid #eef1f5;
    font-size: 14px;
}

.dato:last-child {
    border-bottom: none;
}

.dato span {
    color: #667085;
}

.dato strong {
    color: #344054;
}

.carreras-detalle {
    padding-left: 20px;
    margin-bottom: 0;
    line-height: 1.7;
    color: #344054;
}

.carreras-detalle li {
    margin-bottom: 8px;
}

.acciones-atencion {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
}

.aviso {
    background-color: #f1f5f9;
    border-left: 4px solid #174a6e;
    padding: 12px;
    color: #475569;
    font-size: 14px;
    line-height: 1.5;
    border-radius: 4px;
}

@media (max-width: 1100px) {

    .indicadores {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }

}

@media (max-width: 550px) {

    .indicadores {
        grid-template-columns: 1fr;
    }

    .campo-busqueda,
    .campo-carrera {
        min-width: 0;
    }

    .campo-carrera select {
        max-width: 100%;
    }

    .dato {
        flex-direction: column;
    }

    .acciones-atencion {
        flex-direction: column;
    }

}

</style>