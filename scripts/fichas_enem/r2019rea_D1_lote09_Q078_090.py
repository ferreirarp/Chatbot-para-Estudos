#!/usr/bin/env python3
"""ENEM 2019, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 78 a 90 (Ciências Humanas).

Cada resposta foi conferida por dois caminhos (regra 8) e bate com o gabarito oficial. As resoluções
publicadas localizadas depois, em resultados de busca, estão registradas em r2019rea_D1_comum.py; a
questão 87 segue sem resolução específica localizada (só o índice da Plataforma Assaad).
"""
from base import cl, mc, rec, recp, salvar
from r2019rea_D1_comum import (DIV, EST, FIL, FILC, GEO, GEOC, HIS, HISC, NAT, ORG, PROVA, SOC, SOCC, ag, inep, pa)

SEM = ("\n\n**Resolução publicada:** não localizamos nesta pesquisa uma resolução específica desta questão; "
       "a resposta foi conferida por dois caminhos (eliminação das alternativas e leitura direta do texto) e coincide com o gabarito oficial.")
IDX = recp("assaad19_indice")
COM = ("\n\n**Resolução publicada:** há resolução comentada desta questão nos recursos; "
       "a resposta desta ficha foi conferida aqui por dois caminhos (eliminação das alternativas e leitura direta do texto) e coincide com o gabarito oficial.")

k78, u78 = pa("78", "acessibilidade no transporte urbano")
k79, u79 = pa("79", "Stuart Hall e a identidade multifacetada")
k80, u80 = pa("80", "africanos muçulmanos no Recife (Alufá Rufino)")
k81, u81 = pa("81", "Whitehead: o uso do conhecimento")
k82, u82 = pa("82", "Foucault: Sócrates e o cuidado de si")
k83, u83 = pa("83", "Bobbio e a democracia ateniense")
k84, u84 = pa("84", "inversão térmica")
k85, u85 = pa("85", "desenvolvimento e desmatamento da Amazônia")
k86, u86 = pa("86", "\"O progresso\", de Roberto e Erasmo Carlos")
k88, u88 = pa("88", "os caminhos da água da chuva e a vegetação")
k89, u89 = pa("89", "ressurgência em Cabo Frio")
k90, u90 = pa("90", "Aristóteles: a lei e o justo")
a81, v81 = ag("81", "Whitehead: o uso do conhecimento")
a83, v83 = ag("83", "Bobbio e a democracia ateniense")
a90, v90 = ag("90", "Aristóteles: a lei e o justo")

F = {
    "78": mc(
        "Texto do Ipea (2015): estima-se que **mais de 20% da população brasileira** tenha alguma dificuldade de locomoção (deficiência física, motora, sensorial ou condição transitória). Para que exerça plenamente o **direito constitucional de ir e vir**, os sistemas de transporte precisam ter **acessibilidade**, dentro dos conceitos do **desenho universal**.\n\nA pergunta: no meio urbano, o que as intervenções técnicas para essa inclusão devem promover?",
        "Rampas, pisos táteis, ônibus com elevador, calçadas adequadas: tudo isso permite que **todas** as pessoas usem ruas, transportes e prédios. A acessibilidade promove a **democratização do espaço público**. Resposta **B**.",
        {"A": "O texto trata de acesso aos espaços, não de ocupar a periferia.",
         "C": "Alargar rodovias não garante acessibilidade a pessoas com deficiência.",
         "D": "Monitorar fluxos não resolve as barreiras físicas.",
         "E": "O texto fala de transporte e locomoção, não de comunicação."},
        "Desenho universal = espaços que **todos** podem usar. O que isso faz com o espaço público?",
        [rec(k78, "correta", "Plataforma Assaad")],
        [cl(GEO, ORG, "Vida urbana", "Acessibilidade e mobilidade urbana"),
         cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "Direito de ir e vir das pessoas com deficiência")],
        "**Objetivo:** relacionar acessibilidade à democratização do espaço urbano.\n\n**O que facilita:** a ideia de direito de ir e vir.\n\n**O que dificulta:** quase nada; questão fácil.\n\n" + inep("H20", "fácil", 592) + COM,
        "Faça com a turma um levantamento das barreiras de acessibilidade no entorno da escola e proponha soluções.",
        "A Lei Brasileira de Inclusão (Lei 13.146/2015) estabelece regras de acessibilidade que ainda são descumpridas em muitas cidades.",
        recp(k78),
        (u78,)),
    "79": mc(
        "Texto de Stuart Hall (*A identidade cultural na pós-modernidade*): quanto mais a vida social é mediada pelo mercado global de estilos, pelas viagens, pela mídia e pelas redes, mais as identidades se tornam **desvinculadas de tempos, lugares, histórias e tradições** e parecem \"flutuar livremente\". Somos confrontados por **uma gama de diferentes identidades**, cada uma fazendo apelos a diferentes partes de nós, entre as quais parece possível escolher.\n\nA pergunta: que tipo de sujeito resulta dessa transformação identitária?",
        "Se o indivíduo é atravessado por várias identidades, que falam com \"diferentes partes\" dele, ele não tem uma identidade única e fixa: é um sujeito **multifacetado** (fragmentado). Resposta **D**.",
        {"A": "O texto não trata de generosidade ou altruísmo.",
         "B": "A ideia de escolha entre identidades não indica dependência.",
         "C": "As identidades se desvinculam de lugares e tradições, o que enfraquece o nacionalismo.",
         "E": "O texto diz que as identidades estão \"desalojadas\" dos lugares: é o oposto de territorializado."},
        "\"Diferentes identidades\", cada uma apelando a \"diferentes partes de nós\": um sujeito com muitas faces é...",
        [rec(k79, "correta", "Plataforma Assaad")],
        [cl(SOC, SOCC, "Cultura, identidade e alteridade", "Stuart Hall: identidades fragmentadas na pós-modernidade"),
         cl(SOC, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Globalização e desterritorialização das identidades")],
        "**Objetivo:** reconhecer o conceito de sujeito pós-moderno fragmentado.\n\n**O que facilita:** a expressão \"gama de diferentes identidades\".\n\n**O que dificulta:** é preciso associar as ideias do texto a um adjetivo abstrato.\n\n" + inep("H21", "mediana", 619) + COM,
        "Peça que os alunos listem os grupos a que pertencem (família, escola, torcida, redes sociais, religião) e discutam se têm uma ou várias identidades.",
        "As redes sociais, com perfis diferentes para públicos diferentes, são exemplo cotidiano das identidades múltiplas descritas por Hall.",
        recp(k79),
        (u79,)),
    "80": mc(
        "Texto de Reis, Gomes e Carvalho (*O Alufá Rufino*): africanos de Recife escrevem ao chefe de polícia: a população africana da província e do Império vem de diferentes lugares da África, com costumes e religiões diferentes; a que segue o **maometismo** (islamismo) é pequena; \"notando a necessidade de sustentarmos nosso culto e fundados ainda no **artigo 5º da Constituição do Império**, requeremos [...] **licença para exercermos o culto**\".\n\nA pergunta: qual era o objetivo do pedido, naquele contexto?",
        "A religião oficial do Império era a católica; a Constituição de 1824 (art. 5º) permitia outros cultos apenas em ambiente doméstico ou particular. Os africanos muçulmanos pediam licença para **professar uma fé alternativa** à oficial. Resposta **B**.",
        {"A": "O pedido é respeitoso e baseado na Constituição; não critica a religião oficial.",
         "C": "Não se pede direito de voto ou participação política, e sim liberdade de culto.",
         "D": "Eles eram muçulmanos (\"maometismo\"), não praticantes do candomblé.",
         "E": "É o contrário: eles querem **manter** sua tradição religiosa."},
        "\"Maometismo\" era o nome dado ao **islamismo**. O que os africanos pediam à polícia?",
        [rec(k80, "correta", "Plataforma Assaad")],
        [cl(HIS, DIV, "História cultural dos povos africanos", "Africanos muçulmanos no Brasil Império e liberdade de culto"),
         cl(HIS, HISC, "Brasil Império", "Constituição de 1824 e religião oficial")],
        "**Objetivo:** compreender o pedido de liberdade religiosa de africanos muçulmanos no Império.\n\n**O que facilita:** o pedido de \"licença para exercermos o culto\".\n\n**O que dificulta:** D atrai quem associa religiosidade africana apenas ao candomblé.\n\n" + inep("H22", "fácil", 593) + COM,
        "Relacione o texto à Revolta dos Malês (Salvador, 1835), organizada por africanos muçulmanos, e à repressão que se seguiu.",
        "Casos de intolerância religiosa contra religiões de matriz africana continuam sendo denunciados no Brasil, o que mantém atual o tema da liberdade de culto.",
        recp(k80),
        (u80,)),
    "81": mc(
        "Trecho de A. N. Whitehead (*Os fins da educação*): a importância do conhecimento está **em seu uso**, em nosso domínio ativo sobre ele, isto é, na **sabedoria**. Não compartilho da reverência pelo conhecimento como tal: \"**Tudo depende de quem possui o conhecimento e do uso que faz dele**\".\n\nA pergunta: quando o conhecimento traz possibilidades de progresso material e moral, segundo o autor?",
        "Para Whitehead, conhecimento por si só não basta; o que importa é **como ele é usado**. O progresso vem quando o conhecimento é examinado à luz de seu uso, isto é, quando se **avalia sua aplicabilidade**. Resposta **C**.",
        {"A": "O autor critica a reverência ao conhecimento \"como tal\"; o rigor conceitual sozinho não basta.",
         "B": "Valorizar dogmas é o oposto do uso crítico e sábio do conhecimento.",
         "D": "A inovação tecnológica é uma aplicação possível, mas o autor fala de uso sábio em geral, inclusive moral.",
         "E": "O texto não restringe o valor do conhecimento à perspectiva científica."},
        "Releia a frase final: \"Tudo depende de quem possui o conhecimento e **do uso que faz dele**\".",
        [rec(k81, "correta", "Plataforma Assaad"), rec(a81, "analise", "Projeto Agatha")],
        [cl(FIL, FILC, "Teoria do conhecimento", "Whitehead: conhecimento, uso e sabedoria"),
         cl(FIL, FILC, "Ética e moral", "Uso responsável do conhecimento")],
        "**Objetivo:** identificar a concepção de conhecimento ligada ao uso e à sabedoria.\n\n**O que facilita:** a frase final é explícita.\n\n**O que dificulta:** D é tentadora, mas limita o \"uso\" à tecnologia.\n\n" + inep("H23", "fácil", 577) + COM,
        "Discuta exemplos de conhecimentos usados para o bem e para o mal (energia nuclear, genética) e a ideia de sabedoria como uso responsável.",
        "Debates sobre ética na inteligência artificial retomam a ideia de que o valor do conhecimento depende do uso que se faz dele.",
        recp(k81, a81),
        (u81, v81,)),
    "82": mc(
        "Trecho de Michel Foucault (*Ditos e escritos*): Sócrates interpela as pessoas na rua e os jovens no ginásio perguntando: **\"Tu te ocupas de ti?\"**. O deus o encarregou dessa missão, que ele não abandona nem ameaçado de morte. Ele é \"o homem que **cuida do cuidado dos outros**\".\n\nA pergunta: que princípio moral socrático o fragmento evoca?",
        "A pergunta \"Tu te ocupas de ti?\" convida cada pessoa a cuidar de si, isto é, a **examinar a própria vida** (\"uma vida sem exame não vale a pena ser vivida\", diz Sócrates na *Apologia*). Resposta **A**.",
        {"B": "A ironia é um momento do método socrático, mas o fragmento destaca o cuidado de si, não ridicularizar alguém.",
         "C": "Sofismar é próprio dos sofistas, a quem Sócrates se opunha.",
         "D": "A aporia (impasse) pode acontecer nos diálogos, mas não é o princípio moral evocado.",
         "E": "Sócrates busca despertar a virtude nos outros, não desprezá-la."},
        "\"Tu te ocupas **de ti**?\" O que Sócrates quer que cada um faça consigo mesmo?",
        [rec(k82, "correta", "Plataforma Assaad")],
        [cl(FIL, FILC, "Filosofia antiga", "Sócrates e o cuidado de si"),
         cl(FIL, FILC, "Ética e moral", "Exame da própria vida")],
        "**Objetivo:** reconhecer o princípio socrático do cuidado e do exame de si.\n\n**O que facilita:** a pergunta de Sócrates no texto.\n\n**O que dificulta:** B e D citam elementos reais do método socrático (ironia, aporia), mas não o princípio moral pedido.\n\n" + inep("H23", "mediana", 652) + COM,
        "Leia trechos da *Apologia de Sócrates* e discuta a frase \"uma vida sem exame não vale a pena ser vivida\".",
        "Práticas de autoconhecimento e saúde mental são frequentemente associadas, em textos de divulgação, ao \"conhece-te a ti mesmo\" socrático.",
        recp(k82),
        (u82,)),
    "83": mc(
        "Texto de Norberto Bobbio: quando se trata de competência em construções e artes, os atenienses acreditam que poucos são capazes de aconselhar; mas, **numa deliberação política, toleram que qualquer um fale**, \"de outro modo não existiria a cidade\".\n\nA pergunta: qual era a característica fundamental da atuação política dos cidadãos atenienses?",
        "Na democracia ateniense, os cidadãos (homens livres atenienses) falavam e votavam **pessoalmente** na Assembleia (*Eclésia*), sem representantes: era **participação direta em fóruns decisórios**. Resposta **B**.",
        {"A": "O texto fala do direito de qualquer cidadão opinar, não de altruísmo.",
         "C": "\"Ativismo humanista\" é anacrônico para a Grécia antiga.",
         "D": "Não se trata de espaços acadêmicos, e sim da assembleia política.",
         "E": "Atenas não tinha parlamento representativo; a democracia era direta."},
        "\"Qualquer um fale\" na deliberação política: os cidadãos falavam **por si mesmos** ou por representantes?",
        [rec(k83, "correta", "Plataforma Assaad"), rec(a83, "analise", "Projeto Agatha")],
        [cl(HIS, ORG, "Cidadania e democracia na Antiguidade", "Democracia direta em Atenas"),
         cl(HIS, HISC, "Grécia e Roma antigas", "Assembleia ateniense e participação política")],
        "**Objetivo:** caracterizar a democracia ateniense como direta.\n\n**O que facilita:** o contraste entre competência técnica e deliberação política.\n\n**O que dificulta:** E atrai quem projeta a democracia representativa atual sobre Atenas.\n\n" + inep("H24", "mediana", 628) + COM,
        "Compare a democracia ateniense (direta, mas excludente: mulheres, escravizados e estrangeiros não votavam) com a brasileira (representativa, com plebiscitos e referendos).",
        "Orçamentos participativos e consultas públicas on-line são tentativas atuais de ampliar a participação direta.",
        recp(k83, a83),
        (u83, v83,)),
    "84": mc(
        "Texto de J. O. Ayoade (climatologia): especialmente no **inverno**, pode haver rápido resfriamento do solo ou aquecimento das camadas superiores. **O ar quente fica por cima do ar frio**, funcionando como bloqueio e impedindo a formação de correntes de ar. O ar frio, mais denso, não sobe; o quente, menos denso, não desce. Nas grandes cidades, com indústrias e automóveis, **os poluentes ficam retidos**, aumentando irritação nos olhos e doenças respiratórias.\n\nA pergunta: que fenômeno atmosférico, agravado pela ação humana, é descrito?",
        "Normalmente o ar fica mais frio com a altitude. Quando uma camada de ar quente fica **acima** de uma camada fria, a ordem se inverte: é a **inversão térmica**, que impede a dispersão de poluentes. Resposta **C**.",
        {"A": "O efeito estufa é a retenção de calor na atmosfera por gases, não a sobreposição de camadas de ar.",
         "B": "A ilha de calor é o aquecimento maior das áreas urbanas em relação ao entorno; não envolve ar quente sobre ar frio.",
         "D": "Ciclone tropical é uma tempestade com ventos fortes; o texto descreve justamente a ausência de vento.",
         "E": "Chuva orográfica é a causada pela subida do ar úmido em montanhas."},
        "O ar quente está **por cima** do frio: a ordem normal das temperaturas foi...",
        [rec(k84, "correta", "Plataforma Assaad")],
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Inversão térmica e poluição urbana"),
         cl(GEO, NAT, "Situação geral da atmosfera e classificação climática", "Dinâmica das camadas de ar")],
        "**Objetivo:** identificar a inversão térmica pela descrição do fenômeno.\n\n**O que facilita:** a descrição é quase uma definição.\n\n**O que dificulta:** B (ilha de calor) também é fenômeno urbano ligado à ação humana, e confunde quem não lembra da diferença.\n\n" + inep("H26", "mediana", 659) + COM,
        "Faça uma demonstração com água quente e fria tingida num aquário para mostrar a estratificação, e relacione com a névoa cinza das manhãs de inverno nas grandes cidades.",
        "Alertas de má qualidade do ar em São Paulo e outras metrópoles no inverno costumam estar ligados à inversão térmica.",
        recp(k84),
        (u84,)),
    "85": mc(
        "Texto de L. G. Santos: tal como foi concebido, o desenvolvimento da Amazônia **pressupunha o desmatamento**; envolveu uma teia de interesses: instituições financeiras internacionais, tecnocracia militar e civil, elites regionais e nacionais, corporações transnacionais, madeireiros, colonos sem terra e garimpeiros.\n\nA pergunta: a que modelo de desenvolvimento se opõe esse modo de exploração?",
        "Um desenvolvimento que **pressupõe desmatar** consome a floresta e seus recursos. Ele se opõe a um modelo que **promove a conservação dos recursos** (desenvolvimento sustentável). Resposta **E**.",
        {"A": "O modelo descrito também gera empregos; esse não é o ponto de oposição.",
         "B": "O modelo exploratório é justamente o que busca lucros imediatos.",
         "C": "Maximizar a extração é característica do próprio modelo criticado.",
         "D": "A dependência econômica (de capitais externos) é parte do modelo descrito, não seu oposto."},
        "Se o modelo descrito **pressupõe desmatar**, qual seria o modelo oposto?",
        [rec(k85, "correta", "Plataforma Assaad")],
        [cl(GEO, NAT, "Origem e evolução do conceito de sustentabilidade", "Desenvolvimento predatório x conservação na Amazônia"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Agentes do desmatamento amazônico")],
        "**Objetivo:** identificar o modelo de desenvolvimento oposto ao predatório.\n\n**O que facilita:** a palavra \"desmatamento\".\n\n**O que dificulta:** é preciso perceber que B, C e D descrevem o próprio modelo criticado.\n\n" + inep("H28", "fácil", 592) + COM,
        "Compare o modelo da ditadura (Transamazônica, \"integrar para não entregar\") com propostas de bioeconomia e reservas extrativistas.",
        "O monitoramento do desmatamento pelo Inpe e a COP30 em Belém (2025) colocaram a conservação da Amazônia no centro do debate.",
        recp(k85),
        (u85,)),
    "86": mc(
        "Trecho da canção **\"O progresso\"**, de Roberto Carlos e Erasmo Carlos (1976): \"Eu queria não ver todo o verde da terra morrendo / E das águas dos rios os peixes desaparecendo / Eu queria gritar que esse tal de **ouro negro** / Não passa de um **negro veneno** / E sabemos que por tudo isso **vivemos bem menos**.\"\n\nA pergunta: com base em que a letra avalia o uso de combustíveis fósseis?",
        "O \"ouro negro\" (petróleo) é chamado de \"veneno\": mata o verde e os peixes e faz com que \"vivamos bem menos\". A letra avalia o petróleo por sua contribuição para a **degradação da qualidade de vida**. Resposta **C**.",
        {"A": "A letra fala em vivermos menos, mas não trata da estrutura etária (base da pirâmide = nascimentos).",
         "B": "A letra não fala em ampliar a exploração de recursos.",
         "D": "A letra critica o petróleo; não diz que ele torna a matriz sustentável.",
         "E": "O trabalho humano não é mencionado."},
        "\"Ouro negro\" = petróleo. E o que a letra diz que acontece conosco por causa dele?",
        [rec(k86, "correta", "Plataforma Assaad")],
        [cl(GEO, GEOC, "Fontes de energia e matriz energética", "Petróleo e impactos ambientais em canção de 1976"),
         cl(GEO, NAT, "As questões ambientais contemporâneas", "Poluição e qualidade de vida")],
        "**Objetivo:** interpretar a crítica ambiental da canção.\n\n**O que facilita:** \"negro veneno\" e \"vivemos bem menos\".\n\n**O que dificulta:** quase nada; questão facílima.\n\n" + inep("H29", "facílima", 492) + COM,
        "Ouça a canção e compare com notícias atuais sobre emissões de gases do efeito estufa e poluição do ar.",
        "A transição energética e a exploração de petróleo na Margem Equatorial são debates atuais no Brasil.",
        recp(k86),
        (u86,)),
    "87": mc(
        "Texto de Leo Waibel (*Capítulos de geografia tropical e do Brasil*): a topografia do **Planalto Central** é horizontal, chata, e lembrou ao autor o **Planalto Central da África do Sul**: o mesmo horizonte circular, a mesma **vegetação baixa e rala**, que permite à vista varrer extensões infinitas.\n\nA pergunta: que formações vegetais pertencem às paisagens apresentadas?",
        "A vegetação baixa e rala do Planalto Central brasileiro é o **cerrado**; a vegetação semelhante da África do Sul (e da África tropical) é a **savana**. Resposta **A**.",
        {"B": "*Garrigue* é vegetação arbustiva mediterrânea; pradarias são campos temperados da América do Norte.",
         "C": "A caatinga é do semiárido nordestino, não do Planalto Central; o *maquis* é mediterrâneo.",
         "D": "Coníferas formam florestas de clima frio; estepes são campos de clima semiárido temperado.",
         "E": "Restingas são litorâneas; chaparrais são da Califórnia (clima mediterrâneo)."},
        "Planalto Central do Brasil, vegetação baixa e rala: qual é o bioma? E qual é seu \"parente\" africano?",
        [],
        [cl(GEO, NAT, "Os grandes domínios da vegetação no Brasil e no mundo", "Cerrado e savana: formações semelhantes"),
         cl(GEO, NAT, "Estrutura interna da terra", "Planaltos e relevo do Brasil Central")],
        "**Objetivo:** identificar formações vegetais a partir da descrição da paisagem.\n\n**O que facilita:** a associação Planalto Central = cerrado é clássica.\n\n**O que dificulta:** os termos estrangeiros (garrigue, maquis, chaparral) podem confundir, mas basta reconhecer o par cerrado/savana.\n\n" + inep("H26", "facílima", 508) + SEM,
        "Mostre fotos do cerrado e de savanas africanas e peça que os alunos comparem clima, solo e fauna.",
        "O cerrado tem tido altas taxas de desmatamento ligadas à expansão agrícola, segundo os dados do Inpe.",
        IDX),
    "88": mc(
        "Texto de Viktor Leinz (*Geologia geral*): a água da chuva sobre os continentes pode seguir três caminhos: **evaporação imediata, infiltração ou escoamento**. A relação entre eles depende de clima, morfologia do terreno, **cobertura vegetal** e constituição das rochas.\n\nA pergunta: como a preservação da cobertura vegetal interfere nesse processo?",
        "A vegetação amortece o impacto da chuva, segura o solo com as raízes e favorece a **infiltração**, diminuindo o **escoamento superficial**, que é o que arrasta o solo. Assim, ela contribui para a **contenção da erosão**. Resposta **C**.",
        {"A": "A vegetação protege o relevo, não o decompõe.",
         "B": "A vegetação **aumenta** a evapotranspiração (as plantas transpiram).",
         "D": "A vegetação pode até favorecer o intemperismo químico (umidade e ácidos orgânicos); não é seu efeito principal aqui.",
         "E": "Com vegetação, há menos erosão e, portanto, menos sedimentos sendo transportados e depositados."},
        "Sem vegetação, a chuva **escorre** e leva o solo junto. Com vegetação, o que acontece?",
        [rec(k88, "correta", "Plataforma Assaad")],
        [cl(GEO, NAT, "Estrutura interna da terra", "Cobertura vegetal, infiltração e controle da erosão"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Desmatamento e escoamento superficial")],
        "**Objetivo:** relacionar cobertura vegetal ao ciclo da água no solo e à erosão.\n\n**O que facilita:** o conhecimento comum de que mata ciliar protege o solo.\n\n**O que dificulta:** B exige saber que a vegetação aumenta, e não reduz, a evapotranspiração.\n\n" + inep("H30", "mediana", 621) + COM,
        "Faça o experimento das garrafas PET com solo nu, solo com palha e solo com plantas: regue igualmente e compare a água que escorre.",
        "Deslizamentos em encostas desmatadas durante chuvas fortes, como no litoral norte de São Paulo em 2023, mostram a importância da cobertura vegetal.",
        recp(k88),
        (u88,)),
    "89": mc(
        "Texto do MEC sobre correntes oceânicas: em **Cabo Frio (RJ)**, no verão, o **vento nordeste** constante empurra as águas superficiais aquecidas para o oceano aberto; a lacuna junto à costa é preenchida por **águas profundas e frias que sobem** à superfície (até 14 °C). Esse fenômeno é a **ressurgência**.\n\nA pergunta: qual é uma importância econômica desse fenômeno?",
        "As águas profundas que sobem são **ricas em nutrientes** (sais minerais), que alimentam o fitoplâncton. Com mais plâncton, há mais peixes: formam-se **áreas de cardumes, o que beneficia a pesca**. Resposta **B**.",
        {"A": "Corais preferem águas quentes; a água fria da ressurgência não favorece recifes.",
         "C": "Calmaria é ausência de vento; a ressurgência depende justamente de vento constante.",
         "D": "Águas ricas em plâncton tendem a ser menos transparentes.",
         "E": "A formação de petróleo leva milhões de anos e não decorre da ressurgência atual."},
        "Águas profundas trazem **nutrientes** para a superfície. Quem aproveita esses nutrientes na cadeia alimentar?",
        [rec(k89, "correta", "Plataforma Assaad")],
        [cl(GEO, NAT, "Situação geral da atmosfera e classificação climática", "Ressurgência em Cabo Frio e correntes oceânicas"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Ressurgência e atividade pesqueira")],
        "**Objetivo:** relacionar a ressurgência à produtividade pesqueira.\n\n**O que facilita:** a pesca é a associação mais conhecida do fenômeno.\n\n**O que dificulta:** o texto não fala de nutrientes; é preciso saber que as águas profundas os trazem.\n\n" + inep("H27", "mediana", 648) + COM,
        "Integre com Biologia: cadeia alimentar marinha a partir do fitoplâncton; compare com a ressurgência na costa do Peru e a pesca de anchova.",
        "O aquecimento dos oceanos pode alterar fenômenos como a ressurgência, com impactos sobre a pesca.",
        recp(k89),
        (u89,)),
    "90": mc(
        "Texto de Aristóteles: o homem sem lei é injusto e o respeitador da lei é justo; os atos prescritos pela arte do legislador são legítimos e justos. **As leis têm em mira a vantagem comum**, de todos ou dos melhores ou dos que detêm o poder; chamamos justos os atos que tendem a produzir e preservar, **para a sociedade política, a felicidade** e os elementos que a compõem.\n\nA pergunta: de acordo com o texto, conforme o que o legislador deve agir?",
        "Para Aristóteles, a lei justa visa a **vantagem comum** e a **felicidade da sociedade política**: o legislador deve agir conforme a **virtude** (a justiça) e os **interesses públicos**. Resposta **B**.",
        {"A": "A lei visa a sociedade política, não a vida privada.",
         "C": "O critério não é a simples utilidade prática, mas a justiça e a felicidade comum.",
         "D": "O texto não apela a princípios metafísicos.",
         "E": "Não há referência a verdades transcendentes; a justiça é pensada na vida da cidade."},
        "Procure no texto o **objetivo** das leis: \"a vantagem comum\" e \"a felicidade\" da sociedade política.",
        [rec(k90, "correta", "Plataforma Assaad"), rec(a90, "analise", "Projeto Agatha")],
        [cl(FIL, FILC, "Filosofia antiga", "Aristóteles: lei, justiça e bem comum"),
         cl(FIL, FILC, "Filosofia política", "Virtude e interesse público na ação do legislador")],
        "**Objetivo:** identificar o critério aristotélico da boa legislação.\n\n**O que facilita:** \"vantagem comum\" e \"sociedade política\" no texto.\n\n**O que dificulta:** C pode atrair por \"vantagem\", mas o texto liga a vantagem à justiça e à felicidade comum.\n\n" + inep("H12", "fácil", 579) + COM,
        "Relacione este texto à questão 52 desta mesma prova (Tomás de Aquino retoma o bem comum aristotélico) e discuta como avaliar se uma lei atende ao interesse público.",
        "Debates sobre leis que beneficiam grupos específicos (\"jabutis\" em projetos de lei) mostram a atualidade do critério do interesse público.",
        recp(k90, a90),
        (u90, v90,)),
}

salvar(PROVA, F)
