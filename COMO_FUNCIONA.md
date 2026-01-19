# 🤖 Como o BOTVIX Funciona

## 📱 COMO O BOT FUNCIONA

### 1. Comandos Disponíveis

#### `/start`
- **O que faz**: Primeiro contato com o bot
- **O que acontece**:
  - Bot verifica se você já tem assinatura
  - Se tiver: mostra dias restantes
  - Se não tiver: mostra mensagem de boas-vindas

#### `/assinar`
- **O que faz**: Cria uma cobrança PIX para assinatura
- **O que acontece**:
  1. Bot gera cobrança no Efipay
  2. Bot envia QR Code PIX
  3. Bot envia código PIX (copiar e colar)
  4. Você paga no seu app bancário
  5. Sistema detecta pagamento automaticamente
  6. Assinatura é ativada
  7. Você recebe link para entrar no grupo VIP

#### `/menu`
- **O que faz**: Mostra menu de conteúdos
- **O que acontece**:
  - Bot lista categorias de conteúdos
  - Você escolhe uma categoria
  - Bot lista conteúdos da categoria
  - Você escolhe um conteúdo
  - Bot envia o arquivo

#### `/status`
- **O que faz**: Mostra status da sua assinatura
- **O que acontece**:
  - Bot mostra se está ativa ou vencida
  - Mostra data de vencimento
  - Mostra dias restantes

---

## 🔄 FLUXO COMPLETO DE UMA ASSINATURA

```
1. Usuário envia /start
   ↓
2. Bot verifica: tem assinatura? NÃO
   ↓
3. Usuário envia /assinar
   ↓
4. Bot cria cobrança PIX no Efipay
   ↓
5. Bot envia QR Code + código PIX
   ↓
6. Usuário paga no app bancário
   ↓
7. Efipay detecta pagamento
   ↓
8. Efipay envia webhook para o sistema
   ↓
9. Sistema processa webhook:
   - Marca pagamento como aprovado
   - Cria assinatura (30 dias)
   - Adiciona usuário ao grupo VIP
   - Envia mensagem de confirmação
   ↓
10. Usuário recebe link do grupo VIP
   ↓
11. Usuário entra no grupo
   ↓
12. Usuário pode acessar conteúdos (/menu)
   ↓
13. Sistema verifica vencimento diariamente
   ↓
14. 3 dias antes: Bot envia notificação
   ↓
15. 1 dia antes: Bot envia notificação
   ↓
16. No dia: Bot envia notificação
   ↓
17. Se não renovar: Assinatura vence
   ↓
18. Sistema remove usuário do grupo VIP
   ↓
19. Usuário não consegue mais acessar conteúdos
   ↓
20. Usuário renova: Volta ao passo 3
```

---

## 🎛️ PAINEL ADMINISTRATIVO

### Como Acessar

O painel administrativo é uma **API REST** que você pode acessar de 3 formas:

#### 1. Interface Web (Swagger UI)
Acesse no navegador:
```
http://localhost:8000/docs
```

Você verá uma interface bonita com todos os endpoints disponíveis e pode testar diretamente!

#### 2. Via Código (Python)
```python
import requests

# Estatísticas
response = requests.get("http://localhost:8000/admin/stats")
print(response.json())

# Listar usuários
response = requests.get("http://localhost:8000/admin/usuarios")
print(response.json())
```

#### 3. Via Ferramentas (Postman, Insomnia, etc)
Configure requisições HTTP para os endpoints.

---

### Endpoints Disponíveis

#### 📊 Estatísticas
```
GET /admin/stats
```
Retorna:
- Total de usuários
- Assinaturas ativas
- Total de pagamentos
- Total de conteúdos

#### 👥 Usuários
```
GET /admin/usuarios?skip=0&limit=100
```
Lista todos os usuários

#### 💳 Assinaturas
```
GET /admin/assinaturas?status=ativa
```
Lista assinaturas (pode filtrar por status)

#### 💰 Pagamentos
```
GET /admin/pagamentos?status=aprovado
```
Lista pagamentos (pode filtrar por status)

#### 📦 Conteúdos
```
GET /admin/conteudos
POST /admin/conteudos/upload
DELETE /admin/conteudos/{id}
```

#### 📋 Logs
```
GET /admin/logs?tipo=payment
```
Lista logs do sistema

---

## 🔔 SISTEMA DE NOTIFICAÇÕES

### Notificações Automáticas

O sistema envia notificações automaticamente:

1. **Pagamento Confirmado**
   - Quando: Imediatamente após pagamento
   - Mensagem: "✅ Pagamento confirmado! Sua assinatura foi ativada."

2. **3 Dias Antes do Vencimento**
   - Quando: 3 dias antes de vencer
   - Mensagem: "📅 Sua assinatura vence em 3 dias! Renove agora."

3. **1 Dia Antes do Vencimento**
   - Quando: 1 dia antes de vencer
   - Mensagem: "⚠️ Sua assinatura vence AMANHÃ! Renove agora."

4. **No Dia do Vencimento**
   - Quando: No dia do vencimento
   - Mensagem: "🔴 Sua assinatura vence HOJE! Renove agora."

5. **Assinatura Expirada**
   - Quando: Após vencimento
   - Mensagem: "⚠️ Sua assinatura expirou! Você foi removido do grupo VIP."

---

## 🔐 SEGURANÇA

### Controle de Acesso

- ✅ Apenas assinantes ativos podem acessar conteúdos
- ✅ Apenas administradores podem acessar painel admin
- ✅ Webhooks validados por assinatura
- ✅ Tokens armazenados em variáveis de ambiente

### Logs e Auditoria

Todos os eventos são registrados:
- Criação de assinaturas
- Pagamentos
- Downloads
- Ações administrativas

---

## 📈 ESCALABILIDADE

O sistema está preparado para:
- ✅ Milhares de usuários
- ✅ Milhares de arquivos
- ✅ Múltiplos grupos VIP
- ✅ Múltiplos planos
- ✅ Alta performance

---

## 🎯 DIFERENCIAIS DO BOTVIX

1. **100% Automatizado**
   - Não precisa fazer nada manualmente
   - Tudo acontece automaticamente

2. **Total Controle**
   - Você tem o código
   - Você controla tudo
   - Sem dependência de terceiros

3. **Escalável**
   - Suporta crescimento
   - Preparado para milhares de usuários

4. **Seguro**
   - Validação de webhooks
   - Logs de auditoria
   - Controle de acesso

---

## ❓ PERGUNTAS FREQUENTES

### O bot funciona 24/7?
✅ Sim! O bot fica online 24 horas por dia, 7 dias por semana.

### E se o servidor cair?
⚠️ O bot para de funcionar. Por isso é importante usar um servidor confiável.

### Posso ter múltiplos grupos VIP?
✅ Sim! Você pode configurar múltiplos grupos no futuro.

### Posso mudar o valor da assinatura?
✅ Sim! Basta editar `ASSINATURA_VALOR` no `.env` e reiniciar.

### Os conteúdos são seguros?
✅ Sim! Apenas assinantes ativos podem baixar.

---

**Tudo funcionando perfeitamente! 🚀**
