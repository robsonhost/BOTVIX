# 📘 Guia Completo de Configuração - BOTVIX

## 🎯 Visão Geral

Este guia vai te ensinar **passo a passo** como configurar TODAS as credenciais necessárias para o BOTVIX funcionar perfeitamente.

---

## 1️⃣ CONFIGURAR TOKEN DO TELEGRAM

### Passo 1: Criar o Bot
1. Abra o Telegram e procure por **@BotFather**
2. Envie o comando `/newbot`
3. Digite um nome para o bot (ex: "Meu Bot VIP")
4. Digite um username (deve terminar com `bot`, ex: `meubotvip_bot`)
5. **Copie o token** que o BotFather vai te enviar (algo como: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`)

### Passo 2: Obter seu ID do Telegram
1. Procure por **@userinfobot** no Telegram
2. Envie `/start` para ele
3. Ele vai te mostrar seu ID (ex: `123456789`)
4. **Anote esse ID** - você vai precisar para ser administrador

### Passo 3: Criar e Configurar o Grupo VIP
1. Crie um grupo no Telegram (ou use um existente)
2. Adicione o bot que você criou como **ADMINISTRADOR** do grupo
3. Dê permissões ao bot:
   - ✅ Adicionar membros
   - ✅ Remover membros
   - ✅ Banir usuários
4. Para obter o ID do grupo:
   - Adicione **@getidsbot** ao grupo
   - Ele vai mostrar o ID do grupo (ex: `-1001234567890`)
   - **Anote esse ID** (sempre começa com `-100`)

### Passo 4: Adicionar no .env
```env
TELEGRAM_BOT_TOKEN=123456789:ABCdefGHIjklMNOpqrsTUVwxyz
TELEGRAM_ADMIN_IDS=123456789
TELEGRAM_GROUP_VIP_ID=-1001234567890
```

---

## 2️⃣ CONFIGURAR EFIPAY (GERENCIANET)

### Passo 1: Criar Conta
1. Acesse https://gerencianet.com.br
2. Clique em "Criar Conta" ou "Entrar"
3. Complete o cadastro (pode usar CPF ou CNPJ)

### Passo 2: Obter Credenciais da API
1. Faça login no painel
2. Vá em **"Integrações"** > **"API"**
3. Clique em **"Criar Aplicação"**
4. Preencha:
   - Nome: BOTVIX
   - Descrição: Bot de Assinaturas
5. Clique em **"Gerar Credenciais"**
6. Você vai receber:
   - **Client ID** (ex: `Client_Id_abc123...`)
   - **Client Secret** (ex: `Client_Secret_xyz789...`)
7. **Copie e guarde essas credenciais**

### Passo 3: Configurar Chave PIX
1. No painel do Efipay, vá em **"Minha Conta"** > **"Chaves PIX"**
2. Clique em **"Cadastrar Chave PIX"**
3. Escolha o tipo:
   - CPF/CNPJ
   - Email
   - Telefone
   - Chave Aleatória (recomendado)
4. **Copie a chave PIX** criada (ex: `abc12345-6789-0123-4567-890123456789`)

### Passo 4: Configurar Webhook
1. No painel do Efipay, vá em **"Webhooks"**
2. Clique em **"Criar Webhook"**
3. Configure:
   - **URL**: `https://seu-dominio.com/webhooks/efipay`
     - ⚠️ Para testes locais, use ngrok: `https://seu-ngrok.ngrok.io/webhooks/efipay`
   - **Eventos**: Marque `pix.pagamento.recebido`
4. **Copie o Secret do Webhook** (ex: `webhook_secret_abc123`)

### Passo 5: Adicionar no .env
```env
EFIPAY_CLIENT_ID=Client_Id_abc123...
EFIPAY_CLIENT_SECRET=Client_Secret_xyz789...
EFIPAY_SANDBOX=true
EFIPAY_PIX_CHAVE=abc12345-6789-0123-4567-890123456789
EFIPAY_WEBHOOK_SECRET=webhook_secret_abc123
```

**⚠️ IMPORTANTE:**
- Use `EFIPAY_SANDBOX=true` para testes
- Mude para `EFIPAY_SANDBOX=false` em produção

---

## 3️⃣ CONFIGURAR BANCO DE DADOS

### Opção A: SQLite (Desenvolvimento/Testes)
```env
DATABASE_URL=sqlite:///./botvix.db
```
✅ Mais fácil para começar
❌ Não recomendado para produção

### Opção B: PostgreSQL (Produção)
1. Instale PostgreSQL no servidor
2. Crie um banco de dados:
```sql
CREATE DATABASE botvix;
CREATE USER botvix_user WITH PASSWORD 'sua_senha_aqui';
GRANT ALL PRIVILEGES ON DATABASE botvix TO botvix_user;
```
3. Configure no .env:
```env
DATABASE_URL=postgresql://botvix_user:sua_senha_aqui@localhost:5432/botvix
```

---

## 4️⃣ CONFIGURAR OUTRAS VARIÁVEIS

### Configurações do Bot
```env
ASSINATURA_VALOR=30.00
ASSINATURA_DIAS=30
NOTIFICAR_DIAS_ANTES=3,1,0
```

### Servidor API
```env
API_HOST=0.0.0.0
API_PORT=8000
API_SECRET_KEY=chave_secreta_aleatoria_aqui_123456
```

---

## 5️⃣ ARQUIVO .env COMPLETO

Crie um arquivo `.env` na raiz do projeto com:

```env
# ============================================
# TELEGRAM
# ============================================
TELEGRAM_BOT_TOKEN=seu_token_do_botfather
TELEGRAM_ADMIN_IDS=seu_id_telegram
TELEGRAM_GROUP_VIP_ID=id_do_grupo_vip

# ============================================
# EFIPAY (GERENCIANET)
# ============================================
EFIPAY_CLIENT_ID=seu_client_id
EFIPAY_CLIENT_SECRET=seu_client_secret
EFIPAY_SANDBOX=true
EFIPAY_PIX_CHAVE=sua_chave_pix
EFIPAY_WEBHOOK_SECRET=seu_webhook_secret

# ============================================
# BANCO DE DADOS
# ============================================
DATABASE_URL=sqlite:///./botvix.db

# ============================================
# SERVIDOR
# ============================================
API_HOST=0.0.0.0
API_PORT=8000
API_SECRET_KEY=chave_secreta_aleatoria

# ============================================
# CONFIGURAÇÕES DO BOT
# ============================================
ASSINATURA_VALOR=30.00
ASSINATURA_DIAS=30
NOTIFICAR_DIAS_ANTES=3,1,0

# ============================================
# AMBIENTE
# ============================================
ENVIRONMENT=development
```

---

## 6️⃣ TESTAR A CONFIGURAÇÃO

### Passo 1: Instalar Dependências
```bash
pip install -r requirements.txt
```

### Passo 2: Inicializar Banco
```bash
python scripts/init_db.py
```

### Passo 3: Executar o Bot
```bash
python main.py
```

### Passo 4: Testar no Telegram
1. Abra o Telegram
2. Procure pelo seu bot (pelo username que você criou)
3. Envie `/start`
4. Você deve receber uma mensagem de boas-vindas

---

## 7️⃣ CONFIGURAR WEBHOOK PARA PRODUÇÃO

### Usando ngrok (Testes Locais)
1. Instale ngrok: https://ngrok.com
2. Execute:
```bash
ngrok http 8000
```
3. Copie a URL (ex: `https://abc123.ngrok.io`)
4. Configure no Efipay:
   - URL: `https://abc123.ngrok.io/webhooks/efipay`

### Para Produção (Servidor Real)
1. Configure um domínio (ex: `botvix.com.br`)
2. Configure SSL/HTTPS (Let's Encrypt)
3. Configure no Efipay:
   - URL: `https://botvix.com.br/webhooks/efipay`

---

## ✅ CHECKLIST DE CONFIGURAÇÃO

Marque cada item conforme for configurando:

- [ ] Token do Telegram obtido do @BotFather
- [ ] ID do Telegram obtido do @userinfobot
- [ ] Grupo VIP criado e bot adicionado como admin
- [ ] ID do grupo VIP obtido do @getidsbot
- [ ] Conta Efipay criada
- [ ] Credenciais da API (Client ID e Secret) obtidas
- [ ] Chave PIX cadastrada no Efipay
- [ ] Webhook configurado no Efipay
- [ ] Arquivo .env criado e preenchido
- [ ] Banco de dados configurado
- [ ] Bot testado e funcionando

---

## 🆘 PROBLEMAS COMUNS

### Bot não responde?
- ✅ Verifique se o token está correto no .env
- ✅ Verifique se o bot está ativo no Telegram
- ✅ Verifique os logs em `logs/botvix_*.log`

### Erro de autenticação Efipay?
- ✅ Verifique se Client ID e Secret estão corretos
- ✅ Verifique se está usando SANDBOX=true para testes
- ✅ Verifique se a chave PIX está cadastrada

### Webhook não funciona?
- ✅ Verifique se a URL está acessível publicamente
- ✅ Use ngrok para testes locais
- ✅ Verifique se o secret está correto
- ✅ Verifique os logs da API

---

## 📞 PRÓXIMOS PASSOS

Depois de configurar tudo:
1. ✅ Teste criar uma assinatura (`/assinar`)
2. ✅ Teste fazer um pagamento PIX
3. ✅ Verifique se o webhook está funcionando
4. ✅ Teste adicionar conteúdo via API
5. ✅ Acesse o painel administrativo

**Tudo pronto! 🎉**
