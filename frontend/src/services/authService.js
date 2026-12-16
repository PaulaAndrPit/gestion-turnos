import api, { apiRefresh } from './api'


export const authService = {

    async login(credenciales) {

        const respuesta = await api.post(

            '/auth/login',

            credenciales,

            {
                sinAuth: true
            }

        )

        return respuesta.data

    },


    async registrar(datos) {

        const respuesta = await api.post(

            '/auth/register',

            datos,

            {
                sinAuth: true
            }

        )

        return respuesta.data

    },


    async obtenerPerfil() {

        const respuesta = await api.get('/auth/me')

        return respuesta.data

    },


    async renovarToken(refreshToken) {

        const respuesta = await apiRefresh.post(

            '/auth/refresh',

            {},

            {
                headers: {
                    Authorization: `Bearer ${refreshToken}`
                }
            }

        )

        return respuesta.data

    }

}