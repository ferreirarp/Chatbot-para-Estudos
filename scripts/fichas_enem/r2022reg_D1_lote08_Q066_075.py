#!/usr/bin/env python3
"""ENEM 2022, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 66 a 75 (Ciências Humanas).

Sem buscas neste lote (limite de buscas da sessão esgotado): cada questão foi resolvida duas vezes
por caminhos diferentes (regra 8) e só cita fontes vistas nesta sessão.
"""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_regular_D1_CD1"
GEO, HIS, FIL, SOC_D = "Geografia", "História", "Filosofia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
EST = "Características e transformações das estruturas produtivas"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
GLOB = "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais"
POS = "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI"
FILC = "Filosofia: períodos e temas (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
GEOC = "Geografia: conceitos e população (complemento)"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2022/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao_comentada/enem/2022/1dia/enem2022_1dia.pdf"
SEM = ("\n\n**Pesquisa:** não foi possível consultar resoluções publicadas desta questão (limite de buscas da sessão); "
       "a resposta foi conferida duas vezes, pela leitura do texto e pela eliminação das demais alternativas, e bate com o gabarito oficial.")

novo("obj", "Resolução comentada do 1º dia do ENEM 2022 (Curso Objetivo, PDF)", OBJ, "comentario")
novo("desc72", "Resolução da questão 72 (Descomplica)", DESC.format(s="pesquisa-desenvolvida-retrata-seguinte-dinamica-populacional"), "comentario")
novo("portal_transito", "ENEM 2022: trânsito é tema de questão do exame (Portal do Trânsito)", "https://www.portaldotransito.com.br/noticias/conscientizacao/comportamento/enem-2022-transito-e-tema-de-questao-do-exame/?noamp=mobile", "artigo")
novo("ufrgs_palavra", "Palavra é chave que abre caminho (UFRGS, sobre línguas e saberes indígenas)", "https://www.ufrgs.br/sextante/palavra-e-chave-que-abre-caminho/", "artigo")


def fontes(*extra):
    return tuple(extra) + (OBJ,)


F = {
    "66": mc(
        "Os textos contam o debate no Senado sobre a lei de educação de 1827, que separava meninos e meninas nas escolas, com currículos diferentes.\n\n**Texto I:** o Visconde de Cayru defende que a matemática das meninas seja \"o mais enxuta possível\": para o \"belo sexo\", que não teria capacidade de ir longe, bastariam as quatro operações.\n\n**Texto II:** o Marquês de Santo Amaro defende currículo **idêntico** para meninas e meninos e diz que a oposição vem do \"arraigado e péssimo costume\" dos antigos, que nem queriam que as filhas aprendessem a ler.\n\nA pergunta: os pontos de vista divergentes se expressam, **respectivamente**, pela oposição entre o quê?",
        "Cayru (Texto I) quer **limitar** o que as meninas aprendem, decidindo por elas o que cabe a seu corpo e mente: é **dominação**. Santo Amaro (Texto II) defende que meninas e meninos aprendam o mesmo: é **igualdade humana**. A ordem bate: dominação de corpos (I) e igualdade humana (II). Resposta **C**.",
        {"A": "A ordem está invertida: \"liberdade\" combinaria com o Texto II e \"controle\" com o Texto I. E o debate não é sobre liberdade de gênero.",
         "B": "É a armadilha: as ideias aparecem, mas **na ordem errada**. \"Equidade\" é a posição do Texto II e \"imposição cultural\" a do Texto I.",
         "D": "Também invertida: \"restrição\" é a posição do Texto I e \"oportunidade\" a do Texto II; além disso, o debate é escolar, não profissional.",
         "E": "\"Exclusão de competências\" até descreve o Texto I, mas o Texto II não fala de participação política, e sim de acesso igual ao conhecimento."},
        "\"Respectivamente\" exige ordem: a primeira ideia vale para o Texto I e a segunda para o Texto II. Confira a ordem antes de marcar.",
        [],
        [cl(HIS, HISC, "Brasil Império", "Lei de 1827 e a educação diferenciada de meninas"),
         cl(SOC_D, SOCC, "Gênero e sexualidade", "Desigualdade de gênero no acesso ao conhecimento")],
        "**Objetivo:** comparar dois discursos históricos sobre a educação feminina.\n\n**O que facilita:** os dois textos são bem opostos.\n\n**O que dificulta:** foi uma das questões mais difíceis da prova. Várias alternativas têm ideias corretas **na ordem invertida**, e o vocabulário (\"dominação de corpos\") é abstrato.\n\n**Dados do INEP:** habilidade H14 de Ciências Humanas; dificuldade dificílima (nota equivalente 741)." + SEM,
        "Peça que os alunos reescrevam os dois discursos em linguagem atual e debatam: que argumentos parecidos com o de Cayru ainda aparecem hoje (\"menina não é boa em exatas\")? Mostre dados de participação feminina em cursos de engenharia e na Olimpíada de Matemática.",
        "Programas como Meninas nas Ciências e a criação de categorias femininas em olimpíadas científicas buscam reduzir a desigualdade de gênero nas áreas de exatas.",
        recp("obj"),
        fontes()),
    "67": mc(
        "A reportagem conta que, depois de **sete anos de ocupação** de um terreno abandonado em Santo André (SP), foram inaugurados os condomínios Novo Pinheirinho e Santos Dias, com a presença de representantes dos governos federal, estadual e municipal. O movimento ocupou o terreno em 2012 e vinha **reivindicando** o direito de usar o espaço para construir casas. O texto lembra que a Constituição, no art. 6º, **garante a todos o direito à moradia**.\n\nA pergunta: para que o movimento social usou essa estratégia?",
        "Ocupar um terreno abandonado e pressionar o poder público foi a forma de transformar em realidade um direito que está na Constituição: o **direito à moradia**. O movimento buscou **garantir o preceito constitucional**. Resposta **D**.\n\n*Preceito constitucional* é uma regra ou direito escrito na Constituição.",
        {"A": "Os três níveis de governo participaram da inauguração; o resultado foi uma parceria, não o enfraquecimento do poder público.",
         "B": "Economia solidária (cooperativas de trabalho e renda) não é o tema; o objetivo era moradia.",
         "C": "O terreno estava abandonado; o movimento não buscava controlar propriedade do Estado, e sim moradia.",
         "E": "É o oposto: ocupar terreno abandonado vai contra a especulação imobiliária (deixar terrenos vazios esperando valorizar)."},
        "Quando o texto cita a **Constituição**, a pergunta costuma ligar a ação a um direito. Ache o direito citado: moradia.",
        [],
        [cl(SOC_D, SOCC, "Movimentos sociais", "Movimento por moradia e ocupação de terreno abandonado"),
         cl(GEO, ORG, "Vida urbana", "Direito à moradia e função social da propriedade")],
        "**Objetivo:** reconhecer a finalidade da ação de um movimento social urbano.\n\n**O que facilita:** o texto cita o artigo da Constituição.\n\n**O que dificulta:** A e E podem atrair quem tem visão negativa de ocupações.\n\n**Dados do INEP:** habilidade H10 de Ciências Humanas; dificuldade mediana (nota equivalente 591)." + SEM,
        "Leia com a turma o art. 6º da Constituição (direitos sociais) e o princípio da função social da propriedade (art. 5º, XXIII). Discuta o que é um imóvel que \"não cumpre função social\".",
        "O déficit habitacional brasileiro é estimado em milhões de moradias pela Fundação João Pinheiro; programas como o Minha Casa, Minha Vida têm modalidades voltadas a entidades e movimentos.",
        recp("obj"),
        fontes()),
    "68": mc(
        "**Texto I:** a Marinha dos EUA, pela voz de Thomas Barnett, identifica uma ampla região \"potencialmente insubmissa\" às regras promovidas pelos Estados Unidos e pelo FMI, pela OMC e pelo Banco Mundial, muitas vezes por causa de instituições estatais frágeis.\n\n**Texto II:** um mapa-múndi mostra a \"brecha\" crítica do \"Novo Mapa do Pentágono\" (uma faixa que pega América Central e do Sul, África, Oriente Médio e partes da Ásia), além de áreas de **petróleo e gás** e de **alta variedade germoplásmica** (biodiversidade).\n\nA pergunta: que estratégia as preocupações do governo dos EUA evidenciam?",
        "A região que preocupa os EUA é justamente a que concentra **petróleo, gás e biodiversidade** e que não segue as regras econômicas do FMI, da OMC e do Banco Mundial. A ideia é trazer essas áreas para dentro dessas regras, garantindo acesso a recursos e mercados. É uma estratégia de **ampliação de influência econômica**. Resposta **D**.",
        {"A": "O texto não fala de compartilhar tecnologia.",
         "B": "É o contrário: a preocupação é com regiões que **escapam** às regras financeiras dos EUA e do FMI.",
         "C": "Intercâmbio cultural não aparece no texto nem no mapa.",
         "E": "O mapa marca recursos naturais como **interesse estratégico**, não como algo a preservar."},
        "Cruze o texto com a legenda do mapa: \"insubmissa às normas do FMI/OMC\" + \"petróleo, gás, germoplasma\" = interesse econômico.",
        [],
        [cl(GEO, ORG, POS, "Novo Mapa do Pentágono e a geopolítica dos recursos"),
         cl(GEO, EST, GLOB, "Hegemonia dos EUA e instituições financeiras internacionais")],
        "**Objetivo:** interpretar um mapa geopolítico junto com um texto sobre a estratégia dos EUA.\n\n**O que facilita:** a legenda do mapa destaca recursos naturais.\n\n**O que dificulta:** \"germoplasma\" é termo pouco conhecido (material genético de plantas e animais, ou seja, biodiversidade); E pode atrair por causa dos recursos naturais.\n\n**Dados do INEP:** habilidade H7 de Ciências Humanas; dificuldade fácil (nota equivalente 563)." + SEM,
        "Peça que os alunos sobreponham ao mapa as principais intervenções militares dos EUA desde 2001 e as maiores reservas de petróleo. Discuta o conceito de hegemonia.",
        "A disputa por minerais críticos (lítio, terras raras) e a rivalidade entre EUA e China renovam a geopolítica dos recursos naturais na América do Sul e na África.",
        recp("obj"),
        fontes()),
    "69": mc(
        "Em 2014, ao anunciar a anexação da **Crimeia**, Vladimir Putin disse: \"na mente e no coração do **povo**, a Crimeia sempre foi uma porção inseparável da Rússia\". Essa convicção \"foi passada de geração em geração\", apesar de todas as mudanças do século XX.\n\nA pergunta: a que argumento Putin apela para justificar a anexação?",
        "Putin não usa argumento jurídico ou militar: ele diz que o **povo** da Crimeia sempre se sentiu russo. Na península, a maioria da população fala russo e se identifica como russa. O argumento é que pessoas com a **mesma língua e identidade** devem estar sob o **mesmo Estado**. Resposta **A**.",
        {"B": "O discurso não fala de imperialismo soviético nem de acomodação com vizinhos.",
         "C": "Organismos internacionais (como a ONU) não são mencionados.",
         "D": "Integração regional e livre circulação não aparecem; a anexação é o oposto de um acordo regional.",
         "E": "A Crimeia abriga a frota russa do Mar Negro, mas o discurso não fala em expulsar forças ocidentais; apela para a identidade do povo."},
        "Procure no discurso **quem** sustenta a pertença (\"o povo\", \"geração em geração\"). É um argumento de identidade nacional.",
        [],
        [cl(GEO, ORG, POS, "Anexação da Crimeia e o argumento da identidade russa"),
         cl(HIS, ORG, "Geopolítica e conflitos entre os séculos XIX e XX", "Nacionalismo e fronteiras após o fim da URSS")],
        "**Objetivo:** identificar o argumento nacionalista num discurso político.\n\n**O que facilita:** a palavra \"povo\" e a ideia de herança entre gerações.\n\n**O que dificulta:** exige saber que a Crimeia tem maioria de língua russa; E atrai quem conhece a base naval de Sebastopol.\n\n**Dados do INEP:** habilidade H15 de Ciências Humanas; dificuldade difícil (nota equivalente 652)." + SEM,
        "Mostre num mapa a Crimeia e a distribuição de falantes de russo na Ucrânia. Discuta outros casos em que a identidade de um povo foi usada para justificar mudanças de fronteira.",
        "A anexação de 2014 antecedeu a invasão russa da Ucrânia em fevereiro de 2022, que reacendeu o debate sobre soberania e nacionalismo na Europa.",
        recp("obj"),
        fontes()),
    "70": mc(
        "**Texto I** define **interseccionalidade**: o cruzamento de desigualdades que gera padrões complexos de discriminação.\n\n**Texto II** (IBGE, 2017) mostra a proporção de pessoas abaixo da linha de pobreza por arranjo domiciliar: **mulher sem cônjuge com filhos até 14 anos: 56,9%**; sendo **mulher preta ou parda** nessa situação: **64,4%**; **mulher branca**: **41,5%**; casal com filhos: 30,4%; outros: 21,0%; unipessoal: 11,6%; casal sem filho: 10,0%.\n\nA pergunta: que fatores intensificam a discriminação?",
        "O grupo mais pobre é o das **mulheres** que criam filhos sozinhas, e dentro dele a pobreza é bem maior entre as **pretas ou pardas** (64,4%) do que entre as brancas (41,5%). O cruzamento de **gênero** e **raça** agrava a desigualdade: é a interseccionalidade. Resposta **A**.",
        {"B": "Os dados falam de arranjo domiciliar (quem mora com quem), não de condições de habitação; e a categoria usada é cor/raça, não etnia.",
         "C": "Estar sem cônjuge e ter filhos pequenos aparece, mas a comparação que mostra o cruzamento de desigualdades é entre mulheres pretas/pardas e brancas.",
         "D": "Profissão e sexualidade não aparecem nos dados.",
         "E": "Escolaridade não aparece; ter filhos aparece, mas o destaque do gráfico é a diferença por cor entre as mulheres."},
        "Procure no gráfico a **subdivisão** que mostra a maior diferença: 64,4% × 41,5%, mudando só a cor. Junte isso a \"mulher\": gênero + raça.",
        [],
        [cl(SOC_D, SOCC, "Relações étnico-raciais", "Interseccionalidade: raça e pobreza"),
         cl(SOC_D, SOCC, "Gênero e sexualidade", "Mulheres chefes de família e linha de pobreza")],
        "**Objetivo:** aplicar o conceito de interseccionalidade a dados estatísticos.\n\n**O que facilita:** o gráfico destaca a divisão por cor dentro do grupo de mulheres.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova.\n\n**Dados do INEP:** habilidade H15 de Ciências Humanas; dificuldade na faixa \"para não zerar\" (nota equivalente 452)." + SEM,
        "Apresente o conceito de interseccionalidade (cunhado pela jurista Kimberlé Crenshaw) e peça que os alunos procurem outros dados do IBGE em que gênero e raça se cruzam (renda, desemprego, violência).",
        "Levantamentos do IBGE seguem mostrando que domicílios chefiados por mulheres negras estão entre os mais pobres do país; programas de transferência de renda priorizam esse grupo.",
        recp("obj"),
        fontes()),
    "71": mc(
        "O jurista Canotilho explica que o princípio básico do **Estado de direito** é eliminar o **arbítrio** no exercício do poder e garantir direitos dos indivíduos. Ninguém, nem presidente nem cidadão comum, está **acima da lei**; os governos democráticos exercem a autoridade **por meio da lei** e também estão sujeitos a ela.\n\nA pergunta: o que viola esse princípio nas sociedades contemporâneas?",
        "Suprimir eleições é o governante decidir, por conta própria, ficar no poder sem a escolha prevista em lei: é colocar-se **acima da lei** e agir com **arbítrio**. Isso viola o Estado de direito. Resposta **A**.",
        {"B": "A atuação de igrejas em áreas vulneráveis é ação da sociedade civil, permitida pela lei.",
         "C": "Projetos sociais em universidades não violam a lei; são atividades de extensão.",
         "D": "A concentração de renda é um problema social, mas não significa que alguém esteja acima da lei.",
         "E": "Regulamentar o trabalho por meio do Legislativo é justamente o Estado de direito funcionando: governar por meio da lei."},
        "Pergunte em cada alternativa: alguém está agindo **acima da lei** ou de forma arbitrária? Só uma tem esse traço.",
        [],
        [cl(FIL, FILC, "Filosofia política", "Estado de direito e eliminação do arbítrio"),
         cl(SOC_D, SOCC, "Poder, Estado e cidadania", "Eleições e limites ao poder dos governantes")],
        "**Objetivo:** reconhecer uma violação do princípio do Estado de direito.\n\n**O que facilita:** as demais alternativas descrevem ações legais.\n\n**O que dificulta:** D pode atrair quem confunde injustiça social com violação do Estado de direito.\n\n**Dados do INEP:** habilidade H23 de Ciências Humanas; dificuldade mediana (nota equivalente 598)." + SEM,
        "Peça que a turma pesquise golpes de Estado recentes no mundo e liste quais direitos foram suspensos. Compare com a separação de poderes na Constituição brasileira.",
        "Os ataques de 8 de janeiro de 2023 às sedes dos Três Poderes, em Brasília, levaram a debates e julgamentos sobre a defesa do Estado democrático de direito.",
        recp("obj"),
        fontes()),
    "72": mc(
        "A reportagem diz que, segundo o IBGE, no Sudeste 13% das pessoas levam **mais de uma hora para chegar ao trabalho**, e que os maiores percentuais estão nas regiões metropolitanas de São Paulo e do Rio. Marcelo acorda às 4h30, sai às 5h, pega trem às 5h20, chega à Central às 6h50, pega ônibus e chega ao trabalho às 7h10. Os **mais pobres** moram mais longe do emprego.\n\nA pergunta: que dinâmica populacional a pesquisa retrata?",
        "Marcelo sai de casa, vai para o trabalho em outro ponto da metrópole e volta no mesmo dia, todos os dias. Esse vaivém diário entre casa e trabalho (ou estudo) é o **movimento pendular**. Resposta **D**.\n\n*Movimento pendular* é o deslocamento diário de ida e volta entre a cidade onde se mora e a cidade onde se trabalha ou estuda.",
        {"A": "Fluxo de retorno é a volta de migrantes para sua região de origem, de forma definitiva.",
         "B": "Migração interna é mudar de residência dentro do país; Marcelo não muda de casa.",
         "C": "Mudança sazonal acontece em certas épocas do ano (como colheitas), não diariamente.",
         "E": "Deslocamento forçado é sair de casa por guerra, desastre ou perseguição."},
        "Vaivém **diário** casa-trabalho = pendular (como um pêndulo de relógio, que vai e volta).",
        [rec("desc72", "correta", "Descomplica"), rec("portal_transito", "enunciado", "Portal do Trânsito")],
        [cl(GEO, GEOC, "População e demografia", "Movimento pendular nas regiões metropolitanas"),
         cl(GEO, ORG, "Vida urbana", "Periferização e tempo de deslocamento casa-trabalho")],
        "**Objetivo:** identificar um tipo de movimento populacional.\n\n**O que facilita:** a rotina diária de Marcelo é detalhada.\n\n**O que dificulta:** B pode atrair quem não diferencia migração (mudar de casa) de deslocamento diário.\n\n**Dados do INEP:** habilidade H18 de Ciências Humanas; dificuldade mediana (nota equivalente 620).",
        "Peça que os alunos calculem quanto tempo gastam (e quanto gastam os pais) por dia no trajeto e comparem com os dados do IBGE. Discuta por que os mais pobres moram mais longe.",
        "A discussão sobre tarifa zero no transporte público e sobre trabalho remoto ganhou força como forma de reduzir o tempo e o custo do movimento pendular nas metrópoles.",
        recp("desc72", "portal_transito", "obj"),
        fontes(DESC.format(s="pesquisa-desenvolvida-retrata-seguinte-dinamica-populacional"))),
    "73": mc(
        "A historiadora Michelle Perrot diz que o **Primeiro de Maio de 1890**, o primeiro da Europa, foi resultado de um **ato político deliberado**. A manifestação mostra o lado voluntário da **construção de uma classe, a classe operária**, à qual os socialistas tentavam dar **unidade política e cultural** por meio de uma \"pedagogia da festa\", já experimentada pela Revolução Francesa.\n\nA pergunta: qual era o objetivo de fixar essa data comemorativa?",
        "A festa foi criada para que trabalhadores de vários lugares se reconhecessem como **uma só classe**, com interesses comuns. O objetivo era **afirmar uma identidade coletiva**: a dos operários. Resposta **B**.",
        {"A": "O Primeiro de Maio foi criado pelos socialistas para os operários; é o oposto de valorizar um sentimento burguês.",
         "C": "A data é internacional e de classe, não nacional.",
         "D": "A ideia de festa cívica vem da Revolução Francesa, mas aqui a comunidade a ser construída é a **classe operária**, não a comunidade de cidadãos de um país.",
         "E": "O texto destaca que a data **não** surgiu espontaneamente do povo: foi um ato político deliberado."},
        "A frase-chave é \"construção de uma classe\" com \"unidade política e cultural\". Unidade de um grupo = identidade coletiva.",
        [],
        [cl(HIS, ORG, "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX e XX", "Primeiro de Maio e a construção da classe operária"),
         cl(SOC_D, SOCC, "Trabalho e sociedade", "Festas e identidade de classe")],
        "**Objetivo:** reconhecer a função política de uma data comemorativa.\n\n**O que facilita:** a expressão \"construção de uma classe\".\n\n**O que dificulta:** D e C confundem quem associa festas a nações e à Revolução Francesa.\n\n**Dados do INEP:** habilidade H13 de Ciências Humanas; dificuldade mediana (nota equivalente 610)." + SEM,
        "Conte a origem do Primeiro de Maio (greves de Chicago em 1886 pela jornada de 8 horas) e compare com outras datas que constroem identidades (Dia da Consciência Negra, Dia Internacional da Mulher).",
        "O Dia do Trabalhador segue marcado por atos de centrais sindicais no Brasil; em 2024 e 2025, as pautas incluíram o fim da escala 6x1 e a regulação do trabalho por aplicativos.",
        recp("obj"),
        fontes()),
    "74": mc(
        "O mapa do *Atlas brasileiro de energia solar* (Inpe, 2006) mostra a **radiação solar global horizontal média anual** no Brasil, em kWh/m² por dia, numa escala de 3,15 a mais de 6,65. Os valores **mais altos** (tons mais claros) aparecem no **interior do Nordeste** (o sertão semiárido, entre Bahia, Pernambuco, Piauí e Ceará); os mais baixos, no litoral do Sul e em partes do Sudeste.\n\nA pergunta: que característica regional reduzida justifica o maior potencial de energia solar?",
        "O sertão nordestino é semiárido: chove pouco e, na maior parte do ano, o céu fica **sem nuvens**. Com menos nuvens no caminho, mais luz do Sol chega ao chão. A característica é a **reduzida nebulosidade atmosférica**. Resposta **C**.\n\n*Nebulosidade* é a quantidade de nuvens no céu.",
        {"A": "A declividade do relevo pouco influi na radiação média de uma grande região; o Nordeste interior não é mais plano que o Centro-Oeste, por exemplo.",
         "B": "A extensão longitudinal (no sentido leste-oeste) não explica a quantidade de sol que chega ao solo.",
         "D": "O semiárido tem **alta** irregularidade de chuvas (secas e chuvas concentradas), não reduzida.",
         "E": "O interior é justamente onde a continentalidade (distância do mar) é **maior**, não reduzida."},
        "Pense no que bloqueia a luz do Sol antes de chegar ao chão: as **nuvens**. Onde chove pouco, há pouca nuvem.",
        [],
        [cl(GEO, GEOC, "Fontes de energia e matriz energética", "Potencial de energia solar no semiárido"),
         cl(GEO, DOM, "Situação geral da atmosfera e classificação climática", "Clima semiárido e baixa nebulosidade")],
        "**Objetivo:** relacionar dados de radiação solar a características climáticas regionais.\n\n**O que facilita:** o mapa mostra claramente o máximo no sertão.\n\n**O que dificulta:** D e E usam traços reais do sertão (chuva irregular, interior do continente), mas com o sinal trocado (\"reduzida\").\n\n**Dados do INEP:** habilidade H6 de Ciências Humanas; dificuldade difícil (nota equivalente 703)." + SEM,
        "Peça que a turma localize no mapa a própria cidade e leia o valor de radiação. Calcule com eles quantos painéis seriam necessários para abastecer a escola, usando dados simples de um fabricante.",
        "A energia solar se tornou a segunda maior fonte da matriz elétrica brasileira em capacidade instalada; grandes usinas se concentram no Nordeste e no norte de Minas Gerais.",
        recp("obj"),
        fontes()),
    "75": mc(
        "A reportagem conta que o povo **Kambeba** é \"o povo das águas\": os mais velhos contam que ele nasceu de uma **gota-d'água** que caiu do céu, com um homem e uma mulher dentro. A escritora Márcia Wayna Kambeba lembra que ia todos os dias com o **pai** observar o rio; ele dizia \"**Ouça o rio**\" e \"Confie no rio e aprenda com ele\". Mais tarde, ela entendeu que o pai a apresentava à \"**sabedoria milenar** do rio\".\n\nA pergunta: o que o rio é para o povo Kambeba?",
        "O rio está na história de origem do povo, nos ensinamentos passados de pai para filha e na memória afetiva da escritora. É fonte de **identidade, saber e afeto**. Para os Kambeba, o rio é **patrimônio cultural e afetivo**. Resposta **E**.",
        {"A": "Tombamento e museu são formas oficiais de proteção; o texto fala de uma relação viva com o rio.",
         "B": "A narrativa de origem é sagrada, mas o texto vai além da religião: destaca o aprendizado e o vínculo familiar com o rio.",
         "C": "O rio não é paisagem bonita para contemplar; é algo que ensina e faz parte da identidade.",
         "D": "O rio é coletivo e milenar, não riqueza individual e passageira."},
        "Junte os elementos do texto: história de origem (cultura) + o pai ensinando a filha (afeto). A alternativa certa precisa dos dois.",
        [rec("ufrgs_palavra", "analise", "UFRGS")],
        [cl(HIS, DIV, "História dos povos indígenas e a formação sócio-cultural brasileira", "O povo Kambeba e o rio como patrimônio"),
         cl(SOC_D, DIV, "Cultura Material e imaterial", "Saberes indígenas e memória afetiva")],
        "**Objetivo:** reconhecer a relação cultural e afetiva de um povo indígena com o rio.\n\n**O que facilita:** o texto é cheio de marcas de afeto e de tradição.\n\n**O que dificulta:** B atrai por causa do mito de origem.\n\n**Dados do INEP:** habilidade H5 de Ciências Humanas; dificuldade mediana (nota equivalente 605)." + SEM,
        "Leia poemas de Márcia Wayna Kambeba e peça que os alunos escrevam sobre um lugar da cidade que é \"patrimônio afetivo\" para eles. Discuta a diferença entre patrimônio oficial (tombado) e patrimônio vivido.",
        "As secas extremas na Amazônia em 2023 e 2024 baixaram o Solimões e o rio Negro a níveis recordes, afetando comunidades ribeirinhas e indígenas que dependem do rio.",
        recp("obj"),
        fontes()),
}

salvar(PROVA, F)
