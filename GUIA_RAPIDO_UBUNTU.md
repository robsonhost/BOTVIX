# ⚡ Guia Rápido - Instalação Ubuntu

## 🚀 Instalação Rápida em 10 Minutos

### 1. Conectar e Atualizar
```bash
ssh usuario@seu-servidor
sudo apt update && sudo apt upgrade -y
```

### 2. Instalar Python e PostgreSQL
```bash
sudo apt install python3.10 python3.10-venv python3-pip postgresql postgresql-contrib git -y
```

### 3. Configurar PostgreSQL
```bash
sudo -u postgres psql
CREATE DATABASE botvix;
CREATE USER botvix_user WITH PASSWORD 'senha123';
GRANT ALL PRIVILEGES ON DATABASE botvix TO botvix_user;
\q
```

### 4. Transferir Projeto
```bash
cd /opt
sudo mkdir botvix
sudo chown $USER:$USER botvix
# Copie todos os arquivos do projeto aqui
cd botvix
```

### 5. Criar Ambiente Virtual
```bash
python3.10 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 6. Configurar .env
```bash
nano .env
# Cole todas as configurações (veja GUIA_INSTALACAO_COMPLETO.md)
```

### 7. Inicializar Banco
```bash
python scripts/init_db.py
```

### 8. Criar Serviço
```bash
sudo nano /etc/systemd/system/botvix.service
# Cole configuração do serviço (veja guia completo)
sudo systemctl daemon-reload
sudo systemctl enable botvix
sudo systemctl start botvix
```

### 9. Verificar
```bash
sudo systemctl status botvix
# Acesse: http://seu-ip:8000/dashboard
```

**Pronto! Sistema rodando! 🎉**
