<template>
    <!-- Menú lateral para dispositivos grandes -->
    <aside class="sidebar" :class="{ 'sidebar-collapsed': isCollapsed }">
        <!-- Logo y toggle -->
        <div class="sidebar-header">
            <div class="logo-container">
                <div class="logo-icon">💻</div>
                <h2 class="logo-text" v-if="!isCollapsed">Admin IT</h2>
                <h2 class="logo-text-collapsed" v-else>AI</h2>
            </div>
            <button class="toggle-btn" @click="toggleSidebar">
                {{ isCollapsed ? '→' : '←' }}
            </button>
        </div>

        <!-- Menú de navegación -->
        <nav class="sidebar-nav">
            <ul class="nav-list">
                <li v-for="item in filteredMenuItems" :key="item.id"
                    :class="['nav-item', { 'active': activeItem === item.id }]" @click="setActiveItem(item.id)">
                    <router-link :to="item.route" class="nav-link">
                        <span class="nav-icon">{{ getItemIcon(item.id) }}</span>
                        <span class="nav-text" v-if="!isCollapsed">{{ item.text }}</span>
                        <span v-else class="tooltip">{{ item.text }}</span>
                    </router-link>
                </li>
            </ul>
        </nav>

        <!-- PERFIL DE USUARIO + BOTÓN DE CERRAR SESIÓN -->
        <div class="user-section" v-if="!isCollapsed">
            <div class="profile-info">
                <div class="avatar">👤</div>
                <div class="user-details">
                    <h4>{{ nombreCompleto }}</h4>
                    <p>{{ rolUsuario }}</p>
                </div>
            </div>
            <button class="logout-btn" @click="logout">
                🔒 Cerrar Sesión
            </button>
        </div>

        <!-- Solo icono cuando el sidebar está colapsado -->
        <div class="user-section-collapsed" v-else>
            <div class="avatar-collapsed" :title="nombreCompleto">👤</div>
            <button class="logout-btn-collapsed" @click="logout" title="Cerrar Sesión">
                🔒
            </button>
        </div>
    </aside>

    <!-- Overlay para dispositivos móviles -->
    <div v-if="isMobileMenuOpen" class="mobile-overlay" @click="closeMobileMenu"></div>

    <!-- Menú móvil (más delgado) -->
    <aside class="mobile-sidebar" :class="{ 'mobile-open': isMobileMenuOpen }">
        <div class="mobile-header">
            <div class="mobile-logo">
                <div class="logo-icon">💻</div>
                <h2>Admin IT</h2>
            </div>
            <button class="close-menu" @click="closeMobileMenu">×</button>
        </div>

        <nav class="mobile-nav">
            <ul class="mobile-nav-list">
                <li v-for="item in filteredMenuItems" :key="item.id"
                    :class="['mobile-nav-item', { 'active': activeItem === item.id }]"
                    @click="setActiveItem(item.id); closeMobileMenu()">
                    <router-link :to="item.route" class="mobile-nav-link">
                        <span class="mobile-nav-icon">{{ getItemIcon(item.id) }}</span>
                        <span class="mobile-nav-text">{{ item.text }}</span>
                    </router-link>
                </li>
            </ul>
        </nav>

        <!-- Perfil móvil optimizado -->
        <div class="mobile-user-section">
            <div class="mobile-profile-info">
                <div class="mobile-avatar">👤</div>
                <div class="mobile-user-details">
                    <h4>{{ nombreCompleto }}</h4>
                    <p>{{ rolUsuario }}</p>
                </div>
            </div>
            <button class="mobile-logout-btn" @click="logout">
                🔒 Cerrar Sesión
            </button>
        </div>
    </aside>

    <!-- Botón para abrir menú móvil (más pequeño) -->
    <button class="mobile-menu-btn" @click="openMobileMenu">
        ☰
    </button>
</template>

<script>
export default {
    name: 'SidebarMenu',
    data() {
        return {
            isCollapsed: false,
            isMobileMenuOpen: false,
            activeItem: 'crear',
            menuItems: [
                { id: 'crear', text: 'CREAR', route: '/registrar' },
                { id: 'reportes', text: 'REPORTES', route: '/reportes' },
                { id: 'registrar', text: 'REGISTRAR', route: '/registro_tecnico' }
            ],
            nombreCompleto: '',
            rolUsuario: '',
            isMobile: false
        };
    },
    computed: {
        filteredMenuItems() {
            // Solo mostrar reportes y registrar si el rol es admin
            return this.menuItems.filter(item => {
                if ((item.id === 'reportes' || item.id === 'registrar') && this.rolUsuario !== 'admin') {
                    return false;
                }
                return true;
            });
        }
    },
    mounted() {
        this.checkScreenSize();
        window.addEventListener('resize', this.checkScreenSize);

        // Activar el menú según la ruta actual
        const currentPath = this.$route.path;
        const currentItem = this.menuItems.find(item => currentPath.includes(item.route));
        if (currentItem) {
            this.activeItem = currentItem.id;
        }

        // Cargar datos de usuario desde localStorage
        const auth = JSON.parse(localStorage.getItem('auth'));
        if (auth) {
            this.nombreCompleto = `${auth.nombre} ${auth.apellido}`;
            this.rolUsuario = auth.rol;
        }
    },
    beforeUnmount() {
        window.removeEventListener('resize', this.checkScreenSize);
    },
    methods: {
        getItemIcon(id) {
            const icons = {
                'crear': '📝',
                'reportes': '📊',
                'registrar': '📋'
            };
            return icons[id] || '🔗';
        },
        toggleSidebar() {
            this.isCollapsed = !this.isCollapsed;
            this.$emit('update:collapsed', this.isCollapsed);
        },
        openMobileMenu() {
            this.isMobileMenuOpen = true;
            document.body.style.overflow = 'hidden';
        },
        closeMobileMenu() {
            this.isMobileMenuOpen = false;
            document.body.style.overflow = 'auto';
        },
        setActiveItem(itemId) {
            this.activeItem = itemId;
        },
        checkScreenSize() {
            this.isMobile = window.innerWidth <= 768;
            if (!this.isMobile) {
                this.isMobileMenuOpen = false;
                document.body.style.overflow = 'auto';
            }
        },
        logout() {
            localStorage.removeItem('auth');
            this.$router.push('/login');
        }
    }
};
</script>


<style scoped>
/* Sidebar más delgado */
.sidebar {
    width: 220px;
    /* Reducido de 250px */
    min-height: 100vh;
    background: linear-gradient(180deg, #1e3c72 0%, #2a5298 100%);
    color: white;
    transition: all 0.3s ease;
    position: fixed;
    left: 0;
    top: 0;
    z-index: 1000;
    display: flex;
    flex-direction: column;
    box-shadow: 2px 0 10px rgba(0, 0, 0, 0.15);
}

.sidebar-collapsed {
    width: 60px;
    /* Reducido de 70px */
}

/* Header más compacto */
.sidebar-header {
    padding: 15px 12px;
    /* Reducido padding */
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    display: flex;
    justify-content: space-between;
    align-items: center;
    min-height: 60px;
    /* Altura fija más pequeña */
}

.logo-container {
    display: flex;
    align-items: center;
    gap: 10px;
}

.logo-icon {
    font-size: 1.5rem;
    /* Más pequeño */
    background: linear-gradient(135deg, #4cc9f0, #4361ee);
    width: 35px;
    /* Reducido */
    height: 35px;
    /* Reducido */
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.logo-text {
    font-size: 1.1rem;
    /* Más pequeño */
    font-weight: 700;
    margin: 0;
    background: linear-gradient(135deg, #fff, #a8dadc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.logo-text-collapsed {
    font-size: 1.2rem;
    /* Más pequeño */
    font-weight: 700;
    margin: 0;
    background: linear-gradient(135deg, #fff, #a8dadc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.toggle-btn {
    background: rgba(255, 255, 255, 0.1);
    border: none;
    color: white;
    width: 28px;
    /* Más pequeño */
    height: 28px;
    /* Más pequeño */
    border-radius: 50%;
    cursor: pointer;
    font-size: 1rem;
    /* Más pequeño */
    display: flex;
    align-items: center;
    justify-content: center;
    transition: all 0.3s;
    flex-shrink: 0;
}

.toggle-btn:hover {
    background: rgba(255, 255, 255, 0.2);
}

/* Navegación más compacta */
.sidebar-nav {
    flex: 1;
    padding: 15px 0;
    /* Reducido padding */
    overflow-y: auto;
}

.nav-list {
    list-style: none;
    padding: 0;
    margin: 0;
}

.nav-item {
    margin: 4px 8px;
    /* Menor margen */
    border-radius: 8px;
    overflow: hidden;
    transition: all 0.3s;
    position: relative;
}

.nav-item:hover {
    background: rgba(255, 255, 255, 0.1);
}

.nav-item.active {
    background: linear-gradient(135deg, #4361ee, #3a0ca3);
    box-shadow: 0 2px 8px rgba(67, 97, 238, 0.3);
}

.nav-link {
    display: flex;
    align-items: center;
    padding: 12px 15px;
    /* Padding reducido */
    color: white;
    text-decoration: none;
    gap: 12px;
    /* Espacio reducido */
    transition: all 0.3s;
    min-height: 44px;
    /* Altura mínima más pequeña */
}

.nav-icon {
    font-size: 1.2rem;
    /* Iconos más pequeños */
    min-width: 20px;
    /* Ancho reducido */
    text-align: center;
    flex-shrink: 0;
}

.nav-text {
    font-weight: 500;
    font-size: 0.9rem;
    /* Texto más pequeño */
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    flex: 1;
}

.tooltip {
    position: absolute;
    left: 100%;
    top: 50%;
    transform: translateY(-50%);
    background: rgba(0, 0, 0, 0.85);
    color: white;
    padding: 6px 10px;
    /* Padding reducido */
    border-radius: 5px;
    font-size: 0.8rem;
    /* Texto más pequeño */
    white-space: nowrap;
    opacity: 0;
    visibility: hidden;
    transition: all 0.3s;
    margin-left: 8px;
    z-index: 1000;
    pointer-events: none;
}

.sidebar-collapsed .nav-item:hover .tooltip {
    opacity: 1;
    visibility: visible;
}

/* Sección de usuario más compacta */
.user-section {
    padding: 15px 12px;
    /* Padding reducido */
    border-top: 1px solid rgba(255, 255, 255, 0.1);
    background: rgba(0, 0, 0, 0.1);
}

.profile-info {
    display: flex;
    align-items: center;
    gap: 10px;
    /* Espacio reducido */
    margin-bottom: 12px;
    /* Margen reducido */
}

.avatar {
    width: 40px;
    /* Más pequeño */
    height: 40px;
    /* Más pequeño */
    background: linear-gradient(135deg, #4cc9f0, #4361ee);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.3rem;
    /* Más pequeño */
    flex-shrink: 0;
}

.user-details h4 {
    margin: 0;
    font-size: 0.85rem;
    /* Más pequeño */
    font-weight: 600;
    line-height: 1.2;
}

.user-details p {
    margin: 2px 0 0;
    font-size: 0.75rem;
    /* Más pequeño */
    opacity: 0.8;
    line-height: 1.2;
}

.logout-btn {
    width: 100%;
    padding: 8px;
    /* Padding reducido */
    background: rgba(255, 255, 255, 0.1);
    border: 1px solid rgba(255, 255, 255, 0.2);
    border-radius: 6px;
    color: white;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    /* Espacio reducido */
    cursor: pointer;
    transition: all 0.3s;
    font-weight: 500;
    font-size: 0.85rem;
    /* Texto más pequeño */
    min-height: 36px;
    /* Altura mínima reducida */
}

.logout-btn:hover {
    background: rgba(255, 255, 255, 0.15);
}

/* Sección de usuario colapsada */
.user-section-collapsed {
    padding: 15px 0;
    /* Padding reducido */
    border-top: 1px solid rgba(255, 255, 255, 0.1);
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 12px;
    /* Espacio reducido */
}

.avatar-collapsed {
    width: 40px;
    /* Más pequeño */
    height: 40px;
    /* Más pequeño */
    background: linear-gradient(135deg, #4cc9f0, #4361ee);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.3rem;
    /* Más pequeño */
}

.logout-btn-collapsed {
    background: rgba(255, 255, 255, 0.1);
    border: 1px solid rgba(255, 255, 255, 0.2);
    border-radius: 6px;
    color: white;
    width: 40px;
    /* Ancho fijo */
    height: 40px;
    /* Altura fija */
    cursor: pointer;
    font-size: 1.2rem;
    /* Icono más pequeño */
    display: flex;
    align-items: center;
    justify-content: center;
    transition: all 0.3s;
}

.logout-btn-collapsed:hover {
    background: rgba(255, 255, 255, 0.15);
}

/* Menú móvil más delgado */
.mobile-sidebar {
    position: fixed;
    top: 0;
    left: -280px;
    width: 260px;
    /* Más delgado */
    height: 100vh;
    background: linear-gradient(180deg, #1e3c72 0%, #2a5298 100%);
    color: white;
    z-index: 1000;
    transition: left 0.3s ease;
    display: flex;
    flex-direction: column;
    box-shadow: 3px 0 15px rgba(0, 0, 0, 0.3);
}

.mobile-open {
    left: 0;
}

/* Header móvil compacto */
.mobile-header {
    padding: 15px;
    /* Padding reducido */
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    display: flex;
    justify-content: space-between;
    align-items: center;
    min-height: 60px;
    /* Altura reducida */
}

.mobile-logo {
    display: flex;
    align-items: center;
    gap: 10px;
}

.close-menu {
    background: none;
    border: none;
    color: white;
    font-size: 1.8rem;
    /* Más pequeño */
    cursor: pointer;
    line-height: 1;
    width: 30px;
    /* Ancho fijo */
    height: 30px;
    /* Altura fija */
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 50%;
}

.close-menu:hover {
    background: rgba(255, 255, 255, 0.1);
}

/* Navegación móvil compacta */
.mobile-nav {
    flex: 1;
    padding: 15px 0;
    /* Padding reducido */
    overflow-y: auto;
}

.mobile-nav-list {
    list-style: none;
    padding: 0;
    margin: 0;
}

.mobile-nav-item {
    margin: 4px 12px;
    /* Margen reducido */
    border-radius: 8px;
    overflow: hidden;
    transition: all 0.3s;
}

.mobile-nav-item.active {
    background: linear-gradient(135deg, #4361ee, #3a0ca3);
}

.mobile-nav-link {
    display: flex;
    align-items: center;
    padding: 12px 15px;
    /* Padding reducido */
    color: white;
    text-decoration: none;
    gap: 12px;
    /* Espacio reducido */
    min-height: 44px;
    /* Altura reducida */
}

.mobile-nav-icon {
    font-size: 1.2rem;
    /* Icono más pequeño */
    min-width: 20px;
    /* Ancho reducido */
    text-align: center;
    flex-shrink: 0;
}

.mobile-nav-text {
    font-weight: 500;
    font-size: 0.9rem;
    /* Texto más pequeño */
}

/* Perfil móvil compacto */
.mobile-user-section {
    padding: 15px;
    /* Padding reducido */
    border-top: 1px solid rgba(255, 255, 255, 0.1);
    background: rgba(0, 0, 0, 0.1);
}

.mobile-profile-info {
    display: flex;
    align-items: center;
    gap: 10px;
    /* Espacio reducido */
    margin-bottom: 12px;
    /* Margen reducido */
}

.mobile-avatar {
    width: 40px;
    /* Más pequeño */
    height: 40px;
    /* Más pequeño */
    background: linear-gradient(135deg, #4cc9f0, #4361ee);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.3rem;
    /* Más pequeño */
    flex-shrink: 0;
}

.mobile-user-details h4 {
    margin: 0;
    font-size: 0.85rem;
    /* Más pequeño */
    line-height: 1.2;
}

.mobile-user-details p {
    margin: 2px 0 0;
    font-size: 0.75rem;
    /* Más pequeño */
    opacity: 0.8;
    line-height: 1.2;
}

.mobile-logout-btn {
    width: 100%;
    padding: 8px;
    /* Padding reducido */
    background: rgba(255, 255, 255, 0.1);
    border: 1px solid rgba(255, 255, 255, 0.2);
    border-radius: 6px;
    color: white;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    /* Espacio reducido */
    cursor: pointer;
    transition: all 0.3s;
    font-weight: 500;
    font-size: 0.85rem;
    /* Texto más pequeño */
    min-height: 36px;
    /* Altura reducida */
}

.mobile-logout-btn:hover {
    background: rgba(255, 255, 255, 0.15);
}

/* Overlay móvil */
.mobile-overlay {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(0, 0, 0, 0.4);
    z-index: 999;
    backdrop-filter: blur(2px);
}

/* Botón móvil más pequeño */
.mobile-menu-btn {
    display: none;
    position: fixed;
    top: 12px;
    /* Más cerca del borde */
    left: 12px;
    /* Más cerca del borde */
    z-index: 998;
    background: linear-gradient(135deg, #4361ee, #3a0ca3);
    color: white;
    border: none;
    width: 40px;
    /* Más pequeño */
    height: 40px;
    /* Más pequeño */
    border-radius: 8px;
    font-size: 1.3rem;
    /* Más pequeño */
    cursor: pointer;
    box-shadow: 0 3px 8px rgba(0, 0, 0, 0.15);
    transition: all 0.3s;
}

.mobile-menu-btn:hover {
    transform: scale(1.05);
}

/* Responsividad optimizada para móviles */
@media (max-width: 768px) {
    .sidebar {
        display: none;
    }

    .mobile-menu-btn {
        display: block;
    }

    /* Ajustes para móviles muy pequeños */
    @media (max-width: 360px) {
        .mobile-sidebar {
            width: 240px;
            /* Aún más delgado para móviles pequeños */
        }

        .mobile-header {
            padding: 12px;
        }

        .mobile-nav-link {
            padding: 10px 12px;
            min-height: 40px;
        }

        .mobile-menu-btn {
            width: 36px;
            height: 36px;
            font-size: 1.2rem;
        }
    }
}

@media (min-width: 769px) {

    .mobile-sidebar,
    .mobile-overlay,
    .mobile-menu-btn {
        display: none;
    }
}
</style>