# 📦 Guia de Instalação - BOTVIX

## Pré-requisitos

- Python 3.10 ou superior
- PostgreSQL (para produção) ou SQLite (para desenvolvimento)
- Conta no Efipay (GerenciaNet)
- Bot do Telegram criado via @BotFather

## Passo a Passo

### 1. Clonar/Download do Projeto

```bash
cd BOTVIX
```

### 2. Criar Ambiente Virtual

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar Variáveis de Ambiente

```bash
# Copiar arquivo de exemplo
cp .env.example .env

# Editar .env com suas credenciais
```

**Configurações necessárias:**

#### Telegram
1. Crie um bot via @BotFather no Telegram
2. Obtenha o token do bot
3. Adicione o token em `TELEGRAM_BOT_TOKEN`
4. Adicione seu ID do Telegram em `TELEGRAM_ADMIN_IDS` (obtenha via @userinfobot)
5. Crie um grupo VIP e adicione o bot como administrador
6. Obtenha o ID do grupo (use @getidsbot) e adicione em `TELEGRAM_GROUP_VIP_ID`

#### Efipay
1. Acesse https://gerencianet.com.br
2. Crie uma conta ou faça login
3. Vá em "Integrações" > "API"
4. Crie uma aplicação e obtenha:
   - Client ID
   - Client Secret
5. Configure sua chave PIX em "Minha Conta" > "Chaves PIX"
6. Adicione as credenciais no `.env`

#### Banco de Dados

**SQLite (Desenvolvimento):**
```env
DATABASE_URL=sqlite:///./botvix.db
```

**PostgreSQL (Produção):**
```env
DATABASE_URL=postgresql://usuario:senha@localhost:5432/botvix
```

### 5. Inicializar Banco de Dados

```bash
python scripts/init_db.py
```

### 6. Configurar Webhook do Efipay

1. Acesse o painel do Efipay
2. Vá em "Webhooks"
3. Configure a URL: `https://seu-dominio.com/webhooks/efipay`
4. Selecione os eventos: `pix.pagamento.recebido`
5. Salve o secret do webhook e adicione em `EFIPAY_WEBHOOK_SECRET`

### 7. Executar o Bot

```bash
python main.py
```

O bot iniciará e ficará rodando. Você verá:
- Bot Telegram ativo
- API rodando em http://0.0.0.0:8000
- Jobs automáticos agendados

## Verificação

1. Teste o bot no Telegram enviando `/start`
2. Teste a assinatura com `/assinar`
3. Acesse a API em http://localhost:8000/docs

## Produção

### Usando systemd (Linux)

Crie `/etc/systemd/system/botvix.service`:

```ini
[Unit]
Description=BOTVIX Bot
After=network.target

[Service]
Type=simple
User=seu-usuario
WorkingDirectory=/caminho/para/BOTVIX
Environment="PATH=/caminho/para/venv/bin"
ExecStart=/caminho/para/venv/bin/python main.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Ativar:
```bash
sudo systemctl enable botvix
sudo systemctl start botvix
```

### Usando Nginx como Proxy Reverso

```nginx
server {
    listen 80;
    server_name seu-dominio.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## Troubleshooting

### Bot não responde
- Verifique se o token está correto
- Verifique se o bot está ativo no Telegram

### Webhook não funciona
- Verifique se a URL está acessível publicamente
- Verifique se o secret está correto
- Verifique os logs em `logs/`

### Erro de banco de dados
- Verifique se o PostgreSQL está rodando (se usar)
- Verifique as credenciais no `.env`
- Execute `python scripts/init_db.py` novamente

## Suporte

Para problemas, verifique os logs em `logs/botvix_*.log`
