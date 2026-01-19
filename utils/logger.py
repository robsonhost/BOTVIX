"""Configuração de logging"""
from loguru import logger
import sys
from pathlib import Path
from config import settings

# Configurar logger
logger.remove()  # Remover handler padrão

# Handler para console
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>",
    level="INFO"
)

# Handler para arquivo
log_dir = settings.BASE_DIR / "logs"
log_dir.mkdir(exist_ok=True)

logger.add(
    log_dir / "botvix_{time:YYYY-MM-DD}.log",
    rotation="00:00",
    retention="30 days",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function} - {message}",
    level="DEBUG"
)
