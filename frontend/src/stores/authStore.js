import { defineStore } from 'pinia'
import { ref, computed } from 'vue'


export const useAuthStore = defineStore('auth', () => {

    // STATE

    const usuario = ref(null)

    const accessToken = ref(null)

    const refreshToken = ref(null)


    // GETTERS

    const estaAutenticado = computed(() => {

        return !!accessToken.value && !!usuario.value

    })


    const esAdministrador = computed(() => {

        return usuario.value?.rol === 'administrador'

    })


    const esAspirante = computed(() => {

        return usuario.value?.rol === 'aspirante'

    })


    // ACTIONS

    function guardarSesion() {

        const sesion = {

            usuario: usuario.value,

            accessToken: accessToken.value,

            refreshToken: refreshToken.value

        }

        sessionStorage.setItem(
            'sesion',
            JSON.stringify(sesion)
        )

    }


    function establecerSesion(datos) {

        usuario.value = datos.usuario

        accessToken.value = datos.access_token

        refreshToken.value = datos.refresh_token

        guardarSesion()

    }


    function restaurarSesion() {

        const sesionGuardada = sessionStorage.getItem('sesion')

        if (!sesionGuardada) {

            return

        }

        try {

            const sesion = JSON.parse(sesionGuardada)

            if (
                !sesion.usuario ||
                !sesion.accessToken ||
                !sesion.refreshToken
            ) {

                cerrarSesion()

                return

            }

            usuario.value = sesion.usuario

            accessToken.value = sesion.accessToken

            refreshToken.value = sesion.refreshToken

        } catch (error) {

            cerrarSesion()

        }

    }


    function actualizarAccessToken(token) {

        accessToken.value = token

        guardarSesion()

    }


    function actualizarUsuario(datos) {

        usuario.value = datos

        guardarSesion()

    }


    function cerrarSesion() {

        usuario.value = null

        accessToken.value = null

        refreshToken.value = null

        sessionStorage.removeItem('sesion')

    }


    return {

        usuario,
        accessToken,
        refreshToken,

        estaAutenticado,
        esAdministrador,
        esAspirante,

        establecerSesion,
        restaurarSesion,
        actualizarAccessToken,
        actualizarUsuario,
        cerrarSesion

    }

})