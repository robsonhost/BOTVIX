# 📘 Guia Completo de Instalação e Configuração - BOTVIX

## 🎯 Guia Passo a Passo para Ubuntu 20.04 / 22.04

Este guia vai te ensinar **TUDO** que você precisa saber para instalar e configurar o BOTVIX em um servidor Ubuntu.

---

## 📋 ÍNDICE

1. [Pré-requisitos](#1-pré-requisitos)
2. [Instalação no Servidor Ubuntu](#2-instalação-no-servidor-ubuntu)
3. [Configuração do Banco de Dados](#3-configuração-do-banco-de-dados)
4. [Configuração do Telegram](#4-configuração-do-telegram)
5. [Configuração do Efipay](#5-configuração-do-efipay)
6. [Configuração do WhatsApp](#6-configuração-do-whatsapp)
7. [Configuração do Sistema](#7-configuração-do-sistema)
8. [Inicialização do Sistema](#8-inicialização-do-sistema)
9. [Acesso ao Painel Administrativo](#9-acesso-ao-painel-administrativo)
10. [Configuração de Produção](#10-configuração-de-produção)
11. [Troubleshooting](#11-troubleshooting)

---

## 1. PRÉ-REQUISITOS

### O que você precisa:

- ✅ Servidor Ubuntu 20.04 ou 22.04
- ✅ Acesso root ou usuário com sudo
- ✅ Conexão com internet
- ✅ Conta no Efipay (GerenciaNet)
- ✅ Bot do Telegram criado
- ✅ API de WhatsApp (já configurada)

---

## 2. INSTALAÇÃO NO SERVIDOR UBUNTU

### Passo 1: Conectar ao Servidor

```bash
# Conecte via SSH
ssh usuario@seu-servidor-ip
```

### Passo 2: Atualizar Sistema

```bash
# Atualizar lista de pacotes
sudo apt update

# Atualizar sistema
sudo apt upgrade -y

# Reiniciar se necessário
sudo reboot
```

### Passo 3: Instalar Python 3.10+

```bash
# Verificar versão do Python
python3 --version

# Se não tiver Python 3.10+, instalar:
sudo apt install software-properties-common -y
sudo add-apt-repository ppa:deadsnakes/ppa -y
sudo apt update
sudo apt install python3.10 python3.10-venv python3.10-dev -y

# Instalar pip
sudo apt install python3-pip -y

# Verificar instalação
python3.10 --version
pip3 --version
```

### Passo 4: Instalar PostgreSQL (Recomendado para Produção)

```bash
# Instalar PostgreSQL
sudo apt install postgresql postgresql-contrib -y

# Iniciar serviço
sudo systemctl start postgresql
sudo systemctl enable postgresql

# Verificar status
sudo systemctl status postgresql
```

### Passo 5: Configurar PostgreSQL

```bash
# Acessar PostgreSQL como usuário postgres
sudo -u postgres psql

# Dentro do PostgreSQL, execute:
CREATE DATABASE botvix;
CREATE USER botvix_user WITH PASSWORD 'sua_senha_segura_aqui';
GRANT ALL PRIVILEGES ON DATABASE botvix TO botvix_user;
ALTER USER botvix_user CREATEDB;
\q
```

**⚠️ IMPORTANTE:** Anote a senha que você criou! Você vai precisar dela.

### Passo 6: Instalar Git

```bash
sudo apt install git -y
```

### Passo 7: Clonar/Transferir Projeto

**Opção A: Se tiver repositório Git**
```bash
cd /opt
sudo git clone https://seu-repositorio.com/botvix.git
sudo chown -R $USER:$USER botvix
cd botvix
```

**Opção B: Transferir arquivos via SCP**
```bash
# No seu computador local:
scp -r BOTVIX usuario@seu-servidor:/opt/

# No servidor:
cd /opt/BOTVIX
```

**Opção C: Criar diretório e copiar arquivos**
```bash
sudo mkdir -p /opt/botvix
sudo chown -R $USER:$USER /opt/botvix
cd /opt/botvix
# Copie todos os arquivos do projeto aqui
```

### Passo 8: Criar Ambiente Virtual

```bash
# Criar ambiente virtual
python3.10 -m venv venv

# Ativar ambiente virtual
source venv/bin/activate

# Verificar (deve mostrar o caminho do venv)
which python
```

### Passo 9: Instalar Dependências

```bash
# Atualizar pip
pip install --upgrade pip

# Instalar dependências
pip install -r requirements.txt
```

**Se houver erros:**
```bash
# Instalar dependências do sistema
sudo apt install build-essential libpq-dev python3-dev -y
pip install -r requirements.txt
```

---

## 3. CONFIGURAÇÃO DO BANCO DE DADOS

### Passo 1: Criar Arquivo .env

```bash
# Criar arquivo .env
nano .env
```

### Passo 2: Configurar Banco de Dados no .env

**Para PostgreSQL (Produção):**
```env
DATABASE_URL=postgresql://botvix_user:sua_senha_segura_aqui@localhost:5432/botvix
```

**Para SQLite (Desenvolvimento/Teste):**
```env
DATABASE_URL=sqlite:///./botvix.db
```

### Passo 3: Inicializar Banco de Dados

```bash
# Certifique-se que o ambiente virtual está ativado
source venv/bin/activate

# Inicializar banco de dados
python scripts/init_db.py
```

**Saída esperada:**
```
Inicializando banco de dados...
Banco de dados inicializado
Criando plano padrão...
Plano padrão criado: Plano Mensal - R$ 30.00
Inicialização concluída!
```

---

## 4. CONFIGURAÇÃO DO TELEGRAM

### Passo 1: Criar Bot no Telegram

1. Abra o Telegram
2. Procure por **@BotFather**
3. Envie `/newbot`
4. Digite um nome para o bot (ex: "Meu Bot VIP")
5. Digite um username (deve terminar com `bot`, ex: `meubotvip_bot`)
6. **Copie o token** que o BotFather enviar

**Exemplo de token:**
```
123456789:ABCdefGHIjklMNOpqrsTUVwxyz
```

### Passo 2: Obter seu ID do Telegram

1. Procure por **@userinfobot** no Telegram
2. Envie `/start`
3. Ele vai mostrar seu ID (ex: `123456789`)
4. **Anote esse ID** - você vai precisar para ser administrador

### Passo 3: Criar Grupo VIP

1. Crie um grupo no Telegram
2. Adicione o bot que você criou como **ADMINISTRADOR**
3. Dê permissões ao bot:
   - ✅ Adicionar membros
   - ✅ Remover membros
   - ✅ Banir usuários
   - ✅ Gerenciar mensagens

### Passo 4: Obter ID do Grupo VIP

**Método 1: Usando @getidsbot**
1. Adicione **@getidsbot** ao grupo
2. Ele vai mostrar o ID do grupo (ex: `-1001234567890`)
3. **Anote esse ID** (sempre começa com `-100`)

**Método 2: Usando @RawDataBot**
1. Adicione **@RawDataBot** ao grupo
2. Envie `/start` para ele
3. Ele vai mostrar informações do grupo, incluindo o ID

**Método 3: Via API do Telegram**
1. Acesse: `https://api.telegram.org/bot<SEU_TOKEN>/getUpdates`
2. Envie uma mensagem no grupo
3. Procure por `"chat":{"id":-100...}` no JSON retornado

### Passo 5: Adicionar no .env

```bash
nano .env
```

Adicione:
```env
# Telegram
TELEGRAM_BOT_TOKEN=123456789:ABCdefGHIjklMNOpqrsTUVwxyz
TELEGRAM_ADMIN_IDS=123456789
TELEGRAM_GROUP_VIP_ID=-1001234567890
```

**Salve:** `Ctrl + O`, `Enter`, `Ctrl + X`

---

## 5. CONFIGURAÇÃO DO EFIPAY

### Passo 1: Criar Conta no Efipay

1. Acesse https://gerencianet.com.br
2. Clique em "Criar Conta" ou "Entrar"
3. Complete o cadastro (CPF ou CNPJ)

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
4. **Copie a chave PIX** criada

### Passo 4: Configurar Webhook

**Para Testes Locais (usando ngrok):**

1. Instale ngrok no seu computador: https://ngrok.com
2. Execute no seu computador:
   ```bash
   ngrok http 8000
   ```
3. Copie a URL HTTPS (ex: `https://abc123.ngrok.io`)
4. No painel do Efipay:
   - Vá em **"Webhooks"**
   - Clique em **"Criar Webhook"**
   - **URL**: `https://abc123.ngrok.io/webhooks/efipay`
   - **Eventos**: Marque `pix.pagamento.recebido`
   - **Copie o Secret do Webhook**

**Para Produção (com domínio):**

1. Configure domínio apontando para seu servidor
2. Configure SSL (veja seção 10)
3. No painel do Efipay:
   - **URL**: `https://seu-dominio.com/webhooks/efipay`
   - **Eventos**: Marque `pix.pagamento.recebido`
   - **Copie o Secret do Webhook`

### Passo 5: Adicionar no .env

```bash
nano .env
```

Adicione:
```env
# Efipay
EFIPAY_CLIENT_ID=Client_Id_abc123...
EFIPAY_CLIENT_SECRET=Client_Secret_xyz789...
EFIPAY_SANDBOX=true
EFIPAY_PIX_CHAVE=sua_chave_pix_aqui
EFIPAY_WEBHOOK_SECRET=seu_webhook_secret_aqui
```

**⚠️ IMPORTANTE:**
- Use `EFIPAY_SANDBOX=true` para testes
- Mude para `EFIPAY_SANDBOX=false` em produção

---

## 6. CONFIGURAÇÃO DO WHATSAPP

### Passo 1: Obter Credenciais da API

Você já tem:
- **Nome da Conexão:** `AbC78916d4b2b5a2ab99ac764fe80ea36292ca`
- **Token:** `fa070595a73f2eb60d6824ab6d5245da`
- **URL:** `https://bet.robsonhost.com.br/webservice/`

### Passo 2: Obter Link do Grupo WhatsApp VIP

1. Crie um grupo no WhatsApp
2. Vá em "Informações do Grupo" > "Adicionar Participante" > "Link do Grupo"
3. Copie o link (ex: `https://chat.whatsapp.com/ABC123...`)

### Passo 3: Adicionar no .env

```bash
nano .env
```

Adicione:
```env
# WhatsApp
WHATSAPP_ENABLED=true
WHATSAPP_API_URL=https://bet.robsonhost.com.br/webservice/
WHATSAPP_API_NAME=AbC78916d4b2b5a2ab99ac764fe80ea36292ca
WHATSAPP_API_TOKEN=fa070595a73f2eb60d6824ab6d5245da
WHATSAPP_GROUP_VIP_ID=https://chat.whatsapp.com/SEU_LINK_AQUI
```

---

## 7. CONFIGURAÇÃO DO SISTEMA

### Passo 1: Configurar Dados da Empresa

```bash
nano .env
```

Adicione:
```env
# Dados da Empresa
EMPRESA_NOME=BOTVIX
EMPRESA_SUPORTE_WHATSAPP=5511999999999
EMPRESA_EMAIL=contato@empresa.com
EMPRESA_SITE=https://www.empresa.com
```

### Passo 2: Configurar Outras Variáveis

```env
# Servidor
API_HOST=0.0.0.0
API_PORT=8000
API_SECRET_KEY=chave_secreta_aleatoria_aqui_123456

# Configurações do Bot
ASSINATURA_VALOR=30.00
ASSINATURA_DIAS=30
NOTIFICAR_DIAS_ANTES=3,1,0

# Ambiente
ENVIRONMENT=production
```

### Passo 3: Arquivo .env Completo

```env
# ============================================
# TELEGRAM
# ============================================
TELEGRAM_BOT_TOKEN=seu_token_do_botfather
TELEGRAM_ADMIN_IDS=seu_id_telegram
TELEGRAM_GROUP_VIP_ID=id_do_grupo_vip

# ============================================
# WHATSAPP
# ============================================
WHATSAPP_ENABLED=true
WHATSAPP_API_URL=https://bet.robsonhost.com.br/webservice/
WHATSAPP_API_NAME=AbC78916d4b2b5a2ab99ac764fe80ea36292ca
WHATSAPP_API_TOKEN=fa070595a73f2eb60d6824ab6d5245da
WHATSAPP_GROUP_VIP_ID=https://chat.whatsapp.com/SEU_LINK

# ============================================
# EFIPAY
# ============================================
EFIPAY_CLIENT_ID=seu_client_id
EFIPAY_CLIENT_SECRET=seu_client_secret
EFIPAY_SANDBOX=true
EFIPAY_PIX_CHAVE=sua_chave_pix
EFIPAY_WEBHOOK_SECRET=seu_webhook_secret

# ============================================
# BANCO DE DADOS
# ============================================
DATABASE_URL=postgresql://botvix_user:senha@localhost:5432/botvix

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
# DADOS DA EMPRESA
# ============================================
EMPRESA_NOME=BOTVIX
EMPRESA_SUPORTE_WHATSAPP=5511999999999
EMPRESA_EMAIL=contato@empresa.com
EMPRESA_SITE=https://www.empresa.com

# ============================================
# AMBIENTE
# ============================================
ENVIRONMENT=production
```

---

## 8. INICIALIZAÇÃO DO SISTEMA

### Passo 1: Testar Configuração

```bash
# Certifique-se que o ambiente virtual está ativado
source venv/bin/activate

# Testar se tudo está configurado
python -c "from config import settings; print('Configuração OK!')"
```

### Passo 2: Executar Sistema (Teste)

```bash
# Executar diretamente (para testes)
python main.py
```

**Você deve ver:**
```
==================================================
BOTVIX - Sistema de Assinaturas
==================================================
Inicializando banco de dados...
Banco de dados inicializado
Jobs automáticos iniciados
API iniciada em http://0.0.0.0:8000
Iniciando bot Telegram...
Bot Telegram iniciado com sucesso!
```

**Pressione `Ctrl + C` para parar**

### Passo 3: Criar Serviço Systemd (Produção)

```bash
# Criar arquivo de serviço
sudo nano /etc/systemd/system/botvix.service
```

Cole o seguinte conteúdo:

```ini
[Unit]
Description=BOTVIX - Bot de Assinaturas Telegram
After=network.target postgresql.service

[Service]
Type=simple
User=seu_usuario
WorkingDirectory=/opt/botvix
Environment="PATH=/opt/botvix/venv/bin"
ExecStart=/opt/botvix/venv/bin/python /opt/botvix/main.py
Restart=always
RestartSec=10
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
```

**Descobrir valores:**
```bash
# Descobrir seu usuário
whoami

# Descobrir caminho do projeto
pwd
```

**Exemplo real:**
```ini
[Unit]
Description=BOTVIX - Bot de Assinaturas Telegram
After=network.target postgresql.service

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/opt/botvix
Environment="PATH=/opt/botvix/venv/bin"
ExecStart=/opt/botvix/venv/bin/python /opt/botvix/main.py
Restart=always
RestartSec=10
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
```

**Substitua:**
- `ubuntu` pelo seu usuário (use `whoami` para descobrir)
- `/opt/botvix` pelo caminho do seu projeto (use `pwd` para descobrir)

### Passo 4: Ativar e Iniciar Serviço

```bash
# Recarregar systemd
sudo systemctl daemon-reload

# Habilitar serviço (inicia automaticamente no boot)
sudo systemctl enable botvix

# Iniciar serviço
sudo systemctl start botvix

# Verificar status
sudo systemctl status botvix

# Ver logs
sudo journalctl -u botvix -f
```

---

## 9. ACESSO AO PAINEL ADMINISTRATIVO

### Passo 1: Verificar se API está Rodando

```bash
# Verificar se a porta 8000 está aberta
sudo netstat -tlnp | grep 8000

# Ou
sudo ss -tlnp | grep 8000
```

### Passo 2: Configurar Firewall (UFW)

```bash
# Instalar UFW (se não tiver)
sudo apt install ufw -y

# Permitir porta 8000
sudo ufw allow 8000/tcp

# Permitir SSH (importante!)
sudo ufw allow 22/tcp

# Ativar firewall
sudo ufw enable

# Verificar status
sudo ufw status
```

### Passo 3: Acessar Painel

**Opção A: Acesso Direto (IP do Servidor)**
```
http://seu-ip-servidor:8000/dashboard
```

**Opção B: Com Domínio (Recomendado)**
```
http://seu-dominio.com:8000/dashboard
```

**Opção C: Com Nginx (Recomendado para Produção)**
Veja seção 10

### Passo 4: Credenciais do Painel

**⚠️ IMPORTANTE:** O painel **NÃO TEM** sistema de login ainda.

**Acesso:**
- Qualquer pessoa com acesso à URL pode acessar
- Em produção, configure Nginx com autenticação ou IP whitelist

**Configurar Autenticação Básica no Nginx (Recomendado):**

```bash
# Instalar apache2-utils
sudo apt install apache2-utils -y

# Criar arquivo de senha
sudo htpasswd -c /etc/nginx/.htpasswd admin

# Digite a senha quando solicitado
# Para adicionar mais usuários (sem -c):
# sudo htpasswd /etc/nginx/.htpasswd usuario2
```

Depois, edite a configuração do Nginx (veja seção 10) e adicione antes do `location /`:
```nginx
auth_basic "Área Restrita - BOTVIX";
auth_basic_user_file /etc/nginx/.htpasswd;
```

Agora ao acessar o painel, pedirá usuário e senha!

---

## 10. CONFIGURAÇÃO DE PRODUÇÃO

### Passo 1: Instalar Nginx

```bash
sudo apt install nginx -y
sudo systemctl start nginx
sudo systemctl enable nginx
```

### Passo 2: Configurar Nginx como Proxy Reverso

```bash
sudo nano /etc/nginx/sites-available/botvix
```

Cole (substitua `seu-dominio.com` pelo seu domínio):

```nginx
server {
    listen 80;
    server_name seu-dominio.com www.seu-dominio.com;

    # Autenticação básica (opcional mas recomendado)
    auth_basic "Área Restrita - BOTVIX";
    auth_basic_user_file /etc/nginx/.htpasswd;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # Timeouts
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }
}
```

**Criar arquivo de autenticação (opcional):**
```bash
# Instalar ferramenta
sudo apt install apache2-utils -y

# Criar usuário e senha
sudo htpasswd -c /etc/nginx/.htpasswd admin

# Digite a senha quando solicitado
# Para adicionar mais usuários (sem -c):
# sudo htpasswd /etc/nginx/.htpasswd usuario2
```

**Se não quiser autenticação, remova as linhas:**
```nginx
auth_basic "Área Restrita - BOTVIX";
auth_basic_user_file /etc/nginx/.htpasswd;
```

### Passo 3: Ativar Site

```bash
# Criar link simbólico
sudo ln -s /etc/nginx/sites-available/botvix /etc/nginx/sites-enabled/

# Testar configuração
sudo nginx -t

# Recarregar Nginx
sudo systemctl reload nginx
```

### Passo 4: Instalar SSL com Let's Encrypt

```bash
# Instalar Certbot
sudo apt install certbot python3-certbot-nginx -y

# Obter certificado SSL
sudo certbot --nginx -d seu-dominio.com -d www.seu-dominio.com

# Durante a instalação, o Certbot vai:
# 1. Perguntar seu email (para notificações)
# 2. Perguntar se concorda com termos
# 3. Perguntar se quer redirecionar HTTP para HTTPS (escolha 2 - Redirect)

# Renovação automática (já configurado)
sudo certbot renew --dry-run

# Verificar certificados
sudo certbot certificates
```

**Após instalar SSL, o Nginx será atualizado automaticamente para usar HTTPS!**
```

### Passo 5: Atualizar Webhook do Efipay

1. Acesse painel do Efipay
2. Vá em "Webhooks"
3. Atualize URL para: `https://seu-dominio.com/webhooks/efipay`
4. Salve

### Passo 6: Configurar Logs

```bash
# Criar diretório de logs
mkdir -p /opt/botvix/logs

# Verificar permissões
chmod 755 /opt/botvix/logs
```

---

## 11. TROUBLESHOOTING

### Problema: Bot não responde

**Solução:**
```bash
# Verificar se bot está rodando
sudo systemctl status botvix

# Verificar logs
sudo journalctl -u botvix -n 50

# Verificar token no .env
cat .env | grep TELEGRAM_BOT_TOKEN
```

### Problema: Erro de banco de dados

**Solução:**
```bash
# Verificar se PostgreSQL está rodando
sudo systemctl status postgresql

# Verificar conexão
sudo -u postgres psql -c "\l" | grep botvix

# Testar conexão
psql -U botvix_user -d botvix -h localhost
```

### Problema: API não acessível

**Solução:**
```bash
# Verificar se API está rodando
sudo netstat -tlnp | grep 8000

# Verificar firewall
sudo ufw status

# Verificar logs
sudo journalctl -u botvix -n 50
```

### Problema: Webhook não funciona

**Solução:**
```bash
# Verificar se URL está acessível
curl https://seu-dominio.com/webhooks/efipay

# Verificar logs da API
sudo journalctl -u botvix | grep webhook

# Testar webhook manualmente
curl -X POST https://seu-dominio.com/webhooks/efipay \
  -H "Content-Type: application/json" \
  -d '{"test": "data"}'
```

### Problema: WhatsApp não envia

**Solução:**
```bash
# Verificar configuração
cat .env | grep WHATSAPP

# Verificar logs
sudo journalctl -u botvix | grep WhatsApp

# Testar API manualmente
curl "https://bet.robsonhost.com.br/webservice/?name=AbC78916d4b2b5a2ab99ac764fe80ea36292ca&token=fa070595a73f2eb60d6824ab6d5245da&number=27992494563&message=teste"
```

---

## 📋 CHECKLIST FINAL

Marque cada item conforme for completando:

### Instalação
- [ ] Sistema atualizado
- [ ] Python 3.10+ instalado
- [ ] PostgreSQL instalado e configurado
- [ ] Projeto transferido para servidor
- [ ] Ambiente virtual criado
- [ ] Dependências instaladas

### Configuração
- [ ] Banco de dados inicializado
- [ ] Token Telegram configurado
- [ ] ID Telegram obtido
- [ ] Grupo VIP criado
- [ ] ID do grupo obtido
- [ ] Credenciais Efipay obtidas
- [ ] Chave PIX cadastrada
- [ ] Webhook configurado
- [ ] WhatsApp configurado
- [ ] Dados da empresa configurados

### Sistema
- [ ] Arquivo .env completo
- [ ] Sistema testado manualmente
- [ ] Serviço systemd criado
- [ ] Sistema rodando como serviço
- [ ] Firewall configurado
- [ ] Nginx configurado (opcional)
- [ ] SSL configurado (opcional)

### Testes
- [ ] Bot responde no Telegram
- [ ] Painel acessível
- [ ] Webhook funcionando
- [ ] WhatsApp enviando mensagens
- [ ] Pagamento PIX funcionando

---

## 🎯 COMANDOS ÚTEIS

### Gerenciar Serviço
```bash
# Iniciar
sudo systemctl start botvix

# Parar
sudo systemctl stop botvix

# Reiniciar
sudo systemctl restart botvix

# Status
sudo systemctl status botvix

# Ver logs
sudo journalctl -u botvix -f
```

### Gerenciar Banco de Dados
```bash
# Acessar PostgreSQL
sudo -u postgres psql

# Conectar ao banco
psql -U botvix_user -d botvix -h localhost

# Backup
pg_dump -U botvix_user botvix > backup.sql

# Restaurar
psql -U botvix_user botvix < backup.sql
```

### Verificar Sistema
```bash
# Ver processos Python
ps aux | grep python

# Ver portas abertas
sudo netstat -tlnp

# Ver uso de recursos
htop
```

---

## 📞 SUPORTE

### Logs Importantes

```bash
# Logs do sistema
sudo journalctl -u botvix -n 100

# Logs do bot
tail -f /opt/botvix/logs/botvix_*.log

# Logs do Nginx
sudo tail -f /var/log/nginx/error.log
```

### Verificar Configuração

```bash
# Verificar .env (sem mostrar senhas)
cat .env | grep -v "SECRET\|TOKEN\|PASSWORD" | grep -v "^#"

# Testar importações Python
source venv/bin/activate
python -c "from config import settings; print('OK')"
```

---

## ✅ PRONTO!

Seguindo este guia passo a passo, você terá o BOTVIX **100% configurado e funcionando** no seu servidor Ubuntu!

**Próximos passos:**
1. Configure o `.env` com todas as credenciais
2. Inicialize o banco de dados
3. Inicie o serviço
4. Acesse o painel
5. Comece a usar!

**Boa sorte! 🚀**
