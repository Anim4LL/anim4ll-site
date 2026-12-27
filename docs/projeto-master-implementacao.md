# anim4ll — mapa de implementação do Projeto Master
Data de referência: 27/12/2026. Resumo técnico do documento master fornecido por Felipe; não substitui o texto integral nem a aprovação do cliente.

## Diretrizes
Marca tipográfica anim4ll, minúscula, número 4, sem leão nem palavra oficina na assinatura gráfica. Aplicar apenas o arquivo aprovado; o repositório ainda utiliza a identidade anterior. Conceito: criar. organizar. transformar.
Seis oficinas: criação, organização (Do estoque à venda), inteligência, memória, aprendizado e social. Áreas transversais: direto, experimente, portfólio, calculadora, sobre, contato. Perfil pessoal felipeaoc separado da marca comercial.
Não publicar produção, contratar serviços pagos, comprar domínio, eliminar versões ou alterar identidade aprovada sem autorização. Não inventar clientes, métricas, datas ou créditos. Social apartidária e sem condicionar atendimento gratuito a compra ou divulgação.

## Auditoria da base
- Repositório Anim4LL/anim4ll-site, revisão 90970a530c508291a0c00faf37779d946ac42937 antes deste documento.
- index.html: home existente, identidade anterior, dois acessos para felipeaoc.html.
- felipeaoc.html: site pessoal com Rev38 e índice Rev40 em revisão; preservar.
- biblioteca/catalogo/: protótipo com busca, filtros, pedido, SKU, saldo, mínimo, endereço, entrada, saída, inventário, histórico e CSV. Dados fictícios e armazenamento local; sem autenticação ou sincronização. Não utilizar estoque real.
- Vercel: ambiente de testes já criado. Não promover para produção.
- Pendências: confirmar arquivo da nova logomarca, contatos (há divergência no link de WhatsApp da home), datas do Villa Nova, direitos de imagem e permissões dos PDFs.

## Mapa proposto (rotas a implementar, não links ativos)
- /: início com chamada “O que podemos resolver para você?”
- /oficinas/: índice
- /oficinas/criacao/
- /oficinas/organizacao/
- /oficinas/inteligencia/
- /oficinas/memoria/
- /oficinas/aprendizado/
- /oficinas/social/
- /direto/
- /experimente/
- /experimente/prompts/
- /experimente/convites/
- /calculadora/
- /felipeaoc.html: portfólio pessoal existente
- /sobre/
- /contato/
- /biblioteca/catalogo/: demonstração existente, vinculada a criação e organização.

## Preços preliminares — fonte única futura
Em BRL, não valores contratuais. Diagnóstico presencial até 2h 100; diária técnica 300; cadastro simples 2/referência; cadastro técnico 5/referência; fotografia e catalogação a partir de 10/produto; anúncio marketplace a partir de 15/produto; arte avulsa 15; pacote 10 artes 100. Sem preços presumidos para sites ou assessoria mensal. Despesas e desconto somente explícitos, evitar duplicidade de cobrança. Aviso obrigatório de estimativa sujeita a avaliação técnica.
## Fases
1. Preservar home e acervo; localizar a identidade aprovada; projetar navegação e componentes leves.
2. Home e seis oficinas, com foco comercial em criação e organização, portfólio e WhatsApp confirmado.
3. Calculadora funcional com configuração centralizada e gerador de prompts gratuito sem cadastro.
4. Direto, social, editor de convites com prévia/exportação se implementada.
5. Evoluir catálogo/estoque para banco compartilhado, acesso privado, auditoria, operações atômicas e segurança, antes de dados reais.
6. Avaliar geração de imagens por API e custos somente depois; nunca expor chaves.
7. Homologar celular/desktop, acessibilidade, funções, links e segurança; publicar só após autorização.

## Critérios
Priorizar conteúdo real e imagens autorizadas, sem repetições desnecessárias. Diferenciar simulação de trabalho realizado e IA de documento original. Validar dados e créditos, preservar privacidade, não exigir cadastro para ferramentas simples. Solicitações de WhatsApp apenas por link, sem envio automático. Não afirmar que função opera até testá-la.
