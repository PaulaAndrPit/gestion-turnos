import api from './api'


export const disponibilidadService = {

    async listar() {

        const respuesta = await api.get('/disponibilidades')

        return respuesta.data

    },


    async obtener(id) {

        const respuesta = await api.get(`/disponibilidades/${id}`)

        return respuesta.data

    },


    async crear(datos) {

        const respuesta = await api.post('/disponibilidades', datos)

        return respuesta.data

    },


    async modificar(id, datos) {

        const respuesta = await api.put(
            `/disponibilidades/${id}`,
            datos
        )

        return respuesta.data

    },


    async eliminar(id) {

        await api.delete(`/disponibilidades/${id}`)

    },


    async generar(datos) {

        const respuesta = await api.post(
            '/disponibilidades/generar',
            datos
        )

        return respuesta.data

    }

}