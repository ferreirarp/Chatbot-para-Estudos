#!/usr/bin/env python3
"""ENEM 2021, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 71 a 80 (Ciências Humanas)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_regular_D1_CD1"
FIL, GEO, HIS, SOC = "Filosofia", "Geografia", "História", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
GEOC = "Geografia: conceitos e população (complemento)"
IND = "História dos povos indígenas e a formação sócio-cultural brasileira"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2021/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/enem2021_1dia.aspx"
PROVA_PDF = "https://download.inep.gov.br/enem/provas_e_gabaritos/2021_PV_impresso_D1_CD1.pdf"

novo("obj", "Resolução comentada do 1º dia do ENEM 2021 (Curso Objetivo)", OBJ, "comentario")
SLUG = {
    71: "transformacoes-na-superficie-terrestre-conforme-descritas-no-texto-compoem-o-seguinte-processo",
    72: "qual-media-promove-participacao-social-descrita-no-texto",
    73: "o-evento-analisado-no-texto-teve-como-repercussao-imediata-na-politica-nacional",
    74: "ordem-emanada-da-coroa-portuguesa-para-sua-colonia-americana-em-1718-apresentava-um-tratamento-d",
    75: "conforme-o-texto-o-que-caracteriza-construcao-da-pratica-medicinal-descrita-e",
    76: "o-comportamento-desse-religioso-demonstra-uma-preocupacao-com-caracteristicas-assumidas-pela-igre",
    77: "os-pontos-de-vista-dos-historiadores-referidos-no-texto-sao-divergentes-em-relacao-ao",
    78: "concepcao-de-revolucao-inglesa-apresentada-no-texto-ii-diferencia-se-da-texto-ao-destacar-e",
    79: "que-tipo-de-acao-tomada-por-empresas-reflete-forma-de-territorializacao-da-producao-industrial-apr",
    80: "de-acordo-com-perspectiva-apresentada-central-no-pensamento-social-brasileiro-dos-anos-1950-e-196",
}
for k, s in SLUG.items():
    novo(f"desc{k}", f"Resolução da questão {k} (Descomplica)", DESC.format(s=s), "comentario")
ASS76 = "https://plataformaassaad.com.br/?p=10799"
ASS79 = "https://plataformaassaad.com.br/?p=10807"
AG76 = "https://projetoagathaedu.com.br/resolucao-questoes-enem/historia/media/02-enem-2021-desde-o-seculo-xii-que-a-cristandade-ocidental-era-agitada-pelo-desafio-lancado-pela.php"
novo("ass76", "Questão 76: resolução comentada (Plataforma Assaad)", ASS76, "comentario")
novo("ass79", "Questão 79: resolução comentada (Plataforma Assaad)", ASS79, "comentario")
novo("ag76", "Questão 76: resolução comentada (Projeto Agatha Edu)", AG76, "comentario")
novo("ciclo_rochas", "Ciclo das rochas", "https://pt.wikipedia.org/wiki/Ciclo_das_rochas", "wikipedia")
novo("deposito_sed", "Depósito sedimentar", "https://pt.wikipedia.org/wiki/Dep%C3%B3sito_sedimentar", "wikipedia")
novo("estatuto_cidade", "Estatuto da Cidade (Lei nº 10.257/2001)", "https://pt.wikipedia.org/wiki/Estatuto_da_Cidade", "wikipedia")
novo("plano_diretor", "Plano Diretor Municipal", "https://pt.wikipedia.org/wiki/Plano_Diretor_Municipal", "wikipedia")
novo("morte_vargas", "Morte de Getúlio Vargas (1954)", "https://pt.wikipedia.org/wiki/Morte_de_Get%C3%BAlio_Vargas", "wikipedia")
novo("carta_testamento", "Carta-testamento de Getúlio Vargas", "https://pt.wikipedia.org/wiki/Carta-testamento_de_Get%C3%BAlio_Vargas", "wikipedia")
novo("ciganos_br", "Ciganos no Brasil", "https://pt.wikipedia.org/wiki/Ciganos_no_Brasil", "wikipedia")
novo("historia_baixo", "História vista de baixo (corrente de Christopher Hill)", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_vista_de_baixo", "wikipedia")
novo("niveladores", "Niveladores (grupo radical da Revolução Inglesa)", "https://pt.wikipedia.org/wiki/Niveladores", "wikipedia")
novo("escavadores", "Escavadores (Diggers, da Revolução Inglesa)", "https://pt.wikipedia.org/wiki/Escavadores", "wikipedia")


def fontes(k, *extra):
    return (DESC.format(s=SLUG[k]),) + tuple(extra) + (OBJ, PROVA_PDF)


INEP = "\n\n**Dados do INEP:** habilidade {h} de Ciências Humanas; dificuldade {d} (nota equivalente {n})."

F = {
    "71": mc(
        "O texto, do geólogo Viktor Leinz, diz que, desde a formação da crosta, as rochas vêm sendo **destruídas** continuamente. Os fragmentos são **transportados** pela água, pelo vento e pelo gelo, movidos pelo calor e pela gravidade. Quando a energia de transporte acaba, eles são **depositados** nas partes mais baixas da crosta e podem formar **pacotes rochosos**.\n\nA pergunta: essas transformações compõem qual processo geomorfológico?",
        "Destruição (intemperismo e erosão), transporte, deposição e formação de novas rochas a partir dos sedimentos: é o **ciclo sedimentar**. Resposta **A**.",
        {"B": "O texto não fala de terremotos nem de movimentos da crosta.",
         "C": "O intemperismo é só o começo do processo, e o texto não cita agentes biológicos; fala de água, vento e gelo.",
         "D": "Derramamento basáltico é a saída de lava, processo magmático, não sedimentar.",
         "E": "A compactação é só uma etapa final (formar pacotes rochosos); o texto descreve o ciclo inteiro."},
        "Liste as etapas do texto: destruir → transportar → depositar → formar rocha. Um processo com várias etapas que se repete é um **ciclo**.",
        [rec("ciclo_rochas", "correta"), rec("deposito_sed", "E"), rec("desc71", "A", "Descomplica")],
        [cl(GEO, NAT, "Estrutura interna da terra", "Ciclo sedimentar: intemperismo, erosão, transporte e deposição")],
        "**Objetivo:** reconhecer o ciclo sedimentar a partir de sua descrição.\n\n**O que facilita:** o texto descreve todas as etapas em ordem.\n\n**O que dificulta:** C e E citam etapas reais do processo, mas parciais." + INEP.format(h="H30", d="fácil", n=599),
        "Leve amostras (ou fotos) de areia, arenito e granito e peça que a turma monte a sequência: de onde veio a areia? Para onde ela vai?",
        "O assoreamento de rios e represas, causado pela erosão acelerada pelo desmatamento, é uma das faces do ciclo sedimentar que afeta a geração de energia e o abastecimento.",
        recp("ciclo_rochas", "deposito_sed", "obj"),
        fontes(71)),
    "72": mc(
        "O texto, do Ipea, diz que a participação social no planejamento urbano ganhou impulso com o **Estatuto da Cidade** (Lei 10.257/2001), que criou os **planos diretores participativos**, que devem representar os interesses dos vários grupos da sociedade. Mas há um limite claro à representação dos **mais pobres**, e é preciso buscar mecanismos de inclusão.\n\nA pergunta: que medida promove a participação social descrita?",
        "Para que os moradores, inclusive os mais pobres, participem das decisões sobre a cidade, eles precisam estar organizados. As associações de bairro reúnem e representam os moradores nas audiências e conselhos. A medida é o **fortalecimento das associações de bairro**. Resposta **E**.",
        {"A": "Reduzir impostos não aumenta a participação dos moradores nas decisões.",
         "B": "Privatizar espaços públicos diminui o espaço comum e a participação.",
         "C": "Adensar o comércio é uma medida de uso do solo, não de participação social.",
         "D": "Condomínios fechados isolam grupos e não incluem os mais pobres."},
        "\"Participação social\" = pessoas organizadas decidindo junto. Procure a alternativa que fala de **organização da população**.",
        [rec("estatuto_cidade", "enunciado"), rec("plano_diretor", "analise"), rec("desc72", "correta", "Descomplica")],
        [cl(GEO, ORG, "Vida urbana", "Estatuto da Cidade e plano diretor participativo"),
         cl(SOC, SOCC, "Poder, Estado e cidadania", "Associações de bairro e gestão democrática da cidade")],
        "**Objetivo:** identificar um mecanismo de participação na gestão urbana.\n\n**O que facilita:** só a alternativa E fala de organização dos moradores.\n\n**O que dificulta:** quase nada." + INEP.format(h="H10", d="fácil", n=589),
        "Descubra com a turma quando foi a última revisão do plano diretor da cidade e se houve audiências públicas. Quem participou?",
        "Revisões de planos diretores em capitais costumam gerar disputas entre o mercado imobiliário e movimentos de moradia, com audiências públicas lotadas.",
        recp("estatuto_cidade", "plano_diretor", "obj"),
        fontes(72)),
    "73": mc(
        "O historiador Daniel Aarão Reis lembra que, quando Getúlio Vargas se suicidou, em agosto de 1954, o país parecia à beira do caos: acuado por grave crise política, ele preferiu \"uma bala no peito\" a aceitar nova deposição, como a de 1945. Mas, \"ao contrário do que imaginavam os inimigos, **ao ruído do estampido não se seguiu o silêncio** que cerca a derrota\".\n\nA pergunta: qual foi a repercussão imediata do evento na política nacional?",
        "O \"silêncio da derrota\" esperado pelos inimigos não veio porque o povo foi às ruas: multidões choraram o \"pai dos pobres\", houve protestos, jornais de oposição foram atacados e Carlos Lacerda teve de sair do país. A repercussão imediata foi a **reação popular**. Resposta **A**.",
        {"B": "A pressão militar existia antes do suicídio; o suicídio adiou, e não provocou, uma intervenção imediata.",
         "C": "O país já vivia num regime democrático (Vargas fora eleito em 1950); não houve \"abertura\".",
         "D": "Não houve campanha anticomunista como reação imediata ao suicídio.",
         "E": "A oposição recuou diante da revolta popular; não se radicalizou."},
        "\"Não se seguiu o silêncio\": alguém fez barulho. Quem? O povo, com a comoção e os protestos.",
        [rec("morte_vargas", "correta"), rec("carta_testamento", "analise"), rec("desc73", "B", "Descomplica")],
        [cl(HIS, HISC, "República populista (1945-1964)", "Suicídio de Vargas e comoção popular"),
         cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Trabalhismo e apoio popular a Vargas")],
        "**Objetivo:** reconhecer a repercussão de um acontecimento político.\n\n**O que facilita:** a frase final sobre o \"silêncio\".\n\n**O que dificulta:** o texto não diz qual foi a reação; é preciso conhecer o episódio." + INEP.format(h="H15", d="mediana", n=651),
        "Leia com a turma o trecho final da carta-testamento (\"Saio da vida para entrar na História\") e discuta por que ela provocou tanta comoção.",
        "O Palácio do Catete, onde Vargas morreu, é hoje o Museu da República e guarda o quarto e o pijama do ex-presidente.",
        recp("morte_vargas", "carta_testamento", "obj"),
        fontes(73)),
    "74": mc(
        "Em 1718, D. João V escreve a uma autoridade da colônia: mandou **banir** para lá vários ciganos (homens, mulheres e crianças) por seu \"escandaloso procedimento\" no reino; como **proibiu por lei o uso da língua** deles, ordena que a lei seja cumprida, **não permitindo que ensinem a língua aos filhos**, \"de maneira que daqui por diante o seu uso desapareça\".\n\nA pergunta: em que se pautava o tratamento da identidade cultural nessa ordem?",
        "A Coroa expulsa os ciganos do reino e quer que sua língua desapareça, impedindo que seja passada aos filhos. É uma política de apagar um modo de vida diferente do aceito: **suprimir formas divergentes de interação social**. Resposta **B**.",
        {"A": "A ordem não fala de religião nem de conversão; trata da língua e do \"procedimento\".",
         "C": "Os ciganos não são tratados como estrangeiros na economia; o problema é o comportamento e a língua.",
         "D": "O texto não menciona revoltas nativistas.",
         "E": "Os ciganos não são autóctones (nativos) da América, e a língua não é manifestação artística."},
        "Proibir uma língua e impedir que os pais a ensinem aos filhos é **apagar uma cultura**. Procure a alternativa que fala em suprimir.",
        [rec("ciganos_br", "enunciado"), rec("desc74", "correta", "Descomplica")],
        [cl(HIS, HISC, "Brasil Colônia", "Degredo de ciganos e proibição de sua língua (1718)"),
         cl(HIS, DIV, "Cultura Material e imaterial", "Repressão à identidade cultural cigana")],
        "**Objetivo:** reconhecer uma política de assimilação forçada.\n\n**O que facilita:** a frase \"de maneira que daqui por diante o seu uso desapareça\".\n\n**O que dificulta:** a expressão \"formas divergentes de interação social\" é abstrata." + INEP.format(h="H2", d="mediana", n=635),
        "Compare a ordem de 1718 com a proibição da língua geral (nheengatu) pelo Diretório dos Índios de Pombal (1757). O que as duas têm em comum?",
        "O Dia Nacional do Cigano (24 de maio) foi criado em 2006, e povos ciganos reivindicam políticas públicas e o fim do preconceito.",
        recp("ciganos_br", "obj"),
        fontes(74)),
    "75": mc(
        "O texto diz que os jesuítas, apoiados de um lado na **medicina europeia** e de outro na **terapêutica indígena** (com amplo uso de plantas nativas), iniciaram uma **medicina híbrida**, marca do Brasil colonial. Alguns já vinham de Portugal sabendo curar, mas a maioria **aprendeu na prática diária** as funções de físico, cirurgião, barbeiro ou boticário.\n\nA pergunta: o que caracteriza a construção dessa prática medicinal?",
        "A medicina dos jesuítas juntou o saber europeu e o indígena e foi aprendida na prática, no dia a dia. É a **conjugação de saberes empíricos** (baseados na experiência). Resposta **E**.",
        {"A": "O texto não fala de rituais místicos; fala de plantas e de prática médica.",
         "B": "Os jesuítas eram religiosos; não rejeitavam os dogmas cristãos.",
         "C": "A tradição popular (indígena) foi **incorporada**, não superada.",
         "D": "A medicina era híbrida; o saber nativo não foi imposto, foi combinado com o europeu."},
        "\"Híbrida\" = mistura; \"aprendeu na prática\" = empírico. Junte as duas ideias.",
        [rec("desc75", "correta", "Descomplica")],
        [cl(HIS, HISC, "Brasil Colônia", "Medicina jesuítica e saberes indígenas"),
         cl(HIS, DIV, IND, "Troca de conhecimentos entre europeus e indígenas")],
        "**Objetivo:** caracterizar uma prática cultural do período colonial.\n\n**O que facilita:** as palavras \"híbrida\" e \"prática diária\".\n\n**O que dificulta:** D pode atrair quem destaca o uso da flora nativa." + INEP.format(h="H27", d="mediana", n=628),
        "Peça que a turma pesquise plantas medicinais de origem indígena usadas até hoje (como a ipecacuanha e o jaborandi) e de onde vem esse conhecimento.",
        "O SUS oferece fitoterápicos pela Política Nacional de Plantas Medicinais e Fitoterápicos, e a Anvisa regula o uso de plantas tradicionais.",
        recp("obj"),
        fontes(75)),
    "76": mc(
        "O historiador André Vauchez diz que, desde o século XII, a cristandade era desafiada pela **cultura profana** (romances de cavalaria, cultura camponesa, cultura dos moradores das cidades) contra a cultura eclesiástica, cujo veículo era o **latim**. **Francisco de Assis** mudou a situação: levou uma mensagem **acessível a todos** e enobreceu a **língua vulgar** (a falada pelo povo) ao usá-la na religião.\n\nA pergunta: a preocupação de Francisco com as características da Igreja e com as desigualdades sociais era compartilhada por quem?",
        "Na mesma época, grupos como os **valdenses** e os **cátaros** criticavam a riqueza da Igreja, pregavam a pobreza do Evangelho e falavam ao povo em sua própria língua. A Igreja os condenou como **movimentos heréticos**. Francisco teve preocupações parecidas, mas ficou dentro da Igreja. Resposta **B**.",
        {"A": "Os senhores feudais eram parte da elite e se beneficiavam da ordem social; não pregavam pobreza.",
         "C": "Os cruzados lutavam a serviço da Igreja e de seus interesses; não criticavam sua riqueza.",
         "D": "As corporações de ofício organizavam artesãos nas cidades; não tinham como foco a reforma da Igreja.",
         "E": "As universidades medievais ensinavam em **latim** e eram ligadas à Igreja; não valorizavam a língua vulgar."},
        "Pense em quem, no século XII e XIII, criticava a riqueza da Igreja e pregava ao povo na língua do povo. A Igreja chamou esses grupos de **hereges**.",
        [rec("ass76", "correta", "Plataforma Assaad"), rec("ag76", "analise", "Projeto Agatha Edu"), rec("desc76", "A", "Descomplica")],
        [cl(HIS, HISC, "Idade Média", "Francisco de Assis e os movimentos heréticos (valdenses e cátaros)"),
         cl(HIS, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Língua vulgar e cultura profana diante do latim da Igreja")],
        "**Objetivo:** relacionar a atuação de Francisco de Assis a outros movimentos religiosos de seu tempo.\n\n**O que facilita:** a lembrança de que hereges medievais criticavam a riqueza do clero.\n\n**O que dificulta:** o texto não menciona os hereges; o aluno precisa trazer esse conhecimento. Além disso, parece estranho associar um santo a \"heréticos\". O INEP classificou a questão como de dificuldade \"impossível\", a mais difícil de Humanas na prova." + INEP.format(h="H23", d="impossível", n=869),
        "Monte um quadro comparando franciscanos, valdenses e cátaros: o que criticavam, como pregavam e como a Igreja reagiu a cada um.",
        "O papa Francisco (2013-2025), o primeiro a escolher o nome em homenagem a Francisco de Assis, fez da pobreza e do cuidado com a natureza marcas de seu pontificado.",
        recp("ass76", "ag76", "obj"),
        fontes(76, ASS76, AG76)),
    "77": mc(
        "Uma reportagem da BBC pergunta por que o Brasil ficou unido e a América espanhola se dividiu. Para **José Murilo de Carvalho**, a elite brasileira era mais coesa por causa da tradição burocrática portuguesa: \"Portugal nunca permitiu a criação de **universidades** em sua colônia\", enquanto 150 mil estudantes se formaram nas universidades da América espanhola entre 1772 e 1872. Para o mexicano **Alfredo Ávila Rueda**, as universidades hispânicas eram em geral reacionárias; o que teve papel mais importante nos regionalismos foi a **livre circulação de impressos** (jornais, livros, panfletos), proibida na América portuguesa até 1808.\n\nA pergunta: em que os pontos de vista divergem?",
        "Carvalho dá peso às universidades (sua ausência no Brasil teria ajudado a unidade); Rueda diz que elas não foram tão importantes e que os impressos pesaram mais. A divergência está no **papel desempenhado pelas instituições de ensino na criação das múltiplas identidades**. Resposta **A**.",
        {"B": "O texto não fala de grupos de imprensa centralizando a administração; Rueda fala de impressos ajudando os **regionalismos**.",
         "C": "Não se fala de abandono de professores.",
         "D": "Não há menção a agremiações estudantis.",
         "E": "Os impressos aparecem, mas a divergência é sobre a importância das universidades, e o texto não fala de \"nações alfabetizadas\"."},
        "Ache o tema que **os dois** historiadores comentam com opiniões diferentes: as universidades.",
        [rec("desc77", "correta", "Descomplica")],
        [cl(HIS, ORG, "As lutas pela conquista da independência política das colônias da América", "Unidade do Brasil e fragmentação da América espanhola"),
         cl(HIS, HISC, "Historiografia e fontes históricas", "Divergência entre historiadores sobre universidades e impressos")],
        "**Objetivo:** identificar o ponto de divergência entre historiadores.\n\n**O que facilita:** as universidades aparecem nas falas dos dois.\n\n**O que dificulta:** E cita os impressos, também presentes no texto." + INEP.format(h="H4", d="mediana", n=605),
        "Peça que a turma liste as diferenças entre a colonização portuguesa e a espanhola (universidades, imprensa, vice-reinados) e discuta qual pesou mais na unidade do Brasil.",
        "José Murilo de Carvalho, membro da Academia Brasileira de Letras e autor de *A construção da ordem*, morreu em 2023.",
        recp("obj"),
        fontes(77)),
    "78": mc(
        "O Texto I resume a visão de Macaulay: a luta do Parlamento contra Carlos I foi um \"glorioso acontecimento\" pela liberdade política e religiosa, o primeiro confronto entre liberdade e tirania, o primeiro combate a favor do Iluminismo e do Liberalismo. O Texto II, de **Christopher Hill**, diz que a Revolução Inglesa foi causada pela ruptura da velha sociedade, não só pelos desejos da burguesia: nos anos 1640, **camponeses** se revoltaram contra os cercamentos, **tecelões** contra a miséria, e **crentes** contra o Anticristo para instalar o reino de Cristo.\n\nA pergunta: como a concepção do Texto II se diferencia da do Texto I?",
        "O Texto I vê a revolução como uma única luta (Parlamento × rei pela liberdade). O Texto II mostra **vários grupos** com motivos diferentes: camponeses, tecelões, religiosos. Ele destaca a **pluralidade das demandas sociais**. Resposta **A**.",
        {"B": "O Texto II mostra lutas variadas, inclusive religiosas, mas não homogêneas.",
         "C": "O Texto II não fala de unicidade; ele mesmo é uma abordagem diferente da do Texto I.",
         "D": "Hill não diz que os interesses políticos eram superficiais.",
         "E": "Hill é historiador marxista, mas o texto não coloca a economia acima de tudo: cita também motivos religiosos (contra o Anticristo)."},
        "Conte os **grupos** que aparecem em cada texto. No Texto I, há basicamente um (o Parlamento); no Texto II, vários.",
        [rec("historia_baixo", "analise"), rec("niveladores", "correta"), rec("desc78", "E", "Descomplica")],
        [cl(HIS, ORG, "Revoluções sociais e políticas na Europa Moderna", "Revolução Inglesa: visão liberal (Macaulay) e social (Hill)"),
         cl(HIS, HISC, "Historiografia e fontes históricas", "História vista de baixo e pluralidade de atores")],
        "**Objetivo:** comparar interpretações historiográficas.\n\n**O que facilita:** a lista de grupos no Texto II.\n\n**O que dificulta:** E atrai quem sabe que Hill é marxista; mas o trecho destaca a variedade de grupos, inclusive religiosos." + INEP.format(h="H14", d="mediana", n=610),
        "Apresente os Niveladores e os Escavadores (Diggers) e peça que a turma explique por que Macaulay quase não fala deles e Hill sim.",
        "A \"história vista de baixo\", que valoriza camponeses, operários e mulheres, influenciou fortemente a historiografia brasileira das últimas décadas.",
        recp("historia_baixo", "niveladores", "escavadores", "obj"),
        fontes(78)),
    "79": mc(
        "A geógrafa Fany Davidovich diz que as grandes empresas exercem poder pela autonomia que têm. Ela destaca a ideia de **enclave**: fábricas que estabelecem **relações escassas com o entorno**, mas têm grande influência na economia de fora do lugar onde estão.\n\nA pergunta: que ação das empresas reflete essa forma de territorialização da produção industrial?",
        "Um enclave quase não se liga ao lugar onde está: não usa a mão de obra local, não compra da região, não se mistura com a comunidade. Trazer trabalhadores qualificados de fora, em vez de contratar e formar gente do lugar, é exemplo disso: **importação de mão de obra qualificada**. Resposta **E**.",
        {"A": "Vilas operárias criam vínculos fortes da empresa com o lugar e com os trabalhadores, o contrário do enclave.",
         "B": "Eventos comunitários aproximam a empresa da comunidade local.",
         "C": "Recuperar áreas degradadas é uma ação sobre o entorno.",
         "D": "Incorporar saberes tradicionais é usar conhecimento local, o oposto de enclave."},
        "Enclave = algo **isolado** dentro de um território. Escolha a ação que mantém a empresa desligada do lugar.",
        [rec("ass79", "correta", "Plataforma Assaad"), rec("desc79", "A", "Descomplica")],
        [cl(GEO, PROD, "Diferentes formas de organização da produção", "Indústria como enclave territorial"),
         cl(GEO, GEOC, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Territorialização da produção industrial")],
        "**Objetivo:** reconhecer o conceito de enclave industrial.\n\n**O que facilita:** a definição está no texto (\"relações escassas com o entorno\").\n\n**O que dificulta:** é preciso aplicar o conceito a uma ação concreta; A, B, C e D descrevem ações de ligação com o local, e o aluno precisa perceber que todas contrariam o enclave." + INEP.format(h="H17", d="difícil", n=731),
        "Dê exemplos de grandes projetos (uma refinaria, uma mineradora, uma usina) e peça que a turma avalie: quantos empregos foram para moradores da região?",
        "Grandes empreendimentos na Amazônia, como usinas hidrelétricas e projetos de mineração, são frequentemente criticados por empregar pouca gente do lugar e deixar poucos benefícios locais.",
        recp("ass79", "obj"),
        fontes(79, ASS79)),
    "80": mc(
        "O sociólogo Luiz de Aguiar Costa Pinto diz que, numa sociedade em transição, convivem dois padrões de estrutura social: o **tradicional, em declínio**, e o **novo, em expansão**. Por isso a política é **ambivalente**: há apoio ao mesmo tempo para uma orientação e para o seu oposto. Daí a tendência ao **adiamento das grandes decisões**, e a inércia e a convulsão política podem se suceder em pouco tempo.\n\nA pergunta: segundo essa perspectiva, central no pensamento social brasileiro dos anos 1950 e 1960, o desenvolvimento do país foi marcado pelo quê?",
        "Se o velho e o novo convivem, as instituições modernas (partidos, Estado, regras) não se formam de uma vez: avançam e recuam, as decisões são adiadas, há paralisia e crise. O desenvolvimento foi marcado por **descompassos na construção de quadros institucionais modernos**. Resposta **C**.",
        {"A": "O texto fala em adiamento das decisões, o contrário de radicalidade das elites.",
         "B": "O texto não trata de planos econômicos ortodoxos.",
         "D": "Os movimentos classistas não são chamados de ilegítimos.",
         "E": "O adiamento citado é das grandes decisões políticas, não do aperfeiçoamento de programas de partidos."},
        "\"Coexistência de dois padrões\", \"ambivalência\", \"adiamento\": tudo indica que o moderno não se completa. Procure a alternativa que fala de algo **fora de compasso**.",
        [rec("desc80", "correta", "Descomplica")],
        [cl(SOC, SOCC, "Teoria sociológica clássica", "Costa Pinto e a sociedade em transição"),
         cl(SOC, ORG, "A atuação dos grupos sociais e os grandes processos revolucionários do século XX", "Desenvolvimentismo e ambivalência política nos anos 1950 e 1960")],
        "**Objetivo:** interpretar uma tese do pensamento social brasileiro sobre o desenvolvimento.\n\n**O que facilita:** as alternativas A, B e D não têm apoio no texto.\n\n**O que dificulta:** o texto é muito abstrato, e E usa a ideia de lentidão, que lembra o \"adiamento\" do texto.\n\n**Pesquisa:** a busca não achou resolução comentada desta questão além da página da Descomplica (cujo texto não foi lido); a resposta foi conferida de novo pelo texto: a coexistência do tradicional e do moderno (primeira metade) e o adiamento das decisões (segunda metade) levam, por dois caminhos, à ideia de descompasso institucional." + INEP.format(h="H9", d="dificílima", n=738),
        "Peça que a turma liste exemplos do Brasil dos anos 1950-1960 em que o \"velho\" e o \"novo\" conviviam (por exemplo, indústria moderna e latifúndio tradicional) e relacione com a crise de 1964.",
        "A ideia de que o Brasil combina estruturas modernas e arcaicas continua aparecendo em debates sobre desigualdade regional e reforma política.",
        recp("obj"),
        fontes(80)),
}

salvar(PROVA, F)
