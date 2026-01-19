// Dashboard Charts and Stats
let paymentsChart = null;
let subscriptionsChart = null;

// Initialize Dashboard
async function initDashboard() {
    await loadStats();
    await loadCharts();
    await loadRecentActivity();
    
    // Auto-refresh every 30 seconds
    setInterval(async () => {
        await loadStats();
        await loadCharts();
    }, 30000);
}

// Load Statistics
async function loadStats() {
    try {
        showLoading();
        const stats = await API.getStats();
        
        document.getElementById('statUsuarios').textContent = stats.total_usuarios || 0;
        document.getElementById('statAssinaturas').textContent = stats.assinaturas_ativas || 0;
        document.getElementById('statPagamentos').textContent = stats.total_pagamentos || 0;
        
        // Calculate revenue (you might need to add this to API)
        const receita = stats.receita_total || 0;
        document.getElementById('statReceita').textContent = formatCurrency(receita);
        
        hideLoading();
    } catch (error) {
        hideLoading();
        showToast('Erro ao carregar estatísticas', 'error');
        console.error(error);
    }
}

// Load Charts
async function loadCharts() {
    await loadPaymentsChart();
    await loadSubscriptionsChart();
}

// Load Payments Chart
async function loadPaymentsChart() {
    try {
        const days = document.getElementById('chartPeriod')?.value || 30;
        const data = await API.getPaymentsChartData(days);
        
        const ctx = document.getElementById('paymentsChart');
        if (!ctx) return;
        
        if (paymentsChart) {
            paymentsChart.destroy();
        }
        
        paymentsChart = new Chart(ctx, {
            type: 'line',
            data: {
                labels: data.labels || [],
                datasets: [{
                    label: 'Pagamentos',
                    data: data.values || [],
                    borderColor: '#6366f1',
                    backgroundColor: 'rgba(99, 102, 241, 0.1)',
                    tension: 0.4,
                    fill: true
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        ticks: {
                            color: '#94a3b8'
                        },
                        grid: {
                            color: '#334155'
                        }
                    },
                    x: {
                        ticks: {
                            color: '#94a3b8'
                        },
                        grid: {
                            color: '#334155'
                        }
                    }
                }
            }
        });
    } catch (error) {
        console.error('Error loading payments chart:', error);
    }
}

// Load Subscriptions Chart
async function loadSubscriptionsChart() {
    try {
        const data = await API.getSubscriptionsChartData();
        
        const ctx = document.getElementById('subscriptionsChart');
        if (!ctx) return;
        
        if (subscriptionsChart) {
            subscriptionsChart.destroy();
        }
        
        subscriptionsChart = new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: data.labels || [],
                datasets: [{
                    data: data.values || [],
                    backgroundColor: [
                        '#10b981',
                        '#f59e0b',
                        '#ef4444',
                        '#3b82f6'
                    ]
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: {
                            color: '#cbd5e1',
                            padding: 15
                        }
                    }
                }
            }
        });
    } catch (error) {
        console.error('Error loading subscriptions chart:', error);
    }
}

// Load Recent Activity
async function loadRecentActivity() {
    try {
        const activity = await API.getRecentActivity(10);
        const container = document.getElementById('activityList');
        
        if (!container) return;
        
        container.innerHTML = '';
        
        if (!activity || activity.length === 0) {
            container.innerHTML = '<p style="text-align: center; color: #94a3b8; padding: 2rem;">Nenhuma atividade recente</p>';
            return;
        }
        
        activity.forEach(item => {
            const activityItem = createActivityItem(item);
            container.appendChild(activityItem);
        });
    } catch (error) {
        console.error('Error loading recent activity:', error);
    }
}

// Create Activity Item
function createActivityItem(item) {
    const div = document.createElement('div');
    div.className = 'activity-item';
    
    const iconClass = getActivityIcon(item.tipo);
    const iconColor = getActivityColor(item.tipo);
    
    div.innerHTML = `
        <div class="activity-icon" style="background: ${iconColor}20; color: ${iconColor};">
            <i class="${iconClass}"></i>
        </div>
        <div class="activity-content">
            <h4>${item.mensagem || 'Atividade'}</h4>
            <p>${item.tipo || 'info'}</p>
        </div>
        <div class="activity-time">
            ${formatDate(item.data_criacao)}
        </div>
    `;
    
    return div;
}

// Get Activity Icon
function getActivityIcon(tipo) {
    const icons = {
        'payment': 'fas fa-credit-card',
        'user': 'fas fa-user',
        'subscription': 'fas fa-id-card',
        'content': 'fas fa-file',
        'error': 'fas fa-exclamation-circle',
        'info': 'fas fa-info-circle'
    };
    return icons[tipo] || 'fas fa-circle';
}

// Get Activity Color
function getActivityColor(tipo) {
    const colors = {
        'payment': '#10b981',
        'user': '#3b82f6',
        'subscription': '#8b5cf6',
        'content': '#f59e0b',
        'error': '#ef4444',
        'info': '#6366f1'
    };
    return colors[tipo] || '#94a3b8';
}

// Format Currency
function formatCurrency(value) {
    return new Intl.NumberFormat('pt-BR', {
        style: 'currency',
        currency: 'BRL'
    }).format(value);
}

// Format Date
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

// Chart Period Change
document.addEventListener('DOMContentLoaded', () => {
    const chartPeriod = document.getElementById('chartPeriod');
    if (chartPeriod) {
        chartPeriod.addEventListener('change', loadPaymentsChart);
    }
});
