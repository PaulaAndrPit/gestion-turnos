import axios from 'axios'

import { useAuthStore } from '../stores/authStore'


// Instancia principal de Axios

const api = axios.create({

    baseURL: import.meta.env.VITE_API_URL,

    timeout: 10000,

    headers: {
        'Content-Type': 'application/json'
    }

})


// Instancia para renovar tokens

export const apiRefresh = axios.create({

    baseURL: import.meta.env.VITE_API_URL,

    timeout: 10000,

    headers: {
        'Content-Type': 'application/json'
    }

})


// Variable para controlar la renovación

let renovacionEnCurso = null


// INTERCEPTOR DE PETICIONES

api.interceptors.request.use(

    (config) => {

        const auth = useAuthStore()

        if (auth.accessToken && !config.sinAuth) {

            config.headers.Authorization =
                `Bearer ${auth.accessToken}`

        }

        return config

    },

    (error) => {

        return Promise.reject(error)

    }

)


// INTERCEPTOR DE RESPUESTAS

api.interceptors.response.use(

    (respuesta) => {

        return respuesta

    },

    async (error) => {

        const auth = useAuthStore()

        const peticionOriginal = error.config


        // Comprobar si corresponde renovar el token

        if (
            error.response?.status !== 401 ||
            !peticionOriginal ||
            peticionOriginal.sinAuth
        ) {

            return Promise.reject(error)

        }


        // Evitar intentos infinitos de renovación

        if (
            peticionOriginal._retry ||
            !auth.refreshToken
        ) {

            auth.cerrarSesion()

            window.location.replace('/login')

            return Promise.reject(error)

        }


        peticionOriginal._retry = true


        try {

            const refreshTokenActual = auth.refreshToken


            // Renovar solamente si otra petición
            // todavía no actualizó el Access Token

            if (
                peticionOriginal.headers.Authorization ===
                `Bearer ${auth.accessToken}`
            ) {

                if (!renovacionEnCurso) {

                    renovacionEnCurso = apiRefresh.post(

                        '/auth/refresh',

                        {},

                        {
                            headers: {
                                Authorization:
                                    `Bearer ${refreshTokenActual}`
                            }
                        }

                    ).then((respuesta) => {

                        if (auth.refreshToken !== refreshTokenActual) {

                            throw new Error('La sesión ha cambiado')

                        }

                        auth.actualizarAccessToken(
                            respuesta.data.access_token
                        )

                    }).finally(() => {

                        renovacionEnCurso = null

                    })

                }

                await renovacionEnCurso

            }


            if (auth.refreshToken !== refreshTokenActual) {

                return Promise.reject(error)

            }


            // Repetir la petición original

            peticionOriginal.headers.Authorization =
                `Bearer ${auth.accessToken}`

            return api(peticionOriginal)

        } catch (errorRenovacion) {

            // Cerrar sesión si Flask rechaza la renovación

            const estado = errorRenovacion.response?.status

            if ([401, 403, 422].includes(estado)) {

                auth.cerrarSesion()

                window.location.replace('/login')

            }

            return Promise.reject(errorRenovacion)

        }

    }

)


export default api