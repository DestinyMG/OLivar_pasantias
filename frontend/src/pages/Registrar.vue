<template>
    <BaseAdmin pageTitle="Registro de Reportes Técnicos">
        <div class="report-registration">
            <div class="form-container">
                <div class="form-header">
                    <h2>📋 Formulario de Registro de Reportes Técnicos</h2>
                    <p class="form-description">
                        Complete los campos para registrar un nuevo reporte técnico
                    </p>
                </div>

                <!-- FORMULARIO -->
                <form @submit.prevent="handleSubmit" class="report-form">
                    <div class="form-section">
                        <div class="input-grid">
                            <div class="input-group">
                                <label>🔢 Código del Dispositivo *</label>
                                <input type="text" v-model="formData.codigo" required class="form-input">
                            </div>

                            <div class="input-group">
                                <label>🏷️ Nombre del Dispositivo *</label>
                                <input type="text" v-model="formData.nombre" required class="form-input">
                            </div>

                            <div class="input-group">
                                <label>🔧 Tipo de Dispositivo *</label>
                                <input type="text" v-model="formData.tipo" required class="form-input">
                            </div>

                            <div class="input-group">
                                <label>⚠️ Estado *</label>
                                <select v-model="formData.estado" required class="form-select">
                                    <option disabled value="">Seleccione</option>
                                    <option value="fallando">Fallando</option>
                                    <option value="reparado">Reparado</option>
                                </select>
                            </div>

                            <div class="input-group full-width">
                                <label>📝 Descripción</label>
                                <textarea v-model="formData.descripcion" class="form-textarea"
                                    placeholder="Ingrese la descripción del reporte">
                                </textarea>
                            </div>
                        </div>
                    </div>

                    <div class="form-actions">
                        <button type="button" class="btn btn-secondary" @click="resetForm">
                            🔄 Limpiar
                        </button>
                        <button type="submit" class="btn btn-primary">
                            📄 Registrar
                        </button>
                    </div>
                </form>

                <!-- LISTADO -->
                <div class="reports-list-section">
                    <div class="list-header">
                        <h3>📊 Mis Reportes Técnicos</h3>
                        <div class="list-stats" v-if="reportes.length">
                            <span>Total: {{ reportes.length }}</span>
                            <span>Fallando: {{ getCountByEstado('fallando') }}</span>
                            <span>Reparados: {{ getCountByEstado('reparado') }}</span>
                        </div>
                    </div>

                    <div class="table-container">
                        <table class="reports-table">
                            <thead>
                                <tr>
                                    <th>Código</th>
                                    <th>Nombre</th>
                                    <th>Tipo</th>
                                    <th>Estado</th>
                                    <th>Fecha</th>
                                    <th>Acciones</th>
                                </tr>
                            </thead>

                            <tbody>
                                <tr v-for="reporte in reportes" :key="reporte.id">
                                    <td>
                                        <span class="reporte-codigo" @click="abrirModal(reporte)">
                                            {{ reporte.codigo }}
                                        </span>
                                    </td>
                                    <td>{{ reporte.nombre }}</td>
                                    <td>{{ reporte.tipo }}</td>
                                    <td>{{ getEstadoDisplay(reporte.estado) }}</td>
                                    <td>{{ formatFecha(reporte.fecha_creacion) }}</td>

                                    <td class="acciones">
                                        <button class="btn-pdf" title="Exportar PDF" @click="exportarPDF(reporte.id)">
                                            📄
                                        </button>

                                        <button class="btn-excel" title="Exportar Excel"
                                            @click="exportarExcel(reporte.id)">
                                            📊
                                        </button>

                                        <button v-if="puedeEliminar(reporte.fecha_creacion)" class="btn-delete"
                                            title="Eliminar" @click="eliminarReporte(reporte.id)">
                                            🗑️
                                        </button>
                                    </td>
                                </tr>

                                <tr v-if="reportes.length === 0">
                                    <td colspan="6">No hay reportes registrados</td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                </div>

            </div>
        </div>

        <!-- MODAL -->
        <div v-if="mostrarModal" class="modal-overlay">
            <div class="modal-content">
                <div class="modal-header">
                    <h3>📄 Detalle del Reporte</h3>
                    <button class="modal-close" @click="cerrarModal">✖</button>
                </div>

                <div class="modal-body">
                    <p><strong>ID:</strong> {{ reporteSeleccionado.id }}</p>
                    <p><strong>Código:</strong> {{ reporteSeleccionado.codigo }}</p>
                    <p><strong>Nombre:</strong> {{ reporteSeleccionado.nombre }}</p>
                    <p><strong>Tipo:</strong> {{ reporteSeleccionado.tipo }}</p>
                    <p><strong>Estado:</strong> {{ getEstadoDisplay(reporteSeleccionado.estado) }}</p>
                    <p><strong>Descripción:</strong> {{ reporteSeleccionado.descripcion }}</p>
                    <p><strong>Fecha de creación:</strong>
                        {{ formatFecha(reporteSeleccionado.fecha_creacion) }}
                    </p>
                    <p><strong>Usuario:</strong> {{ reporteSeleccionado.usuario }}</p>
                </div>

                <div class="modal-footer">
                    <button class="btn btn-secondary" @click="cerrarModal">
                        Cerrar
                    </button>
                </div>
            </div>
        </div>
    </BaseAdmin>
</template>

<script>
import BaseAdmin from '../components/BaseAdmin.vue'
import axios from 'axios'

export default {
    components: { BaseAdmin },
    data() {
        return {
            formData: { codigo: '', nombre: '', tipo: '', estado: '', descripcion: '' },
            reportes: [],
            userId: null,
            mostrarModal: false,
            reporteSeleccionado: {}
        }
    },
    mounted() {
        const auth = JSON.parse(localStorage.getItem('auth'))
        this.userId = auth?.userId || null
        this.obtenerReportes()
    },
    methods: {
        exportarPDF(id) {
            axios({
                url: `http://localhost:8000/api3/reportes/${id}/pdf/`,
                method: 'GET',
                responseType: 'blob'
            }).then(response => {
                const blob = new Blob([response.data], { type: 'application/pdf' })
                const link = document.createElement('a')
                link.href = window.URL.createObjectURL(blob)
                link.download = `reporte_${id}.pdf`
                link.click()
            }).catch(err => {
                console.error(err)
                alert('Error al generar PDF')
            })
        },

        exportarExcel(id) {
            axios({
                url: `http://localhost:8000/api3/reportes/${id}/excel/`,
                method: 'GET',
                responseType: 'blob'
            }).then(response => {
                const blob = new Blob([response.data], {
                    type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
                })
                const link = document.createElement('a')
                link.href = window.URL.createObjectURL(blob)
                link.download = `reporte_${id}.xlsx`
                link.click()
            }).catch(err => {
                console.error(err)
                alert('Error al generar Excel')
            })
        },

        puedeEliminar(fechaCreacion) {
            const hoy = new Date()
            const fechaReporte = new Date(fechaCreacion)
            return (
                hoy.getFullYear() === fechaReporte.getFullYear() &&
                hoy.getMonth() === fechaReporte.getMonth() &&
                hoy.getDate() === fechaReporte.getDate()
            )
        },
        abrirModal(reporte) {
            this.reporteSeleccionado = reporte
            this.mostrarModal = true
        },
        cerrarModal() {
            this.mostrarModal = false
            this.reporteSeleccionado = {}
        },
        async handleSubmit() {
            if (!this.userId) { alert('Usuario no identificado'); return }
            const data = { ...this.formData, usuario_id: this.userId }
            try {
                const res = await axios.post('http://localhost:8000/api3/reportes/', data)
                this.reportes.unshift(res.data)
                this.resetForm()
                alert('Reporte registrado')
            } catch (e) {
                console.error(e)
                alert('Error al registrar')
            }
        },
        resetForm() {
            this.formData = { codigo: '', nombre: '', tipo: '', estado: '', descripcion: '' }
        },
        async obtenerReportes() {
            const res = await axios.get('http://localhost:8000/api3/reportes/', { params: { usuario_id: this.userId } })
            this.reportes = res.data
        },
        async eliminarReporte(id) {
            if (!confirm('¿Eliminar reporte?')) return
            await axios.delete(`http://localhost:8000/api3/reportes/${id}/`)
            this.reportes = this.reportes.filter(r => r.id !== id)
        },
        getEstadoDisplay(e) { return e === 'fallando' ? 'Fallando' : 'Reparado' },
        getCountByEstado(e) { return this.reportes.filter(r => r.estado === e).length },
        formatFecha(fecha) { return new Date(fecha).toLocaleDateString('es-ES') }
    }
}
</script>


<style scoped>
.report-registration {
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: calc(100vh - 80px);
    padding: 40px 20px;
    width: 100%;
    background: linear-gradient(135deg, #f5f7ff 0%, #eef1ff 100%);
}

.form-container {
    background: white;
    border-radius: 16px;
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.1);
    overflow: hidden;
    width: 100%;
    max-width: 1300px;
    margin: 0 auto;
}

.form-header {
    background: linear-gradient(135deg, #7209b7 0%, #3a0ca3 100%);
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

.form-description {
    margin: 0;
    opacity: 0.9;
    font-size: 1rem;
    font-weight: 300;
    max-width: 600px;
    margin: 0 auto;
    line-height: 1.5;
}

.report-form {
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

    .full-width {
        grid-column: span 2;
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

.form-input,
.form-select,
.form-textarea {
    width: 100%;
    padding: 12px 16px;
    border: 2px solid #e0e4f3;
    border-radius: 8px;
    font-size: 1rem;
    transition: all 0.3s;
    background: white;
    font-family: inherit;
    box-sizing: border-box;
}

.form-input:focus,
.form-select:focus,
.form-textarea:focus {
    outline: none;
    border-color: #7209b7;
    box-shadow: 0 0 0 3px rgba(114, 9, 183, 0.15);
}

.form-select {
    height: 46px;
    cursor: pointer;
    appearance: none;
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='16' fill='%237209b7' viewBox='0 0 16 16'%3E%3Cpath d='M7.247 11.14L2.451 5.658C1.885 5.013 2.345 4 3.204 4h9.592a1 1 0 0 1 .753 1.659l-4.796 5.48a1 1 0 0 1-1.506 0z'/%3E%3C/svg%3E");
    background-repeat: no-repeat;
    background-position: right 16px center;
    padding-right: 40px;
}

.form-textarea {
    resize: vertical;
    min-height: 120px;
    line-height: 1.5;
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
    background: linear-gradient(135deg, #7209b7 0%, #3a0ca3 100%);
    color: white;
}

.btn-primary:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 15px rgba(114, 9, 183, 0.3);
}

.btn-secondary {
    background: linear-gradient(135deg, #6c757d 0%, #495057 100%);
    color: white;
}

.btn-secondary:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 15px rgba(108, 117, 125, 0.3);
}

/* ===== ESTILOS PARA LA LISTA DE REPORTES ===== */
.reports-list-section {
    padding: 0 40px 40px 40px;
}

.list-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 25px;
    padding-bottom: 15px;
    border-bottom: 2px solid #eaeefa;
    flex-wrap: wrap;
    gap: 15px;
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
    flex-wrap: wrap;
}

.stat-badge {
    background: linear-gradient(135deg, #4cc9f0 0%, #4361ee 100%);
    color: white;
    padding: 6px 12px;
    border-radius: 20px;
    font-size: 0.9rem;
    font-weight: 500;
}

.badge-warning {
    background: linear-gradient(135deg, #f72585 0%, #b5179e 100%);
}

.badge-success {
    background: linear-gradient(135deg, #4cc9f0 0%, #4895ef 100%);
}

.table-container {
    background: white;
    border-radius: 12px;
    border: 1px solid #eaeefa;
    overflow: hidden;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
    overflow-x: auto;
}

.reports-table {
    width: 100%;
    border-collapse: collapse;
    min-width: 1000px;
}

.reports-table thead {
    background: linear-gradient(135deg, #f8f9ff 0%, #eef1ff 100%);
}

.reports-table th {
    padding: 18px 20px;
    text-align: left;
    color: #1e3c72;
    font-weight: 600;
    font-size: 0.95rem;
    border-bottom: 2px solid #7209b7;
    white-space: nowrap;
}

.reports-table tbody tr {
    border-bottom: 1px solid #eaeefa;
    transition: all 0.2s ease;
}

.reports-table tbody tr:hover {
    background-color: #f8f9ff;
}

.reports-table td {
    padding: 16px 20px;
    color: #333;
    font-size: 0.95rem;
    vertical-align: top;
}

.codigo-badge {
    background: #eef1ff;
    color: #7209b7;
    padding: 6px 12px;
    border-radius: 6px;
    font-size: 0.85rem;
    font-weight: 600;
    border: 1px solid #e0e4f3;
    font-family: 'Courier New', monospace;
}

.tipo-badge {
    background: #e8f5e8;
    color: #2e7d32;
    padding: 6px 12px;
    border-radius: 6px;
    font-size: 0.85rem;
    font-weight: 500;
    display: inline-block;
}

.estado-badge {
    padding: 6px 12px;
    border-radius: 6px;
    font-size: 0.85rem;
    font-weight: 500;
    display: inline-block;
}

.estado-fallando {
    background: linear-gradient(135deg, #f72585 0%, #b5179e 100%);
    color: white;
}

.estado-reparado {
    background: linear-gradient(135deg, #4cc9f0 0%, #4895ef 100%);
    color: white;
}

.descripcion-text {
    max-width: 300px;
    overflow: hidden;
    text-overflow: ellipsis;
    display: -webkit-box;
    -webkit-line-clamp: 3;
    -webkit-box-orient: vertical;
    line-height: 1.4;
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

/* ===== RESPONSIVIDAD ===== */
@media (max-width: 992px) {
    .form-container {
        max-width: 100%;
    }

    .reports-table {
        min-width: 900px;
    }
}

@media (max-width: 768px) {
    .report-registration {
        padding: 20px;
    }

    .form-header {
        padding: 25px 20px;
    }

    .form-header h2 {
        font-size: 1.6rem;
    }

    .report-form {
        padding: 25px;
    }

    .reports-list-section {
        padding: 0 25px 25px 25px;
    }

    .form-section {
        padding: 20px;
    }

    .list-header {
        flex-direction: column;
        align-items: flex-start;
        gap: 15px;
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

    .reports-table th,
    .reports-table td {
        padding: 14px 16px;
        font-size: 0.9rem;
    }

    .btn-delete {
        padding: 6px 12px;
        font-size: 0.85rem;
    }
}

@media (max-width: 480px) {
    .report-registration {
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

    .report-form {
        padding: 20px;
    }

    .reports-list-section {
        padding: 0 20px 20px 20px;
    }

    .form-section {
        padding: 15px;
    }

    .input-group label {
        font-size: 0.9rem;
    }

    .form-input,
    .form-select,
    .form-textarea {
        padding: 10px 14px;
        font-size: 0.95rem;
    }

    .form-select {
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

    .reports-table th,
    .reports-table td {
        padding: 12px 14px;
        font-size: 0.85rem;
    }

    .codigo-badge,
    .tipo-badge,
    .estado-badge {
        padding: 4px 8px;
        font-size: 0.8rem;
    }
}

@media (max-width: 360px) {
    .input-grid {
        grid-template-columns: 1fr;
    }

    .full-width {
        grid-column: span 1;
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

/* ============================= */
/* CÓDIGO CLICKEABLE DEL REPORTE */
/* ============================= */
.reporte-codigo {
    color: #1e88e5;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.2s ease;
}

.reporte-codigo:hover {
    color: #0d47a1;
    text-decoration: underline;
}

/* ============================= */
/* MODAL OVERLAY */
/* ============================= */
.modal-overlay {
    position: fixed;
    inset: 0;
    background: rgba(0, 0, 0, 0.55);
    backdrop-filter: blur(3px);
    display: flex;
    align-items: center;
    justify-content: center;
    z-index: 9999;
}

/* ============================= */
/* CONTENIDO DEL MODAL */
/* ============================= */
.modal-content {
    background: #ffffff;
    width: 100%;
    max-width: 520px;
    border-radius: 12px;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.3);
    overflow: hidden;
    animation: modalFadeIn 0.25s ease;
}

/* ============================= */
/* HEADER */
/* ============================= */
.modal-header {
    background: #1e88e5;
    color: #ffffff;
    padding: 16px 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.modal-header h3 {
    margin: 0;
    font-size: 1.1rem;
    font-weight: 600;
}

/* BOTÓN CERRAR */
.modal-close {
    background: transparent;
    border: none;
    color: #ffffff;
    font-size: 1.2rem;
    cursor: pointer;
    transition: transform 0.2s ease;
}

.modal-close:hover {
    transform: scale(1.15);
}

/* ============================= */
/* CUERPO */
/* ============================= */
.modal-body {
    padding: 20px;
    font-size: 0.95rem;
    color: #333333;
}

.modal-body p {
    margin: 8px 0;
}

.modal-body strong {
    color: #1e88e5;
}

/* ============================= */
/* FOOTER */
/* ============================= */
.modal-footer {
    padding: 15px 20px;
    display: flex;
    justify-content: flex-end;
    background: #f5f7fa;
    border-top: 1px solid #e0e0e0;
}

/* ============================= */
/* ANIMACIÓN */
/* ============================= */
@keyframes modalFadeIn {
    from {
        opacity: 0;
        transform: scale(0.95);
    }

    to {
        opacity: 1;
        transform: scale(1);
    }
}

.acciones button {
    margin-right: 6px;
    cursor: pointer;
    border: none;
    padding: 6px 8px;
    border-radius: 6px;
}

.btn-pdf {
    background-color: #e53935;
    color: white;
}

.btn-excel {
    background-color: #2e7d32;
    color: white;
}

.btn-delete {
    background-color: #555;
    color: white;
}
</style>