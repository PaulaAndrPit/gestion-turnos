<template>
  <div class="fondo-autenticacion">
    <section class="contenedor tarjeta-autenticacion">

        <h1>Iniciar sesión</h1>

        <form @submit.prevent="iniciarSesion">

            <label for="email">
                Correo electrónico
            </label>

            <input
                id="email"
                type="email"
                v-model="email"
                autocomplete="username"
                required
            >

            <label for="password">
                Contraseña
            </label>

            <input
                id="password"
                type="password"
                v-model="password"
                autocomplete="current-password"
                required
            >

            <p v-if="error" class="error">
                {{ error }}
            </p>

            <button
                type="submit"
                :disabled="cargando"
            >

                {{ cargando ? 'Ingresando...' : 'Ingresar' }}

            </button>

        </form>

        <p>

            ¿Todavía no tenés una cuenta?

            <RouterLink to="/registro">
                Registrate
            </RouterLink>

        </p>

    </section>
  </div>
</template>


<script setup>

import { ref } from 'vue'

import { useRouter } from 'vue-router'

import { useAuthStore } from '../../stores/authStore'

import { authService } from '../../services/authService'


const router = useRouter()

const auth = useAuthStore()


const email = ref('')

const password = ref('')

const error = ref('')

const cargando = ref(false)


async function iniciarSesion() {

    error.value = ''

    if (!email.value.trim() || !password.value) {

        error.value = 'Debe completar todos los campos'

        return

    }

    cargando.value = true

    try {

        const credenciales = {

            email: email.value.trim(),

            password: password.value

        }

        const respuesta = await authService.login(
            credenciales
        )

        auth.establecerSesion(respuesta)

        if (auth.esAdministrador) {

            router.push('/admin')

        } else if (auth.esAspirante) {

            router.push('/aspirante')

        } else {

            auth.cerrarSesion()

            error.value = 'El usuario tiene un rol no válido'

        }

    } catch (e) {

        error.value = e.response?.data?.mensaje
            || e.response?.data?.msg
            || 'No se pudo iniciar sesión'

    } finally {

        cargando.value = false

    }

}

</script>

<style scoped src="../../assets/css/autenticacion.css"></style>

<style scoped>

.contenedor {
    max-width: 420px;
    margin: 40px auto;
    padding: 30px;
    border: 1px solid #ddd;
    border-radius: 8px;
    background-color: white;
}

h1 {
    color: #174a6e;
    text-align: center;
}

form {
    display: flex;
    flex-direction: column;
    gap: 12px;
}

input {
    padding: 10px;
    border: 1px solid #bbb;
    border-radius: 4px;
    font-size: 16px;
}

button {
    background-color: #174a6e;
    color: white;
    padding: 12px;
    border: none;
    border-radius: 4px;
    cursor: pointer;
}

button:disabled {
    opacity: 0.6;
    cursor: not-allowed;
}

.error {
    color: #b91c1c;
    background-color: #fee2e2;
    padding: 10px;
    border-radius: 4px;
}

a {
    color: #174a6e;
}

</style>

