<template>

    <section class="pagina">


        <!-- ENCABEZADO -->

        <header class="encabezado">

            <div>

                <h1>Gestión de carreras</h1>

                <p class="subtitulo">
                    Administrá las carreras disponibles
                    para los aspirantes.
                </p>

            </div>


            <button
                class="btn primario"
                :disabled="guardando || cargando"
                @click="nuevaCarrera"
            >

                + Nueva carrera

            </button>

        </header>


        <!-- MENSAJES -->

        <p v-if="exito" class="mensaje exito">

            {{ exito }}

        </p>

        <p v-if="error" class="mensaje error">

            {{ error }}

        </p>


        <!-- CONTENEDOR DEL LISTADO -->

        <div class="contenedor-tabla">


            <!-- FILTROS -->

            <div class="filtros">

                <div class="campo">

                    <label for="busqueda">
                        Buscar carrera
                    </label>

                    <input
                        id="busqueda"
                        type="search"
                        v-model="busqueda"
                        placeholder="Nombre de la carrera..."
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

                        <option value="todas">
                            Todas
                        </option>

                        <option value="activas">
                            Activas
                        </option>

                        <option value="inactivas">
                            Inactivas
                        </option>

                    </select>

                </div>


                <button
                    class="btn secundario"
                    @click="cargarCarreras"
                    :disabled="cargando || guardando"
                >

                    Actualizar

                </button>

            </div>


            <!-- ESTADO DE CARGA -->

            <p v-if="cargando" class="informacion">

                Cargando carreras...

            </p>


            <!-- TABLA -->

            <div v-else class="tabla-responsive">

                <table>

                    <thead>

                        <tr>

                            <th>ID</th>

                            <th>Nombre de la carrera</th>

                            <th>Estado</th>

                            <th>Acciones</th>

                        </tr>

                    </thead>


                    <tbody>

                        <tr
                            v-for="carrera in carrerasFiltradas"
                            :key="carrera.id"
                        >

                            <td>{{ carrera.id }}</td>

                            <td>{{ carrera.nombre }}</td>


                            <td>

                                <span
                                    class="estado"
                                    :class="carrera.activa
                                        ? 'activa'
                                        : 'inactiva'"
                                >

                                    {{ carrera.activa
                                        ? 'Activa'
                                        : 'Inactiva' }}

                                </span>

                            </td>


                            <td>

                                <div class="acciones">

                                    <button
                                        class="btn editar"
                                        :disabled="guardando"
                                        @click="editarCarrera(carrera)"
                                    >

                                        Editar

                                    </button>


                                    <button
                                        v-if="carrera.activa"
                                        class="btn peligro"
                                        :disabled="guardando"
                                        @click="desactivarCarrera(carrera)"
                                    >

                                        Desactivar

                                    </button>


                                    <button
                                        v-else
                                        class="btn reactivar"
                                        :disabled="guardando"
                                        @click="reactivarCarrera(carrera)"
                                    >

                                        Reactivar

                                    </button>

                                </div>

                            </td>

                        </tr>


                        <tr v-if="carrerasFiltradas.length === 0">

                            <td colspan="4" class="sin-resultados">

                                No se encontraron carreras.

                            </td>

                        </tr>

                    </tbody>

                </table>

            </div>


            <!-- PIE DEL LISTADO -->

            <p class="total" v-if="!cargando">

                Mostrando {{ carrerasFiltradas.length }}
                de {{ carreras.length }} carreras

            </p>

        </div>


        <!-- FORMULARIO MODAL -->

        <ModalFormulario
            v-if="mostrarModal"
            :titulo="modoEdicion
                ? 'Editar carrera'
                : 'Nueva carrera'"
            :ocupado="guardando"
            @cerrar="cerrarFormulario"
        >

            <form @submit.prevent="guardarCarrera">

                <div class="campo">

                    <label for="nombre">
                        Nombre de la carrera
                    </label>

                    <input
                        id="nombre"
                        type="text"
                        v-model="formulario.nombre"
                        maxlength="150"
                        placeholder="Ingresá el nombre completo"
                        :disabled="guardando"
                        required
                    >

                    <small>
                        Máximo 150 caracteres.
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
                            : 'Guardar carrera' }}

                    </button>

                </div>

            </form>

        </ModalFormulario>

    </section>

</template>


<script setup>

import { ref, reactive, computed, onMounted } from 'vue'

import { carreraService } from '../../services/carreraService'

import ModalFormulario from '../../components/ModalFormulario.vue'


// DATOS DEL LISTADO

const carreras = ref([])

const busqueda = ref('')

const filtroEstado = ref('todas')


// ESTADOS DE LA INTERFAZ

const cargando = ref(false)

const guardando = ref(false)

const error = ref('')

const exito = ref('')

const errorFormulario = ref('')


// DATOS DEL FORMULARIO

const mostrarModal = ref(false)

const modoEdicion = ref(false)

const carreraSeleccionada = ref(null)


const formulario = reactive({

    nombre: ''

})


// FILTRADO DE CARRERAS

const carrerasFiltradas = computed(() => {

    return carreras.value.filter(carrera => {

        const coincideNombre = carrera.nombre
            .toLowerCase()
            .includes(busqueda.value.trim().toLowerCase())


        const coincideEstado =

            filtroEstado.value === 'todas'

            || (
                filtroEstado.value === 'activas'
                && carrera.activa
            )

            || (
                filtroEstado.value === 'inactivas'
                && !carrera.activa
            )


        return coincideNombre && coincideEstado

    })

})


// LISTAR CARRERAS

async function cargarCarreras() {

    cargando.value = true

    error.value = ''

    try {

        carreras.value = await carreraService.listar()

    } catch (e) {

        error.value = e.response?.data?.mensaje
            || 'No se pudieron cargar las carreras'

    } finally {

        cargando.value = false

    }

}


// ABRIR FORMULARIO DE CREACIÓN

function nuevaCarrera() {

    modoEdicion.value = false

    carreraSeleccionada.value = null

    formulario.nombre = ''

    errorFormulario.value = ''

    exito.value = ''

    mostrarModal.value = true

}


// ABRIR FORMULARIO DE EDICIÓN

function editarCarrera(carrera) {

    modoEdicion.value = true

    carreraSeleccionada.value = carrera.id

    formulario.nombre = carrera.nombre

    errorFormulario.value = ''

    exito.value = ''

    mostrarModal.value = true

}


// CERRAR FORMULARIO

function cerrarFormulario() {

    if (guardando.value) {

        return

    }

    mostrarModal.value = false

    errorFormulario.value = ''

}


// VALIDAR FORMULARIO

function validarFormulario() {

    if (!formulario.nombre.trim()) {

        errorFormulario.value = 'El nombre es obligatorio'

        return false

    }

    if (formulario.nombre.trim().length > 150) {

        errorFormulario.value =
            'El nombre no puede superar los 150 caracteres'

        return false

    }

    return true

}


// CREAR O MODIFICAR CARRERA

async function guardarCarrera() {

    errorFormulario.value = ''

    if (!validarFormulario()) {

        return

    }

    guardando.value = true

    try {

        const datos = {

            nombre: formulario.nombre.trim()

        }


        if (modoEdicion.value) {

            await carreraService.modificar(

                carreraSeleccionada.value,

                datos

            )

            exito.value = 'Carrera modificada correctamente'

        } else {

            await carreraService.crear(datos)

            exito.value = 'Carrera creada correctamente'

        }


        mostrarModal.value = false

        await cargarCarreras()

    } catch (e) {

        errorFormulario.value = e.response?.data?.mensaje
            || 'No se pudo guardar la carrera'

    } finally {

        guardando.value = false

    }

}


// DESACTIVAR CARRERA

async function desactivarCarrera(carrera) {

    const confirmar = window.confirm(

        `¿Estás segura de que querés desactivar la carrera "${carrera.nombre}"?`

    )

    if (!confirmar) {

        return

    }

    error.value = ''

    exito.value = ''

    guardando.value = true

    try {

        await carreraService.eliminar(carrera.id)

        exito.value = 'Carrera desactivada correctamente'

        await cargarCarreras()

    } catch (e) {

        error.value = e.response?.data?.mensaje
            || 'No se pudo desactivar la carrera'

    } finally {

        guardando.value = false

    }

}


// REACTIVAR CARRERA

async function reactivarCarrera(carrera) {

    const confirmar = window.confirm(

        `¿Querés reactivar la carrera "${carrera.nombre}"?`

    )

    if (!confirmar) {

        return

    }

    error.value = ''

    exito.value = ''

    guardando.value = true

    try {

        await carreraService.modificar(

            carrera.id,

            {
                nombre: carrera.nombre,
                activa: true
            }

        )

        exito.value = 'Carrera reactivada correctamente'

        await cargarCarreras()

    } catch (e) {

        error.value = e.response?.data?.mensaje
            || 'No se pudo reactivar la carrera'

    } finally {

        guardando.value = false

    }

}


// CARGAR DATOS AL INGRESAR A LA VISTA

onMounted(() => {

    cargarCarreras()

})

</script>



<style scoped>

.pagina {
    max-width: 1400px;
    margin: 0 auto;
}

.encabezado {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 20px;
    margin-bottom: 25px;
}

h1 {
    color: #174a6e;
    font-size: 30px;
    margin: 0 0 8px;
}

.subtitulo {
    color: #667085;
    margin: 0;
}

.contenedor-tabla {
    background-color: white;
    border: 1px solid #e0e5eb;
    border-radius: 10px;
    padding: 25px;
    box-shadow: 0 3px 8px rgba(0, 0, 0, 0.05);
}

.filtros {
    display: flex;
    align-items: flex-end;
    flex-wrap: wrap;
    gap: 20px;
    margin-bottom: 25px;
}

.campo {
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.filtros .campo:first-child {
    flex: 1;
    min-width: 200px;
}

label {
    font-weight: bold;
    font-size: 14px;
    color: #344054;
}

input,
select {
    padding: 11px;
    border: 1px solid #cbd5e1;
    border-radius: 5px;
    font-size: 15px;
    width: 100%;
}

input:focus,
select:focus {
    outline: 2px solid #3679a5;
    outline-offset: 1px;
}

small {
    color: #667085;
}

.tabla-responsive {
    overflow-x: auto;
}

table {
    width: 100%;
    border-collapse: collapse;
}

thead {
    background-color: #174a6e;
    color: white;
}

th,
td {
    padding: 15px;
    text-align: left;
    border-bottom: 1px solid #e0e5eb;
}

th {
    font-size: 14px;
}

tbody tr:hover {
    background-color: #f4f6f9;
}

.estado {
    display: inline-block;
    padding: 6px 12px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: bold;
}

.activa {
    background-color: #dcfce7;
    color: #166534;
}

.inactiva {
    background-color: #e5e7eb;
    color: #4b5563;
}

.acciones {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}

.btn {
    padding: 10px 15px;
    border: none;
    border-radius: 5px;
    cursor: pointer;
    font-size: 14px;
    font-weight: 500;
    transition: background-color 0.2s;
}

.btn:disabled {
    opacity: 0.5;
    cursor: not-allowed;
}

.primario {
    background-color: #174a6e;
    color: white;
}

.primario:hover {
    background-color: #245c83;
}

.secundario {
    background-color: #e5e7eb;
    color: #374151;
}

.secundario:hover {
    background-color: #d1d5db;
}

.editar {
    background-color: #e0efff;
    color: #174a6e;
}

.editar:hover {
    background-color: #c7e0f5;
}

.peligro {
    background-color: #fee2e2;
    color: #b91c1c;
}

.peligro:hover {
    background-color: #fecaca;
}

.reactivar {
    background-color: #dcfce7;
    color: #166534;
}

.reactivar:hover {
    background-color: #bbf7d0;
}

.mensaje {
    padding: 15px;
    border-radius: 5px;
    margin-bottom: 20px;
}

.exito {
    background-color: #dcfce7;
    color: #166534;
}

.error {
    background-color: #fee2e2;
    color: #b91c1c;
}

.informacion {
    color: #174a6e;
}

.sin-resultados {
    text-align: center;
    color: #667085;
    padding: 30px;
}

.total {
    color: #667085;
    font-size: 14px;
    margin-bottom: 0;
}

.acciones-formulario {
    display: flex;
    justify-content: flex-end;
    flex-wrap: wrap;
    gap: 12px;
    margin-top: 25px;
}

@media (max-width: 768px) {

    .contenedor-tabla {
        padding: 15px;
    }

    h1 {
        font-size: 24px;
    }

    .filtros {
        flex-direction: column;
        align-items: stretch;
    }

}

</style>