#!/usr/bin/env python3
"""ENEM 2022, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 56 a 65."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_reaplicacao_D1_CD1"
SOC, GEO, HIS, FIL = "Sociologia", "Geografia", "História", "Filosofia"
SOCC = "Sociologia: conceitos e temas (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
FORM = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
EST = "Características e transformações das estruturas produtivas"
HISC = "História: períodos e historiografia (complemento)"
AMB = "Os domínios naturais e a relação do ser humano com o ambiente"
REL = "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo"
AS = "https://plataformaassaad.com.br/"
GAB = "https://www.educamaisbrasil.com.br/educacao/enem/estao-disponiveis-os-gabaritos-do-enem-ppl-e-da-reaplicacao-2022"

# URLs que apareceram nas buscas desta sessão (Plataforma Assaad, caderno azul do PPL 2022, dia 1)
URL = {n: f"questao-{n}-caderno-azul-do-enem-2022-ppl-dia-1/" for n in range(56, 66)}
URL[60] = "questao-60-caderno-azul-do-enem-2022-ppl-dia/"  # endereço publicado assim pelo site
for n, u in URL.items():
    novo(f"as{n}", f"Questão {n} do caderno azul do ENEM 2022 PPL (dia 1), resolução comentada (Plataforma Assaad)", AS + u, "comentario")


def fx(n):
    return (AS + URL[n], GAB)


F = {
    "56": mc(
        "Trecho de Jacques Rancière (*O ódio à democracia*): a história conheceu dois grandes títulos para governar: a **superioridade de nascimento** (filiação humana ou divina) e o **poder da riqueza**. As sociedades costumam ser governadas por uma **combinação** dos dois.\n\nA pergunta: nas democracias recentes, o que resulta dessa combinação?",
        "Mesmo com eleições, o poder tende a ficar com quem tem **família tradicional** (sobrenome, herança política) e **dinheiro** (que financia campanhas). O resultado é a presença de **oligarquias** (governo de poucos) nas **casas legislativas**, como dinastias políticas que se repetem por gerações. Resposta **C**.",
        {"A": "Burocracia diz respeito à administração técnica do Estado, não ao nascimento e à riqueza de quem governa.",
         "B": "A corrupção eleitoral pode acontecer, mas o texto fala de **títulos** de legitimidade (nascimento e riqueza), não de práticas ilegais.",
         "D": "Estruturas fiscais (impostos) não aparecem no texto.",
         "E": "Os partidos não são mencionados; a combinação de nascimento e riqueza reforça grupos e famílias, não siglas."},
        "Traduza a combinação \"nascimento + riqueza\" para a política atual: **poucas famílias ricas** que se mantêm no poder = oligarquia.",
        [rec("as56", "correta", "Plataforma Assaad")],
        [cl(FIL, FILC, "Filosofia política", "Rancière: nascimento e riqueza como títulos para governar"),
         cl(SOC, SOCC, "Poder, Estado e cidadania", "Oligarquias e dinastias políticas nas democracias atuais")],
        "**Objetivo:** relacionar uma reflexão filosófica sobre legitimidade do poder ao funcionamento das democracias.\n\n**O que facilita:** os dois títulos (nascimento e riqueza) remetem claramente a grupos privilegiados.\n\n**O que dificulta:** B atrai quem associa riqueza e política só à corrupção.\n\n**Dados do INEP:** habilidade H24 (relacionar cidadania e democracia na organização das sociedades); dificuldade mediana (cerca de 629 pontos).",
        "Peça que os alunos pesquisem, no site da Câmara dos Deputados ou da Assembleia do estado, parlamentares que são filhos ou netos de políticos. Discuta: isso é compatível com a ideia de democracia?",
        "Levantamentos jornalísticos mostram que muitos parlamentares brasileiros pertencem a famílias com tradição política, e o debate sobre financiamento de campanhas segue em pauta.",
        recp("as56"), fx(56)),
    "57": mc(
        "Dois trechos de *O povo brasileiro*, de Darcy Ribeiro. **Texto I**: o negócio do **açúcar** (no litoral) exigia capitais enormes, tinha poucos trabalhadores especializados entre senhores e escravizados e uma disciplina rígida, insuportável para o trabalhador livre. **Texto II**: a **pecuária** nos **sertões**, com pastos pobres e secas, moldou o homem e o gado (ambos \"ossudos e secos\"), que foram penetrando terra adentro até ocupar quase todo o sertão.\n\nA pergunta: que dicotomia Darcy Ribeiro destaca como condicionante?",
        "Os dois textos opõem duas formas de produzir em dois espaços: o **engenho de açúcar no litoral** (grandes capitais, escravidão, disciplina) e a **pecuária no interior** (sertão, expansão terra adentro, homem adaptado ao meio). A oposição é entre **litoral e interior na organização produtiva**. Resposta **B**.",
        {"A": "Manufatura e comércio não são o assunto; os textos tratam de açúcar e gado.",
         "C": "Nativos e reinóis (portugueses) não são contrapostos nos textos.",
         "D": "Engenho e pecuária são ambos atividades **rurais**; a oposição não é entre cidade e campo.",
         "E": "Safra e pousio (descanso da terra) não são mencionados."},
        "Quando dois textos descrevem atividades diferentes, pergunte **onde** cada uma acontece. Aqui: açúcar = litoral; gado = sertão.",
        [rec("as57", "correta", "Plataforma Assaad")],
        [cl(HIS, HISC, "Brasil Colônia", "Darcy Ribeiro: litoral açucareiro e sertão pastoril"),
         cl(HIS, EST, "Economia agro-exportadora brasileira", "Pecuária e interiorização da colonização")],
        "**Objetivo:** identificar registros de práticas de grupos sociais no espaço colonial.\n\n**O que facilita:** as palavras \"sertões\" e \"terra adentro\".\n\n**O que dificulta:** D atrai quem lê \"vilarejos\" como cidades e não percebe que as duas atividades são rurais.\n\n**Dados do INEP:** habilidade H11 (identificar registros de práticas de grupos sociais no tempo e no espaço); difícil (cerca de 713 pontos).",
        "Mostre um mapa do Brasil colonial com a faixa açucareira no litoral nordestino e os caminhos do gado pelo rio São Francisco. Peça que os alunos comparem trabalho, capital e paisagem nas duas regiões.",
        "O rio São Francisco, chamado de \"rio dos currais\" pela importância na expansão do gado, segue no centro de debates sobre transposição e uso da água no semiárido.",
        recp("as57"), fx(57)),
    "58": mc(
        "Texto do Ipea sobre **mobilidade urbana**: os deslocamentos de pessoas e mercadorias geram efeitos negativos (acidentes, poluição, congestionamentos), que afetam **especialmente os mais pobres, que moram longe das oportunidades urbanas**.\n\nA pergunta: o que se deve incentivar para minimizar esse problema?",
        "Se o problema é a distância entre onde os pobres moram e onde estão os empregos e serviços, a solução é **aproximar** moradia e oportunidades. Uma forma é a **ocupação de áreas subutilizadas** (terrenos vazios e prédios ociosos em regiões centrais), prevista no Estatuto da Cidade. Resposta **B**.",
        {"A": "Morar na periferia **aumenta** a distância e o problema.",
         "C": "Mais carros significam mais congestionamento e poluição.",
         "D": "Estacionamentos nas vias estimulam o carro e tiram espaço do transporte coletivo.",
         "E": "Concentrar empregos no centro aumenta os deslocamentos de quem mora longe."},
        "Identifique a **causa** apontada pelo texto (distância casa–trabalho) e escolha a alternativa que a **reduz**.",
        [rec("as58", "correta", "Plataforma Assaad")],
        [cl(GEO, FORM, "Vida urbana", "Mobilidade urbana e ocupação de vazios urbanos"),
         cl(GEO, "Geografia: conceitos e população (complemento)", "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Segregação socioespacial e distância das oportunidades")],
        "**Objetivo:** identificar estratégias de inclusão social no planejamento urbano.\n\n**O que facilita:** os distratores pioram claramente o problema.\n\n**O que dificulta:** \"áreas subutilizadas\" é um termo técnico que nem todos conhecem.\n\n**Dados do INEP:** habilidade H25 (identificar estratégias que promovam formas de inclusão social); fácil (cerca de 578 pontos).",
        "Peça que os alunos calculem quanto tempo passam no transporte por dia e por ano. Depois, localizem no mapa da cidade terrenos ou prédios vazios em áreas centrais e discutam o IPTU progressivo do Estatuto da Cidade.",
        "Programas de moradia em prédios vazios no centro de grandes cidades e a tarifa zero no transporte em vários municípios estão entre as propostas recentes de mobilidade e inclusão.",
        recp("as58"), fx(58)),
    "59": mc(
        "Texto de Guacira Louro e outras autoras: pensar o **corpo como produzido pela cultura** é um desafio, porque rompe com o olhar naturalista, e uma necessidade, porque mostra que **o corpo é histórico**: recebe **marcas diferentes em diferentes tempos, espaços, conjunturas econômicas, grupos sociais e étnicos**.\n\nA pergunta: a que valor contemporâneo esse entendimento do corpo corresponde?",
        "Se o corpo é marcado de formas diferentes conforme a época, o lugar, a classe e a etnia, então **não existe um único corpo \"natural\" e correto**: existem muitos. Esse reconhecimento corresponde ao valor da **diversidade**. Resposta **C**.",
        {"A": "O texto fala de grupos e contextos, não do indivíduo isolado.",
         "B": "Fraternidade (solidariedade) não é o tema.",
         "D": "Igualdade é importante, mas o texto destaca as **diferenças** entre os corpos, não o que eles têm de igual.",
         "E": "Liberdade não é o centro do argumento; o texto trata de como a cultura marca os corpos de formas diversas."},
        "\"Diferentes tempos, espaços, grupos\" = palavra-chave **diferença** → valor da **diversidade**.",
        [rec("as59", "correta", "Plataforma Assaad")],
        [cl(SOC, SOCC, "Cultura, identidade e alteridade", "O corpo como construção cultural e histórica"),
         cl(SOC, SOCC, "Gênero e sexualidade", "Desnaturalização do corpo e diversidade")],
        "**Objetivo:** relacionar uma concepção cultural do corpo a um valor contemporâneo.\n\n**O que facilita:** a enumeração de diferenças no fim do texto.\n\n**O que dificulta:** D (igualdade) atrai porque é um valor que aparece junto à diversidade nos debates.\n\n**Dados do INEP:** habilidade H11 (identificar registros de práticas de grupos sociais no tempo e no espaço); fácil (cerca de 564 pontos).",
        "Mostre imagens de padrões de beleza em épocas e culturas diferentes (pinturas renascentistas, fotos dos anos 1990, povos indígenas). Pergunte: o corpo \"bonito\" é natural ou cultural?",
        "Campanhas publicitárias com corpos diversos e o debate sobre filtros de beleza nas redes mostram como a ideia de \"corpo ideal\" muda com a cultura.",
        recp("as59"), fx(59)),
    "60": mc(
        "Trecho de Capistrano de Abreu sobre a ocupação da Amazônia no século XVIII: o povo se alimentava de **peixe fresco, pegado diariamente pelos múltiplos e engenhosos processos recebidos dos indígenas**, ou salgado (pirarucu, tainha, peixe-boi), e de tartaruga, mais abundante a oeste, onde a devastação tinha avançado menos.\n\nA pergunta: de que dependia a dieta dos moradores dos povoados?",
        "O texto diz que a pesca era feita por **processos recebidos dos indígenas**. A alimentação dependia da **utilização de técnicas nativas**. Resposta **B**.",
        {"A": "Não há menção a gado; a dieta era de peixe e tartaruga.",
         "C": "O transporte fluvial não é citado como base da alimentação.",
         "D": "Os alimentos citados vêm da pesca e da caça de tartarugas, não da extração de produtos florestais.",
         "E": "O texto não fala de trabalho escravo."},
        "Procure no texto **como** se obtinha o alimento: \"processos recebidos dos indígenas\".",
        [rec("as60", "correta", "Plataforma Assaad")],
        [cl(HIS, DIV, "História dos povos indígenas e a formação sócio-cultural brasileira", "Técnicas indígenas de pesca na Amazônia colonial"),
         cl(HIS, HISC, "Brasil Colônia", "Ocupação da Amazônia no século XVIII")],
        "**Objetivo:** reconhecer a contribuição indígena na vida colonial da Amazônia.\n\n**O que facilita:** a resposta está quase literal no texto.\n\n**O que dificulta:** praticamente nada; foi uma das questões mais fáceis da prova (faixa \"para não zerar\").\n\n**Dados do INEP:** habilidade H27 (analisar de maneira crítica as interações da sociedade com o meio físico, levando em consideração aspectos históricos e/ou geográficos); cerca de 451 pontos.",
        "Peça que os alunos pesquisem técnicas indígenas de pesca (timbó, arpão, cacuri) e palavras de origem indígena ligadas à pesca e aos peixes (pirarucu, piracema, tucunaré).",
        "O manejo comunitário do pirarucu no Amazonas, que une conhecimento tradicional e regras de pesca, ajudou a recuperar a espécie e é citado como exemplo de sustentabilidade.",
        recp("as60"), fx(60)),
    "61": mc(
        "**Texto I** (prefeitura de Barbalha, CE): a **Festa do Pau da Bandeira de Santo Antônio** une cultura e natureza; o caule de uma árvore é carregado nos ombros dos devotos e hasteado em frente à igreja, abrindo os festejos. O texto diz que **conhecer as áreas de floresta que fornecem o caule é fundamental para políticas de sustentabilidade da natureza e da tradição**. **Texto II**: foto do carregamento do tronco por uma multidão.\n\nA pergunta: a que a festa associa o patrimônio religioso?",
        "A festa depende de uma árvore retirada de uma área de mata. Para a tradição continuar, é preciso que haja **florestas** capazes de fornecer o tronco: a festa está ligada às **condições geoambientais** da região (vegetação, relevo, solo, clima da Chapada do Araripe). Resposta **D**.",
        {"A": "O texto não fala de biomas degradados; fala em sustentabilidade para evitar a degradação.",
         "B": "A árvore não vem de plantação agrícola; vem de áreas de floresta.",
         "C": "Retirar uma árvore é uma **intervenção** na mata; as áreas não são intocadas.",
         "E": "O clima é só um dos fatores; o texto fala das áreas de floresta como um todo (condições do meio)."},
        "Patrimônio que depende de um **recurso natural** (aqui, uma árvore) está ligado às **condições do ambiente** que fornece esse recurso.",
        [rec("as61", "correta", "Plataforma Assaad")],
        [cl(GEO, AMB, REL, "Festa do Pau da Bandeira de Barbalha: tradição religiosa e floresta"),
         cl(HIS, DIV, "Cultura Material e imaterial", "Patrimônio imaterial e sustentabilidade")],
        "**Objetivo:** analisar a interação entre uma prática cultural e o meio físico.\n\n**O que facilita:** o texto fala explicitamente em florestas e sustentabilidade.\n\n**O que dificulta:** \"geoambientais\" é termo técnico; C e E também falam de natureza e confundem.\n\n**Dados do INEP:** habilidade H27 (analisar de maneira crítica as interações da sociedade com o meio físico, levando em consideração aspectos históricos e/ou geográficos); difícil (cerca de 708 pontos).",
        "Mostre vídeos da festa e localize Barbalha no mapa (Cariri cearense, Chapada do Araripe). Discuta com a turma: como conciliar a tradição com a preservação da mata?",
        "Festas populares que usam recursos naturais, como o Pau da Bandeira, discutem regras de manejo com órgãos ambientais; o Cariri tem o Geopark Araripe, reconhecido pela UNESCO.",
        recp("as61"), fx(61)),
    "62": mc(
        "Trecho de Michel Foucault (*História da sexualidade I*): o velho poder soberano, simbolizado pelo **direito de matar**, passa a ser **recoberto pela administração dos corpos**. Aparecem, na política e na economia, os problemas de **natalidade, longevidade, saúde pública, habitação e migração**.\n\nA pergunta: em que se centra o novo tipo de gestão da sociedade?",
        "Foucault chama isso de **biopoder**: o Estado passa a **administrar a vida** da população por meio de estatísticas e cálculos (quantos nascem, quanto vivem, onde moram, como adoecem). É uma **ordenação calculista das vidas**. Resposta **A**.",
        {"B": "A exposição pública das punições (suplícios) é típica do **velho** poder soberano, que o texto diz estar sendo superado.",
         "C": "O texto não fala em distribuir riqueza de forma igual.",
         "D": "Migração é citada como problema a ser **administrado**, não como supressão de fronteiras.",
         "E": "Habitação aparece, mas a gestão abrange toda a vida da população, não só a distribuição espacial das classes."},
        "Em Foucault: **poder soberano** = \"fazer morrer\"; **biopoder** = \"fazer viver\", administrando natalidade, saúde, longevidade com números.",
        [rec("as62", "correta", "Plataforma Assaad")],
        [cl(FIL, FILC, "Filosofia contemporânea", "Foucault: do poder soberano ao biopoder"),
         cl(FIL, FILC, "Filosofia política", "Gestão estatística da população")],
        "**Objetivo:** comparar formas de organização do poder político em diferentes épocas.\n\n**O que facilita:** a lista de problemas (natalidade, saúde, habitação) remete à administração da população.\n\n**O que dificulta:** o vocabulário do texto e das alternativas; B atrai quem conhece Foucault só por *Vigiar e punir*.\n\n**Dados do INEP:** habilidade H9 (comparar o significado histórico-geográfico das organizações políticas e socioeconômicas em escala local, regional ou mundial); dificuldade mediana (cerca de 650 pontos).",
        "Peça que os alunos listem dados que o Estado coleta sobre eles (certidão de nascimento, vacinas, Censo, CPF). Discuta: para que servem? Isso é cuidado, controle ou os dois?",
        "Na pandemia de covid-19, as estatísticas de casos, vacinação e mortes mostraram em escala mundial o que Foucault chamou de gestão da vida da população.",
        recp("as62"), fx(62)),
    "63": mc(
        "Trecho de *O príncipe*, de Maquiavel: ao príncipe não é necessário ter todas as qualidades, mas **parecer tê-las**. Se as tiver e usar sempre, serão danosas; se parecer tê-las, serão úteis. Deve parecer clemente, fiel, humano, íntegro, religioso, e sê-lo, mas **com o ânimo disposto a, quando necessário, não o ser**.\n\nA pergunta: o que exige a conquista e a conservação do poder?",
        "Para Maquiavel, o governante deve saber **agir conforme a necessidade**: ser bom quando for útil e deixar de ser quando o poder estiver em risco. Isso é **flexibilidade moral**. Resposta **A**.",
        {"B": "Maquiavel separa política e moral cristã; ele não propõe retomar valores cristãos.",
         "C": "O texto não fala em consultar os cidadãos.",
         "D": "O imperativo categórico é de Kant (agir sempre por um dever universal), o oposto da flexibilidade de Maquiavel.",
         "E": "A liberdade do príncipe é limitada pela **necessidade** e pela manutenção do poder; não é incondicional."},
        "Em Maquiavel, guarde: **parecer** é mais importante que **ser**; a ação depende da **necessidade** (o que mantém o poder).",
        [rec("as63", "correta", "Plataforma Assaad")],
        [cl(FIL, FILC, "Filosofia moderna", "Maquiavel: parecer virtuoso e flexibilidade moral"),
         cl(FIL, FILC, "Filosofia política", "Separação entre política e moral em O príncipe")],
        "**Objetivo:** interpretar um texto clássico de filosofia política.\n\n**O que facilita:** a ideia de \"não o ser, quando necessário\" está explícita.\n\n**O que dificulta:** D exige saber que o imperativo categórico é kantiano.\n\n**Dados do INEP:** habilidade H1 (interpretar historicamente e/ou geograficamente fontes documentais acerca de aspectos da cultura); facílima (cerca de 510 pontos).",
        "Debata com a turma: um político deve sempre dizer a verdade? Compare a resposta de Maquiavel com a de Kant. Use exemplos de marketing político atual (imagem pública × decisões).",
        "O uso de assessorias de imagem e redes sociais para construir a aparência de líderes políticos é frequentemente comparado ao conselho de Maquiavel de \"parecer ter\" virtudes.",
        recp("as63"), fx(63)),
    "64": mc(
        "Texto de Cristina Wolff sobre mulheres na luta armada no Cone Sul (1968-1985). Houve certa \"influência\" do feminismo na admissão de mulheres nas organizações de esquerda, onde participaram, foram presas, torturadas e desaparecidas. Mas, pelos relatos, a **\"consciência feminista\" só veio depois**: o contato com o feminismo no **exílio** ou após **1975** (Ano Internacional da Mulher, da ONU) **deu palavras** para expressar o que antes era um sentimento difuso diante do que viviam no cotidiano.\n\nA pergunta: o que a reflexão feminista proporcionou a essas mulheres?",
        "O feminismo chegou **depois** da militância e permitiu que elas **reinterpretassem** o que tinham vivido (por exemplo, discriminações dentro das próprias organizações). Ou seja, houve uma **ressignificação da memória sobre o engajamento político**. Resposta **D**.",
        {"A": "O feminismo deu nome às demandas delas, não as desvalorizou.",
         "B": "O texto não trata de violência doméstica; trata da experiência na guerrilha.",
         "C": "A consciência feminista veio **depois**; não enfraqueceu a atuação.",
         "E": "Não há menção a limitar a participação de trabalhadoras."},
        "Repare no **tempo** do texto: a consciência veio \"num momento posterior\" e deu \"palavras para expressar\" o passado. Isso é reinterpretar a memória.",
        [rec("as64", "correta", "Plataforma Assaad")],
        [cl(HIS, HISC, "Ditadura militar (1964-1985)", "Mulheres na luta armada e consciência feminista posterior"),
         cl(SOC, SOCC, "Gênero e sexualidade", "Feminismo, exílio e memória da militância")],
        "**Objetivo:** analisar como a luta feminista mudou a leitura de experiências políticas.\n\n**O que facilita:** a expressão \"momento posterior\".\n\n**O que dificulta:** o texto é longo e acadêmico; B e C atraem quem lê só as palavras \"feminismo\" e \"subversivos\".\n\n**Dados do INEP:** habilidade H22 (analisar as lutas sociais e conquistas obtidas no que se refere às mudanças nas legislações ou nas políticas públicas); difícil (cerca de 670 pontos).",
        "Leia com a turma trechos de depoimentos de ex-militantes à Comissão Nacional da Verdade. Peça que os alunos identifiquem como elas descrevem hoje o que viveram e que palavras usam.",
        "Relatos de mulheres presas na ditadura, reunidos pela Comissão Nacional da Verdade e em livros e filmes, seguem ampliando a memória sobre o período.",
        recp("as64"), fx(64)),
    "65": mc(
        "Texto sobre a ocupação de Minas Gerais: regiões **onde não foram encontrados metais preciosos em quantidade significativa** foram ocupadas **mais lentamente** nos séculos XVIII e XIX. É o caso da **Zona da Mata**, no sudeste da capitania, coberta por densa Mata Atlântica.\n\nA pergunta: que aspecto natural determinou a velocidade de ocupação?",
        "O texto liga a ocupação rápida à presença de **ouro e diamantes** e a lenta à ausência deles. O aspecto natural decisivo foram os **recursos minerais**. Resposta **B**.",
        {"A": "O clima não é mencionado.",
         "C": "Os rios não são mencionados como fator.",
         "D": "A Mata Atlântica aparece como cobertura da Zona da Mata, mas o texto explica a lentidão pela falta de metais, não pela biodiversidade.",
         "E": "O tipo de solo não é mencionado."},
        "Ache a **relação de causa** no texto: \"onde não foram encontrados metais preciosos\" → \"ocupadas de forma mais lenta\".",
        [rec("as65", "correta", "Plataforma Assaad")],
        [cl(GEO, AMB, REL, "Mineração e ritmo de ocupação de Minas Gerais"),
         cl(HIS, HISC, "Brasil Colônia", "Zona da Mata mineira e ocupação nos séculos XVIII e XIX")],
        "**Objetivo:** reconhecer a função dos recursos naturais na ocupação do território.\n\n**O que facilita:** a relação está explícita no texto.\n\n**O que dificulta:** D atrai pela menção à Mata Atlântica.\n\n**Dados do INEP:** habilidade H29 (reconhecer a função dos recursos naturais na produção do espaço geográfico, relacionando-os com as mudanças provocadas pelas ações humanas); facílima (cerca de 503 pontos).",
        "Mostre um mapa de Minas Gerais com as cidades históricas do ouro (Ouro Preto, Mariana, Diamantina) e a Zona da Mata. Pergunte quando cada região cresceu e por quê (ouro no século XVIII, café no século XIX).",
        "A mineração continua moldando Minas Gerais, e os rompimentos das barragens de Mariana (2015) e Brumadinho (2019) colocaram em debate o custo ambiental da atividade.",
        recp("as65"), fx(65)),
}

salvar(PROVA, F)
