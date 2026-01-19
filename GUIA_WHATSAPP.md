# 📱 Guia de Integração WhatsApp - BOTVIX

## 🎯 Visão Geral

O BOTVIX agora suporta **integração completa com WhatsApp**! Você pode:
- ✅ Enviar notificações via WhatsApp
- ✅ Adicionar/remover usuários de grupos VIP no WhatsApp
- ✅ Usar sua API personalizada de WhatsApp

---

## 🔧 CONFIGURAÇÃO

### 1. Habilitar WhatsApp

No arquivo `.env`, adicione:

```env
# WhatsApp
WHATSAPP_ENABLED=true
WHATSAPP_API_URL=https://sua-api-whatsapp.com
WHATSAPP_API_TOKEN=seu_token_aqui
WHATSAPP_GROUP_VIP_ID=id_do_grupo_vip
WHATSAPP_INSTANCE_ID=id_da_instancia  # Opcional
```

### 2. Configurar sua API Personalizada

O BOTVIX está preparado para trabalhar com **qualquer API de WhatsApp**. Você só precisa ajustar o formato das requisições no arquivo `services/whatsapp_service.py`.

#### Formato Padrão Esperado

A API deve ter os seguintes endpoints:

**Enviar Mensagem:**
```
POST /send-message
{
  "phone": "5511999999999",
  "message": "Texto da mensagem",
  "type": "text"
}
```

**Adicionar ao Grupo:**
```
POST /group/add-member
{
  "group_id": "id_do_grupo",
  "phone": "5511999999999"
}
```

**Remover do Grupo:**
```
POST /group/remove-member
{
  "group_id": "id_do_grupo",
  "phone": "5511999999999"
}
```

---

## 🔄 COMO FUNCIONA

### 1. Quando um Pagamento é Confirmado

O sistema automaticamente:
- ✅ Envia notificação no Telegram (se tiver)
- ✅ Envia notificação no WhatsApp (se tiver número cadastrado)
- ✅ Adiciona ao grupo VIP do Telegram
- ✅ Adiciona ao grupo VIP do WhatsApp

### 2. Notificações de Vencimento

O sistema envia notificações:
- 📅 3 dias antes (Telegram + WhatsApp)
- ⚠️ 1 dia antes (Telegram + WhatsApp)
- 🔴 No dia (Telegram + WhatsApp)

### 3. Quando Assinatura Expira

O sistema automaticamente:
- ✅ Remove do grupo VIP do Telegram
- ✅ Remove do grupo VIP do WhatsApp
- ✅ Envia notificação de expiração em ambos

---

## 📝 ADAPTAR PARA SUA API

Se sua API usar um formato diferente, edite o arquivo `services/whatsapp_service.py`:

### Exemplo 1: Evolution API

```python
# Se sua API for Evolution API
payload = {
    "number": numero,
    "text": mensagem
}
url = f"{self.api_url}/{self.instance_id}/message/sendText/{numero}"
```

### Exemplo 2: Baileys/WhatsApp Web

```python
# Se sua API for Baileys
payload = {
    "to": numero,
    "body": mensagem
}
url = f"{self.api_url}/send"
```

### Exemplo 3: API Customizada

```python
# Ajuste conforme sua API
payload = {
    "destinatario": numero,
    "mensagem": mensagem,
    "tipo": "texto"
}
url = f"{self.api_url}/enviar"
headers = {
    "X-API-Key": self.api_token,
    "Content-Type": "application/json"
}
```

---

## 🔐 AUTENTICAÇÃO

O BOTVIX suporta diferentes métodos de autenticação:

### Bearer Token (Padrão)
```python
headers["Authorization"] = f"Bearer {self.api_token}"
```

### API Key
```python
headers["X-API-Key"] = self.api_token
```

### Custom Header
```python
headers["X-Custom-Auth"] = self.api_token
```

**Para mudar**, edite o método `_get_headers()` em `services/whatsapp_service.py`.

---

## 📱 FORMATO DO NÚMERO

O sistema espera números no formato internacional:
- ✅ Correto: `5511999999999` (Brasil)
- ✅ Correto: `5511988888888`
- ❌ Errado: `11999999999`
- ❌ Errado: `+5511999999999`

**Dica:** O sistema pode converter automaticamente. Se precisar, adicione uma função de conversão.

---

## 🧪 TESTAR INTEGRAÇÃO

### 1. Teste Básico

Crie um script de teste:

```python
from services import whatsapp_service

# Testar envio de mensagem
whatsapp_service.enviar_mensagem(
    numero="5511999999999",
    mensagem="Teste do BOTVIX"
)

# Testar adicionar ao grupo
whatsapp_service.adicionar_grupo("5511999999999")
```

### 2. Verificar Logs

Os logs vão mostrar:
- ✅ Mensagens enviadas com sucesso
- ❌ Erros de conexão
- ⚠️ Avisos de configuração

---

## 🎯 FUNCIONALIDADES DISPONÍVEIS

### Notificações Automáticas

1. **Pagamento Confirmado**
   ```python
   whatsapp_service.enviar_notificacao_pagamento(
       numero="5511999999999",
       valor=30.00,
       txid="abc123"
   )
   ```

2. **Vencimento Próximo**
   ```python
   whatsapp_service.enviar_notificacao_vencimento(
       numero="5511999999999",
       dias=3
   )
   ```

3. **Assinatura Expirada**
   ```python
   whatsapp_service.enviar_notificacao_expirada(
       numero="5511999999999"
   )
   ```

### Gerenciamento de Grupos

1. **Adicionar ao Grupo**
   ```python
   whatsapp_service.adicionar_grupo("5511999999999")
   ```

2. **Remover do Grupo**
   ```python
   whatsapp_service.remover_grupo("5511999999999")
   ```

---

## ⚠️ IMPORTANTE

1. **Formato do Número**: Sempre use formato internacional (5511999999999)
2. **API Personalizada**: Ajuste o código conforme sua API
3. **Grupo VIP**: Configure o ID do grupo no `.env`
4. **Testes**: Teste sempre antes de usar em produção

---

## 🆘 PROBLEMAS COMUNS

### Mensagem não envia?
- ✅ Verifique se `WHATSAPP_ENABLED=true`
- ✅ Verifique se a URL da API está correta
- ✅ Verifique se o token está correto
- ✅ Verifique os logs em `logs/botvix_*.log`

### Erro ao adicionar ao grupo?
- ✅ Verifique se o ID do grupo está correto
- ✅ Verifique se sua API suporta adicionar membros
- ✅ Verifique permissões do bot no grupo

### Formato de número errado?
- ✅ Use sempre formato internacional
- ✅ Sem espaços, sem caracteres especiais
- ✅ Exemplo: `5511999999999`

---

## ✅ CHECKLIST

- [ ] WhatsApp habilitado no `.env`
- [ ] URL da API configurada
- [ ] Token de autenticação configurado
- [ ] ID do grupo VIP configurado
- [ ] Código adaptado para sua API (se necessário)
- [ ] Teste de envio de mensagem funcionando
- [ ] Teste de adicionar ao grupo funcionando

---

**Tudo configurado! Agora você tem suporte completo para WhatsApp! 🎉**
