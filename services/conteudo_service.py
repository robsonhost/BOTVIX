"""Serviço de gerenciamento de conteúdos"""
from sqlalchemy.orm import Session
from typing import List, Optional
from database import Conteudo, Download, Usuario
from datetime import datetime
from pathlib import Path
from config import settings
from loguru import logger


class ConteudoService:
    """Classe para gerenciar conteúdos digitais"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def listar_conteudos(
        self,
        categoria: Optional[str] = None,
        ativo: bool = True
    ) -> List[Conteudo]:
        """Lista conteúdos disponíveis"""
        query = self.db.query(Conteudo)
        
        if categoria:
            query = query.filter(Conteudo.categoria == categoria)
        
        if ativo:
            query = query.filter(Conteudo.ativo == True)
        
        return query.all()
    
    def obter_conteudo(self, conteudo_id: int) -> Optional[Conteudo]:
        """Obtém um conteúdo específico"""
        return self.db.query(Conteudo).filter(Conteudo.id == conteudo_id).first()
    
    def registrar_download(self, usuario_id: int, conteudo_id: int) -> Download:
        """Registra um download"""
        download = Download(
            usuario_id=usuario_id,
            conteudo_id=conteudo_id
        )
        
        self.db.add(download)
        self.db.commit()
        self.db.refresh(download)
        
        logger.info(f"Download registrado: Usuário {usuario_id}, Conteúdo {conteudo_id}")
        return download
    
    def obter_categorias(self) -> List[str]:
        """Obtém lista de categorias únicas"""
        categorias = self.db.query(Conteudo.categoria).distinct().all()
        return [cat[0] for cat in categorias if cat[0]]
    
    def obter_caminho_arquivo(self, conteudo: Conteudo) -> Path:
        """Obtém caminho completo do arquivo"""
        return settings.CONTENTS_DIR / conteudo.arquivo_path
