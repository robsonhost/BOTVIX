"""Jobs de notificações automáticas"""
from telegram import Bot
from sqlalchemy.orm import Session
from database import SessionLocal, Assinatura, Usuario
from services import AssinaturaService, whatsapp_service
from services.notificacoes_whatsapp import notificacoes_whatsapp
from config import settings
from datetime import datetime, timedelta
from loguru import logger
from telegram.error import TelegramError


async def verificar_vencimentos():
    """Verifica assinaturas vencidas e remove do grupo"""
    db = SessionLocal()
    
    try:
        assinatura_service = AssinaturaService(db)
        
        # Verificar e atualizar vencimentos
        assinaturas_vencidas = assinatura_service.verificar_vencimentos()
        
        if not assinaturas_vencidas:
            logger.info("Nenhuma assinatura vencida encontrada")
            return
        
        # Inicializar bot
        bot = Bot(token=settings.TELEGRAM_BOT_TOKEN)
        
        from services import GrupoService
        grupo_service = GrupoService(bot)
        
        for assinatura in assinaturas_vencidas:
            usuario = db.query(Usuario).filter(Usuario.id == assinatura.usuario_id).first()
            
            if usuario:
                # Remover do grupo VIP Telegram
                if usuario.telegram_id:
                    grupo_service.remover_usuario(usuario.telegram_id)
                
                # Enviar notificação Telegram
                if usuario.telegram_id:
                    try:
                        await bot.send_message(
                            chat_id=usuario.telegram_id,
                            text=(
                                "⚠️ Sua assinatura expirou!\n\n"
                                "Você foi removido do grupo VIP.\n"
                                "Para continuar tendo acesso, renove sua assinatura:\n"
                                "/assinar"
                            )
                        )
                    except TelegramError as e:
                        logger.error(f"Erro ao enviar notificação Telegram para {usuario.telegram_id}: {e}")
                
                    # Enviar notificação WhatsApp profissional
                    if usuario.whatsapp_numero:
                        notificacoes_whatsapp.notificar_assinatura_expirada(
                            numero=usuario.whatsapp_numero,
                            nome=usuario.nome or "Cliente"
                        )
                        whatsapp_service.remover_grupo(usuario.whatsapp_numero)
        
        logger.info(f"Processadas {len(assinaturas_vencidas)} assinaturas vencidas")
        
    except Exception as e:
        logger.error(f"Erro ao verificar vencimentos: {e}")
    finally:
        db.close()


async def enviar_notificacoes_vencimento():
    """Envia notificações antes do vencimento"""
    db = SessionLocal()
    
    try:
        assinatura_service = AssinaturaService(db)
        bot = Bot(token=settings.TELEGRAM_BOT_TOKEN)
        
        # Verificar para cada dia configurado
        for dias in settings.notificar_dias_list:
            assinaturas = assinatura_service.obter_assinaturas_para_notificar(dias)
            
            for assinatura in assinaturas:
                usuario = db.query(Usuario).filter(Usuario.id == assinatura.usuario_id).first()
                
                if usuario:
                    if dias == 0:
                        mensagem = (
                            "🔴 Sua assinatura vence HOJE!\n\n"
                            "Renove agora para não perder o acesso:\n"
                            "/assinar"
                        )
                    elif dias == 1:
                        mensagem = (
                            "⚠️ Sua assinatura vence AMANHÃ!\n\n"
                            "Renove agora para continuar tendo acesso:\n"
                            "/assinar"
                        )
                    else:
                        mensagem = (
                            f"📅 Sua assinatura vence em {dias} dias!\n\n"
                            "Renove agora para continuar tendo acesso:\n"
                            "/assinar"
                        )
                    
                    # Enviar notificação Telegram
                    if usuario.telegram_id:
                        try:
                            await bot.send_message(
                                chat_id=usuario.telegram_id,
                                text=mensagem
                            )
                            logger.info(f"Notificação Telegram enviada para {usuario.telegram_id} - {dias} dias")
                        except TelegramError as e:
                            logger.error(f"Erro ao enviar notificação Telegram: {e}")
                    
                    # Enviar notificação WhatsApp profissional
                    if usuario.whatsapp_numero:
                        data_vencimento = assinatura.data_vencimento.strftime('%d/%m/%Y')
                        notificacoes_whatsapp.notificar_vencimento_proximo(
                            numero=usuario.whatsapp_numero,
                            nome=usuario.nome or "Cliente",
                            dias=dias,
                            vencimento=data_vencimento
                        )
                        logger.info(f"Notificação WhatsApp enviada para {usuario.whatsapp_numero} - {dias} dias")
        
    except Exception as e:
        logger.error(f"Erro ao enviar notificações: {e}")
    finally:
        db.close()
