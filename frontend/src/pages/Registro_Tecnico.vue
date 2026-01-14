<template>
    <BaseAdmin pageTitle="Registro de Técnico">
        <div class="tech-registration">
            <div class="form-container">
                <div class="form-header">
                    <h2>👨‍💻 Formulario de Registro de Técnico</h2>
                    <p class="form-description">Complete los campos para registrar un nuevo técnico</p>
                </div>

                <!-- FORMULARIO -->
                <form @submit.prevent="handleSubmit" class="tech-form">
                    <div class="form-section">
                        <div class="input-grid">
                            <div class="input-group">
                                <label for="nombre">📝 Nombre(s) *</label>
                                <input type="text" id="nombre" v-model="formData.nombre" required class="form-input"
                                    maxlength="50">
                            </div>

                            <div class="input-group">
                                <label for="apellido">📝 Apellido(s) *</label>
                                <input type="text" id="apellido" v-model="formData.apellido" required class="form-input"
                                    maxlength="50">
                            </div>

                            <div class="input-group">
                                <label for="ci">🆔 Cédula de Identidad *</label>
                                <input type="text" id="ci" v-model="formData.ci" required class="form-input"
                                    maxlength="8">
                                <div class="input-hint">Solo números (mínimo 6, máximo 8 dígitos)</div>
                            </div>

                            <div class="input-group">
                                <label for="cargo">👔 Cargo *</label>
                                <input type="text" id="cargo" v-model="formData.cargo" required class="form-input"
                                    maxlength="100">
                            </div>

                            <div class="input-group">
                                <label for="password">🔑 Contraseña *</label>
                                <input type="password" id="password" v-model="formData.password" required
                                    class="form-input" maxlength="128" placeholder="Ingrese una contraseña segura">
                                <div class="input-hint">Mínimo 8 caracteres</div>
                            </div>
                        </div>
                    </div>

                    <div class="form-actions">
                        <button type="button" class="btn btn-secondary" @click="resetForm">🔄 Limpiar
                            Formulario</button>
                        <button type="submit" class="btn btn-primary">💾 Registrar Técnico</button>
                    </div>
                </form>

                <!-- LISTADO DE TÉCNICOS -->
                <div class="tech-list-section">
                    <div class="list-header">
                        <h3><span class="list-icon">📋</span> Listado de Técnicos</h3>
                        <div class="list-stats" v-if="tecnicos.length > 0">
                            <span class="stat-badge">Total: {{ tecnicos.length }}</span>
                        </div>
                    </div>

                    <div class="table-container">
                        <table class="tech-table">
                            <thead>
                                <tr>
                                    <th class="th-nombre">Nombre</th>
                                    <th class="th-apellido">Apellido</th>
                                    <th class="th-ci">CI</th>
                                    <th class="th-cargo">Cargo</th>
                                    <th class="th-acciones">Acciones</th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr v-for="tech in tecnicos" :key="tech.id" class="tech-row">
                                    <td class="td-nombre">{{ tech.nombre }}</td>
                                    <td class="td-apellido">{{ tech.apellido }}</td>
                                    <td class="td-ci">{{ tech.ci }}</td>
                                    <td class="td-cargo">
                                        <span class="cargo-badge">{{ tech.cargo }}</span>
                                    </td>
                                    <td class="td-acciones">
                                        <button class="btn-delete" @click="eliminarTecnico(tech.id)">
                                            <span class="delete-icon">🗑️</span>
                                            Eliminar
                                        </button>
                                    </td>
                                </tr>
                                <tr v-if="tecnicos.length === 0" class="empty-row">
                                    <td colspan="5">
                                        <div class="empty-state">
                                            <span class="empty-icon">👨‍💻</span>
                                            <p>No hay técnicos registrados</p>
                                            <p class="empty-subtext">Registra tu primer técnico usando el formulario
                                                superior</p>
                                        </div>
                                    </td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                </div>

            </div>
        </div>
    </BaseAdmin>
</template>

<script>
import BaseAdmin from '../components/BaseAdmin.vue';
import axios from 'axios';

export default {
    name: 'RegistroTecnico',
    components: { BaseAdmin },
    data() {
        return {
            formData: {
                nombre: '',
                apellido: '',
                ci: '',
                cargo: '',
                password: ''
            },
            tecnicos: []
        };
    },
    mounted() {
        this.obtenerTecnicos();
    },
    methods: {
        async handleSubmit() {
            if (!this.formData.nombre || !this.formData.apellido || !this.formData.ci || !this.formData.cargo || !this.formData.password) {
                alert('Por favor complete todos los campos obligatorios');
                return;
            }

            if (!/^\d{6,8}$/.test(this.formData.ci)) {
                alert('La cédula debe contener solo números (entre 6 y 8 dígitos)');
                return;
            }

            if (this.formData.password.length < 8) {
                alert('La contraseña debe tener al menos 8 caracteres');
                return;
            }

            const techData = {
                nombre: this.formData.nombre.trim(),
                apellido: this.formData.apellido.trim(),
                ci: this.formData.ci,
                cargo: this.formData.cargo.trim(),
                password: this.formData.password
            };

            try {
                await axios.post('http://localhost:8000/api/users/', techData, { headers: { 'Content-Type': 'application/json' } });
                alert('Técnico registrado exitosamente');
                this.resetForm();
                this.obtenerTecnicos();
            } catch (error) {
                console.error('ERROR BACKEND COMPLETO:', error.response);
                if (error.response) {
                    alert('Error del backend:\n' + JSON.stringify(error.response.data, null, 2));
                } else {
                    alert('No se pudo conectar con el servidor');
                }
            }
        },

        resetForm() {
            this.formData = { nombre: '', apellido: '', ci: '', cargo: '', password: '' };
        },

        async obtenerTecnicos() {
            try {
                const response = await axios.get('http://localhost:8000/api/users/');
                // Filtrar solo técnicos que NO sean admin
                this.tecnicos = response.data.filter(tech => tech.rol !== 'admin');
            } catch (error) {
                console.error('Error al cargar técnicos:', error);
            }
        },

        async eliminarTecnico(id) {
            if (!confirm('¿Está seguro de eliminar este técnico?')) return;
            try {
                await axios.delete(`http://localhost:8000/api/users/${id}/`);
                alert('Técnico eliminado');
                this.obtenerTecnicos();
            } catch (error) {
                console.error('Error al eliminar técnico:', error.response);
                alert('No se pudo eliminar el técnico');
            }
        }
    }
};
</script>


<style scoped>
.tech-registration {
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: calc(100vh - 80px);
    padding: 40px 20px;
    width: 100%;
}

.form-container {
    background: white;
    border-radius: 16px;
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.1);
    overflow: hidden;
    width: 100%;
    max-width: 1200px;
    margin: 0 auto;
}

.form-header {
    background: linear-gradient(135deg, #4361ee 0%, #3a0ca3 100%);
    color: white;
    padding: 30px 40px;
    text-align: center;
}

.form-header h2 {
    margin: 0 0 10px 0;
    font-size: 1.8rem;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 12px;
}

.form-header .icon {
    font-size: 1.8rem;
}

.form-description {
    margin: 0;
    opacity: 0.9;
    font-size: 1rem;
    font-weight: 300;
    max-width: 600px;
    margin: 0 auto;
    line-height: 1.5;
}

.tech-form {
    padding: 40px;
}

.form-section {
    padding: 30px;
    border-radius: 12px;
    background: #f8f9ff;
    border: 1px solid #eaeefa;
    margin-bottom: 30px;
}

.input-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 25px;
}

@media (min-width: 768px) {
    .input-grid {
        grid-template-columns: 1fr 1fr;
        gap: 30px;
    }
}

.input-group {
    margin-bottom: 0;
}

.input-group label {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 10px;
    color: #333;
    font-weight: 600;
    font-size: 0.95rem;
}

.label-icon {
    font-size: 1rem;
    width: 20px;
    text-align: center;
}

.form-input {
    width: 100%;
    padding: 12px 16px;
    border: 2px solid #e0e4f3;
    border-radius: 8px;
    font-size: 1rem;
    transition: all 0.3s;
    background: white;
    font-family: inherit;
    height: 46px;
    box-sizing: border-box;
}

.form-input:focus {
    outline: none;
    border-color: #4361ee;
    box-shadow: 0 0 0 3px rgba(67, 97, 238, 0.15);
}

.input-hint {
    font-size: 0.8rem;
    color: #666;
    margin-top: 6px;
    font-style: italic;
    padding-left: 28px;
}

.form-actions {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-top: 20px;
    border-top: 1px solid #eaeefa;
}

.btn {
    display: inline-flex;
    align-items: center;
    gap: 10px;
    padding: 12px 24px;
    border-radius: 8px;
    font-weight: 600;
    font-size: 0.95rem;
    cursor: pointer;
    transition: all 0.3s ease;
    border: none;
    text-decoration: none;
    min-width: 180px;
    justify-content: center;
    height: 44px;
}

.btn-icon {
    font-size: 1.1rem;
}

.btn-primary {
    background: linear-gradient(135deg, #4361ee 0%, #3a0ca3 100%);
    color: white;
}

.btn-primary:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 15px rgba(67, 97, 238, 0.3);
}

.btn-secondary {
    background: linear-gradient(135deg, #6c757d 0%, #495057 100%);
    color: white;
}

.btn-secondary:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 15px rgba(108, 117, 125, 0.3);
}

/* ===== ESTILOS PARA LA LISTA DE TÉCNICOS ===== */
.tech-list-section {
    padding: 0 40px 40px 40px;
}

.list-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 25px;
    padding-bottom: 15px;
    border-bottom: 2px solid #eaeefa;
}

.list-header h3 {
    margin: 0;
    color: #1e3c72;
    font-size: 1.4rem;
    display: flex;
    align-items: center;
    gap: 10px;
}

.list-icon {
    font-size: 1.4rem;
}

.list-stats {
    display: flex;
    gap: 10px;
}

.stat-badge {
    background: linear-gradient(135deg, #4cc9f0 0%, #4361ee 100%);
    color: white;
    padding: 6px 12px;
    border-radius: 20px;
    font-size: 0.9rem;
    font-weight: 500;
}

.table-container {
    background: white;
    border-radius: 12px;
    border: 1px solid #eaeefa;
    overflow: hidden;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
}

.tech-table {
    width: 100%;
    border-collapse: collapse;
    min-width: 800px;
}

.tech-table thead {
    background: linear-gradient(135deg, #f8f9ff 0%, #eef1ff 100%);
}

.tech-table th {
    padding: 18px 20px;
    text-align: left;
    color: #1e3c72;
    font-weight: 600;
    font-size: 0.95rem;
    border-bottom: 2px solid #4361ee;
    white-space: nowrap;
}

.tech-table tbody tr {
    border-bottom: 1px solid #eaeefa;
    transition: all 0.2s ease;
}

.tech-table tbody tr:hover {
    background-color: #f8f9ff;
}

.tech-table td {
    padding: 16px 20px;
    color: #333;
    font-size: 0.95rem;
}

.cargo-badge {
    background: #eef1ff;
    color: #4361ee;
    padding: 6px 12px;
    border-radius: 6px;
    font-size: 0.85rem;
    font-weight: 500;
    border: 1px solid #e0e4f3;
}

.btn-delete {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 8px 16px;
    background: linear-gradient(135deg, #f72585 0%, #b5179e 100%);
    color: white;
    border: none;
    border-radius: 6px;
    font-size: 0.9rem;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.3s ease;
}

.btn-delete:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(247, 37, 133, 0.3);
}

.delete-icon {
    font-size: 1rem;
}

.empty-row {
    border-bottom: none !important;
}

.empty-state {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 50px 20px;
    text-align: center;
    color: #666;
}

.empty-icon {
    font-size: 3rem;
    margin-bottom: 15px;
    opacity: 0.5;
}

.empty-state p {
    margin: 0;
    font-size: 1.1rem;
    margin-bottom: 8px;
}

.empty-subtext {
    font-size: 0.9rem !important;
    color: #888;
}

/* ===== RESPONSIVIDAD PARA LA TABLA ===== */
@media (max-width: 992px) {
    .table-container {
        overflow-x: auto;
        -webkit-overflow-scrolling: touch;
    }

    .tech-table {
        min-width: 700px;
    }

    .tech-list-section {
        padding: 0 30px 30px 30px;
    }
}

@media (max-width: 768px) {
    .tech-registration {
        padding: 20px;
    }

    .form-container {
        max-width: 100%;
    }

    .form-header {
        padding: 25px 20px;
    }

    .form-header h2 {
        font-size: 1.6rem;
    }

    .tech-form {
        padding: 25px;
    }

    .tech-list-section {
        padding: 0 25px 25px 25px;
    }

    .form-section {
        padding: 20px;
    }

    .list-header {
        flex-direction: column;
        align-items: flex-start;
        gap: 10px;
    }

    .list-header h3 {
        font-size: 1.3rem;
    }

    .form-actions {
        flex-direction: column;
        gap: 15px;
        align-items: stretch;
    }

    .btn {
        width: 100%;
        min-width: unset;
    }

    .tech-table th,
    .tech-table td {
        padding: 14px 16px;
        font-size: 0.9rem;
    }

    .btn-delete {
        padding: 6px 12px;
        font-size: 0.85rem;
    }
}

@media (max-width: 480px) {
    .tech-registration {
        padding: 15px;
    }

    .form-header {
        padding: 20px 15px;
    }

    .form-header h2 {
        font-size: 1.4rem;
    }

    .form-description {
        font-size: 0.9rem;
    }

    .tech-form {
        padding: 20px;
    }

    .tech-list-section {
        padding: 0 20px 20px 20px;
    }

    .form-section {
        padding: 15px;
    }

    .input-group label {
        font-size: 0.9rem;
    }

    .form-input {
        padding: 10px 14px;
        font-size: 0.95rem;
        height: 42px;
    }

    .btn {
        padding: 10px 20px;
        font-size: 0.9rem;
        height: 40px;
    }

    .list-header h3 {
        font-size: 1.2rem;
    }

    .tech-table th,
    .tech-table td {
        padding: 12px 14px;
        font-size: 0.85rem;
    }

    .cargo-badge {
        padding: 4px 8px;
        font-size: 0.8rem;
    }
}

@media (max-width: 360px) {
    .tech-table {
        min-width: 600px;
    }

    .btn-delete {
        flex-direction: column;
        gap: 4px;
        padding: 6px 8px;
        min-width: 80px;
    }

    .delete-icon {
        font-size: 0.9rem;
    }
}
</style>