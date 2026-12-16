import api from './api'


export const carreraService = {

    async listar() {

        const respuesta = await api.get('/carreras')

        return respuesta.data

    },


    async obtener(id) {

        const respuesta = await api.get(`/carreras/${id}`)

        return respuesta.data

    },


    async crear(datos) {

        const respuesta = await api.post('/carreras', datos)

        return respuesta.data

    },


    async modificar(id, datos) {

        const respuesta = await api.put(`/carreras/${id}`, datos)

        return respuesta.data

    },


    async eliminar(id) {

        await api.delete(`/carreras/${id}`)

    }

}