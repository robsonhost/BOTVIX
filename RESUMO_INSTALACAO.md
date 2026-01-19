# 📋 Resumo de Instalação - BOTVIX

## 🎯 Checklist Rápido

### ✅ Pré-requisitos
- [ ] Servidor Ubuntu 20.04/22.04
- [ ] Acesso SSH
- [ ] Conta Efipay
- [ ] Bot Telegram criado
- [ ] API WhatsApp configurada

### ✅ Instalação
```bash
# 1. Atualizar sistema
sudo apt update && sudo apt upgrade -y

# 2. Instalar dependências
sudo apt install python3.10 python3.10-venv python3-pip postgresql postgresql-contrib git -y

# 3. Configurar PostgreSQL
sudo -u postgres psql
CREATE DATABASE botvix;
CREATE USER botvix_user WITH PASSWORD 'senha';
GRANT ALL PRIVILEGES ON DATABASE botvix TO botvix_user;
\q

# 4. Transferir projeto para /opt/botvix
cd /opt/botvix

# 5. Criar venv e instalar
python3.10 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 6. Configurar .env (veja exemplo abaixo)
nano .env

# 7. Inicializar banco
python scripts/init_db.py

# 8. Criar serviço systemd
sudo nano /etc/systemd/system/botvix.service
# (cole conteúdo do EXEMPLO_SERVICO_SYSTEMD.md)

# 9. Iniciar serviço
sudo systemctl daemon-reload
sudo systemctl enable botvix
sudo systemctl start botvix

# 10. Verificar
sudo systemctl status botvix
```

### ✅ Configuração .env Mínima

```env
# Telegram
TELEGRAM_BOT_TOKEN=seu_token
TELEGRAM_ADMIN_IDS=seu_id
TELEGRAM_GROUP_VIP_ID=id_grupo

# WhatsApp
WHATSAPP_ENABLED=true
WHATSAPP_API_URL=https://bet.robsonhost.com.br/webservice/
WHATSAPP_API_NAME=AbC78916d4b2b5a2ab99ac764fe80ea36292ca
WHATSAPP_API_TOKEN=fa070595a73f2eb60d6824ab6d5245da
WHATSAPP_GROUP_VIP_ID=link_grupo

# Efipay
EFIPAY_CLIENT_ID=seu_client_id
EFIPAY_CLIENT_SECRET=seu_client_secret
EFIPAY_SANDBOX=true
EFIPAY_PIX_CHAVE=sua_chave
EFIPAY_WEBHOOK_SECRET=seu_secret

# Banco
DATABASE_URL=postgresql://botvix_user:senha@localhost:5432/botvix

# Servidor
API_HOST=0.0.0.0
API_PORT=8000

# Empresa
EMPRESA_NOME=BOTVIX
EMPRESA_SUPORTE_WHATSAPP=5511999999999
```

### ✅ Acesso

**Painel:** `http://seu-ip:8000/dashboard`

**Comandos úteis:**
```bash
# Ver status
sudo systemctl status botvix

# Ver logs
sudo journalctl -u botvix -f

# Reiniciar
sudo systemctl restart botvix
```

### 📚 Documentação Completa

- **GUIA_INSTALACAO_COMPLETO.md** - Guia completo passo a passo
- **GUIA_RAPIDO_UBUNTU.md** - Instalação rápida
- **COMANDOS_ESSENCIAIS.md** - Referência de comandos
- **EXEMPLO_SERVICO_SYSTEMD.md** - Arquivo de serviço
