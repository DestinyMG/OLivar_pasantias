<template>
    <div class="admin-layout">
        <!-- Sidebar Menu -->
        <SidebarMenu @update:collapsed="isSidebarCollapsed = $event" />

        <!-- Contenido principal -->
        <main class="main-content" :class="{ 'collapsed': isSidebarCollapsed }">
            <!-- Header -->
            <header class="content-header">
                <div class="header-left">
                    <h1 class="page-title">{{ pageTitle }}</h1>
                    <div class="breadcrumb">
                        <span v-for="(crumb, index) in breadcrumbs" :key="index">
                            <router-link v-if="crumb.route" :to="crumb.route">{{ crumb.text }}</router-link>
                            <span v-else>{{ crumb.text }}</span>
                            <span v-if="index < breadcrumbs.length - 1"> / </span>
                        </span>
                    </div>
                </div>

                <div class="header-right">
                    <!-- Ícono alusivo a informática -->
                    <button class="header-btn info-btn" @click="openInfoPanel">
                        <span class="btn-icon">💻</span>
                        <span class="btn-text">Panel Informático</span>
                    </button>

                    <!-- Fecha y hora -->
                    <div class="datetime-display">
                        <div class="date">{{ currentDate }}</div>
                        <div class="time">{{ currentTime }}</div>
                    </div>
                </div>
            </header>

            <!-- Contenido dinámico -->
            <div class="content-wrapper">
                <slot></slot>
            </div>

            <!-- Footer -->
            <footer class="content-footer">
                <p class="footer-text">Sistema Administrativo de Informática v2.0 &copy; 2024</p>
                <p class="system-status">
                    <span class="status-indicator online"></span>
                    <span class="status-text">Sistema en línea</span>
                </p>
            </footer>
        </main>
    </div>
</template>

<script>
import SidebarMenu from './SidebarMenu.vue';

export default {
    name: 'BaseAdmin',
    components: { SidebarMenu },
    props: {
        pageTitle: { type: String, default: 'Dashboard' }
    },
    data() {
        return {
            isSidebarCollapsed: false,
            currentDate: '',
            currentTime: '',
            breadcrumbs: [
                { text: 'Dashboard', route: '/admin' },
                { text: 'Panel Principal' }
            ]
        };
    },
    mounted() {
        this.updateDateTime();
        setInterval(this.updateDateTime, 1000);

        // Verificar el tamaño de la pantalla al cargar
        this.handleResize();
        window.addEventListener('resize', this.handleResize);
    },
    beforeUnmount() {
        window.removeEventListener('resize', this.handleResize);
    },
    methods: {
        updateDateTime() {
            const now = new Date();
            this.currentDate = now.toLocaleDateString('es-ES', {
                weekday: 'long',
                year: 'numeric',
                month: 'long',
                day: 'numeric'
            });
            this.currentTime = now.toLocaleTimeString('es-ES', {
                hour: '2-digit',
                minute: '2-digit'
            });
        },
        openInfoPanel() {
            alert('Acceso al Panel Informático');
        },
        handleResize() {
            // Ajustar la visualización según el tamaño de pantalla
            if (window.innerWidth <= 768) {
                // Para pantallas pequeñas, ajustar el título si es muy largo
                const title = document.querySelector('.page-title');
                if (title && title.textContent.length > 15) {
                    title.style.fontSize = '1.2rem';
                }
            }
        }
    }
};
</script>

<style scoped>
.admin-layout {
    display: flex;
    min-height: 100vh;
    background-color: #f5f7fb;
}

.main-content {
    flex: 1;
    margin-left: 250px;
    transition: margin-left 0.3s ease;
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    width: calc(100% - 250px);
}

.main-content.collapsed {
    margin-left: 70px;
    width: calc(100% - 70px);
}

/* Header */
.content-header {
    background: white;
    padding: 15px 20px;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 15px;
    position: sticky;
    top: 0;
    z-index: 100;
}

.header-left {
    flex: 1;
    min-width: 200px;
}

.header-left .page-title {
    margin: 0 0 5px 0;
    color: #1e3c72;
    font-size: 1.5rem;
    font-weight: 700;
    line-height: 1.2;
    word-break: break-word;
}

.breadcrumb {
    font-size: 0.85rem;
    color: #666;
    line-height: 1.3;
}

.breadcrumb a {
    color: #4361ee;
    text-decoration: none;
    transition: color 0.3s;
}

.breadcrumb a:hover {
    color: #3a0ca3;
    text-decoration: underline;
}

.header-right {
    display: flex;
    align-items: center;
    gap: 15px;
    flex-wrap: wrap;
    justify-content: flex-end;
}

.header-btn {
    background: #4361ee;
    border: none;
    border-radius: 8px;
    color: white;
    display: flex;
    align-items: center;
    gap: 6px;
    padding: 8px 12px;
    cursor: pointer;
    font-weight: 500;
    transition: all 0.3s;
    white-space: nowrap;
}

.header-btn:hover {
    background: #3a0ca3;
    transform: translateY(-2px);
}

.btn-text {
    font-size: 0.9rem;
}

.datetime-display {
    text-align: right;
    color: #666;
    min-width: 120px;
}

.date {
    font-size: 0.8rem;
    font-weight: 500;
    line-height: 1.2;
}

.time {
    font-size: 1rem;
    font-weight: 600;
    color: #1e3c72;
    line-height: 1.2;
}

/* Contenido principal */
.content-wrapper {
    flex: 1;
    padding: 20px;
    overflow-y: auto;
    overflow-x: hidden;
}

/* Footer */
.content-footer {
    background: white;
    padding: 12px 20px;
    border-top: 1px solid #eaeaea;
    display: flex;
    justify-content: space-between;
    align-items: center;
    color: #666;
    font-size: 0.8rem;
    min-height: 40px;
    flex-wrap: wrap;
    gap: 10px;
}

.footer-text {
    margin: 0;
    font-size: 0.8rem;
}

.system-status {
    display: flex;
    align-items: center;
    gap: 6px;
    margin: 0;
}

.status-indicator {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #4caf50;
}

.status-indicator.online {
    background: #4caf50;
    animation: pulse 2s infinite;
}

.status-text {
    font-size: 0.8rem;
}

@keyframes pulse {
    0% {
        opacity: 1;
    }

    50% {
        opacity: 0.5;
    }

    100% {
        opacity: 1;
    }
}

/* Media Queries para responsividad */
@media (max-width: 1200px) {
    .main-content {
        margin-left: 200px;
        width: calc(100% - 200px);
    }

    .main-content.collapsed {
        margin-left: 70px;
        width: calc(100% - 70px);
    }
}

@media (max-width: 1024px) {
    .main-content {
        margin-left: 70px;
        width: calc(100% - 70px);
    }

    .content-header {
        padding: 12px 15px;
    }

    .page-title {
        font-size: 1.3rem !important;
    }

    .header-btn {
        padding: 7px 10px;
    }

    .btn-text {
        font-size: 0.85rem;
    }
}

@media (max-width: 768px) {
    .main-content {
        margin-left: 0;
        width: 100%;
    }

    .main-content.collapsed {
        margin-left: 0;
        width: 100%;
    }

    .content-header {
        padding: 10px 12px;
        gap: 10px;
        position: relative;
    }

    .header-left {
        min-width: 100%;
        order: 1;
    }

    .header-right {
        min-width: 100%;
        order: 2;
        justify-content: space-between;
    }

    .page-title {
        font-size: 1.2rem !important;
        margin-bottom: 3px;
    }

    .breadcrumb {
        font-size: 0.75rem;
    }

    .header-btn {
        padding: 6px 8px;
        font-size: 0.8rem;
    }

    .btn-icon {
        font-size: 0.9rem;
    }

    .btn-text {
        display: inline-block;
    }

    .datetime-display {
        min-width: auto;
        text-align: left;
    }

    .date {
        font-size: 0.75rem;
    }

    .time {
        font-size: 0.9rem;
    }

    .content-wrapper {
        padding: 15px;
    }

    .content-footer {
        padding: 8px 12px;
        flex-direction: column;
        text-align: center;
        gap: 8px;
        min-height: 50px;
    }

    .footer-text {
        font-size: 0.75rem;
    }

    .status-text {
        font-size: 0.75rem;
    }
}

@media (max-width: 480px) {
    .content-header {
        flex-direction: column;
        align-items: stretch;
    }

    .header-left,
    .header-right {
        width: 100%;
    }

    .page-title {
        font-size: 1.1rem !important;
        text-align: center;
    }

    .breadcrumb {
        text-align: center;
        font-size: 0.7rem;
    }

    .header-right {
        flex-direction: column;
        gap: 8px;
    }

    .header-btn {
        width: 100%;
        justify-content: center;
    }

    .datetime-display {
        width: 100%;
        text-align: center;
        display: flex;
        justify-content: center;
        gap: 10px;
    }

    .btn-text {
        font-size: 0.8rem;
    }
}
</style>