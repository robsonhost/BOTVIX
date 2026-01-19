"""Bot Telegram principal"""
from telegram import Bot
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters
from config import settings
from .handlers import start, assinar, menu, status, button_callback, processar_whatsapp
from loguru import logger


def create_bot() -> Application:
    """Cria e configura o bot Telegram"""
    
    # Criar aplicação
    application = Application.builder().token(settings.TELEGRAM_BOT_TOKEN).build()
    
    # Adicionar handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("assinar", assinar))
    application.add_handler(CommandHandler("menu", menu))
    application.add_handler(CommandHandler("status", status))
    application.add_handler(CommandHandler("pular", assinar))  # Alias para pular WhatsApp
    application.add_handler(CallbackQueryHandler(button_callback))
    
    # Handler para processar número WhatsApp (texto quando aguardando)
    application.add_handler(MessageHandler(
        filters.TEXT & ~filters.COMMAND,
        processar_whatsapp
    ))
    
    logger.info("Bot Telegram configurado com sucesso")
    
    return application
