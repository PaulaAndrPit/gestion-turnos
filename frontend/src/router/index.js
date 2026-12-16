import { createRouter, createWebHistory } from 'vue-router'

import { useAuthStore } from '../stores/authStore'


// VISTAS PÚBLICAS

import InicioView from '../views/publicas/InicioView.vue'
import LoginView from '../views/publicas/LoginView.vue'
import RegistroView from '../views/publicas/RegistroView.vue'


// LAYOUT ADMINISTRATIVO

import AdminLayout from '../layouts/AdminLayout.vue'


// VISTAS ADMINISTRATIVAS

import AdminView from '../views/admin/AdminView.vue'
import CarrerasView from '../views/admin/CarrerasView.vue'
import DisponibilidadesView from '../views/admin/DisponibilidadesView.vue'
import TurnosView from '../views/admin/TurnosView.vue'
import UsuariosView from '../views/admin/UsuariosView.vue'


// VISTAS DEL ASPIRANTE

import AspiranteView from '../views/aspirante/AspiranteView.vue'


// VISTAS COMPARTIDAS

import PerfilView from '../views/compartidas/PerfilView.vue'


import ReservarTurnoView from '../views/aspirante/ReservarTurnoView.vue'

import MisTurnosView from '../views/aspirante/MisTurnosView.vue'

import EditarTurnoView from '../views/aspirante/EditarTurnoView.vue'




const router = createRouter({

    history: createWebHistory(import.meta.env.BASE_URL),

    routes: [

        {
            path: '/',
            name: 'inicio',
            component: InicioView
        },

        {
            path: '/login',
            name: 'login',
            component: LoginView,
            meta: {
                soloVisitantes: true
            }
        },

        {
            path: '/registro',
            name: 'registro',
            component: RegistroView,
            meta: {
                soloVisitantes: true
            }
        },


        // RUTAS ADMINISTRATIVAS

        {
            path: '/admin',

            component: AdminLayout,

            meta: {
                requiereAuth: true,
                roles: ['administrador']
            },

            children: [

                {
                    path: '',
                    name: 'admin',
                    component: AdminView
                },

                {
                    path: 'carreras',
                    name: 'admin-carreras',
                    component: CarrerasView
                },

                {
                    path: 'disponibilidades',
                    name: 'admin-disponibilidades',
                    component: DisponibilidadesView
                },

                {
                    path: 'turnos',
                    name: 'admin-turnos',
                    component: TurnosView
                },

                {
                    path: 'usuarios',
                    name: 'admin-usuarios',
                    component: UsuariosView
                }

            ]

        },


        // RUTAS DEL ASPIRANTE

        {
            path: '/aspirante',
            name: 'aspirante',
            component: AspiranteView,
            meta: {
                requiereAuth: true,
                roles: ['aspirante']
            }
        },


        // RUTAS COMPARTIDAS

        {
            path: '/perfil',
            name: 'perfil',
            component: PerfilView,
            meta: {
                requiereAuth: true,
                roles: ['administrador', 'aspirante']
            }
        },

        {
            path: '/aspirante/reservar',
            name: 'reservar-turno',
            component: ReservarTurnoView,
            meta: {
                requiereAuth: true,
                roles: ['aspirante']
            }
},

{
            path: '/aspirante/turnos',
            name: 'mis-turnos',
            component: MisTurnosView,
            meta: {
                requiereAuth: true,
                roles: ['aspirante']
            }
},

{
            path: '/aspirante/turnos/:id/editar',
            name: 'editar-turno',
            component: EditarTurnoView,
            meta: {
                requiereAuth: true,
                roles: ['aspirante']
            }
},

    
        // RUTAS DESCONOCIDAS

        {
            path: '/:pathMatch(.*)*',
            redirect: '/'
}

    ]

})


// NAVIGATION GUARD GLOBAL

router.beforeEach((to, from) => {

    const auth = useAuthStore()


    function obtenerPanel() {

        if (auth.esAdministrador) {

            return { name: 'admin' }

        }

        if (auth.esAspirante) {

            return { name: 'aspirante' }

        }

        return { name: 'inicio' }

    }


    if (to.meta.requiereAuth && !auth.estaAutenticado) {

        return { name: 'login' }

    }


    if (
        to.meta.roles &&
        !to.meta.roles.includes(auth.usuario?.rol)
    ) {

        return obtenerPanel()

    }


    if (to.meta.soloVisitantes && auth.estaAutenticado) {

        return obtenerPanel()

    }


    return true

})


export default router