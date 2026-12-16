<template>

    <section class="pagina">

        <!-- ENCABEZADO -->

        <header class="encabezado">

            <div>

                <h1>Gestión de usuarios</h1>

                <p class="subtitulo">
                    Consultá y administrá las cuentas registradas.
                </p>

            </div>

            <button
                class="btn primario"
                :disabled="cargando || guardando"
                @click="cargarUsuarios"
            >

                Actualizar usuarios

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

            <article class="indicador indicador-aspirantes">

                <span>Aspirantes</span>

                <strong>{{ cantidadAspirantes }}</strong>

            </article>

            <article class="indicador indicador-administradores">

                <span>Administradores</span>

                <strong>{{ cantidadAdministradores }}</strong>

            </article>

            <article class="indicador indicador-activos">

                <span>Usuarios activos</span>

                <strong>{{ cantidadActivos }}</strong>

            </article>

            <article class="indicador indicador-inactivos">

                <span>Usuarios inactivos</span>

                <strong>{{ cantidadInactivos }}</strong>

            </article>

        </div>


        <!-- LISTADO DE USUARIOS -->

        <div class="contenedor-tabla">

            <!-- FILTROS -->

            <div class="filtros">

                <div class="campo campo-busqueda">

                    <label for="busqueda">
                        Buscar usuario
                    </label>

                    <input
                        id="busqueda"
                        type="search"
                        v-model="busqueda"
                        placeholder="Nombre, DNI, correo o preinscripción"
                    >

                </div>

                <div class="campo">

                    <label for="filtro-rol">
                        Rol
                    </label>

                    <select
                        id="filtro-rol"
                        v-model="filtroRol"
                    >

                        <option value="todos">
                            Todos
                        </option>

                        <option value="administrador">
                            Administradores
                        </option>

                        <option value="aspirante">
                            Aspirantes
                        </option>

                    </select>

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

                        <option value="activo">
                            Activos
                        </option>

                        <option value="inactivo">
                            Inactivos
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


            <!-- ESTADO DE CARGA -->

            <p v-if="cargando" class="informacion">

                Cargando usuarios...

            </p>


            <!-- TABLA -->

            <div v-else class="tabla-responsive">

                <table>

                    <thead>

                        <tr>

                            <th>ID</th>

                            <th>Usuario</th>

                            <th>DNI</th>

                            <th>Rol</th>

                            <th>Estado</th>

                            <th>Acciones</th>

                        </tr>

                    </thead>

                    <tbody>

                        <tr
                            v-for="usuario in usuariosFiltrados"
                            :key="usuario.id"
                        >

                            <td>{{ usuario.id }}</td>

                            <td>

                                <div class="datos-usuario">

                                    <strong>

                                        {{ usuario.apellido }},
                                        {{ usuario.nombre }}

                                    </strong>

                                    <small>

                                        {{ usuario.email }}

                                    </small>

                                    <span
                                        v-if="usuario.id === auth.usuario?.id"
                                        class="mi-cuenta"
                                    >

                                        Mi cuenta

                                    </span>

                                </div>

                            </td>

                            <td>{{ usuario.dni }}</td>

                            <td>

                                <span
                                    class="rol"
                                    :class="usuario.rol"
                                >

                                    {{ etiquetasRol[usuario.rol] }}

                                </span>

                            </td>

                            <td>

                                <span
                                    class="estado"
                                    :class="usuario.activo
                                        ? 'activa'
                                        : 'inactiva'"
                                >

                                    {{ usuario.activo
                                        ? 'Activo'
                                        : 'Inactivo' }}

                                </span>

                            </td>

                            <td>

                                <button
                                    class="btn editar"
                                    :disabled="guardando"
                                    @click="verDetalle(usuario)"
                                >

                                    Ver detalle

                                </button>

                            </td>

                        </tr>

                        <tr v-if="usuariosFiltrados.length === 0">

                            <td
                                colspan="6"
                                class="sin-resultados"
                            >

                                No se encontraron usuarios.

                            </td>

                        </tr>

                    </tbody>

                </table>

            </div>


            <p v-if="!cargando" class="total">

                Mostrando {{ usuariosFiltrados.length }}
                de {{ usuarios.length }} usuarios registrados

            </p>

        </div>


        <!-- MODAL -->

        <ModalFormulario
            v-if="mostrarModal"
            :titulo="modoEdicion
                ? 'Editar usuario'
                : 'Detalle del usuario'"
            :ocupado="guardando || cargandoDetalle"
            @cerrar="cerrarModal"
        >

            <p v-if="cargandoDetalle" class="informacion">

                Cargando información del usuario...

            </p>


            <template v-else-if="usuarioSeleccionado">

                <!-- MODO CONSULTA -->

                <div
                    v-if="!modoEdicion"
                    class="detalle-usuario"
                >

                    <div class="encabezado-detalle">

                        <strong>

                            Usuario N.º {{ usuarioSeleccionado.id }}

                        </strong>

                        <span
                            class="estado"
                            :class="usuarioSeleccionado.activo
                                ? 'activa'
                                : 'inactiva'"
                        >

                            {{ usuarioSeleccionado.activo
                                ? 'Activo'
                                : 'Inactivo' }}

                        </span>

                    </div>


                    <section class="bloque-detalle">

                        <h3>Datos personales</h3>

                        <div class="dato">

                            <span>Nombre</span>

                            <strong>
                                {{ usuarioSeleccionado.nombre }}
                            </strong>

                        </div>

                        <div class="dato">

                            <span>Apellido</span>

                            <strong>
                                {{ usuarioSeleccionado.apellido }}
                            </strong>

                        </div>

                        <div class="dato">

                            <span>DNI</span>

                            <strong>
                                {{ usuarioSeleccionado.dni }}
                            </strong>

                        </div>

                        <div class="dato">

                            <span>Correo electrónico</span>

                            <strong>
                                {{ usuarioSeleccionado.email }}
                            </strong>

                        </div>

                        <div class="dato">

                            <span>Teléfono</span>

                            <strong>

                                {{ usuarioSeleccionado.telefono
                                    || 'No registrado' }}

                            </strong>

                        </div>

                    </section>


                    <section class="bloque-detalle">

                        <h3>Información de la cuenta</h3>

                        <div class="dato">

                            <span>Rol</span>

                            <strong>

                                {{ etiquetasRol[
                                    usuarioSeleccionado.rol
                                ] }}

                            </strong>

                        </div>

                        <div
                            v-if="usuarioSeleccionado.rol === 'aspirante'"
                            class="dato"
                        >

                            <span>N.º de preinscripción</span>

                            <strong>

                                {{ usuarioSeleccionado.numero_preinscripcion
                                    || 'No registrado' }}

                            </strong>

                        </div>

                    </section>


                    <!-- ACCIONES ADMINISTRATIVAS -->

                    <section class="bloque-detalle">

                        <h3>Administrar cuenta</h3>

                        <div class="acciones">

                            <button
                                v-if="puedeEditar"
                                class="btn editar"
                                :disabled="guardando"
                                @click="editarUsuario"
                            >

                                Editar datos

                            </button>

                            <template
                                v-if="usuarioSeleccionado.rol === 'aspirante'"
                            >

                                <button
                                    v-if="usuarioSeleccionado.activo"
                                    class="btn peligro"
                                    :disabled="guardando"
                                    @click="desactivarUsuario"
                                >

                                    Desactivar cuenta

                                </button>

                                <button
                                    v-else
                                    class="btn reactivar"
                                    :disabled="guardando"
                                    @click="reactivarUsuario"
                                >

                                    Reactivar cuenta

                                </button>

                            </template>

                        </div>

                        <p
                            v-if="usuarioSeleccionado.rol === 'administrador'"
                            class="aviso"
                        >

                            Las cuentas administrativas no pueden
                            desactivarse desde este panel.

                        </p>

                        <p
                            v-else-if="usuarioSeleccionado.activo"
                            class="aviso"
                        >

                            Para desactivar una cuenta, el aspirante
                            no debe tener turnos pendientes.

                        </p>

                    </section>

                </div>


                <!-- MODO EDICIÓN -->

                <form
                    v-else
                    class="formulario"
                    @submit.prevent="guardarUsuario"
                >

                    <div class="campo">

                        <label for="nombre">
                            Nombre
                        </label>

                        <input
                            id="nombre"
                            type="text"
                            v-model="formulario.nombre"
                            maxlength="100"
                            :disabled="guardando"
                            required
                        >

                    </div>

                    <div class="campo">

                        <label for="apellido">
                            Apellido
                        </label>

                        <input
                            id="apellido"
                            type="text"
                            v-model="formulario.apellido"
                            maxlength="100"
                            :disabled="guardando"
                            required
                        >

                    </div>

                    <div class="campo">

                        <label for="dni">
                            DNI
                        </label>

                        <input
                            id="dni"
                            type="text"
                            inputmode="numeric"
                            v-model="formulario.dni"
                            maxlength="15"
                            :disabled="guardando"
                            required
                        >

                    </div>

                    <div class="campo">

                        <label for="email">
                            Correo electrónico
                        </label>

                        <input
                            id="email"
                            type="email"
                            v-model="formulario.email"
                            maxlength="120"
                            :disabled="guardando"
                            required
                        >

                    </div>


                    <!-- CAMPOS EXCLUSIVOS DEL ASPIRANTE -->

                    <template
                        v-if="usuarioSeleccionado.rol === 'aspirante'"
                    >

                        <div class="campo">

                            <label for="preinscripcion">
                                Número de preinscripción
                            </label>

                            <input
                                id="preinscripcion"
                                type="text"
                                v-model="formulario.numero_preinscripcion"
                                maxlength="30"
                                :disabled="guardando"
                                required
                            >

                        </div>

                        <div class="campo">

                            <label for="telefono">
                                Teléfono
                            </label>

                            <input
                                id="telefono"
                                type="tel"
                                v-model="formulario.telefono"
                                maxlength="30"
                                :disabled="guardando"
                                required
                            >

                        </div>

                    </template>


                    <p class="aviso">

                        El rol, el estado de la cuenta y la contraseña
                        no se modifican mediante este formulario.

                    </p>

                    <div class="acciones-formulario">

                        <button
                            type="button"
                            class="btn secundario"
                            :disabled="guardando"
                            @click="cancelarEdicion"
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
                                : 'Guardar cambios' }}

                        </button>

                    </div>

                </form>

            </template>


            <!-- ERRORES DEL MODAL -->

            <p
                v-if="errorFormulario"
                class="mensaje error"
                role="alert"
            >

                {{ errorFormulario }}

            </p>


            <div
                v-if="!modoEdicion"
                class="acciones-formulario"
            >

                <button
                    class="btn secundario"
                    :disabled="guardando || cargandoDetalle"
                    @click="cerrarModal"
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
    reactive,
    computed,
    onMounted
} from 'vue'

import { usuarioService } from '../../services/usuarioService'

import { useAuthStore } from '../../stores/authStore'

import ModalFormulario from '../../components/ModalFormulario.vue'


const auth = useAuthStore()


// DATOS DEL LISTADO

const usuarios = ref([])

const busqueda = ref('')

const filtroRol = ref('todos')

const filtroEstado = ref('todos')


// ESTADOS DE LA INTERFAZ

const cargando = ref(false)

const cargandoDetalle = ref(false)

const guardando = ref(false)

const error = ref('')

const exito = ref('')

const errorFormulario = ref('')


// MODAL

const mostrarModal = ref(false)

const modoEdicion = ref(false)

const usuarioSeleccionado = ref(null)


// FORMULARIO

const formulario = reactive({

    nombre: '',

    apellido: '',

    dni: '',

    numero_preinscripcion: '',

    email: '',

    telefono: ''

})


// ETIQUETAS

const etiquetasRol = {

    administrador: 'Administrador',

    aspirante: 'Aspirante'

}


// FILTRAR USUARIOS

const usuariosFiltrados = computed(() => {

    const texto = busqueda.value.trim().toLowerCase()

    return usuarios.value.filter(usuario => {

        const nombreCompleto =
            `${usuario.nombre} ${usuario.apellido}`

        const apellidoNombre =
            `${usuario.apellido} ${usuario.nombre}`

        const coincideBusqueda =

            nombreCompleto.toLowerCase().includes(texto)

            || apellidoNombre.toLowerCase().includes(texto)

            || usuario.dni.includes(texto)

            || usuario.email.toLowerCase().includes(texto)

            || String(
                usuario.numero_preinscripcion || ''
            ).toLowerCase().includes(texto)


        const coincideRol =

            filtroRol.value === 'todos'

            || usuario.rol === filtroRol.value


        const coincideEstado =

            filtroEstado.value === 'todos'

            || (filtroEstado.value === 'activo'
                && usuario.activo)

            || (filtroEstado.value === 'inactivo'
                && !usuario.activo)


        return coincideBusqueda
            && coincideRol
            && coincideEstado

    }).sort((a, b) => {

        return a.apellido.localeCompare(b.apellido, 'es')
            || a.nombre.localeCompare(b.nombre, 'es')

    })

})


// INDICADORES

const cantidadAspirantes = computed(() => {

    return usuarios.value.filter(

        usuario => usuario.rol === 'aspirante'

    ).length

})


const cantidadAdministradores = computed(() => {

    return usuarios.value.filter(

        usuario => usuario.rol === 'administrador'

    ).length

})


const cantidadActivos = computed(() => {

    return usuarios.value.filter(

        usuario => usuario.activo

    ).length

})


const cantidadInactivos = computed(() => {

    return usuarios.value.filter(

        usuario => !usuario.activo

    ).length

})


// PERMISOS DE EDICIÓN

const puedeEditar = computed(() => {

    if (!usuarioSeleccionado.value) {

        return false

    }

    return usuarioSeleccionado.value.rol === 'aspirante'

        || usuarioSeleccionado.value.id === auth.usuario?.id

})


// LISTAR USUARIOS

async function cargarUsuarios() {

    cargando.value = true

    error.value = ''

    try {

        usuarios.value = await usuarioService.listar()

    } catch (e) {

        error.value = e.response?.data?.mensaje
            || 'No se pudieron cargar los usuarios'

    } finally {

        cargando.value = false

    }

}


// LIMPIAR FILTROS

function limpiarFiltros() {

    busqueda.value = ''

    filtroRol.value = 'todos'

    filtroEstado.value = 'todos'

}


// CONSULTAR DETALLE

async function verDetalle(usuario) {

    usuarioSeleccionado.value = null

    modoEdicion.value = false

    errorFormulario.value = ''

    exito.value = ''

    mostrarModal.value = true

    cargandoDetalle.value = true

    try {

        usuarioSeleccionado.value =
            await usuarioService.obtener(usuario.id)

    } catch (e) {

        errorFormulario.value = e.response?.data?.mensaje
            || 'No se pudieron obtener los datos del usuario'

    } finally {

        cargandoDetalle.value = false

    }

}


// CERRAR MODAL

function cerrarModal() {

    if (guardando.value || cargandoDetalle.value) {

        return

    }

    mostrarModal.value = false

    modoEdicion.value = false

    usuarioSeleccionado.value = null

    errorFormulario.value = ''

}


// ACTIVAR MODO EDICIÓN

function editarUsuario() {

    if (!puedeEditar.value) {

        return

    }

    const usuario = usuarioSeleccionado.value

    formulario.nombre = usuario.nombre

    formulario.apellido = usuario.apellido

    formulario.dni = usuario.dni

    formulario.numero_preinscripcion =
        usuario.numero_preinscripcion || ''

    formulario.email = usuario.email

    formulario.telefono = usuario.telefono || ''

    errorFormulario.value = ''

    modoEdicion.value = true

}


// VOLVER AL DETALLE

function cancelarEdicion() {

    if (guardando.value) {

        return

    }

    modoEdicion.value = false

    errorFormulario.value = ''

}


// VALIDAR FORMULARIO

function validarFormulario() {

    if (
        !formulario.nombre.trim()
        || !formulario.apellido.trim()
        || !formulario.dni.trim()
        || !formulario.email.trim()
    ) {

        errorFormulario.value =
            'Debés completar todos los campos obligatorios'

        return false

    }

    if (!/^[0-9]+$/.test(formulario.dni.trim())) {

        errorFormulario.value =
            'El DNI solo puede contener números'

        return false

    }

    const formatoEmail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/

    if (!formatoEmail.test(formulario.email.trim())) {

        errorFormulario.value =
            'El correo electrónico no es válido'

        return false

    }

    if (usuarioSeleccionado.value.rol === 'aspirante') {

        if (
            !formulario.numero_preinscripcion.trim()
            || !formulario.telefono.trim()
        ) {

            errorFormulario.value =
                'La preinscripción y el teléfono son obligatorios para los aspirantes'

            return false

        }

    }

    return true

}


// GUARDAR MODIFICACIONES

async function guardarUsuario() {

    if (guardando.value || !puedeEditar.value) {

        return

    }

    errorFormulario.value = ''

    if (!validarFormulario()) {

        return

    }

    guardando.value = true

    try {

        const datos = {

            nombre: formulario.nombre.trim(),

            apellido: formulario.apellido.trim(),

            dni: formulario.dni.trim(),

            email: formulario.email.trim()

        }

        if (usuarioSeleccionado.value.rol === 'aspirante') {

            datos.numero_preinscripcion =
                formulario.numero_preinscripcion.trim()

            datos.telefono = formulario.telefono.trim()

        }

        const usuarioActualizado =
            await usuarioService.modificar(

                usuarioSeleccionado.value.id,

                datos

            )

        // Si el administrador modificó sus propios datos,
        // actualizamos también la información de Pinia.

        if (usuarioActualizado.id === auth.usuario?.id) {

            auth.actualizarUsuario(usuarioActualizado)

        }

        usuarioSeleccionado.value = usuarioActualizado

        modoEdicion.value = false

        exito.value = 'Usuario modificado correctamente'

        mostrarModal.value = false

        usuarioSeleccionado.value = null

        await cargarUsuarios()

    } catch (e) {

        errorFormulario.value = e.response?.data?.mensaje
            || 'No se pudieron guardar las modificaciones'

    } finally {

        guardando.value = false

    }

}


// DESACTIVAR USUARIO

async function desactivarUsuario() {

    if (guardando.value || !usuarioSeleccionado.value) {

        return

    }

    const usuario = usuarioSeleccionado.value

    if (usuario.rol !== 'aspirante' || !usuario.activo) {

        return

    }

    const confirmar = window.confirm(

        `¿Querés desactivar la cuenta de ${usuario.nombre} ${usuario.apellido}? No podrá iniciar sesión mientras permanezca inactiva.`

    )

    if (!confirmar) {

        return

    }

    guardando.value = true

    errorFormulario.value = ''

    try {

        await usuarioService.eliminar(usuario.id)

        exito.value = 'Usuario desactivado correctamente'

        mostrarModal.value = false

        usuarioSeleccionado.value = null

        await cargarUsuarios()

    } catch (e) {

        errorFormulario.value = e.response?.data?.mensaje
            || 'No se pudo desactivar el usuario'

    } finally {

        guardando.value = false

    }

}


// REACTIVAR USUARIO

async function reactivarUsuario() {

    if (guardando.value || !usuarioSeleccionado.value) {

        return

    }

    const usuario = usuarioSeleccionado.value

    if (usuario.rol !== 'aspirante' || usuario.activo) {

        return

    }

    const confirmar = window.confirm(

        `¿Querés reactivar la cuenta de ${usuario.nombre} ${usuario.apellido}?`

    )

    if (!confirmar) {

        return

    }

    guardando.value = true

    errorFormulario.value = ''

    try {

        await usuarioService.reactivar(usuario.id)

        exito.value = 'Usuario reactivado correctamente'

        mostrarModal.value = false

        usuarioSeleccionado.value = null

        await cargarUsuarios()

    } catch (e) {

        errorFormulario.value = e.response?.data?.mensaje
            || 'No se pudo reactivar el usuario'

    } finally {

        guardando.value = false

    }

}


// CICLO DE VIDA

onMounted(() => {

    cargarUsuarios()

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

.indicador-aspirantes {
    border-left-color: #3679a5;
}

.indicador-administradores {
    border-left-color: #174a6e;
}

.indicador-activos {
    border-left-color: #16a34a;
}

.indicador-inactivos {
    border-left-color: #64748b;
}

.campo-busqueda {
    flex: 1;
    min-width: 250px;
}

.datos-usuario {
    display: flex;
    flex-direction: column;
    gap: 6px;
    min-width: 180px;
    overflow-wrap: anywhere;
}

.mi-cuenta {
    color: #174a6e;
    font-size: 12px;
    font-weight: bold;
}

.rol {
    display: inline-block;
    padding: 6px 12px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: bold;
}

.administrador {
    background-color: #e0efff;
    color: #174a6e;
}

.aspirante {
    background-color: #f1f5f9;
    color: #475569;
}

.detalle-usuario {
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
    overflow-wrap: anywhere;
}

.dato:last-child {
    border-bottom: none;
}

.dato span {
    color: #667085;
}

.dato strong {
    color: #344054;
    max-width: 100%;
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

    .campo-busqueda {
        min-width: 0;
    }

    .dato {
        flex-direction: column;
    }

}

</style>