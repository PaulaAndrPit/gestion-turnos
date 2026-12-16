import api from './api'

export const usuarioService = {

    async listar() {
        const respuesta = await api.get('/usuarios')
        return respuesta.data
    },

    async obtener(id) {
        const respuesta = await api.get(`/usuarios/${id}`)
        return respuesta.data
    },

    async modificar(id, datos) {
        const respuesta = await api.put(`/usuarios/${id}`, datos)
        return respuesta.data
    },

    async eliminar(id) {
        await api.delete(`/usuarios/${id}`)
    },

    async reactivar(id) {
        const respuesta = await api.put(`/usuarios/${id}/reactivar`)
        return respuesta.data
    },

    async cambiarPassword(datos) {
        const respuesta = await api.put('/usuarios/password', datos)
        return respuesta.data
    }

}