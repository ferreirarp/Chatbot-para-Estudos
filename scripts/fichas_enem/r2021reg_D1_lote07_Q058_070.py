#!/usr/bin/env python3
"""ENEM 2021, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 58 a 70 (Ciências Humanas)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_regular_D1_CD1"
FIL, GEO, HIS, SOC = "Filosofia", "Geografia", "História", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
SOCC = "Sociologia: conceitos e temas (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
GEOC = "Geografia: conceitos e população (complemento)"
HISC = "História: períodos e historiografia (complemento)"
GLOB = "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais"
IND = "História dos povos indígenas e a formação sócio-cultural brasileira"
HN = "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2021/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/enem2021_1dia.aspx"
PROVA_PDF = "https://download.inep.gov.br/enem/provas_e_gabaritos/2021_PV_impresso_D1_CD1.pdf"

novo("obj", "Resolução comentada do 1º dia do ENEM 2021 (Curso Objetivo)", OBJ, "comentario")
SLUG = {
    58: "no-contexto-das-grandes-cidades-brasileiras-situacao-apresentada-no-texto-vem-ocorrendo-como-cons",
    59: "o-texto-expoe-producao-de-um-conhecimento-que-se-constitui-pela",
    60: "qual-comportamento-coletivo-e-criticado-no-trecho-da-letra-da-cancao-lancada-em-1979",
    61: "intervencoes-urbanas-descritas-derivam-de-um-processo-socioespacial-que-busca",
    62: "um-efeito-desse-cenario-para-sociedade-brasileira-tem-sido-o",
    63: "o-texto-apresenta-uma-relacao-entre-atividade-economica-e-organizacao-social-marcada-peloa",
    64: "no-texto-caracterizacao-de-uma-minoria-decorre-da-existencia-de",
    65: "no-texto-o-autor-apresenta-delineamentos-eticos-que-correspondem-ao-s",
    66: "nesse-contexto-politicas-publicas-para-minimizar-problematica-descrita-devem-privilegiar",
    67: "de-acordo-com-o-texto-catastrofe-descrita-impactava-sociedades-medievais-por-proporcionar",
    68: "estrategia-comunicativa-adotada-pelos-indigenas-no-contexto-em-pauta-teve-por-efeito",
    69: "criacao-dessas-instituicoes-pelo-governo-vargas-representava-uma-estrategia-politica-de",
    70: "no-texto-relacao-socioespacial-dos-indigenas-evidencia-importancia-doa",
}
for k, s in SLUG.items():
    novo(f"desc{k}", f"Resolução da questão {k} (Descomplica)", DESC.format(s=s), "comentario")
ASS62 = "https://plataformaassaad.com.br/?p=10630"
ASS64 = "https://plataformaassaad.com.br/?p=10634"
novo("ass62", "Questão 62: resolução comentada (Plataforma Assaad)", ASS62, "comentario")
novo("ass64", "Questão 64: resolução comentada (Plataforma Assaad)", ASS64, "comentario")
novo("porto_maravilha", "Porto Maravilha (revitalização da zona portuária do Rio)", "https://pt.wikipedia.org/wiki/Porto_Maravilha", "wikipedia")
novo("ouc", "Operação Urbana Consorciada", "https://pt.wikipedia.org/wiki/Opera%C3%A7%C3%A3o_Urbana_Consorciada", "wikipedia")
novo("gado_novo", "Admirável Gado Novo (canção de Zé Ramalho, 1979)", "https://pt.wikipedia.org/wiki/Admir%C3%A1vel_Gado_Novo", "wikipedia")
novo("luta_classes", "Luta de classes", "https://pt.wikipedia.org/wiki/Luta_de_classes", "wikipedia")
novo("manifesto", "Manifesto Comunista (Marx e Engels, 1848)", "https://pt.wikipedia.org/wiki/Manifesto_comunista", "wikipedia")
novo("pyelito", "Pyelito kue-Mbarakay (comunidade Guarani-Kaiowá da carta de 2012)", "https://pt.wikipedia.org/wiki/Pyelito_kue-Mbarakay", "wikipedia")
novo("ibge", "Instituto Brasileiro de Geografia e Estatística (IBGE)", "https://pt.wikipedia.org/wiki/Instituto_Brasileiro_de_Geografia_e_Estat%C3%ADstica", "wikipedia")
novo("estado_novo", "Estado Novo (1937-1945)", "https://pt.wikipedia.org/wiki/Terceira_Rep%C3%BAblica_Brasileira", "wikipedia")
novo("dit", "Divisão internacional do trabalho", "https://pt.wikipedia.org/wiki/Divis%C3%A3o_internacional_do_trabalho", "wikipedia")


def fontes(k, *extra):
    return (DESC.format(s=SLUG[k]),) + tuple(extra) + (OBJ, PROVA_PDF)


INEP = "\n\n**Dados do INEP:** habilidade {h} de Ciências Humanas; dificuldade {d} (nota equivalente {n})."

F = {
    "58": mc(
        "A geógrafa Ana Fani Carlos diz que a vida das pessoas muda tão rápido quanto a cidade: o lugar da festa e do encontro quase desaparece, as crianças quase não brincam na rua, pedaços da cidade são vendidos como mercadorias, árvores são destruídas, praças viram concreto. Os habitantes perdem suas referências, e a imagem da grande cidade lembra **um guindaste**: britadeiras e betoneiras mostram a transformação diária.\n\nA pergunta: nas grandes cidades brasileiras, essa situação ocorre como consequência de quê?",
        "Prédios novos, praças concretadas, árvores derrubadas, guindastes por toda parte: a cidade está sempre mudando sua forma visível. Isso é a **alteração da organização da paisagem geográfica**. Resposta **E**.",
        {"A": "O texto mostra o contrário: os modos de convívio (festa, encontro, brincadeira) estão desaparecendo.",
         "B": "O espaço público está sendo perdido (praças viram concreto, pedaços da cidade são vendidos).",
         "C": "As árvores são destruídas; não há ampliação de controle ambiental.",
         "D": "O texto não fala de participação política."},
        "As palavras \"guindaste\", \"britadeiras\", \"betoneiras\" e \"concreto\" falam da **paisagem** em transformação.",
        [rec("desc58", "correta", "Descomplica")],
        [cl(GEO, ORG, "Vida urbana", "Transformação acelerada da paisagem urbana"),
         cl(GEO, GEOC, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Paisagem e perda de referências do lugar")],
        "**Objetivo:** relacionar mudanças no modo de vida urbano às transformações da paisagem.\n\n**O que facilita:** as imagens de obras e concreto.\n\n**O que dificulta:** quase nada; A, B e C dizem o oposto do texto." + INEP.format(h="H19", d="fácil", n=570),
        "Peça que os alunos comparem uma foto antiga e uma atual de uma rua da cidade (o Google Street View tem fotos de anos diferentes) e listem o que mudou.",
        "A verticalização e a especulação imobiliária em bairros centrais têm sido debatidas nas revisões dos planos diretores de capitais como São Paulo (2023).",
        recp("obj"),
        fontes(58)),
    "59": mc(
        "O texto conta que, no semiárido, o sertanejo desenvolveu uma observação detalhada da natureza para **prever o tempo e o clima**, usando a posição dos astros, as constelações e as nuvens. Por exemplo: a estação será chuvosa se a primeira lua cheia de janeiro \"sair vermelha, por detrás de uma barra de nuvens\"; se surgir prateada, é sinal de seca.\n\nA pergunta: esse conhecimento se constitui pelo quê?",
        "O saber do sertanejo vem de **observar** a natureza ao longo do tempo (a cor da lua, as nuvens, os astros) e passar essas observações adiante. É um conhecimento construído pela **experiência perceptiva**. Resposta **B**.",
        {"A": "O conhecimento não vem de método científico, e sim da observação cotidiana e da tradição.",
         "C": "É o contrário: esse saber faz parte das tradições sertanejas.",
         "D": "O texto mostra um saber local e específico, não a padronização de culturas.",
         "E": "Não há uniformização; o saber é próprio do semiárido."},
        "\"Acuidade para a observação\" = perceber pelos sentidos. Daí, **experiência perceptiva**.",
        [rec("desc59", "correta", "Descomplica")],
        [cl(GEO, NAT, "Situação geral da atmosfera e classificação climática", "Previsão popular do tempo no semiárido"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Saberes tradicionais sertanejos")],
        "**Objetivo:** reconhecer a origem de um saber tradicional.\n\n**O que facilita:** o texto descreve a observação da lua e das nuvens.\n\n**O que dificulta:** quase nada." + INEP.format(h="H27", d="fácil", n=543),
        "Apresente os \"profetas da chuva\" do Ceará, que se reúnem todo ano em Quixadá para dar suas previsões, e compare com a previsão meteorológica oficial.",
        "Os encontros anuais dos profetas da chuva no sertão cearense continuam atraindo pesquisadores e imprensa e já foram objeto de estudos que comparam suas previsões com as da meteorologia.",
        recp("obj"),
        fontes(59)),
    "60": mc(
        "No trecho de \"Admirável gado novo\", de Zé Ramalho (1979), o eu lírico fala a \"vocês que fazem parte dessa **massa** / que passa nos projetos do futuro\": é duro caminhar tanto e \"dar muito mais do que receber\". E o refrão: \"Ê, ô, ô, **vida de gado** / Povo marcado / Ê, povo feliz!\"\n\nA pergunta: que comportamento coletivo é criticado?",
        "Chamar o povo de \"gado\" é dizer que ele é conduzido sem reagir, trabalha mais do que recebe e ainda se diz \"feliz\". A canção critica a **passividade social**. Resposta **B**.",
        {"A": "O \"gado\" é o oposto de militante: segue sem questionar.",
         "C": "\"Dar muito mais do que receber\" aqui é exploração, não generosidade religiosa.",
         "D": "A canção não fala de moral pessoal.",
         "E": "Não há inconformismo; o povo marcado aceita sua situação (\"povo feliz\", com ironia)."},
        "A metáfora central (**gado**) diz tudo: animal marcado, conduzido em grupo, que não escolhe o caminho.",
        [rec("gado_novo", "enunciado"), rec("desc60", "correta", "Descomplica")],
        [cl(SOC, SOCC, "Poder, Estado e cidadania", "Crítica à passividade social em Admirável gado novo"),
         cl(HIS, HISC, "Ditadura militar (1964-1985)", "Canção de crítica social no fim dos anos 1970")],
        "**Objetivo:** interpretar a crítica social de uma canção.\n\n**O que facilita:** a metáfora \"vida de gado\".\n\n**O que dificulta:** o \"povo feliz\" é irônico; quem lê ao pé da letra pode hesitar." + INEP.format(h="H24", d="mediana", n=603),
        "Conte que a canção se inspira em *Admirável mundo novo*, de Aldous Huxley. Peça que a turma discuta: que \"projetos do futuro\" o povo carregava em 1979 sem receber os benefícios?",
        "A canção virou tema dos sem-terra na novela *O Rei do Gado* (1996) e continua sendo regravada e citada em protestos.",
        recp("gado_novo", "obj"),
        fontes(60)),
    "61": mc(
        "O texto diz que, desde 2009, a zona portuária do Rio passa pela operação urbana **Porto Maravilha**, parte da tentativa de tornar a cidade um **polo de serviços internacional**. A \"revitalização\" deveria trocar uma paisagem do início do século XX por torres comerciais, espaços de consumo e lazer e cerca de 100 mil novos moradores, colocando o porto ao lado dos *waterfronts* (orlas revitalizadas) de **Baltimore, Barcelona e Buenos Aires**.\n\nA pergunta: essas intervenções derivam de um processo que busca o quê?",
        "Torres comerciais, polo de serviços internacional e comparação com cidades estrangeiras: o objetivo é colocar o Rio na disputa entre cidades do mundo por investimentos, empresas e turistas. É a **intensificação da participação na competitividade global**. Resposta **A**.",
        {"B": "Atrair torres comerciais e novos moradores **valoriza** os imóveis; não contém a especulação.",
         "C": "O título do artigo fala de cortiços; a operação mira novos moradores e investimentos, não moradia popular.",
         "D": "A ideia é \"deixar para trás\" a paisagem antiga, não valorizar funções tradicionais.",
         "E": "O texto não fala de participação dos moradores nas decisões."},
        "Quando um projeto urbano se compara a cidades estrangeiras e fala em \"polo internacional\", pense em **competição global entre cidades**.",
        [rec("porto_maravilha", "enunciado"), rec("ouc", "analise"), rec("desc61", "correta", "Descomplica")],
        [cl(GEO, ORG, "Vida urbana", "Porto Maravilha e a cidade-mercadoria"),
         cl(GEO, PROD, GLOB, "Cidades globais e competição por investimentos")],
        "**Objetivo:** reconhecer a lógica de uma grande intervenção urbana.\n\n**O que facilita:** as expressões \"polo de serviços internacional\" e os exemplos de Baltimore, Barcelona e Buenos Aires.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis de Humanas." + INEP.format(h="H18", d="facílima", n=528),
        "Mostre fotos do Boulevard Olímpico e do Museu do Amanhã e pergunte: para quem esses espaços foram pensados? O que aconteceu com os antigos moradores da região?",
        "Grandes eventos (Copa de 2014, Olimpíada de 2016) aceleraram obras como o Porto Maravilha; estudos posteriores discutem gentrificação e a baixa ocupação residencial prometida.",
        recp("porto_maravilha", "ouc", "obj"),
        fontes(61)),
    "62": mc(
        "Um texto do Ipea afirma que a indústria brasileira tem **inserção ínfima nas novas tecnologias** da microeletrônica, que elevariam a produtividade de forma sustentada. Há décadas, o crescimento depende das **commodities agroindustriais** e da indústria do **antigo padrão fordista**, que tem pouca capacidade de gerar inovações.\n\nA pergunta: qual tem sido um efeito desse cenário para a sociedade brasileira?",
        "Sem produzir tecnologia de ponta, o Brasil exporta produtos primários (cujo preço é definido lá fora) e importa tecnologia. O país fica dependente de decisões e movimentos da economia mundial: **subordinação aos fluxos globais**. Resposta **D**.",
        {"A": "O texto não fala de preço de alimentos; e a dependência de commodities pode até encarecer a cesta quando os preços internacionais sobem.",
         "B": "Não há relação entre o cenário e uma volta à estatização.",
         "C": "Baixa produtividade não amplia o poder de consumo.",
         "E": "O texto mostra justamente a **falta** de modernização tecnológica."},
        "Pergunte: um país que vende commodities e compra tecnologia **controla** ou **depende** do mercado mundial?",
        [rec("dit", "analise"), rec("ass62", "correta", "Plataforma Assaad"), rec("desc62", "A", "Descomplica")],
        [cl(GEO, PROD, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Baixa inserção tecnológica da indústria brasileira"),
         cl(GEO, PROD, GLOB, "Dependência de commodities e subordinação à economia global")],
        "**Objetivo:** inferir consequências da estrutura produtiva brasileira.\n\n**O que facilita:** a crítica à dependência de commodities.\n\n**O que dificulta:** a resposta não está escrita no texto; é preciso relacionar baixa tecnologia + commodities a dependência externa (conceito da teoria da dependência e da divisão internacional do trabalho)." + INEP.format(h="H20", d="difícil", n=695),
        "Peça que a turma pesquise a pauta de exportações e de importações do Brasil (soja, minério, petróleo × chips, máquinas, remédios) e tire conclusões.",
        "O governo lançou em 2024 um plano para atrair a produção de semicondutores ao Brasil, em meio à disputa global por chips.",
        recp("dit", "ass62", "obj"),
        fontes(62, ASS62)),
    "63": mc(
        "O texto, sobre a Amazônia mineral, diz que a mineração gera conflitos com extrativistas, quilombolas, pequenos agricultores, ribeirinhos, pescadores e indígenas. Esses grupos têm dificuldade de manter suas **dinâmicas territoriais** depois da chegada da mineradora, muitas vezes sem compensação. E mesmo a compensação não evita o \"**esgarçamento das relações sociais**\" desses grupos, que sofrem com a reconstrução abrupta de suas identidades.\n\nA pergunta: a relação entre atividade econômica e organização social é marcada pelo quê?",
        "\"Esgarçamento das relações sociais\" e perda das dinâmicas territoriais significam que os laços dessas comunidades com o lugar e entre si se desfazem. É o **rompimento de vínculos locais**. Resposta **B**.",
        {"A": "O problema não é falta de incentivo cultural, e sim a desestruturação dos grupos.",
         "C": "A mineração traz muito investimento; o problema é o efeito sobre as comunidades.",
         "D": "Não há práticas agroecológicas no texto.",
         "E": "O texto diz que muitas comunidades ficam sem compensação nenhuma; não enriquecem."},
        "Traduza a expressão difícil: \"esgarçamento das relações\" = os laços se rompem.",
        [rec("desc63", "correta", "Descomplica")],
        [cl(GEO, NAT, HN, "Mineração na Amazônia e conflitos territoriais"),
         cl(GEO, GEOC, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Território e identidade de povos tradicionais")],
        "**Objetivo:** reconhecer impactos sociais de uma atividade econômica.\n\n**O que facilita:** a expressão \"esgarçamento das relações sociais\".\n\n**O que dificulta:** o vocabulário acadêmico (dinâmicas territoriais)." + INEP.format(h="H30", d="mediana", n=637),
        "Mostre o caso de Barcarena (PA) ou de Mariana (MG) e peça que a turma liste o que as comunidades perderam além de dinheiro.",
        "O garimpo ilegal na Terra Indígena Yanomami levou a uma emergência de saúde pública declarada pelo governo federal em 2023.",
        recp("obj"),
        fontes(63)),
    "64": mc(
        "Deleuze e Guattari, em *Mil platôs*, escrevem que \"maioria\" não é uma quantidade maior, e sim **um padrão** a partir do qual tanto quantidades maiores quanto menores são chamadas de minoritárias. \"**Maioria supõe um estado de dominação.**\" É nesse sentido que mulheres, crianças e animais são minoritários.\n\nA pergunta: a caracterização de uma minoria decorre da existência de quê?",
        "As mulheres são numericamente metade da população, mas são \"minoria\" porque estão fora do padrão dominante. Ser minoria não depende de número nem de natureza: depende de quem impõe o padrão. São **relações de natureza arbitrária** (de poder, não naturais nem lógicas). Resposta **C**.",
        {"A": "O texto não fala de risco de extinção.",
         "B": "Não há menção ao Estado nem a incentivos.",
         "D": "Dominação é uma relação **assimétrica**, o oposto de simétrica.",
         "E": "Mulheres, crianças e animais poderiam sugerir biologia, mas o texto define minoria pela posição em relação a um padrão de dominação, não pelo corpo."},
        "O texto nega o critério numérico e afirma o critério de **dominação**. Procure a alternativa que fala de relação de poder sem base natural.",
        [rec("ass64", "correta", "Plataforma Assaad"), rec("desc64", "E", "Descomplica")],
        [cl(FIL, FILC, "Filosofia contemporânea", "Deleuze e Guattari: minoria como relação de dominação"),
         cl(SOC, SOCC, "Desigualdade e estratificação social", "Maioria e minoria além do critério numérico")],
        "**Objetivo:** interpretar um conceito filosófico de minoria.\n\n**O que facilita:** a frase \"Maioria supõe um estado de dominação\".\n\n**O que dificulta:** a palavra \"arbitrária\" não aparece no texto, e E parece apoiada pelos exemplos (mulheres, crianças, animais)." + INEP.format(h="H11", d="difícil", n=709),
        "Pergunte à turma: as mulheres são maioria ou minoria no Brasil? Use dados do IBGE e depois o texto de Deleuze e Guattari para mostrar os dois sentidos da palavra.",
        "O debate sobre representação de grupos minorizados na política (cotas de candidaturas femininas e negras) segue ativo a cada eleição.",
        recp("ass64", "obj"),
        fontes(64, ASS64)),
    "65": mc(
        "Friedrich Engels, em *A situação da classe trabalhadora na Inglaterra*, fala diretamente aos operários: observando a classe média, \"vossa **adversária**\", concluiu que eles têm razão em não esperar dela ajuda, pois seus **interesses são diametralmente opostos** aos dos trabalhadores, mesmo que ela diga sentir simpatia. \"Mas seus atos desmentem suas palavras.\"\n\nA pergunta: os delineamentos éticos apresentados correspondem a quê?",
        "Engels diz que operários e burguesia (a \"classe média\" do texto) têm interesses opostos e são adversários. Essa ideia de conflito entre classes é o **conceito de luta de classes**. Resposta **A**.",
        {"B": "A mais-valia trata da exploração no processo de produção (o valor que o trabalhador gera e não recebe); o texto fala de oposição de interesses entre classes.",
         "C": "O texto não discute método científico.",
         "D": "\"Processo indagativo\" não descreve o trecho; Engels afirma uma conclusão, não um método de perguntas.",
         "E": "O fetichismo da mercadoria trata da relação entre pessoas e mercadorias; não aparece no texto."},
        "\"Adversária\" + \"interesses diametralmente opostos\" = **luta de classes**.",
        [rec("luta_classes", "correta"), rec("manifesto", "analise"), rec("desc65", "correta", "Descomplica")],
        [cl(SOC, SOCC, "Teoria sociológica clássica", "Engels e a luta de classes"),
         cl(FIL, ORG, "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX e XX", "Crítica socialista à sociedade industrial")],
        "**Objetivo:** reconhecer um conceito do marxismo num texto de Engels.\n\n**O que facilita:** as palavras \"adversária\" e \"interesses opostos\".\n\n**O que dificulta:** quase nada; foi a questão mais fácil de Humanas." + INEP.format(h="H23", d="facílima", n=465),
        "Leia a frase inicial do *Manifesto Comunista* (\"A história de toda sociedade até hoje é a história da luta de classes\") e compare com o trecho de Engels.",
        "Greves e negociações salariais, como as de trabalhadores de aplicativos, costumam ser lidas por diferentes correntes como exemplos (ou não) de conflito de classes.",
        recp("luta_classes", "manifesto", "obj"),
        fontes(65)),
    "66": mc(
        "O *Mapa do encarceramento* (2015) mostra que a população presa no Brasil cresceu **74% entre 2005 e 2012**. O perfil: homens, **jovens** (abaixo de 29 anos), **negros**, com **ensino fundamental incompleto**, acusados de **crimes patrimoniais** (contra o patrimônio, como furto e roubo), em regime fechado, com penas de quatro a oito anos.\n\nA pergunta: as políticas públicas para minimizar o problema devem privilegiar o quê?",
        "O perfil mostra jovens negros e pouco escolarizados presos por crimes contra o patrimônio: um retrato da exclusão social. Para reduzir o encarceramento, é preciso atacar a causa com educação, emprego e oportunidades: **promoção da inclusão social**. Resposta **B**.",
        {"A": "Crimes são tratados pelo Código **Penal**, não pelo Civil; e o problema é social.",
         "C": "Reduzir a maioridade penal levaria **mais** jovens à prisão, piorando o problema.",
         "D": "O perfil é de crimes patrimoniais de pessoas pobres, não de corrupção política.",
         "E": "Aumentar o tempo de prisão aumentaria a população carcerária."},
        "\"Minimizar a problemática\" = reduzir o encarceramento. Descarte as alternativas que **aumentariam** o número de presos.",
        [rec("desc66", "correta", "Descomplica")],
        [cl(SOC, SOCC, "Desigualdade e estratificação social", "Perfil da população carcerária e exclusão social"),
         cl(SOC, SOCC, "Relações étnico-raciais", "Encarceramento de jovens negros no Brasil")],
        "**Objetivo:** propor política pública coerente com um diagnóstico social.\n\n**O que facilita:** C e E aumentariam o problema; A e D não têm relação com o perfil.\n\n**O que dificulta:** quase nada." + INEP.format(h="H12", d="fácil", n=554),
        "Peça que a turma relacione cada característica do perfil (jovem, negro, baixa escolaridade, crime patrimonial) a uma política pública possível.",
        "O Anuário Brasileiro de Segurança Pública mostra que o Brasil tem uma das maiores populações carcerárias do mundo, e o STF reconheceu em 2023 o \"estado de coisas inconstitucional\" dos presídios.",
        recp("obj"),
        fontes(66)),
    "67": mc(
        "O historiador Leandro Rust conta que, no Reino da Itália entre 880 e 1080, os **incêndios** eram o tormento mais frequente das cidades, mais que guerras ou revoltas. Os medievais os viam como castigos antes do juízo final, \"um quinto cavaleiro apocalíptico\". O impacto ia além da destruição: as medidas das autoridades aproveitavam a devastação para **alterar e expandir a topografia urbana** e também **as práticas sociais** até então vigentes.\n\nA pergunta: a catástrofe impactava as sociedades medievais por proporcionar o quê?",
        "Depois dos incêndios, as autoridades reconstruíam a cidade de outro jeito (mudando o traçado, a topografia) e mudavam também as práticas sociais. É a **reconfiguração dos espaços ocupados e das dinâmicas comunitárias**. Resposta **E**.",
        {"A": "O texto não fala de prevenção nem de regras sanitárias.",
         "B": "Não há denúncia de descaso público nem de degradação ambiental.",
         "C": "O texto lembra que os medievais viam os incêndios como castigo divino, mas isso era a crença que já existia; o impacto descrito é sobre o espaço e as práticas sociais.",
         "D": "As autoridades agem, mas o texto não diz que os sistemas políticos mudaram; mudaram a topografia e as práticas sociais."},
        "A última frase do texto responde à pergunta: \"alterar e expandir não só a topografia urbana, mas as práticas sociais\".",
        [rec("desc67", "correta", "Descomplica")],
        [cl(HIS, HISC, "Idade Média", "Incêndios urbanos na Itália medieval e reconstrução das cidades"),
         cl(HIS, ORG, "Vida urbana", "Catástrofe e transformação do espaço urbano")],
        "**Objetivo:** identificar o impacto social de uma catástrofe segundo um texto historiográfico.\n\n**O que facilita:** a última frase descreve o impacto.\n\n**O que dificulta:** o texto é longo e o trecho sobre castigo divino atrai para C." + INEP.format(h="H26", d="mediana", n=633),
        "Compare com o Grande Incêndio de Londres (1666), após o qual a cidade foi reconstruída em pedra e com ruas mais largas. Pergunte: que catástrofes recentes mudaram cidades brasileiras?",
        "As enchentes de 2024 no Rio Grande do Sul levaram a debates sobre reconstruir ou realocar bairros inteiros, uma versão atual da questão.",
        recp("obj"),
        fontes(67)),
    "68": mc(
        "O texto conta que o protagonismo indígena tem usado as novas tecnologias numa estratégia de \"**des-invisibilização**\". Em 2012, depois de uma liminar mandar os Guarani-Kaiowá de Pyelito Kue saírem de suas terras, eles divulgaram uma carta dizendo que preferiam morrer a sair. A carta gerou grande mobilização na internet: **milhares de pessoas** usaram a hashtag #somostodosGuarani-Kaiowá ou acrescentaram o sobrenome Guarani-Kaiowá aos seus perfis nas redes sociais.\n\nA pergunta: que efeito teve a estratégia comunicativa?",
        "Pessoas que não eram indígenas passaram a se identificar com a causa e a divulgá-la. A estratégia teve o efeito de **angariar o apoio de segmentos étnicos externos**. Resposta **E**.",
        {"A": "A estratégia **fortaleceu** a militância, levando a causa a milhares de pessoas.",
         "B": "A carta afirmava a ligação com a terra, reforçando a identidade.",
         "C": "Não há relação com mercado global.",
         "D": "A mobilização aproximou outros grupos da causa; não distanciou os indígenas de sua cultura."},
        "Quem colocou \"Guarani-Kaiowá\" no sobrenome? Pessoas **de fora** do grupo. Isso é apoio externo.",
        [rec("pyelito", "enunciado"), rec("desc68", "correta", "Descomplica")],
        [cl(HIS, DIV, IND, "Mobilização Guarani-Kaiowá nas redes sociais (2012)"),
         cl(SOC, SOCC, "Movimentos sociais", "Ativismo digital e luta pela terra")],
        "**Objetivo:** identificar o efeito de uma estratégia de comunicação de um movimento social.\n\n**O que facilita:** a descrição da hashtag e da mudança de sobrenome.\n\n**O que dificulta:** a expressão \"segmentos étnicos externos\" é abstrata." + INEP.format(h="H22", d="fácil", n=563),
        "Peça que a turma pesquise uma campanha recente de povos indígenas nas redes (por exemplo, contra o marco temporal) e analise quem participou.",
        "A disputa sobre o marco temporal das terras indígenas, julgada pelo STF em 2023 e retomada pelo Congresso, mobilizou de novo campanhas nas redes.",
        recp("pyelito", "obj"),
        fontes(68)),
    "69": mc(
        "O texto, do CPDOC/FGV, diz que o governo Vargas, sobretudo no Estado Novo (1937-1945), queria construir um Estado capaz de criar uma nova sociedade, com foco no **território**. Por isso criou instituições para **fornecer dados confiáveis** à ação do governo: o Conselho Nacional de Geografia, o de Cartografia, o de Estatística e o **IBGE** (1938).\n\nA pergunta: a criação dessas instituições representava que estratégia política?",
        "Geografia, cartografia e estatística servem para conhecer o país: onde vive a população, o que produz cada região, como é o território. O governo queria **obter conhecimento científico das diversidades regionais** para planejar e agir. Resposta **C**.",
        {"A": "O objetivo era conhecer o território para agir sobre ele (inclusive ocupá-lo), não preservar a paisagem do sertão.",
         "B": "O texto não fala de controle de natalidade.",
         "D": "Não há menção a conter a migração campo-cidade.",
         "E": "O texto fala em dados para a ação do governo, não em criar novas unidades da federação."},
        "Quatro instituições de **dados** (geografia, cartografia, estatística): o objetivo é **conhecer** o país.",
        [rec("ibge", "enunciado"), rec("estado_novo", "analise"), rec("desc69", "correta", "Descomplica")],
        [cl(HIS, HISC, "Era Vargas", "Criação do IBGE e conhecimento do território no Estado Novo"),
         cl(GEO, ORG, "Formação territorial brasileira", "Marcha para o Oeste e integração do território")],
        "**Objetivo:** reconhecer a função política das instituições criadas por Vargas.\n\n**O que facilita:** a frase \"fornecer dados confiáveis para a ação do governo\".\n\n**O que dificulta:** E pode atrair quem lembra que Vargas criou territórios federais em 1943." + INEP.format(h="H8", d="mediana", n=607),
        "Mostre a divisão regional do Brasil feita pelo IBGE em 1942 e compare com a atual. Por que um governo precisa saber dividir e medir o país?",
        "O Censo de 2022, adiado pela pandemia e por cortes de verba, revelou mudanças como a queda do crescimento populacional e o envelhecimento da população.",
        recp("ibge", "estado_novo", "obj"),
        fontes(69)),
    "70": mc(
        "O texto conta que \"cientistas Xavante\" explicaram os mistérios da germinação das sementes do Cerrado: eles sabiam **quebrar a dormência**. Algumas sementes precisavam do fogo; outras, passar pelo sistema digestivo de animais (\"esta outra quando a anta caga a semente, aquela precisa ser comida pelo lobo\"). Unindo os conhecimentos dos cientistas da aldeia e da cidade, uma área do Cerrado foi **totalmente recuperada**.\n\nA pergunta: a relação socioespacial dos indígenas evidencia a importância do quê?",
        "O saber dos Xavante sobre fogo, animais e sementes, passado de geração em geração, foi essencial para recuperar o Cerrado. Isso mostra a importância do **saber tradicional para a conservação ambiental**. Resposta **C**.",
        {"A": "Não se trata de agricultura nem de logística nacional.",
         "B": "O texto fala de sementes do Cerrado, não de hortaliças para a cidade.",
         "D": "Os animais citados são silvestres (anta, lobo-guará); não há criação de gado.",
         "E": "A recuperação é ecológica, não um reflorestamento comercial."},
        "\"Cientistas da aldeia\" + \"área do Cerrado recuperada\" = saber tradicional a serviço da conservação.",
        [rec("desc70", "correta", "Descomplica")],
        [cl(GEO, NAT, HN, "Saber Xavante e recuperação do Cerrado"),
         cl(HIS, DIV, IND, "Conhecimentos tradicionais indígenas")],
        "**Objetivo:** reconhecer o valor dos saberes tradicionais na conservação ambiental.\n\n**O que facilita:** o texto é claro e as alternativas erradas fogem do tema.\n\n**O que dificulta:** quase nada." + INEP.format(h="H26", d="fácil", n=535),
        "Explique o que é dormência de sementes e por que algumas espécies do Cerrado dependem do fogo. Relacione com o manejo do fogo feito por brigadas indígenas.",
        "Brigadas indígenas do Prevfogo/Ibama usam o manejo integrado do fogo, com queimas controladas no início da seca, para evitar grandes incêndios no Cerrado.",
        recp("obj"),
        fontes(70)),
}

salvar(PROVA, F)
