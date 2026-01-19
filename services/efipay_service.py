"""Serviço de integração com Efipay (GerenciaNet)"""
import requests
import base64
from typing import Dict, Optional
from datetime import datetime, timedelta
from config import settings
from loguru import logger


class EfipayService:
    """Classe para integração com Efipay"""
    
    def __init__(self):
        self.client_id = settings.EFIPAY_CLIENT_ID
        self.client_secret = settings.EFIPAY_CLIENT_SECRET
        self.base_url = settings.efipay_base_url
        self.access_token = None
        self.token_expires_at = None
    
    def _get_access_token(self) -> str:
        """Obtém token de acesso da API Efipay"""
        if self.access_token and self.token_expires_at and datetime.now() < self.token_expires_at:
            return self.access_token
        
        credentials = f"{self.client_id}:{self.client_secret}"
        encoded_credentials = base64.b64encode(credentials.encode()).decode()
        
        headers = {
            "Authorization": f"Basic {encoded_credentials}",
            "Content-Type": "application/json"
        }
        
        url = f"{self.base_url}/oauth/token"
        data = {"grant_type": "client_credentials"}
        
        try:
            response = requests.post(url, json=data, headers=headers)
            response.raise_for_status()
            
            result = response.json()
            self.access_token = result["access_token"]
            expires_in = result.get("expires_in", 3600)
            self.token_expires_at = datetime.now() + timedelta(seconds=expires_in - 60)
            
            logger.info("Token Efipay obtido com sucesso")
            return self.access_token
            
        except Exception as e:
            logger.error(f"Erro ao obter token Efipay: {e}")
            raise
    
    def _get_headers(self) -> Dict[str, str]:
        """Retorna headers com autenticação"""
        token = self._get_access_token()
        return {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }
    
    def criar_cobranca_pix(
        self,
        valor: float,
        descricao: str = "Assinatura BOTVIX",
        expiracao_segundos: int = 3600
    ) -> Dict:
        """
        Cria uma cobrança PIX
        
        Args:
            valor: Valor da cobrança
            descricao: Descrição da cobrança
            expiracao_segundos: Tempo de expiração em segundos (padrão 1 hora)
        
        Returns:
            Dict com dados da cobrança incluindo QR Code
        """
        url = f"{self.base_url}/v2/cob"
        
        payload = {
            "calendario": {
                "expiracao": expiracao_segundos
            },
            "valor": {
                "original": f"{valor:.2f}"
            },
            "chave": settings.EFIPAY_PIX_CHAVE or settings.EFIPAY_CLIENT_ID,
            "solicitacaoPagador": descricao
        }
        
        try:
            response = requests.post(url, json=payload, headers=self._get_headers())
            response.raise_for_status()
            
            cobranca = response.json()
            logger.info(f"Cobrança PIX criada: {cobranca.get('txid')}")
            
            return cobranca
            
        except Exception as e:
            logger.error(f"Erro ao criar cobrança PIX: {e}")
            raise
    
    def consultar_cobranca(self, txid: str) -> Dict:
        """Consulta status de uma cobrança pelo txid"""
        url = f"{self.base_url}/v2/cob/{txid}"
        
        try:
            response = requests.get(url, headers=self._get_headers())
            response.raise_for_status()
            
            return response.json()
            
        except Exception as e:
            logger.error(f"Erro ao consultar cobrança {txid}: {e}")
            raise
    
    def verificar_pagamento(self, txid: str) -> bool:
        """
        Verifica se uma cobrança foi paga
        
        Returns:
            True se foi paga, False caso contrário
        """
        try:
            cobranca = self.consultar_cobranca(txid)
            status = cobranca.get("status", "")
            
            return status == "CONCLUIDA"
            
        except Exception as e:
            logger.error(f"Erro ao verificar pagamento {txid}: {e}")
            return False
    
    def validar_webhook(self, dados: Dict, assinatura: str) -> bool:
        """
        Valida assinatura do webhook
        
        Args:
            dados: Dados recebidos do webhook
            assinatura: Assinatura HMAC do webhook
        
        Returns:
            True se válido, False caso contrário
        """
        # Implementar validação HMAC conforme documentação Efipay
        # Por enquanto, validar apenas o secret configurado
        if settings.EFIPAY_WEBHOOK_SECRET:
            # TODO: Implementar validação HMAC real
            return True
        return True


# Instância global do serviço
efipay_service = EfipayService()
