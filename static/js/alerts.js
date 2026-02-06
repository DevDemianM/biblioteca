class AlertManager {
    constructor() {
        this.container = document.getElementById('alertContainer');
        this.alerts = [];
    }

    /**
     * Mostrar alerta de éxito
     * @param {string} title - Título de la alerta
     * @param {string} message - Mensaje de la alerta
     * @param {number} duration - Duración en ms (default: 5000)
     */
    success(title = 'Éxito', message = '', duration = 5000) {
        this._show('success', '✓', title, message, duration);
    }

    /**
     * Mostrar alerta de error
     * @param {string} title - Título de la alerta
     * @param {string} message - Mensaje de la alerta
     * @param {number} duration - Duración en ms (default: 7000)
     */
    error(title = 'Error', message = '', duration = 7000) {
        this._show('error', '✕', title, message, duration);
    }

    /**
     * Mostrar alerta de advertencia
     * @param {string} title - Título de la alerta
     * @param {string} message - Mensaje de la alerta
     * @param {number} duration - Duración en ms (default: 5000)
     */
    warning(title = 'Advertencia', message = '', duration = 5000) {
        this._show('warning', '⚠', title, message, duration);
    }

    /**
     * Mostrar alerta informativa
     * @param {string} title - Título de la alerta
     * @param {string} message - Mensaje de la alerta
     * @param {number} duration - Duración en ms (default: 5000)
     */
    info(title = 'Información', message = '', duration = 5000) {
        this._show('info', 'ℹ', title, message, duration);
    }

    /**
     * Método privado para mostrar la alerta
     */
    _show(type, icon, title, message, duration) {
        const alertDiv = document.createElement('div');
        alertDiv.className = `alert alert-${type}`;
        
        alertDiv.innerHTML = `
            <div class="alert-icon">${icon}</div>
            <div class="alert-content">
                <div class="alert-title">${title}</div>
                <div class="alert-message">${message}</div>
            </div>
        `;

        this.container.appendChild(alertDiv);
        this.alerts.push(alertDiv);

        // Auto remove después de duration
        if (duration > 0) {
            setTimeout(() => {
                this._removeAlert(alertDiv);
            }, duration);
        }

        return alertDiv;
    }

    /**
     * Remover alerta con animación
     */
    _removeAlert(alertDiv) {
        alertDiv.classList.add('removing');
        setTimeout(() => {
            alertDiv.remove();
            this.alerts = this.alerts.filter(a => a !== alertDiv);
        }, 300);
    }

    /**
     * Remover todas las alertas
     */
    clearAll() {
        this.alerts.forEach(alert => {
            this._removeAlert(alert);
        });
    }
}

// Instancia global
const Alert = new AlertManager();