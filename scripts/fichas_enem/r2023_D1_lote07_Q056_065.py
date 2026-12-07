#!/usr/bin/env python3
"""ENEM 2023, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 56 a 65."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_reaplicacao_D1_CD1"
FIL, GEO, HIS, SOC = "Filosofia", "Geografia", "História", "Sociologia"
FILC = "Filosofia: períodos e temas (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
GEOC = "Geografia: conceitos e população (complemento)"
HISC = "História: períodos e historiografia (complemento)"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
EST = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2023-ppl/dia-1-questao-{n}"
NG = "https://nogabarito.com.br/questao/enem-2023-d1-ppl-azul-0{n}"
INEP = "https://download.inep.gov.br/enem/provas_e_gabaritos/2023_PV_reaplicacao_PPL_D1_CD1.pdf"

for n in range(56, 66):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2023 PPL)", MEM.format(n=n), "comentario")
for n in (61, 63):
    novo(f"ng{n}", f"Questão {n} do ENEM 2023 PPL, com resolução (No Gabarito)", NG.format(n=n), "comentario")
novo("transnordestina", "Transnordestina (ferrovia)", "https://pt.wikipedia.org/wiki/Transnordestina", "wikipedia")
novo("infra_ne", "Infraestrutura do Nordeste do Brasil", "https://pt.wikipedia.org/wiki/Infraestrutura_do_Nordeste_do_Brasil", "wikipedia")
novo("panoptico", "Pan-óptico", "https://pt.wikipedia.org/wiki/Pan-%C3%B3ptico", "wikipedia")
novo("vigiar_punir", "Vigiar e Punir", "https://pt.wikipedia.org/wiki/Vigiar_e_Punir", "wikipedia")
novo("poder_disciplinar", "Poder disciplinar", "https://pt.wikipedia.org/wiki/Poder_disciplinar", "wikipedia")
novo("sandel", "Michael J. Sandel", "https://pt.wikipedia.org/wiki/Michael_J._Sandel", "wikipedia")
novo("tecnocracia", "Tecnocracia", "https://pt.wikipedia.org/wiki/Tecnocracia", "wikipedia")
novo("mito_merito", "Mito da meritocracia", "https://pt.wikipedia.org/wiki/Mito_da_meritocracia", "wikipedia")
novo("vargas", "Getúlio Vargas", "https://pt.wikipedia.org/wiki/Presidente_Get%C3%BAlio_Vargas", "wikipedia")
novo("corporativismo", "Corporativismo (inclui o modelo varguista)", "https://pt.wikipedia.org/wiki/Corporativismo", "wikipedia")
novo("clt", "Consolidação das Leis do Trabalho", "https://pt.wikipedia.org/wiki/Consolida%C3%A7%C3%A3o_das_Leis_do_Trabalho", "wikipedia")
novo("dialeto_neutro", "Dialeto neutro (o português brasileiro da mídia)", "https://pt.wikipedia.org/wiki/Dialeto_neutro", "wikipedia")
novo("ciclo_cafe", "Ciclo do café", "https://pt.wikipedia.org/wiki/Ciclo_do_caf%C3%A9", "wikipedia")
novo("hist_sp", "História da cidade de São Paulo", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_de_S%C3%A3o_Paulo_(cidade)", "wikipedia")
novo("uberizacao", "Uberização", "https://pt.wikipedia.org/wiki/Uberiza%C3%A7%C3%A3o", "wikipedia")
novo("cap_plataforma", "Capitalismo de plataforma", "https://pt.wikipedia.org/wiki/Capitalismo_de_plataforma", "wikipedia")
novo("transicao_dem", "Transição demográfica", "https://pt.wikipedia.org/wiki/Transi%C3%A7%C3%A3o_demogr%C3%A1fica", "wikipedia")
novo("natalidade", "Taxa de natalidade", "https://pt.wikipedia.org/wiki/Taxa_de_natalidade", "wikipedia")
novo("castelo", "Governo Castelo Branco (inclui a política externa)", "https://pt.wikipedia.org/wiki/Governo_Castelo_Branco", "wikipedia")
novo("rel_int_br", "História das relações internacionais do Brasil", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_das_Rela%C3%A7%C3%B5es_Internacionais_do_Brasil", "wikipedia")

F = {
    "56": mc(
        "Trecho de um relatório de impacto ambiental (Rima) da ferrovia **Transnordestina**. Os estudos confirmaram um **patrimônio arqueológico, histórico e cultural** na área onde se planeja construir a ferrovia, inclusive **arte rupestre** em **dois sítios arqueológicos**, ligados à ocupação humana desde antes da colonização.\n\nA pergunta: que ação pode **evitar** os danos arqueológicos?",
        "Para **evitar** o dano, a obra não pode passar por cima dos sítios. A solução que impede a destruição é **mudar o traçado**: **deslocar os eixos da construção** para longe da área arqueológica. Resposta **E**.",
        {"A": "Catalogar os materiais registra o que existe, mas não impede que os sítios sejam destruídos pela obra.",
         "B": "Medidas compensatórias são feitas **depois** do dano, para compensá-lo; não o evitam.",
         "C": "Remover moradores não protege a arte rupestre e criaria outro problema social.",
         "D": "Reflorestar recupera vegetação; não tem relação com o patrimônio arqueológico."},
        "Atenção ao verbo da pergunta: **evitar** é diferente de **registrar** ou **compensar**. Só o que impede o dano antes que ele aconteça responde à pergunta.",
        [rec("mem56", "correta", "Memorize Vestibular"), rec("transnordestina", "enunciado")],
        [cl(GEO, DOM, "As questões ambientais contemporâneas", "Licenciamento de ferrovia e proteção de sítios arqueológicos"),
         cl(HIS, DIV, "Cultura Material e imaterial", "Arte rupestre como patrimônio pré-colonial")],
        "**Objetivo:** relacionar uma obra de infraestrutura à proteção do patrimônio arqueológico.\n\n**O que facilita:** C e D estão claramente fora do tema.\n\n**O que dificulta:** A e B são medidas reais usadas em licenciamentos, mas não **evitam** o dano; é preciso ler o verbo com atenção.\n\n**Dados do INEP:** habilidade H28 (relacionar o uso das tecnologias com os impactos socioambientais em diferentes contextos histórico-geográficos); fácil (cerca de 573 pontos). Segundo dados divulgados pela Memorize, cerca de 49% acertaram.",
        "Explique o que é um EIA/Rima e simule uma audiência pública: grupos representam a empresa da ferrovia, arqueólogos, moradores e o órgão ambiental, e negociam o traçado.",
        "A Transnordestina teve o traçado e o contrato revistos várias vezes desde o início das obras; trechos da ferrovia começaram a transportar carga em 2025.",
        recp("transnordestina", "infra_ne", "mem56"),
        (MEM.format(n=56), INEP)),
    "57": mc(
        "Notícia do INPI: a **banana de Corupá** (SC) recebeu o registro de **indicação geográfica**, na espécie **denominação de origem**. O sabor mais doce e a menor acidez se devem ao **meio geográfico** (clima, relevo) e também ao **saber-fazer** das famílias. O registro **restringe o uso do nome** aos produtores da região. A banana está nas festas, no artesanato, na arquitetura da cidade.\n\nA pergunta: por que essa certificação favorece a região?",
        "Com a indicação geográfica, \"banana de Corupá\" vira uma espécie de **marca coletiva** que só os produtores locais podem usar. O produto passa a ser reconhecido pela origem, pela qualidade e pela cultura ligada a ele, o que agrega valor e ajuda a vender. A certificação promove a **valorização da identidade comercial** da região. Resposta **C**.",
        {"A": "O registro não manipula preços nem o mercado; ele protege um nome ligado a uma origem.",
         "B": "A certificação trata do produto e da região, não da formalização dos trabalhadores.",
         "D": "O texto valoriza o saber tradicional e o meio geográfico, não a introdução de tecnologia moderna.",
         "E": "A indicação geográfica não elimina concorrentes; outros produtores continuam vendendo banana, só não podem usar o nome \"Corupá\"."},
        "Pense em exemplos conhecidos: champanhe, queijo canastra, café do cerrado. O nome do lugar vira **marca** e garantia de qualidade.",
        [rec("mem57", "correta", "Memorize Vestibular")],
        [cl(GEO, EST, "Produção e transformação dos espaços agrários", "Indicação geográfica da banana de Corupá"),
         cl(GEO, GEOC, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Região, meio geográfico e saber-fazer")],
        "**Objetivo:** reconhecer o papel de técnicas de certificação na valorização de produtos regionais.\n\n**O que facilita:** o texto explica bem o que é a indicação geográfica.\n\n**O que dificulta:** E pode atrair quem entende \"restringir o uso do nome\" como \"eliminar a concorrência\".\n\n**Dados do INEP:** habilidade H16 (identificar registros sobre o papel das técnicas e tecnologias na organização do trabalho e da vida social); fácil (cerca de 545 pontos). Segundo dados divulgados pela Memorize, cerca de 57% acertaram.",
        "Peça que os alunos pesquisem se há produtos com indicação geográfica no seu estado (queijos, cafés, cachaças, artesanatos) e criem um mapa da turma. Discuta como isso afeta a renda dos produtores e o turismo.",
        "O Brasil tem dezenas de indicações geográficas registradas no INPI, de cafés a queijos e artesanatos, e o número cresce a cada ano como estratégia de desenvolvimento regional.",
        recp("mem57"),
        (MEM.format(n=57), INEP)),
    "58": mc(
        "**Texto I:** Foucault descreve o **panóptico**: um dispositivo arquitetônico que permite **ver o tempo todo**. A visibilidade é uma armadilha: a vigilância deve ser **permanente em seus efeitos, mesmo que descontínua na ação**; o poder funciona sem que alguém precise estar vigiando de fato.\n\n**Texto II:** tirinha de Laerte. Uma mulher pergunta a uma **câmera de vigilância**: \"E se eu também ficasse te vigiando?\". A câmera responde \"Pode ficar\". A mulher sai; a câmera **começa a fumar**. A mulher volta: \"Tava fumando!\". A câmera: \"Tava nada, tava nada\".\n\nA pergunta: para onde aponta o objetivo desse modelo de vigilância?",
        "No panóptico, quem é vigiado **nunca sabe se está sendo observado**, então se comporta como se estivesse **o tempo todo**. A tirinha mostra isso de forma invertida: quando é a câmera que se sente vigiada, ela também \"se comporta\" (e esconde o cigarro). O objetivo é criar um **sentimento de observação constante**, que faz a pessoa se autocontrolar. Resposta **C**.",
        {"A": "A vigilância não promove troca de opiniões; impõe um comportamento.",
         "B": "O panóptico busca disciplinar e controlar, não formar sujeitos críticos.",
         "D": "O modelo visa justamente evitar a revolta, levando cada um a se controlar.",
         "E": "É o oposto: a vigilância permanente reduz a liberdade."},
        "Frase-chave de Foucault: vigilância **permanente em seus efeitos**, mesmo que descontínua. Ou seja: o que importa é a **sensação** de estar sendo visto.",
        [rec("mem58", "correta", "Memorize Vestibular"), rec("panoptico", "enunciado"), rec("vigiar_punir", "analise")],
        [cl(FIL, FILC, "Filosofia contemporânea", "Foucault: o panóptico e a vigilância permanente"),
         cl(SOC, SOCC, "Poder, Estado e cidadania", "Poder disciplinar e autocontrole")],
        "**Objetivo:** relacionar um conceito filosófico (panóptico) a uma situação representada num quadrinho.\n\n**O que facilita:** as alternativas erradas são opostas à ideia de vigilância.\n\n**O que dificulta:** o texto de Foucault é abstrato, e a tirinha inverte os papéis (a câmera é que se sente vigiada), o que exige interpretação.\n\n**Dados do INEP:** habilidade H20 (selecionar argumentos favoráveis ou contrários às modificações impostas pelas novas tecnologias à vida social); dificuldade mediana (cerca de 611 pontos). Segundo dados divulgados pela Memorize, cerca de 60% acertaram.",
        "Peça que os alunos façam um levantamento das câmeras no caminho de casa até a escola e discutam: eles agem diferente quando sabem que há uma câmera? Depois, apresentem a ideia de \"sociedade de controle\" ligada a redes sociais e dados pessoais.",
        "O uso de câmeras com reconhecimento facial em cidades e estádios brasileiros reacendeu o debate entre segurança e privacidade, com críticas sobre erros e discriminação nos sistemas.",
        recp("panoptico", "vigiar_punir", "poder_disciplinar", "mem58"),
        (MEM.format(n=58), INEP)),
    "59": mc(
        "Texto de Michael Sandel (*A tirania do mérito*). A visão **tecnocrática** confia nos **mercados** como principal instrumento para o bem público e **\"esvazia o discurso público de argumentos substantivamente morais e questões ideologicamente contestáveis\"**, tratando-os **como assuntos de eficiência econômica, domínio de especialistas**. Quem é contra o livre-comércio passa a ser chamado de \"mente fechada\", \"tribal\".\n\nA pergunta: em que se fundamenta a crítica do autor a esse modelo?",
        "Se as grandes questões viram \"assunto técnico\", decidido por **especialistas**, o cidadão comum perde espaço para debater e decidir; quem discorda é desqualificado. A crítica de Sandel se dirige à **desvalorização da participação política** dos cidadãos. Resposta **B**.",
        {"A": "O texto não critica o sistema financeiro; critica o modo de pensar que transforma questões políticas em técnicas.",
         "C": "O intercâmbio comercial é **valorizado** pelos tecnocratas (livre-comércio); a crítica não é à desvalorização dele.",
         "D": "A produção exportadora não aparece no texto.",
         "E": "O comportamento diplomático não é tema do texto."},
        "Leia a pergunta com cuidado: \"desvalorização **do quê**\"? O que a tecnocracia **tira** do debate público? A decisão dos cidadãos, que passa para os especialistas.",
        [rec("mem59", "correta", "Memorize Vestibular"), rec("sandel", "enunciado"), rec("tecnocracia", "dica")],
        [cl(FIL, FILC, "Filosofia política", "Sandel: a tecnocracia esvazia o debate moral e a participação política"),
         cl(SOC, SOCC, "Poder, Estado e cidadania", "Democracia, especialistas e participação cidadã")],
        "**Objetivo:** relacionar cidadania e democracia a partir de uma crítica filosófica à tecnocracia.\n\n**O que facilita:** a expressão \"esvazia o discurso público\".\n\n**O que dificulta:** o texto é abstrato e cheio de termos econômicos (mercados, terceirização, livre-comércio), o que leva o aluno para A, C ou D. Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** habilidade H24 (relacionar cidadania e democracia na organização das sociedades); nível \"impossível\" na escala divulgada (cerca de 780 pontos). Segundo dados divulgados pela Memorize, só cerca de 26% acertaram.",
        "Escolha um tema local (tarifa de ônibus, uso de uma praça) e peça que os alunos listem quais aspectos são \"técnicos\" e quais são **escolhas de valores**. Discuta: quem deve decidir cada parte?",
        "Sandel é um dos principais nomes do comunitarismo e um crítico da meritocracia. O debate sobre o peso de especialistas e da participação popular aparece em temas como política econômica, saúde pública e regulação de tecnologias.",
        recp("sandel", "tecnocracia", "mito_merito", "mem59"),
        (MEM.format(n=59), INEP)),
    "60": mc(
        "Discurso de Getúlio Vargas, de 1931: a principal causa do fracasso dos sistemas econômicos para equilibrar as forças produtivas está **\"na livre atividade permitida à atuação das energias naturais, isto é, na falta de organização do capital e do trabalho\"**.\n\nA pergunta: o que Vargas condena de forma explícita?",
        "\"Livre atividade\" das forças econômicas, sem organização, é a definição do **liberalismo econômico** (o mercado funcionando por conta própria, sem intervenção do Estado). Vargas condena exatamente isso e defende que o Estado organize capital e trabalho. Resposta **A**.",
        {"B": "É o contrário: Vargas **defende** que o Estado intervenha para organizar capital e trabalho.",
         "C": "O corporativismo (Estado organizando patrões e trabalhadores em categorias) foi o modelo que Vargas adotou, e não o que ele condenava.",
         "D": "Vargas combatia as oligarquias da Primeira República, mas este trecho não fala delas; fala de economia.",
         "E": "Vargas foi um defensor do nacionalismo econômico, não um crítico."},
        "Em discursos históricos, separe **o que o autor critica** e **o que ele propõe**. Aqui: critica a \"livre atividade\" (liberalismo) e propõe \"organização\" (intervenção do Estado).",
        [rec("mem60", "correta", "Memorize Vestibular"), rec("vargas", "enunciado"), rec("corporativismo", "C")],
        [cl(HIS, HISC, "Era Vargas", "Discurso de 1931: crítica ao liberalismo econômico"),
         cl(HIS, ORG, "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX e XX", "Intervenção do Estado na organização do capital e do trabalho")],
        "**Objetivo:** identificar a crítica ao liberalismo no discurso varguista.\n\n**O que facilita:** \"livre atividade\" é quase uma definição de liberalismo.\n\n**O que dificulta:** B e C são temas ligados a Vargas, mas ele os defendia; quem só associa o nome do presidente aos termos pode se confundir.\n\n**Dados do INEP:** habilidade H15 (avaliar criticamente conflitos culturais, sociais, políticos, econômicos ou ambientais ao longo da história); fácil (cerca de 577 pontos). Segundo dados divulgados pela Memorize, cerca de 50% acertaram.",
        "Contextualize: a crise de 1929 abalou a confiança no liberalismo em vários países. Peça que os alunos comparem o discurso de Vargas com medidas do *New Deal* nos EUA e com a criação do Ministério do Trabalho (1930) e da CLT (1943).",
        "A CLT, marco da política trabalhista varguista, passou por grandes mudanças na reforma trabalhista de 2017, e o papel do Estado na economia continua no centro do debate político.",
        recp("vargas", "corporativismo", "clt", "mem60"),
        (MEM.format(n=60), INEP)),
    "61": mc(
        "Notícia sobre crianças **portuguesas** que começaram a **\"falar brasileiro\"** depois de assistir a influenciadores e vídeos de brasileiros na internet durante a pandemia. Maria Leonor, de 7 anos, acha divertido; Jonathan, de 6, cumprimenta as amigas com \"oi, menina\". O fenômeno gerou polêmica em Portugal.\n\nA pergunta: o que provoca esse fenômeno?",
        "As crianças passaram muito tempo consumindo **conteúdo produzido no Brasil** (vídeos, influenciadores) e acabaram incorporando palavras e sotaque. É um efeito do **crescimento do intercâmbio cultural**, acelerado pela internet. Resposta **C**.",
        {"A": "O fenômeno vem do consumo de vídeos, não do comércio entre os países.",
         "B": "As crianças não têm laços afetivos com os influenciadores; elas os conhecem pela tela.",
         "D": "Não há padronização: o que acontece é justamente o contato entre duas variedades do português, o que gerou polêmica.",
         "E": "A polêmica em Portugal mostra que há reações negativas, mas o fenômeno não é causado pelo enfrentamento de preconceitos."},
        "Pergunte **como** o sotaque brasileiro chegou às crianças: pela internet, consumindo cultura do outro país. Isso é **intercâmbio cultural**.",
        [rec("ng61", "correta", "No Gabarito"), rec("mem61", "analise", "Memorize Vestibular"), rec("dialeto_neutro", "enunciado")],
        [cl(SOC, SOCC, "Cultura, identidade e alteridade", "Crianças portuguesas e o português brasileiro da internet"),
         cl(SOC, SOCC, "Indústria cultural e meios de comunicação", "Influenciadores digitais e circulação de variedades linguísticas")],
        "**Objetivo:** reconhecer o papel dos meios de comunicação na circulação cultural entre países.\n\n**O que facilita:** o texto aponta a internet como causa.\n\n**O que dificulta:** D (\"padronização linguística\") pode atrair quem pensa que todos vão falar igual.\n\n**Dados do INEP:** habilidade H15 (avaliar criticamente conflitos culturais, sociais, políticos, econômicos ou ambientais ao longo da história); fácil (cerca de 576 pontos). Segundo dados divulgados pela Memorize e pelo No Gabarito, cerca de 55% acertaram.",
        "Peça que os alunos listem palavras ou expressões que passaram a usar por influência de vídeos estrangeiros (inglês, espanhol, coreano). Compare com o caso português e discuta: isso ameaça uma língua ou a enriquece?",
        "O debate sobre o português brasileiro em Portugal aparece também na presença crescente de imigrantes brasileiros no país e em discussões sobre preconceito linguístico entre as duas variedades.",
        recp("dialeto_neutro", "ng61", "mem61"),
        (NG.format(n=61), MEM.format(n=61), INEP)),
    "62": mc(
        "Texto de revista de História: a produção de café envolve várias etapas realizadas em espaços bem definidos, o que criou uma arquitetura própria, a **fazenda cafeeira**. E **\"o desenvolvimento tecnológico, ao inovar o processo produtivo, alcançou outros espaços para além da fazenda\"**.\n\nA pergunta: que mudanças no espaço **urbano** a produção de café gerou?",
        "Para levar o café das fazendas até os portos, foram construídas **ferrovias**; as cidades ganharam estações, armazéns, bancos, casas de comércio e serviços ligados à exportação. A tecnologia saiu da fazenda e transformou as cidades: **melhoria da infraestrutura de circulação**, com ferrovias e **diversificação de serviços**. Resposta **E**.",
        {"A": "O transporte em lombo de animais era o modo **antigo**, substituído pelas ferrovias; não é uma inovação.",
         "B": "A derrubada da mata aconteceu no **campo**, não no espaço urbano.",
         "C": "O sistema de parceria com imigrantes ocorreu nas fazendas; é uma mudança nas relações de trabalho rural.",
         "D": "As fazendas avançaram para o interior, longe das cidades; foi justamente isso que exigiu ferrovias."},
        "A pergunta pede **mudanças no espaço urbano**. Descarte tudo o que acontece **dentro da fazenda** (desmatamento, parceria).",
        [rec("mem62", "correta", "Memorize Vestibular"), rec("ciclo_cafe", "enunciado"), rec("hist_sp", "analise")],
        [cl(HIS, EST, "Economia agro-exportadora brasileira", "Café, ferrovias e transformações urbanas"),
         cl(HIS, HISC, "Brasil Império", "Expansão cafeeira e modernização da infraestrutura")],
        "**Objetivo:** relacionar a economia cafeeira às transformações técnicas do espaço urbano.\n\n**O que facilita:** E é a única alternativa sobre a cidade.\n\n**O que dificulta:** B e C são fatos verdadeiros da economia cafeeira, mas do espaço rural.\n\n**Dados do INEP:** habilidade H19 (reconhecer as transformações técnicas e tecnológicas que determinam as formas de uso e apropriação dos espaços rural e urbano); fácil (cerca de 551 pontos). Segundo dados divulgados pela Memorize, cerca de 48% acertaram.",
        "Mostre um mapa das ferrovias paulistas do fim do século XIX e peça que os alunos identifiquem cidades que cresceram ao redor das estações. Se houver uma estação antiga na cidade, visite-a ou pesquise sua história.",
        "Muitas cidades do interior paulista nasceram ou cresceram em torno de estações de trem do café. Hoje, várias delas tentam reaproveitar os antigos prédios ferroviários como centros culturais.",
        recp("ciclo_cafe", "hist_sp", "mem62"),
        (MEM.format(n=62), INEP)),
    "63": mc(
        "Texto de V. Fontes. O trabalhador pode saber que sua fábrica produz aviões ou remédios, mas **sua parte do trabalho está subordinada a uma estrutura abstrata**, **dividida em muitas atividades**, às vezes **em diversos continentes**, com donos que ele não vê. Ele **não se reconhece no produto final**, que parece obra da \"empresa\".\n\nA pergunta: por que o trabalhador tem dificuldade de reconhecer seu trabalho?",
        "O trabalhador faz só **um pedaço** de um processo enorme, espalhado por vários lugares do mundo. Como nunca vê o produto inteiro, não se enxerga nele. A causa é a **fragmentação da produção**. Resposta **A**.",
        {"B": "O texto fala de produção espalhada por **continentes** (globalizada), não de regionalização.",
         "C": "É o contrário: a produção está **dispersa**, não aglomerada num só lugar.",
         "D": "A jornada de trabalho não é mencionada.",
         "E": "O texto não fala de qualificação; o problema é a divisão do trabalho."},
        "Procure no texto as palavras de **divisão**: \"parcela\", \"massa de atividades conexas\", \"dividida em diversos continentes\". Elas apontam para fragmentação.",
        [rec("ng63", "correta", "No Gabarito"), rec("mem63", "analise", "Memorize Vestibular"), rec("uberizacao", "dica")],
        [cl(SOC, SOCC, "Trabalho e sociedade", "Fragmentação da produção e alienação do trabalhador"),
         cl(GEO, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Cadeias produtivas globais")],
        "**Objetivo:** analisar processos de produção e suas implicações para o trabalhador.\n\n**O que facilita:** o texto descreve a divisão do trabalho com clareza.\n\n**O que dificulta:** B e C confundem a escala espacial da produção (o texto fala de dispersão global).\n\n**Dados do INEP:** habilidade H18 (analisar diferentes processos de produção ou circulação de riquezas e suas implicações socioespaciais); fácil (cerca de 558 pontos). Segundo dados divulgados pela Memorize e pelo No Gabarito, cerca de 55% acertaram.",
        "Peça que os alunos pesquisem de onde vêm as peças de um celular (chip, tela, bateria, montagem). Depois, relacione com o conceito de alienação em Marx: o trabalhador que não se reconhece no que produz.",
        "O título do texto fala em \"uberização\": trabalhadores de aplicativo também não veem a \"empresa\" e se subordinam a um algoritmo. A regulamentação desse tipo de trabalho é discutida no Brasil.",
        recp("uberizacao", "cap_plataforma", "mem63"),
        (NG.format(n=63), MEM.format(n=63), INEP)),
    "64": mc(
        "Gráfico com duas projeções (IBGE, 2018; ONU, 2017) para a população brasileira de 2010 a 2100. As curvas **sobem** até um máximo de cerca de **233 milhões** por volta de **2045-2050** e depois **caem**, chegando a cerca de **190 milhões** em 2100 (leitura aproximada do gráfico).\n\nA pergunta: o que explica essa projeção?",
        "Crescimento vegetativo = nascimentos − mortes. A taxa de fecundidade no Brasil caiu muito nas últimas décadas e está abaixo do nível de reposição. Por isso a população **cresce cada vez mais devagar**, para de crescer e depois **diminui**. A curva é explicada pela **redução do crescimento vegetativo**. Resposta **C**.",
        {"A": "O êxodo rural muda a distribuição da população (campo → cidade), mas não o total do país.",
         "B": "Se a fecundidade aumentasse, a população continuaria crescendo; a curva mostra queda.",
         "D": "Um \"retrocesso\" no controle de natalidade faria nascerem mais crianças e a população crescer.",
         "E": "A imigração tem peso pequeno no total da população brasileira; a curva é explicada pela dinâmica natural (nascimentos e mortes)."},
        "Antes das alternativas, descreva a curva: **sobe, para, desce**. Depois pergunte: o que faz uma população **parar de crescer e diminuir**? Menos nascimentos.",
        [rec("mem64", "correta", "Memorize Vestibular"), rec("transicao_dem", "dica"), rec("natalidade", "B")],
        [cl(GEO, GEOC, "População e demografia", "Projeção de pico e queda da população brasileira")],
        "**Objetivo:** interpretar um gráfico de projeção demográfica.\n\n**O que facilita:** a curva tem forma clara de pico.\n\n**O que dificulta:** é preciso saber o que é crescimento vegetativo; B e D descrevem processos que fariam a população crescer.\n\n**Dados do INEP:** habilidade H6 (interpretar diferentes representações gráficas e cartográficas dos espaços geográficos); dificuldade mediana (cerca de 647 pontos). Segundo dados divulgados pela Memorize, só cerca de 32% acertaram.",
        "Peça que os alunos perguntem a pais e avós quantos irmãos eles tiveram e montem um gráfico da turma por geração. Depois, discutam consequências do envelhecimento da população: previdência, saúde, mercado de trabalho.",
        "O Censo de 2022 mostrou uma população menor do que as projeções anteriores esperavam e confirmou o envelhecimento acelerado da população brasileira.",
        recp("transicao_dem", "natalidade", "mem64"),
        (MEM.format(n=64), INEP)),
    "65": mc(
        "Texto de historiadores sobre os Estados Unidos e os golpes militares no Brasil e na Argentina. **Nem Castelo Branco** foi aliado incondicional das políticas liberais dos organismos financeiros nem da política externa que Washington queria para a América Latina. Planejamento econômico, um projeto (frustrado) de reforma agrária e a **rejeição ao \"alinhamento automático\"** com Washington nos organismos multilaterais causaram **incerteza** no governo americano.\n\nA pergunta: que diretriz do Estado brasileiro o texto mostra?",
        "O Brasil se aproximou dos EUA, mas **não se submeteu automaticamente**: avaliava seus próprios interesses caso a caso. Isso é **pragmatismo**: alianças feitas conforme a conveniência, sem alinhamento incondicional. Resposta **A**.",
        {"B": "O texto não fala em busca de superioridade comercial sobre os EUA.",
         "C": "Não há defesa de igualdade entre os países do continente.",
         "D": "A integração regional não é mencionada.",
         "E": "Investimentos militares não são tema do texto."},
        "A expressão-chave é **\"rejeição ao alinhamento automático\"**: se não é automático, é negociado conforme os interesses, ou seja, **pragmático**.",
        [rec("mem65", "correta", "Memorize Vestibular"), rec("castelo", "analise"), rec("rel_int_br", "dica")],
        [cl(HIS, HISC, "Ditadura militar (1964-1985)", "Política externa do regime militar e relação com os EUA"),
         cl(HIS, ORG, "Geopolítica e conflitos entre os séculos XIX e XX", "Guerra Fria e pragmatismo diplomático na América Latina")],
        "**Objetivo:** identificar uma diretriz da política externa brasileira no regime militar.\n\n**O que facilita:** a expressão \"alinhamento automático\" aparece no texto.\n\n**O que dificulta:** muitos alunos aprendem que o governo Castelo Branco foi **alinhado** aos EUA (o que também é registrado por fontes como a Wikipédia); o texto mostra que, mesmo assim, havia limites e cálculos próprios. É uma questão sobre leitura de uma interpretação historiográfica.\n\n**Dados do INEP:** habilidade H9 (comparar o significado histórico-geográfico das organizações políticas e socioeconômicas em escala local, regional ou mundial); dificuldade mediana (cerca de 628 pontos). Segundo dados divulgados pela Memorize, cerca de 45% acertaram.",
        "Monte com a turma uma linha do tempo da política externa brasileira: Política Externa Independente (Jânio/Jango), Castelo Branco, \"Diplomacia da Prosperidade\", \"pragmatismo responsável\" (Geisel). Discuta como o pragmatismo aparece em diferentes governos.",
        "O pragmatismo continua sendo uma marca da diplomacia brasileira, que busca manter relações com os EUA, a China e outros blocos ao mesmo tempo, como no BRICS.",
        recp("castelo", "rel_int_br", "mem65"),
        (MEM.format(n=65), INEP)),
}

salvar(PROVA, F)
