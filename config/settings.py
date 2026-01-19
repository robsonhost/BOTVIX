"""Configurações do sistema BOTVIX"""
from pydantic_settings import BaseSettings
from typing import List
import os
from pathlib import Path


class Settings(BaseSettings):
    """Configurações da aplicação"""
    
    # Telegram
    TELEGRAM_BOT_TOKEN: str
    TELEGRAM_ADMIN_IDS: str = ""
    TELEGRAM_GROUP_VIP_ID: str = ""
    
    # WhatsApp
    WHATSAPP_ENABLED: bool = False
    WHATSAPP_API_URL: str = "https://bet.robsonhost.com.br/webservice/"  # URL da sua API personalizada
    WHATSAPP_API_NAME: str = ""  # Nome da conexão (ex: AbC78916d4b2b5a2ab99ac764fe80ea36292ca)
    WHATSAPP_API_TOKEN: str = ""  # Token de autenticação da sua API
    WHATSAPP_GROUP_VIP_ID: str = ""  # Link ou ID do grupo VIP no WhatsApp
    WHATSAPP_INSTANCE_ID: str = ""  # ID da instância (pode ser usado como nome se não tiver WHATSAPP_API_NAME)
    
    # Efipay
    EFIPAY_CLIENT_ID: str
    EFIPAY_CLIENT_SECRET: str
    EFIPAY_SANDBOX: bool = True
    EFIPAY_WEBHOOK_SECRET: str = ""
    EFIPAY_PIX_CHAVE: str = ""  # Chave PIX (CPF, CNPJ, Email, Telefone ou Chave Aleatória)
    
    # Banco de dados
    DATABASE_URL: str = "sqlite:///./botvix.db"
    
    # Servidor
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    API_SECRET_KEY: str = ""
    
    # Configurações do Bot
    ASSINATURA_VALOR: float = 30.00
    ASSINATURA_DIAS: int = 30
    NOTIFICAR_DIAS_ANTES: str = "3,1,0"
    
    # Ambiente
    ENVIRONMENT: str = "development"
    
    # Dados da Empresa
    EMPRESA_NOME: str = "BOTVIX"
    EMPRESA_SUPORTE_WHATSAPP: str = ""
    EMPRESA_EMAIL: str = ""
    EMPRESA_SITE: str = ""
    
    # Diretórios
    BASE_DIR: Path = Path(__file__).parent.parent
    CONTENTS_DIR: Path = BASE_DIR / "contents"
    UPLOADS_DIR: Path = BASE_DIR / "uploads"
    
    @property
    def admin_ids_list(self) -> List[int]:
        """Retorna lista de IDs de administradores"""
        if not self.TELEGRAM_ADMIN_IDS:
            return []
        return [int(id.strip()) for id in self.TELEGRAM_ADMIN_IDS.split(",") if id.strip()]
    
    @property
    def notificar_dias_list(self) -> List[int]:
        """Retorna lista de dias para notificar antes do vencimento"""
        return [int(d.strip()) for d in self.NOTIFICAR_DIAS_ANTES.split(",") if d.strip()]
    
    @property
    def efipay_base_url(self) -> str:
        """Retorna URL base da API Efipay"""
        if self.EFIPAY_SANDBOX:
            return "https://api-pix-h.gerencianet.com.br"
        return "https://api-pix.gerencianet.com.br"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# Instância global de configurações
settings = Settings()

# Criar diretórios necessários
settings.CONTENTS_DIR.mkdir(exist_ok=True)
settings.UPLOADS_DIR.mkdir(exist_ok=True)
