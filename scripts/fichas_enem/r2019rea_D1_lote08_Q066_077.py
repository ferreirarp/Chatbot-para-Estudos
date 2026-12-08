#!/usr/bin/env python3
"""ENEM 2019, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 66 a 77 (Ciências Humanas).

Cada resposta foi conferida por dois caminhos (regra 8) e bate com o gabarito oficial. As resoluções
publicadas (Plataforma Assaad e/ou Projeto Agatha) foram localizadas depois, em resultados de busca, e
estão registradas em r2019rea_D1_comum.py.
"""
from base import cl, mc, rec, recp, salvar
from r2019rea_D1_comum import (DIV, EST, FIL, FILC, GEO, GEOC, HIS, HISC, ORG, PROVA, SOC, SOCC, ag, inep, pa)

COM = ("\n\n**Resolução publicada:** há resolução comentada desta questão nos recursos; "
       "a resposta desta ficha foi conferida aqui por dois caminhos (eliminação das alternativas e leitura direta do texto) e coincide com o gabarito oficial.")

k67, u67 = pa("67", "feminismo e descentramento do sujeito")
k68, u68 = pa("68", "conhecimento falível e provisório")
k69, u69 = pa("69", "o debate político após a abdicação de D. Pedro I")
k70, u70 = pa("70", "a Revolução Farroupilha")
k71, u71 = pa("71", "diversidade gastronômica e etnocentrismo")
k72, u72 = pa("72", "Morin: a lógica das máquinas")
k73, u73 = pa("73", "Mia Couto e a epistemologia científica")
k74, u74 = pa("74", "centros de decisão e desconcentração produtiva")
k75, u75 = pa("75", "Harvey: do fordismo à estética pós-moderna")
k76, u76 = pa("76", "\"A cidade\", de Chico Science & Nação Zumbi")
k77, u77 = pa("77", "habitação de luxo em Paris e especulação imobiliária")
a66, v66 = ag("66", "fantasmas e cultura cristã medieval")
a67, v67 = ag("67", "feminismo e descentramento do sujeito")
a68, v68 = ag("68", "conhecimento falível e provisório")
a69, v69 = ag("69", "o debate político após a abdicação de D. Pedro I")
a71, v71 = ag("71", "diversidade gastronômica e etnocentrismo")
a73, v73 = ag("73", "Mia Couto e a epistemologia científica")
a75, v75 = ag("75", "Harvey: do fordismo à estética pós-moderna")

F = {
    "66": mc(
        "Texto de Jean-Claude Schmitt (*Os vivos e os mortos na sociedade medieval*): a quase ausência de fantasmas na Bíblia favoreceu a **rejeição dos fantasmas pela cultura cristã**. Os Evangelhos mostram **reticência quanto ao culto dos mortos**: \"Deixa os mortos sepultar os mortos\"; \"Deus não é Deus dos mortos, mas dos vivos\". Jesus ressuscita mortos, mas isso não é o retorno de um fantasma: prefigura a ressurreição de Cristo e a **ressurreição universal** no fim dos tempos.\n\nA pergunta: para que a representação da morte ganhou novos significados no cristianismo?",
        "O culto aos mortos e a crença em fantasmas eram comuns nas religiões pagãs (politeístas) do mundo antigo. Ao rejeitar esse culto e reinterpretar a volta dos mortos como **ressurreição**, o cristianismo buscava **evitar a expressão de antigas crenças politeístas**. Resposta **B**.",
        {"A": "O cristianismo manteve ritos funerários (enterro, orações); o texto fala de reticência ao **culto** dos mortos, não de acabar com os funerais.",
         "C": "O texto não fala de exorcismo nem de infiéis.",
         "D": "Demônios não são mencionados; o assunto são fantasmas e mortos.",
         "E": "É o oposto: o cristianismo rejeitava o contato com os mortos."},
        "Pense: antes do cristianismo, quem cultuava os mortos e acreditava em fantasmas? Por que uma nova religião quereria se afastar disso?",
        [rec(a66, "correta", "Projeto Agatha")],
        [cl(HIS, HISC, "Idade Média", "Cristianismo medieval, culto dos mortos e rejeição dos fantasmas"),
         cl(HIS, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Ressignificação cristã da morte e da ressurreição")],
        "**Objetivo:** compreender a reinterpretação cristã da morte em oposição a crenças anteriores.\n\n**O que facilita:** as citações bíblicas são claras quanto à recusa do culto aos mortos.\n\n**O que dificulta:** o texto não usa a palavra \"politeísmo\"; é preciso inferir que o culto aos mortos e os fantasmas vinham das tradições pagãs.\n\n" + inep("H11", "mediana", 676) + COM,
        "Compare o culto aos antepassados em Roma (os *manes* e *lares*) com a visão cristã da ressurreição, e discuta o Dia de Finados como reinterpretação.",
        "Festas como o Dia de Finados e o Halloween mostram como tradições antigas sobre os mortos foram reinterpretadas pelo cristianismo e pela cultura de massa.",
        recp(a66),
        (v66,)),
    "67": mc(
        "Texto de Stuart Hall (*A identidade cultural na pós-modernidade*): o **feminismo** contribuiu para o descentramento do sujeito; questionou a distinção entre \"dentro\" e \"fora\", **\"privado\" e \"público\"**. Seu lema era **\"o pessoal é político\"**, abrindo para a contestação política arenas novas: **a família, a sexualidade, a divisão doméstica do trabalho**.\n\nA pergunta: como a atuação desse movimento contribui para transformar as relações humanas?",
        "Ao levar para o debate político a família, a sexualidade e a divisão do trabalho doméstico, o feminismo questiona como essas instituições funcionam e propõe mudá-las: ele **redefine a dinâmica das instituições sociais**. Resposta **E**.",
        {"A": "O feminismo busca ampliar direitos, não subverter direitos de outros grupos.",
         "B": "O texto não fala da relação entre classe dominante e Estado.",
         "C": "O movimento não constrói segregação; questiona desigualdades.",
         "D": "O feminismo amplia, e não limita, a inclusão de grupos marginalizados."},
        "\"O pessoal é político\": se a família e a divisão das tarefas domésticas viram tema político, o que acontece com essas instituições?",
        [rec(k67, "correta", "Plataforma Assaad"), rec(a67, "analise", "Projeto Agatha")],
        [cl(SOC, SOCC, "Gênero e sexualidade", "Feminismo: o pessoal é político"),
         cl(SOC, SOCC, "Movimentos sociais", "Movimentos sociais e transformação das instituições")],
        "**Objetivo:** compreender o impacto do feminismo sobre as instituições sociais.\n\n**O que facilita:** os distratores atribuem ao movimento efeitos negativos e contraditórios.\n\n**O que dificulta:** a alternativa correta é abstrata (\"dinâmica das instituições\"), exigindo ligar família e trabalho doméstico a \"instituições sociais\".\n\n" + inep("H13", "mediana", 621) + COM,
        "Peça que os alunos pesquisem dados do IBGE sobre horas dedicadas ao trabalho doméstico por homens e mulheres e discutam o lema \"o pessoal é político\".",
        "A tese \"o pessoal é político\" aparece em debates atuais sobre divisão do trabalho doméstico, licença-paternidade e violência doméstica.",
        recp(k67, a67),
        (u67, v67,)),
    "68": mc(
        "Texto de J. F. Almeida: o conhecimento é sempre **aproximado, falível e suscetível de contínuas correções**; uma justificação parece boa até aparecer um conhecimento melhor. O que define a ciência **não é a ilusória obtenção de verdades definitivas**, mas o uso de instrumentos que o campo científico forjou. Conhecimentos superados não viram \"não ciência\", apenas ciência historicamente ultrapassada.\n\nA pergunta: que visão do senso comum o texto desmistifica?",
        "O senso comum costuma ver a ciência como um conjunto de verdades prontas e definitivas. O texto diz o contrário: ela é falível e sempre corrigível. A visão desmistificada é a da ciência como **conjunto de teorias imutáveis**. Resposta **A**.",
        {"B": "O texto não discute consenso entre áreas diferentes.",
         "C": "Não há tema de teses antagônicas convivendo; há substituição de conhecimentos por outros melhores.",
         "D": "Interdisciplinaridade não é mencionada.",
         "E": "O texto não opõe saberes empíricos a outros; fala da provisoriedade de todo conhecimento científico."},
        "Encontre a expressão que o texto chama de \"ilusória\": **verdades definitivas**.",
        [rec(k68, "correta", "Plataforma Assaad"), rec(a68, "analise", "Projeto Agatha")],
        [cl(FIL, FILC, "Filosofia da ciência", "Falibilismo: a ciência como conhecimento provisório"),
         cl(SOC, SOCC, "Ciência, tecnologia e sociedade", "Senso comum e epistemologia das ciências")],
        "**Objetivo:** reconhecer a concepção falibilista de ciência.\n\n**O que facilita:** o texto nega explicitamente as \"verdades definitivas\".\n\n**O que dificulta:** E pode confundir quem associa ciência a empirismo.\n\n" + inep("H14", "mediana", 625) + COM,
        "Use exemplos de teorias superadas (modelo atômico de Dalton, geocentrismo) para mostrar que conhecimento ultrapassado continua fazendo parte da história da ciência.",
        "A revisão de recomendações científicas durante a pandemia de covid-19 mostrou ao público o caráter provisório e corrigível do conhecimento científico.",
        recp(k68, a68),
        (u68, v68,)),
    "69": mc(
        "Texto de Mattos e Gonçalves (*O Império da boa sociedade*): após a abdicação de D. Pedro I, uns viam uma revolução e sonhavam com a **república**; outros queriam respeitar a Constituição e **consolidar a monarquia**; uns defendiam monarquia **centralizada**, outros uma organização **federativa**; uns queriam **Executivo forte**, outros amplas prerrogativas para a **Câmara dos Deputados**.\n\nA pergunta: que característica política do período regencial esse cenário revela?",
        "O texto enumera projetos opostos sobre a forma de governo (república ou monarquia), a organização do território (centralização ou federação) e a divisão de poderes (Executivo ou Legislativo). Nada estava decidido: havia **indefinição das bases institucionais** do Estado. Resposta **C**.",
        {"A": "O parlamentarismo só se instala no Segundo Reinado (1847).",
         "B": "Não houve consultas populares; os debates eram entre grupos da elite.",
         "D": "O texto mostra até a proposta de **ampliar** os poderes da Câmara.",
         "E": "O texto trata de projetos políticos, não de disputas eleitorais radicalizadas."},
        "Conte quantas oposições o texto apresenta (\"uns... outros...\"). O que isso diz sobre o Estado da época?",
        [rec(k69, "correta", "Plataforma Assaad"), rec(a69, "analise", "Projeto Agatha")],
        [cl(HIS, ORG, "Grupos sociais em conflito no Brasil imperial e a construção da nação", "Período regencial e disputa de projetos políticos"),
         cl(HIS, HISC, "Brasil Império", "Regência: república, federação e centralização")],
        "**Objetivo:** caracterizar o período regencial como momento de indefinição institucional.\n\n**O que facilita:** a estrutura do texto em pares de opostos.\n\n**O que dificulta:** A pode atrair quem confunde a Regência com o parlamentarismo do Segundo Reinado.\n\n" + inep("H15", "mediana", 674) + COM,
        "Monte um quadro com liberais moderados, exaltados e restauradores, e associe cada grupo às propostas do texto; depois relacione com o Ato Adicional (1834) e o Regresso (1840).",
        "Debates sobre federalismo, centralização e equilíbrio entre os Poderes continuam presentes na política brasileira.",
        recp(k69, a69),
        (u69, v69,)),
    "70": mc(
        "Texto de Sandra Pesavento: a Regência enfrentou rebeliões provinciais (Cabanagem, Balaiada, Sabinada) contra o centralismo da Corte. Mas a **Revolução Farroupilha** era a mais preocupante, \"não só pela sua longa duração como pela sua **situação fronteiriça** da província do Rio Grande, tradicionalmente a garantidora dos limites e dos interesses [...] **do Prata**\".\n\nA pergunta: que característica regional tornava essa revolta mais preocupante?",
        "O texto aponta duas razões, e a característica **regional** é a posição de fronteira do Rio Grande do Sul, ligada aos interesses do Império na região do Prata: uma **localização geográfica estratégica**. Resposta **E**.",
        {"A": "Os farrapos tinham forças próprias, mas o texto não aponta autonomia bélica como motivo.",
         "B": "Coesão ideológica não é citada; o texto fala de duração e fronteira.",
         "C": "Os líderes farrapos eram de oposição ao governo central, não situacionistas.",
         "D": "A economia do charque era voltada ao mercado interno; o texto não fala de exportação."},
        "Procure a palavra **fronteiriça** no texto. Por que uma revolta na fronteira preocupa mais o governo?",
        [rec(k70, "correta", "Plataforma Assaad")],
        [cl(HIS, ORG, "Grupos sociais em conflito no Brasil imperial e a construção da nação", "Revolução Farroupilha e a fronteira do Prata"),
         cl(HIS, HISC, "Brasil Império", "Rebeliões regenciais")],
        "**Objetivo:** identificar o fator geopolítico que tornava a Farroupilha mais perigosa.\n\n**O que facilita:** a palavra \"fronteiriça\" está no texto.\n\n**O que dificulta:** D atrai quem lembra da importância econômica do charque, mas o texto não fala disso.\n\n" + inep("H15", "mediana", 633) + COM,
        "Localize no mapa o Rio Grande do Sul, o Uruguai e a Argentina e discuta o risco de separação de uma província de fronteira.",
        "A Semana Farroupilha (20 de setembro) mantém viva a memória da revolta no Rio Grande do Sul.",
        recp(k70),
        (u70,)),
    "71": mc(
        "Texto de Roque Laraia (*Cultura: um conceito antropológico*): a diversidade gastronômica é muitas vezes usada para **classificações depreciativas**: os americanos chamavam os franceses de \"comedores de rãs\"; os kaapor chamam os timbiras de \"comedores de cobra\"; \"potiguara\" pode significar \"comedores de camarão\". As pessoas se chocam também com o modo de comer: quem usa garfo estranha os palitos dos japoneses e o uso das mãos.\n\nA pergunta: qual é a causa desse processo de estranhamento?",
        "Cada grupo usa seus próprios costumes como medida para julgar os outros e os considera estranhos ou inferiores. Isso é **etnocentrismo**, e o texto mostra que ele se repete entre povos diferentes (americanos, indígenas, brasileiros): é **etnocentrismo recorrente entre populações**. Resposta **B**.",
        {"A": "Reconhecimento mútuo seria o oposto: aceitar a cultura do outro.",
         "C": "Os exemplos não envolvem zonas de conflito armado.",
         "D": "\"Estado de natureza\" é conceito de filosofia política (Hobbes); não explica o estranhamento cultural.",
         "E": "Os exemplos vêm de épocas e povos diversos, inclusive indígenas; não é fenômeno da modernidade."},
        "Quando julgamos o costume dos outros a partir dos **nossos**, que conceito da Antropologia estamos aplicando?",
        [rec(k71, "correta", "Plataforma Assaad"), rec(a71, "analise", "Projeto Agatha")],
        [cl(SOC, SOCC, "Cultura, identidade e alteridade", "Etnocentrismo e hábitos alimentares"),
         cl(SOC, DIV, "Cultura Material e imaterial", "Diversidade cultural e estranhamento")],
        "**Objetivo:** reconhecer o etnocentrismo como causa do estranhamento cultural.\n\n**O que facilita:** os exemplos são claros e variados.\n\n**O que dificulta:** quase nada; questão fácil.\n\n" + inep("H15", "fácil", 540) + COM,
        "Peça que os alunos listem comidas de outras regiões ou países que \"estranham\" e discutam por que o estranhamento não justifica desprezo.",
        "Comentários preconceituosos sobre comidas regionais e estrangeiras nas redes sociais são exemplos atuais de etnocentrismo.",
        recp(k71, a71),
        (u71, v71,)),
    "72": mc(
        "Texto de Edgar Morin (*O método 5*): o espírito humano controla máquinas cada vez mais potentes, mas **a lógica dessas máquinas controla cada vez mais o espírito** de cientistas, sociólogos e políticos, que, obedecendo à **soberania do cálculo**, ignoram o que não é quantificável (sentimentos, sofrimentos, alegrias). Essa lógica se espalha por todos os setores da vida.\n\nA pergunta: no contexto atual, a que se aplica essa crítica?",
        "Morin critica a submissão do pensamento humano à lógica das máquinas e do cálculo, que despreza o que não pode ser medido. No mundo atual, isso corresponde à **valorização do paradigma tecnológico** (técnico-quantitativo) como modelo para tudo. Resposta **D**.",
        {"A": "O texto aponta o contrário: o que é humano (sentimentos) é ignorado.",
         "B": "O texto não trata da distribuição do poder econômico.",
         "C": "O mercado consumidor não é tema do trecho.",
         "E": "Não se fala de simplificação do trabalho, e sim do predomínio da lógica do cálculo."},
        "Quem controla quem no texto? Primeiro o homem controla a máquina; depois a **lógica da máquina** controla o homem.",
        [rec(k72, "correta", "Plataforma Assaad")],
        [cl(SOC, SOCC, "Ciência, tecnologia e sociedade", "Morin: crítica à soberania do cálculo"),
         cl(FIL, FILC, "Filosofia contemporânea", "Razão técnica e desumanização")],
        "**Objetivo:** relacionar a crítica de Morin ao predomínio da técnica.\n\n**O que facilita:** o texto é explícito sobre a lógica das máquinas.\n\n**O que dificulta:** E pode atrair quem pensa em automação, mas o texto fala de pensamento, não de trabalho.\n\n" + inep("H16", "fácil", 556) + COM,
        "Discuta exemplos de decisões tomadas só por números (metas, rankings, algoritmos) e o que eles deixam de fora.",
        "O uso de algoritmos e inteligência artificial para decidir crédito, contratações e conteúdo das redes reacende a crítica de Morin.",
        recp(k72),
        (u72,)),
    "73": mc(
        "Trecho de **Mia Couto** (*Interinvenções*): parte da formação científica age como uma \"polícia de fronteiras\", revistando os pensamentos \"de contrabando\" que vêm de outras sabedorias; só passam os de \"carimbada cientificidade\". A biologia é um modo maravilhoso de **emigrarmos de nós**, de transitarmos para as lógicas de outros seres, de nos **descentrarmos**: aprendemos que **não somos o centro da vida nem o topo da evolução**.\n\nA pergunta: o que caracteriza essa visão poética da epistemologia científica?",
        "Para Mia Couto, a biologia nos ensina a sair do nosso ponto de vista e entender outros seres: o ser humano não é o centro da vida. Isso é a **compreensão da realidade com base em uma perspectiva não antropocêntrica**. Resposta **E**.",
        {"A": "Não há proposta de formalismo linguístico; o texto é poético e crítico.",
         "B": "O autor critica a exclusão de outros saberes, mas não funda uma abordagem relativista.",
         "C": "O texto não é antiacadêmico; ele elogia a biologia.",
         "D": "O autor não adota ceticismo; afirma algo que aprendemos com a biologia."},
        "A última frase resume a ideia: \"não somos **o centro da vida**\". Que palavra nomeia a visão que coloca o ser humano no centro?",
        [rec(k73, "correta", "Plataforma Assaad"), rec(a73, "analise", "Projeto Agatha")],
        [cl(FIL, FILC, "Filosofia da ciência", "Mia Couto: ciência e descentramento do humano"),
         cl(FIL, FILC, "Teoria do conhecimento", "Crítica ao antropocentrismo")],
        "**Objetivo:** reconhecer a perspectiva não antropocêntrica do texto.\n\n**O que facilita:** a última frase é explícita.\n\n**O que dificulta:** as alternativas usam termos técnicos de filosofia (formalismo, relativismo, ceticismo) que podem intimidar.\n\n" + inep("H23", "fácil", 588) + COM,
        "Relacione o texto à teoria da evolução de Darwin e ao debate sobre direitos dos animais e da natureza.",
        "Debates sobre os \"direitos da natureza\" (reconhecidos em constituições como a do Equador) dialogam com a perspectiva não antropocêntrica.",
        recp(k73, a73),
        (u73, v73,)),
    "74": mc(
        "Texto de C. A. G. Egler: embora os **centros de decisão** continuem concentrados nas cidades mundiais, **as atividades produtivas podem ser desconcentradas**, desde que haja **conexões fáceis** entre as unidades produtivas e os centros de gestão e exista **trabalho qualificado** e base técnica adequada.\n\nA pergunta: que fator motiva essa mudança nas atividades produtivas?",
        "O texto põe duas condições para desconcentrar a produção: **conexões fáceis** (transportes e comunicações, isto é, infraestrutura logística) e **trabalho qualificado e base técnica** (serviços especializados). A alternativa que reúne isso é a **oferta suficiente de infraestruturas logísticas e serviços especializados**. Resposta **E**.",
        {"A": "Taxas aduaneiras e cambiais não são citadas no texto.",
         "B": "Serviços bancários não aparecem como condição.",
         "C": "Planejamento familiar não tem relação com o tema.",
         "D": "Normas jurídicas não são mencionadas."},
        "Liste as **condições** que o texto põe depois da expressão \"desde que\".",
        [rec(k74, "correta", "Plataforma Assaad")],
        [cl(GEO, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Desconcentração industrial e infraestrutura logística"),
         cl(GEO, EST, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Localização industrial e mão de obra qualificada")],
        "**Objetivo:** identificar os fatores da desconcentração produtiva.\n\n**O que facilita:** as condições estão explícitas após \"desde que\".\n\n**O que dificulta:** quase nada; os distratores trazem fatores ausentes do texto.\n\n" + inep("H17", "fácil", 588) + COM,
        "Use o exemplo da saída de indústrias da Grande São Paulo para o interior e outros estados e discuta o papel das rodovias e da mão de obra.",
        "A instalação de centros logísticos e fábricas ao longo de rodovias e perto de portos segue o mesmo raciocínio do texto.",
        recp(k74),
        (u74,)),
    "75": mc(
        "Trecho de David Harvey (*Condição pós-moderna*): a estética relativamente estável do **modernismo fordista** cedeu lugar ao fermento, à instabilidade e às qualidades fugidias de uma **estética pós-moderna** que celebra a diferença, a **efemeridade**, o espetáculo, a **moda** e a mercadificação de formas culturais.\n\nA pergunta: como essas transformações estéticas impactam a produção de bens?",
        "Se o consumo passa a valorizar o efêmero, a moda e a novidade, os produtos ficam \"velhos\" depressa e as empresas precisam lançar novidades o tempo todo: **redução do tempo de vida dos produtos, acompanhada da crescente inovação**. Resposta **C**.",
        {"A": "A produção pós-fordista (flexível) reduz o peso das grandes linhas de montagem e do emprego fabril.",
         "B": "A produção flexível busca reduzir custos, não ampliá-los.",
         "D": "A logística ganha importância (produção *just in time*), não perde.",
         "E": "A produção flexível diminui os estoques (*just in time*), em vez de expandi-los."},
        "\"Efemeridade\" e \"moda\" significam que as coisas **duram pouco**. O que isso faz com os produtos?",
        [rec(k75, "correta", "Plataforma Assaad"), rec(a75, "analise", "Projeto Agatha")],
        [cl(GEO, EST, "Diferentes formas de organização da produção", "Do fordismo à acumulação flexível: obsolescência e inovação"),
         cl(SOC, SOCC, "Indústria cultural e meios de comunicação", "Estética pós-moderna e consumo")],
        "**Objetivo:** relacionar a estética pós-moderna às mudanças na produção.\n\n**O que facilita:** as palavras \"efemeridade\" e \"moda\".\n\n**O que dificulta:** A, D e E exigem conhecer as características da produção flexível (estoques baixos, logística, menos emprego fabril).\n\n" + inep("H17", "mediana", 627) + COM,
        "Compare o Ford Modelo T (mesmo modelo por anos) com o lançamento anual de celulares e discuta obsolescência programada e percebida.",
        "A *fast fashion* e o lançamento anual de eletrônicos são exemplos atuais, com debates sobre lixo eletrônico e direito ao reparo.",
        recp(k75, a75),
        (u75, v75,)),
    "76": mc(
        "Trecho da canção **\"A cidade\"**, de Chico Science & Nação Zumbi (1994): \"E a situação sempre mais ou menos, / **Sempre uns com mais e outros com menos.** / A cidade não para, a cidade só cresce / **O de cima sobe e o de baixo desce.**\"\n\nA pergunta: que questão dos centros urbanos brasileiros a letra destaca?",
        "\"Uns com mais e outros com menos\" e \"o de cima sobe e o de baixo desce\" falam de ricos ficando mais ricos e pobres mais pobres, mesmo com a cidade crescendo: a **desigualdade da distribuição de renda**. Resposta **E**.",
        {"A": "A letra não fala de transporte.",
         "B": "A cidade \"não para, só cresce\": não há estagnação.",
         "C": "Natalidade não é mencionada.",
         "D": "Criminalidade não aparece no trecho."},
        "\"Uns com **mais** e outros com **menos**\": mais e menos de quê?",
        [rec(k76, "correta", "Plataforma Assaad")],
        [cl(GEO, ORG, "Vida urbana", "Desigualdade de renda nas cidades em Chico Science"),
         cl(SOC, SOCC, "Desigualdade e estratificação social", "Crescimento urbano e concentração de renda")],
        "**Objetivo:** relacionar a letra à desigualdade de renda urbana.\n\n**O que facilita:** os versos são diretos.\n\n**O que dificulta:** quase nada; foi a questão mais fácil do caderno pela escala do INEP.\n\n" + inep("H18", "para não zerar", 417) + COM,
        "Ouça a canção e apresente o movimento manguebeat do Recife; relacione com dados de desigualdade (índice de Gini) das capitais.",
        "O Brasil segue entre os países mais desiguais do mundo segundo o índice de Gini, e a desigualdade é visível na paisagem das grandes cidades.",
        recp(k76),
        (u76,)),
    "77": mc(
        "Texto de A. R. Santos sobre a habitação de luxo em Paris: o consumo da habitação, sobretudo a dotada de **atributos especiais** no espaço urbano, ajuda a entender o fenômeno, pois **certas áreas tornam-se alvo de operações comerciais de prestígio**, com produção ou renovação de construções, diferentemente de outras partes da cidade com **menor infraestrutura**.\n\nA pergunta: como se denomina o processo descrito?",
        "Quando o mercado imobiliário investe em certas áreas valorizadas, renovando-as e elevando seus preços, enquanto outras ficam sem investimento, ocorre a **especulação imobiliária**. Resposta **D**.",
        {"A": "Escala cartográfica é a relação entre o tamanho no mapa e o real.",
         "B": "Conurbação é a junção física de cidades vizinhas.",
         "C": "Território nacional é a área sob soberania de um Estado.",
         "E": "O texto trata de espaço construído e valorizado, não de paisagem natural."},
        "\"Operações comerciais de prestígio\" com imóveis em áreas escolhidas: que processo do mercado imobiliário é esse?",
        [rec(k77, "correta", "Plataforma Assaad")],
        [cl(GEO, ORG, "Vida urbana", "Especulação imobiliária e valorização seletiva do espaço urbano"),
         cl(GEO, GEOC, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Produção desigual do espaço urbano")],
        "**Objetivo:** identificar o conceito de especulação imobiliária.\n\n**O que facilita:** os distratores são conceitos geográficos sem relação com o texto.\n\n**O que dificulta:** o texto não usa termos como \"lucro\" ou \"preço\"; é preciso inferir a valorização.\n\n" + inep("H19", "mediana", 641) + COM,
        "Compare os preços do metro quadrado em diferentes bairros da sua cidade e discuta por que alguns recebem mais investimentos.",
        "A gentrificação de bairros centrais e o aumento dos aluguéis com plataformas de hospedagem são temas atuais nas grandes cidades.",
        recp(k77),
        (u77,)),
}

salvar(PROVA, F)
