# 🤝 Contribuindo com o BOTVIX

Este é um projeto privado. Para sugestões e melhorias, entre em contato com os desenvolvedores.

## Estrutura do Projeto

```
BOTVIX/
├── bot/              # Módulo do bot Telegram
├── api/              # API FastAPI (painel admin e webhooks)
├── database/         # Modelos e configuração do banco
├── services/         # Serviços (Efipay, grupos, etc)
├── jobs/             # Jobs automáticos
├── utils/            # Utilitários
├── config/           # Configurações
├── scripts/          # Scripts utilitários
└── main.py           # Ponto de entrada
```

## Padrões de Código

- Use type hints
- Documente funções e classes
- Siga PEP 8
- Use loguru para logs
- Trate exceções adequadamente

## Testes

Antes de fazer deploy, teste:
- Criação de assinatura
- Processamento de pagamento
- Adição/remoção de grupo
- Entrega de conteúdos
