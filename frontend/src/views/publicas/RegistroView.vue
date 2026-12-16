<template>
  <div class="fondo-autenticacion">
    <section class="contenedor tarjeta-autenticacion">

        <h1>Registro de aspirantes</h1>

        <p>
            Completá tus datos personales para crear una cuenta
            y solicitar un turno de inscripción.
        </p>


        <form
            v-if="!exito"
            @submit.prevent="registrar"
        >

            <label for="nombre">
                Nombre
            </label>

            <input
                id="nombre"
                type="text"
                v-model="formulario.nombre"
                maxlength="100"
                required
            >


            <label for="apellido">
                Apellido
            </label>

            <input
                id="apellido"
                type="text"
                v-model="formulario.apellido"
                maxlength="100"
                required
            >


            <label for="dni">
                DNI
            </label>

            <input
                id="dni"
                type="text"
                inputmode="numeric"
                v-model="formulario.dni"
                maxlength="15"
                placeholder="Sin puntos ni espacios"
                required
            >


            <label for="preinscripcion">
                Número de preinscripción
            </label>

            <input
                id="preinscripcion"
                type="text"
                v-model="formulario.numero_preinscripcion"
                maxlength="30"
                required
            >

            <small>
                Ingresá el número que figura en tu comprobante
                de preinscripción.
            </small>


            <label for="email">
                Correo electrónico
            </label>

            <input
                id="email"
                type="email"
                v-model="formulario.email"
                maxlength="120"
                autocomplete="email"
                required
            >


            <label for="telefono">
                Teléfono
            </label>

            <input
                id="telefono"
                type="tel"
                v-model="formulario.telefono"
                maxlength="30"
                required
            >


            <label for="password">
                Contraseña
            </label>

            <input
                id="password"
                type="password"
                v-model="formulario.password"
                autocomplete="new-password"
                minlength="8"
                required
            >

            <small>
                Debe contener al menos 8 caracteres.
            </small>


            <label for="confirmarPassword">
                Confirmar contraseña
            </label>

            <input
                id="confirmarPassword"
                type="password"
                v-model="confirmarPassword"
                autocomplete="new-password"
                required
            >


            <p v-if="error" class="error">

                {{ error }}

            </p>


            <button
                type="submit"
                :disabled="cargando"
            >

                {{ cargando ? 'Registrando...' : 'Registrarse' }}

            </button>

        </form>


        <div v-if="exito" class="exito">

            <h2>¡Registro exitoso!</h2>

            <p>{{ exito }}</p>

            <p>
                Ya podés iniciar sesión para solicitar tu turno.
            </p>

            <button @click="irAlLogin">
                Iniciar sesión
            </button>

        </div>


        <p v-if="!exito">

            ¿Ya tenés una cuenta?

            <RouterLink to="/login">
                Iniciá sesión
            </RouterLink>

        </p>

    </section>
  </div>
</template>

<script setup>

import { ref, reactive } from 'vue'

import { useRouter } from 'vue-router'

import { authService } from '../../services/authService'


const router = useRouter()


const formulario = reactive({

    nombre: '',

    apellido: '',

    dni: '',

    numero_preinscripcion: '',

    email: '',

    telefono: '',

    password: ''

})


const confirmarPassword = ref('')

const error = ref('')

const exito = ref('')

const cargando = ref(false)


function validarFormulario() {

    for (const campo of Object.values(formulario)) {

        if (!campo.trim()) {

            error.value = 'Debe completar todos los campos'

            return false

        }

    }

    if (!/^[0-9]+$/.test(formulario.dni)) {

        error.value = 'El DNI solo puede contener números'

        return false

    }

    if (formulario.password.length < 8) {

        error.value = 'La contraseña debe tener al menos 8 caracteres'

        return false

    }

    if (formulario.password !== confirmarPassword.value) {

        error.value = 'Las contraseñas no coinciden'

        return false

    }

    return true

}


async function registrar() {

    error.value = ''

    exito.value = ''

    if (!validarFormulario()) {

        return

    }

    cargando.value = true

    try {

        const respuesta = await authService.registrar(
            formulario
        )

        exito.value = respuesta.mensaje

    } catch (e) {

        error.value = e.response?.data?.mensaje
            || e.response?.data?.msg
            || 'No se pudo realizar el registro'

    } finally {

        cargando.value = false

    }

}


function irAlLogin() {

    router.push('/login')

}

</script>


<style scoped src="../../assets/css/autenticacion.css"></style>

<style scoped>

.contenedor {
    max-width: 500px;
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

label {
    font-weight: bold;
}

small {
    color: #666;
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

.exito {
    background-color: #dcfce7;
    color: #166534;
    padding: 20px;
    border-radius: 4px;
    text-align: center;
}

a {
    color: #174a6e;
}

</style>