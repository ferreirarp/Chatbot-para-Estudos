#!/usr/bin/env python3
"""ENEM 2016, 3ª aplicação (PPL), 1º dia (caderno 9, branco): fichas das questões 31 a 45 (Ciências Humanas)."""
from base import cl, novo, rec, salvar
from r2016rea_D1_comum import (DIV, EST, FIL, FILC, GEO, GEOC, HIS, HISC, NAT, ORG, PROVA, REP, SOC, SOCC, ficha)

# Notícia (Agência Brasil, republicada pela Folha de Pernambuco) que cita esta questão do PPL 2016; vista em busca
novo("folhape_palestina", "Conflito no Oriente Médio é recorrente em questões do Enem (Folha de Pernambuco)",
     "https://www.folhape.com.br/noticias/conflito-no-oriente-medio-e-recorrente-em-questoes-do-enem/296995/", "artigo")

F = {
    "31": ficha(
        31, "croqui do turismo na França",
        "Um **croqui de síntese** sobre o turismo na França: setas mostram os **fluxos de turistas estrangeiros** "
        "(do Reino Unido, Benelux, Alemanha, Suíça, Itália), linhas marcam os eixos de transporte e manchas indicam as "
        "regiões de turismo balneário, de montanha (Alpes, Pirineus), verde e cultural (castelos do Loire, Provença).\n\n"
        "A pergunta: o que são os croquis?",
        "O croqui é um **esquema simplificado**, sem escala rigorosa, que destaca **onde estão os fenômenos** (as "
        "regiões turísticas) e **por que estão ali** (litoral, montanhas, eixos, fronteiras). Ele **ressalta a "
        "distribuição espacial dos fenômenos e os fatores de localização**. Resposta **B**.",
        {"A": "O croqui não exige escala uniforme; é um esboço.",
         "C": "Essa é a definição de **escala gráfica**, não de croqui.",
         "D": "Essa é a definição de **escala numérica** (por exemplo, 1:100 000).",
         "E": "Essa é a definição de **sensoriamento remoto** (imagens de satélite, por exemplo)."},
        "O croqui tem régua ou proporção? O que ele mostra, então?",
        [cl(GEO, REP, "Projeções cartográficas", "Croqui: esquema de síntese da distribuição espacial")],
        "distinguir o croqui de outros recursos cartográficos (escalas, sensoriamento remoto).",
        "as alternativas erradas são definições de outros conceitos conhecidos.",
        "A pode atrair quem acha que toda representação do espaço precisa de escala.",
        "Peça aos alunos um croqui do caminho de casa à escola, marcando só o que importa (pontos de referência, fluxos).",
        "O \"overtourism\" em cidades europeias tornou mapas de fluxos turísticos um tema de planejamento urbano."),
    "32": ficha(
        32, "Fórum Social Mundial e a globalização solidária",
        "Trecho da **Carta de princípios** do **Fórum Social Mundial**: as alternativas propostas se contrapõem a uma "
        "globalização **comandada pelas grandes corporações multinacionais** e pelos governos e instituições "
        "internacionais a serviço de seus interesses.\n\n"
        "A pergunta: o fórum discute propostas que concretizem o quê?",
        "O FSM, criado em Porto Alegre em 2001 com o lema \"Um outro mundo é possível\", propõe uma globalização "
        "voltada às pessoas e não ao lucro: a **construção de uma relação solidária entre os países**. Resposta **C**.",
        {"A": "O FSM defende a diversidade cultural, não a \"igualdade cultural\" (que soaria como homogeneização).",
         "B": "Migrações aparecem nos debates, mas não são o objetivo central do fórum.",
         "D": "Intensificar relações econômicas é o que a globalização corporativa já faz.",
         "E": "Homogeneizar o consumo é justamente uma crítica do FSM à globalização."},
        "O fórum é contra a globalização comandada por quem? Que tipo de relação entre países ele propõe, então?",
        [cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os "
            "organismos multilaterais nos séculos XX e XXI", "Fórum Social Mundial e altermundialismo")],
        "identificar a proposta do Fórum Social Mundial frente à globalização neoliberal.",
        "o texto deixa clara a oposição às corporações.",
        "D e E descrevem a globalização que o fórum critica; servem de armadilha para leitura apressada.",
        "Compare o Fórum Social Mundial (Porto Alegre) com o Fórum Econômico Mundial (Davos): quem participa e o que se discute.",
        "Debates sobre taxação de super-ricos e de multinacionais no G20 retomam bandeiras do altermundialismo."),
    "33": ficha(
        33, "mapa do SIVAM na Amazônia",
        "Mapa **Amazônia - SIVAM**: a Amazônia Legal com centros de vigilância (Manaus, Belém, Porto Velho), "
        "**unidades de vigilância e de telecomunicações** espalhadas pelos estados e **pelotões de fronteira** "
        "concentrados ao longo dos limites com os países vizinhos.\n\n"
        "A pergunta: a que estratégia a imagem remete?",
        "O **SIVAM** (Sistema de Vigilância da Amazônia) usa **radares, satélites e telecomunicações** para monitorar "
        "o espaço aéreo, o desmatamento e as fronteiras. É o uso de **tecnologia** para controlar e afirmar a "
        "soberania do Estado sobre o território, ou seja, **territorializar** o espaço. Resposta **C**.",
        {"A": "O sistema vigia o território inteiro (desmatamento, voos, garimpo), não só a entrada de imigrantes.",
         "B": "Não há ameaça de expansão territorial dos vizinhos; o foco é controle e vigilância.",
         "D": "O mapa não indica usinas hidrelétricas.",
         "E": "Recursos biogenéticos podem ser protegidos indiretamente, mas o mapa mostra vigilância e telecomunicações em geral."},
        "Leia a legenda: quase tudo é \"vigilância\" ou \"telecomunicações\". Isso é tecnologia a serviço do quê?",
        [cl(GEO, GEOC, "Conceitos geográficos (espaço, lugar, território, paisagem, região)",
            "Território e soberania: o SIVAM na Amazônia"),
         cl(GEO, ORG, "Formação territorial brasileira", "Controle estatal da Amazônia")],
        "relacionar um sistema tecnológico de vigilância ao controle territorial do Estado.",
        "a legenda do mapa é quase toda de vigilância e telecomunicações.",
        "A e E pegam um aspecto parcial do sistema.",
        "Discuta com a turma o conceito de território (espaço controlado por um poder) usando o mapa.",
        "O monitoramento por satélite (sistemas DETER e PRODES, do INPE) é hoje a base do combate ao desmatamento."),
    "34": ficha(
        34, "Antônio Manuel e a crítica à ditadura nos jornais",
        "Texto de Fernando Scovino: as obras de **Antônio Manuel** estão imersas num **jornal** dividido entre o "
        "\"real\" e o \"situacional\"; o artista transforma o **clima de repressão** na matéria de seu trabalho, usando os "
        "**meios de comunicação como arma (irônica)** contra um Estado autoritário.\n\n"
        "A pergunta: que estratégia alguns segmentos da imprensa adotaram para fazer crítica sociopolítica?",
        "Durante a ditadura, com a **censura prévia**, jornais publicavam receitas de bolo ou poemas de Camões no "
        "lugar das matérias cortadas, e a imprensa alternativa (O Pasquim) usava humor e ironia. Era o jeito de "
        "**burlar a censura** e ainda assim fazer o leitor pensar sobre a realidade. Resposta **A**.",
        {"B": "A crítica era contra o regime, não a favor.",
         "C": "Atender aos interesses dominantes é o oposto de crítica.",
         "D": "Notícia em tempo real não existia (era imprensa escrita) e não é a estratégia descrita.",
         "E": "A ironia buscava revelar a realidade escondida, não distorcê-la."},
        "Se a censura proíbe dizer as coisas diretamente, que recurso sobra ao jornalista e ao artista?",
        [cl(HIS, HISC, "Ditadura militar (1964-1985)", "Censura e imprensa alternativa"),
         cl(HIS, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social",
            "Arte e resistência à ditadura")],
        "reconhecer as estratégias da imprensa e da arte para driblar a censura na ditadura.",
        "a palavra \"arma (irônica)\" e o \"clima de repressão\".",
        "E inverte o sentido: ironia como distorção, quando era revelação.",
        "Mostre páginas de jornais de 1973 com receitas no lugar de notícias e peça aos alunos que expliquem o recado.",
        "Relatórios sobre liberdade de imprensa continuam registrando ameaças e processos contra jornalistas no Brasil."),
    "35": ficha(
        35, "crônica de Artur Azevedo sobre a Proclamação da República",
        "Crônica de **Artur Azevedo**: o velho Lima, doente desde 14 de novembro, volta ao trabalho na segunda-feira "
        "**sem saber que o regime havia caído**. Estranha a retirada do retrato de D. Pedro II; um contínuo responde "
        "com desdém: \"Ora, cidadão, que fazia ali a figura do **Pedro Banana**?\". Lima pensa: \"Não dou três anos "
        "para que isso seja uma República!\"\n\n"
        "A pergunta: a crônica, sobre os dias logo após a Proclamação, refere-se a quê?",
        "Um funcionário público só soube da mudança de regime ao voltar ao trabalho: a República foi um golpe "
        "militar, feito **sem participação popular**; o povo, na expressão de Aristides Lobo, assistiu \"bestializado\". "
        "Resposta **A**.",
        {"B": "Há só uma troca de palavras ríspida; o texto não mostra conflito social.",
         "C": "Lima lamenta, mas não há mobilização para restaurar a monarquia.",
         "D": "Lima não teme o novo regime; ele nem sabia que tinha mudado.",
         "E": "A frase final é ironia de Lima sobre o caráter da República, não sobre demora."},
        "O que diz o fato de o velho Lima nem ter percebido que o regime caiu?",
        [cl(HIS, HISC, "Brasil República (1889-1930)", "Proclamação da República sem participação popular")],
        "interpretar uma crônica sobre a falta de participação popular na Proclamação da República.",
        "o personagem \"ignorando que no entretempo caíra o regime\".",
        "D e E exigem atenção ao tom irônico; a frase final engana quem lê ao pé da letra.",
        "Leia a carta de Aristides Lobo (\"o povo assistiu àquilo bestializado\") junto com a crônica.",
        "Pesquisas de opinião mostram que muitos brasileiros não sabem o que se comemora em 15 de novembro."),
    "36": ficha(
        36, "voçoroca em Planaltina de Goiás",
        "Notícia de 2012: uma **voçoroca** de quase 3 km ameaça mais de 500 pessoas de 120 casas em **Planaltina de "
        "Goiás**, e o município decretou situação de emergência. Foto: enorme fenda no chão, com pedaços de "
        "**asfalto desabados** e terra exposta, numa área urbana.\n\n"
        "A pergunta: qual a origem do fenômeno, na área urbana de Planaltina?",
        "Voçorocas naturais existem, mas numa cidade o processo é acelerado pela **ação humana**: retirada da "
        "vegetação, ruas e telhados que impedem a infiltração e **galerias pluviais deficientes**, que concentram a "
        "enxurrada num ponto. A foto mostra o asfalto desabando. Resposta **D**.",
        {"A": "Atribui a voçoroca só a causas naturais; numa área urbana, a ocupação é decisiva.",
         "B": "Também só natural; não explica o desastre dentro da cidade.",
         "C": "Escoamento superficial participa, mas a alternativa omite o fator urbano (drenagem e uso do solo).",
         "E": "\"Processos erosivos naturais às encostas\" ignora a ação humana descrita."},
        "Repare no asfalto quebrado na foto. Quatro alternativas falam só da natureza; uma fala da ocupação humana.",
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Voçorocas urbanas e drenagem pluvial")],
        "relacionar erosão acelerada à ocupação urbana e à drenagem inadequada.",
        "a notícia é sobre área urbana, e a foto mostra asfalto.",
        "C é a mais tentadora: tem um processo verdadeiro, mas deixa de fora a causa humana.",
        "Leve os alunos a observar bocas de lobo e calçadas do bairro: para onde vai a água da chuva?",
        "Voçorocas urbanas em cidades como Buriticupu (MA) chegaram a engolir casas e motivaram decretos de calamidade.",
        extra_prof=("mata_ciliar",)),
    "37": ficha(
        37, "direito à creche e mulheres no mercado de trabalho",
        "Artigo 7º, inciso XXV, da Constituição (redação da Emenda 53/2006): é direito dos trabalhadores a "
        "**assistência gratuita aos filhos e dependentes, do nascimento até 5 anos, em creches e pré-escolas**.\n\n"
        "A pergunta: como se explica a inclusão desse direito na Constituição?",
        "O direito aparece entre os **direitos dos trabalhadores**: com cada vez mais **mulheres no mercado de "
        "trabalho**, alguém precisa cuidar das crianças pequenas. A creche resultou da **mobilização das mulheres** "
        "trabalhadoras e do movimento feminista na Constituinte. Resposta **C**.",
        {"A": "Com menos filhos, a demanda por creche cairia; a fecundidade não explica a conquista.",
         "B": "A precarização das escolas não explica a criação de um novo direito.",
         "D": "Creche gratuita é obrigação do poder público, não iniciativa privada.",
         "E": "A proteção contra maus-tratos está em outros artigos e no ECA; este artigo é um direito trabalhista."},
        "Em que artigo está o direito? Ele é direito de quem: da criança ou do trabalhador?",
        [cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "Creche como direito trabalhista"),
         cl(SOC, SOCC, "Gênero e sexualidade", "Mulher e mercado de trabalho")],
        "relacionar a conquista do direito à creche à inserção feminina no trabalho.",
        "o direito está no artigo dos direitos dos trabalhadores.",
        "E apela à emoção, mas o artigo não fala de violência.",
        "Pesquise com a turma quantas vagas de creche faltam no município e quem cuida das crianças enquanto as mães trabalham.",
        "A falta de vagas em creche continua sendo um dos principais obstáculos à volta das mães ao mercado de trabalho."),
    "38": ficha(
        38, "Segunda Revolução Industrial e fordismo",
        "Texto de Merlo e Lapis: a **Segunda Revolução Industrial**, nos EUA do fim do século XIX e início do XX, "
        "com a eletricidade nas cidades e fábricas, caracterizou-se pela **administração científica do trabalho** e "
        "pela **produção em série**.\n\n"
        "A pergunta: a revolução produzida pelo capitalismo na primeira metade do século XX está relacionada a quê?",
        "Administração científica (taylorismo) e produção em série com linha de montagem (Henry Ford) formam o "
        "**fordismo**: **divisão e hierarquização do trabalho**, cada operário fazendo **uma só etapa**. Resposta **B**.",
        {"A": "O período foi de concentração em grandes empresas (monopólios), não de pequenas e médias.",
         "C": "A passagem do artesanato à fábrica têxtil é a **Primeira** Revolução Industrial (século XVIII, Inglaterra).",
         "D": "A independência das colônias africanas e asiáticas veio depois de 1945, e não trouxe igualdade econômica.",
         "E": "A formação da classe assalariada é também da Primeira Revolução Industrial."},
        "\"Produção em série\" e \"administração científica\": que nome levam esses métodos?",
        [cl(HIS, EST, "Revolução Industrial", "Segunda Revolução Industrial: taylorismo e fordismo"),
         cl(SOC, SOCC, "Trabalho e sociedade", "Divisão do trabalho na linha de montagem")],
        "associar a Segunda Revolução Industrial ao taylorismo-fordismo.",
        "o próprio texto cita produção em série.",
        "C e E descrevem a Primeira Revolução Industrial; o aluno precisa separar as duas.",
        "Mostre a cena da linha de montagem de \"Tempos Modernos\" (Chaplin) e discuta a repetição do trabalho.",
        "Centros de distribuição com metas por minuto são vistos como um \"neofordismo\" do comércio eletrônico."),
    "39": ficha(
        39, "Vernant e a pólis como origem da filosofia",
        "Texto de Jean-Pierre Vernant: o **aparecimento da pólis** (séculos VIII e VII a.C.) é decisivo na história "
        "do pensamento grego: a vida social e as relações entre os homens tomam forma nova, e essa originalidade se "
        "manifesta no **surgimento da filosofia**.\n\n"
        "A pergunta: segundo Vernant, a filosofia foi resultado de quê?",
        "Na pólis, as decisões passam a ser debatidas em praça pública (ágora), com argumentos. Esse espaço de "
        "discussão racional favoreceu o nascimento da filosofia. A causa é o **surgimento da cidade como organização "
        "social**. Resposta **E**.",
        {"A": "A democracia ateniense é do século V a.C., posterior ao surgimento da pólis e da filosofia (Tales, séc. VI a.C.).",
         "B": "O contato com outros povos existiu, mas o texto atribui o papel decisivo à pólis.",
         "C": "As navegações não são citadas por Vernant no texto.",
         "D": "A filosofia surge como pensamento racional, que se diferencia do mito e da religião."},
        "Qual acontecimento o texto chama de \"decisivo\"?",
        [cl(FIL, FILC, "Filosofia antiga", "Vernant: a pólis e o nascimento da filosofia"),
         cl(FIL, ORG, "Cidadania e democracia na Antiguidade", "Pólis grega")],
        "relacionar o surgimento da filosofia à formação da pólis.",
        "o texto nomeia a pólis como acontecimento decisivo.",
        "A atrai porque a democracia é associada à Grécia, mas ela é posterior.",
        "Simule uma assembleia na ágora e mostre como argumentar em público exige razões, não autoridade.",
        "Consultas públicas e audiências na internet reacendem a ideia grega de deliberação coletiva."),
    "40": ficha(
        40, "pré-socráticos e a busca da physis",
        "Fragmento de **Diógenes de Apolônia**: **todas as coisas são diferenciações de uma mesma coisa**; se terra, "
        "água, ar e fogo fossem diferentes em sua natureza, não poderiam se misturar nem gerar plantas e animais. "
        "Tudo nasce de uma mesma coisa, ora numa forma, ora noutra.\n\n"
        "A pergunta: qual era a principal preocupação dos pré-socráticos?",
        "Os pré-socráticos buscavam o **princípio (arché)** de todas as coisas na própria **natureza (physis)**: "
        "água para Tales, ar para Anaxímenes e Diógenes. É uma preocupação **cosmológica**, uma explicação **racional** "
        "do mundo a partir dos elementos naturais. Resposta **A**.",
        {"B": "A filosofia política ganha destaque depois, com os sofistas, Sócrates e Platão.",
         "C": "Ética e felicidade são temas de Sócrates, Aristóteles e das escolas helenísticas.",
         "D": "Os pré-socráticos não estudavam a beleza ou a aparência; queriam o princípio de tudo.",
         "E": "Hermenêutica (interpretação de textos) não é o tema dos pré-socráticos."},
        "O fragmento fala de terra, água, ar, fogo, plantas e animais. É um texto sobre o quê?",
        [cl(FIL, FILC, "Filosofia antiga", "Pré-socráticos: arché e physis")],
        "reconhecer a preocupação cosmológica dos pré-socráticos.",
        "o fragmento só fala de elementos da natureza.",
        "pouca; E usa uma palavra difícil para confundir.",
        "Monte um quadro com os pré-socráticos e seus princípios (água, ar, fogo, átomos, números).",
        "A busca por uma \"teoria de tudo\" na física retoma, com outros métodos, a pergunta dos pré-socráticos."),
    "41": ficha(
        41, "o 7 de Setembro e a construção da identidade nacional",
        "Gazeta de Notícias, 7 de setembro de 1883: \"É hoje a nossa **festa nacional**. O Brasil inteiro, da capital "
        "do Império à mais remota de suas aldeolas, congrega-se **unânime** para comemorar o dia\" que o tornou "
        "nação soberana.\n\n"
        "A pergunta: as festas da Independência, desde os anos seguintes a 1822, estão relacionadas a quê?",
        "Datas cívicas, desfiles, hinos e heróis são **símbolos** que o Estado cria e repete para que pessoas de "
        "regiões muito diferentes se sintam parte de uma mesma nação: é a **construção de uma identidade "
        "nacional**. Resposta **A**.",
        {"B": "A elite ocupar cargos não explica por que se festeja a data todo ano em todo o país.",
         "C": "Os senhores de terra defendiam a escravidão; a abolição só veio em 1888.",
         "D": "Não houve política de expulsão de estrangeiros ligada às comemorações.",
         "E": "A maioria da população (escravizados, pobres) tinha poucos direitos; o texto não fala disso."},
        "Para que serve uma festa \"nacional\" celebrada \"unânime\" de norte a sul?",
        [cl(HIS, ORG, "Grupos sociais em conflito no Brasil imperial e a construção da nação",
            "Datas cívicas e identidade nacional"),
         cl(HIS, HISC, "Brasil Império", "Festas cívicas no Império")],
        "relacionar as comemorações cívicas à construção da identidade nacional.",
        "a palavra \"unânime\" e a referência a todo o país.",
        "C mistura temas do período (Independência e abolição) com cronologia errada.",
        "Compare o 7 de Setembro com outras datas nacionais (21 de abril, 15 de novembro, 20 de novembro) e quem cada uma celebra.",
        "O bicentenário da Independência (2022) provocou debates sobre quem foi lembrado e quem foi esquecido."),
    "42": ficha(
        42, "Halliday e a Guerra Fria como conflito intersistêmico",
        "Texto de Fred Halliday: a **Guerra Fria** foi produto da **heterogeneidade** do sistema internacional (dois "
        "sistemas com organização interna e prática internacional diferentes) e só poderia terminar com nova "
        "homogeneidade: não pelo compromisso ou convergência, mas **com a prevalência de um sistema sobre o outro**.\n\n"
        "A pergunta: como essa caracterização leva a interpretar a Guerra Fria?",
        "Se só acaba quando um sistema vence o outro, a Guerra Fria é um **conflito entre sistemas** (capitalismo e "
        "socialismo), em que os dois lados **competem até o fim** por influência mundial. Resposta **C**.",
        {"A": "O texto nega o acordo: o fim viria pela prevalência, não pela negociação.",
         "B": "O texto descarta a convergência; não houve sistema híbrido.",
         "D": "O texto fala de dois sistemas em disputa, não de um compromisso capitalista de transformar o outro.",
         "E": "A Guerra Fria não teve enfrentamento bélico direto entre as superpotências."},
        "O texto diz como a Guerra Fria poderia terminar. Que tipo de conflito só acaba quando um lado prevalece?",
        [cl(HIS, ORG, "Geopolítica e conflitos entre os séculos XIX e XX", "Guerra Fria como disputa entre sistemas")],
        "interpretar a Guerra Fria como conflito intersistêmico.",
        "a frase \"somente com a prevalência de um destes sistemas sobre o outro\".",
        "E usa \"enfrentamento bélico\", o que contraria o próprio nome \"Guerra Fria\".",
        "Peça aos alunos que listem as arenas da disputa (corrida espacial, armamentista, esportes, cinema).",
        "A rivalidade EUA-China é chamada por alguns de \"nova Guerra Fria\"; vale discutir se há dois sistemas em disputa."),
    "43": ficha(
        43, "Carole Pateman e a democracia participativa",
        "Texto de Carole Pateman: na teoria da **democracia participativa**, instituições representativas nacionais "
        "**não bastam**; a participação de todos precisa ocorrer em **outras esferas**, para que as atitudes "
        "necessárias se desenvolvam. A principal função da participação é **educativa**.\n\n"
        "A pergunta: a associação entre participação e educação tem como fundamento o quê?",
        "Participando (em associações, conselhos, escolas, locais de trabalho), as pessoas aprendem a participar e "
        "se tornam cidadãs mais atuantes: é a **ampliação da cidadania ativa**. Resposta **D**.",
        {"A": "O texto fala de todas as pessoas, não da ascensão de uma camada social.",
         "B": "A teoria valoriza esferas além dos partidos e do sistema representativo.",
         "C": "O foco é a formação dos cidadãos, não a eficiência administrativa.",
         "E": "O texto diz que as instituições representativas (como o Legislativo) não bastam."},
        "Se a participação \"educa\", ela forma que tipo de cidadão?",
        [cl(SOC, SOCC, "Poder, Estado e cidadania", "Democracia participativa"),
         cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "Participação e cidadania ativa")],
        "relacionar participação, educação política e cidadania ativa.",
        "o texto diz que só a representação nacional não basta.",
        "E atrai quem associa democracia apenas a eleições e parlamento.",
        "Organize uma assembleia de turma ou um grêmio e discuta o que se aprende participando.",
        "Orçamento participativo e conselhos municipais (saúde, educação) são exemplos de democracia participativa no Brasil."),
    "44": ficha(
        44, "Palestina sob mandato britânico entre as guerras",
        "**Texto I** (Gattaz): entre 1931 e 1935 a imigração judaica para a Palestina passou de 4 000 para mais de "
        "60 000 por ano; em vinte anos, a população judaica foi de menos de 10% para mais de 30%. **Texto II** "
        "(Hobsbawm): a Grã-Bretanha administrou a **Palestina diretamente**, tentando em vão conciliar **promessas "
        "aos judeus sionistas** (em troca de apoio contra a Alemanha) e **aos árabes** (contra os turcos).\n\n"
        "A pergunta: qual era a orientação da política britânica para a região?",
        "A Grã-Bretanha prometeu apoio a um \"lar nacional judaico\" (Declaração Balfour, 1917) e facilitou a imigração, "
        "contando com um futuro **Estado aliado** numa região estratégica (Canal de Suez, rota para a Índia). "
        "Resposta **A** (gabarito oficial).",
        {"B": "A política britânica era estratégica, não religiosa; os textos não falam em ocupar lugares sagrados.",
         "C": "O socialismo não aparece nos textos; os conflitos eram entre árabes, judeus e o império britânico.",
         "D": "Os textos tratam de promessas políticas e imigração, não de comércio.",
         "E": "O petróleo não é citado nos textos."},
        "Os textos falam de promessas \"em troca de apoio\". O que a Grã-Bretanha queria ter na região?",
        [cl(HIS, ORG, "Geopolítica e conflitos entre os séculos XIX e XX", "Mandato britânico da Palestina")],
        "relacionar a política britânica na Palestina à busca de aliados estratégicos no entreguerras.",
        "o Texto II explica que as promessas eram feitas em troca de apoio.",
        "E é tentadora porque o petróleo é tema clássico do Oriente Médio, mas não aparece nos textos.",
        "Monte uma linha do tempo: Acordo Sykes-Picot (1916), Declaração Balfour (1917), mandato (1920-1948), criação de Israel.",
        "A guerra em Gaza iniciada em 2023 tem raízes nas promessas contraditórias do período do mandato britânico.",
        extra_est=(rec("folhape_palestina", "analise", "Agência Brasil / Folha de Pernambuco"),),
        extra_prof=("folhape_palestina",)),
    "45": ficha(
        45, "tirinha dos Malvados sobre TV e internet",
        "Tirinha **Malvados** (Quadrinhos dos anos 10): um homem pergunta \"Não gosta de TV, Ana?\". Ana, no "
        "computador, responde: \"A internet tem infinitos canais de TV\". Ele retruca: \"**E como você decide quem vai "
        "lhe manipular?**\"\n\n"
        "A pergunta: comparando os dois veículos, a tirinha destaca o quê?",
        "Na TV o espectador recebe o que a emissora escolhe; na internet, com infinitos canais, é o **internauta quem "
        "escolhe** o que ver. A tirinha destaca essa **autonomia na busca de informações**, ainda que, com ironia, "
        "lembre que a manipulação pode continuar. Resposta **E**.",
        {"A": "A tirinha não diz que a internet resiste à adulteração; sugere o contrário (manipulação).",
         "B": "A tirinha não trata de programas de entretenimento da TV aberta.",
         "C": "A fala final põe em dúvida a confiança, tanto na TV quanto na internet.",
         "D": "\"Quem vai lhe manipular\" questiona a credibilidade das fontes on-line."},
        "Na internet, quem escolhe o canal? Repare no verbo \"decide\" da última fala.",
        [cl(SOC, SOCC, "Indústria cultural e meios de comunicação", "TV, internet e autonomia do usuário"),
         cl(GEO, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, "
            "políticas e sociais", "Comunicação em rede")],
        "comparar TV e internet quanto ao papel do usuário na escolha de informações.",
        "o verbo \"decide\" na fala final.",
        "a ironia da tirinha leva alguns a marcar D (credibilidade), mas a tirinha a questiona.",
        "Debata com a turma quem decide o que aparece no feed: o usuário ou o algoritmo?",
        "Algoritmos de recomendação e bolhas de informação relativizam a \"autonomia\" do internauta."),
}

salvar(PROVA, F)
