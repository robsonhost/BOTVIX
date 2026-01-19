"""Handlers do bot Telegram"""
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from sqlalchemy.orm import Session
from database import get_db, Pagamento, StatusPagamento, Plano, Log
from services import (
    AssinaturaService, GrupoService, ConteudoService, efipay_service
)
from config import settings
from datetime import datetime, timedelta
from loguru import logger
import qrcode
from io import BytesIO
import base64


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler do comando /start"""
    db = next(get_db())
    user = update.effective_user
    
    try:
        assinatura_service = AssinaturaService(db)
        usuario = assinatura_service.obter_ou_criar_usuario(
            telegram_id=user.id,
            username=user.username,
            nome=user.full_name
        )
        
        # Verificar se tem assinatura ativa
        assinatura = assinatura_service.obter_assinatura_ativa(usuario.id)
        
        if assinatura:
            dias_restantes = (assinatura.data_vencimento - datetime.utcnow()).days
            mensagem = (
                f"✅ Olá, {user.first_name}!\n\n"
                f"Você possui uma assinatura ATIVA.\n"
                f"📅 Vence em {dias_restantes} dias.\n\n"
                f"Use /menu para acessar os conteúdos."
            )
        else:
            mensagem = (
                f"👋 Bem-vindo ao BOTVIX, {user.first_name}!\n\n"
                f"🔐 Acesso VIP a conteúdos exclusivos\n"
                f"💰 Assinatura mensal: R$ {settings.ASSINATURA_VALOR:.2f}\n\n"
                f"Use /assinar para começar!"
            )
        
        await update.message.reply_text(mensagem)
        
    except Exception as e:
        logger.error(f"Erro no comando start: {e}")
        await update.message.reply_text("❌ Ocorreu um erro. Tente novamente.")
    finally:
        db.close()


async def assinar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler do comando /assinar"""
    db = next(get_db())
    user = update.effective_user
    
    try:
        assinatura_service = AssinaturaService(db)
        usuario = assinatura_service.obter_ou_criar_usuario(
            telegram_id=user.id,
            username=user.username,
            nome=user.full_name
        )
        
        # Verificar se já tem assinatura ativa
        assinatura = assinatura_service.obter_assinatura_ativa(usuario.id)
        if assinatura:
            await update.message.reply_text(
                "✅ Você já possui uma assinatura ativa!\n"
                f"Use /menu para acessar os conteúdos."
            )
            return
        
        # Verificar se já tem número WhatsApp cadastrado
        if not usuario.whatsapp_numero:
            # Solicitar número WhatsApp
            await update.message.reply_text(
                "📱 *Para receber notificações e promoções via WhatsApp, precisamos do seu número!*\n\n"
                "Por favor, envie seu número no formato:\n"
                "`DDD + Número`\n\n"
                "Exemplo: `11999999999` ou `27992494563`\n\n"
                "Ou digite /pular para continuar sem WhatsApp.",
                parse_mode="Markdown"
            )
            # Salvar estado para aguardar número
            context.user_data['aguardando_whatsapp'] = True
            return
        
        # Continuar com o processo de pagamento
        await processar_pagamento(update, context, usuario, db)
        
    except Exception as e:
        logger.error(f"Erro no comando assinar: {e}")
        await update.message.reply_text("❌ Ocorreu um erro. Tente novamente.")
    finally:
        db.close()


async def processar_pagamento(update: Update, context: ContextTypes.DEFAULT_TYPE, usuario, db):
    """Processa o pagamento após ter número WhatsApp"""
    user = update.effective_user
    
    # Obter plano padrão (ou criar se não existir)
    plano = db.query(Plano).filter(Plano.ativo == True).first()
    if not plano:
        # Criar plano padrão
        plano = Plano(
            nome="Plano Mensal",
            descricao="Acesso VIP mensal",
            valor=settings.ASSINATURA_VALOR,
            dias_duracao=settings.ASSINATURA_DIAS
        )
        db.add(plano)
        db.commit()
        db.refresh(plano)
    
    # Criar cobrança PIX
    cobranca = efipay_service.criar_cobranca_pix(
        valor=plano.valor,
        descricao=f"Assinatura BOTVIX - {user.first_name}",
        expiracao_segundos=3600
    )
    
    txid = cobranca.get("txid")
    pix_copia_cola = cobranca.get("pixCopiaECola", "")
    qr_code_data = cobranca.get("qrCode", "")
    
    # Criar registro de pagamento
    pagamento = Pagamento(
        usuario_id=usuario.id,
        plano_id=plano.id,
        txid=txid,
        valor=plano.valor,
        status=StatusPagamento.PENDENTE,
        pix_copia_cola=pix_copia_cola,
        qr_code=qr_code_data,
        data_expiracao=datetime.utcnow() + timedelta(seconds=3600)
    )
    db.add(pagamento)
    db.commit()
    
    # Gerar imagem QR Code
    qr_image = BytesIO()
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(pix_copia_cola)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(qr_image, format="PNG")
    qr_image.seek(0)
    
    # Enviar mensagem com QR Code
    mensagem = (
        f"💳 Pagamento PIX\n\n"
        f"Valor: R$ {plano.valor:.2f}\n"
        f"Válido por: 1 hora\n\n"
        f"Escaneie o QR Code ou copie o código PIX abaixo:\n\n"
        f"`{pix_copia_cola}`\n\n"
        f"Após o pagamento, seu acesso será liberado automaticamente."
    )
    
    await update.message.reply_photo(
        photo=qr_image,
        caption=mensagem,
        parse_mode="Markdown"
    )
    
    # Enviar código PIX também como texto
    await update.message.reply_text(
        f"📋 Código PIX (Copiar e Colar):\n\n`{pix_copia_cola}`",
        parse_mode="Markdown"
    )


async def processar_whatsapp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Processa número WhatsApp recebido - só processa se estiver aguardando"""
    # Verificar se está aguardando WhatsApp
    if not context.user_data.get('aguardando_whatsapp', False):
        return  # Não processar se não estiver aguardando
    
    db = next(get_db())
    user = update.effective_user
    texto = update.message.text.strip()
    
    try:
        # Verificar se é comando pular
        if texto.lower() in ['/pular', 'pular', 'skip']:
            context.user_data['aguardando_whatsapp'] = False
            assinatura_service = AssinaturaService(db)
            usuario = assinatura_service.obter_ou_criar_usuario(
                telegram_id=user.id,
                username=user.username,
                nome=user.full_name
            )
            await processar_pagamento(update, context, usuario, db)
            return
        
        # Validar e formatar número
        numero = texto.replace(" ", "").replace("-", "").replace("(", "").replace(")", "")
        
        # Verificar se tem DDD (2 dígitos) + número (8 ou 9 dígitos)
        if len(numero) < 10 or len(numero) > 11:
            await update.message.reply_text(
                "❌ Número inválido!\n\n"
                "Por favor, envie no formato:\n"
                "`DDD + Número`\n\n"
                "Exemplo: `11999999999` ou `27992494563`\n\n"
                "Ou digite /pular para continuar sem WhatsApp."
            )
            return
        
        # Salvar número WhatsApp
        assinatura_service = AssinaturaService(db)
        usuario = assinatura_service.obter_ou_criar_usuario(
            telegram_id=user.id,
            username=user.username,
            nome=user.full_name
        )
        
        # Formatar para formato internacional (55 + DDD + número)
        if not numero.startswith("55"):
            numero = f"55{numero}"
        
        usuario.whatsapp_numero = numero
        db.commit()
        
        context.user_data['aguardando_whatsapp'] = False
        
        await update.message.reply_text(
            "✅ Número WhatsApp cadastrado com sucesso!\n\n"
            "Você receberá notificações e promoções via WhatsApp! 📱\n\n"
            "Processando seu pagamento..."
        )
        
        # Continuar com pagamento
        await processar_pagamento(update, context, usuario, db)
        
    except Exception as e:
        logger.error(f"Erro ao processar WhatsApp: {e}")
        await update.message.reply_text("❌ Erro ao processar número. Tente novamente.")
    finally:
        db.close()


async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler do comando /menu"""
    db = next(get_db())
    user = update.effective_user
    
    try:
        assinatura_service = AssinaturaService(db)
        usuario = assinatura_service.obter_ou_criar_usuario(
            telegram_id=user.id,
            username=user.username,
            nome=user.full_name
        )
        
        # Verificar acesso
        if not assinatura_service.verificar_acesso(usuario.id):
            await update.message.reply_text(
                "❌ Você não possui assinatura ativa.\n"
                "Use /assinar para assinar agora!"
            )
            return
        
        conteudo_service = ConteudoService(db)
        conteudos = conteudo_service.listar_conteudos()
        categorias = conteudo_service.obter_categorias()
        
        if not conteudos:
            await update.message.reply_text(
                "📦 Nenhum conteúdo disponível no momento.\n"
                "Novos conteúdos serão adicionados em breve!"
            )
            return
        
        # Criar menu por categorias
        keyboard = []
        for categoria in categorias:
            keyboard.append([
                InlineKeyboardButton(
                    f"📁 {categoria}",
                    callback_data=f"categoria_{categoria}"
                )
            ])
        
        keyboard.append([
            InlineKeyboardButton("📥 Todos os Conteúdos", callback_data="todos_conteudos")
        ])
        
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            "📦 Menu de Conteúdos\n\n"
            "Selecione uma categoria:",
            reply_markup=reply_markup
        )
        
    except Exception as e:
        logger.error(f"Erro no comando menu: {e}")
        await update.message.reply_text("❌ Erro ao carregar menu.")
    finally:
        db.close()


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler do comando /status"""
    db = next(get_db())
    user = update.effective_user
    
    try:
        assinatura_service = AssinaturaService(db)
        usuario = assinatura_service.obter_ou_criar_usuario(
            telegram_id=user.id,
            username=user.username,
            nome=user.full_name
        )
        
        assinatura = assinatura_service.obter_assinatura_ativa(usuario.id)
        
        if assinatura:
            dias_restantes = (assinatura.data_vencimento - datetime.utcnow()).days
            mensagem = (
                f"📊 Status da Assinatura\n\n"
                f"✅ Status: ATIVA\n"
                f"📅 Vencimento: {assinatura.data_vencimento.strftime('%d/%m/%Y')}\n"
                f"⏰ Dias restantes: {dias_restantes}\n"
                f"💎 Plano: {assinatura.plano.nome}"
            )
        else:
            mensagem = (
                f"📊 Status da Assinatura\n\n"
                f"❌ Status: SEM ASSINATURA ATIVA\n\n"
                f"Use /assinar para assinar agora!"
            )
        
        await update.message.reply_text(mensagem)
        
    except Exception as e:
        logger.error(f"Erro no comando status: {e}")
        await update.message.reply_text("❌ Erro ao verificar status.")
    finally:
        db.close()


async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler de callbacks dos botões"""
    query = update.callback_query
    await query.answer()
    
    db = next(get_db())
    user = query.from_user
    
    try:
        assinatura_service = AssinaturaService(db)
        usuario = assinatura_service.obter_ou_criar_usuario(
            telegram_id=user.id,
            username=user.username,
            nome=user.full_name
        )
        
        # Verificar acesso
        if not assinatura_service.verificar_acesso(usuario.id):
            await query.edit_message_text(
                "❌ Você não possui assinatura ativa.\n"
                "Use /assinar para assinar agora!"
            )
            return
        
        data = query.data
        
        if data.startswith("categoria_"):
            categoria = data.replace("categoria_", "")
            conteudo_service = ConteudoService(db)
            conteudos = conteudo_service.listar_conteudos(categoria=categoria)
            
            if not conteudos:
                await query.edit_message_text("Nenhum conteúdo nesta categoria.")
                return
            
            # Criar lista de conteúdos
            keyboard = []
            for conteudo in conteudos[:10]:  # Limitar a 10
                keyboard.append([
                    InlineKeyboardButton(
                        f"📄 {conteudo.nome}",
                        callback_data=f"conteudo_{conteudo.id}"
                    )
                ])
            
            keyboard.append([
                InlineKeyboardButton("🔙 Voltar", callback_data="voltar_menu")
            ])
            
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await query.edit_message_text(
                f"📁 Categoria: {categoria}\n\n"
                f"Selecione um conteúdo:",
                reply_markup=reply_markup
            )
        
        elif data.startswith("conteudo_"):
            conteudo_id = int(data.replace("conteudo_", ""))
            conteudo_service = ConteudoService(db)
            conteudo = conteudo_service.obter_conteudo(conteudo_id)
            
            if not conteudo:
                await query.answer("Conteúdo não encontrado.", show_alert=True)
                return
            
            # Registrar download
            conteudo_service.registrar_download(usuario.id, conteudo_id)
            
            # Enviar arquivo
            arquivo_path = conteudo_service.obter_caminho_arquivo(conteudo)
            
            if arquivo_path.exists():
                try:
                    with open(arquivo_path, "rb") as arquivo:
                        await context.bot.send_document(
                            chat_id=user.id,
                            document=arquivo,
                            caption=f"📄 {conteudo.nome}\n\n{conteudo.descricao or ''}"
                        )
                    await query.answer("✅ Conteúdo enviado!")
                except Exception as e:
                    logger.error(f"Erro ao enviar arquivo: {e}")
                    await query.answer("❌ Erro ao enviar arquivo.", show_alert=True)
            else:
                await query.answer("❌ Arquivo não encontrado.", show_alert=True)
        
        elif data == "voltar_menu":
            await menu(update, context)
        
    except Exception as e:
        logger.error(f"Erro no callback: {e}")
        await query.answer("❌ Erro ao processar.", show_alert=True)
    finally:
        db.close()
