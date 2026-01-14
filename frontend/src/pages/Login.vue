<template>
    <div class="login-container">
        <div class="hospital-background">
            <div class="medical-icons">
                <div class="icon-cross">✚</div>
                <div class="icon-heart">❤</div>
                <div class="icon-medical">🩺</div>
                <div class="icon-pulse">📈</div>
            </div>
            <div class="wave-effect"></div>
        </div>

        <div class="login-card">
            <div class="header-section">
                <div class="hospital-logo">
                    <div class="logo-icon">🏥</div>
                    <h1 class="hospital-name">Centro Médico San Lucas</h1>
                </div>
                <p class="welcome-text">Acceso seguro al sistema hospitalario</p>
            </div>

            <form @submit.prevent="handleLogin" class="login-form">
                <div class="input-group">
                    <label for="ci">
                        <span class="input-icon">🆔</span>
                        Cédula de Identidad
                    </label>
                    <input type="text" id="ci" v-model="credentials.ci" required
                        :class="{ 'input-error': errors.ci }" />
                    <div v-if="errors.ci" class="error-message">{{ errors.ci }}</div>
                </div>

                <div class="input-group">
                    <label for="password">
                        <span class="input-icon">🔒</span>
                        Contraseña
                    </label>
                    <input :type="showPassword ? 'text' : 'password'" id="password" v-model="credentials.password"
                        required :class="{ 'input-error': errors.password }" />
                    <button type="button" class="toggle-password" @click="showPassword = !showPassword">
                        {{ showPassword ? '👁️' : '👁️‍🗨️' }}
                    </button>
                    <div v-if="errors.password" class="error-message">{{ errors.password }}</div>
                </div>

                <button type="submit" class="login-btn" :disabled="loading">
                    <span v-if="!loading">
                        <span class="btn-icon">🚪</span> Ingresar al Sistema
                    </span>
                    <span v-else class="loading-spinner"></span>
                </button>
            </form>

            <div class="footer">
                <p>Sistema Hospitalario v2.0 &copy; 2023. Todos los derechos reservados.</p>
                <p class="security-notice">🔒 Conexión segura SSL activada</p>
            </div>
        </div>
    </div>
</template>

<script>
import axios from 'axios';

export default {
    name: 'HospitalLogin',
    data() {
        return {
            credentials: {
                ci: '',
                password: ''
            },
            showPassword: false,
            loading: false,
            errors: {
                ci: '',
                password: ''
            }
        };
    },
    methods: {
        async handleLogin() {
            this.errors.ci = '';
            this.errors.password = '';

            if (!this.credentials.ci.trim()) {
                this.errors.ci = 'La cédula es requerida';
                return;
            }

            if (!this.credentials.password) {
                this.errors.password = 'La contraseña es requerida';
                return;
            }

            this.loading = true;

            try {
                const response = await axios.post(
                    'http://127.0.0.1:8000/api/login/',
                    this.credentials
                );

                // 🔐 Guardar auth completo incluyendo nombre y apellido
                localStorage.setItem(
                    'auth',
                    JSON.stringify({
                        token: response.data.access,
                        userId: response.data.user.id,
                        rol: response.data.user.rol.toLowerCase(),
                        nombre: response.data.user.nombre,
                        apellido: response.data.user.apellido
                    })
                );

                // ✅ Redirigir cualquier usuario autenticado a /registrar
                this.$router.push({ name: 'Registrar' });

            } catch (error) {
                if (error.response && error.response.status === 400) {
                    this.errors.password = 'CI o contraseña incorrectos';
                } else {
                    this.errors.password = 'Error del servidor';
                }
            } finally {
                this.loading = false;
                this.credentials.ci = '';
                this.credentials.password = '';
            }
        }
    }
};
</script>





<style scoped>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

.login-container {
    min-height: 100vh;
    display: flex;
    justify-content: center;
    align-items: center;
    background: linear-gradient(135deg, #e8f4f8 0%, #f0f9ff 100%);
    padding: 20px;
    position: relative;
    overflow: hidden;
}

.hospital-background {
    position: absolute;
    width: 100%;
    height: 100%;
    z-index: 0;
}

.medical-icons {
    position: absolute;
    width: 100%;
    height: 100%;
    display: flex;
    justify-content: space-around;
    align-items: center;
    opacity: 0.05;
    font-size: 8rem;
    color: #2a5c8b;
}

.wave-effect {
    position: absolute;
    bottom: 0;
    left: 0;
    width: 100%;
    height: 30%;
    background: linear-gradient(90deg, rgba(42, 92, 139, 0.1) 0%, rgba(76, 175, 80, 0.1) 100%);
    clip-path: polygon(0 100%, 100% 50%, 100% 100%, 0% 100%);
}

.login-card {
    background-color: white;
    border-radius: 20px;
    box-shadow: 0 15px 35px rgba(0, 87, 146, 0.15);
    width: 100%;
    max-width: 450px;
    padding: 40px 35px;
    z-index: 10;
    position: relative;
    overflow: hidden;
    border-top: 5px solid #2a5c8b;
}

.login-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 5px;
    background: linear-gradient(90deg, #2a5c8b 0%, #4caf50 100%);
}

.header-section {
    text-align: center;
    margin-bottom: 30px;
}

.hospital-logo {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 15px;
    margin-bottom: 15px;
}

.logo-icon {
    font-size: 3rem;
    color: #2a5c8b;
}

.hospital-name {
    color: #2a5c8b;
    font-size: 1.8rem;
    font-weight: 700;
}

.welcome-text {
    color: #666;
    font-size: 1rem;
    font-weight: 500;
}

.login-form {
    margin-bottom: 25px;
}

.input-group {
    margin-bottom: 25px;
    position: relative;
}

.input-group label {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 8px;
    color: #2a5c8b;
    font-weight: 600;
    font-size: 0.95rem;
}

.input-icon {
    font-size: 1.2rem;
}

.input-group input {
    width: 100%;
    padding: 15px 20px;
    padding-right: 50px;
    border: 2px solid #e0f2f1;
    border-radius: 12px;
    font-size: 1rem;
    transition: all 0.3s;
    background-color: #f8fdff;
    color: #333;
}

.input-group input:focus {
    outline: none;
    border-color: #2a5c8b;
    box-shadow: 0 0 0 3px rgba(42, 92, 139, 0.2);
    background-color: white;
}

.input-group input::placeholder {
    color: #a0c8e0;
}

.toggle-password {
    position: absolute;
    right: 15px;
    top: 42px;
    background: none;
    border: none;
    font-size: 1.2rem;
    cursor: pointer;
    color: #2a5c8b;
}

.error-message {
    color: #e53935;
    font-size: 0.85rem;
    margin-top: 5px;
    margin-left: 5px;
}

.input-error {
    border-color: #e53935 !important;
}

.login-btn {
    width: 100%;
    padding: 16px;
    background: linear-gradient(90deg, #2a5c8b 0%, #4caf50 100%);
    color: white;
    border: none;
    border-radius: 12px;
    font-size: 1.1rem;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s;
    margin-top: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
}

.login-btn:hover:not(:disabled) {
    transform: translateY(-3px);
    box-shadow: 0 7px 15px rgba(42, 92, 139, 0.3);
}

.login-btn:active:not(:disabled) {
    transform: translateY(-1px);
}

.login-btn:disabled {
    opacity: 0.7;
    cursor: not-allowed;
}

.btn-icon {
    font-size: 1.2rem;
}

.loading-spinner {
    width: 24px;
    height: 24px;
    border: 3px solid rgba(255, 255, 255, 0.3);
    border-radius: 50%;
    border-top-color: white;
    animation: spin 1s linear infinite;
}

@keyframes spin {
    0% {
        transform: rotate(0deg);
    }

    100% {
        transform: rotate(360deg);
    }
}

.change-password-section {
    margin-top: 25px;
    text-align: center;
    padding-top: 20px;
    border-top: 1px solid #e0f2f1;
}

.change-password-btn {
    background-color: transparent;
    color: #2a5c8b;
    border: 2px solid #2a5c8b;
    padding: 12px 25px;
    border-radius: 10px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s;
    display: inline-flex;
    align-items: center;
    gap: 8px;
}

.change-password-btn:hover {
    background-color: #2a5c8b;
    color: white;
    transform: translateY(-2px);
}

.password-help {
    font-size: 0.85rem;
    color: #666;
    margin-top: 10px;
    line-height: 1.4;
}

.footer {
    text-align: center;
    margin-top: 25px;
    padding-top: 20px;
    border-top: 1px solid #e0f2f1;
    color: #777;
    font-size: 0.85rem;
}

.security-notice {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    margin-top: 8px;
    color: #4caf50;
    font-weight: 600;
}

/* Modal para cambio de contraseña */
.modal-overlay {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background-color: rgba(0, 0, 0, 0.6);
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 100;
}

.modal {
    background-color: white;
    border-radius: 20px;
    width: 90%;
    max-width: 500px;
    padding: 30px;
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.2);
    position: relative;
}

.modal-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 25px;
}

.modal-header h2 {
    color: #2a5c8b;
    font-size: 1.5rem;
    display: flex;
    align-items: center;
    gap: 10px;
}

.close-modal {
    background: none;
    border: none;
    font-size: 2rem;
    cursor: pointer;
    color: #666;
    line-height: 1;
}

.close-modal:hover {
    color: #2a5c8b;
}

.change-password-form {
    margin-top: 20px;
}

.password-requirements {
    background-color: #f0f9ff;
    border-radius: 10px;
    padding: 15px;
    margin: 20px 0;
}

.requirements-title {
    font-weight: 600;
    color: #2a5c8b;
    margin-bottom: 8px;
}

.password-requirements ul {
    list-style-type: none;
    padding-left: 5px;
}

.password-requirements li {
    margin-bottom: 5px;
    font-size: 0.9rem;
    color: #777;
    display: flex;
    align-items: center;
}

.password-requirements li::before {
    content: '○';
    margin-right: 10px;
    font-size: 0.8rem;
}

.password-requirements li.valid {
    color: #4caf50;
}

.password-requirements li.valid::before {
    content: '✓';
    color: #4caf50;
}

.modal-buttons {
    display: flex;
    justify-content: flex-end;
    gap: 15px;
    margin-top: 25px;
}

.cancel-btn,
.confirm-btn {
    padding: 12px 25px;
    border-radius: 10px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s;
    border: 2px solid;
}

.cancel-btn {
    background-color: white;
    color: #666;
    border-color: #ddd;
}

.cancel-btn:hover {
    background-color: #f5f5f5;
}

.confirm-btn {
    background-color: #4caf50;
    color: white;
    border-color: #4caf50;
}

.confirm-btn:hover:not(:disabled) {
    background-color: #3d8b40;
    transform: translateY(-2px);
}

.confirm-btn:disabled {
    opacity: 0.6;
    cursor: not-allowed;
}

.loading-spinner-small {
    width: 18px;
    height: 18px;
    border: 2px solid rgba(255, 255, 255, 0.3);
    border-radius: 50%;
    border-top-color: white;
    animation: spin 1s linear infinite;
    display: inline-block;
}

/* Responsividad */
@media (max-width: 768px) {
    .login-card {
        padding: 30px 25px;
        max-width: 400px;
    }

    .hospital-name {
        font-size: 1.5rem;
    }

    .logo-icon {
        font-size: 2.5rem;
    }

    .medical-icons {
        font-size: 5rem;
    }

    .modal {
        padding: 25px 20px;
    }
}

@media (max-width: 480px) {
    .login-card {
        padding: 25px 20px;
    }

    .hospital-logo {
        flex-direction: column;
        gap: 10px;
    }

    .hospital-name {
        font-size: 1.3rem;
        text-align: center;
    }

    .login-btn,
    .change-password-btn {
        padding: 14px;
    }

    .modal-buttons {
        flex-direction: column;
    }

    .cancel-btn,
    .confirm-btn {
        width: 100%;
    }
}
</style>