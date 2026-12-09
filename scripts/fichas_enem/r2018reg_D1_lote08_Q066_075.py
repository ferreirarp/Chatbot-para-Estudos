#!/usr/bin/env python3
"""ENEM 2018, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 66 a 75."""
from base import cl, mc, salvar
from r2018reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar

registrar()
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
HPER = "História: períodos e historiografia (complemento)"
SCON = "Sociologia: conceitos e temas (complemento)"
GCON = "Geografia: conceitos e população (complemento)"

F = {
    "66": mc(
        "Trecho de Nilo Odalia (*História da cidadania*): o século XVIII é diferenciado: \"**Razão e experimentação** se aliavam\" no caminho para o conhecimento científico; \"o fato, a análise e a indução passavam a ser parceiros fundamentais da razão\", e o homem começa a tomar consciência de sua situação na história.\n\nA pergunta: no ambiente cultural do Antigo Regime, que característica tinha essa discussão filosófica (o Iluminismo)?",
        "No Antigo Regime, a Igreja tinha grande poder sobre o que se podia pensar e ensinar. Os iluministas defendiam que o conhecimento viesse da razão e da experiência, não da autoridade religiosa, e lutavam pela liberdade de pensamento e pela tolerância. Daí a **contraposição entre clericalismo e liberdade de pensamento**. Resposta **E**.",
        {"A": "O Iluminismo queria romper com saberes antigos aceitos por autoridade, não aproximar-se deles.",
         "B": "Revelação e metafísica platônica são o oposto da razão experimental descrita.",
         "C": "A escolástica medieval era justamente o modelo que os iluministas criticavam.",
         "D": "O conflito não era entre teologia e fundamentalismo; era entre a autoridade da Igreja e a autonomia da razão."},
        "Quem controlava o saber antes do século XVIII? Contra quem a \"razão e experimentação\" se levantava?",
        recs(66, "A"),
        [cl(HIS, ORG, "Revoluções sociais e políticas na Europa Moderna", "Iluminismo: razão contra a autoridade da Igreja"),
         cl(HIS, HPER, "Idade Moderna", "Antigo Regime e Ilustração")],
        "**Objetivo:** caracterizar o Iluminismo no contexto do Antigo Regime.\n\n**O que facilita:** o texto descreve o método científico.\n\n**O que dificulta:** o texto não cita a Igreja nem a liberdade de pensamento; a resposta depende de conhecimento prévio. Foi uma das questões mais difíceis da prova, segundo os dados do INEP."
        + inep(66),
        "Leia com a turma trechos do verbete \"Razão\" da *Enciclopédia* ou o *Tratado sobre a tolerância*, de Voltaire, e identifique as críticas à autoridade religiosa.",
        "O debate sobre a relação entre religião, ciência e Estado laico continua atual, por exemplo nas discussões sobre o ensino religioso nas escolas públicas.",
        recsp(66),
        fontes(66)),
    "67": mc(
        "Gráfico: barras de precipitação (chuva, em mm) nas três primeiras horas e duas curvas de vazão (água que corre nos rios e canais) ao longo do tempo. Em **áreas urbanizadas** (linha contínua), a vazão sobe rápido, chega a cerca de 92 por volta de 3 horas e acaba perto de 12 horas. Em **áreas não urbanizadas** (tracejada), sobe devagar, atinge pico de cerca de 70 perto de 6 horas e vai até 15 horas.\n\nA pergunta: o que o processo de urbanização promove, segundo o gráfico?",
        "Na cidade, asfalto, calçadas e telhados impermeabilizam o solo: a água não infiltra e escorre toda de uma vez para os rios. Por isso o pico é mais alto e mais rápido. A urbanização promove a **ampliação do escoamento superficial**. Resposta **E**.",
        {"A": "O pico da vazão é maior nas áreas urbanizadas; o volume dos rios não diminui no momento da chuva.",
         "B": "Com o solo impermeabilizado, a água infiltra menos; o lençol freático tende a receber menos água.",
         "C": "A chuva é a mesma para as duas curvas; o gráfico não compara índices de chuva.",
         "D": "O gráfico não mostra reservatórios."},
        "Compare as duas curvas: qual sobe mais rápido e mais alto? Para onde vai a água que não consegue entrar no solo?",
        recs(67, "D"),
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Impermeabilização do solo urbano e enchentes"),
         cl(GEO, ORG, "Vida urbana", "Hidrograma urbano x rural")],
        "**Objetivo:** ler um hidrograma e relacioná-lo à urbanização.\n\n**O que facilita:** as duas curvas são bem diferentes.\n\n**O que dificulta:** é preciso saber o que é vazão e escoamento superficial."
        + inep(67),
        "Faça um experimento: jogue a mesma quantidade de água num pote com terra e num prato liso e compare a velocidade com que ela escorre.",
        "As enchentes no Rio Grande do Sul em 2024 e os alagamentos frequentes em capitais mostram a importância de áreas permeáveis, parques e piscinões.",
        recsp(67),
        fontes(67)),
    "68": mc(
        "Trecho de Tzvetan Todorov (*A conquista da América*): o encontro entre o Velho e o Novo Mundo foi uma guerra, e resta um mistério: por que a vitória rápida, se os americanos eram muito mais numerosos e lutavam em seu próprio solo? Como Cortez, com centenas de homens, tomou o reino de Montezuma, que tinha centenas de milhares de guerreiros?\n\nA pergunta: no contexto da conquista, que estratégia ajudou a superar essa diferença numérica?",
        "Os astecas dominavam outros povos do México, que pagavam tributos e forneciam vítimas para sacrifícios. Cortez se aliou a esses povos, como os tlaxcaltecas, que forneceram milhares de guerreiros contra os astecas. A estratégia foi **explorar as rivalidades existentes entre os povos nativos**. Resposta **C**.",
        {"A": "As missões vieram depois, para consolidar o domínio, não para vencer a guerra.",
         "B": "A conquista do México não se apoiou em mercenários africanos.",
         "D": "As epidemias (como a varíola) ajudaram, mas não foram uma estratégia deliberada de introduzir doenças.",
         "E": "Os espanhóis não compraram terras; conquistaram pela força."},
        "Se os espanhóis eram poucos, de onde vieram os soldados que faltavam? Quem tinha motivos para lutar contra os astecas?",
        recs(68, "E"),
        [cl(HIS, DIV, "A Conquista da América", "Alianças de Cortez com povos inimigos dos astecas"),
         cl(HIS, HPER, "América pré-colombiana", "Império asteca e povos dominados")],
        "**Objetivo:** explicar a conquista espanhola do México.\n\n**O que facilita:** o texto apresenta claramente o \"mistério\" numérico.\n\n**O que dificulta:** D (doenças) é um fator real, o que confunde; mas a pergunta pede estratégia, e não houve disseminação proposital."
        + inep(68),
        "Peça que a turma pesquise quem foi Malinche (Malintzin) e qual o papel dela como intérprete e intermediária de Cortez.",
        "Em 2021, os 500 anos da queda de Tenochtitlán reacenderam no México o debate sobre a conquista; em 2019 o governo mexicano já havia pedido à Espanha que se desculpasse por ela.",
        recsp(68),
        fontes(68)),
    "69": mc(
        "Carta do cartunista Henfil ao presidente Ernesto Geisel (janeiro de 1979): \"Considerando as instruções dadas por V. S. de que sejam negados os passaportes\" a Francisco Julião, Miguel Arraes, Leonel Brizola, Luís Carlos Prestes, Paulo Freire e outros exilados; considerando que se identifica com a cultura, a história e o sangue deles, \"venho por meio desta **devolver o passaporte** que, negado a eles, me foi concedido\".\n\nA pergunta: no contexto, que crítica a manifestação de Henfil expressava?",
        "Geisel (1974-1979) conduzia a distensão política \"lenta, gradual e segura\": a ditadura se abria aos poucos, mas ainda negava passaportes a opositores exilados. Ao devolver o próprio passaporte, Henfil denuncia que a abertura era seletiva. Ele critica o **limite do processo de distensão política**. Resposta **B**.",
        {"A": "A censura existia, mas a carta trata de passaportes negados, não de obras censuradas.",
         "C": "Não há menção a países estrangeiros interferindo.",
         "D": "A carta não fala de partidos políticos.",
         "E": "A carta não trata de eleições para assembleias."},
        "Em 1979 a ditadura dizia estar se abrindo. Se fosse uma abertura completa, os exilados teriam passaporte?",
        recs(69, "A"),
        [cl(HIS, HPER, "Ditadura militar (1964-1985)", "Distensão de Geisel e o exílio de opositores"),
         cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Henfil e a campanha pela anistia")],
        "**Objetivo:** interpretar uma fonte histórica no contexto da abertura política.\n\n**O que facilita:** a data e o nome de Geisel.\n\n**O que dificulta:** é preciso saber que o governo Geisel foi o da distensão. Foi uma questão difícil, segundo os dados do INEP."
        + inep(69),
        "Ouça com a turma \"O bêbado e a equilibrista\", que cita \"a volta do irmão do Henfil\" (Betinho), e relacione com a Lei da Anistia, aprovada em agosto de 1979.",
        "A anistia de 1979 e a discussão sobre a punição de crimes da ditadura voltam ao debate com filmes como *Ainda estou aqui* (2024), vencedor do Oscar de filme internacional.",
        recsp(69),
        fontes(69)),
    "70": mc(
        "Trecho de Guy Debord (*A sociedade do espetáculo*): a primeira fase da dominação da economia sobre a vida social trouxe a degradação \"do **ser** para o **ter**\"; a fase atual leva a um \"deslizamento generalizado do ter para o **parecer**\", do qual todo ter deve tirar seu prestígio imediato. Toda realidade individual tornou-se social, moldada pela força social.\n\nA pergunta: qual é uma manifestação contemporânea desse fenômeno?",
        "\"Parecer\" é mostrar, aparecer: o que vale não é o que você é nem o que você tem, mas o que você exibe e como é visto. Hoje isso aparece na **exposição nos meios de comunicação**, como nas redes sociais, onde se mostram viagens, compras e momentos para obter prestígio. Resposta **B**.",
        {"A": "Acumular conhecimento é da ordem do \"ser\", não do \"parecer\".",
         "C": "Vivência espiritual é algo interior, oposto à exibição.",
         "D": "Para Debord, o espetáculo substitui as relações diretas por imagens; não as fortalece.",
         "E": "Reconhecimento artístico não é o mesmo que espetáculo; para Debord, o espetáculo é alienação, não arte."},
        "Ser → ter → parecer. Onde hoje as pessoas mais \"parecem\" (mostram uma imagem de si)?",
        recs(70, "E"),
        [cl(SOC, SCON, "Indústria cultural e meios de comunicação", "Sociedade do espetáculo (Debord) e redes sociais"),
         cl(FIL, "Filosofia: períodos e temas (complemento)", "Filosofia contemporânea", "Ser, ter e parecer")],
        "**Objetivo:** aplicar um conceito sociológico a um fenômeno atual.\n\n**O que facilita:** a sequência ser-ter-parecer.\n\n**O que dificulta:** o texto é abstrato; é preciso traduzir \"parecer\" para a experiência atual."
        + inep(70),
        "Peça que a turma analise perfis de influenciadores (sem expor colegas) e discuta: o que é mostrado é ser, ter ou parecer?",
        "Estudos sobre redes sociais e saúde mental de adolescentes apontam a comparação constante com imagens editadas como fator de ansiedade.",
        recsp(70),
        fontes(70)),
    "71": mc(
        "Trecho de Mário Maestri sobre a revolta dos marinheiros de 1910 (**Revolta da Chibata**): os líderes foram presos e assassinados e a \"marujada\" rebelde foi expulsa da esquadra, \"porém, eles foram vitoriosos\": a **chibata** e outros castigos físicos infamantes nunca mais foram usados oficialmente, e as condições dos marinheiros melhoraram.\n\nA pergunta: a eclosão desse conflito resultou da tensão acumulada na Marinha por quê?",
        "Em 1910, 22 anos depois da Abolição, oficiais brancos ainda puniam marinheiros, em sua maioria negros e pobres, com chibatadas, como se fazia com escravizados. A revolta, liderada por João Cândido, foi contra a **manutenção da mentalidade escravocrata da oficialidade após a queda do regime imperial**. Resposta **E**.",
        {"A": "Não havia guerra externa naquele momento.",
         "B": "Os revoltosos eram marinheiros de baixa patente, não militares positivistas.",
         "C": "A revolta não teve relação com rebaixamento de comandantes nem com Canudos ou o Contestado.",
         "D": "Os revoltosos eram marinheiros, não camponeses."},
        "A chibata era o castigo de quem, antes de 1888? Quem a aplicava em 1910, e em quem?",
        recs(71, "A"),
        [cl(HIS, HPER, "Brasil República (1889-1930)", "Revolta da Chibata (1910)"),
         cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Herança escravocrata na Primeira República")],
        "**Objetivo:** relacionar a Revolta da Chibata à herança da escravidão.\n\n**O que facilita:** a palavra \"chibata\".\n\n**O que dificulta:** as outras alternativas citam processos reais da Primeira República (política dos governadores, movimentos messiânicos)."
        + inep(71),
        "Ouça \"O mestre-sala dos mares\" (João Bosco e Aldir Blanc), feita em homenagem a João Cândido, e discuta as mudanças que a censura impôs à letra.",
        "João Cândido, o \"Almirante Negro\", ganhou estátua no Rio de Janeiro e segue como símbolo da luta contra o racismo; a revolta é lembrada no Dia da Consciência Negra.",
        recsp(71),
        fontes(71)),
    "72": mc(
        "Reportagem do *El País*: pesquisa de Carolina Levis (Inpa), publicada na revista *Science*, mostra que as **espécies vegetais domesticadas por civilizações pré-colombianas são as mais dominantes** da Amazônia. A domesticação começou há mais de 8.000 anos: os indígenas selecionavam plantas úteis e as propagavam em pátios e jardins.\n\nA pergunta: o texto traz um novo olhar sobre a Amazônia por romper com que ideia?",
        "Era comum pensar a Amazônia como floresta \"virgem\", intocada. A pesquisa mostra que os indígenas moldaram a floresta durante milênios, espalhando castanheiras, açaís e outras plantas úteis. O texto rompe com a ideia de **ausência de ação antrópica** (ação humana). Resposta **B**.",
        {"A": "O texto valoriza, não contesta, os saberes indígenas.",
         "C": "A floresta não é descrita como pobre em recursos.",
         "D": "O texto mostra que houve manejo; não rompe com a ideia de manejo.",
         "E": "O texto fala de cultivo de plantas em pátios e jardins, não de agropecuária predominante."},
        "\"Antrópico\" vem do grego *anthropos*, ser humano. Qual era a ideia antiga sobre a presença humana na floresta?",
        recs(72, "A"),
        [cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Domesticação de plantas por povos indígenas na Amazônia"),
         cl(GEO, NAT, "Os grandes domínios da vegetação no Brasil e no mundo", "Floresta Amazônica como paisagem manejada")],
        "**Objetivo:** perceber a crítica ao mito da natureza intocada.\n\n**O que facilita:** o título original fala em indígenas alterando o ecossistema.\n\n**O que dificulta:** a palavra \"antrópica\"."
        + inep(72),
        "Peça que a turma liste alimentos amazônicos domesticados por indígenas (mandioca, açaí, cacau, castanha) e descubra onde são consumidos hoje.",
        "A COP30, realizada em Belém em 2025, destacou o papel dos povos indígenas na conservação da Amazônia.",
        recsp(72),
        fontes(72)),
    "73": mc(
        "Texto I, Sun Tzu (*A arte da guerra*): quando um exército atravessa montanhas, florestas, precipícios, desfiladeiros ou pântanos, está em \"terreno difícil\"; onde a passagem é apertada e a saída tortuosa, uma pequena força inimiga pode atacar outra maior. Texto II: a busca por Osama Bin Laden no Afeganistão, país de relevo montanhoso e cheio de cavernas, \"onde fica fácil, **para quem está acostumado com esse relevo**, esconder-se\".\n\nA pergunta: as situações atestam a importância da relação entre a topografia e o quê?",
        "Nos dois textos, vence quem conhece bem o terreno: uma força pequena pode emboscar uma maior, e quem conhece as cavernas se esconde de um exército poderoso. A relação é entre topografia e o **domínio cognitivo (conhecimento) da configuração espacial**. Resposta **E**.",
        {"A": "Os textos não tratam de construir estradas.",
         "B": "Preservação ambiental não é o tema.",
         "C": "O texto II mostra que armas sofisticadas não bastaram contra quem conhecia o relevo.",
         "D": "Não se fala de intimidação da população."},
        "Releia: \"para quem está acostumado com esse relevo\". O que dá vantagem é ter armas ou conhecer o terreno?",
        recs(73, "A"),
        [cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Relevo e estratégia militar (Afeganistão)"),
         cl(GEO, GCON, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Conhecimento do espaço como poder")],
        "**Objetivo:** reconhecer o conhecimento do espaço como fator estratégico.\n\n**O que facilita:** a expressão \"para quem está acostumado com esse relevo\".\n\n**O que dificulta:** o vocabulário de E (\"domínio cognitivo\")."
        + inep(73),
        "Mostre um mapa topográfico do Afeganistão e discuta por que o país foi chamado de \"cemitério de impérios\" (britânicos, soviéticos, americanos).",
        "Os EUA saíram do Afeganistão em 2021, após 20 anos de guerra; o Talibã voltou ao poder.",
        recsp(73),
        fontes(73)),
    "74": mc(
        "Imagem de uma cartilha escolar do **Estado Novo** (1937-1945): Getúlio Vargas, sorridente, acaricia o rosto de uma menina, ao lado de um menino com uma bandeira. O texto diz: \"Crianças! Aprendendo, no lar e nas escolas, o culto da Pátria, trazeis para a vida prática todas as probabilidades de êxito. Só o amor constrói e, amando o Brasil, forçosamente o conduzireis aos mais altos destinos entre as Nações\".\n\nA pergunta: com que intuito essa imagem foi impressa em cartilha escolar?",
        "O Estado Novo era uma ditadura que usava a propaganda (feita pelo DIP) para construir a imagem de Vargas como líder bondoso, \"pai dos pobres\", próximo do povo e das crianças. A cartilha queria **conquistar a aprovação política por meio do apelo carismático**. Resposta **D**.",
        {"A": "A imagem mostra afeto, não sabedoria; e a ideia de sabedoria \"inata\" não aparece.",
         "B": "O texto fala de amor à Pátria, não de obediência aos pais.",
         "C": "O texto exalta o patriotismo, não a solidariedade.",
         "E": "Não há exercícios intelectuais; é propaganda."},
        "Repare em como Vargas aparece: sorrindo, tocando o rosto de uma criança. Que imagem do líder a cartilha quer passar?",
        recs(74, "A"),
        [cl(HIS, HPER, "Era Vargas", "Propaganda do Estado Novo nas escolas"),
         cl(HIS, ORG, "Os sistemas totalitários na Europa do século XX", "Culto ao líder e propaganda política")],
        "**Objetivo:** interpretar uma fonte iconográfica de propaganda política.\n\n**O que facilita:** a imagem é clara.\n\n**O que dificulta:** quase nada; foi uma questão fácil."
        + inep(74),
        "Compare a cartilha com cartazes de propaganda de outros regimes da época (Itália, Alemanha) e com peças atuais de marketing político.",
        "O debate sobre propaganda política e doutrinação nas escolas continua presente; o culto à personalidade de líderes aparece em regimes autoritários atuais.",
        recsp(74),
        fontes(74)),
    "75": mc(
        "Trecho de Pierre George (1968): os países industriais adotaram outra concepção das relações familiares e da fecundidade; a preocupação em transmitir integralmente as vantagens econômicas e sociais conquistadas resulta numa **ação voluntária de limitação do número de nascimentos**.\n\nA pergunta: em meados do século XX, para qual processo europeu esse fenômeno contribuiu?",
        "A transição demográfica tem fases: primeiro natalidade e mortalidade altas; depois a mortalidade cai e a população explode; por fim a natalidade também cai e o crescimento se estabiliza. A limitação voluntária de nascimentos na Europa marca a última fase: a **conclusão da transição demográfica**. Resposta **B**.",
        {"A": "Com menos nascimentos, a pirâmide se estreita na base e envelhece; não fica estável.",
         "C": "A Europa precisou de imigrantes justamente porque nasciam menos pessoas.",
         "D": "Com menos nascimentos, o crescimento vegetativo cai, não sobe.",
         "E": "Menos filhos não cria superpovoamento."},
        "Menos nascimentos + mortalidade já baixa = em que fase da transição demográfica o país está?",
        recs(75, "A"),
        [cl(GEO, GCON, "População e demografia", "Transição demográfica nos países industrializados"),
         cl(GEO, "Características e transformações das estruturas produtivas", "Revolução Industrial", "Industrialização e queda da natalidade")],
        "**Objetivo:** relacionar a queda da natalidade à fase final da transição demográfica.\n\n**O que facilita:** o texto fala explicitamente em limitar nascimentos.\n\n**O que dificulta:** é preciso conhecer o modelo da transição demográfica; A e D confundem. Foi uma questão difícil, segundo os dados do INEP."
        + inep(75),
        "Mostre pirâmides etárias do Brasil de 1980, 2020 e a projeção para 2060 e peça que a turma identifique em que fase da transição o país está.",
        "O Censo 2022 mostrou que a população brasileira cresce cada vez menos e envelhece; a taxa de fecundidade está abaixo do nível de reposição.",
        recsp(75),
        fontes(75)),
}

salvar(PROVA, F)
