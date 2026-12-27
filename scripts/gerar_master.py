"""Gera as páginas públicas da oficina. Execute python3 scripts/gerar_master.py.
Os arquivos de felipeaoc e da demonstração de catálogo têm manutenção independente.
"""
from pathlib import Path
from urllib.parse import quote
from html import escape

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://anim4ll-site.vercel.app'
PHONE = '5531920080846'
IG = 'https://www.instagram.com/4nim4ll/'
WA = 'https://wa.me/' + PHONE
CAT = '/biblioteca/catalogo/'
PORT = '/felipeaoc.html'
RATES = [
    ('arte', 'Arte avulsa', 15, 'Por peça'),
    ('pacote', 'Pacote de 10 artes', 100, 'Por pacote'),
    ('simples', 'Cadastro simples', 2, 'Por referência'),
    ('tecnico', 'Cadastro técnico', 5, 'Por referência'),
    ('foto', 'Fotografia e catálogo', 10, 'A partir de, por produto'),
    ('anuncio', 'Anúncio em marketplace', 15, 'A partir de, por produto'),
    ('visita', 'Visita de até 2 horas', 100, 'Por visita'),
    ('diaria', 'Diária técnica', 300, 'Por dia'),
]
price = {key: f'R$ {value}' for key, name, value, unit in RATES}
OFFICES = [
    ('criacao', 'criação', 'Divulgar meu negócio', 'Design, fotografia, vídeo e conteúdo', 'camera'),
    ('organizacao', 'organização', 'Organizar meu estoque', 'Inventário, catálogo e anúncios', 'box'),
    ('inteligencia', 'inteligência', 'Entender meu mercado', 'Pesquisa, preços e concorrência', 'research'),
    ('memoria', 'memória', 'Preservar minhas fotos', 'Restauração, acervos e quadros', 'photo'),
    ('aprendizado', 'aprendizado', 'Aprender a fazer', 'Fotografia, planilhas e IA', 'book'),
    ('social', 'social', 'Apresentar um projeto social', 'Apoio a iniciativas independentes', 'heart'),
]
PATHS = {
 'chat':'M20 14a4 4 0 0 1-4 4H9l-6 4 1-6a4 4 0 0 1-1-3V7a4 4 0 0 1 4-4h9a4 4 0 0 1 4 4Z M8 9h7M8 13h4',
 'calc':'M6 2h12q2 0 2 2v16q0 2-2 2H6q-2 0-2-2V4q0-2 2-2ZM8 7h8M8 12h.2M12 12h.2M16 12h.2M8 17h.2M12 17h.2M16 17h.2',
 'camera':'M2 8a2 2 0 0 1 2-2h3l2-3h6l2 3h3a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2ZM16 13a4 4 0 1 1-8 0 4 4 0 1 1 8 0Z',
 'box':'M12 2 2.5 7v10l9.5 5 9.5-5V7ZM2.5 7l9.5 5 9.5-5M12 12v10M7 4.7l10 5.1v4',
 'research':'M17 10a7.5 7.5 0 1 1-15 0 7.5 7.5 0 1 1 15 0Zm-2 5 7 7M6 12V9m3.5 3V6m3.5 6v-2',
 'photo':'M5 3h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2ZM3 17l5-5 4 4 5-6 4 5M11 8a1.5 1.5 0 1 1-3 0 1.5 1.5 0 1 1 3 0Z',
 'book':'M2 4q5-2 10 1 5-3 10-1v15q-5-2-10 1-5-3-10-1ZM12 5v15',
 'heart':'M12 21 3.7 12C-1.4 5.4 7 0 12 6c5-6 13.4-.6 8.3 6Z',
 'expand':'M3 9V3h6M15 3h6v6M21 15v6h-6M9 21H3v-6',
 'menu':'M3 6h18M3 12h18M3 18h18',
 'close':'M5 5l14 14M19 5 5 19',
}
def icon(name):
    return f'<svg width="22" height="22" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{PATHS[name]}"/></svg>' if name else ''

IMAGES = {
 'rio':(1800,1273,'Árvores e céu azul refletidos na água entre duas margens de pedra'),
 'desfile':(887,587,'Atleta com a camisa vermelha em desfile entre duas fileiras de convidados'),
 'produto':(1152,768,'Hambúrguer fotografado sobre fundo claro'),
 'chapa':(780,520,'Detalhe do preparo de alimentos na chapa'),
 'horizonte':(1152,815,'Silhueta do relevo sob o céu azul e dourado'),
 'arvore':(973,779,'Árvore em preto e branco com a copa em movimento'),
 'ipe':(1152,815,'Flores amarelas de um ipê contra o céu azul'),
 'torcida':(1152,864,'Arquibancada com bandeiras vermelhas e brancas junto ao campo'),
 'sol':(1600,1131,'Sol alaranjado entre serras em diferentes tons de azul'),
 'igreja':(1600,1131,'Igrejinha entre árvores e casas ao pé da serra'),
 'estrada':(1600,1131,'Pintura de uma estrada de terra que sobe em curvas entre pedras'),
 'bola':(780,519,'Bola na grama junto às pernas dos jogadores'),
 'cordas':(780,520,'Músicos de uma orquestra de cordas'),
 'arco':(780,780,'Detalhe do arco de um instrumento de cordas em preto e branco'),
 'orquestra':(1000,667,'Orquestra iluminada no palco vista de trás dos músicos'),
}
def pic(key, top=False, sizes='100vw'):
    w,h,alt = IMAGES[key]
    path = f'/assets/master/{key}'
    responsive = f' srcset="{path}-m.webp 740w, {path}.webp {w}w" sizes="{sizes}"' if (ROOT/(path[1:]+'-m.webp')).exists() else ''
    load = 'fetchpriority="high"' if top else 'loading="lazy"'
    return f'<img src="{path}.webp"{responsive} alt="{alt}" width="{w}" height="{h}" {load} decoding="async">'
def btn(url, title, style='', glyph='', extra=''):
    return f'<a class="btn {style}" href="{escape(url)}" {extra}>{icon(glyph)}{title}</a>'
def talk(subject='', label='Conversa online gratuita', style=''):
    return btn('/contato/' + ('?assunto='+quote(subject) if subject else ''),label,style,'chat')
def whats(message, label='Conversar pelo WhatsApp', style='', extra=''):
    return btn(WA+'?text='+quote(message),label,style,'chat',extra)
def title(tag, heading, intro):
    return f'<div class="wrap heading"><p class="tag">{tag}</p><h1>{heading}</h1><p class="lead">{intro}</p></div>'
def zoom(key,label,top=False,sizes='100vw',caption='Ampliar'):
    return f'<a class="zoom" href="/assets/master/{key}.webp" data-title="{label}" aria-label="Ampliar {label}">{pic(key,top,sizes)}<span>{icon("expand")}{caption}</span></a>'
def tiers(items):
    return '<dl class="tiers">'+''.join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t,d in items)+'</dl>'
def grid():
    return '<div class="offices">'+''.join(f"""<a href="/oficinas/{s}/" class="office {s}"><div class="o-title">{icon(ic)}<h3>{n}</h3></div><p>{what}</p><span>{sub}</span></a>""" for s,n,what,sub,ic in OFFICES)+'</div>'
NAV = [('/oficinas/','Oficinas'),('/quadros/','Quadros'),('/direto/','Direto'),('/experimente/','Experimente'),('/sobre/','Sobre'),('/contato/','Contato')]
logo = '<a class="brand" href="/" aria-label="anim4ll, início"><img src="/assets/master/marca.png" alt="anim4ll" width="390" height="115"></a>'
pages = []
def page(route,name,desc,content,kind='',image='rio'):
    pages.append(route)
    dest = ROOT / (route.lstrip('/') + ('index.html' if route.endswith('/') else ''))
    dest.parent.mkdir(exist_ok=True,parents=True)
    def navlink(h,t):
        cur = ' aria-current="page"' if h == route else ''
        return f'<a href="{h}"{cur}>{t}</a>'
    navlinks = ''.join(navlink(*item) for item in NAV)
    meta = '<meta name="business-profile-verification" content="75xgfdQVaGYb1lkBKXYtQExPlRQe-GVli-GWdf5ODW4">' if route=='/' else ''
    ttl = name+' · anim4ll' if route!='/' else 'anim4ll — oficina de comunicação | Betim, MG'
    footcall = '' if route in ['/contato/', '/oficinas/social/'] else f"""<section class="last" id="contato"><div class="wrap flex"><div><h2>Vamos conversar?</h2><p>Conte o que você quer resolver. A primeira conversa online é gratuita e sem compromisso.</p></div>{whats('Olá, anim4ll! Quero conversar sobre '+name+'.' if route!='/' else 'Olá, anim4ll! Quero uma conversa online gratuita.')}</div></section>"""
    dest.write_text(f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{meta}
<title>{escape(ttl)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{SITE}{route}">
<meta name="theme-color" content="#1f1b22">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="anim4ll">
<meta property="og:title" content="{escape(ttl)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{SITE}{route}">
<meta property="og:image" content="{SITE}/assets/master/{image}.webp">
<meta property="og:image:alt" content="{IMAGES[image][2]}">
<link rel="icon" href="/assets/master/favicon.svg">
<link rel="preload" as="font" href="/assets/master/inter.woff2" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/master.css">
<script defer src="/master.js"></script>
</head>
<body class="{kind}">
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
<header class="header"><div class="wrap bar">
{logo}
<button class="menu" hidden aria-controls="nav" aria-expanded="false">{icon('menu')} Menu</button>
<nav id="nav" aria-label="Principal">{navlinks}<a class="mobile" href="{PORT}">Portfólio de Felipe</a></nav>
{btn('/calculadora/','Calculadora','small outline','calc')}
</div></header>
<main id="conteudo" tabindex="-1">
{content}
{footcall}
</main>
<footer><div class="wrap foot">
<div>{logo}<p>oficina de comunicação<br>Betim, Minas Gerais</p></div>
<nav aria-label="Rodapé">{navlinks}{navlink('/calculadora/','Calculadora')}{navlink(PORT,'Portfólio de Felipe Correia')}</nav>
<div class="socials"><a href="{WA}">WhatsApp (31) 92008-0846</a><a href="{IG}">Instagram @4nim4ll</a></div>
</div></footer>
<dialog aria-labelledby="light-title"><div class="light-head"><p id="light-title"></p><button type="button" id="dismiss">{icon('close')} Fechar</button></div><div id="light-content"></div></dialog>
</body></html>
""",encoding='utf-8')

page('/', 'Início','Fotografia, design, estoque e comunicação digital em Betim. Conheça as seis oficinas, use ferramentas gratuitas e solicite um orçamento.', f"""
<section class="cover">
{pic('rio', True)}
<div class="wrap cover-inner">
<div class="intro">
<p class="tag">oficina de comunicação</p>
<h1>criar.<br>organizar.<br><em>transformar.</em></h1>
<p class="lead">Da foto do produto ao controle de estoque, ajudamos você a organizar e divulgar seu trabalho.</p>
<div class="actions">{talk()}{btn('#oficinas','Ver oficinas','glass')}</div>
</div>
<a href="/assets/master/rio.webp" class="credit" data-title="Reflexo no rio · Felipe Correia" aria-label="Ampliar Reflexo no rio, de Felipe Correia">{icon('expand')} Reflexo no rio · Felipe Correia</a>
</div></section>
<section id="oficinas" class="wrap pad services">
<div class="section-line"><h2>O que você precisa?</h2><a class="text" href="/oficinas/">Conheça as seis oficinas</a></div>
{grid()}
</section>
<section class="paper" id="olhar"><div class="wrap split pad">
<figure>{pic('produto',False,'(max-width: 760px) 100vw, 46vw')}</figure>
<div><p class="tag">criação + organização</p><h2>Do estoque à venda.</h2><p class="lead">Uma boa foto desperta o apetite. Uma ficha bem feita mostra o que vem no pedido, quanto custa e se está disponível.</p>
<p>Podemos cuidar de cada etapa, da conferência dos produtos à publicação dos anúncios.</p>
<div class="actions">{btn('/oficinas/organizacao/','Conhecer o serviço','dark')}{btn(CAT,'Testar o catálogo','line')}</div></div>
</div></section>
<section class="feature" id="portfolio"><div class="wrap split pad">
<div><p class="tag">Experimente</p><h2>Faça você mesmo.</h2><p class="lead">Monte um convite, escreva uma instrução para a IA ou simule um orçamento. Tudo no navegador, sem cadastro.</p>{btn('/experimente/','Abrir ferramentas','lime')}</div>
<div class="portfolio"><p class="tag">portfólio pessoal</p><h2 class="serif">Entre o espetáculo e o cotidiano.</h2><p>Fotojornalismo, música e paisagens no acervo pessoal de Felipe Correia.</p><a class="text" href="{PORT}">Visitar o portfólio de Felipe</a></div>
</div></section>""",'home')
page('/oficinas/', 'Oficinas', 'Encontre ajuda para criar, organizar, pesquisar, restaurar fotos, aprender ou apresentar uma iniciativa social.',
 title('Seis oficinas','O que podemos resolver?','Escolha a opção mais próxima do seu objetivo. Se precisar de mais de uma oficina, a gente combina os serviços na conversa.')+
 f'<section class="wrap lower"><h2 class="sr">Escolha uma oficina</h2>{grid()}<div class="actions">{talk("", "Preciso de orientação")}{btn("/calculadora/","Ver preços","outline","calc")}</div></section>','night')

def office(idx,photo,claim,summary,items,extra,related,action):
    slug,label,what,sub,ic=OFFICES[idx]
    outer=f"""<section class="office-lead {slug}"><div class="wrap split pad"><div>
<a href="/oficinas/" class="tag">oficinas / {label}</a>
<h1>{claim}</h1><p class="lead">{summary}</p>
<div class="actions">{talk(label,action,'dark' if idx!=0 else 'cream')}</div></div>
<figure>{pic(photo,True,'(max-width: 760px) 100vw, 45vw')}</figure></div></section>
<section class="wrap split pad detail"><div><p class="tag">{what}</p><h2>Como funciona</h2>{tiers(items)}</div>
<aside>{extra}<div class="actions">{related}</div></aside></section>"""
    page(f'/oficinas/{slug}/','Oficina social' if slug=='social' else 'Oficina de '+label,summary,outer,'inner '+slug,photo)

office(0,'desfile','Da ideia à peça.','Uma foto para o cardápio, um vídeo para lançar uma coleção ou uma campanha completa. Começamos pelo que você quer comunicar.',[
 ('Identidade e design','Logotipo, peças para redes sociais e materiais de divulgação que respeitam a identidade da sua marca.'),
 ('Fotografia e vídeo','Retratos, produtos e eventos fotografados ou filmados de acordo com o canal de publicação.'),
 ('Comunicação digital','Textos, páginas, catálogos e anúncios. Você revisa a prova antes da entrega dos arquivos.')],
 f"""{pic('chapa')}<h3>Quanto custa uma arte?</h3><p>Uma peça avulsa tem referência de {price['arte']}. O pacote de dez sai por {price['pacote']}. Fotografia, vídeo, logotipo e site dependem do projeto.</p>""",
 btn('/calculadora/','Calcular artes','dark')+btn('/projeto-atmosfera.html','Ver Atmosfera','line'),'Pedir uma criação')
office(1,'bola','Do estoque à venda.','Encontre cada item, confira o saldo e mostre ao cliente o que está disponível para comprar.',[
 ('Contar e localizar','Conferimos o estoque físico, identificamos os itens e registramos o endereço de cada um.'),
 ('Cadastrar e fotografar','Associamos descrição, medidas, unidade, foto e código à referência correta.'),
 ('Publicar','Organizamos as fichas em catálogo e preparamos anúncios para os canais de venda escolhidos.')],
 f"""<p class="tag">Exemplo de inventário</p><h3>Faltam duas trenas.</h3><p>Na posição B-01, o mínimo é quatro e o saldo é dois. Primeiro confira a prateleira. Depois, decida sobre a reposição.</p>
<p>Explore o catálogo com dados fictícios. As alterações ficam neste navegador.</p>
<p>Visita de até duas horas por {price['visita']} ou diária técnica de {price['diaria']}, sob avaliação.</p>""",
 btn(CAT,'Testar catálogo e estoque','dark')+btn('/calculadora/','Estimar custos','line'),'Organizar meu estoque')
office(2,'horizonte','Onde vale vender?','Compare canais, concorrentes e condições de venda antes de investir.',[
 ('Definir a pergunta','Escolhemos um produto, uma região, os canais e a decisão que a pesquisa precisa apoiar.'),
 ('Comparar nas mesmas condições','Conferimos preço, quantidade, prazo, frete, taxas e sazonalidade com data e fonte.'),
 ('Apresentar os resultados','Você recebe um relatório com as referências, as lacunas e as recomendações para o próximo passo.')],
 '<p class="tag">Exemplo de pesquisa</p><h3>Loja ou marketplace?</h3><p>O preço anunciado conta só parte da história. Para comparar a margem de uma venda, precisamos considerar embalagem, frete, comissão e custo do produto.</p><p>A pesquisa é orçada conforme a pergunta e o número de canais.</p>',
 btn('/contato/?assunto=Pesquisa%20de%20mercado','Descrever uma pesquisa','dark'),'Conversar sobre pesquisa')
office(3,'arvore','O tempo também é arte.','Restauração, organização de acervos e impressão de fotografias para guardar ou colocar na parede.',[
 ('Preservar o original','Partimos de uma cópia de trabalho. Se a foto estiver em papel, orientamos a digitalização.'),
 ('Recuperar com cuidado','Avaliamos rasgos, manchas e perda de cor. Qualquer alteração em rostos ou cenas exige autorização.'),
 ('Aprovar a prova','Você confere o tratamento ou a colorização antes da entrega digital, do álbum ou do quadro.')],
 '<p class="tag">Quadros autorais</p><h3 class="serif">Uma paisagem para a sua parede.</h3><p>Veja as obras de Felipe Correia em tela cheia e consulte tamanhos e impressão. O valor depende da obra e do formato.</p>',
 btn('/quadros/','Visitar a galeria','dark'),'Conversar sobre uma foto')
office(4,'ipe','Aprender fazendo.','Aprenda a fotografar com o celular, organizar arquivos e planilhas ou escrever instruções para ferramentas de IA.',[
 ('Escolha uma tarefa','Pode ser montar um anúncio, organizar o estoque ou melhorar a fotografia de um produto.'),
 ('Experimente','Teste uma ferramenta gratuita e observe como o resultado muda quando você altera os dados.'),
 ('Peça orientação','Se quiser ajuda individual, explique onde travou. Combinamos o tema e o valor da orientação com você.')],
 '<p class="tag">Exercício de fotografia</p><h3>Luz de janela</h3><p>Fotografe o mesmo objeto perto da janela. Primeiro, deixe a luz chegar de frente. Depois, gire o objeto para receber a luz de lado. Compare o relevo, as sombras e as cores.</p>',
 btn('/experimente/','Experimentar grátis','dark')+btn('/direto/#fotografia','Ler a dica','line'),'Perguntar sobre aulas')
office(5,'torcida','Apoio à comunidade.','A oficina social oferece comunicação gratuita a iniciativas independentes de interesse coletivo, conforme a disponibilidade.',[
 ('O que podemos fazer','Criar uma peça simples, orientar a comunicação de uma atividade ou avaliar uma pauta para o Direto.'),
 ('Quem pode participar','Grupos e iniciativas apartidárias. Não atendemos políticos, partidos, mandatos, campanhas eleitorais ou ações de promoção política.'),
 ('Sem contrapartida','Você não precisa comprar, seguir a marca, curtir publicações ou divulgar a anim4ll. O envio da proposta não garante atendimento.')],
 '<p class="tag">Como participar</p><h3>Conte o que vai acontecer.</h3><p>Indique o objetivo, a comunidade atendida, a cidade e a data. Evite dados pessoais das pessoas beneficiadas.</p><p class="note">A foto da torcida é um registro documental. Não indica parceria com a oficina social.</p>',
 whats('Olá, anim4ll! Gostaria de apresentar uma iniciativa comunitária à oficina social.','Falar com a oficina social','dark'),'Apresentar uma iniciativa')
works = [('sol','Pôr do sol','Fotografia'),('igreja','Igreja e serra','Fotografia'),('estrada','A estrada','Pintura digital com IA a partir de fotografia autoral')]
works_html = ''.join(f"""<figure>{zoom(key, name+' · '+media,i==0,'(min-width: 960px) 32vw, 95vw')}<figcaption><h2 class="serif">{name}</h2><p>{media}</p>{talk('Quadro — '+name, 'Consultar impressão','outline small')}</figcaption></figure>""" for i,(key,name,media) in enumerate(works))
page('/quadros/','Quadros de Felipe Correia','Pôr do sol, Igreja e serra e A estrada. Conheça os quadros autorais de Felipe Correia e consulte opções de impressão.',
 title('<a href="/oficinas/memoria/">Oficina de memória</a> / Felipe Correia','Três paisagens para a parede.','Amplie cada obra para ver o enquadramento completo. Para consultar a impressão, conte em qual ambiente pretende colocar o quadro.')+
 f'<section class="wrap gallery lower">{works_html}</section>','night art','sol')

articles = [
 ('inventario','Organização','Por onde começar o inventário?','Uma caixa na bancada e outra na prateleira podem ter o mesmo código. Como evitar que uma delas entre duas vezes?',[
 'Escolha um ponto de partida e siga sempre a mesma direção. Registre o endereço antes de anotar o produto. Assim, duas caixas com a mesma referência continuam identificáveis.',
 'Confira a unidade de medida. Uma caixa com doze peças e uma peça avulsa têm saldos diferentes. Marque cada posição conferida e separe o que chegou durante a contagem.',
 'Ao final, reconte os itens com diferença antes de ajustar o saldo. Anote o motivo de cada correção.'], '/oficinas/organizacao/','Conhecer a oficina de organização',''),
 ('fotografia','Criação','O que fica nas bordas da foto?','O arco de um instrumento, uma mão ou um reflexo podem contar tanto quanto o assunto principal.',[
 'Antes de fotografar, percorra as quatro bordas da tela com os olhos. Veja se o corte interrompe um gesto importante ou inclui uma distração.',
 'Faça uma segunda foto dando um passo para trás. Compare as duas no tamanho em que serão publicadas. Para uma peça com texto, confira se há espaço livre para a leitura.'], '/oficinas/criacao/','Conhecer a oficina de criação','cordas'),
 ('originais','Memória','Qual arquivo é o original?','Quando uma pasta tem cinco versões da mesma imagem, o nome do arquivo pode poupar uma tarde inteira de busca.',[
 'Guarde o arquivo recebido em uma pasta de originais e trabalhe sobre uma cópia. Separe as versões para impressão das cópias menores destinadas às redes sociais.',
 'Use um padrão de data, assunto e versão. Se não souber quando a foto foi feita, registre a dúvida e preserve os metadados disponíveis.',
 'Guarde outra cópia em um local independente e confira se ela abre antes de reorganizar o restante do acervo.'], '/oficinas/memoria/','Conhecer a oficina de memória','arco')]
article_html=''.join(f"""<article id="{key}"><div>{pic(img,False,'(min-width:760px) 33vw, 92vw') if img else '<div class="sample"><p class="tag">Exemplo de contagem</p><strong>B-01</strong><p>Trena · 2 unidades</p></div>'}</div>
<div><p class="tag">{label}</p><h2>{name}</h2><p class="lead">{summary}</p>{''.join('<p>'+p+'</p>' for p in body)}<a class="text" href="{link}">{action}</a></div></article>""" for key,label,name,summary,body,link,action,img in articles)
page('/direto/','Direto','Dicas sobre inventário, fotografia e preservação do arquivo original para aplicar hoje.',
 title('Caderno da oficina','direto.','Dicas para fotografar, cuidar das imagens e manter o estoque em ordem.')+f'<div class="wrap articles lower">{article_html}</div>','editorial','cordas')
page('/sobre/','Sobre a oficina','A oficina de comunicação anim4ll reúne fotografia, publicidade e experiência em materiais e suprimentos em Betim, Minas Gerais.',
 f"""<section class="wrap split pad"><div><p class="tag">Sobre a anim4ll / Betim, MG</p><h1>Quem faz a oficina.</h1>
<p class="lead">Felipe Correia traz para a anim4ll a experiência de acompanhar o futebol à beira do campo e de trabalhar por 19 anos com materiais e suprimentos na REGAP.</p>
<p>Na fotografia, aprendeu a procurar o detalhe que explica uma cena. No almoxarifado, a conferir as informações antes de liberar um material. As duas práticas se encontram quando uma loja precisa organizar produtos, fotografá-los e anunciar o que realmente tem para vender.</p>
<div class="actions">{btn('/oficinas/','Conhecer as oficinas','dark')}{btn(PORT,'Portfólio pessoal de Felipe','line')}</div></div>
<figure>{pic('orquestra',True,'(min-width:760px) 44vw, 100vw')}<figcaption>Fotografia de Felipe Correia</figcaption></figure></section>""",'','orquestra')
page('/projeto-atmosfera.html','Atmosfera','Uma fotografia de palco em preto e branco na seleção visual da anim4ll.',
 title('<a href="/oficinas/criacao/">Criação</a> / seleção visual','Atmosfera.','A luz recorta as mãos e o instrumento. O movimento do cabelo dá ritmo à cena.')+
 '<figure class="wrap lower"><img src="/assets/images/portfolio-guitarrista-1440.webp" srcset="/assets/images/portfolio-guitarrista-640.webp 640w, /assets/images/portfolio-guitarrista-1440.webp 1440w" sizes="92vw" width="1448" height="1086" alt="Guitarrista de cabelos longos tocando no palco, em preto e branco"><figcaption>Seleção visual da oficina de criação.</figcaption></figure>','night')

def option(v,t):
    return f'<option value="{v}">{t}</option>'
fallback = '<noscript><p class="wrap notice">Ative o JavaScript do navegador para usar a ferramenta interativa ou <a class="text" href="/contato/">fale com a oficina</a>.</p></noscript>'
needs = ''.join(option(name, label) for slug,name,label,_,ic in OFFICES)
advice = ''.join(f'<a hidden class="text" data-match="{name}" href="/oficinas/{slug}/">Conhecer a oficina de {name}</a>' for slug,name,label,_,ic in OFFICES)
advice += '<a hidden class="text" data-match="Vender mais" href="/oficinas/criacao/">Ver criação</a><a hidden class="text" data-match="Vender mais" href="/oficinas/inteligencia/">Ver inteligência</a><a hidden class="text" data-match="Quadros" href="/quadros/">Ver quadros</a>'
page('/contato/', 'Conversa online gratuita','Conte o que você precisa. Converse com a anim4ll no WhatsApp ou no Instagram, sem compromisso.',f"""
<section class="wrap split pad detail"><div><p class="tag">Conversa online gratuita</p><h1>Vamos conversar?</h1>
<p class="lead">Pode chegar só com uma ideia. Vamos entender o que você precisa e escolher juntos por onde começar.</p>
<p>A conversa inicial é gratuita e sem compromisso. Se houver um serviço pago, você recebe a proposta antes de decidir.</p>
<div class="actions">{whats('Olá, anim4ll! Gostaria de conversar sobre o meu projeto.','Abrir WhatsApp','dark','id="direct"')}</div>
<p>(31) 92008-0846</p><a href="{IG}" class="text">Prefiro o Instagram @4nim4ll</a></div>
<aside><h2 class="medium">Prepare sua mensagem</h2><p>Se preferir, use este roteiro. Você pode revisar o texto no WhatsApp antes de enviar.</p>
<form id="brief" hidden>
<label>O que você precisa?<select id="need"><option value="">Quero orientação</option>{needs}<option>Vender mais</option><option value="Quadros">Escolher um quadro</option><option>Outro assunto</option></select></label>
<div class="actions matches">{advice}</div>
<label>Conte um pouco mais<textarea id="idea" rows="3" maxlength="700" placeholder="Ex. Tenho uma pequena loja e quero divulgar meus produtos."></textarea></label>
<label>Prazo, se houver<input id="deadline" maxlength="80" placeholder="Ex. Até a próxima sexta"></label>
<p class="note">Os campos ficam aqui até você abrir a mensagem no WhatsApp. Evite dados sensíveis.</p>
<button class="btn" type="submit">Continuar no WhatsApp</button></form>
<noscript>Ao abrir o WhatsApp, conte sua necessidade, o que já tem em mãos e o prazo desejado.</noscript>
</aside></section>""")
tools=[
 ('/experimente/prompts/','Gerador de prompts','Descreva uma peça e copie a instrução para usar na ferramenta de IA que preferir.'),
 ('/experimente/convites/','Editor de convites','Escolha uma paleta, confira a prévia e baixe uma imagem pronta para compartilhar.'),
 ('/calculadora/','Calculadora','Combine serviços e quantidades para estimar o investimento.'),
 (CAT,'Catálogo e estoque','Busque produtos, simule uma venda e acompanhe o saldo com dados fictícios.'),
 ('/assets/master/inventario.csv','Planilha de inventário','Baixe um modelo CSV com campos para código, endereço, unidade, quantidade e mínimo.'),
 ('/direto/','Direto','Leia dicas de fotografia, inventário e organização de arquivos.')]
tools_html=''.join(f'<a class="tile" href="{url}"'+(' download' if url.endswith('.csv') else '')+f'><h2>{t}</h2><p>{d}</p></a>' for url,t,d in tools)
page('/experimente/', 'Experimente', 'Ferramentas online gratuitas para fazer convites, gerar prompts, simular um orçamento e organizar o estoque.',
 title('Ferramentas gratuitas','experimente.','Abra uma ferramenta ou baixe o modelo de inventário. Sem cadastro.')+
 f'<div class="wrap tool-grid lower">{tools_html}</div>')
page('/experimente/prompts/','Gerador de prompts','Monte um pedido para uma ferramenta de inteligência artificial com objetivo, público, formato e restrições.',
 title('<a href="/experimente/">Experimente</a> / criação','Gerador de prompts','Escreva com suas palavras. O gerador organiza o pedido no navegador e você escolhe onde usar o texto.')+fallback+"""
<div id="builder" class="wrap split lower detail" hidden><form id="prompt">
<label>O que você quer divulgar?<input required maxlength="160" id="goal" placeholder="Ex. Bolos caseiros por encomenda"></label>
<label>Para quem?<input id="who" maxlength="120" placeholder="Ex. Moradores do bairro"></label>
<label>Formato<select id="format"><option>Post vertical (1080 × 1350 px)</option><option>Story ou status (1080 × 1920 px)</option><option>Post quadrado (1080 × 1080 px)</option><option>Texto para WhatsApp</option><option>Descrição para catálogo</option></select></label>
<label>Estilo e cores<input id="style" maxlength="160" placeholder="Ex. Foto de produto em fundo claro"></label>
<label>Informações que devem aparecer<textarea rows="3" id="fixed" maxlength="600" placeholder="Título, data, contato e valores confirmados"></textarea></label>
<label>O que preservar ou evitar?<input id="limits" maxlength="250" placeholder="Ex. Não alterar a embalagem"></label>
<button type="submit" class="btn dark">Gerar prompt</button></form>
<aside><h2 class="medium">Seu texto</h2><p>Revise os detalhes e adapte a instrução antes de usar.</p>
<textarea aria-label="Instrução gerada" rows="9" id="result" placeholder="Seu prompt aparecerá aqui."></textarea>
<button type="button" class="btn" data-copy="result" disabled>Copiar prompt</button><p role="status"></p></aside></div>""")
page('/experimente/convites/','Editor de convites','Crie um convite digital personalizado, confira a prévia e baixe gratuitamente a imagem em PNG.',
 title('<a href="/experimente/">Experimente</a> / criação','Editor de convites','A prévia acompanha o que você digita. Baixe o convite em PNG vertical, com 1080 × 1350 pixels.')+fallback+"""
<div class="wrap split lower detail" hidden id="invitation"><form id="invite">
<label>Nome do evento<input id="event" maxlength="56" required placeholder="Ex. Café de inauguração"></label>
<label>Data e horário<input id="when" maxlength="54" required placeholder="Ex. Sábado, 12 de abril, às 16h"></label>
<label>Local<input id="place" required maxlength="90" placeholder="Nome do espaço ou endereço"></label>
<label>Mensagem ou confirmação<input id="rsvp" maxlength="80" placeholder="Ex. Confirme sua presença até sexta."></label>
<label>Paleta<select id="palette"><option value="violet">Uva e creme</option><option value="green">Verde e lima</option><option value="black">Grafite e laranja</option></select></label>
<button class="btn dark" type="submit">Baixar convite em PNG</button><p role="status"></p></form>
<div class="canvas-box"><canvas id="poster" width="1080" height="1350" aria-label="Prévia visual do convite com os dados informados">Prévia do convite</canvas><div id="download" hidden><img width="1080" height="1350" alt="Convite pronto para salvar"><a class="text" download="convite.png">Baixar novamente</a></div></div></div>""")
rows=''.join(f"""<div class="price-row"><label for="{key}">{n}<small>{u.replace('A partir de, por produto','Por produto')} · {'a partir de ' if u.startswith('A partir') else ''}R$ {v}</small></label>
<input id="{key}" data-price="{v}" name="{key}" min="0" max="9999" type="number" step="1" inputmode="numeric" value="0" aria-label="Quantidade de {n.lower()}"></div>""" for key,n,v,u in RATES)
page('/calculadora/','Calculadora de orçamento','Veja preços de referência para artes, visitas, catálogo, estoque e anúncios. Calcule o valor estimado do projeto.',
 title('Valores de referência','Calcule seu projeto.','Informe as quantidades. Cada grupo de dez artes avulsas recebe o preço do pacote. Se já escolheu pacotes, inclua só as peças extras como avulsas.')+
 """<div class="wrap lower split detail"><form id="calc"><h2 class="medium">Serviços e quantidades</h2>"""+rows+
 """<div class="actions"><button class="text" type="reset">Zerar quantidades</button><button class="text" type="button" id="sample">Usar exemplo</button></div>
<p class="note">Conte cada produto uma vez. Para o mesmo cadastro, escolha simples ou técnico. Se a visita fizer parte da diária, informe só a diária.</p></form>
<aside class="estimate"><p class="tag">Total estimado</p><output aria-live="polite" id="total">R$ 0,00</output><div id="details"></div>
<p>Estimativa sujeita à avaliação técnica. Deslocamento, despesas, descontos adicionais e serviços sob medida serão combinados antes da contratação.</p>
<div class="actions" id="quotes" hidden><button class="btn" type="button" data-copy="details" disabled>Copiar resumo</button><a class="btn line" href="/contato/" id="sendquote">Pedir orçamento</a></div><p role="status"></p>
<noscript>Para somar os valores, ative o JavaScript. Você também pode <a class="text" href="/contato/">pedir um orçamento</a>.</noscript>
</aside></div>""")
(ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+
    ''.join(f'<url><loc>{SITE}{p}</loc></url>\n' for p in pages+[PORT])+'</urlset>\n')
(ROOT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+SITE+'/sitemap.xml\n')
(ROOT/'assets/master/inventario.csv').write_text('Código;Produto;Endereço;Unidade;Quantidade contada;Estoque mínimo;Data da contagem;Observações\r\n',encoding='utf-8-sig')

