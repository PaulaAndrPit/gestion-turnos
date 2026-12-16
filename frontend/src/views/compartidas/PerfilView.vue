<template>

    <section class="pagina-perfil">

        <!-- ENCABEZADO -->

        <header class="encabezado-perfil">

            <RouterLink
                :to="rutaPanel"
                class="enlace-volver"
            >
                ← Volver a mi panel
            </RouterLink>

            <h1>Mi perfil</h1>

            <p>
                Administrá tus datos personales
                y la seguridad de tu cuenta.
            </p>

        </header>


        <!-- CARGANDO -->

        <section v-if="cargando" class="tarjeta-perfil">

            <p>Consultando tus datos personales...</p>

        </section>


        <!-- ERROR DE CARGA -->

        <section
            v-else-if="errorCarga"
            class="tarjeta-perfil"
        >

            <p class="mensaje error" role="alert">
                {{ errorCarga }}
            </p>

            <button
                class="btn primario"
                @click="cargarPerfil"
            >
                Volver a intentar
            </button>

        </section>


        <template v-else-if="usuario">

            <!-- PRESENTACIÓN DEL USUARIO -->

            <section class="tarjeta-perfil resumen-usuario">

                <div class="avatar" aria-hidden="true">
                    {{ iniciales }}
                </div>

                <div class="identidad">

                    <h2>
                        {{ usuario.nombre }}
                        {{ usuario.apellido }}
                    </h2>

                    <p>{{ usuario.email }}</p>

                    <span class="etiqueta-rol">
                        {{ nombreRol }}
                    </span>

                </div>

                <span
                    class="estado-cuenta"
                    :class="{ inactiva: !usuario.activo }"
                >
                    ● {{ usuario.activo
                        ? 'Cuenta activa'
                        : 'Cuenta inactiva' }}
                </span>

            </section>


            <!-- DATOS PERSONALES -->

            <section class="tarjeta-perfil">

                <header class="encabezado-tarjeta">

                    <div>

                        <h2>Datos personales</h2>

                        <p>
                            Mantené actualizada tu información.
                        </p>

                    </div>

                    <button
                        v-if="!editando"
                        class="btn primario"
                        @click="editarPerfil"
                    >
                        Editar mis datos
                    </button>

                </header>


                <!-- MENSAJES -->

                <p
                    v-if="exitoPerfil"
                    class="mensaje exito"
                    role="status"
                >
                    {{ exitoPerfil }}
                </p>

                <p
                    v-if="errorPerfil"
                    class="mensaje error"
                    role="alert"
                >
                    {{ errorPerfil }}
                </p>


                <!-- FORMULARIO PERSONAL -->

                <form @submit.prevent="guardarPerfil">

                    <div class="grilla-datos">

                        <div class="campo">

                            <label for="nombre">
                                Nombre
                            </label>

                            <input
                                id="nombre"
                                v-model="formulario.nombre"
                                type="text"
                                maxlength="100"
                                autocomplete="given-name"
                                :readonly="!editando"
                                :disabled="guardandoPerfil"
                                required
                            >

                        </div>


                        <div class="campo">

                            <label for="apellido">
                                Apellido
                            </label>

                            <input
                                id="apellido"
                                v-model="formulario.apellido"
                                type="text"
                                maxlength="100"
                                autocomplete="family-name"
                                :readonly="!editando"
                                :disabled="guardandoPerfil"
                                required
                            >

                        </div>


                        <div class="campo">

                            <label for="dni">
                                DNI
                            </label>

                            <input
                                id="dni"
                                v-model="formulario.dni"
                                type="text"
                                inputmode="numeric"
                                maxlength="15"
                                :readonly="!editando"
                                :disabled="guardandoPerfil"
                                required
                            >

                        </div>


                        <div
                            v-if="esAspirante"
                            class="campo"
                        >

                            <label for="preinscripcion">
                                Número de preinscripción
                            </label>

                            <input
                                id="preinscripcion"
                                v-model="formulario.numero_preinscripcion"
                                type="text"
                                maxlength="30"
                                :readonly="!editando"
                                :disabled="guardandoPerfil"
                                required
                            >

                        </div>


                        <div class="campo">

                            <label for="email">
                                Correo electrónico
                            </label>

                            <input
                                id="email"
                                v-model="formulario.email"
                                type="email"
                                maxlength="120"
                                autocomplete="email"
                                :readonly="!editando"
                                :disabled="guardandoPerfil"
                                required
                            >

                        </div>


                        <div class="campo">

                            <label for="telefono">
                                Teléfono
                            </label>

                            <input
                                id="telefono"
                                v-model="formulario.telefono"
                                type="tel"
                                maxlength="30"
                                autocomplete="tel"
                                :readonly="!editando"
                                :disabled="guardandoPerfil"
                                :required="esAspirante"
                                placeholder="Sin teléfono registrado"
                            >

                        </div>

                    </div>


                    <!-- ACCIONES DE EDICIÓN -->

                    <footer
                        v-if="editando"
                        class="acciones-perfil"
                    >

                        <button
                            type="button"
                            class="btn secundario"
                            :disabled="guardandoPerfil"
                            @click="cancelarEdicion"
                        >
                            Descartar cambios
                        </button>

                        <button
                            type="submit"
                            class="btn primario"
                            :disabled="
                                guardandoPerfil || !hayCambios
                            "
                        >
                            {{ guardandoPerfil
                                ? 'Guardando...'
                                : 'Guardar cambios' }}
                        </button>

                    </footer>

                </form>

            </section>


            <!-- SEGURIDAD DE LA CUENTA -->

            <section class="tarjeta-perfil">

                <header class="encabezado-tarjeta">

                    <div>

                        <h2>Seguridad de la cuenta</h2>

                        <p>
                            Cambiá tu contraseña para mantener
                            protegida tu cuenta.
                        </p>

                    </div>

                </header>


                <p
                    v-if="exitoPassword"
                    class="mensaje exito"
                    role="status"
                >
                    {{ exitoPassword }}
                </p>

                <p
                    v-if="errorPassword"
                    class="mensaje error"
                    role="alert"
                >
                    {{ errorPassword }}
                </p>


                <!-- FORMULARIO DE CONTRASEÑA -->

                <form @submit.prevent="cambiarPassword">

                    <div class="formulario-password">

                        <div class="campo">

                            <label for="password-actual">
                                Contraseña actual
                            </label>

                            <input
                                id="password-actual"
                                v-model="formularioPassword.password_actual"
                                :type="mostrarPasswords
                                    ? 'text'
                                    : 'password'"
                                autocomplete="current-password"
                                :disabled="guardandoPassword"
                                required
                            >

                        </div>


                        <div class="campo">

                            <label for="password-nueva">
                                Nueva contraseña
                            </label>

                            <input
                                id="password-nueva"
                                v-model="formularioPassword.password_nueva"
                                :type="mostrarPasswords
                                    ? 'text'
                                    : 'password'"
                                autocomplete="new-password"
                                minlength="8"
                                :disabled="guardandoPassword"
                                required
                            >

                            <small>
                                Debe contener al menos 8 caracteres.
                            </small>

                        </div>


                        <div class="campo">

                            <label for="confirmar-password">
                                Confirmar nueva contraseña
                            </label>

                            <input
                                id="confirmar-password"
                                v-model="formularioPassword.confirmar_password"
                                :type="mostrarPasswords
                                    ? 'text'
                                    : 'password'"
                                autocomplete="new-password"
                                minlength="8"
                                :disabled="guardandoPassword"
                                required
                            >

                        </div>


                        <label class="mostrar-password">

                            <input
                                v-model="mostrarPasswords"
                                type="checkbox"
                                :disabled="guardandoPassword"
                            >

                            Mostrar contraseñas

                        </label>

                    </div>


                    <div class="aviso-seguridad">

                        <strong>Recomendaciones de seguridad</strong>

                        <p>
                            Utilizá una contraseña larga y única,
                            evitá datos personales y no reutilices
                            contraseñas de otras cuentas.
                        </p>

                    </div>


                    <footer class="acciones-perfil">

                        <button
                            type="button"
                            class="btn secundario"
                            :disabled="guardandoPassword"
                            @click="limpiarPasswords"
                        >
                            Limpiar campos
                        </button>

                        <button
                            type="submit"
                            class="btn primario"
                            :disabled="guardandoPassword"
                        >
                            {{ guardandoPassword
                                ? 'Cambiando contraseña...'
                                : 'Cambiar contraseña' }}
                        </button>

                    </footer>

                </form>

            </section>

        </template>

    </section>

</template>

<script setup>

import { ref, reactive, computed, onMounted } from 'vue'

import { useAuthStore } from '../../stores/authStore'
import { authService } from '../../services/authService'
import { usuarioService } from '../../services/usuarioService'

const auth = useAuthStore()


// DATOS DEL USUARIO

const usuario = ref(null)

const formulario = reactive({
    nombre: '',
    apellido: '',
    dni: '',
    numero_preinscripcion: '',
    email: '',
    telefono: ''
})


// ESTADOS DEL PERFIL

const cargando = ref(true)
const editando = ref(false)
const guardandoPerfil = ref(false)

const errorCarga = ref('')
const errorPerfil = ref('')
const exitoPerfil = ref('')


// FORMULARIO DE CONTRASEÑA

const formularioPassword = reactive({
    password_actual: '',
    password_nueva: '',
    confirmar_password: ''
})

const mostrarPasswords = ref(false)
const guardandoPassword = ref(false)

const errorPassword = ref('')
const exitoPassword = ref('')


// ROL DEL USUARIO

const esAspirante = computed(() => {
    return usuario.value?.rol === 'aspirante'
})

const nombreRol = computed(() => {
    return esAspirante.value
        ? 'Aspirante'
        : 'Administrador'
})


// RUTA PARA VOLVER AL PANEL

const rutaPanel = computed(() => {
    return auth.esAdministrador
        ? '/admin'
        : '/aspirante'
})


// INICIALES DEL USUARIO

const iniciales = computed(() => {

    const nombre = usuario.value?.nombre || ''
    const apellido = usuario.value?.apellido || ''

    return (
        nombre.charAt(0) + apellido.charAt(0)
    ).toUpperCase()

})


// COPIAR DATOS AL FORMULARIO

function completarFormulario(datos) {

    formulario.nombre = datos.nombre || ''
    formulario.apellido = datos.apellido || ''
    formulario.dni = datos.dni || ''

    formulario.numero_preinscripcion =
        datos.numero_preinscripcion || ''

    formulario.email = datos.email || ''
    formulario.telefono = datos.telefono || ''

}


// CARGAR PERFIL

async function cargarPerfil() {

    cargando.value = true
    errorCarga.value = ''

    try {

        usuario.value = await authService.obtenerPerfil()

        completarFormulario(usuario.value)

        auth.actualizarUsuario(usuario.value)

    } catch (e) {

        errorCarga.value = e.response?.data?.mensaje
            || 'No se pudo consultar tu perfil'

    } finally {

        cargando.value = false

    }

}


// HABILITAR EDICIÓN

function editarPerfil() {

    completarFormulario(usuario.value)

    errorPerfil.value = ''
    exitoPerfil.value = ''

    editando.value = true

}


// DESCARTAR MODIFICACIONES

function cancelarEdicion() {

    if (guardandoPerfil.value) return

    completarFormulario(usuario.value)

    editando.value = false
    errorPerfil.value = ''

}


// CONSTRUIR DATOS DEL PERFIL

function obtenerDatosFormulario() {

    const datos = {
        nombre: formulario.nombre.trim(),
        apellido: formulario.apellido.trim(),
        dni: formulario.dni.trim(),
        email: formulario.email.trim().toLowerCase()
    }

    if (esAspirante.value) {

        datos.numero_preinscripcion =
            formulario.numero_preinscripcion.trim()

        datos.telefono = formulario.telefono.trim()

    } else if (
        formulario.telefono.trim() ||
        usuario.value?.telefono
    ) {

        datos.telefono = formulario.telefono.trim()

    }

    return datos

}


// DETECTAR MODIFICACIONES

const hayCambios = computed(() => {

    if (!usuario.value) return false

    const datos = obtenerDatosFormulario()

    return Object.keys(datos).some(campo => {

        return datos[campo] !==
            (usuario.value[campo] ?? '')

    })

})


// VALIDAR DATOS PERSONALES

function validarPerfil() {

    const datos = obtenerDatosFormulario()

    if (
        !datos.nombre ||
        !datos.apellido ||
        !datos.dni ||
        !datos.email
    ) {

        errorPerfil.value =
            'Completá todos los campos obligatorios'

        return false

    }

    if (!/^[0-9]+$/.test(datos.dni)) {

        errorPerfil.value =
            'El DNI debe contener únicamente números'

        return false

    }

    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(datos.email)) {

        errorPerfil.value =
            'Ingresá un correo electrónico válido'

        return false

    }

    if (
        datos.nombre.length > 100 ||
        datos.apellido.length > 100 ||
        datos.dni.length > 15 ||
        datos.email.length > 120 ||
        (datos.telefono?.length || 0) > 30 ||
        (datos.numero_preinscripcion?.length || 0) > 30
    ) {

        errorPerfil.value =
            'Uno de los campos supera la longitud permitida'

        return false

    }

    if (esAspirante.value) {

        if (
            !datos.numero_preinscripcion ||
            !datos.telefono
        ) {

            errorPerfil.value =
                'El teléfono y el número de preinscripción son obligatorios'

            return false

        }

    }

    return true

}


// GUARDAR PERFIL

async function guardarPerfil() {

    if (
        guardandoPerfil.value ||
        !editando.value ||
        !hayCambios.value
    ) return

    errorPerfil.value = ''
    exitoPerfil.value = ''

    if (!validarPerfil()) return

    guardandoPerfil.value = true

    try {

        const datos = obtenerDatosFormulario()

        const datosModificados = {}

        for (const campo of Object.keys(datos)) {

            if (
                datos[campo] !==
                (usuario.value[campo] ?? '')
            ) {

                datosModificados[campo] = datos[campo]

            }

        }

        const usuarioActualizado =
            await usuarioService.modificar(
                usuario.value.id,
                datosModificados
            )

        usuario.value = usuarioActualizado

        auth.actualizarUsuario(usuarioActualizado)

        completarFormulario(usuarioActualizado)

        editando.value = false

        exitoPerfil.value =
            'Tus datos personales fueron actualizados correctamente'

    } catch (e) {

        errorPerfil.value = e.response?.data?.mensaje
            || e.response?.data?.msg
            || 'No se pudo confirmar la actualización del perfil'

    } finally {

        guardandoPerfil.value = false

    }

}


// VALIDAR CONTRASEÑAS

function validarPassword() {

    if (
        !formularioPassword.password_actual ||
        !formularioPassword.password_nueva ||
        !formularioPassword.confirmar_password
    ) {

        errorPassword.value =
            'Completá todos los campos de contraseña'

        return false

    }

    if (formularioPassword.password_nueva.length < 8) {

        errorPassword.value =
            'La nueva contraseña debe tener al menos 8 caracteres'

        return false

    }

    if (
        formularioPassword.password_nueva !==
        formularioPassword.confirmar_password
    ) {

        errorPassword.value =
            'Las nuevas contraseñas no coinciden'

        return false

    }

    if (
        formularioPassword.password_actual ===
        formularioPassword.password_nueva
    ) {

        errorPassword.value =
            'La nueva contraseña debe ser diferente de la actual'

        return false

    }

    return true

}


// LIMPIAR CONTRASEÑAS

function limpiarPasswords() {

    formularioPassword.password_actual = ''
    formularioPassword.password_nueva = ''
    formularioPassword.confirmar_password = ''

    mostrarPasswords.value = false

}


// CAMBIAR CONTRASEÑA

async function cambiarPassword() {

    if (guardandoPassword.value) return

    errorPassword.value = ''
    exitoPassword.value = ''

    if (!validarPassword()) return

    guardandoPassword.value = true

    try {

        const datos = {

            password_actual:
                formularioPassword.password_actual,

            password_nueva:
                formularioPassword.password_nueva

        }

        await usuarioService.cambiarPassword(datos)

        limpiarPasswords()

        exitoPassword.value =
            'Tu contraseña fue modificada correctamente'

    } catch (e) {

        errorPassword.value = e.response?.data?.mensaje
            || e.response?.data?.msg
            || 'No se pudo confirmar el cambio de contraseña'

    } finally {

        guardandoPassword.value = false

    }

}


// CICLO DE VIDA

onMounted(() => {
    cargarPerfil()
})

</script>

<style scoped src="@/assets/css/perfil.css"></style>