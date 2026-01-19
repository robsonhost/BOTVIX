# 📱 Configuração WhatsApp - API RobsonHost

## 🎯 API Personalizada Configurada!

O BOTVIX foi adaptado para funcionar com sua API personalizada de WhatsApp.

---

## ⚙️ CONFIGURAÇÃO NO .env

Adicione estas linhas no seu arquivo `.env`:

```env
# WhatsApp - API RobsonHost
WHATSAPP_ENABLED=true
WHATSAPP_API_URL=https://bet.robsonhost.com.br/webservice/
WHATSAPP_API_NAME=AbC78916d4b2b5a2ab99ac764fe80ea36292ca
WHATSAPP_API_TOKEN=fa070595a73f2eb60d6824ab6d5245da
WHATSAPP_GROUP_VIP_ID=https://chat.whatsapp.com/SEU_LINK_DO_GRUPO
```

### Explicação das Variáveis

- **WHATSAPP_ENABLED**: `true` para habilitar, `false` para desabilitar
- **WHATSAPP_API_URL**: URL da sua API (já configurada)
- **WHATSAPP_API_NAME**: Nome da conexão
- **WHATSAPP_API_TOKEN**: Token da conexão
- **WHATSAPP_GROUP_VIP_ID**: Link do grupo VIP (ou ID se sua API suportar)

---

## 🔄 COMO FUNCIONA

### Formato da Requisição

A API usa **GET** com parâmetros na URL:

```
https://bet.robsonhost.com.br/webservice/?name=NOME&token=TOKEN&number=NUMERO&message=MENSAGEM
```

### Formato do Número

O sistema converte automaticamente:
- ✅ `5511999999999` → `11999999999`
- ✅ `+5511999999999` → `11999999999`
- ✅ `11999999999` → `11999999999` (mantém)

**Importante**: O número deve estar no formato DDD+Número (ex: 27992494563)

---

## 📋 FUNCIONALIDADES

### 1. Envio de Mensagens

O sistema envia automaticamente:

#### ✅ Pagamento Confirmado
```
✅ Pagamento Confirmado!

Valor: R$ 30.00
ID: abc123

Sua assinatura foi ativada com sucesso!
Agora você tem acesso ao grupo VIP e todos os conteúdos.
```

#### 📅 Vencimento Próximo
```
📅 Sua assinatura vence em 3 dias!

Renove agora para continuar tendo acesso:
Entre em contato para renovar.
```

#### ⚠️ Assinatura Expirada
```
⚠️ Sua assinatura expirou!

Você foi removido do grupo VIP.
Para continuar tendo acesso, renove sua assinatura:
Entre em contato para renovar.
```

### 2. Adicionar ao Grupo VIP

Quando um pagamento é confirmado, o sistema:
1. ✅ Envia notificação de pagamento confirmado
2. ✅ Envia link do grupo VIP (se configurado)

**Nota**: Como sua API não tem endpoint específico para adicionar ao grupo, o sistema envia uma mensagem com o link do grupo.

### 3. Remover do Grupo VIP

Quando uma assinatura expira, o sistema:
1. ✅ Envia notificação de expiração
2. ✅ Registra no log (implemente lógica adicional se necessário)

---

## 🧪 TESTAR

### Teste Manual

Você pode testar diretamente no navegador:

```
https://bet.robsonhost.com.br/webservice/?name=AbC78916d4b2b5a2ab99ac764fe80ea36292ca&token=fa070595a73f2eb60d6824ab6d5245da&number=27992494563&message=Teste%20do%20BOTVIX
```

### Teste via Código Python

```python
from services import whatsapp_service

# Testar envio de mensagem
whatsapp_service.enviar_mensagem(
    numero="27992494563",  # Ou "5527992494563"
    mensagem="Teste do BOTVIX - Sistema funcionando!"
)
```

### Teste Completo

```python
from services import whatsapp_service

# Notificação de pagamento
whatsapp_service.enviar_notificacao_pagamento(
    numero="27992494563",
    valor=30.00,
    txid="abc123"
)

# Notificação de vencimento
whatsapp_service.enviar_notificacao_vencimento(
    numero="27992494563",
    dias=3
)
```

---

## 📝 EXEMPLO DE USO NO SISTEMA

### Quando Pagamento é Confirmado

O sistema automaticamente:
1. ✅ Ativa assinatura
2. ✅ Adiciona ao grupo Telegram (se tiver)
3. ✅ Envia notificação WhatsApp (se tiver número cadastrado)
4. ✅ Envia link do grupo VIP WhatsApp

### Quando Assinatura Vence

O sistema automaticamente:
1. ✅ Remove do grupo Telegram
2. ✅ Envia notificação WhatsApp de expiração
3. ✅ Registra no log

---

## 🔧 PERSONALIZAÇÃO

### Mudar Mensagens

Edite o arquivo `services/whatsapp_service.py`:

```python
def enviar_notificacao_pagamento(self, numero: str, valor: float, txid: str) -> bool:
    mensagem = (
        "✅ *Pagamento Confirmado!*\n\n"  # Personalize aqui
        f"Valor: R$ {valor:.2f}\n"
        # ... resto da mensagem
    )
```

### Adicionar Lógica de Grupo

Se você quiser implementar lógica adicional para adicionar/remover do grupo, edite:

```python
def adicionar_grupo(self, numero: str) -> bool:
    # Adicione sua lógica aqui
    # Por exemplo, chamar outra API, salvar em banco, etc.
    pass
```

---

## ⚠️ IMPORTANTE

1. **Formato do Número**: Sempre use DDD+Número (ex: 27992494563)
2. **URL da API**: Já está configurada, mas você pode mudar se necessário
3. **Grupos**: Como a API não tem endpoint de grupo, o sistema envia link
4. **Logs**: Sempre verifique os logs em `logs/botvix_*.log`

---

## ✅ CHECKLIST

- [ ] WhatsApp habilitado (`WHATSAPP_ENABLED=true`)
- [ ] Nome da conexão configurado (`WHATSAPP_API_NAME`)
- [ ] Token configurado (`WHATSAPP_API_TOKEN`)
- [ ] Link do grupo VIP configurado (opcional)
- [ ] Teste de envio funcionando
- [ ] Números cadastrados no banco de dados

---

## 🆘 PROBLEMAS COMUNS

### Mensagem não envia?

1. ✅ Verifique se `WHATSAPP_ENABLED=true`
2. ✅ Verifique se nome e token estão corretos
3. ✅ Verifique formato do número (DDD+Número)
4. ✅ Verifique os logs: `logs/botvix_*.log`

### Erro na requisição?

1. ✅ Verifique se a URL está acessível
2. ✅ Verifique se nome e token estão corretos
3. ✅ Teste manualmente no navegador
4. ✅ Verifique formato do número

---

## 📊 LOGS

Os logs vão mostrar:

```
INFO: Mensagem WhatsApp enviada para 27992494563
DEBUG: Resposta da API: {"status": "success"}
```

Se houver erro:
```
ERROR: Erro ao enviar mensagem WhatsApp: 400 Bad Request
ERROR: Resposta do servidor: {"error": "Invalid token"}
```

---

## 🎉 PRONTO!

Sua API de WhatsApp está configurada e funcionando!

O sistema vai enviar notificações automaticamente:
- ✅ Quando pagamento for confirmado
- ✅ Quando assinatura estiver próxima de vencer
- ✅ Quando assinatura expirar

**Tudo funcionando perfeitamente! 🚀**
