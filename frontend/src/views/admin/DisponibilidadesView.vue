<template>

    <section class="pagina">

        <!-- ENCABEZADO -->

        <header class="encabezado">

            <div>

                <h1>Gestión de disponibilidades</h1>

                <p class="subtitulo">
                    Administrá las jornadas y horarios de atención.
                </p>

            </div>

            <div class="acciones">

                <button
                    class="btn primario"
                    :disabled="guardando || cargando"
                    @click="nuevoHorario"
                >

                    + Nuevo horario

                </button>

                <button
                    class="btn generar"
                    :disabled="guardando || cargando"
                    @click="abrirGenerarJornada"
                >

                    Generar jornada completa

                </button>

            </div>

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

            <article class="indicador indicador-libre">

                <span>Horarios libres</span>

                <strong>{{ cantidadLibres }}</strong>

            </article>

            <article class="indicador indicador-ocupado">

                <span>Horarios ocupados</span>

                <strong>{{ cantidadOcupados }}</strong>

            </article>

            <article class="indicador indicador-deshabilitado">

                <span>Deshabilitados</span>

                <strong>{{ cantidadDeshabilitados }}</strong>

            </article>

            <article class="indicador indicador-vencido">

                <span>Vencidos</span>

                <strong>{{ cantidadVencidos }}</strong>

            </article>

        </div>


        <!-- LISTADO -->

        <div class="contenedor-tabla">

            <!-- FILTROS -->

            <div class="filtros">

                <div class="campo">

                    <label for="filtro-fecha">
                        Fecha
                    </label>

                    <input
                        id="filtro-fecha"
                        type="date"
                        v-model="filtroFecha"
                    >

                </div>

                <div class="campo">

                    <label for="filtro-estado">
                        Estado
                    </label>

                    <select
                        id="filtro-estado"
                        v-model="filtroEstado"
                    >

                        <option value="todos">
                            Todos
                        </option>

                        <option value="libre">
                            Libres
                        </option>

                        <option value="ocupado">
                            Ocupados
                        </option>

                        <option value="deshabilitado">
                            Deshabilitados
                        </option>

                        <option value="vencido">
                            Vencidos
                        </option>

                    </select>

                </div>

                <button
                    class="btn secundario"
                    @click="limpiarFiltros"
                >

                    Limpiar filtros

                </button>

                <button
                    class="btn secundario"
                    :disabled="cargando || guardando"
                    @click="cargarDisponibilidades"
                >

                    Actualizar

                </button>

            </div>


            <!-- INFORMACIÓN DE LA JORNADA -->

            <p class="jornada">

                {{ filtroFecha
                    ? `Jornada del ${formatearFecha(filtroFecha)}`
                    : 'Todas las jornadas' }}

            </p>


            <p v-if="cargando" class="informacion">

                Cargando disponibilidades...

            </p>


            <!-- TABLA -->

            <div v-else class="tabla-responsive">

                <table>

                    <thead>

                        <tr>

                            <th>ID</th>

                            <th>Fecha</th>

                            <th>Hora</th>

                            <th>Estado</th>

                            <th>Acciones</th>

                        </tr>

                    </thead>

                    <tbody>

                        <tr
                            v-for="disponibilidad in disponibilidadesFiltradas"
                            :key="disponibilidad.id"
                        >

                            <td>

                                {{ disponibilidad.id }}

                            </td>

                            <td>

                                {{ formatearFecha(disponibilidad.fecha) }}

                            </td>

                            <td>

                                {{ disponibilidad.hora }}

                            </td>

                            <td>

                                <span
                                    class="estado"
                                    :class="obtenerEstado(disponibilidad)"
                                >

                                    {{ etiquetasEstado[obtenerEstado(disponibilidad)] }}

                                </span>

                            </td>

                            <td>

                                <div class="acciones">

                                    <template
                                        v-if="!disponibilidad.ocupada
                                            && !esHorarioVencido(
                                                disponibilidad.fecha,
                                                disponibilidad.hora
                                            )"
                                    >

                                        <button
                                            class="btn editar"
                                            :disabled="guardando"
                                            @click="editarHorario(disponibilidad)"
                                        >

                                            Editar

                                        </button>

                                        <button
                                            v-if="disponibilidad.habilitada"
                                            class="btn peligro"
                                            :disabled="guardando"
                                            @click="deshabilitarHorario(disponibilidad)"
                                        >

                                            Deshabilitar

                                        </button>

                                        <button
                                            v-else
                                            class="btn reactivar"
                                            :disabled="guardando"
                                            @click="habilitarHorario(disponibilidad)"
                                        >

                                            Habilitar

                                        </button>

                                    </template>

                                    <span
                                        v-else
                                        class="sin-acciones"
                                    >

                                        {{ disponibilidad.ocupada
                                            ? 'Turno asignado'
                                            : 'Horario pasado' }}

                                    </span>

                                </div>

                            </td>

                        </tr>


                        <tr v-if="disponibilidadesFiltradas.length === 0">

                            <td
                                colspan="5"
                                class="sin-resultados"
                            >

                                No se encontraron disponibilidades.

                            </td>

                        </tr>

                    </tbody>

                </table>

            </div>


            <p v-if="!cargando" class="total">

                Mostrando {{ disponibilidadesFiltradas.length }}
                de {{ disponibilidadesPorFecha.length }}
                horarios

            </p>

        </div>


        <!-- MODAL DE CREACIÓN Y EDICIÓN -->

        <ModalFormulario
            v-if="mostrarModal"
            :titulo="modoEdicion
                ? 'Editar horario'
                : 'Nuevo horario'"
            :ocupado="guardando"
            @cerrar="cerrarFormulario"
        >

            <form
                class="formulario"
                @submit.prevent="guardarHorario"
            >

                <div class="campo">

                    <label for="fecha-horario">
                        Fecha de atención
                    </label>

                    <input
                        id="fecha-horario"
                        type="date"
                        v-model="formulario.fecha"
                        :min="obtenerFechaActual()"
                        :disabled="guardando"
                        required
                    >

                    <small>
                        Las jornadas de atención son de lunes a viernes.
                    </small>

                </div>


                <div class="campo">

                    <label for="hora-horario">
                        Horario
                    </label>

                    <select
                        id="hora-horario"
                        v-model="formulario.hora"
                        :disabled="guardando"
                        required
                    >

                        <option value="" disabled>

                            Seleccioná un horario

                        </option>

                        <option
                            v-for="hora in horariosAtencion"
                            :key="hora"
                            :value="hora"
                            :disabled="esHorarioVencido(formulario.fecha, hora)"
                        >

                            {{ hora }}

                        </option>

                    </select>

                    <small>
                        Horarios de 09:00 a 12:00 y de 15:00 a 18:00,
                        con intervalos de cinco minutos.
                    </small>

                </div>


                <p
                    v-if="errorFormulario"
                    class="mensaje error"
                >

                    {{ errorFormulario }}

                </p>


                <div class="acciones-formulario">

                    <button
                        type="button"
                        class="btn secundario"
                        :disabled="guardando"
                        @click="cerrarFormulario"
                    >

                        Cancelar

                    </button>

                    <button
                        type="submit"
                        class="btn primario"
                        :disabled="guardando"
                    >

                        {{ guardando
                            ? 'Guardando...'
                            : 'Guardar horario' }}

                    </button>

                </div>

            </form>

        </ModalFormulario>


        <!-- MODAL DE GENERACIÓN DE JORNADA -->

        <ModalFormulario
            v-if="mostrarModalGenerar"
            titulo="Generar jornada completa"
            :ocupado="guardando"
            @cerrar="cerrarGenerarJornada"
        >

            <form
                class="formulario"
                @submit.prevent="generarJornada"
            >

                <div class="campo">

                    <label for="fecha-generar">
                        Fecha de la jornada
                    </label>

                    <input
                        id="fecha-generar"
                        type="date"
                        v-model="formularioGenerar.fecha"
                        :min="obtenerFechaActual()"
                        :disabled="guardando"
                        required
                    >

                </div>


                <div class="resumen-jornada">

                    <h3>Horarios de atención</h3>

                    <div class="franja">

                        <span>Turno mañana</span>

                        <strong>09:00 a 12:00</strong>

                    </div>

                    <div class="franja">

                        <span>Turno tarde</span>

                        <strong>15:00 a 18:00</strong>

                    </div>

                    <div class="franja">

                        <span>Duración</span>

                        <strong>5 minutos</strong>

                    </div>

                    <div class="franja total-jornada">

                        <span>Máximo por jornada</span>

                        <strong>72 horarios</strong>

                    </div>

                </div>


                <small>

                    Los horarios existentes no se duplicarán.
                    Los horarios deshabilitados conservarán su estado.
                    Si seleccionás el día de hoy, solamente se generarán
                    horarios futuros.

                </small>


                <p
                    v-if="errorFormulario"
                    class="mensaje error"
                >

                    {{ errorFormulario }}

                </p>


                <div class="acciones-formulario">

                    <button
                        type="button"
                        class="btn secundario"
                        :disabled="guardando"
                        @click="cerrarGenerarJornada"
                    >

                        Cancelar

                    </button>

                    <button
                        type="submit"
                        class="btn primario"
                        :disabled="guardando"
                    >

                        {{ guardando
                            ? 'Generando...'
                            : 'Generar horarios' }}

                    </button>

                </div>

            </form>

        </ModalFormulario>

    </section>

</template>


<script setup>

import { ref, reactive, computed, onMounted, onUnmounted } from 'vue'

import { disponibilidadService } from '../../services/disponibilidadService'

import ModalFormulario from '../../components/ModalFormulario.vue'

import {
    obtenerFechaHoraActual,
    obtenerFechaActual,
    formatearFecha,
    esDiaLaboral,
    esHorarioVencido,
    obtenerHorariosAtencion
} from '../../utils/fechaUtils'


// DATOS DEL LISTADO

const disponibilidades = ref([])

const filtroFecha = ref(obtenerFechaActual())

const filtroEstado = ref('todos')

const horariosAtencion = obtenerHorariosAtencion()

const ahora = ref(obtenerFechaHoraActual())

let temporizador = null


// ESTADOS DE LA INTERFAZ

const cargando = ref(false)

const guardando = ref(false)

const error = ref('')

const exito = ref('')

const errorFormulario = ref('')


// FORMULARIO INDIVIDUAL

const mostrarModal = ref(false)

const modoEdicion = ref(false)

const disponibilidadSeleccionada = ref(null)

const formulario = reactive({

    fecha: '',

    hora: ''

})


// FORMULARIO DE GENERACIÓN

const mostrarModalGenerar = ref(false)

const formularioGenerar = reactive({

    fecha: ''

})


// DETERMINAR EL ESTADO DE UNA DISPONIBILIDAD

function obtenerEstado(disponibilidad) {

    if (disponibilidad.ocupada) {

        return 'ocupado'

    }

    if (!disponibilidad.habilitada) {

        return 'deshabilitado'

    }

    const fechaHora =
        `${disponibilidad.fecha}T${disponibilidad.hora.slice(0, 5)}:00`

    if (fechaHora <= ahora.value) {

        return 'vencido'

    }

    return 'libre'

}


const etiquetasEstado = {

    libre: 'Libre',

    ocupado: 'Ocupado',

    deshabilitado: 'Deshabilitado',

    vencido: 'Vencido'

}


// FILTRAR POR FECHA

const disponibilidadesPorFecha = computed(() => {

    return disponibilidades.value.filter(disponibilidad => {

        return !filtroFecha.value
            || disponibilidad.fecha === filtroFecha.value

    })

})


// FILTRAR POR ESTADO

const disponibilidadesFiltradas = computed(() => {

    return disponibilidadesPorFecha.value.filter(disponibilidad => {

        return filtroEstado.value === 'todos'

            || obtenerEstado(disponibilidad) === filtroEstado.value

    })

})


// INDICADORES DE LA JORNADA

const cantidadLibres = computed(() => {

    return disponibilidadesPorFecha.value.filter(

        disponibilidad => obtenerEstado(disponibilidad) === 'libre'

    ).length

})


const cantidadOcupados = computed(() => {

    return disponibilidadesPorFecha.value.filter(

        disponibilidad => obtenerEstado(disponibilidad) === 'ocupado'

    ).length

})


const cantidadDeshabilitados = computed(() => {

    return disponibilidadesPorFecha.value.filter(

        disponibilidad => obtenerEstado(disponibilidad) === 'deshabilitado'

    ).length

})


const cantidadVencidos = computed(() => {

    return disponibilidadesPorFecha.value.filter(

        disponibilidad => obtenerEstado(disponibilidad) === 'vencido'

    ).length

})


// LISTAR DISPONIBILIDADES

async function cargarDisponibilidades() {

    cargando.value = true

    error.value = ''

    ahora.value = obtenerFechaHoraActual()

    try {

        disponibilidades.value =
            await disponibilidadService.listar()

    } catch (e) {

        error.value = e.response?.data?.mensaje
            || 'No se pudieron cargar las disponibilidades'

    } finally {

        cargando.value = false

    }

}


// LIMPIAR FILTROS

function limpiarFiltros() {

    filtroFecha.value = ''

    filtroEstado.value = 'todos'

}


// ABRIR FORMULARIO DE CREACIÓN

function nuevoHorario() {

    modoEdicion.value = false

    disponibilidadSeleccionada.value = null

    formulario.fecha =
        filtroFecha.value >= obtenerFechaActual()
            ? filtroFecha.value
            : obtenerFechaActual()

    formulario.hora = ''

    errorFormulario.value = ''

    exito.value = ''

    mostrarModal.value = true

}


// ABRIR FORMULARIO DE EDICIÓN

function editarHorario(disponibilidad) {

    modoEdicion.value = true

    disponibilidadSeleccionada.value = disponibilidad.id

    formulario.fecha = disponibilidad.fecha

    formulario.hora = disponibilidad.hora.slice(0, 5)

    errorFormulario.value = ''

    exito.value = ''

    mostrarModal.value = true

}


// CERRAR FORMULARIO INDIVIDUAL

function cerrarFormulario() {

    if (guardando.value) {

        return

    }

    mostrarModal.value = false

    errorFormulario.value = ''

}


// VALIDAR FECHA

function validarFecha(fecha) {

    if (!fecha) {

        errorFormulario.value = 'La fecha es obligatoria'

        return false

    }

    if (fecha < obtenerFechaActual()) {

        errorFormulario.value = 'La fecha no puede ser anterior a hoy'

        return false

    }

    if (!esDiaLaboral(fecha)) {

        errorFormulario.value =
            'Las jornadas de atención son de lunes a viernes'

        return false

    }

    return true

}


// VALIDAR FORMULARIO INDIVIDUAL

function validarFormulario() {

    if (!validarFecha(formulario.fecha)) {

        return false

    }

    if (!formulario.hora) {

        errorFormulario.value = 'Debés seleccionar un horario'

        return false

    }

    if (!horariosAtencion.includes(formulario.hora)) {

        errorFormulario.value = 'El horario seleccionado no es válido'

        return false

    }

    if (esHorarioVencido(formulario.fecha, formulario.hora)) {

        errorFormulario.value = 'El horario debe ser posterior al actual'

        return false

    }

    return true

}


// CREAR O MODIFICAR DISPONIBILIDAD

async function guardarHorario() {

    if (guardando.value) {

        return

    }

    errorFormulario.value = ''

    if (!validarFormulario()) {

        return

    }

    guardando.value = true

    try {

        const datos = {

            fecha: formulario.fecha,

            hora: formulario.hora

        }

        if (modoEdicion.value) {

            await disponibilidadService.modificar(

                disponibilidadSeleccionada.value,

                datos

            )

            exito.value = 'Horario modificado correctamente'

        } else {

            await disponibilidadService.crear(datos)

            exito.value = 'Horario creado correctamente'

        }

        filtroFecha.value = formulario.fecha

        filtroEstado.value = 'todos'

        mostrarModal.value = false

        await cargarDisponibilidades()

    } catch (e) {

        errorFormulario.value = e.response?.data?.mensaje
            || 'No se pudo guardar el horario'

    } finally {

        guardando.value = false

    }

}


// DESHABILITAR DISPONIBILIDAD

async function deshabilitarHorario(disponibilidad) {

    const confirmar = window.confirm(

        `¿Querés deshabilitar el horario del ${formatearFecha(disponibilidad.fecha)} a las ${disponibilidad.hora}?`

    )

    if (!confirmar) {

        return

    }

    guardando.value = true

    error.value = ''

    exito.value = ''

    try {

        await disponibilidadService.eliminar(disponibilidad.id)

        exito.value = 'Horario deshabilitado correctamente'

        await cargarDisponibilidades()

    } catch (e) {

        error.value = e.response?.data?.mensaje
            || 'No se pudo deshabilitar el horario'

    } finally {

        guardando.value = false

    }

}


// HABILITAR DISPONIBILIDAD

async function habilitarHorario(disponibilidad) {

    const confirmar = window.confirm(

        `¿Querés habilitar nuevamente el horario de las ${disponibilidad.hora}?`

    )

    if (!confirmar) {

        return

    }

    guardando.value = true

    error.value = ''

    exito.value = ''

    try {

        await disponibilidadService.modificar(

            disponibilidad.id,

            {
                habilitada: true
            }

        )

        exito.value = 'Horario habilitado correctamente'

        await cargarDisponibilidades()

    } catch (e) {

        error.value = e.response?.data?.mensaje
            || 'No se pudo habilitar el horario'

    } finally {

        guardando.value = false

    }

}


// ABRIR FORMULARIO DE GENERACIÓN

function abrirGenerarJornada() {

    formularioGenerar.fecha =
        filtroFecha.value >= obtenerFechaActual()
            ? filtroFecha.value
            : obtenerFechaActual()

    errorFormulario.value = ''

    exito.value = ''

    mostrarModalGenerar.value = true

}


// CERRAR FORMULARIO DE GENERACIÓN

function cerrarGenerarJornada() {

    if (guardando.value) {

        return

    }

    mostrarModalGenerar.value = false

    errorFormulario.value = ''

}


// GENERAR JORNADA COMPLETA

async function generarJornada() {

    if (guardando.value) {

        return

    }

    errorFormulario.value = ''

    if (!validarFecha(formularioGenerar.fecha)) {

        return

    }

    guardando.value = true

    try {

        const respuesta = await disponibilidadService.generar({

            fecha: formularioGenerar.fecha

        })

        if (respuesta.cantidad_creada === 0) {

            exito.value =
                'No se generaron nuevos horarios. Los horarios futuros ya existen o la jornada ha finalizado.'

        } else {

            exito.value =
                `Se generaron ${respuesta.cantidad_creada} horarios correctamente`

        }

        filtroFecha.value = formularioGenerar.fecha

        filtroEstado.value = 'todos'

        mostrarModalGenerar.value = false

        await cargarDisponibilidades()

    } catch (e) {

        errorFormulario.value = e.response?.data?.mensaje
            || 'No se pudo generar la jornada'

    } finally {

        guardando.value = false

    }

}


// CICLO DE VIDA

onMounted(() => {

    cargarDisponibilidades()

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

.generar {
    background-color: #245c83;
    color: white;
}

.generar:hover {
    background-color: #123b58;
}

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

.indicador-libre {
    border-left-color: #16a34a;
}

.indicador-ocupado {
    border-left-color: #d97706;
}

.indicador-deshabilitado {
    border-left-color: #64748b;
}

.indicador-vencido {
    border-left-color: #94a3b8;
}

.jornada {
    font-weight: bold;
    color: #174a6e;
    margin-bottom: 20px;
}

.sin-acciones {
    font-size: 13px;
    color: #667085;
}

.resumen-jornada {
    background-color: #e4eff7;
    padding: 20px;
    border-radius: 6px;
}

.resumen-jornada h3 {
    color: #174a6e;
    margin: 0 0 15px;
}

.franja {
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 10px;
    padding: 10px 0;
    font-size: 14px;
}

.total-jornada {
    border-top: 1px solid #b8d0e2;
    margin-top: 10px;
    padding-top: 15px;
    color: #174a6e;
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

}

</style>