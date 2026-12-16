<template>

    <section class="panel">

        <header class="encabezado">

            <div>

                <h1>Panel de administración</h1>

                <p class="subtitulo">
                    Sistema de Gestión de Turnos
                    - Departamento de Alumnos
                </p>

            </div>

            <button
                class="actualizar"
                @click="cargarDatos"
                :disabled="cargando"
            >

                {{ cargando ? 'Actualizando...' : 'Actualizar datos' }}

            </button>

        </header>


        <div class="bienvenida">

            <h2 v-if="auth.usuario">

                Bienvenido/a,
                {{ auth.usuario.nombre }}
                {{ auth.usuario.apellido }}

            </h2>

            <p>

                Desde este panel podrás administrar las carreras,
                disponibilidades horarias, turnos y usuarios
                del sistema.

            </p>

        </div>


        <p v-if="cargando" class="informacion">

            Cargando información del sistema...

        </p>


        <p v-if="error" class="error">

            {{ error }}

        </p>


        <div class="tarjetas">

            <TarjetaModulo

                titulo="Carreras"

                :cantidad="carrerasActivas"

                descripcion="Carreras activas"

                ruta="/admin/carreras"

            />


            <TarjetaModulo

                titulo="Usuarios"

                :cantidad="aspirantesActivos"

                descripcion="Aspirantes activos"

                ruta="/admin/usuarios"

            />


            <TarjetaModulo

                titulo="Disponibilidades"

                :cantidad="disponibilidadesLibres"

                descripcion="Horarios futuros libres"

                ruta="/admin/disponibilidades"

            />


            <TarjetaModulo

                titulo="Turnos"

                :cantidad="turnosPendientes"

                descripcion="Turnos pendientes"

                ruta="/admin/turnos"

            />

        </div>

    </section>

</template>


<script setup>

import { ref, onMounted } from 'vue'

import { useAuthStore } from '../../stores/authStore'

import TarjetaModulo from '../../components/TarjetaModulo.vue'

import { carreraService } from '../../services/carreraService'
import { disponibilidadService } from '../../services/disponibilidadService'
import { turnoService } from '../../services/turnoService'
import { usuarioService } from '../../services/usuarioService'


const auth = useAuthStore()


const carrerasActivas = ref(null)

const aspirantesActivos = ref(null)

const disponibilidadesLibres = ref(null)

const turnosPendientes = ref(null)


const cargando = ref(false)

const error = ref('')


// Obtener la fecha y hora actual de Argentina

function obtenerFechaHoraActual() {

    const formato = new Intl.DateTimeFormat('sv-SE', {

        timeZone: 'America/Argentina/Buenos_Aires',

        year: 'numeric',
        month: '2-digit',
        day: '2-digit',

        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit',

        hourCycle: 'h23'

    })

    return formato.format(new Date()).replace(' ', 'T')

}


// Cargar los datos del panel

async function cargarDatos() {

    error.value = ''

    cargando.value = true

    try {

        const [
            carreras,
            usuarios,
            disponibilidades,
            turnos
        ] = await Promise.all([

            carreraService.listar(),

            usuarioService.listar(),

            disponibilidadService.listar(),

            turnoService.listar()

        ])


        carrerasActivas.value = carreras.filter(

            carrera => carrera.activa

        ).length


        aspirantesActivos.value = usuarios.filter(

            usuario =>
                usuario.rol === 'aspirante'
                && usuario.activo

        ).length


        const ahora = obtenerFechaHoraActual()


        disponibilidadesLibres.value = disponibilidades.filter(

            disponibilidad =>
                disponibilidad.habilitada
                && !disponibilidad.ocupada
                && `${disponibilidad.fecha}T${disponibilidad.hora}:00` > ahora

        ).length


        turnosPendientes.value = turnos.filter(

            turno => turno.estado === 'pendiente'

        ).length

    } catch (e) {

        error.value = e.response?.data?.mensaje
            || e.response?.data?.msg
            || 'No se pudieron cargar los datos del panel'

    } finally {

        cargando.value = false

    }

}


onMounted(() => {

    cargarDatos()

})

</script>


<style scoped src="../../assets/css/admin-crud.css"></style>