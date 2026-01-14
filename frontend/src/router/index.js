import { createRouter, createWebHistory } from 'vue-router'

// Pages / Components
import HelloWorld from '../components/HelloWorld.vue'
import Login from '../pages/Login.vue'
import BaseAdmin from '../components/BaseAdmin.vue'
import Registro_Tecnico from '../pages/Registro_Tecnico.vue'
import Registrar from '../pages/Registrar.vue'
import Reportes from '../pages/Reportes.vue'

const routes = [
    {
        path: '/',
        name: 'Home',
        component: HelloWorld
    },
    {
        path: '/login',
        name: 'Login',
        component: Login
    },

    // 🔐 RUTAS ADMIN
    {
        path: '/registro_tecnico',
        name: 'Registro_Tecnico',
        component: Registro_Tecnico,
        meta: { requiresAuth: true, adminOnly: true }
    },
    {
        path: '/reportes',
        name: 'Reportes',
        component: Reportes,
        meta: { requiresAuth: true, adminOnly: true }
    },

    // 🔐 RUTAS SOLO LOGUEO
    {
        path: '/registrar',
        name: 'Registrar',
        component: Registrar,
        meta: { requiresAuth: true }
    },
    {
        path: '/admin',
        name: 'Admin',
        component: BaseAdmin,
        meta: { requiresAuth: true, adminOnly: true }
    }
]

const router = createRouter({
    history: createWebHistory(),
    routes
})

/* 🔐 GUARD GLOBAL */
router.beforeEach((to, from, next) => {
    const auth = JSON.parse(localStorage.getItem('auth'))

    // Ruta pública
    if (!to.meta.requiresAuth) return next()

    // No logueado
    if (!auth || !auth.token) return next({ name: 'Login' })

    // Rutas exclusivas de admin
    if (to.meta.adminOnly && auth.rol !== 'admin') {
        return next({ name: 'Login' })
    }

    next()
})

export default router
