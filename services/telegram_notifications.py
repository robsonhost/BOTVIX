"""Sistema de notificações quando há atualizações no Telegram"""
from telegram import Bot
from sqlalchemy.orm import Session
from database import Usuario, Assinatura, StatusAssinatura
from services.notificacoes_whatsapp import notificacoes_whatsapp
from config import settings
from datetime import datetime
from loguru import logger


async def notificar_atualizacao_grupo(
    bot: Bot,
    tipo: str = "geral",
    titulo: str = None,
    conteudo: str = None
):
    """
    Notifica todos os assinantes ativos quando há atualização no grupo Telegram
    
    Args:
        bot: Instância do bot Telegram
        tipo: Tipo de atualização (geral, conteudo, promocao, importante, anuncio)
        titulo: Título personalizado (opcional)
        conteudo: Conteúdo personalizado (opcional)
    """
    from database import SessionLocal
    
    db = SessionLocal()
    
    try:
        # Buscar todos os usuários com assinatura ativa e WhatsApp cadastrado
        assinaturas_ativas = db.query(Assinatura).join(Usuario).filter(
            Assinatura.status == StatusAssinatura.ATIVA,
            Assinatura.data_vencimento > datetime.utcnow(),
            Usuario.whatsapp_numero.isnot(None)
        ).all()
        
        logger.info(f"Enviando notificação de atualização para {len(assinaturas_ativas)} usuários")
        
        for assinatura in assinaturas_ativas:
            usuario = assinatura.usuario
            
            if usuario.whatsapp_numero:
                try:
                    notificacoes_whatsapp.notificar_atualizacao_telegram(
                        numero=usuario.whatsapp_numero,
                        nome=usuario.nome or "Cliente",
                        tipo=tipo,
                        titulo=titulo,
                        conteudo=conteudo
                    )
                except Exception as e:
                    logger.error(f"Erro ao enviar notificação para {usuario.whatsapp_numero}: {e}")
        
        logger.info(f"Notificações enviadas com sucesso")
        
    except Exception as e:
        logger.error(f"Erro ao notificar atualização: {e}")
    finally:
        db.close()


async def notificar_novo_conteudo(
    bot: Bot,
    nome_conteudo: str,
    categoria: str = None
):
    """Notifica sobre novo conteúdo disponível"""
    from database import SessionLocal
    
    db = SessionLocal()
    
    try:
        assinaturas_ativas = db.query(Assinatura).join(Usuario).filter(
            Assinatura.status == StatusAssinatura.ATIVA,
            Assinatura.data_vencimento > datetime.utcnow(),
            Usuario.whatsapp_numero.isnot(None)
        ).all()
        
        for assinatura in assinaturas_ativas:
            usuario = assinatura.usuario
            
            if usuario.whatsapp_numero:
                try:
                    notificacoes_whatsapp.notificar_novo_conteudo(
                        numero=usuario.whatsapp_numero,
                        nome=usuario.nome or "Cliente",
                        nome_conteudo=nome_conteudo,
                        categoria=categoria
                    )
                except Exception as e:
                    logger.error(f"Erro ao notificar novo conteúdo para {usuario.whatsapp_numero}: {e}")
        
    except Exception as e:
        logger.error(f"Erro ao notificar novo conteúdo: {e}")
    finally:
        db.close()


async def notificar_promocao_geral(
    bot: Bot,
    titulo_promocao: str,
    descricao: str,
    desconto: float = None,
    valido_ate: str = None
):
    """Notifica promoção para todos os assinantes"""
    from database import SessionLocal
    
    db = SessionLocal()
    
    try:
        # Buscar todos os usuários (ativos e inativos) com WhatsApp
        usuarios = db.query(Usuario).filter(
            Usuario.whatsapp_numero.isnot(None),
            Usuario.ativo == True
        ).all()
        
        logger.info(f"Enviando promoção para {len(usuarios)} usuários")
        
        for usuario in usuarios:
            if usuario.whatsapp_numero:
                try:
                    notificacoes_whatsapp.notificar_promocao(
                        numero=usuario.whatsapp_numero,
                        nome=usuario.nome or "Cliente",
                        titulo_promocao=titulo_promocao,
                        descricao=descricao,
                        desconto=desconto,
                        valido_ate=valido_ate
                    )
                except Exception as e:
                    logger.error(f"Erro ao enviar promoção para {usuario.whatsapp_numero}: {e}")
        
    except Exception as e:
        logger.error(f"Erro ao notificar promoção: {e}")
    finally:
        db.close()
