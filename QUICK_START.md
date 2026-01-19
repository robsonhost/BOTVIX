# ⚡ Quick Start - BOTVIX

## 🚀 Início Rápido (5 minutos)

### 1. Instalar Dependências
```bash
pip install -r requirements.txt
```

### 2. Configurar .env
Crie um arquivo `.env` na raiz com:

```env
# Telegram
TELEGRAM_BOT_TOKEN=seu_token_aqui
TELEGRAM_ADMIN_IDS=123456789
TELEGRAM_GROUP_VIP_ID=-1001234567890

# Efipay
EFIPAY_CLIENT_ID=seu_client_id
EFIPAY_CLIENT_SECRET=seu_client_secret
EFIPAY_SANDBOX=true
EFIPAY_PIX_CHAVE=sua_chave_pix
EFIPAY_WEBHOOK_SECRET=seu_secret

# Banco (SQLite para teste)
DATABASE_URL=sqlite:///./botvix.db

# Outros
ASSINATURA_VALOR=30.00
ASSINATURA_DIAS=30
```

### 3. Inicializar Banco
```bash
python scripts/init_db.py
```

### 4. Executar
```bash
python main.py
```

### 5. Testar
- Abra o Telegram
- Envie `/start` para o bot
- Teste `/assinar` para criar uma cobrança

## 📍 URLs Importantes

- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## ⚠️ Antes de Produção

1. Configure PostgreSQL (não use SQLite)
2. Configure webhook do Efipay
3. Use HTTPS para webhooks
4. Configure variáveis de ambiente no servidor
5. Configure sistema de logs e monitoramento

## 🆘 Problemas Comuns

**Bot não responde?**
- Verifique o token no `.env`
- Verifique se o bot está ativo

**Erro de banco?**
- Execute `python scripts/init_db.py` novamente
- Verifique a URL do banco no `.env`

**Webhook não funciona?**
- Verifique se a URL está acessível publicamente
- Use um serviço como ngrok para testes locais
