"""Endpoints do painel administrativo"""
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from database import get_db, Usuario, Assinatura, Pagamento, Conteudo, Plano, Log, StatusPagamento
from services import ConteudoService
from config import settings
from typing import List, Optional
from datetime import datetime
from pydantic import BaseModel
from loguru import logger
import os
from pathlib import Path

router = APIRouter(prefix="/admin", tags=["admin"])


# Schemas
class PlanoCreate(BaseModel):
    nome: str
    descricao: Optional[str] = None
    valor: float
    dias_duracao: int = 30


class ConteudoCreate(BaseModel):
    nome: str
    descricao: Optional[str] = None
    categoria: Optional[str] = None


def verificar_admin(telegram_id: int):
    """Verifica se usuário é administrador"""
    if telegram_id not in settings.admin_ids_list:
        raise HTTPException(status_code=403, detail="Acesso negado")
    return True


@router.get("/usuarios")
async def listar_usuarios(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Lista usuários"""
    usuarios = db.query(Usuario).offset(skip).limit(limit).all()
    return usuarios


@router.get("/assinaturas")
async def listar_assinaturas(
    status: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Lista assinaturas"""
    query = db.query(Assinatura)
    
    if status:
        query = query.filter(Assinatura.status == status)
    
    assinaturas = query.offset(skip).limit(limit).all()
    return assinaturas


@router.get("/pagamentos")
async def listar_pagamentos(
    status: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Lista pagamentos"""
    query = db.query(Pagamento)
    
    if status:
        query = query.filter(Pagamento.status == status)
    
    pagamentos = query.order_by(Pagamento.data_criacao.desc()).offset(skip).limit(limit).all()
    return pagamentos


@router.post("/planos")
async def criar_plano(
    plano: PlanoCreate,
    db: Session = Depends(get_db)
):
    """Cria um novo plano"""
    novo_plano = Plano(
        nome=plano.nome,
        descricao=plano.descricao,
        valor=plano.valor,
        dias_duracao=plano.dias_duracao
    )
    
    db.add(novo_plano)
    db.commit()
    db.refresh(novo_plano)
    
    logger.info(f"Plano criado: {novo_plano.id} - {novo_plano.nome}")
    
    return novo_plano


@router.get("/planos")
async def listar_planos(db: Session = Depends(get_db)):
    """Lista planos"""
    planos = db.query(Plano).filter(Plano.ativo == True).all()
    return planos


@router.post("/conteudos/upload")
async def upload_conteudo(
    file: UploadFile = File(...),
    nome: str = Form(None),
    descricao: str = Form(None),
    categoria: str = Form(None),
    db: Session = Depends(get_db)
):
    """Upload de conteúdo"""
    if not nome:
        nome = file.filename
    
    # Salvar arquivo
    arquivo_path = f"{datetime.now().timestamp()}_{file.filename}"
    caminho_completo = settings.CONTENTS_DIR / arquivo_path
    
    with open(caminho_completo, "wb") as f:
        content = await file.read()
        f.write(content)
    
    # Criar registro no banco
    conteudo = Conteudo(
        nome=nome,
        descricao=descricao,
        categoria=categoria,
        arquivo_path=arquivo_path,
        arquivo_tipo=file.content_type,
        arquivo_tamanho=len(content)
    )
    
    db.add(conteudo)
    db.commit()
    db.refresh(conteudo)
    
    logger.info(f"Conteúdo uploadado: {conteudo.id} - {nome}")
    
    # Notificar usuários sobre novo conteúdo
    try:
        from bot.bot import create_bot
        from services.telegram_notifications import notificar_novo_conteudo
        
        bot_app = create_bot()
        await bot_app.initialize()
        bot = bot_app.bot
        
        await notificar_novo_conteudo(
            bot=bot,
            nome_conteudo=nome,
            categoria=categoria
        )
        
        await bot_app.shutdown()
    except Exception as e:
        logger.error(f"Erro ao notificar novo conteúdo: {e}")
    
    return conteudo


@router.get("/conteudos")
async def listar_conteudos_admin(
    categoria: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Lista conteúdos"""
    conteudo_service = ConteudoService(db)
    conteudos = conteudo_service.listar_conteudos(categoria=categoria)
    return conteudos


@router.delete("/conteudos/{conteudo_id}")
async def deletar_conteudo(
    conteudo_id: int,
    db: Session = Depends(get_db)
):
    """Deleta um conteúdo"""
    conteudo = db.query(Conteudo).filter(Conteudo.id == conteudo_id).first()
    
    if not conteudo:
        raise HTTPException(status_code=404, detail="Conteúdo não encontrado")
    
    # Deletar arquivo
    arquivo_path = settings.CONTENTS_DIR / conteudo.arquivo_path
    if arquivo_path.exists():
        arquivo_path.unlink()
    
    db.delete(conteudo)
    db.commit()
    
    logger.info(f"Conteúdo deletado: {conteudo_id}")
    
    return {"status": "deleted"}


@router.get("/logs")
async def listar_logs(
    tipo: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Lista logs do sistema"""
    query = db.query(Log)
    
    if tipo:
        query = query.filter(Log.tipo == tipo)
    
    logs = query.order_by(Log.data_criacao.desc()).offset(skip).limit(limit).all()
    return logs


@router.get("/charts/payments")
async def obter_dados_grafico_pagamentos(
    days: int = 30,
    db: Session = Depends(get_db)
):
    """Obtém dados para gráfico de pagamentos"""
    from datetime import datetime, timedelta
    from sqlalchemy import func
    
    data_inicio = datetime.utcnow() - timedelta(days=days)
    
    # Agrupar por dia
    pagamentos = db.query(
        func.date(Pagamento.data_criacao).label('data'),
        func.count(Pagamento.id).label('total'),
        func.sum(Pagamento.valor).label('valor_total')
    ).filter(
        Pagamento.data_criacao >= data_inicio,
        Pagamento.status == StatusPagamento.APROVADO
    ).group_by(
        func.date(Pagamento.data_criacao)
    ).order_by('data').all()
    
    labels = []
    values = []
    
    for p in pagamentos:
        labels.append(p.data.strftime('%d/%m'))
        values.append(float(p.valor_total or 0))
    
    return {
        "labels": labels,
        "values": values
    }


@router.get("/charts/subscriptions")
async def obter_dados_grafico_assinaturas(
    db: Session = Depends(get_db)
):
    """Obtém dados para gráfico de assinaturas por status"""
    from sqlalchemy import func
    
    stats = db.query(
        Assinatura.status,
        func.count(Assinatura.id).label('total')
    ).group_by(Assinatura.status).all()
    
    labels = []
    values = []
    
    for stat in stats:
        labels.append(stat.status.capitalize())
        values.append(stat.total)
    
    return {
        "labels": labels,
        "values": values
    }


@router.get("/activity")
async def obter_atividade_recente(
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Obtém atividade recente do sistema"""
    logs = db.query(Log).order_by(Log.data_criacao.desc()).limit(limit).all()
    
    return [
        {
            "id": log.id,
            "tipo": log.tipo,
            "mensagem": log.mensagem,
            "usuario_id": log.usuario_id,
            "data_criacao": log.data_criacao.isoformat() if log.data_criacao else None
        }
        for log in logs
    ]


@router.post("/notificacoes/enviar")
async def enviar_notificacao_geral(
    tipo: str = Form(...),
    titulo: str = Form(None),
    mensagem: str = Form(...)
):
    """Envia notificação para todos os assinantes ativos"""
    try:
        from bot.bot import create_bot
        from services.telegram_notifications import notificar_atualizacao_grupo
        
        bot_app = create_bot()
        await bot_app.initialize()
        bot = bot_app.bot
        
        await notificar_atualizacao_grupo(
            bot=bot,
            tipo=tipo,
            titulo=titulo,
            conteudo=mensagem
        )
        
        await bot_app.shutdown()
        
        return {"status": "success", "message": "Notificação enviada com sucesso"}
    except Exception as e:
        logger.error(f"Erro ao enviar notificação: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/promocoes/enviar")
async def enviar_promocao(
    titulo: str = Form(...),
    descricao: str = Form(...),
    desconto: float = Form(None),
    valido_ate: str = Form(None)
):
    """Envia promoção para todos os usuários"""
    try:
        from bot.bot import create_bot
        from services.telegram_notifications import notificar_promocao_geral
        
        bot_app = create_bot()
        await bot_app.initialize()
        bot = bot_app.bot
        
        await notificar_promocao_geral(
            bot=bot,
            titulo_promocao=titulo,
            descricao=descricao,
            desconto=desconto,
            valido_ate=valido_ate
        )
        
        await bot_app.shutdown()
        
        return {"status": "success", "message": "Promoção enviada com sucesso"}
    except Exception as e:
        logger.error(f"Erro ao enviar promoção: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/empresa")
async def obter_dados_empresa():
    """Obtém dados da empresa"""
    return {
        "nome": getattr(settings, 'EMPRESA_NOME', 'BOTVIX'),
        "suporte_whatsapp": getattr(settings, 'EMPRESA_SUPORTE_WHATSAPP', ''),
        "email": getattr(settings, 'EMPRESA_EMAIL', ''),
        "site": getattr(settings, 'EMPRESA_SITE', '')
    }


@router.post("/empresa")
async def atualizar_dados_empresa(
    nome: str = Form(None),
    suporte_whatsapp: str = Form(None),
    email: str = Form(None),
    site: str = Form(None)
):
    """Atualiza dados da empresa"""
    # Nota: Em produção, você deve salvar isso no banco de dados ou arquivo de configuração
    # Por enquanto, apenas retorna sucesso
    logger.info(f"Dados da empresa atualizados: nome={nome}, suporte={suporte_whatsapp}")
    return {"status": "success", "message": "Dados atualizados (salvar em banco de dados em produção)"}


@router.get("/stats")
async def obter_estatisticas(db: Session = Depends(get_db)):
    """Obtém estatísticas gerais"""
    from sqlalchemy import func
    from datetime import datetime, timedelta
    
    total_usuarios = db.query(Usuario).count()
    assinaturas_ativas = db.query(Assinatura).filter(
        Assinatura.status == "ativa"
    ).count()
    total_pagamentos = db.query(Pagamento).filter(
        Pagamento.status == "aprovado"
    ).count()
    total_conteudos = db.query(Conteudo).filter(Conteudo.ativo == True).count()
    
    # Receita total
    receita_total = db.query(func.sum(Pagamento.valor)).filter(
        Pagamento.status == StatusPagamento.APROVADO
    ).scalar() or 0
    
    # Receita do mês
    mes_inicio = datetime.utcnow().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    receita_mes = db.query(func.sum(Pagamento.valor)).filter(
        Pagamento.status == StatusPagamento.APROVADO,
        Pagamento.data_aprovacao >= mes_inicio
    ).scalar() or 0
    
    return {
        "total_usuarios": total_usuarios,
        "assinaturas_ativas": assinaturas_ativas,
        "total_pagamentos": total_pagamentos,
        "total_conteudos": total_conteudos,
        "receita_total": float(receita_total),
        "receita_mes": float(receita_mes)
    }
