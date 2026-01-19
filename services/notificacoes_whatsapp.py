"""Sistema completo de notificações WhatsApp profissionais"""
from services import whatsapp_service
from config import settings
from loguru import logger
from typing import Optional


class NotificacoesWhatsApp:
    """Classe para gerenciar todas as notificações WhatsApp profissionais"""
    
    def __init__(self):
        self.whatsapp = whatsapp_service
        self.empresa_nome = getattr(settings, 'EMPRESA_NOME', 'BOTVIX')
        self.empresa_suporte = getattr(settings, 'EMPRESA_SUPORTE_WHATSAPP', '')
    
    def _formatar_mensagem(self, titulo: str, conteudo: str, rodape: str = None) -> str:
        """Formata mensagem com estilo profissional"""
        mensagem = f"*{titulo}*\n\n{conteudo}"
        
        if rodape:
            mensagem += f"\n\n{rodape}"
        
        if self.empresa_suporte:
            mensagem += f"\n\n💬 *Suporte:* {self.empresa_suporte}"
        
        mensagem += f"\n\n_{self.empresa_nome}_"
        
        return mensagem
    
    def notificar_boas_vindas(self, numero: str, nome: str) -> bool:
        """Notificação de boas-vindas ao assinar"""
        mensagem = self._formatar_mensagem(
            titulo="🎉 Bem-vindo ao BOTVIX!",
            conteudo=(
                f"Olá *{nome}*!\n\n"
                "Sua assinatura foi ativada com sucesso! 🚀\n\n"
                "✨ *O que você ganha:*\n"
                "✅ Acesso ao grupo VIP exclusivo\n"
                "✅ Conteúdos premium atualizados\n"
                "✅ Suporte prioritário\n"
                "✅ Notificações de novidades\n\n"
                "Estamos felizes em tê-lo conosco! 🎊"
            ),
            rodape="Use /menu no Telegram para acessar os conteúdos."
        )
        
        return self.whatsapp.enviar_mensagem(numero, mensagem)
    
    def notificar_pagamento_confirmado(
        self,
        numero: str,
        nome: str,
        valor: float,
        txid: str,
        vencimento: str
    ) -> bool:
        """Notificação de pagamento confirmado"""
        mensagem = self._formatar_mensagem(
            titulo="✅ Pagamento Confirmado!",
            conteudo=(
                f"Olá *{nome}*!\n\n"
                "Seu pagamento foi confirmado com sucesso! 💰\n\n"
                f"💵 *Valor:* R$ {valor:.2f}\n"
                f"🆔 *ID da Transação:* `{txid}`\n"
                f"📅 *Vencimento:* {vencimento}\n\n"
                "🎁 *Sua assinatura está ativa!*\n\n"
                "Você já pode:\n"
                "✅ Acessar o grupo VIP\n"
                "✅ Baixar conteúdos exclusivos\n"
                "✅ Receber atualizações\n\n"
                "Aproveite ao máximo! 🚀"
            ),
            rodape="Entre no grupo VIP através do link enviado no Telegram."
        )
        
        return self.whatsapp.enviar_mensagem(numero, mensagem)
    
    def notificar_entrada_grupo(self, numero: str, nome: str, link_grupo: str = None) -> bool:
        """Notificação de entrada no grupo VIP"""
        conteudo = (
            f"Olá *{nome}*!\n\n"
            "🎊 *Você foi adicionado ao grupo VIP!*\n\n"
            "Agora você faz parte da nossa comunidade exclusiva! 🎉\n\n"
            "📱 *No grupo você recebe:*\n"
            "✨ Conteúdos exclusivos\n"
            "🔥 Dicas e estratégias\n"
            "💡 Atualizações em primeira mão\n"
            "🎯 Suporte direto da equipe\n\n"
            "Seja bem-vindo! Estamos felizes em tê-lo conosco! 🚀"
        )
        
        if link_grupo:
            conteudo += f"\n\n🔗 *Link do Grupo:*\n{link_grupo}"
        
        mensagem = self._formatar_mensagem(
            titulo="🎉 Entrada no Grupo VIP!",
            conteudo=conteudo
        )
        
        return self.whatsapp.enviar_mensagem(numero, mensagem)
    
    def notificar_vencimento_proximo(
        self,
        numero: str,
        nome: str,
        dias: int,
        vencimento: str
    ) -> bool:
        """Notificação de vencimento próximo"""
        if dias == 0:
            titulo = "🔴 Atenção: Assinatura Vence Hoje!"
            conteudo = (
                f"Olá *{nome}*!\n\n"
                "⚠️ *Sua assinatura vence HOJE!*\n\n"
                f"📅 *Data de Vencimento:* {vencimento}\n\n"
                "⏰ *Renove agora para não perder:*\n"
                "❌ Acesso ao grupo VIP\n"
                "❌ Conteúdos exclusivos\n"
                "❌ Suporte prioritário\n\n"
                "💡 *Não perca seus benefícios!*\n"
                "Renove agora e continue aproveitando tudo! 🚀"
            )
        elif dias == 1:
            titulo = "⚠️ Atenção: Assinatura Vence Amanhã!"
            conteudo = (
                f"Olá *{nome}*!\n\n"
                "⚠️ *Sua assinatura vence AMANHÃ!*\n\n"
                f"📅 *Data de Vencimento:* {vencimento}\n\n"
                "⏰ *Renove agora para continuar tendo:*\n"
                "✅ Acesso ao grupo VIP\n"
                "✅ Conteúdos exclusivos\n"
                "✅ Suporte prioritário\n\n"
                "💡 *Renove agora e não perca nada!* 🚀"
            )
        else:
            titulo = f"📅 Lembrete: Assinatura Vence em {dias} Dias"
            conteudo = (
                f"Olá *{nome}*!\n\n"
                f"📅 *Sua assinatura vence em {dias} dias!*\n\n"
                f"📆 *Data de Vencimento:* {vencimento}\n\n"
                "💡 *Renove agora e garanta:*\n"
                "✅ Continuidade no grupo VIP\n"
                "✅ Acesso a todos os conteúdos\n"
                "✅ Suporte prioritário\n\n"
                "🎁 *Renove antes do vencimento e continue aproveitando!* 🚀"
            )
        
        mensagem = self._formatar_mensagem(
            titulo=titulo,
            conteudo=conteudo,
            rodape="Renove através do bot no Telegram: /assinar"
        )
        
        return self.whatsapp.enviar_mensagem(numero, mensagem)
    
    def notificar_assinatura_expirada(self, numero: str, nome: str) -> bool:
        """Notificação de assinatura expirada"""
        mensagem = self._formatar_mensagem(
            titulo="⚠️ Assinatura Expirada",
            conteudo=(
                f"Olá *{nome}*!\n\n"
                "⚠️ *Sua assinatura expirou!*\n\n"
                "😔 Infelizmente você perdeu o acesso a:\n"
                "❌ Grupo VIP\n"
                "❌ Conteúdos exclusivos\n"
                "❌ Suporte prioritário\n\n"
                "💡 *Mas não se preocupe!*\n"
                "Você pode renovar agora e ter tudo de volta! 🎉\n\n"
                "🚀 *Renove agora e volte a aproveitar todos os benefícios!*"
            ),
            rodape="Renove através do bot no Telegram: /assinar"
        )
        
        return self.whatsapp.enviar_mensagem(numero, mensagem)
    
    def notificar_atualizacao_telegram(
        self,
        numero: str,
        nome: str,
        tipo: str = "geral",
        titulo: str = None,
        conteudo: str = None
    ) -> bool:
        """Notificação de atualização no grupo Telegram"""
        emojis = {
            "geral": "📢",
            "conteudo": "📦",
            "promocao": "🎁",
            "importante": "🔔",
            "anuncio": "📣"
        }
        
        emoji = emojis.get(tipo, "📢")
        
        if not titulo:
            titulos = {
                "geral": "📢 Nova Atualização no Grupo!",
                "conteudo": "📦 Novo Conteúdo Disponível!",
                "promocao": "🎁 Promoção Especial!",
                "importante": "🔔 Aviso Importante!",
                "anuncio": "📣 Novo Anúncio!"
            }
            titulo = titulos.get(tipo, "📢 Nova Atualização!")
        
        if not conteudo:
            conteudo = "Há uma nova atualização no grupo VIP do Telegram!\n\nAcesse o grupo para ver mais detalhes."
        
        mensagem = self._formatar_mensagem(
            titulo=f"{emoji} {titulo}",
            conteudo=(
                f"Olá *{nome}*!\n\n"
                f"{conteudo}\n\n"
                "💡 *Acesse o grupo VIP no Telegram para ver todos os detalhes!*"
            )
        )
        
        return self.whatsapp.enviar_mensagem(numero, mensagem)
    
    def notificar_promocao(
        self,
        numero: str,
        nome: str,
        titulo_promocao: str,
        descricao: str,
        desconto: Optional[float] = None,
        valido_ate: Optional[str] = None
    ) -> bool:
        """Notificação de promoção especial"""
        conteudo = (
            f"Olá *{nome}*!\n\n"
            f"🎁 *{titulo_promocao}*\n\n"
            f"{descricao}\n\n"
        )
        
        if desconto:
            conteudo += f"💰 *Desconto:* {desconto}%\n\n"
        
        if valido_ate:
            conteudo += f"⏰ *Válido até:* {valido_ate}\n\n"
        
        conteudo += "🚀 *Aproveite agora mesmo!*"
        
        mensagem = self._formatar_mensagem(
            titulo="🎁 Promoção Especial!",
            conteudo=conteudo,
            rodape="Acesse o bot no Telegram para aproveitar: /assinar"
        )
        
        return self.whatsapp.enviar_mensagem(numero, mensagem)
    
    def notificar_novo_conteudo(
        self,
        numero: str,
        nome: str,
        nome_conteudo: str,
        categoria: str = None
    ) -> bool:
        """Notificação de novo conteúdo disponível"""
        conteudo = (
            f"Olá *{nome}*!\n\n"
            "📦 *Novo Conteúdo Disponível!*\n\n"
            f"📄 *{nome_conteudo}*\n"
        )
        
        if categoria:
            conteudo += f"📁 *Categoria:* {categoria}\n"
        
        conteudo += (
            "\n✨ *Acesse agora e baixe!*\n\n"
            "Use /menu no Telegram para acessar."
        )
        
        mensagem = self._formatar_mensagem(
            titulo="📦 Novo Conteúdo Disponível!",
            conteudo=conteudo
        )
        
        return self.whatsapp.enviar_mensagem(numero, mensagem)
    
    def notificar_renovacao_realizada(
        self,
        numero: str,
        nome: str,
        novo_vencimento: str
    ) -> bool:
        """Notificação de renovação realizada"""
        mensagem = self._formatar_mensagem(
            titulo="✅ Renovação Realizada!",
            conteudo=(
                f"Olá *{nome}*!\n\n"
                "🎉 *Sua assinatura foi renovada com sucesso!*\n\n"
                f"📅 *Novo Vencimento:* {novo_vencimento}\n\n"
                "✨ *Seus benefícios continuam ativos:*\n"
                "✅ Acesso ao grupo VIP\n"
                "✅ Conteúdos exclusivos\n"
                "✅ Suporte prioritário\n\n"
                "Obrigado por continuar conosco! 🚀"
            )
        )
        
        return self.whatsapp.enviar_mensagem(numero, mensagem)


# Instância global
notificacoes_whatsapp = NotificacoesWhatsApp()
