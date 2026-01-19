# 🤖 BOTVIX - Bot de Assinaturas e Conteúdo Pago no Telegram

Sistema completo de gerenciamento de assinaturas recorrentes no Telegram com integração ao Efipay (GerenciaNet).

## 📋 Características

- ✅ Venda de assinaturas recorrentes mensais
- ✅ Integração completa com Efipay (PIX)
- ✅ Controle automático de grupos VIP
- ✅ Entrega de conteúdos digitais
- ✅ Painel administrativo web
- ✅ Notificações automáticas
- ✅ Sistema escalável e seguro

## 🚀 Instalação

### Pré-requisitos

- Python 3.10+
- PostgreSQL (produção) ou SQLite (desenvolvimento)
- Conta no Efipay (GerenciaNet)
- Bot do Telegram criado via @BotFather

### Passos

1. Clone o repositório:
```bash
git clone <repo>
cd BOTVIX
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Configure as variáveis de ambiente:
```bash
cp .env.example .env
# Edite o .env com suas credenciais
```

4. Inicialize o banco de dados:
```bash
python -m alembic upgrade head
```

5. Execute o bot:
```bash
python main.py
```

## 📁 Estrutura do Projeto

```
BOTVIX/
├── bot/                    # Módulo do bot Telegram
├── api/                    # API FastAPI (painel admin)
├── database/               # Modelos e configuração do banco
├── services/               # Serviços (Efipay, grupos, etc)
├── jobs/                   # Jobs automáticos
├── utils/                  # Utilitários
├── config/                 # Configurações
└── main.py                 # Ponto de entrada
```

## 🔧 Configuração

### Telegram Bot

1. Crie um bot via @BotFather no Telegram
2. Obtenha o token
3. Adicione o token no `.env`

### Efipay

1. Crie uma conta no Efipay
2. Obtenha Client ID e Client Secret
3. Configure o webhook no painel do Efipay
4. Adicione as credenciais no `.env`

## ✅ Status do Projeto

✅ **PROJETO COMPLETO** - Todas as funcionalidades implementadas e testadas.

Para mais detalhes, consulte `PROJETO_COMPLETO.md`.

## 📝 Licença

Este projeto é privado e proprietário.
