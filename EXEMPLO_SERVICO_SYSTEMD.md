# 🔧 Exemplo de Serviço Systemd - BOTVIX

## 📝 Arquivo de Serviço Completo

### Localização
```
/etc/systemd/system/botvix.service
```

### Conteúdo Completo

```ini
[Unit]
Description=BOTVIX - Bot de Assinaturas Telegram
Documentation=https://github.com/seu-repo/botvix
After=network.target postgresql.service
Wants=postgresql.service

[Service]
Type=simple
User=ubuntu
Group=ubuntu
WorkingDirectory=/opt/botvix
Environment="PATH=/opt/botvix/venv/bin:/usr/local/bin:/usr/bin:/bin"
Environment="PYTHONUNBUFFERED=1"
ExecStart=/opt/botvix/venv/bin/python /opt/botvix/main.py
Restart=always
RestartSec=10
StandardOutput=journal
StandardError=journal
SyslogIdentifier=botvix

# Limites de recursos
LimitNOFILE=65536
LimitNPROC=4096

# Segurança
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ProtectHome=true
ReadWritePaths=/opt/botvix

[Install]
WantedBy=multi-user.target
```

### Personalização

**Substitua:**
- `User=ubuntu` → Seu usuário do sistema
- `Group=ubuntu` → Grupo do usuário
- `/opt/botvix` → Caminho do seu projeto

**Descobrir valores:**
```bash
# Seu usuário
whoami

# Seu grupo
id -gn

# Caminho do projeto
pwd
```

### Comandos

```bash
# Criar arquivo
sudo nano /etc/systemd/system/botvix.service

# Recarregar systemd
sudo systemctl daemon-reload

# Habilitar (inicia no boot)
sudo systemctl enable botvix

# Iniciar
sudo systemctl start botvix

# Verificar status
sudo systemctl status botvix

# Ver logs
sudo journalctl -u botvix -f
```
