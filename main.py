"""Arquivo principal - Inicia bot e API"""
import asyncio
import uvicorn
from telegram.ext import Application
from telegram import Update
from bot import create_bot
from api import app as api_app
from database import init_db
from config import settings
from jobs import verificar_vencimentos, enviar_notificacoes_vencimento
from utils.logger import logger
import schedule
import threading
from datetime import datetime


def rodar_jobs():
    """Executa jobs em loop"""
    async def executar_jobs():
        await verificar_vencimentos()
        await enviar_notificacoes_vencimento()
    
    # Agendar jobs
    schedule.every().day.at("00:00").do(lambda: asyncio.run(executar_jobs()))
    schedule.every().day.at("12:00").do(lambda: asyncio.run(executar_jobs()))
    
    logger.info("Jobs agendados: verificação de vencimentos às 00:00 e 12:00")
    
    import time
    while True:
        schedule.run_pending()
        time.sleep(60)


def iniciar_api():
    """Inicia servidor FastAPI"""
    uvicorn.run(
        api_app,
        host=settings.API_HOST,
        port=settings.API_PORT,
        log_level="info"
    )


async def iniciar_bot():
    """Inicia bot Telegram"""
    application = create_bot()
    
    logger.info("Iniciando bot Telegram...")
    
    # Iniciar bot
    logger.info("Bot Telegram iniciado com sucesso!")
    
    # Manter rodando com polling
    try:
        await application.run_polling(allowed_updates=Update.ALL_TYPES)
    except KeyboardInterrupt:
        logger.info("Parando bot...")
        await application.stop()
        await application.shutdown()


def main():
    """Função principal"""
    logger.info("=" * 50)
    logger.info("BOTVIX - Sistema de Assinaturas")
    logger.info("=" * 50)
    
    # Inicializar banco de dados
    logger.info("Inicializando banco de dados...")
    init_db()
    logger.info("Banco de dados inicializado")
    
    # Iniciar thread para jobs
    jobs_thread = threading.Thread(target=rodar_jobs, daemon=True)
    jobs_thread.start()
    logger.info("Jobs automáticos iniciados")
    
    # Iniciar thread para API
    api_thread = threading.Thread(target=iniciar_api, daemon=True)
    api_thread.start()
    logger.info(f"API iniciada em http://{settings.API_HOST}:{settings.API_PORT}")
    
    # Iniciar bot (bloqueia execução)
    try:
        asyncio.run(iniciar_bot())
    except KeyboardInterrupt:
        logger.info("Encerrando BOTVIX...")


if __name__ == "__main__":
    main()
