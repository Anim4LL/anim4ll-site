# Componente 01 — Catálogo + estoque

Protótipo estático e reutilizável, com dados fictícios de uma loja de materiais de construção. Abrir `biblioteca/catalogo/index.html` por HTTP. Sem dependências externas.

## Arquivos
- index.html: interface responsiva, catálogo e painel demonstrativo.
- catalogo.css: estilos isolados.
- config.js: nome, categorias, SKU, unidade, preço em centavos (null = consulta), saldo inicial, mínimo, endereço, descrição e URL de imagem.
- catalogo.js: busca, filtros, lista de pedido, resumo, entrada, saída, inventário físico, cadastro, histórico, exportação CSV, simulação de venda.

Para personalizar, copiar a pasta, atribuir um ID único por cliente e editar config.js. Manter demo:true até existir integração real e verificada. O WhatsApp permanece desativado na demo. Não usar dados de clientes reais neste protótipo.

## Regras e limites
O saldo não baixa ao montar ou copiar um pedido. A venda simulada baixa apenas após confirmação e checagem de todos os itens. Não permite saldo negativo. Dados persistem em localStorage do mesmo navegador; não sincronizam dispositivos. O histórico é demonstrativo, editável no armazenamento, não é trilha de auditoria confiável. Não é ERP, não emite nota fiscal, não cobra nem reserva mercadoria. Contagem por unidades inteiras; venda fracionada, custo e variantes ainda não implementados. O painel não tem autenticação: jamais usar como administração pública de estoque real.

## Próxima fase para operação real
Banco de dados compartilhado, autenticação do lojista, permissões, movimentações atômicas e auditáveis, tratamento de concorrência, pedidos pendentes/reservas com validade e confirmação, importação de planilha, cadastro/edição completa, inventário cíclico e integração com ERP/marketplace mediante validação. Não expor custos, endereços internos ou quantidades precisas do estoque no catálogo público; servir apenas disponibilidade. Confirmar dados e preço com o cliente. Testar dispositivos, acessibilidade, concorrência e segurança antes de produção.