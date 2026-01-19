"""Endpoints de webhooks"""
from fastapi import APIRouter, Request, HTTPException, Header
from sqlalchemy.orm import Session
from database import get_db, Pagamento, StatusPagamento, Usuario
from services import AssinaturaService, GrupoService, efipay_service, whatsapp_service
from services.notificacoes_whatsapp import notificacoes_whatsapp
from bot.bot import create_bot
from config import settings
from datetime import datetime
from loguru import logger
import json

router = APIRouter(prefix="/webhooks", tags=["webhooks"])


@router.post("/efipay")
async def webhook_efipay(request: Request):
    """
    Webhook do Efipay para notificações de pagamento
    """
    db = next(get_db())
    
    try:
        # Obter dados do webhook
        body = await request.json()
        
        # Validar webhook (implementar validação HMAC real)
        # signature = request.headers.get("x-efipay-signature")
        # if not efipay_service.validar_webhook(body, signature):
        #     raise HTTPException(status_code=401, detail="Webhook inválido")
        
        # Processar notificação
        evento = body.get("evento", {})
        tipo = evento.get("tipo", "")
        
        if tipo == "pix.pagamento.recebido":
            # Pagamento PIX recebido
            dados = evento.get("dados", {})
            txid = dados.get("txid", "")
            
            # Buscar pagamento
            pagamento = db.query(Pagamento).filter(Pagamento.txid == txid).first()
            
            if pagamento and pagamento.status == StatusPagamento.PENDENTE:
                # Verificar pagamento na API
                if efipay_service.verificar_pagamento(txid):
                    # Atualizar status do pagamento
                    pagamento.status = StatusPagamento.APROVADO
                    pagamento.data_aprovacao = datetime.utcnow()
                    db.commit()
                    
                    # Criar ou renovar assinatura
                    assinatura_service = AssinaturaService(db)
                    
                    # Verificar se já existe assinatura ativa
                    assinatura = assinatura_service.obter_assinatura_ativa(pagamento.usuario_id)
                    
                    if assinatura:
                        # Renovar assinatura existente
                        assinatura_service.renovar_assinatura(assinatura.id)
                    else:
                        # Criar nova assinatura
                        assinatura = assinatura_service.criar_assinatura(
                            usuario_id=pagamento.usuario_id,
                            plano_id=pagamento.plano_id
                        )
                    
                    # Adicionar ao grupo VIP
                    bot_app = create_bot()
                    await bot_app.initialize()
                    bot = bot_app.bot
                    
                    grupo_service = GrupoService(bot)
                    usuario = db.query(Usuario).filter(Usuario.id == pagamento.usuario_id).first()
                    
                    if usuario:
                        # Adicionar ao grupo Telegram
                        if usuario.telegram_id:
                            grupo_service.adicionar_usuario(usuario.telegram_id)
                            
                            # Enviar mensagem de confirmação Telegram
                            await bot.send_message(
                                chat_id=usuario.telegram_id,
                                text=(
                                    "✅ Pagamento confirmado!\n\n"
                                    "Sua assinatura foi ativada com sucesso.\n"
                                    "Agora você tem acesso ao grupo VIP e todos os conteúdos!\n\n"
                                    "Use /menu para acessar os conteúdos."
                                )
                            )
                        
                        # Adicionar ao grupo WhatsApp e enviar notificações profissionais
                        if usuario.whatsapp_numero:
                            # Enviar notificação de pagamento confirmado
                            data_vencimento = assinatura.data_vencimento.strftime('%d/%m/%Y')
                            notificacoes_whatsapp.notificar_pagamento_confirmado(
                                numero=usuario.whatsapp_numero,
                                nome=usuario.nome or "Cliente",
                                valor=pagamento.valor,
                                txid=txid,
                                vencimento=data_vencimento
                            )
                            
                            # Enviar notificação de boas-vindas
                            notificacoes_whatsapp.notificar_boas_vindas(
                                numero=usuario.whatsapp_numero,
                                nome=usuario.nome or "Cliente"
                            )
                            
                            # Enviar notificação de entrada no grupo
                            notificacoes_whatsapp.notificar_entrada_grupo(
                                numero=usuario.whatsapp_numero,
                                nome=usuario.nome or "Cliente",
                                link_grupo=settings.TELEGRAM_GROUP_VIP_ID
                            )
                            
                            # Adicionar ao grupo WhatsApp (se configurado)
                            whatsapp_service.adicionar_grupo(usuario.whatsapp_numero)
                    
                    await bot_app.shutdown()
                    
                    logger.info(f"Pagamento confirmado e assinatura ativada: txid={txid}")
        
        return {"status": "ok"}
        
    except Exception as e:
        logger.error(f"Erro ao processar webhook Efipay: {e}")
        raise HTTPException(status_code=500, detail="Erro ao processar webhook")
    finally:
        db.close()
