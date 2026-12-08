#!/usr/bin/env python3
"""ENEM 2024, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 76 a 85.

Resolvidas por dois caminhos e depois conferidas com a resolução da Memorize Vestibular."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_reaplicacao_D1_CD1"
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
CFIL = "Filosofia: períodos e temas (complemento)"
CSOC = "Sociologia: conceitos e temas (complemento)"
CHIS = "História: períodos e historiografia (complemento)"
SEMRES = "\n\n**Fontes:** resolução conferida com a da Memorize Vestibular: gabarito e análise das alternativas coincidem com esta ficha."

novo("arte_degenerada", "Arte degenerada", "https://pt.wikipedia.org/wiki/Arte_degenerada", "wikipedia")
novo("sete_faces", "Poema de Sete Faces, de Carlos Drummond de Andrade: análise e significado (Cultura Genial)", "https://www.culturagenial.com/poema-de-sete-faces-drummond/", "artigo")
novo("rotas_artico", "Rotas de navegação do Ártico", "https://pt.wikipedia.org/wiki/Rotas_de_navega%C3%A7%C3%A3o_do_%C3%81rtico", "wikipedia")
novo("clima_artico", "Mudanças climáticas no Ártico", "https://pt.wikipedia.org/wiki/Mudan%C3%A7as_clim%C3%A1ticas_no_%C3%81rtico", "wikipedia")
novo("ate_quando", "Até Quando? (canção de Gabriel, o Pensador)", "https://pt.wikipedia.org/wiki/At%C3%A9_Quando%3F_(can%C3%A7%C3%A3o_de_Gabriel,_o_Pensador)", "wikipedia")
novo("cirio", "Círio de Nazaré", "https://pt.wikipedia.org/wiki/C%C3%ADrio_de_Nossa_Senhora_de_Nazar%C3%A9", "wikipedia")
novo("sertao_ne", "Sertão nordestino (expansão agrícola no Matopiba)", "https://pt.wikipedia.org/wiki/Sert%C3%A3o_nordestino", "wikipedia")
novo("itaqui", "Porto do Itaqui (Matopiba como fronteira agrícola)", "https://pt.wikipedia.org/wiki/Itaqui_(S%C3%A3o_Lu%C3%ADs)", "wikipedia")
novo("csn", "Companhia Siderúrgica Nacional", "https://pt.wikipedia.org/wiki/CSN", "wikipedia")
novo("acordos_washington", "Acordos de Washington", "https://pt.wikipedia.org/wiki/Acordos_de_Washington", "wikipedia")
novo("victor_jara", "Víctor Jara", "https://pt.wikipedia.org/wiki/Victor_Jara", "wikipedia")
novo("ditadura_chile", "Violações dos direitos humanos pela ditadura chilena", "https://pt.wikipedia.org/wiki/Viola%C3%A7%C3%B5es_dos_direitos_humanos_pela_ditadura_chilena", "wikipedia")
novo("montgomery", "Boicote aos ônibus de Montgomery", "https://pt.wikipedia.org/wiki/Boicote_aos_%C3%B4nibus_de_Montgomery", "wikipedia")
novo("direitos_civis", "Movimento dos direitos civis dos negros nos Estados Unidos", "https://pt.wikipedia.org/wiki/Movimento_dos_direitos_civis_dos_negros_nos_Estados_Unidos", "wikipedia")
novo("acselrad", "Ambientalização das lutas sociais: o caso do movimento por justiça ambiental (Estudos Avançados, SciELO)", "https://www.scielo.br/j/ea/a/hSdks4fkGYGb4fDVhmb6yxk", "artigo")

F = {
    "76": mc(
        "**Texto I:** depois da Segunda Guerra Mundial, cresce na Europa um sentimento democrático: a sociedade passa a exercer algum **controle social** sobre o poder público, e isso muda também a percepção da arte.\n\n**Texto II:** a **liberdade artística** é um \"termômetro democrático\": espaço do novo e da diversidade, ela incomoda quem não quer um mundo plural. Cercear a arte não é novidade (o nazismo perseguiu a \"arte degenerada\"); essa repressão afronta o direito à cultura e atinge grupos como pessoas LGBTQIAPN+ e adeptos de religiões afro-brasileiras.\n\nA pergunta: os textos destacam a arte como instrumento de quê?",
        "Os dois textos ligam a arte à **democracia**: no primeiro, ela muda junto com a participação da sociedade no controle do poder; no segundo, a liberdade artística protege a **pluralidade** e os grupos discriminados. A arte aparece como forma de **participação cidadã em defesa da inclusão**. Resposta **A**.",
        {"B": "Religiões afro-brasileiras aparecem como exemplo de grupo perseguido, não porque a arte organize rituais.",
         "C": "O texto defende o contrário de separar grupos: fala de convívio das diferenças.",
         "D": "Independência econômica não é tema dos textos.",
         "E": "Os textos criticam justamente a regulação (cerceamento) da criação; não a defendem."},
        "Quando dois textos falam de **democracia, diversidade e liberdade**, procure a alternativa sobre **participação e inclusão**.",
        [rec("arte_degenerada", "enunciado")],
        [cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "Liberdade artística como termômetro democrático e defesa da diversidade"),
         cl(HIS, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Censura à arte: do nazismo aos dias atuais")],
        "**Objetivo:** reconhecer a arte como forma de participação democrática e de defesa da diversidade.\n\n**O que facilita:** o Texto II é explícito.\n\n**O que dificulta:** quase nada; B se apoia na menção às religiões.\n\n**Dados do INEP:** habilidade H24; facílima (nota 474)." + SEMRES,
        "Mostre obras da exposição nazista de \"arte degenerada\" (1937) e discuta: por que regimes autoritários temem a arte? Peça exemplos de censura a obras no Brasil (durante a ditadura e em casos recentes).",
        "Casos de cancelamento de exposições e de ataques a terreiros de religiões afro-brasileiras mantêm atual o debate sobre liberdade artística e intolerância.",
        recp("arte_degenerada"),
        ("https://pt.wikipedia.org/wiki/Arte_degenerada",)),
    "77": mc(
        "**Texto I (filósofo Julio Cabrera):** o sentido que damos ao mundo pela linguagem **não é só cognitivo** (de conhecimento); dar significado ao mundo também pode ser lidar com ele no sentido de **\"padecer\"** (sentir, sofrer).\n\n**Texto II (Drummond, \"Poema de sete faces\"):** \"Mundo mundo vasto mundo, / se eu me chamasse Raimundo / seria uma rima, não seria uma solução. / [...] Mais vasto é meu coração.\"\n\nA pergunta: com base no Texto I, que tipo de significação o poema dá ao mundo?",
        "O poema não descreve o mundo como objeto de conhecimento; fala do que o eu lírico **sente** diante dele: a rima não resolve nada, e o coração é \"mais vasto\" que o mundo. É o sentido do \"padecer\" de que fala Cabrera: uma significação **expressiva**, que **manifesta a experiência vivida**. Resposta **D**.",
        {"A": "O poema não julga atos de ninguém.",
         "B": "Não há ordens nem comandos.",
         "C": "O poema não contempla a realidade objetiva; ele fala de sentimento (\"meu coração\").",
         "E": "A alternativa é vaga: o poema não fala de alcançar aspirações, e sim de exprimir o que se sente diante do mundo."},
        "Use o Texto I como **chave de leitura**: ele diz que o sentido pode vir do \"padecer\". Procure no poema onde aparece o sentir.",
        [rec("sete_faces", "enunciado")],
        [cl(FIL, CFIL, "Filosofia da linguagem", "Significação não cognitiva do mundo (Cabrera) e expressão lírica em Drummond"),
         cl(FIL, CFIL, "Estética", "Poesia como expressão da experiência vivida")],
        "**Objetivo:** aplicar um conceito filosófico (significação afetiva, não só cognitiva) à leitura de um poema.\n\n**O que facilita:** \"mais vasto é meu coração\" aponta para o sentimento.\n\n**O que dificulta:** muito. O Texto I é abstrato, e as alternativas usam rótulos (valorativa, imperativa, figurativa, expressiva, atitudinal) que exigem atenção às justificativas.\n\n**Dados do INEP:** habilidade H4; dificílima (nota 723)." + SEMRES,
        "Leia o poema completo e peça que os alunos escrevam duas frases sobre o mesmo objeto (o mar, a cidade): uma informativa e uma expressiva. Discuta as funções da linguagem e a ideia de que entender o mundo também é senti-lo.",
        "\"Poema de sete faces\" abre *Alguma poesia* (1930), primeiro livro de Drummond; o verso do \"gauche na vida\" é um dos mais citados da poesia brasileira.",
        recp("sete_faces"),
        ("https://www.culturagenial.com/poema-de-sete-faces-drummond/",)),
    "78": mc(
        "Trecho de artigo sobre o **Ártico**. As mudanças climáticas provocam **degelo** e revelam novos recursos energéticos; com isso, **rotas comerciais** no mar Ártico passam a funcionar e a região pode virar palco de disputas econômicas e de segurança, com novos atores como a China.\n\nA pergunta: a intensificação do uso dessa rota resulta de quê?",
        "O texto diz que é o **degelo**, causado pelas mudanças climáticas, que abre as rotas. E o degelo é consequência do **aumento da temperatura global**. Resposta **B**.",
        {"A": "Políticas ambientais buscariam frear o aquecimento; o que abre a rota é justamente o efeito do aquecimento.",
         "C": "O texto não fala em bloqueio das rotas tradicionais (como os canais de Suez e Panamá); fala de novas rotas abertas pelo gelo que derrete.",
         "D": "O texto prevê **disputas**, não paz.",
         "E": "Plataforma continental é a parte submersa do continente; o texto não fala de sua ampliação."},
        "Leia o começo do texto com atenção: muitas vezes a **causa** está na primeira frase (\"as mudanças climáticas ocasionam o degelo...\").",
        [rec("rotas_artico", "correta"), rec("clima_artico", "enunciado")],
        [cl(GEO, DOM, "As questões ambientais contemporâneas", "Degelo do Ártico e abertura de rotas marítimas"),
         cl(GEO, ORG, "Geopolítica e conflitos entre os séculos XIX e XX", "Disputas geopolíticas no Ártico")],
        "**Objetivo:** relacionar mudança climática e novas dinâmicas geopolíticas e comerciais.\n\n**O que facilita:** a causa está explícita no texto.\n\n**O que dificulta:** o vocabulário (\"dinâmicas securitárias\") pode assustar.\n\n**Dados do INEP:** habilidade H18; dificuldade mediana (nota 612)." + SEMRES,
        "Mostre num globo ou mapa polar a rota Europa-Ásia pelo Ártico e compare com a rota pelo canal de Suez. Discuta: quem ganha e quem perde com o degelo?",
        "O interesse de Estados Unidos, Rússia e China pelo Ártico (incluindo declarações sobre a Groenlândia) mostra que a região se tornou ponto de tensão geopolítica.",
        recp("rotas_artico", "clima_artico"),
        ("https://pt.wikipedia.org/wiki/Rotas_de_navega%C3%A7%C3%A3o_do_%C3%81rtico",)),
    "79": mc(
        "**Texto I (historiadora Sabina Loriga):** por meio dos movimentos sociais, podem-se revelar os conflitos por trás de grupos aparentemente homogêneos e a maneira pela qual os **indivíduos**, \"façam\" eles ou não a história, **moldam e modificam as relações de poder**.\n\n**Texto II (Gabriel, o Pensador, \"Até quando?\"):** \"Não adianta olhar pro céu com muita fé e pouca luta / Levanta aí que você tem muito protesto pra fazer e muita greve / Você pode e você deve\". E pergunta: \"Até quando você vai ficar usando rédea?\"\n\nA pergunta: que ideia do Texto I o Texto II enfatiza?",
        "O rap convoca o ouvinte a **agir**: protestar, fazer greve, parar de aceitar a situação. É a mesma ideia de Loriga: os indivíduos podem **modificar as relações de poder**. Resposta **A**: protagonismo do cidadão.",
        {"B": "A canção pede o contrário de pacificação: protesto e greve.",
         "C": "A canção não fala de desintegração; convoca à ação de todos (\"pobre, rico ou classe média\").",
         "D": "Estudantes não são mencionados.",
         "E": "\"Greve\" aparece, mas a canção fala com qualquer cidadão, não só com trabalhadores sindicalizados."},
        "Em músicas de protesto, os **imperativos** (\"levanta\", \"se liga\") mostram o chamado à ação: protagonismo.",
        [rec("ate_quando", "enunciado")],
        [cl(SOC, CSOC, "Movimentos sociais", "Protagonismo do cidadão e transformação das relações de poder"),
         cl(HIS, CHIS, "Historiografia e fontes históricas", "Indivíduo e história na micro-história (Loriga)")],
        "**Objetivo:** relacionar uma reflexão historiográfica e uma canção de protesto.\n\n**O que facilita:** a canção é direta.\n\n**O que dificulta:** o Texto I é teórico; E atrai pela palavra \"greve\".\n\n**Dados do INEP:** habilidade H10; fácil (nota 565)." + SEMRES,
        "Ouça a canção e peça que a turma liste os imperativos. Depois, discuta: uma pessoa comum pode mudar a história? Dê exemplos (Rosa Parks, Dragão do Mar, estudantes em movimentos recentes).",
        "A canção foi lançada em 2001 e segue usada em escolas e em mobilizações; o debate sobre participação política dos jovens se renova a cada eleição.",
        recp("ate_quando"),
        ("https://pt.wikipedia.org/wiki/At%C3%A9_Quando%3F_(can%C3%A7%C3%A3o_de_Gabriel,_o_Pensador)",)),
    "80": mc(
        "Texto do Iphan sobre o **Círio de Nazaré**, em Belém. A **corda** puxada pelos devotos é hoje um dos símbolos mais marcantes da procissão. Ela entrou em **1855** por um motivo prático: tirar a berlinda (o carro com a imagem da santa) de um **atoleiro**. Hoje perdeu essa função prática, mas manteve um **sentido simbólico** de sacrifício e de aproximação do sagrado.\n\nA pergunta: a reapropriação simbólica da corda mostra que a festa é marcada por quê?",
        "A corda não veio de uma regra da Igreja: surgiu de uma necessidade prática e foi **transformada pelos próprios devotos** em símbolo de fé e sacrifício. É o **povo** criando sentido para a festa. Resposta **E**: manifestação de imaginário popular.",
        {"A": "A festa é católica, mas a corda não reproduz um culto oficial: foi uma criação dos fiéis. Segundo a Wikipédia (ver recursos), a corda chegou a ser retirada por ordem do arcebispo de Belém em 1926, por causa de brigas, e voltou em 1931.",
         "B": "O texto não liga a corda a rituais indígenas.",
         "C": "Ninguém contesta a corda; ela ganhou sentido e permaneceu.",
         "D": "A corda surgiu em Belém, num episódio local de 1855, não como costume trazido da Europa."},
        "\"Reapropriação simbólica\" = um objeto perde a função prática e ganha **novo sentido** dado pelas pessoas. Pense em cultura popular.",
        [rec("cirio", "correta")],
        [cl(HIS, DIV, "Cultura Material e imaterial", "Círio de Nazaré: a corda como símbolo criado pela devoção popular"),
         cl(SOC, CSOC, "Cultura, identidade e alteridade", "Religiosidade popular e patrimônio imaterial")],
        "**Objetivo:** reconhecer a ressignificação popular de um elemento de festa religiosa.\n\n**O que facilita:** o texto conta a origem prática e o novo sentido.\n\n**O que dificulta:** A é muito atraente, porque a festa é católica; o aluno precisa perceber que a corda foi criação dos fiéis, não da liturgia.\n\n**Dados do INEP:** habilidade H3; difícil (nota 712)." + SEMRES,
        "Mostre vídeos da corda no Círio e peça que os alunos pesquisem outro objeto de festa popular que ganhou sentido simbólico (o boi do bumba-meu-boi, as fitas do Senhor do Bonfim).",
        "O Círio de Nazaré é registrado como patrimônio cultural imaterial pelo Iphan e reconhecido pela UNESCO; reúne milhões de pessoas em Belém todo segundo domingo de outubro.",
        recp("cirio"),
        ("https://pt.wikipedia.org/wiki/C%C3%ADrio_de_Nossa_Senhora_de_Nazar%C3%A9",)),
    "81": mc(
        "Texto da Embrapa sobre o **Matopiba** (Maranhão, Tocantins, Piauí e Bahia): as principais culturas são **soja e milho**; atraem os produtores o **preço baixo das terras** e o **relevo plano**; e os **avanços tecnológicos** permitem produzir em qualquer tipo de solo, o que viabilizou essa **nova fronteira agrícola**.\n\nA pergunta: a dinâmica descrita se baseia em que modelo produtivo?",
        "Monocultura de grãos (soja, milho) para o mercado, grandes áreas planas que permitem mecanização e **uso intenso de tecnologia** para corrigir o solo: são marcas da **agricultura moderna** (o agronegócio). Resposta **B**.",
        {"A": "A agricultura familiar é diversificada e de menor escala; o texto fala de grandes áreas de soja e milho.",
         "C": "Agricultura orgânica evita insumos químicos; o texto destaca tecnologia para produzir em qualquer solo, o que inclui correção química.",
         "D": "Agricultura itinerante muda de área quando o solo se esgota, com baixa tecnologia; é o oposto do descrito.",
         "E": "Sistemas agroflorestais combinam árvores e cultivos; o texto fala de monoculturas de grãos."},
        "Soja + milho + tecnologia + terra barata e plana = **agricultura moderna de fronteira** (agronegócio).",
        [rec("itaqui", "enunciado"), rec("sertao_ne", "analise")],
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Matopiba: fronteira agrícola da agricultura moderna de grãos"),
         cl(GEO, DOM, "Os grandes domínios da vegetação no Brasil e no mundo", "Avanço da soja sobre o Cerrado")],
        "**Objetivo:** reconhecer o modelo produtivo da nova fronteira agrícola.\n\n**O que facilita:** soja, milho e tecnologia são pistas fortes.\n\n**O que dificulta:** a palavra \"moderno\" é genérica; o aluno precisa ligá-la ao agronegócio.\n\n**Dados do INEP:** habilidade H16; dificuldade mediana (nota 635)." + SEMRES,
        "Mostre um mapa do Matopiba e dados de desmatamento do Cerrado. Discuta os efeitos do avanço da soja: empregos, exportação, desmatamento e conflitos com comunidades tradicionais.",
        "O Matopiba concentra grande parte do desmatamento recente do Cerrado, segundo levantamentos de monitoramento por satélite.",
        recp("itaqui", "sertao_ne"),
        ("https://pt.wikipedia.org/wiki/Itaqui_(S%C3%A3o_Lu%C3%ADs)", "https://pt.wikipedia.org/wiki/Sert%C3%A3o_nordestino")),
    "82": mc(
        "Trecho de J. D. Wirth: em discurso de 7 de maio de 1943, **Getúlio Vargas** saudou a nova usina siderúrgica de **Volta Redonda** (da Companhia Siderúrgica Nacional) como **símbolo da emancipação do Brasil**.\n\nA pergunta: no contexto da época, o que justifica o otimismo do presidente?",
        "Uma usina siderúrgica produz **aço**, matéria-prima para máquinas, trilhos, navios e outras indústrias. É **indústria pesada** (de base). Para Vargas, ter aço próprio era o passo necessário para industrializar o país, por isso falava em \"emancipação\". Resposta **E**: importância econômica da indústria pesada.",
        {"A": "Volta Redonda fica no Rio de Janeiro, no próprio Sudeste; a usina não deslocou o eixo econômico do país.",
         "B": "Em 1943 o Brasil já tinha entrado na Segunda Guerra ao lado dos Aliados (1942); não havia neutralidade.",
         "C": "Aço é **bem de produção**, não bem de consumo.",
         "D": "É a armadilha da palavra \"emancipação\". Mas a usina foi construída com **financiamento dos Estados Unidos** (Acordos de Washington); não houve independência em relação às potências."},
        "Siderurgia, petróleo, energia = **indústria de base** (pesada). Na Era Vargas, foram o centro do projeto de industrialização.",
        [rec("csn", "correta"), rec("acordos_washington", "D")],
        [cl(HIS, PROD, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "CSN e a indústria de base na Era Vargas"),
         cl(HIS, CHIS, "Era Vargas", "Volta Redonda e o nacional-desenvolvimentismo no Estado Novo")],
        "**Objetivo:** reconhecer o papel da indústria de base no projeto de Vargas.\n\n**O que facilita:** o tema CSN é clássico.\n\n**O que dificulta:** muito. D repete a ideia de \"emancipação\" do discurso, e é preciso saber que a usina foi financiada pelos EUA. C exige distinguir bem de consumo de bem de produção.\n\n**Dados do INEP:** habilidade H9; dificílima (nota 763), uma das mais difíceis da prova.\n\n**Atenção:** a eliminação de D depende de informação externa ao texto (o financiamento norte-americano), registrada na página dos Acordos de Washington." + SEMRES,
        "Mostre a cadeia produtiva do aço (minério, carvão, usina, fábricas de máquinas, carros) e discuta por que a siderurgia era vista como base da industrialização. Ligue à Petrobras (1953) e ao lema \"o petróleo é nosso\".",
        "A CSN foi privatizada em 1993; o debate sobre o papel do Estado em setores estratégicos (petróleo, energia, mineração) continua presente na política brasileira.",
        recp("csn", "acordos_washington"),
        ("https://pt.wikipedia.org/wiki/CSN", "https://pt.wikipedia.org/wiki/Acordos_de_Washington")),
    "83": mc(
        "**Texto I (Brasil de Fato, 2023):** às vésperas dos 50 anos do golpe militar no Chile, a Justiça condenou sete militares aposentados pelo **sequestro e assassinato do cantor Víctor Jara**, em 1973. A ditadura de Pinochet deixou cerca de 3,2 mil mortos, 1.192 desaparecidos, 33 mil torturados e presos e 200 mil exilados.\n\n**Texto II (Correio Braziliense, 2023):** o juiz que prendeu Pinochet em 1998 diz que \"justiça tardia não é justiça\" e defende que nunca mais haja golpes contra a democracia.\n\nA pergunta: a situação ressalta a importância da justiça para quê?",
        "Sequestro, tortura, assassinato e desaparecimento de opositores por agentes do Estado são **crimes contra a humanidade**. Os textos mostram a Justiça, mesmo tarde, **punindo** os responsáveis. Resposta **D**.",
        {"A": "Não há denúncia contra o sistema financeiro.",
         "B": "O caso é de crimes de agentes do Estado, não de distorções na Constituição.",
         "C": "É o contrário: os textos falam de condenar, não de anistiar.",
         "E": "Código eleitoral não é tema."},
        "Crimes de Estado contra civis (tortura, desaparecimento forçado, execução) = **crimes contra a humanidade**, que não prescrevem segundo o direito internacional.",
        [rec("victor_jara", "enunciado"), rec("ditadura_chile", "correta")],
        [cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Julgamento dos assassinos de Víctor Jara e justiça de transição no Chile"),
         cl(HIS, ORG, "A atuação dos grupos sociais e os grandes processos revolucionários do século XX", "Ditadura de Pinochet (1973-1990)")],
        "**Objetivo:** relacionar a punição de crimes das ditaduras à defesa dos direitos humanos.\n\n**O que facilita:** os textos falam de condenação.\n\n**O que dificulta:** C pode confundir quem conhece as leis de anistia das ditaduras.\n\n**Dados do INEP:** habilidade H12; dificuldade mediana (nota 606)." + SEMRES,
        "Compare o Chile e o Brasil: aqui, a Lei da Anistia (1979) impediu a punição de agentes da ditadura. Discuta a Comissão Nacional da Verdade (2014) e o filme *Ainda estou aqui*.",
        "O filme brasileiro *Ainda estou aqui* (2024), sobre o desaparecimento de Rubens Paiva, ganhou o Oscar de filme internacional e reacendeu o debate sobre a memória da ditadura e a Lei da Anistia.",
        recp("victor_jara", "ditadura_chile"),
        ("https://pt.wikipedia.org/wiki/Victor_Jara",)),
    "84": mc(
        "Texto da Agência Brasil: em **1º de dezembro de 1955**, **Rosa Parks**, costureira negra, recusou-se a ceder o lugar a um homem branco num ônibus no Alabama (EUA) e foi presa. Por lei, negros tinham que ocupar os lugares de trás.\n\nA pergunta: esse ato individual, com repercussão nacional, contribuiu decisivamente para quê?",
        "A prisão de Rosa Parks deu origem ao **boicote aos ônibus de Montgomery** (1955-1956), liderado por Martin Luther King Jr., que terminou com a Justiça declarando inconstitucional a segregação nos ônibus. O caso **estimulou o ativismo** da população negra e fortaleceu o movimento pelos direitos civis. Resposta **B**.",
        {"A": "Não houve guerra entre estados; a Guerra Civil americana foi no século XIX.",
         "C": "O efeito foi de luta contra a desigualdade, não de aprofundá-la.",
         "D": "O boicote foi pacífico e **venceu**: a segregação nos ônibus foi derrubada. A tática não foi insatisfatória.",
         "E": "Não houve emigração forçada ligada ao caso."},
        "Ato individual + repercussão = **estopim** de um movimento coletivo. Rosa Parks → boicote de Montgomery → movimento pelos direitos civis.",
        [rec("montgomery", "correta"), rec("direitos_civis", "D")],
        [cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Rosa Parks e o boicote aos ônibus de Montgomery"),
         cl(SOC, CSOC, "Relações étnico-raciais", "Segregação racial nos EUA e movimento pelos direitos civis")],
        "**Objetivo:** reconhecer o papel de um ato individual no movimento pelos direitos civis.\n\n**O que facilita:** o caso é muito conhecido.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H22; facílima (nota 520)." + SEMRES,
        "Compare Rosa Parks com Claudette Colvin, jovem que fez o mesmo meses antes e foi menos lembrada. Discuta por que algumas pessoas se tornam símbolo e outras não.",
        "O debate sobre racismo nos transportes e em espaços públicos continua; no Brasil, casos de abordagem discriminatória são frequentes no noticiário.",
        recp("montgomery", "direitos_civis"),
        ("https://pt.wikipedia.org/wiki/Boicote_aos_%C3%B4nibus_de_Montgomery",)),
    "85": mc(
        "Trecho de Henri Acselrad (*Estudos Avançados*, 2010) sobre **justiça ambiental**. Ele pergunta como defender o meio ambiente **sem deixar de lado a luta contra a pobreza e a desigualdade**, já que a preocupação ambiental costuma ser apresentada como **obstáculo** à geração de emprego e à superação da pobreza.\n\nA pergunta: no campo, como enfrentar esses problemas?",
        "A solução precisa unir as duas coisas: **renda e trabalho** para quem vive no campo **e** **conservação** do ambiente. **Cooperativas** que fazem **manejo sustentável** (de frutos, madeira certificada, pesca) geram renda coletiva usando os recursos sem destruí-los. Resposta **C**.",
        {"A": "Reservas que impedem a agricultura protegem o ambiente, mas podem tirar o sustento das famílias; não resolvem a pobreza.",
         "B": "Polos industriais geram emprego, mas não tratam da questão ambiental e não são do campo.",
         "D": "Transferir moradores para as cidades é política urbana e não gera renda no campo.",
         "E": "Direitos civis são importantes, mas não respondem ao dilema entre ambiente e renda que o texto apresenta."},
        "Quando o texto pede para **conciliar dois objetivos**, procure a alternativa que atende **aos dois ao mesmo tempo**.",
        [rec("acselrad", "enunciado")],
        [cl(GEO, DOM, "Origem e evolução do conceito de sustentabilidade", "Justiça ambiental: conciliação entre conservação e combate à pobreza"),
         cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Cooperativas e manejo sustentável no campo")],
        "**Objetivo:** propor ação que concilie conservação ambiental e geração de renda.\n\n**O que facilita:** C é a única que reúne os dois lados.\n\n**O que dificulta:** A e E parecem \"ambientalmente corretas\", mas deixam de lado a renda.\n\n**Dados do INEP:** habilidade H10; dificuldade mediana (nota 618)." + SEMRES,
        "Apresente exemplos de cooperativas extrativistas (açaí, castanha, babaçu) e peça que os alunos montem um plano de cooperativa para um produto da sua região.",
        "Reservas extrativistas e cooperativas da Amazônia ganharam destaque nas discussões da COP30, em Belém, sobre bioeconomia e combate ao desmatamento.",
        recp("acselrad"),
        ("https://www.scielo.br/j/ea/a/hSdks4fkGYGb4fDVhmb6yxk",)),
}

MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2024-ppl/dia-1-questao-{n}"
for k in F:
    novo(f"mem{k}", f"Resolução passo a passo da questão {k} (ENEM 2024 PPL)", MEM.format(n=k), "comentario")
    F[k]["recursos"].append(rec(f"mem{k}", "analise", "Memorize Vestibular"))
    F[k]["fontes_consultadas"] = [MEM.format(n=k)] + F[k].get("fontes_consultadas", [])

salvar(PROVA, F)
