// API Configuration
const API_BASE_URL = window.location.origin; // Same origin as dashboard

// API Helper Functions
class API {
    static async request(endpoint, options = {}) {
        const url = `${API_BASE_URL}${endpoint}`;
        const defaultOptions = {
            headers: {
                'Content-Type': 'application/json',
            },
        };

        const config = { ...defaultOptions, ...options };
        
        try {
            const response = await fetch(url, config);
            const data = await response.json();
            
            if (!response.ok) {
                throw new Error(data.detail || 'Erro na requisição');
            }
            
            return data;
        } catch (error) {
            console.error('API Error:', error);
            throw error;
        }
    }

    // Stats
    static async getStats() {
        return this.request('/admin/stats');
    }

    // Users
    static async getUsers(skip = 0, limit = 100) {
        return this.request(`/admin/usuarios?skip=${skip}&limit=${limit}`);
    }

    // Assinaturas
    static async getAssinaturas(status = '', skip = 0, limit = 100) {
        const url = status 
            ? `/admin/assinaturas?status=${status}&skip=${skip}&limit=${limit}`
            : `/admin/assinaturas?skip=${skip}&limit=${limit}`;
        return this.request(url);
    }

    // Pagamentos
    static async getPagamentos(status = '', skip = 0, limit = 100) {
        const url = status
            ? `/admin/pagamentos?status=${status}&skip=${skip}&limit=${limit}`
            : `/admin/pagamentos?skip=${skip}&limit=${limit}`;
        return this.request(url);
    }

    // Conteúdos
    static async getConteudos(categoria = '') {
        const url = categoria
            ? `/admin/conteudos?categoria=${categoria}`
            : '/admin/conteudos';
        return this.request(url);
    }

    static async uploadConteudo(formData) {
        return this.request('/admin/conteudos/upload', {
            method: 'POST',
            body: formData,
            headers: {} // Let browser set Content-Type for FormData
        });
    }

    static async deleteConteudo(id) {
        return this.request(`/admin/conteudos/${id}`, {
            method: 'DELETE'
        });
    }

    // Planos
    static async getPlanos() {
        return this.request('/admin/planos');
    }

    static async createPlano(data) {
        return this.request('/admin/planos', {
            method: 'POST',
            body: JSON.stringify(data)
        });
    }

    // Logs
    static async getLogs(tipo = '', skip = 0, limit = 100) {
        const url = tipo
            ? `/admin/logs?tipo=${tipo}&skip=${skip}&limit=${limit}`
            : `/admin/logs?skip=${skip}&limit=${limit}`;
        return this.request(url);
    }

    // Payments Chart Data
    static async getPaymentsChartData(days = 30) {
        return this.request(`/admin/charts/payments?days=${days}`);
    }

    // Subscriptions Chart Data
    static async getSubscriptionsChartData() {
        return this.request('/admin/charts/subscriptions');
    }

    // Recent Activity
    static async getRecentActivity(limit = 10) {
        return this.request(`/admin/activity?limit=${limit}`);
    }

    // Empresa
    static async getEmpresa() {
        return this.request('/admin/empresa');
    }

    static async updateEmpresa(data) {
        return this.request('/admin/empresa', {
            method: 'POST',
            body: data
        });
    }

    // Notificações
    static async enviarNotificacao(formData) {
        return this.request('/admin/notificacoes/enviar', {
            method: 'POST',
            body: formData,
            headers: {} // Let browser set Content-Type for FormData
        });
    }

    // Promoções
    static async enviarPromocao(formData) {
        return this.request('/admin/promocoes/enviar', {
            method: 'POST',
            body: formData,
            headers: {} // Let browser set Content-Type for FormData
        });
    }
}
