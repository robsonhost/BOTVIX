// Main Application Logic

// Initialize App
document.addEventListener('DOMContentLoaded', () => {
    initNavigation();
    initModals();
    initForms();
    
    // Load dashboard on start
    if (document.getElementById('page-dashboard')?.classList.contains('active')) {
        initDashboard();
    }
});

// Navigation
function initNavigation() {
    const navItems = document.querySelectorAll('.nav-item');
    const pages = document.querySelectorAll('.page');
    
    navItems.forEach(item => {
        item.addEventListener('click', (e) => {
            e.preventDefault();
            
            const pageId = item.getAttribute('data-page');
            
            // Update active nav
            navItems.forEach(nav => nav.classList.remove('active'));
            item.classList.add('active');
            
            // Show page
            pages.forEach(page => page.classList.remove('active'));
            const targetPage = document.getElementById(`page-${pageId}`);
            if (targetPage) {
                targetPage.classList.add('active');
                
                // Load page data
                loadPageData(pageId);
            }
        });
    });
    
    // Mobile menu toggle
    const menuToggle = document.getElementById('menuToggle');
    if (menuToggle) {
        menuToggle.addEventListener('click', () => {
            document.querySelector('.sidebar')?.classList.toggle('active');
        });
    }
}

// Load Page Data
async function loadPageData(pageId) {
    switch(pageId) {
        case 'dashboard':
            await initDashboard();
            break;
        case 'usuarios':
            await loadUsers();
            break;
        case 'assinaturas':
            await loadAssinaturas();
            break;
        case 'pagamentos':
            await loadPagamentos();
            break;
        case 'conteudos':
            await loadConteudos();
            break;
        case 'planos':
            await loadPlanos();
            break;
        case 'logs':
            await loadLogs();
            break;
        case 'configuracoes':
            loadSettings();
            break;
    }
}

// Load Users
async function loadUsers() {
    try {
        showLoading();
        const users = await API.getUsers();
        const tbody = document.getElementById('usersTableBody');
        
        if (!tbody) return;
        
        tbody.innerHTML = '';
        
        if (!users || users.length === 0) {
            tbody.innerHTML = '<tr><td colspan="8" style="text-align: center; padding: 2rem; color: #94a3b8;">Nenhum usuário encontrado</td></tr>';
            hideLoading();
            return;
        }
        
        users.forEach(user => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td>${user.id}</td>
                <td>${user.nome || '-'}</td>
                <td>${user.telegram_id || '-'}</td>
                <td>${user.whatsapp_numero || '-'}</td>
                <td>${user.assinaturas?.length > 0 ? 'Sim' : 'Não'}</td>
                <td>${formatDate(user.data_cadastro)}</td>
                <td><span class="badge ${user.ativo ? 'badge-success' : 'badge-danger'}">${user.ativo ? 'Ativo' : 'Inativo'}</span></td>
                <td>
                    <button class="btn btn-sm btn-secondary" onclick="viewUser(${user.id})">
                        <i class="fas fa-eye"></i>
                    </button>
                </td>
            `;
            tbody.appendChild(tr);
        });
        
        hideLoading();
    } catch (error) {
        hideLoading();
        showToast('Erro ao carregar usuários', 'error');
        console.error(error);
    }
}

// Load Assinaturas
async function loadAssinaturas() {
    try {
        showLoading();
        const status = document.getElementById('filterAssinaturasStatus')?.value || '';
        const assinaturas = await API.getAssinaturas(status);
        const tbody = document.getElementById('assinaturasTableBody');
        
        if (!tbody) return;
        
        tbody.innerHTML = '';
        
        if (!assinaturas || assinaturas.length === 0) {
            tbody.innerHTML = '<tr><td colspan="7" style="text-align: center; padding: 2rem; color: #94a3b8;">Nenhuma assinatura encontrada</td></tr>';
            hideLoading();
            return;
        }
        
        assinaturas.forEach(assinatura => {
            const tr = document.createElement('tr');
            const statusBadge = getStatusBadge(assinatura.status);
            tr.innerHTML = `
                <td>${assinatura.id}</td>
                <td>${assinatura.usuario?.nome || `ID: ${assinatura.usuario_id}`}</td>
                <td>${assinatura.plano?.nome || '-'}</td>
                <td>${formatDate(assinatura.data_inicio)}</td>
                <td>${formatDate(assinatura.data_vencimento)}</td>
                <td>${statusBadge}</td>
                <td>
                    <button class="btn btn-sm btn-secondary" onclick="viewAssinatura(${assinatura.id})">
                        <i class="fas fa-eye"></i>
                    </button>
                </td>
            `;
            tbody.appendChild(tr);
        });
        
        hideLoading();
    } catch (error) {
        hideLoading();
        showToast('Erro ao carregar assinaturas', 'error');
        console.error(error);
    }
}

// Load Pagamentos
async function loadPagamentos() {
    try {
        showLoading();
        const status = document.getElementById('filterPagamentosStatus')?.value || '';
        const pagamentos = await API.getPagamentos(status);
        const tbody = document.getElementById('pagamentosTableBody');
        
        if (!tbody) return;
        
        tbody.innerHTML = '';
        
        if (!pagamentos || pagamentos.length === 0) {
            tbody.innerHTML = '<tr><td colspan="7" style="text-align: center; padding: 2rem; color: #94a3b8;">Nenhum pagamento encontrado</td></tr>';
            hideLoading();
            return;
        }
        
        pagamentos.forEach(pagamento => {
            const tr = document.createElement('tr');
            const statusBadge = getPaymentStatusBadge(pagamento.status);
            tr.innerHTML = `
                <td>${pagamento.id}</td>
                <td>${pagamento.usuario?.nome || `ID: ${pagamento.usuario_id}`}</td>
                <td>${formatCurrency(pagamento.valor)}</td>
                <td><code style="font-size: 0.75rem;">${pagamento.txid || '-'}</code></td>
                <td>${statusBadge}</td>
                <td>${formatDate(pagamento.data_criacao)}</td>
                <td>
                    <button class="btn btn-sm btn-secondary" onclick="viewPagamento(${pagamento.id})">
                        <i class="fas fa-eye"></i>
                    </button>
                </td>
            `;
            tbody.appendChild(tr);
        });
        
        hideLoading();
    } catch (error) {
        hideLoading();
        showToast('Erro ao carregar pagamentos', 'error');
        console.error(error);
    }
}

// Load Conteudos
async function loadConteudos() {
    try {
        showLoading();
        const conteudos = await API.getConteudos();
        const tbody = document.getElementById('conteudosTableBody');
        
        if (!tbody) return;
        
        tbody.innerHTML = '';
        
        if (!conteudos || conteudos.length === 0) {
            tbody.innerHTML = '<tr><td colspan="7" style="text-align: center; padding: 2rem; color: #94a3b8;">Nenhum conteúdo encontrado</td></tr>';
            hideLoading();
            return;
        }
        
        conteudos.forEach(conteudo => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td>${conteudo.id}</td>
                <td>${conteudo.nome}</td>
                <td>${conteudo.categoria || '-'}</td>
                <td>${formatBytes(conteudo.arquivo_tamanho || 0)}</td>
                <td>${formatDate(conteudo.data_upload)}</td>
                <td><span class="badge ${conteudo.ativo ? 'badge-success' : 'badge-danger'}">${conteudo.ativo ? 'Ativo' : 'Inativo'}</span></td>
                <td>
                    <button class="btn btn-sm btn-danger" onclick="deleteConteudo(${conteudo.id})">
                        <i class="fas fa-trash"></i>
                    </button>
                </td>
            `;
            tbody.appendChild(tr);
        });
        
        hideLoading();
    } catch (error) {
        hideLoading();
        showToast('Erro ao carregar conteúdos', 'error');
        console.error(error);
    }
}

// Load Planos
async function loadPlanos() {
    try {
        showLoading();
        const planos = await API.getPlanos();
        const grid = document.getElementById('planosGrid');
        
        if (!grid) return;
        
        grid.innerHTML = '';
        
        if (!planos || planos.length === 0) {
            grid.innerHTML = '<p style="text-align: center; color: #94a3b8; padding: 2rem;">Nenhum plano encontrado</p>';
            hideLoading();
            return;
        }
        
        planos.forEach(plano => {
            const card = document.createElement('div');
            card.className = 'plano-card';
            card.innerHTML = `
                <div class="plano-card-header">
                    <h3>${plano.nome}</h3>
                    <div class="plano-price">${formatCurrency(plano.valor)}</div>
                </div>
                <div class="plano-card-body">
                    <p>${plano.descricao || 'Sem descrição'}</p>
                    <ul class="plano-features">
                        <li><i class="fas fa-check"></i> Duração: ${plano.dias_duracao} dias</li>
                        <li><i class="fas fa-check"></i> Status: ${plano.ativo ? 'Ativo' : 'Inativo'}</li>
                    </ul>
                </div>
                <div class="plano-card-footer">
                    <button class="btn btn-primary" onclick="editPlano(${plano.id})">
                        <i class="fas fa-edit"></i> Editar
                    </button>
                </div>
            `;
            grid.appendChild(card);
        });
        
        hideLoading();
    } catch (error) {
        hideLoading();
        showToast('Erro ao carregar planos', 'error');
        console.error(error);
    }
}

// Load Logs
async function loadLogs() {
    try {
        showLoading();
        const tipo = document.getElementById('filterLogsTipo')?.value || '';
        const logs = await API.getLogs(tipo);
        const tbody = document.getElementById('logsTableBody');
        
        if (!tbody) return;
        
        tbody.innerHTML = '';
        
        if (!logs || logs.length === 0) {
            tbody.innerHTML = '<tr><td colspan="5" style="text-align: center; padding: 2rem; color: #94a3b8;">Nenhum log encontrado</td></tr>';
            hideLoading();
            return;
        }
        
        logs.forEach(log => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td>${log.id}</td>
                <td><span class="badge badge-${log.tipo}">${log.tipo}</span></td>
                <td>${log.mensagem}</td>
                <td>${log.usuario_id || '-'}</td>
                <td>${formatDate(log.data_criacao)}</td>
            `;
            tbody.appendChild(tr);
        });
        
        hideLoading();
    } catch (error) {
        hideLoading();
        showToast('Erro ao carregar logs', 'error');
        console.error(error);
    }
}

// Modals
function initModals() {
    // Close modal on outside click
    document.querySelectorAll('.modal').forEach(modal => {
        modal.addEventListener('click', (e) => {
            if (e.target === modal) {
                closeModal(modal.id);
            }
        });
    });
}

function showModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.classList.add('active');
    }
}

function closeModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.classList.remove('active');
    }
}

// Forms
function initForms() {
    // Upload Form
    const uploadForm = document.getElementById('uploadForm');
    if (uploadForm) {
        uploadForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const formData = new FormData();
            formData.append('file', document.getElementById('conteudoArquivo').files[0]);
            formData.append('nome', document.getElementById('conteudoNome').value);
            formData.append('descricao', document.getElementById('conteudoDescricao').value);
            formData.append('categoria', document.getElementById('conteudoCategoria').value);
            
            try {
                showLoading();
                await API.uploadConteudo(formData);
                showToast('Conteúdo enviado com sucesso!', 'success');
                closeModal('uploadModal');
                uploadForm.reset();
                await loadConteudos();
            } catch (error) {
                showToast('Erro ao enviar conteúdo', 'error');
            } finally {
                hideLoading();
            }
        });
    }
    
    // Plano Form
    const planoForm = document.getElementById('planoForm');
    if (planoForm) {
        planoForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const data = {
                nome: document.getElementById('planoNome').value,
                descricao: document.getElementById('planoDescricao').value,
                valor: parseFloat(document.getElementById('planoValor').value),
                dias_duracao: parseInt(document.getElementById('planoDias').value)
            };
            
            try {
                showLoading();
                await API.createPlano(data);
                showToast('Plano criado com sucesso!', 'success');
                closeModal('addPlanoModal');
                planoForm.reset();
                await loadPlanos();
            } catch (error) {
                showToast('Erro ao criar plano', 'error');
            } finally {
                hideLoading();
            }
        });
    }
}

// Utility Functions
function showLoading() {
    document.getElementById('loadingOverlay')?.classList.add('active');
}

function hideLoading() {
    document.getElementById('loadingOverlay')?.classList.remove('active');
}

function showToast(message, type = 'info') {
    const container = document.getElementById('toastContainer');
    if (!container) return;
    
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    toast.textContent = message;
    
    container.appendChild(toast);
    
    setTimeout(() => {
        toast.remove();
    }, 3000);
}

function getStatusBadge(status) {
    const badges = {
        'ativa': '<span class="badge badge-success">Ativa</span>',
        'vencida': '<span class="badge badge-danger">Vencida</span>',
        'cancelada': '<span class="badge badge-secondary">Cancelada</span>',
        'pendente': '<span class="badge badge-warning">Pendente</span>'
    };
    return badges[status] || `<span class="badge badge-secondary">${status}</span>`;
}

function getPaymentStatusBadge(status) {
    const badges = {
        'aprovado': '<span class="badge badge-success">Aprovado</span>',
        'pendente': '<span class="badge badge-warning">Pendente</span>',
        'recusado': '<span class="badge badge-danger">Recusado</span>',
        'cancelado': '<span class="badge badge-secondary">Cancelado</span>'
    };
    return badges[status] || `<span class="badge badge-secondary">${status}</span>`;
}

function formatBytes(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}

// Action Functions
function showUploadModal() {
    showModal('uploadModal');
}

function showAddPlanoModal() {
    showModal('addPlanoModal');
}

async function deleteConteudo(id) {
    if (!confirm('Tem certeza que deseja deletar este conteúdo?')) return;
    
    try {
        showLoading();
        await API.deleteConteudo(id);
        showToast('Conteúdo deletado com sucesso!', 'success');
        await loadConteudos();
    } catch (error) {
        showToast('Erro ao deletar conteúdo', 'error');
    } finally {
        hideLoading();
    }
}

function viewUser(id) {
    showToast(`Visualizando usuário ${id}`, 'info');
    // Implementar modal de visualização
}

function viewAssinatura(id) {
    showToast(`Visualizando assinatura ${id}`, 'info');
    // Implementar modal de visualização
}

function viewPagamento(id) {
    showToast(`Visualizando pagamento ${id}`, 'info');
    // Implementar modal de visualização
}

function editPlano(id) {
    showToast(`Editando plano ${id}`, 'info');
    // Implementar modal de edição
}

function logout() {
    if (confirm('Deseja realmente sair?')) {
        window.location.href = '/';
    }
}

async function loadSettings() {
    try {
        // Carregar dados da empresa
        const empresa = await API.request('/admin/empresa');
        if (empresa) {
            document.getElementById('empresaNome').value = empresa.nome || '';
            document.getElementById('empresaSuporte').value = empresa.suporte_whatsapp || '';
            document.getElementById('empresaEmail').value = empresa.email || '';
            document.getElementById('empresaSite').value = empresa.site || '';
        }
        
        // Carregar configurações gerais
        // Você pode adicionar endpoint para isso ou usar valores padrão
    } catch (error) {
        console.error('Erro ao carregar configurações:', error);
    }
}

function filterUsers() {
    // Implementar filtro de usuários
    loadUsers();
}

function filterConteudos() {
    // Implementar filtro de conteúdos
    loadConteudos();
}

// Format functions (from dashboard.js)
function formatCurrency(value) {
    return new Intl.NumberFormat('pt-BR', {
        style: 'currency',
        currency: 'BRL'
    }).format(value);
}

function formatDate(dateString) {
    if (!dateString) return '';
    
    const date = new Date(dateString);
    const now = new Date();
    const diff = now - date;
    const minutes = Math.floor(diff / 60000);
    const hours = Math.floor(diff / 3600000);
    const days = Math.floor(diff / 86400000);
    
    if (minutes < 1) return 'Agora';
    if (minutes < 60) return `${minutes}m atrás`;
    if (hours < 24) return `${hours}h atrás`;
    if (days < 7) return `${days}d atrás`;
    
    return date.toLocaleDateString('pt-BR', {
        day: '2-digit',
        month: '2-digit',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}
