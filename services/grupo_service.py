"""Serviço de gerenciamento de grupos Telegram"""
from telegram import Bot
from telegram.error import TelegramError
from typing import Optional
from config import settings
from loguru import logger


class GrupoService:
    """Classe para gerenciar grupos VIP"""
    
    def __init__(self, bot: Bot):
        self.bot = bot
        self.group_id = settings.TELEGRAM_GROUP_VIP_ID
    
    def adicionar_usuario(self, telegram_id: int) -> bool:
        """
        Adiciona usuário ao grupo VIP
        
        Args:
            telegram_id: ID do Telegram do usuário
        
        Returns:
            True se adicionado com sucesso, False caso contrário
        """
        if not self.group_id:
            logger.warning("ID do grupo VIP não configurado")
            return False
        
        try:
            # Criar link de convite temporário (válido por 1 dia)
            invite_link = self.bot.create_chat_invite_link(
                chat_id=self.group_id,
                member_limit=1,
                expire_date=None  # Link permanente, mas com limite de 1 uso
            )
            
            # Enviar link para o usuário
            self.bot.send_message(
                chat_id=telegram_id,
                text=f"🎉 Bem-vindo ao grupo VIP!\n\n"
                     f"Use este link para entrar:\n{invite_link.invite_link}\n\n"
                     f"⚠️ Este link é único e expira após o uso."
            )
            
            logger.info(f"Usuário {telegram_id} adicionado ao grupo VIP")
            return True
            
        except TelegramError as e:
            logger.error(f"Erro ao adicionar usuário {telegram_id} ao grupo: {e}")
            return False
    
    def remover_usuario(self, telegram_id: int) -> bool:
        """
        Remove usuário do grupo VIP
        
        Args:
            telegram_id: ID do Telegram do usuário
        
        Returns:
            True se removido com sucesso, False caso contrário
        """
        if not self.group_id:
            return False
        
        try:
            self.bot.ban_chat_member(
                chat_id=self.group_id,
                user_id=telegram_id,
                until_date=None  # Ban permanente
            )
            
            logger.info(f"Usuário {telegram_id} removido do grupo VIP")
            return True
            
        except TelegramError as e:
            logger.error(f"Erro ao remover usuário {telegram_id} do grupo: {e}")
            return False
    
    def verificar_membro(self, telegram_id: int) -> bool:
        """
        Verifica se usuário é membro do grupo
        
        Args:
            telegram_id: ID do Telegram do usuário
        
        Returns:
            True se é membro, False caso contrário
        """
        if not self.group_id:
            return False
        
        try:
            member = self.bot.get_chat_member(
                chat_id=self.group_id,
                user_id=telegram_id
            )
            
            # Verificar se é membro ativo (não banido, não saiu)
            return member.status in ["member", "administrator", "creator"]
            
        except TelegramError as e:
            logger.error(f"Erro ao verificar membro {telegram_id}: {e}")
            return False
