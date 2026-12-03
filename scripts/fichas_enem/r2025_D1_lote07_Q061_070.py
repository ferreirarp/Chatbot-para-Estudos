#!/usr/bin/env python3
"""ENEM 2025, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 61 a 70."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_regular_D1_CD1"
GEO, HIS, FIL, SOC = "Geografia", "História", "Filosofia", "Sociologia"
FILC = "Filosofia: períodos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2025/primeiro-dia/{s}/"
TM = "https://www.todamateria.com.br/prova-de-linguagens-e-ciencias-humanas-enem-2025-com-gabarito-explicado/"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-enem-2025-1o-dia/"
S = {63: "qual-condicao-favoreceu-o-cenario-produtivo-exposto-na-figura",
     65: "reflexao-contida-no-texto-faz-referencia-aos-pressupostos-de-uma-doutrina-etica-representada-pelo",
     66: "qual-e-caracteristica-da-sociedade-industrial-seculo-xx-apresentada-no-texto",
     67: "o-texto-considera-promocao-da-justica-como-um-mecanismo-de",
     68: "analise-dos-elementos-presentes-na-fotografia-permite-identificar-qual-caracteristica-socioespacia",
     69: "conforme-o-texto-no-imaginario-dos-fieis-cristaos-periodo-medieval-salvacao-era-alcancada-por",
     70: "situacao-de-desmoronamento-solo-descrita-no-texto-origina-se-da"}

for n, s in S.items():
    novo(f"desc{n}", f"Comentário da questão {n} (prova azul)", DESC.format(s=s), "comentario")
for n in (61, 62, 63, 64, 67, 69, 70):
    novo(f"ass{n}", f"Resolução comentada da questão {n} (caderno azul)", ASS.format(n=n), "comentario")
novo("tm_d1", "Prova de Linguagens e Ciências Humanas do ENEM 2025 com gabarito explicado (Toda Matéria)", TM, "comentario")
novo("at66", "Resolução da questão 66 (prova azul; numeração da prova amarela no título)", "https://aprovatotal.com.br/?p=60757", "comentario")
novo("formas_gov", "Teoria das formas de governo", "https://pt.wikipedia.org/wiki/Teoria_das_formas_de_governo", "wikipedia")
novo("politica_ari", "Política (Aristóteles)", "https://pt.wikipedia.org/wiki/Pol%C3%ADtica_(Arist%C3%B3teles)", "wikipedia")
novo("utopia_livro", "Utopia (livro de Thomas More)", "https://pt.wikipedia.org/wiki/Utopia_(livro)", "wikipedia")
novo("modernidade_liquida", "Modernidade líquida (Bauman)", "https://pt.wikipedia.org/wiki/Modernidade_l%C3%ADquida", "wikipedia")
novo("agro_br", "Agronegócio no Brasil", "https://pt.wikipedia.org/wiki/Agroneg%C3%B3cio_no_Brasil", "wikipedia")
novo("soja_br", "Produção de soja no Brasil", "https://pt.wikipedia.org/wiki/Produ%C3%A7%C3%A3o_de_soja_no_Brasil", "wikipedia")
novo("tonelero", "Atentado da rua Tonelero", "https://pt.wikipedia.org/wiki/Atentado_da_rua_Tonelero", "wikipedia")
novo("lacerda", "Carlos Lacerda", "https://pt.wikipedia.org/wiki/Carlos_Frederico_Werneck_de_Lacerda", "wikipedia")
novo("altruismo", "Altruísmo (ética)", "https://pt.wikipedia.org/wiki/Altru%C3%ADsmo_(%C3%A9tica)", "wikipedia")
novo("ideologia_si", "Ideologia da Sociedade Industrial (O homem unidimensional, de Marcuse)", "https://pt.wikipedia.org/wiki/Ideologia_da_Sociedade_Industrial", "wikipedia")
novo("frankfurt", "Escola de Frankfurt", "https://pt.wikipedia.org/wiki/Escola_de_Frankfurt", "wikipedia")
novo("escravidao_moderna", "Escravidão moderna no Brasil", "https://pt.wikipedia.org/wiki/Escravid%C3%A3o_moderna_no_Brasil", "wikipedia")
novo("desapropriacao", "Desapropriação", "https://pt.wikipedia.org/wiki/Desapropria%C3%A7%C3%A3o", "wikipedia")
novo("cruzadas", "Cruzadas", "https://pt.wikipedia.org/wiki/Cruzada", "wikipedia")
novo("clermont", "Concílio de Clermont", "https://pt.wikipedia.org/wiki/Conc%C3%ADlio_de_Clermont", "wikipedia")
novo("dolina", "Dolina", "https://pt.wikipedia.org/wiki/Dolina", "wikipedia")
novo("intemperismo", "Meteorização (intemperismo)", "https://pt.wikipedia.org/wiki/Intemperismo", "wikipedia")
novo("calcario", "Calcário", "https://pt.wikipedia.org/wiki/Calc%C3%A1rio", "wikipedia")


def inepch(h, nivel, nota):
    return f"**Dados do INEP:** habilidade {h} de Ciências Humanas; dificuldade {nivel} (nota equivalente {nota})."


F = {
    "61": mc(
        "O trecho é da **Política**, de Aristóteles. Ele diz que o poder supremo pode estar nas mãos de **um** homem, de **poucos** (a minoria) ou de **todos**. Quando governam visando o **bem comum**, as constituições são justas; quando visam só o interesse de quem governa, surge um **desvio**.\n\nA pergunta: que três formas de governo (as justas) estão na base dessa teoria?",
        "As três formas **justas** de Aristóteles são: governo de **um** = **monarquia**; de **poucos** = **aristocracia**; de **muitos** = **democracia** (no texto de Aristóteles, *politeia*, às vezes traduzida por \"república\" ou \"governo constitucional\"). Resposta **E**.",
        {"A": "Tirania e oligarquia são as formas **desviadas** de monarquia e aristocracia; não são a base justa.",
         "B": "Burocracia, autarquia e império não fazem parte da classificação de Aristóteles.",
         "C": "Ditadura, autocracia e anarquia são termos de outras épocas e não seguem o critério \"um, poucos, todos\".",
         "D": "Plutocracia (governo dos ricos), tecnocracia e demagogia não formam a classificação clássica."},
        "Use o critério do texto: **quantos governam** (um, poucos, todos) + **para quem** (bem comum ou interesse próprio). Monta-se uma tabela de 3 × 2.",
        [rec("formas_gov", "correta"), rec("politica_ari", "enunciado"), rec("ass61", "analise", "Plataforma Assaad")],
        [cl(FIL, FILC, "Filosofia antiga", "Aristóteles: formas justas e desviadas de governo"),
         cl(FIL, FILC, "Filosofia política", "Monarquia, aristocracia e democracia (politeia)")],
        "**Objetivo:** reconhecer a classificação aristotélica das formas de governo.\n\n**O que facilita:** o critério está explícito no texto.\n\n**O que dificulta:** A mistura formas desviadas com a \"república\"; quem decorou só os nomes pode confundir. Uma observação para o professor: Aristóteles chama a forma justa de muitos de *politeia* e usa \"democracia\" para o desvio; a alternativa E segue a nomenclatura escolar mais comum.\n\n" + inepch("H24", "facílima", 503),
        "Monte no quadro a tabela 3 × 2 (um/poucos/muitos × bem comum/interesse próprio) e peça que os alunos classifiquem governos da história e da atualidade.",
        "A pergunta de Aristóteles (o governo serve ao bem comum ou a um grupo?) continua sendo usada para avaliar democracias, em debates sobre corrupção e captura do Estado por interesses privados.",
        recp("formas_gov", "politica_ari"),
        (ASS.format(n=61), TM)),
    "62": mc(
        "O sociólogo **Zygmunt Bauman** diz que a utopia nasce de duas condições: (1) a sensação de que **o mundo não está funcionando bem** e precisa ser revisto; (2) a **confiança no potencial humano** de perceber o que está errado e ter força para mudar.\n\nA pergunta: qual é a função da utopia nas transformações sociais?",
        "A utopia é uma imagem de **como o mundo poderia ser**. Ela nasce da crítica ao presente e serve para **mostrar que outro caminho é possível**, motivando as pessoas a agir. Resposta **B**.",
        {"A": "A utopia olha para o **futuro**, não para memórias afetivas.",
         "C": "Ela critica o presente; não legitima experiências passadas.",
         "D": "Perpetuar paradigmas é o contrário de transformar.",
         "E": "A utopia aponta direções, não traz soluções prontas e definitivas."},
        "Utopia = crítica do presente + imagem de um futuro melhor. Procure a alternativa que fala em **possibilidade** de mudança.",
        [rec("ass62", "correta", "Plataforma Assaad"), rec("utopia_livro", "dica"), rec("modernidade_liquida", "enunciado")],
        [cl(SOC, "Sociologia: conceitos e temas (complemento)", "Movimentos sociais", "Bauman: utopia e transformação social"),
         cl(FIL, FILC, "Filosofia política", "Função da utopia")],
        "**Objetivo:** compreender a função da utopia segundo Bauman.\n\n**O que facilita:** o texto descreve as duas condições com clareza.\n\n**O que dificulta:** E pode atrair quem associa utopia a \"solução ideal\".\n\n" + inepch("H22", "fácil", 559),
        "Peça que cada grupo escreva uma \"utopia da escola\": o que está errado hoje e como seria o ideal. Depois discutam quais propostas são possíveis e o que seria preciso para realizá-las.",
        "Bauman ficou conhecido pelo conceito de \"modernidade líquida\", sobre a instabilidade das relações e instituições hoje. Ele morreu em janeiro de 2017.",
        recp("utopia_livro", "modernidade_liquida"),
        (ASS.format(n=62), TM)),
    "63": mc(
        "A figura, da Confederação da Agricultura (CNA), com dados do Departamento de Agricultura dos EUA, mostra a posição do Brasil no mundo em 2019: **1º exportador** de açúcar, café, suco de laranja, soja, carne de frango e carne bovina; e entre os maiores produtores de vários desses itens (por exemplo, 76% do suco de laranja do mundo).\n\nA pergunta: que condição favoreceu esse cenário?",
        "Essa produção enorme, voltada para exportação, vem do **agronegócio**: grandes empresas e investidores aplicando dinheiro em máquinas, tecnologia, sementes, logística e processamento (frigoríficos, usinas). É a **ampliação da entrada do capital agroindustrial no campo**. Resposta **B**.",
        {"A": "O poder de compra da população brasileira não explica a liderança nas exportações.",
         "C": "O agronegócio moderno usa **mais** trabalho especializado (técnicos, agrônomos, operadores de máquinas).",
         "D": "Moeda **valorizada** deixa os produtos mais caros lá fora e atrapalha as exportações.",
         "E": "Lavouras de subsistência não geram exportações em grande escala."},
        "Números de liderança mundial em exportação de grãos e carnes → pense em **agronegócio** (capital, tecnologia, escala).",
        [rec("agro_br", "correta"), rec("soja_br", "dica"), rec("desc63", "analise", "Descomplica"), rec("ass63", "D", "Plataforma Assaad")],
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Agronegócio e liderança brasileira nas exportações"),
         cl(GEO, PROD, "Economia agro-exportadora brasileira", "Commodities agrícolas na pauta de exportação")],
        "**Objetivo:** relacionar dados de produção agropecuária à modernização capitalista do campo.\n\n**O que facilita:** o tamanho dos números aponta para grandes empresas.\n\n**O que dificulta:** D exige saber que moeda forte prejudica a exportação.\n\n" + inepch("H19", "mediana", 630),
        "Divida a turma em grupos para pesquisar a cadeia de um produto da figura (da fazenda ao porto). Depois discutam os efeitos sociais e ambientais do agronegócio (concentração de terra, desmatamento, emprego).",
        "O agronegócio responde por grande parte das exportações brasileiras, e a China é o principal comprador. O tema aparece com frequência em debates sobre desmatamento e acordos comerciais.",
        recp("agro_br", "soja_br"),
        (DESC.format(s=S[63]), ASS.format(n=63), TM)),
    "64": mc(
        "O texto, do historiador Thomas Skidmore, fala de 1954: Getúlio Vargas, presidente eleito, estava enfraquecido, e seu principal opositor era o jornalista **Carlos Lacerda**. Aliados de Vargas decidiram \"remover\" Lacerda e organizaram o **atentado da Rua Tonelero**.\n\nA pergunta: qual foi a consequência imediata dessa ação?",
        "O atentado deu errado: Lacerda foi ferido no pé, e um oficial da Aeronáutica que fazia sua segurança, o major Rubens Vaz, morreu. A investigação chegou à guarda pessoal de Vargas. A oposição, liderada pela **UDN** (partido de Lacerda), **intensificou os ataques**, exigindo a renúncia do presidente. Dias depois, em 24 de agosto de 1954, Vargas se suicidou. Resposta **A**.",
        {"B": "Os sindicatos não intervieram no conflito como consequência imediata do atentado.",
         "C": "A mobilização popular em defesa de Vargas veio **depois do suicídio**, não logo após o atentado.",
         "D": "O atentado não levou ao fim da censura; a imprensa de oposição já atacava o governo livremente.",
         "E": "Não houve apoio parlamentar a candidatos de oposição como consequência do atentado."},
        "\"Consequência **imediata**\" pede o que aconteceu **logo depois**. Cuidado com fatos que vieram mais tarde (como a comoção após o suicídio).",
        [rec("tonelero", "correta"), rec("lacerda", "enunciado"), rec("ass64", "analise", "Plataforma Assaad")],
        [cl(HIS, HISC, "República populista (1945-1964)", "Atentado da Rua Tonelero e crise do governo Vargas (1954)"),
         cl(HIS, HISC, "Era Vargas", "Oposição udenista e suicídio de Vargas")],
        "**Objetivo:** relacionar um episódio político à sua consequência imediata.\n\n**O que facilita:** quem conhece a crise de agosto de 1954 identifica a pressão udenista.\n\n**O que dificulta:** o texto não cita a UDN, e C atrai quem lembra da comoção popular após o suicídio. É uma das mais difíceis da prova pela escala do INEP.\n\n**Observação:** o sobrenome do autor aparece no banco como \"SKDIMORE\"; o historiador é Thomas **Skidmore**.\n\n" + inepch("H13", "dificílima", 736),
        "Monte uma linha do tempo de agosto de 1954 (5/8 atentado; investigação; pressão por renúncia; 24/8 suicídio; reação popular) e peça que os alunos marquem causa e consequência.",
        "A carta-testamento de Vargas (\"Saio da vida para entrar na História\") é um dos documentos mais conhecidos da política brasileira e costuma ser usada para discutir populismo e memória.",
        recp("tonelero", "lacerda"),
        (ASS.format(n=64), TM)),
    "65": mc(
        "O texto é de **Clarice Lispector**: \"O que eu gostaria de ser era uma **lutadora**. Quero dizer, uma pessoa que **luta pelo bem dos outros**.\" Ela conta que, criança, era chamada de \"a protetora dos animais\", defendia qualquer pessoa acusada e sentia com intensidade as **injustiças** sofridas pelos mais pobres.\n\nA pergunta: a reflexão se refere a que doutrina ética?",
        "Viver para o **bem dos outros** é a ideia central do **altruísmo**, palavra criada pelo filósofo Auguste Comte como o oposto de egoísmo. Resposta **C**.",
        {"A": "A eudaimonia (Aristóteles) é a busca da felicidade como realização plena do próprio ser; o foco do texto é o outro.",
         "B": "O hedonismo busca o prazer; Clarice fala de luta e sofrimento diante da injustiça.",
         "D": "O antiespecismo defende os direitos dos animais. O apelido \"protetora dos animais\" é uma brincadeira da família, e o texto fala de **pessoas**.",
         "E": "Pragmatismo avalia ideias pelos resultados práticos; não é o tema do texto."},
        "\"Lutar pelo bem dos outros\" = **altruísmo** (do latim *alter*, \"outro\").",
        [rec("altruismo", "correta"), rec("desc65", "analise", "Descomplica"), rec("tm_d1", "D", "Toda Matéria")],
        [cl(FIL, FILC, "Ética e moral", "Altruísmo em texto de Clarice Lispector"),
         cl(FIL, FILC, "Filosofia contemporânea", "Comte e o altruísmo")],
        "**Objetivo:** associar um relato pessoal a uma doutrina ética.\n\n**O que facilita:** a definição de \"lutadora\" está no próprio texto.\n\n**O que dificulta:** D atrai pelo apelido \"protetora dos animais\".\n\n" + inepch("H23", "facílima", 521),
        "Peça que os alunos escrevam um parágrafo \"O que eu queria ter sido\" e depois identifiquem que valores éticos aparecem nos textos da turma.",
        "Trabalho voluntário e ações solidárias cresceram em momentos de crise, como na pandemia e nas enchentes do Rio Grande do Sul em 2024.",
        recp("altruismo"),
        (DESC.format(s=S[65]), TM)),
    "66": mc(
        "O trecho é do filósofo **Herbert Marcuse** (Escola de Frankfurt). Ele diz que independência de pensamento, autonomia e direito à oposição estão **perdendo sua função crítica** numa sociedade que parece cada vez mais capaz de **atender às necessidades** das pessoas. Com o padrão de vida subindo, **não concordar com o sistema parece inútil**, sobretudo quando traz desvantagens.\n\nA pergunta: que característica da sociedade industrial o texto apresenta?",
        "Para Marcuse, a sociedade de consumo satisfaz tanto as pessoas que elas **deixam de imaginar alternativas**: o pensamento crítico (a \"segunda dimensão\", a capacidade de pensar diferente do que existe) desaparece. Sobra uma **realidade de uma dimensão só**. É o conceito de **realidade unidimensional**, do livro *O homem unidimensional*. Resposta **D**.",
        {"A": "\"Gestão integrada\" não é um conceito de Marcuse e não resume a perda da crítica.",
         "B": "O problema não é relativismo moral, e sim a **conformidade** com o sistema.",
         "C": "É o contrário: o texto diz que a oposição está **perdendo** força.",
         "E": "A tecnologia está por trás da abundância, mas o que o texto descreve é o efeito sobre o pensamento crítico."},
        "Se o texto fala de pensamento crítico desaparecendo porque o sistema \"satisfaz\" todos, pense em Marcuse e no **homem unidimensional**.",
        [rec("ideologia_si", "correta"), rec("frankfurt", "dica"), rec("desc66", "analise", "Descomplica"), rec("at66", "C", "Aprova Total")],
        [cl(FIL, FILC, "Filosofia contemporânea", "Marcuse: realidade unidimensional e fim do pensamento crítico"),
         cl(SOC, "Sociologia: conceitos e temas (complemento)", "Indústria cultural e meios de comunicação", "Sociedade de consumo e conformismo")],
        "**Objetivo:** reconhecer um conceito central da Escola de Frankfurt.\n\n**O que facilita:** para quem conhece Marcuse, o termo \"unidimensional\" é a marca do autor.\n\n**O que dificulta:** quem não conhece o conceito fica entre alternativas abstratas. Pela escala do INEP, é uma das questões mais difíceis do ENEM 2025 (nível \"impossível\").\n\n" + inepch("H24", "impossível", 807),
        "Peça que os alunos listem produtos e serviços que \"resolvem\" todas as suas necessidades (streaming, entrega por aplicativo). Depois pergunte: isso nos deixa mais ou menos dispostos a questionar como as coisas funcionam?",
        "Algoritmos de redes sociais que mostram só o que agrada ao usuário são usados hoje para discutir ideias parecidas com as de Marcuse, como as \"bolhas\" de informação.",
        recp("ideologia_si", "frankfurt"),
        (DESC.format(s=S[66]), "https://aprovatotal.com.br/?p=60757")),
    "67": mc(
        "O texto conta que a **fazenda Cabaceiras**, no sul do Pará, foi a **primeira desapropriada** no Brasil por desrespeitar a **função social** da terra prevista na Constituição de 1988, por causa de **trabalho em condições análogas à escravidão**. E também por **graves infrações ambientais**.\n\nA pergunta: o texto vê a promoção da justiça como mecanismo de quê?",
        "A Constituição diz que a terra deve cumprir uma **função social** (produzir respeitando o trabalhador e o ambiente). Quando não cumpre, pode ser desapropriada, por exemplo, para a reforma agrária. Ao punir o dono e redistribuir a terra, a justiça atua para **corrigir desigualdades econômicas**. Resposta **D**.",
        {"A": "A decisão **muda** a ordem agrária, em vez de mantê-la.",
         "B": "A desapropriação **limita** a propriedade privada que não cumpre sua função social.",
         "C": "Punir um grande proprietário vai contra a hegemonia das classes dominantes.",
         "E": "Um caso isolado não homogeneíza a distribuição de terras do país."},
        "\"Função social da propriedade\" → a terra não é um direito absoluto; deve servir à sociedade. A justiça que aplica isso **corrige desigualdades**.",
        [rec("escravidao_moderna", "enunciado"), rec("desapropriacao", "correta"), rec("desc67", "analise", "Descomplica"), rec("ass67", "B", "Plataforma Assaad")],
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Desapropriação por trabalho escravo e função social da terra"),
         cl(GEO, ORG, "A luta pela conquista de direitos pelos cidadãos", "Justiça social e reforma agrária")],
        "**Objetivo:** interpretar uma decisão judicial como mecanismo de justiça social.\n\n**O que facilita:** o texto fala explicitamente em \"função social\".\n\n**O que dificulta:** as alternativas são abstratas e o aluno precisa ligar o caso à ideia de desigualdade. Pela escala do INEP, foi uma das questões mais difíceis do ENEM 2025 (nível \"impossível\").\n\n" + inepch("H10", "impossível", 802),
        "Leia com a turma o artigo 186 da Constituição (requisitos da função social do imóvel rural) e peça que avaliem o caso da fazenda Cabaceiras com base nele.",
        "Operações de fiscalização continuam resgatando trabalhadores em condições análogas à escravidão no Brasil todos os anos, inclusive em fazendas e vinícolas. A Emenda Constitucional 81, de 2014, prevê a expropriação de propriedades onde isso ocorrer.",
        recp("escravidao_moderna", "desapropriacao"),
        (DESC.format(s=S[67]), ASS.format(n=67))),
    "68": mc(
        "A fotografia mostra uma vista aérea de **Salvador** (Bahia): a orla e uma grande quantidade de **prédios altos**, um ao lado do outro.\n\nA pergunta: que característica socioespacial a foto permite identificar?",
        "A paisagem é dominada por edifícios de muitos andares. Isso é **verticalização urbana**: as cidades crescem para cima, sobretudo em áreas valorizadas (como a orla), onde o terreno é caro. Resposta **E**.",
        {"A": "Muitos prédios em área nobre indicam **especulação imobiliária ativa**, não estagnada.",
         "B": "A arquitetura colonial de Salvador (como o Pelourinho) não é o que aparece na foto.",
         "C": "Prédios na orla não são, em geral, moradias populares.",
         "D": "A foto não mostra atividades comerciais predominando."},
        "Em fotos de cidade, descreva primeiro o que **domina a paisagem** (aqui, prédios altos). Depois associe ao conceito.",
        [rec("desc68", "correta", "Descomplica"), rec("tm_d1", "B", "Toda Matéria")],
        [cl(GEO, ORG, "Vida urbana", "Verticalização e valorização imobiliária em Salvador"),
         cl(GEO, "Geografia: conceitos e população (complemento)", "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Leitura de paisagem urbana")],
        "**Objetivo:** ler uma paisagem urbana e identificar um processo socioespacial.\n\n**O que facilita:** os prédios dominam a imagem.\n\n**O que dificulta:** B atrai quem associa Salvador ao centro histórico.\n\n" + inepch("H6", "fácil", 570),
        "Peça que os alunos fotografem (ou busquem no Google Earth) uma área verticalizada e uma área de casas da sua cidade, e comparem: quem mora em cada uma? Quanto custa o metro quadrado?",
        "Debates sobre os prédios altos na orla, que fazem sombra na praia, aparecem em várias capitais brasileiras e envolvem planos diretores e a especulação imobiliária.",
        recp("desc68"),
        (DESC.format(s=S[68]), "https://aprovatotal.com.br/?p=60758")),
    "69": mc(
        "O texto, do historiador André Vauchez, fala da espiritualidade cristã medieval. A pregação de religiosos fez nascer entre os fiéis o desejo de alcançar a **salvação** sem precisar virar padre ou monge. E, \"pela primeira vez, a Igreja entreabria as portas da graça\" a todos os fiéis, com uma única condição: **partir para o Oriente** e lutar contra os \"inimigos de Cristo\".\n\nA pergunta: no imaginário dos fiéis, como se alcançava a salvação?",
        "O texto descreve as **Cruzadas**: ao convocá-las (a partir de 1095), o papa prometeu o perdão dos pecados a quem fosse lutar no Oriente. A salvação passava a depender de uma **ação que o fiel escolhia fazer**: partir para a guerra santa. Resposta **C**.",
        {"A": "O texto fala de pregação oral e de uma ação, não de palavras escritas.",
         "B": "Práticas litúrgicas (missas, ritos) eram o caminho tradicional; o texto destaca algo novo.",
         "D": "Não se fala em espera por um messias.",
         "E": "A condição é individual (partir para o Oriente), não uma celebração coletiva."},
        "Ache a **condição** que o texto coloca para a salvação (\"sua partida para o Oriente\"). Partir é uma **ação voluntária**.",
        [rec("cruzadas", "correta"), rec("clermont", "dica"), rec("desc69", "analise", "Descomplica"), rec("ass69", "B", "Plataforma Assaad")],
        [cl(HIS, HISC, "Idade Média", "Cruzadas e a promessa de salvação aos fiéis"),
         cl(HIS, "Diversidade cultural, conflitos e vida em sociedade", "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Religiosidade popular medieval")],
        "**Objetivo:** interpretar a relação entre religiosidade e as Cruzadas.\n\n**O que facilita:** \"partida para o Oriente\" identifica as Cruzadas.\n\n**O que dificulta:** o texto não usa a palavra \"Cruzadas\", e B parece natural para quem pensa em religião medieval.\n\n" + inepch("H1", "difícil", 655),
        "Leia com a turma versões do discurso de Urbano II em Clermont e discuta as motivações dos cruzados: fé, terra, riqueza, aventura.",
        "O termo \"cruzada\" ainda é usado em discursos políticos, muitas vezes de forma problemática. Vale discutir com os alunos o peso histórico da palavra.",
        recp("cruzadas", "clermont"),
        (DESC.format(s=S[69]), ASS.format(n=69))),
    "70": mc(
        "A notícia, do g1, conta que, na Flórida (EUA), parte de um hotel foi **engolida por uma cratera** de 30 metros de diâmetro e 5 de profundidade. O texto explica que esses afundamentos são comuns lá por causa das **formações de calcário e argila no subsolo**, e que chuvas fortes ou drenagem do solo para construções podem ajudar a abrir os buracos.\n\nA pergunta: de onde vem esse desmoronamento?",
        "O **calcário** é uma rocha que se **dissolve** na água levemente ácida (a água da chuva com gás carbônico). Ao longo do tempo, a água abre cavidades no subsolo; quando o teto cede, o chão afunda e forma uma cratera, chamada **dolina**. Esse processo de alteração da rocha por reações químicas é o **intemperismo químico**. Resposta **B**.",
        {"A": "Cristalização forma rochas mais firmes; não abre buracos.",
         "C": "Mata ciliar recomposta **protege** o solo.",
         "D": "Sedimentos orgânicos acumulados não explicam a cratera; o texto cita calcário e argila.",
         "E": "Impermeabilizar o solo muda o escoamento da água, mas a causa principal citada é a rocha calcária do subsolo."},
        "Viu **calcário** + **água** + buraco? Pense em **dissolução química** (relevo cárstico, dolinas, cavernas).",
        [rec("dolina", "correta"), rec("intemperismo", "dica"), rec("calcario", "A"), rec("desc70", "analise", "Descomplica")],
        [cl(GEO, DOM, "Estrutura interna da terra", "Intemperismo químico do calcário e formação de dolinas"),
         cl(GEO, DOM, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Riscos de ocupação em terrenos cársticos")],
        "**Objetivo:** explicar um fenômeno geomorfológico (dolina) pelo intemperismo químico.\n\n**O que facilita:** o texto cita calcário e chuva.\n\n**O que dificulta:** E é atraente, porque a ocupação urbana também aparece no texto; mas ela é fator secundário.\n\n" + inepch("H27", "difícil", 698),
        "Faça o experimento: um pedaço de giz (ou casca de ovo) em vinagre. As bolhas e o desgaste mostram a dissolução do carbonato de cálcio, o mesmo processo das dolinas.",
        "No Brasil, afundamentos parecidos já ocorreram em áreas de calcário, e em Maceió o afundamento de bairros foi causado pela mineração de sal-gema, um caso diferente, mas também ligado ao subsolo.",
        recp("dolina", "intemperismo", "calcario"),
        (DESC.format(s=S[70]), ASS.format(n=70))),
}

salvar(PROVA, F)
