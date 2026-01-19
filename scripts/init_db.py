"""Script para inicializar banco de dados"""
from database import init_db
from database.models import Plano
from database.database import SessionLocal
from config import settings
from loguru import logger

def criar_plano_padrao():
    """Cria plano padrão se não existir"""
    db = SessionLocal()
    
    try:
        plano_existente = db.query(Plano).filter(Plano.ativo == True).first()
        
        if not plano_existente:
            plano = Plano(
                nome="Plano Mensal",
                descricao="Acesso VIP mensal ao grupo e conteúdos",
                valor=settings.ASSINATURA_VALOR,
                dias_duracao=settings.ASSINATURA_DIAS
            )
            db.add(plano)
            db.commit()
            logger.info(f"Plano padrão criado: {plano.nome} - R$ {plano.valor:.2f}")
        else:
            logger.info("Plano padrão já existe")
    
    except Exception as e:
        logger.error(f"Erro ao criar plano padrão: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    logger.info("Inicializando banco de dados...")
    init_db()
    logger.info("Banco de dados inicializado")
    
    logger.info("Criando plano padrão...")
    criar_plano_padrao()
    logger.info("Inicialização concluída!")
