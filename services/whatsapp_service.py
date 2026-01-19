"""Serviço de integração com WhatsApp"""
import requests
from typing import Optional, Dict, List
from config import settings
from loguru import logger
from urllib.parse import urlencode


class WhatsAppService:
    """Classe para gerenciar integração com WhatsApp"""
    
    def __init__(self):
        self.api_url = settings.WHATSAPP_API_URL or "https://bet.robsonhost.com.br/webservice/"
        self.api_name = settings.WHATSAPP_API_NAME or settings.WHATSAPP_INSTANCE_ID or ""
        self.api_token = settings.WHATSAPP_API_TOKEN
        self.group_id = settings.WHATSAPP_GROUP_VIP_ID
        self.enabled = settings.WHATSAPP_ENABLED
    
    def _formatar_numero(self, numero: str) -> str:
        """
        Formata número para o padrão da API (DDD+Número)
        
        Args:
            numero: Número no formato internacional (5511999999999)
        
        Returns:
            Número formatado (11999999999)
        """
        # Remove espaços e caracteres especiais
        numero = numero.replace(" ", "").replace("-", "").replace("(", "").replace(")", "")
        
        # Se começar com 55 (Brasil), remove
        if numero.startswith("55"):
            numero = numero[2:]
        
        # Se começar com +55, remove
        if numero.startswith("+55"):
            numero = numero[3:]
        
        return numero
    
    def enviar_mensagem(
        self,
        numero: str,
        mensagem: str,
        tipo: str = "text"
    ) -> bool:
        """
        Envia mensagem via WhatsApp usando API personalizada
        
        Args:
            numero: Número do WhatsApp (formato: 5511999999999 ou 11999999999)
            mensagem: Texto da mensagem
            tipo: Tipo de mensagem (não usado nesta API, mas mantido para compatibilidade)
        
        Returns:
            True se enviado com sucesso, False caso contrário
        """
        if not self.enabled:
            logger.warning("WhatsApp não está habilitado")
            return False
        
        if not self.api_name or not self.api_token:
            logger.warning("Nome ou token da API WhatsApp não configurados")
            return False
        
        try:
            # Formatar número
            numero_formatado = self._formatar_numero(numero)
            
            # Preparar parâmetros para GET
            params = {
                "name": self.api_name,
                "token": self.api_token,
                "number": numero_formatado,
                "message": mensagem
            }
            
            # Fazer requisição GET
            response = requests.get(
                self.api_url,
                params=params,
                timeout=10
            )
            
            response.raise_for_status()
            
            logger.info(f"Mensagem WhatsApp enviada para {numero_formatado}")
            logger.debug(f"Resposta da API: {response.text}")
            
            return True
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Erro ao enviar mensagem WhatsApp: {e}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"Resposta do servidor: {e.response.text}")
            return False
        except Exception as e:
            logger.error(f"Erro inesperado ao enviar mensagem WhatsApp: {e}")
            return False
    
    def adicionar_grupo(
        self,
        numero: str
    ) -> bool:
        """
        Adiciona usuário ao grupo VIP do WhatsApp
        
        Nota: Esta API específica não tem endpoint para adicionar ao grupo.
        Você pode enviar uma mensagem com o link do grupo ou implementar
        a lógica conforme sua necessidade.
        
        Args:
            numero: Número do WhatsApp (formato: 5511999999999)
        
        Returns:
            True se processado com sucesso, False caso contrário
        """
        if not self.enabled:
            return False
        
        # Como a API não tem endpoint de grupo, podemos enviar uma mensagem
        # com o link do grupo ou instruções
        if self.group_id:
            mensagem = (
                "🎉 Bem-vindo ao grupo VIP!\n\n"
                f"Use este link para entrar:\n{self.group_id}\n\n"
                "⚠️ Este link é único e expira após o uso."
            )
            return self.enviar_mensagem(numero, mensagem)
        
        logger.warning("ID do grupo WhatsApp não configurado")
        return False
    
    def remover_grupo(
        self,
        numero: str
    ) -> bool:
        """
        Remove usuário do grupo VIP do WhatsApp
        
        Nota: Esta API específica não tem endpoint para remover do grupo.
        Você pode enviar uma notificação ou implementar a lógica conforme sua necessidade.
        
        Args:
            numero: Número do WhatsApp (formato: 5511999999999)
        
        Returns:
            True se processado com sucesso, False caso contrário
        """
        if not self.enabled:
            return False
        
        # Como a API não tem endpoint de grupo, apenas logamos
        # Você pode implementar lógica adicional aqui se necessário
        logger.info(f"Usuário {numero} deve ser removido do grupo (implementar lógica adicional se necessário)")
        return True
    
    def enviar_notificacao_pagamento(
        self,
        numero: str,
        valor: float,
        txid: str
    ) -> bool:
        """Envia notificação de pagamento confirmado"""
        mensagem = (
            "✅ *Pagamento Confirmado!*\n\n"
            f"Valor: R$ {valor:.2f}\n"
            f"ID: {txid}\n\n"
            "Sua assinatura foi ativada com sucesso!\n"
            "Agora você tem acesso ao grupo VIP e todos os conteúdos."
        )
        
        return self.enviar_mensagem(numero, mensagem)
    
    def enviar_notificacao_vencimento(
        self,
        numero: str,
        dias: int
    ) -> bool:
        """Envia notificação de vencimento próximo"""
        if dias == 0:
            mensagem = (
                "🔴 *Sua assinatura vence HOJE!*\n\n"
                "Renove agora para não perder o acesso:\n"
                "Entre em contato para renovar."
            )
        elif dias == 1:
            mensagem = (
                "⚠️ *Sua assinatura vence AMANHÃ!*\n\n"
                "Renove agora para continuar tendo acesso:\n"
                "Entre em contato para renovar."
            )
        else:
            mensagem = (
                f"📅 *Sua assinatura vence em {dias} dias!*\n\n"
                "Renove agora para continuar tendo acesso:\n"
                "Entre em contato para renovar."
            )
        
        return self.enviar_mensagem(numero, mensagem)
    
    def enviar_notificacao_expirada(
        self,
        numero: str
    ) -> bool:
        """Envia notificação de assinatura expirada"""
        mensagem = (
            "⚠️ *Sua assinatura expirou!*\n\n"
            "Você foi removido do grupo VIP.\n"
            "Para continuar tendo acesso, renove sua assinatura:\n"
            "Entre em contato para renovar."
        )
        
        return self.enviar_mensagem(numero, mensagem)


# Instância global do serviço
whatsapp_service = WhatsAppService()
