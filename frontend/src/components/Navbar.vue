<template>

    <header class="navbar">

        <!-- IDENTIDAD DEL SISTEMA -->

        <RouterLink to="/" class="marca">

            <span class="marca-principal">
                CURZAS
            </span>

            <span class="marca-secundaria">
                Gestión de Turnos
            </span>

        </RouterLink>


        <!-- NAVEGACIÓN -->

        <nav class="navegacion" aria-label="Navegación principal">

            <RouterLink to="/">
                Inicio
            </RouterLink>

            <template v-if="!auth.estaAutenticado">

                <RouterLink to="/login">
                    Iniciar sesión
                </RouterLink>

                <RouterLink to="/registro">
                    Registrarse
                </RouterLink>

            </template>

            <template v-else>

                <RouterLink
                    v-if="auth.esAdministrador"
                    to="/admin"
                >
                    Administración
                </RouterLink>

                <RouterLink
                    v-if="auth.esAspirante"
                    to="/aspirante"
                >
                    Mi panel
                </RouterLink>

                <RouterLink to="/perfil">
                    Mi perfil
                </RouterLink>

                <span class="saludo">
                    Hola, {{ auth.usuario?.nombre }}
                </span>

                <button
                    type="button"
                    class="boton-salir"
                    @click="salir"
                >
                    Cerrar sesión
                </button>

            </template>

        </nav>


        <!-- LOGO DE LA UNIVERSIDAD -->

        <div class="identidad-universidad">

            <img
                :src="logoUniversidad"
                alt="Universidad Nacional del Comahue"
                class="logo-universidad"
            >

        </div>

    </header>

</template>


<script setup>

import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/authStore'

import logoUniversidad from '../assets/images/LogoUNIAzul.png'

const auth = useAuthStore()
const router = useRouter()

function salir() {

    auth.cerrarSesion()

    router.push('/')

}

</script>



<style scoped>

.navbar {
    display: flex;
    align-items: center;
    gap: 30px;
    padding: 12px 35px;
    min-height: 90px;
    background-color: var(--azul-institucional);
    color: white;
    border-bottom: 3px solid var(--azul-intermedio);
}

.marca {
    display: flex;
    flex-direction: column;
    gap: 5px;
    color: white;
    text-decoration: none;
    flex-shrink: 0;
}

.marca-principal {
    font-size: 26px;
    font-weight: bold;
    letter-spacing: 2px;
}

.marca-secundaria {
    font-size: 13px;
    letter-spacing: 0.5px;
    color: #dbeafe;
}

.navegacion {
    display: flex;
    align-items: center;
    justify-content: flex-end;
    flex-wrap: wrap;
    gap: 22px;
    flex: 1;
}

.navegacion a {
    color: white;
    text-decoration: none;
    font-size: 14px;
    padding: 10px 0;
    border-bottom: 2px solid transparent;
}

.navegacion a:hover,
.navegacion .router-link-active {
    border-bottom-color: #bfdbfe;
}

.saludo {
    color: #dbeafe;
    font-size: 14px;
}

.boton-salir {
    padding: 10px 15px;
    border: 1px solid rgba(255, 255, 255, 0.6);
    border-radius: 5px;
    background-color: transparent;
    color: white;
    cursor: pointer;
}

.boton-salir:hover {
    background-color: rgba(255, 255, 255, 0.15);
}

.identidad-universidad {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    padding-left: 22px;
    border-left: 1px solid rgba(255, 255, 255, 0.25);
}

.logo-universidad {
    display: block;
    height: 70px;
    width: auto;
    object-fit: contain;
    border-radius: 3px;
}

@media (max-width: 900px) {

    .navbar {
        flex-wrap: wrap;
        gap: 15px;
        padding: 15px 20px;
    }

    .identidad-universidad {
        margin-left: auto;
    }

    .navegacion {
        order: 3;
        flex-basis: 100%;
        justify-content: center;
        border-top: 1px solid rgba(255, 255, 255, 0.2);
        padding-top: 10px;
        gap: 15px;
    }

    .logo-universidad {
        height: 60px;
    }

}

</style>