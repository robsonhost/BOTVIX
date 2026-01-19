"""Serviço de gerenciamento de assinaturas"""
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import and_
from typing import Optional
from database import (
    Usuario, Assinatura, Plano, StatusAssinatura, StatusPagamento
)
from config import settings
from loguru import logger


class AssinaturaService:
    """Classe para gerenciar assinaturas"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def obter_ou_criar_usuario(self, telegram_id: int, username: str = None, nome: str = None) -> Usuario:
        """Obtém ou cria um usuário"""
        usuario = self.db.query(Usuario).filter(Usuario.telegram_id == telegram_id).first()
        
        if not usuario:
            usuario = Usuario(
                telegram_id=telegram_id,
                username=username,
                nome=nome
            )
            self.db.add(usuario)
            self.db.commit()
            self.db.refresh(usuario)
            logger.info(f"Novo usuário criado: {telegram_id}")
        
        return usuario
    
    def obter_assinatura_ativa(self, usuario_id: int) -> Optional[Assinatura]:
        """Obtém assinatura ativa de um usuário"""
        return self.db.query(Assinatura).filter(
            and_(
                Assinatura.usuario_id == usuario_id,
                Assinatura.status == StatusAssinatura.ATIVA,
                Assinatura.data_vencimento > datetime.utcnow()
            )
        ).first()
    
    def criar_assinatura(
        self,
        usuario_id: int,
        plano_id: int,
        data_inicio: datetime = None
    ) -> Assinatura:
        """Cria uma nova assinatura"""
        plano = self.db.query(Plano).filter(Plano.id == plano_id).first()
        if not plano:
            raise ValueError(f"Plano {plano_id} não encontrado")
        
        if not data_inicio:
            data_inicio = datetime.utcnow()
        
        data_vencimento = data_inicio + timedelta(days=plano.dias_duracao)
        
        # Desativar assinaturas antigas
        self.db.query(Assinatura).filter(
            and_(
                Assinatura.usuario_id == usuario_id,
                Assinatura.status == StatusAssinatura.ATIVA
            )
        ).update({"status": StatusAssinatura.CANCELADA})
        
        assinatura = Assinatura(
            usuario_id=usuario_id,
            plano_id=plano_id,
            status=StatusAssinatura.ATIVA,
            data_inicio=data_inicio,
            data_vencimento=data_vencimento
        )
        
        self.db.add(assinatura)
        self.db.commit()
        self.db.refresh(assinatura)
        
        logger.info(f"Assinatura criada: Usuário {usuario_id}, Plano {plano_id}")
        return assinatura
    
    def renovar_assinatura(self, assinatura_id: int) -> Assinatura:
        """Renova uma assinatura existente"""
        assinatura = self.db.query(Assinatura).filter(Assinatura.id == assinatura_id).first()
        if not assinatura:
            raise ValueError(f"Assinatura {assinatura_id} não encontrada")
        
        plano = assinatura.plano
        data_inicio = datetime.utcnow()
        data_vencimento = data_inicio + timedelta(days=plano.dias_duracao)
        
        assinatura.status = StatusAssinatura.ATIVA
        assinatura.data_inicio = data_inicio
        assinatura.data_vencimento = data_vencimento
        assinatura.data_atualizacao = datetime.utcnow()
        
        self.db.commit()
        self.db.refresh(assinatura)
        
        logger.info(f"Assinatura renovada: {assinatura_id}")
        return assinatura
    
    def verificar_vencimentos(self) -> list:
        """Verifica assinaturas vencidas e atualiza status"""
        agora = datetime.utcnow()
        
        assinaturas_vencidas = self.db.query(Assinatura).filter(
            and_(
                Assinatura.status == StatusAssinatura.ATIVA,
                Assinatura.data_vencimento <= agora
            )
        ).all()
        
        for assinatura in assinaturas_vencidas:
            assinatura.status = StatusAssinatura.VENCIDA
            assinatura.data_atualizacao = datetime.utcnow()
            logger.info(f"Assinatura vencida: {assinatura.id} - Usuário {assinatura.usuario_id}")
        
        self.db.commit()
        return assinaturas_vencidas
    
    def obter_assinaturas_para_notificar(self, dias: int) -> list:
        """Obtém assinaturas que vencem em X dias"""
        data_limite = datetime.utcnow() + timedelta(days=dias)
        
        return self.db.query(Assinatura).filter(
            and_(
                Assinatura.status == StatusAssinatura.ATIVA,
                Assinatura.data_vencimento <= data_limite,
                Assinatura.data_vencimento > datetime.utcnow()
            )
        ).all()
    
    def verificar_acesso(self, usuario_id: int) -> bool:
        """Verifica se usuário tem acesso ativo"""
        assinatura = self.obter_assinatura_ativa(usuario_id)
        return assinatura is not None
