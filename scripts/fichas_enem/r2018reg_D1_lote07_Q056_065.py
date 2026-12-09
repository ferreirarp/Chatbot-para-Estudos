#!/usr/bin/env python3
"""ENEM 2018, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 56 a 65."""
from base import cl, mc, salvar
from r2018reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar

registrar()
HIS, GEO, SOC = "História", "Geografia", "Sociologia"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
PROD = "Características e transformações das estruturas produtivas"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
HPER = "História: períodos e historiografia (complemento)"
GCON = "Geografia: conceitos e população (complemento)"

F = {
    "56": mc(
        "Definição de **anamorfose**: transformação cartográfica em que a forma dos objetos é distorcida para realçar o tema; a área de cada unidade espacial é alterada **proporcionalmente ao respectivo valor**. Alternativas: (A) bloco-diagrama de uma paisagem de cerrado; (B) esquema de curvas de nível de um relevo; (C) mapa das Américas feito de quadradinhos, com os Estados Unidos enormes e os países da América do Sul pequenos; (D) perfil de vegetação; (E) mapa de ruas do centro de São Paulo com um percurso.\n\nA pergunta: em qual representação a técnica foi aplicada?",
        "Na anamorfose os países mudam de tamanho conforme um dado (população, PIB etc.), não conforme a área real. No mapa C, os EUA aparecem muito maiores e o Brasil bem menor do que são de verdade: os tamanhos foram distorcidos para mostrar um tema. Resposta **C**.",
        {"A": "O bloco-diagrama mostra a paisagem em perspectiva, sem distorcer áreas por um dado.",
         "B": "As curvas de nível representam o relevo pela altitude, mantendo as formas reais.",
         "D": "O perfil mostra a vegetação ao longo de um corte do terreno; não há dado distorcendo áreas.",
         "E": "É um mapa urbano com um trajeto; as quadras mantêm suas proporções reais."},
        "Procure a figura em que um país está de um tamanho que não corresponde à área real dele.",
        recs(56, "A"),
        [cl(GEO, "Representação espacial", "Projeções cartográficas", "Anamorfose: mapa com áreas proporcionais a um dado"),
         cl(GEO, GCON, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Formas de representação do espaço")],
        "**Objetivo:** reconhecer uma técnica cartográfica a partir de sua definição.\n\n**O que facilita:** o mapa C é visivelmente distorcido.\n\n**O que dificulta:** o aluno precisa saber que as outras figuras são outras formas de representação (bloco-diagrama, curvas de nível, perfil)."
        + inep(56),
        "Peça que a turma pinte um mapa-múndi de quadradinhos em que cada quadrado vale 10 milhões de habitantes e compare com o mapa comum.",
        "Anamorfoses aparecem em reportagens de eleições e de economia para mostrar o peso de população ou riqueza de cada país ou estado.",
        recsp(56),
        fontes(56)),
    "57": mc(
        "Texto sobre mulheres do Ceará no século XIX: a poetisa Emília Freitas subiu a um palanque e ofereceu sua pena \"guiada pelo poder da vontade\"; Maria Tomásia fazia orações que levantavam os ouvintes; Francisca Clotilde declamava poemas. Essas \"angélicas senhoras\" **levantavam dinheiro para comprar liberdades** e tentavam convencer os donos de escravos a dar **alforrias** gratuitas.\n\nA pergunta: a que movimento essas práticas culturais remetem?",
        "Comprar liberdades e convencer senhores a libertar escravizados (alforria) são ações do **movimento abolicionista**. O Ceará foi a primeira província a abolir a escravidão, em 1884, com participação de mulheres em sociedades como a das Cearenses Libertadoras. Resposta **E**.",
        {"A": "As protagonistas são mulheres, mas a causa delas era a libertação dos escravizados, não os direitos das mulheres.",
         "B": "O sufragismo lutava pelo voto feminino; o texto não fala de voto.",
         "C": "Não há defesa do socialismo no texto.",
         "D": "O texto não fala de fim da monarquia."},
        "O que elas compravam com o dinheiro arrecadado? \"Liberdades\" e \"alforrias\" são palavras de qual luta?",
        recs(57),
        [cl(HIS, ORG, "Grupos sociais em conflito no Brasil imperial e a construção da nação", "Abolicionismo no Ceará e a participação feminina"),
         cl(HIS, HPER, "Brasil Império", "Campanha abolicionista (década de 1880)")],
        "**Objetivo:** associar práticas descritas a um movimento histórico.\n\n**O que facilita:** as palavras \"liberdades\" e \"alforrias\".\n\n**O que dificulta:** A e B atraem porque as protagonistas são mulheres."
        + inep(57),
        "Pesquise com a turma por que o Ceará é chamado de \"Terra da Luz\" e quem foi o jangadeiro Francisco José do Nascimento, o Dragão do Mar.",
        "Maria Tomásia Figueira Lima presidiu a Sociedade das Cearenses Libertadoras (1882); o resgate da atuação de mulheres no abolicionismo cresceu na pesquisa histórica recente.",
        recsp(57),
        fontes(57)),
    "58": mc(
        "Trecho do discurso de João Goulart no **comício da Central do Brasil** (13 de março de 1964): \"A democracia que eles pretendem é a democracia dos privilégios, a democracia da intolerância e do ódio. A democracia que eles querem é para liquidar com a Petrobras, é a democracia dos monopólios [...]\". A democracia \"jamais poderia ser ameaçada pelo povo, quando o povo livremente vem para as praças\".\n\nA pergunta: num momento de radicalização política, o que a retórica de Goulart buscava justificar?",
        "No comício, diante de milhares de trabalhadores, Jango defendeu as **reformas de base** (agrária, urbana, bancária, educacional). Ao opor a \"democracia dos privilégios\" dos adversários à democracia do povo nas ruas, ele usava a mobilização popular para pressionar o Congresso: justificava **aprovar os projetos reformistas para atender à mobilização de setores trabalhistas**. Resposta **D**.",
        {"A": "Jango não buscava a adesão das elites; ele as atacava (\"democracia dos privilégios\").",
         "B": "Ele critica monopólios internacionais, mas o objetivo do discurso não era conservar direitos, e sim promover reformas.",
         "C": "O discurso não fala em regular os meios de comunicação.",
         "E": "É o contrário: ele defende a Petrobras, empresa estatal, contra quem quer \"liquidá-la\"."},
        "Lembre o que Jango anunciou no comício de 13 de março de 1964. Quem estava na plateia?",
        recs(58, "A"),
        [cl(HIS, HPER, "República populista (1945-1964)", "Comício da Central e as reformas de base"),
         cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Radicalização política antes do golpe de 1964")],
        "**Objetivo:** relacionar um discurso ao contexto político do governo Goulart.\n\n**O que facilita:** as menções ao povo nas praças e à Petrobras.\n\n**O que dificulta:** é preciso conhecer as reformas de base, que não aparecem no trecho. Foi uma questão difícil, segundo os dados do INEP."
        + inep(58),
        "Compare o comício da Central (13/3/1964) com a Marcha da Família com Deus pela Liberdade (19/3/1964) e discuta a polarização daquele mês.",
        "A reforma agrária e a reforma tributária, temas das reformas de base, seguem em debate no Congresso; a reforma tributária sobre o consumo foi aprovada em 2023.",
        recsp(58),
        fontes(58)),
    "59": mc(
        "Trecho de Ronaldo Vainfas: a rebelião luso-brasileira em Pernambuco foi tramada em 1644 e explodiu em 13 de junho de 1645. \"Uma das primeiras medidas de João Fernandes [Vieira] foi **decretar nulas as dívidas que os rebeldes tinham com os holandeses**. Houve grande adesão da 'nobreza da terra'\".\n\nA pergunta: o desencadeamento dessa revolta (a Insurreição Pernambucana) resultou de quê?",
        "A \"nobreza da terra\" eram os senhores de engenho, que haviam tomado empréstimos dos holandeses (da Companhia das Índias Ocidentais) e estavam endividados. Anular as dívidas atraiu esses senhores para a revolta. Ela resultou do **interesse econômico dos senhores de engenho**. Resposta **E**.",
        {"A": "O texto não fala de fraqueza militar holandesa; a guerra contra eles durou até 1654.",
         "B": "O tráfico africano era parte da economia açucareira, mas o texto liga a revolta às dívidas.",
         "C": "Os credores eram holandeses (flamengos), e a revolta era contra eles, não financiada por eles.",
         "D": "Em 1640 Portugal tinha se separado da Espanha; não havia diplomacia ibérica conjunta, e o texto não fala disso."},
        "Qual foi a primeira medida do líder rebelde? Quem ganhava com ela?",
        recs(59, "A"),
        [cl(HIS, HPER, "Brasil Colônia", "Insurreição Pernambucana (1645) e as dívidas com os holandeses"),
         cl(HIS, PROD, "Economia agro-exportadora brasileira", "Senhores de engenho e o domínio holandês")],
        "**Objetivo:** identificar a motivação econômica de uma revolta colonial.\n\n**O que facilita:** a anulação das dívidas e a \"nobreza da terra\".\n\n**O que dificulta:** é preciso saber que \"nobreza da terra\" designa os senhores de engenho."
        + inep(59),
        "Peça que a turma investigue o que Maurício de Nassau fez em Recife e por que a saída dele (1644) piorou a situação dos senhores endividados.",
        "A Batalha dos Guararapes (1648-1649), parte dessa guerra, é lembrada como marco da formação do Exército Brasileiro.",
        recsp(59),
        fontes(59)),
    "60": mc(
        "Reportagem do *Le Monde Diplomatique Brasil* (2015): em Beirute (Líbano), perguntado onde estão os refugiados sírios, um homem responde: \"**em todos os lugares e em lugar nenhum**\". Famílias comem sobre jornais em calçadas e debaixo de prédios; vez ou outra se vê uma tenda do **ACNUR** (agência da ONU para refugiados) num terreno vago.\n\nA pergunta: que processo explica essa crise humanitária?",
        "Os sírios fugiram da guerra civil iniciada em 2011 e ficaram sem lugar: perderam seu território e não têm um novo. É a **desterritorialização forçada de populações afetadas por conflitos armados**. Resposta **E**.",
        {"A": "Não houve catástrofe natural; a causa foi a guerra.",
         "B": "Não se trata de mistura cultural de grupos homogêneos; trata-se de fuga.",
         "C": "As famílias não são militantes nem estão se desmobilizando; são civis.",
         "D": "Não é peregrinação religiosa."},
        "Quem é atendido pelo ACNUR? Refugiados são pessoas que fugiram de quê?",
        recs(60, "A"),
        [cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Refugiados sírios e desterritorialização"),
         cl(GEO, GCON, "População e demografia", "Migrações forçadas")],
        "**Objetivo:** explicar uma crise humanitária pelo processo geográfico envolvido.\n\n**O que facilita:** a sigla ACNUR e o contexto sírio.\n\n**O que dificulta:** o termo \"desterritorialização\"; mas foi uma questão fácil, segundo os dados do INEP."
        + inep(60),
        "Mostre num mapa os principais destinos dos refugiados sírios (Turquia, Líbano, Jordânia, Europa) e discuta por que a maioria fica em países vizinhos.",
        "O regime de Bashar al-Assad caiu em dezembro de 2024; o retorno dos refugiados sírios é um dos grandes desafios do país. O Brasil também acolhe refugiados, como venezuelanos e afegãos.",
        recsp(60),
        fontes(60)),
    "61": mc(
        "Trechos de programas de dois partidos das décadas de 1950 e 1960. PSD: é indispensável manter **clima propício à entrada de capitais estrangeiros**, com normas para **reter no país a maior parte dos lucros**. UDN: **apelar para o capital estrangeiro**, necessário à reconstrução nacional e ao aproveitamento das reservas, dando-lhe tratamento equitativo e **liberdade para a saída dos juros**.\n\nA pergunta: em que os dois programas convergiam?",
        "Os dois querem atrair capital estrangeiro; divergem sobre a saída dos lucros (o PSD quer reter, a UDN quer liberdade de saída). O ponto comum é a **captação de recursos do exterior**. Resposta **E**.",
        {"A": "O PSD quer normas que disciplinem os investimentos; não defende autonomia total das multinacionais.",
         "B": "Nenhum dos trechos fala de impostos.",
         "C": "Reservas cambiais não são mencionadas.",
         "D": "A liberdade de remessa é defendida pela UDN, mas o PSD quer reter os lucros no país; não há convergência aí."},
        "Sublinhe o que cada partido diz sobre o capital estrangeiro. Em que os dois concordam? Em que discordam?",
        recs(61, "D"),
        [cl(HIS, HPER, "República populista (1945-1964)", "PSD e UDN diante do capital estrangeiro"),
         cl(HIS, PROD, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Capital estrangeiro e desenvolvimentismo")],
        "**Objetivo:** comparar documentos e identificar o ponto de convergência.\n\n**O que facilita:** os dois textos falam de capital estrangeiro.\n\n**O que dificulta:** D é a posição de apenas um dos partidos; quem lê só o texto II marca D."
        + inep(61),
        "Monte com a turma uma tabela \"concordam / discordam\" para os dois programas e relacione com o Plano de Metas de JK.",
        "O debate sobre a tributação de lucros e dividendos enviados ao exterior e sobre o investimento estrangeiro no Brasil continua atual.",
        recsp(61),
        fontes(61)),
    "62": mc(
        "Trecho de Peter Demant sobre Israel: desde 1967 a esquerda sionista defende que Israel deixe a Cisjordânia e a Faixa de Gaza, por uma lógica demográfica: como a natalidade árabe é muito maior, anexar os territórios palestinos levaria, em uma ou duas gerações, a uma **maioria árabe \"entre o rio e o mar\"**.\n\nA pergunta: que aspecto da condução política desse Estado a preocupação revela?",
        "A preocupação é perder a maioria judaica no território controlado por Israel. O argumento para devolver os territórios não é a paz ou o direito internacional, mas manter um grupo étnico predominante. É a **busca da preeminência (predomínio) étnica sobre o espaço nacional**. Resposta **B**.",
        {"A": "O texto não fala em Israel abdicar de interferência militar.",
         "C": "Não há menção a blocos regionais.",
         "D": "O texto não trata de rompimento com potências globais.",
         "E": "O argumento é demográfico, não o cumprimento de resoluções da ONU."},
        "Qual é o medo descrito no texto? Uma maioria de qual grupo?",
        recs(62, "E"),
        [cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Questão demográfica no conflito israelo-palestino"),
         cl(GEO, GCON, "População e demografia", "Natalidade e geopolítica")],
        "**Objetivo:** interpretar o argumento demográfico na geopolítica de Israel.\n\n**O que facilita:** o texto é direto sobre a maioria árabe.\n\n**O que dificulta:** E parece \"politicamente correta\", mas não tem base no texto."
        + inep(62),
        "Mostre mapas de Israel e dos territórios palestinos em 1947, 1967 e hoje, e discuta como a ocupação e os assentamentos mudaram a situação.",
        "A guerra em Gaza iniciada em outubro de 2023 provocou grave crise humanitária e reacendeu o debate sobre a solução de dois Estados.",
        recsp(62),
        fontes(62)),
    "63": mc(
        "Mapa-múndi \"Trajetória de ciclones tropicais\": as trajetórias se concentram sobre os oceanos tropicais (Atlântico Norte, Pacífico, Índico), quase não aparecem perto da linha do Equador e praticamente não existem no Atlântico Sul.\n\nA pergunta: qual característica do meio físico é condição necessária para a distribuição espacial desse fenômeno?",
        "Ciclones são centros de **baixa pressão** muito intensos: o ar quente e úmido sobe sobre águas oceânicas aquecidas, e o ar das áreas vizinhas, de pressão mais alta, corre para o centro, girando. Sem **diferença acentuada de pressão atmosférica**, não há ciclone. Resposta **C**.",
        {"A": "Os ciclones se formam sobre o mar, onde não há vegetação.",
         "B": "Montanhas enfraquecem os ciclones quando eles chegam à terra; não os formam.",
         "D": "Os ciclones nascem sobre o oceano, não sobre superfícies continentais.",
         "E": "Correntes marinhas quentes ajudam a aquecer a água, mas a convergência de correntes não é condição para o fenômeno."},
        "Vento é ar se movendo de onde a pressão é alta para onde é baixa. Um ciclone é um vento muito forte girando. O que é necessário?",
        recs(63, "C"),
        [cl(GEO, NAT, "Situação geral da atmosfera e classificação climática", "Ciclones tropicais e pressão atmosférica"),
         cl(GEO, "Representação espacial", "Projeções cartográficas", "Leitura de mapa temático de trajetórias")],
        "**Objetivo:** relacionar a distribuição de um fenômeno atmosférico à sua condição física.\n\n**O que facilita:** o aluno que sabe que ciclone é baixa pressão.\n\n**O que dificulta:** o mapa mostra os oceanos, o que leva a pensar em correntes marinhas (E). Foi uma questão difícil, segundo os dados do INEP."
        + inep(63),
        "Faça o experimento da garrafa com água girando (vórtice) ou mostre imagens de satélite de um furacão com o olho no centro, onde a pressão é mínima.",
        "Ciclones extratropicais e a tempestade Catarina (2004), raro ciclone tropical no Atlântico Sul, mostram que o Brasil também é afetado; o aquecimento dos oceanos tende a intensificar esses fenômenos.",
        recsp(63),
        fontes(63)),
    "64": mc(
        "Texto sobre as **bolsas de mandinga**, objetos de origem africana usados na Colônia: a insegurança física e espiritual gerava necessidade de **proteção** contra catástrofes, doenças, má sorte, violência urbana, roubos, brigas e feitiços; também serviam para trazer sorte, dinheiro e atrair mulheres. No começo do século XVIII o costume envolvia escravizados e também homens brancos.\n\nA pergunta: o que essa prática de matriz africana representava?",
        "Numa sociedade violenta, com pouca proteção do Estado e da medicina, as bolsas davam às pessoas uma sensação de segurança diante dos perigos. Eram um **instrumento para minimizar o sentimento de desamparo social**. Resposta **E**.",
        {"A": "As bolsas eram objetos de proteção pessoal, não parte de festas.",
         "B": "Não eram usadas pelos senhores para controlar escravizados; eram usadas pelos próprios escravizados e por brancos.",
         "C": "O texto não fala de resistência ao poder da monarquia.",
         "D": "A prática era de matriz africana e foi até perseguida pela Inquisição; não servia para converter ao catolicismo."},
        "Liste as coisas de que as pessoas queriam se proteger. O que todas têm em comum?",
        recs(64, "B"),
        [cl(HIS, DIV, "História cultural dos povos africanos", "Bolsas de mandinga no Brasil colonial"),
         cl(HIS, HPER, "Brasil Colônia", "Religiosidade popular e matrizes africanas")],
        "**Objetivo:** interpretar o sentido social de uma prática cultural.\n\n**O que facilita:** a palavra \"proteção\" e a lista de perigos.\n\n**O que dificulta:** C e B usam o tema da escravidão de forma plausível, mas sem apoio no texto."
        + inep(64),
        "Discuta com a turma amuletos usados hoje (fitinha do Bonfim, figa, olho grego) e o que eles têm em comum com as bolsas de mandinga.",
        "A Lei 10.639/2003 tornou obrigatório o ensino de história e cultura afro-brasileira; casos de intolerância contra religiões de matriz africana ainda são frequentes.",
        recsp(64),
        fontes(64)),
    "65": mc(
        "Texto sobre portos: eles sempre responderam ao comércio de grande volume e se modernizaram conforme a localização frente a extensas hinterlândias (áreas de influência), a conexão com redes de transporte e, hoje, a tecnologia, tornando-se \"pontas de lança de uma economia globalizada que **comprime o tempo** em nome da produtividade e da competitividade\".\n\nA pergunta: que mudança permitiu aos portos se adequarem a essas novas necessidades?",
        "O contêiner padronizou as cargas: guindastes, navios, trens e caminhões passaram a carregar e descarregar caixas iguais em pouco tempo, ligando o porto às redes de transporte. A mudança foi a **intensificação do uso de contêineres**. Resposta **A**.",
        {"B": "Os contêineres exigem grandes pátios de estocagem, não áreas compactadas.",
         "C": "Burocracia atrasa o comércio; é o contrário de \"comprimir o tempo\".",
         "D": "Navios maiores exigem atracadouros **mais** profundos.",
         "E": "Os cargueiros ficaram mais especializados (porta-contêineres, graneleiros, petroleiros), não menos."},
        "O texto fala em \"comprimir o tempo\". O que acelerou o carregamento dos navios a partir da segunda metade do século XX?",
        recs(65, "B"),
        [cl(GEO, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Modernização portuária e conteinerização"),
         cl(GEO, PROD, "Diferentes formas de organização da produção", "Logística e circulação de mercadorias")],
        "**Objetivo:** relacionar inovações técnicas à circulação de mercadorias na globalização.\n\n**O que facilita:** a ideia de rapidez e produtividade.\n\n**O que dificulta:** o texto não menciona contêineres; é conhecimento prévio. Foi uma questão difícil, segundo os dados do INEP."
        + inep(65),
        "Mostre fotos do porto de Santos antes e depois dos contêineres e peça que a turma liste o que mudou no trabalho dos estivadores.",
        "O porto de Santos é o maior da América Latina; crises como o bloqueio do Canal de Suez (2021) mostraram a dependência do comércio global dos contêineres.",
        recsp(65),
        fontes(65)),
}

salvar(PROVA, F)
