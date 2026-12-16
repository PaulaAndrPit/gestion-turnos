import api from './api'


export const turnoService = {

    async listar() {

        const respuesta = await api.get('/turnos')

        return respuesta.data

    },


    async obtener(id) {

        const respuesta = await api.get(`/turnos/${id}`)

        return respuesta.data

    },


    async crear(datos) {

        const respuesta = await api.post('/turnos', datos)

        return respuesta.data

    },


    async modificar(id, datos) {

        const respuesta = await api.put(`/turnos/${id}`, datos)

        return respuesta.data

    },


    async eliminar(id) {

        await api.delete(`/turnos/${id}`)

    }

}