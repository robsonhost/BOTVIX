# 🔧 Comandos Essenciais - BOTVIX

## 📋 Comandos Mais Usados

### Gerenciar Serviço
```bash
# Ver status
sudo systemctl status botvix

# Iniciar
sudo systemctl start botvix

# Parar
sudo systemctl stop botvix

# Reiniciar
sudo systemctl restart botvix

# Ver logs em tempo real
sudo journalctl -u botvix -f

# Ver últimas 100 linhas
sudo journalctl -u botvix -n 100
```

### Trabalhar com Ambiente Virtual
```bash
# Ativar
cd /opt/botvix
source venv/bin/activate

# Desativar
deactivate

# Instalar nova dependência
pip install nome_pacote

# Atualizar requirements.txt
pip freeze > requirements.txt
```

### Banco de Dados
```bash
# Backup
pg_dump -U botvix_user botvix > backup_$(date +%Y%m%d).sql

# Restaurar
psql -U botvix_user botvix < backup_20241201.sql

# Acessar banco
psql -U botvix_user -d botvix -h localhost

# Ver tabelas
\dt

# Ver dados
SELECT * FROM usuarios LIMIT 10;
```

### Verificar Sistema
```bash
# Ver processos
ps aux | grep python

# Ver portas
sudo netstat -tlnp | grep 8000

# Ver uso de memória
free -h

# Ver uso de disco
df -h

# Ver logs do sistema
tail -f logs/botvix_*.log
```

### Configuração
```bash
# Editar .env
nano .env

# Ver configuração (sem senhas)
cat .env | grep -v "SECRET\|TOKEN\|PASSWORD"

# Testar configuração
source venv/bin/activate
python -c "from config import settings; print('OK')"
```

### Atualizar Sistema
```bash
# Parar serviço
sudo systemctl stop botvix

# Ativar venv
source venv/bin/activate

# Atualizar código (se usar git)
git pull

# Atualizar dependências
pip install -r requirements.txt --upgrade

# Reiniciar
sudo systemctl start botvix
```

### Firewall
```bash
# Ver status
sudo ufw status

# Permitir porta
sudo ufw allow 8000/tcp

# Bloquear porta
sudo ufw deny 8000/tcp
```

### Nginx
```bash
# Testar configuração
sudo nginx -t

# Recarregar
sudo systemctl reload nginx

# Ver logs
sudo tail -f /var/log/nginx/error.log
```
