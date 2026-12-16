import { createApp } from 'vue'

import { createPinia } from 'pinia'

import App from './App.vue'

import router from './router'

import { useAuthStore } from './stores/authStore'

import { authService } from './services/authService'

import './assets/css/institucional.css'


async function iniciarAplicacion() {

    const app = createApp(App)

    const pinia = createPinia()


    app.use(pinia)


    const auth = useAuthStore(pinia)

    auth.restaurarSesion()


    if (auth.estaAutenticado) {

        try {

            const usuario = await authService.obtenerPerfil()

            auth.actualizarUsuario(usuario)

        } catch (error) {

            auth.cerrarSesion()

        }

    }


    app.use(router)

    await router.isReady()

    app.mount('#app')

}


iniciarAplicacion()