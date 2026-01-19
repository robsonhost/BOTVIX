"""Modelos do banco de dados"""
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, ForeignKey, Text, Enum as SQLEnum
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime
import enum

Base = declarative_base()


class StatusAssinatura(str, enum.Enum):
    """Status da assinatura"""
    ATIVA = "ativa"
    VENCIDA = "vencida"
    CANCELADA = "cancelada"
    PENDENTE = "pendente"


class StatusPagamento(str, enum.Enum):
    """Status do pagamento"""
    PENDENTE = "pendente"
    APROVADO = "aprovado"
    RECUSADO = "recusado"
    CANCELADO = "cancelado"


class Usuario(Base):
    """Modelo de usuário"""
    __tablename__ = "usuarios"
    
    id = Column(Integer, primary_key=True, index=True)
    telegram_id = Column(Integer, unique=True, index=True, nullable=True)
    whatsapp_numero = Column(String(20), nullable=True, index=True)  # Formato: 5511999999999
    username = Column(String(255), nullable=True)
    nome = Column(String(255), nullable=True)
    data_cadastro = Column(DateTime, default=datetime.utcnow)
    ativo = Column(Boolean, default=True)
    
    # Relacionamentos
    assinaturas = relationship("Assinatura", back_populates="usuario", cascade="all, delete-orphan")
    pagamentos = relationship("Pagamento", back_populates="usuario", cascade="all, delete-orphan")
    downloads = relationship("Download", back_populates="usuario", cascade="all, delete-orphan")


class Plano(Base):
    """Modelo de plano de assinatura"""
    __tablename__ = "planos"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(255), nullable=False)
    descricao = Column(Text, nullable=True)
    valor = Column(Float, nullable=False)
    dias_duracao = Column(Integer, default=30)
    ativo = Column(Boolean, default=True)
    data_criacao = Column(DateTime, default=datetime.utcnow)
    
    # Relacionamentos
    assinaturas = relationship("Assinatura", back_populates="plano")


class Assinatura(Base):
    """Modelo de assinatura"""
    __tablename__ = "assinaturas"
    
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    plano_id = Column(Integer, ForeignKey("planos.id"), nullable=False)
    status = Column(SQLEnum(StatusAssinatura), default=StatusAssinatura.PENDENTE)
    data_inicio = Column(DateTime, nullable=False)
    data_vencimento = Column(DateTime, nullable=False)
    data_criacao = Column(DateTime, default=datetime.utcnow)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relacionamentos
    usuario = relationship("Usuario", back_populates="assinaturas")
    plano = relationship("Plano", back_populates="assinaturas")
    pagamentos = relationship("Pagamento", back_populates="assinatura")


class Pagamento(Base):
    """Modelo de pagamento"""
    __tablename__ = "pagamentos"
    
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    assinatura_id = Column(Integer, ForeignKey("assinaturas.id"), nullable=True)
    plano_id = Column(Integer, ForeignKey("planos.id"), nullable=False)
    
    # Dados Efipay
    txid = Column(String(255), unique=True, index=True, nullable=False)
    valor = Column(Float, nullable=False)
    status = Column(SQLEnum(StatusPagamento), default=StatusPagamento.PENDENTE)
    
    # PIX
    qr_code = Column(Text, nullable=True)
    qr_code_image = Column(String(500), nullable=True)
    pix_copia_cola = Column(Text, nullable=True)
    
    # Datas
    data_criacao = Column(DateTime, default=datetime.utcnow)
    data_aprovacao = Column(DateTime, nullable=True)
    data_expiracao = Column(DateTime, nullable=True)
    
    # Relacionamentos
    usuario = relationship("Usuario", back_populates="pagamentos")
    assinatura = relationship("Assinatura", back_populates="pagamentos")
    plano = relationship("Plano")


class Conteudo(Base):
    """Modelo de conteúdo digital"""
    __tablename__ = "conteudos"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(255), nullable=False)
    descricao = Column(Text, nullable=True)
    categoria = Column(String(100), nullable=True)
    arquivo_path = Column(String(500), nullable=False)
    arquivo_tipo = Column(String(50), nullable=True)
    arquivo_tamanho = Column(Integer, nullable=True)
    ativo = Column(Boolean, default=True)
    data_upload = Column(DateTime, default=datetime.utcnow)
    
    # Relacionamentos
    downloads = relationship("Download", back_populates="conteudo", cascade="all, delete-orphan")


class Download(Base):
    """Modelo de download"""
    __tablename__ = "downloads"
    
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    conteudo_id = Column(Integer, ForeignKey("conteudos.id"), nullable=False)
    data_download = Column(DateTime, default=datetime.utcnow)
    
    # Relacionamentos
    usuario = relationship("Usuario", back_populates="downloads")
    conteudo = relationship("Conteudo", back_populates="downloads")


class Log(Base):
    """Modelo de log do sistema"""
    __tablename__ = "logs"
    
    id = Column(Integer, primary_key=True, index=True)
    tipo = Column(String(50), nullable=False)  # info, warning, error, payment, etc
    mensagem = Column(Text, nullable=False)
    usuario_id = Column(Integer, nullable=True)
    dados_extras = Column(Text, nullable=True)  # JSON
    data_criacao = Column(DateTime, default=datetime.utcnow)
