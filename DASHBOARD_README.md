# 🎨 Dashboard Web Profissional - BOTVIX

## ✨ Dashboard Completo e Profissional Criado!

Um dashboard web moderno, completo e robusto para gerenciar todo o sistema BOTVIX.

---

## 🚀 Como Acessar

### 1. Inicie o Sistema
```bash
python main.py
```

### 2. Acesse o Dashboard
Abra no navegador:
```
http://localhost:8000/dashboard
```

Ou simplesmente:
```
http://localhost:8000/
```
(Redireciona automaticamente para o dashboard)

---

## 🎯 Funcionalidades

### 📊 Dashboard Principal
- ✅ **Estatísticas em Tempo Real**
  - Total de usuários
  - Assinaturas ativas
  - Pagamentos aprovados
  - Receita total
  
- ✅ **Gráficos Interativos**
  - Gráfico de pagamentos por período (linha)
  - Gráfico de status de assinaturas (pizza)
  - Atualização automática a cada 30 segundos
  
- ✅ **Atividade Recente**
  - Últimas ações do sistema
  - Logs em tempo real
  - Notificações

### 👥 Gerenciamento de Usuários
- ✅ Lista completa de usuários
- ✅ Busca e filtros
- ✅ Visualização de detalhes
- ✅ Status (Ativo/Inativo)

### 💳 Gerenciamento de Assinaturas
- ✅ Lista de todas as assinaturas
- ✅ Filtro por status (Ativa, Vencida, Cancelada)
- ✅ Visualização de detalhes
- ✅ Datas de início e vencimento

### 💰 Gerenciamento de Pagamentos
- ✅ Histórico completo de pagamentos
- ✅ Filtro por status
- ✅ Visualização de TXID
- ✅ Valores e datas

### 📦 Gerenciamento de Conteúdos
- ✅ Lista de conteúdos
- ✅ Upload de novos conteúdos
- ✅ Busca e filtros por categoria
- ✅ Deletar conteúdos
- ✅ Visualização de tamanho e data

### 🏷️ Gerenciamento de Planos
- ✅ Visualização em cards
- ✅ Criar novos planos
- ✅ Editar planos
- ✅ Informações completas

### 📋 Logs do Sistema
- ✅ Visualização de todos os logs
- ✅ Filtro por tipo (info, warning, error, payment)
- ✅ Timestamps
- ✅ Mensagens detalhadas

### ⚙️ Configurações
- ✅ Configurações gerais
- ✅ Valor da assinatura
- ✅ Duração
- ✅ Notificações
- ✅ Status das credenciais

---

## 🎨 Design

### Características
- ✅ **Design Moderno e Profissional**
  - Tema dark elegante
  - Cores vibrantes e contrastantes
  - Animações suaves
  
- ✅ **Totalmente Responsivo**
  - Funciona em desktop, tablet e mobile
  - Menu lateral retrátil em mobile
  - Layout adaptativo

- ✅ **Interface Intuitiva**
  - Navegação fácil
  - Ícones Font Awesome
  - Feedback visual claro

---

## 📁 Estrutura de Arquivos

```
dashboard/
├── index.html          # HTML principal
├── css/
│   └── style.css      # Estilos completos
└── js/
    ├── api.js         # Funções de API
    ├── dashboard.js   # Lógica do dashboard
    └── main.js        # Lógica principal
```

---

## 🔧 Tecnologias Utilizadas

- **HTML5** - Estrutura
- **CSS3** - Estilização moderna
- **JavaScript (ES6+)** - Lógica e interatividade
- **Chart.js** - Gráficos interativos
- **Font Awesome** - Ícones
- **FastAPI** - Backend API

---

## 📊 Gráficos e Visualizações

### Gráfico de Pagamentos
- Tipo: Linha
- Dados: Pagamentos aprovados por dia
- Período: Configurável (7, 30, 90 dias)
- Cores: Gradiente azul

### Gráfico de Assinaturas
- Tipo: Pizza (Doughnut)
- Dados: Status das assinaturas
- Cores: Verde, Laranja, Vermelho, Azul

---

## 🎯 Recursos Avançados

### Auto-refresh
- Dashboard atualiza automaticamente a cada 30 segundos
- Gráficos atualizados em tempo real
- Estatísticas sempre atualizadas

### Modais
- Upload de conteúdos
- Criar planos
- Visualização de detalhes

### Notificações Toast
- Feedback visual para ações
- Tipos: success, error, warning, info
- Auto-dismiss após 3 segundos

### Loading States
- Overlay de carregamento
- Spinner animado
- Feedback durante requisições

---

## 🔐 Segurança

- ✅ Validação de dados
- ✅ Tratamento de erros
- ✅ Sanitização de inputs
- ✅ CORS configurado

---

## 📱 Responsividade

### Desktop (> 768px)
- Sidebar fixa
- Layout em grid
- Tabelas completas

### Mobile (< 768px)
- Menu hambúrguer
- Sidebar retrátil
- Cards empilhados
- Tabelas com scroll horizontal

---

## 🎨 Cores e Tema

### Cores Principais
- **Primary**: #6366f1 (Azul índigo)
- **Success**: #10b981 (Verde)
- **Warning**: #f59e0b (Laranja)
- **Danger**: #ef4444 (Vermelho)
- **Info**: #3b82f6 (Azul)

### Background
- **Primary**: #0f172a (Azul escuro)
- **Secondary**: #1e293b (Azul médio)
- **Card**: #1e293b

---

## 🚀 Melhorias Futuras

- [ ] Autenticação e login
- [ ] Exportação de relatórios (PDF, Excel)
- [ ] Filtros avançados
- [ ] Gráficos adicionais
- [ ] Notificações push
- [ ] Modo claro/escuro
- [ ] Internacionalização

---

## 📝 Notas

1. **API Endpoints**: O dashboard usa os endpoints da API FastAPI
2. **CORS**: Configurado para permitir requisições
3. **Charts**: Usa Chart.js via CDN
4. **Icons**: Usa Font Awesome via CDN

---

## ✅ Tudo Pronto!

O dashboard está **100% funcional** e pronto para uso!

Acesse `http://localhost:8000/dashboard` e comece a gerenciar seu sistema BOTVIX de forma profissional! 🎉
