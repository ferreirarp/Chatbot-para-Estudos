#!/usr/bin/env python3
"""ENEM 2025, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 81 a 90."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_regular_D1_CD1"
GEO, HIS, FIL, SOC = "Geografia", "História", "Filosofia", "Sociologia"
FILC = "Filosofia: períodos e temas (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2025/primeiro-dia/{s}/"
TM = "https://www.todamateria.com.br/prova-de-linguagens-e-ciencias-humanas-enem-2025-com-gabarito-explicado/"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-enem-2025-dia-1/"
S = {81: "no-contexto-atual-qual-medida-atende-ao-tipo-de-politica-publica-abordada-no-texto",
     84: "em-relacao-causa-ambiental-o-uso-da-tecnologia-mencionada-indica",
     85: "publicados-na-primeira-metade-seculo-xx-os-textos-apresentam-2",
     87: "conjuntura-sociopolitica-da-roma-antiga-conforme-apresentada-no-texto-foi-contestada-pelos",
     88: "os-direitos-reconhecidos-no-texto-representam-2",
     89: "escritos-em-temporalidades-diferentes-antiguidade-e-idade-media-os-textos-sagrados-aproximam-se",
     90: "alem-significado-cientifico-o-evento-mencionado-conectava-se-um-projeto-nacionalista-de-carate"}

for n, s in S.items():
    novo(f"desc{n}", f"Comentário da questão {n} (prova azul)", DESC.format(s=s), "comentario")
for n in (82, 83, 84, 85, 86, 88, 89):
    novo(f"ass{n}", f"Resolução comentada da questão {n} (caderno azul)", ASS.format(n=n), "comentario")
novo("tm_d1", "Prova de Linguagens e Ciências Humanas do ENEM 2025 com gabarito explicado (Toda Matéria)", TM, "comentario")
novo("cnn89", "Questão do ENEM 2025 desafia candidatos a unir Bíblia, Alcorão e ciência (CNN Brasil)", "https://www.cnnbrasil.com.br/educacao/enem-2025-questao-desafia-candidatos-a-unir-biblia-alcorao-e-ciencia/", "artigo")
novo("acao_afirmativa", "Ação afirmativa (discriminação positiva)", "https://pt.wikipedia.org/wiki/A%C3%A7%C3%A3o_afirmativa", "wikipedia")
novo("delegacia_mulher", "Delegacia da Mulher", "https://pt.wikipedia.org/wiki/Delegacia_da_Mulher", "wikipedia")
novo("republica_platao", "A República (Platão)", "https://pt.wikipedia.org/wiki/A_Rep%C3%BAblica", "wikipedia")
novo("rei_filosofo", "Rei-filósofo", "https://pt.wikipedia.org/wiki/Rei%E2%80%90fil%C3%B3sofo", "wikipedia")
novo("impressao_regia", "Impressão Régia (Rio de Janeiro)", "https://pt.wikipedia.org/wiki/Impress%C3%A3o_R%C3%A9gia_(Rio_de_Janeiro)", "wikipedia")
novo("imprensa_br", "Imprensa no Brasil", "https://pt.wikipedia.org/wiki/Imprensa_brasileira", "wikipedia")
novo("inpe", "Instituto Nacional de Pesquisas Espaciais (INPE)", "https://pt.wikipedia.org/wiki/Instituto_Nacional_de_Pesquisas_Espaciais", "wikipedia")
novo("incendio_veg", "Incêndio de vegetação", "https://pt.wikipedia.org/wiki/Inc%C3%AAndio_de_vegeta%C3%A7%C3%A3o", "wikipedia")
novo("gradiente_geo", "Gradiente geotérmico", "https://pt.wikipedia.org/wiki/Gradiente_geot%C3%A9rmico", "wikipedia")
novo("pol_energetica", "Política energética do Brasil", "https://pt.wikipedia.org/wiki/Pol%C3%ADtica_energ%C3%A9tica_do_Brasil", "wikipedia")
novo("doze_tabuas", "Lei das Doze Tábuas", "https://pt.wikipedia.org/wiki/Lei_das_Doze_T%C3%A1buas", "wikipedia")
novo("plebe", "Plebe", "https://pt.wikipedia.org/wiki/Plebe", "wikipedia")
novo("undrip", "Declaração das Nações Unidas sobre os Direitos dos Povos Indígenas", "https://pt.wikipedia.org/wiki/Declara%C3%A7%C3%A3o_das_Na%C3%A7%C3%B5es_Unidas_sobre_os_Direitos_dos_Povos_Ind%C3%ADgenas", "wikipedia")
novo("prop_int_indigena", "Propriedade intelectual indígena", "https://pt.wikipedia.org/wiki/Propriedade_intelectual_ind%C3%ADgena", "wikipedia")
novo("hist_ciencia_br", "História da ciência no Brasil (inclui a Expedição Langsdorff)", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_da_ci%C3%AAncia_no_Brasil", "wikipedia")


def inepch(h, nivel, nota):
    return f"**Dados do INEP:** habilidade {h} de Ciências Humanas; dificuldade {nivel} (nota equivalente {nota})."


F = {
    "81": mc(
        "O texto, de Heleieth Saffioti (socióloga) e Suely Almeida, diz que, por causa da **inferioridade social da mulher** (tratada como \"natural\") e de uma ideia de justiça baseada numa **igualdade só no papel**, é possível convencer o Estado a criar **políticas públicas de discriminação positiva** para mulheres, ainda que isso pareça paradoxal.\n\nA pergunta: que medida atual é desse tipo?",
        "**Discriminação positiva** (ou ação afirmativa) é tratar de forma diferente um grupo em desvantagem para **corrigir a desigualdade**. Uma **delegacia especializada no atendimento à mulher** é um serviço criado só para mulheres, justamente porque elas são as principais vítimas de certas violências. Resposta **E**.",
        {"A": "O sufrágio universal já inclui as mulheres desde 1932; ampliá-lo não é política específica para elas.",
         "B": "Reduzir a jornada vale para todos os trabalhadores; não é discriminação positiva.",
         "C": "Extinguir o crime de feminicídio seria **retirar** uma proteção específica, o oposto da política descrita.",
         "D": "Reduzir a licença-maternidade **prejudica** as mulheres."},
        "Discriminação **positiva** = tratamento diferente **a favor** de um grupo em desvantagem. Procure a medida que protege especificamente as mulheres.",
        [rec("acao_afirmativa", "correta"), rec("delegacia_mulher", "enunciado"), rec("desc81", "analise", "Descomplica")],
        [cl(SOC, SOCC, "Gênero e sexualidade", "Discriminação positiva e políticas públicas para mulheres"),
         cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "Delegacias especializadas de atendimento à mulher")],
        "**Objetivo:** reconhecer o conceito de discriminação positiva e aplicá-lo a uma política pública.\n\n**O que facilita:** só uma alternativa traz uma política específica a favor das mulheres.\n\n**O que dificulta:** o vocabulário do texto (\"Estado burguês\", \"igualdade abstratamente concebida\").\n\n" + inepch("H25", "difícil", 660),
        "Liste com a turma políticas de ação afirmativa no Brasil (cotas, delegacias da mulher, Lei Maria da Penha) e discuta: por que tratar diferente pode ser uma forma de buscar igualdade?",
        "A primeira Delegacia da Mulher do Brasil foi criada em São Paulo em 1985. Hoje há também as Casas da Mulher Brasileira, que reúnem vários serviços num só lugar.",
        recp("acao_afirmativa", "delegacia_mulher"),
        (DESC.format(s=S[81]), TM)),
    "82": mc(
        "O texto, da filósofa Marilena Chaui, resume a **cidade ideal de Platão**: governada pelos **filósofos**, administrada pelos cientistas, protegida pelos guerreiros e mantida pelos produtores; cada classe cumpre sua função **para o bem da pólis**. A cidade **injusta** é aquela governada pelos proprietários, que só pensam em seus **interesses econômicos**.\n\nA pergunta: Platão postula a união inseparável entre o quê?",
        "Para Platão, só pode governar bem quem conhece o **Bem** e age por ele: o filósofo. Governar não é questão de riqueza ou força, mas de **virtude e justiça**. Ou seja, a **ética** e o **exercício do poder** são inseparáveis. Resposta **E**.",
        {"A": "O texto não trata de relações intersubjetivas.",
         "B": "Platão propõe uma cidade guiada pela **razão**, não pela mitologia.",
         "C": "Platão **criticava** a retórica dos sofistas; não lhe dava primazia.",
         "D": "As virtudes existem na teoria de Platão, mas o texto liga a justiça ao **governo** da cidade, não só à moral individual."},
        "Cidade justa = governo voltado ao **bem comum**. Cidade injusta = governo voltado a **interesses particulares**. A diferença é ética.",
        [rec("republica_platao", "enunciado"), rec("rei_filosofo", "correta"), rec("ass82", "analise", "Plataforma Assaad")],
        [cl(FIL, FILC, "Filosofia antiga", "Platão: cidade ideal governada por filósofos"),
         cl(FIL, FILC, "Filosofia política", "Ética e poder na República de Platão")],
        "**Objetivo:** reconhecer a relação entre ética e política em Platão.\n\n**O que facilita:** o contraste cidade justa × injusta.\n\n**O que dificulta:** D é próxima, porque Platão fala de virtudes; mas o texto foca o governo.\n\n" + inepch("H23", "fácil", 553),
        "Pergunte: quem deveria governar? Os mais sábios, os mais ricos, os escolhidos pelo voto? Use a resposta de Platão para provocar um debate sobre democracia.",
        "A crítica de Platão a governantes que servem a interesses econômicos aparece hoje em discussões sobre lobby e financiamento de campanhas.",
        recp("republica_platao", "rei_filosofo"),
        (ASS.format(n=82), TM)),
    "83": mc(
        "O texto fala da **Impressão Régia**, criada no Rio de Janeiro em 13 de maio de 1808, logo após a chegada da família real portuguesa. A tipografia surgiu quando o projeto passou a ser **construir um novo império português na América**, e atuou na **legitimação e sustentação** desse projeto político.\n\nA pergunta: como essa tecnologia (a imprensa) favoreceu a nova sede do Império?",
        "A Impressão Régia imprimia leis, decretos, avisos e o jornal oficial (*Gazeta do Rio de Janeiro*). Fazer essas informações circularem pelo território ajudava a **ligar as diferentes regiões ao governo do Rio**, reforçando a autoridade da Corte. É a **integração das regiões ao poder central**. Resposta **D**.",
        {"A": "Os periódicos da época eram poucos e controlados; a função principal não era criar normas para eles.",
         "B": "Parece próxima, mas \"capitanias\" e \"diretrizes administrativas\" ficam aquém da ideia de **construção do império** e de unidade territorial que o texto destaca.",
         "C": "O foco era o território americano, não divulgar conquistas na Europa.",
         "E": "O público principal estava na América, não nas elites de Portugal."},
        "O texto fala de **construir um império** e **sustentar um projeto político**. A imprensa serve para **unificar** e **legitimar** o poder.",
        [rec("impressao_regia", "enunciado"), rec("imprensa_br", "dica"), rec("ass83", "analise", "Plataforma Assaad")],
        [cl(HIS, HISC, "Brasil Colônia", "Impressão Régia (1808) e a Corte no Rio de Janeiro"),
         cl(HIS, ORG, "Formação territorial brasileira", "Imprensa como instrumento de integração ao poder central")],
        "**Objetivo:** reconhecer a função política da imprensa oficial no período joanino.\n\n**O que facilita:** o texto diz que a tipografia legitimou e sustentou o projeto.\n\n**O que dificulta:** B é muito parecida com D; a diferença está na ideia de **unidade territorial** ao redor da Corte.\n\n" + inepch("H21", "difícil", 680),
        "Mostre uma página da *Gazeta do Rio de Janeiro* (há reproduções digitais) e peça que os alunos identifiquem o tipo de notícia. Discuta: quem decidia o que podia ser impresso?",
        "A Imprensa Nacional, herdeira da Impressão Régia, publica até hoje o Diário Oficial da União, onde saem as leis e atos do governo.",
        recp("impressao_regia", "imprensa_br"),
        (ASS.format(n=83), TM)),
    "84": mc(
        "O texto conta que a UFMG criou um **modelo computacional** que prevê o comportamento do **fogo no Cerrado**. Ele usa dados de satélite do **INPE** sobre focos de calor e outros dados (relevo, vento, umidade, biomassa seca) para estimar áreas de risco, intensidade e direção do fogo.\n\nA pergunta: o que o uso dessa tecnologia indica em relação à causa ambiental?",
        "A ferramenta nasceu de **pesquisas em universidades e institutos públicos** (UFMG e INPE) e ajuda a prevenir e combater incêndios. O texto mostra a **importância da pesquisa acadêmica** para proteger o ambiente. Resposta **D**.",
        {"A": "Produção orgânica não é citada.",
         "B": "Estradas não aparecem no texto.",
         "C": "Saberes tradicionais de povos nativos não são mencionados; o texto trata de tecnologia de satélite.",
         "E": "Não há interesses estrangeiros; as instituições são brasileiras."},
        "Quando o texto cita universidade + instituto de pesquisa + modelo computacional, a resposta tende a valorizar a **ciência**.",
        [rec("inpe", "enunciado"), rec("incendio_veg", "dica"), rec("desc84", "correta", "Descomplica"), rec("ass84", "C", "Plataforma Assaad")],
        [cl(GEO, DOM, "As questões ambientais contemporâneas", "Sensoriamento remoto e previsão de incêndios no Cerrado"),
         cl(GEO, "Representação espacial", "Projeções cartográficas", "Geotecnologias: dados de satélite e modelagem")],
        "**Objetivo:** reconhecer o papel da ciência e das geotecnologias na questão ambiental.\n\n**O que facilita:** as instituições de pesquisa estão citadas.\n\n**O que dificulta:** quase nada.\n\n" + inepch("H28", "fácil", 548),
        "Mostre o painel público de focos de queimadas do INPE e peça que os alunos verifiquem os focos recentes no seu estado.",
        "Os incêndios de 2024 bateram recordes em vários biomas, inclusive no Cerrado e no Pantanal. Sistemas de monitoramento por satélite foram fundamentais para orientar o combate.",
        recp("inpe", "incendio_veg"),
        (DESC.format(s=S[84]), ASS.format(n=84))),
    "85": mc(
        "Os dois textos são da primeira metade do século XX e falam do **cinema**. O Texto I, do escritor Mário Sette, descreve o cinema como um **encanto**: diversão, encontros de olhares, desfile de vestidos, conversa com os vizinhos. O Texto II, do *Diario de Pernambuco* (1925), **reclama** da má escolha dos filmes nas sessões da tarde, que causam \"dissabores\" aos pais, já que as crianças só falam em filmes e artistas.\n\nA pergunta: o que os textos apresentam?",
        "Os dois falam do **mesmo tipo de diversão** (o cinema), mas com **avaliações opostas**: o Texto I elogia; o Texto II critica e se preocupa com as crianças. Resposta **B**.",
        {"A": "As conclusões são diferentes, não semelhantes.",
         "C": "Nenhum texto trata de didática escolar.",
         "D": "Não há regras religiosas nos textos.",
         "E": "As justificativas não são idênticas; são opostas."},
        "Em questões com dois textos, descubra o **tom** de cada um: elogio ou crítica? Depois compare.",
        [rec("desc85", "correta", "Descomplica"), rec("ass85", "analise", "Plataforma Assaad"), rec("tm_d1", "A", "Toda Matéria")],
        [cl(HIS, HISC, "Brasil República (1889-1930)", "Cinema e vida urbana nos anos 1920"),
         cl(HIS, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Recepção do cinema: encanto e preocupação moral")],
        "**Objetivo:** comparar visões sobre um fenômeno cultural em fontes de época.\n\n**O que facilita:** os tons dos textos são bem diferentes.\n\n**O que dificulta:** a linguagem de época (\"petizada\", \"progenitores\").\n\n" + inepch("H14", "fácil", 547),
        "Compare com debates atuais sobre crianças e telas (celular, redes sociais). Peça que os alunos escrevam dois parágrafos sobre o celular, um elogiando e outro criticando, à maneira dos textos.",
        "O debate sobre o impacto de novas mídias nas crianças se repete a cada geração: cinema, rádio, TV, videogame e agora as redes sociais.",
        recp("desc85"),
        (DESC.format(s=S[85]), ASS.format(n=85))),
    "86": mc(
        "O texto, do Jornal da USP, conta que o Brasil terá o primeiro prédio que usa **energia do solo** (geotérmica) para **climatizar** os ambientes, trocando calor com o subsolo pelas fundações do edifício.\n\nA pergunta: para o sistema elétrico brasileiro, o que a expansão dessa tecnologia representa?",
        "Climatizar prédios (ar-condicionado) consome muita eletricidade. Usando o calor do solo, o prédio **gasta menos energia elétrica**. E como a maior parte da eletricidade do Brasil vem de **hidrelétricas**, consumir menos significa **diminuir a pressão sobre as usinas** (e sobre os reservatórios em épocas de seca). Resposta **C**.",
        {"A": "A tecnologia **diversifica** as fontes, em vez de homogeneizá-las.",
         "B": "A ideia é **reduzir** o consumo de eletricidade, não ampliá-lo.",
         "D": "O texto trata de climatização de prédios, sem relação direta com o consumo industrial.",
         "E": "A geotermia é ela mesma um recurso renovável; não supera a necessidade deles."},
        "Pense na cadeia: nova tecnologia → menos eletricidade gasta → menos demanda sobre a **principal fonte** do país (hidrelétricas).",
        [rec("gradiente_geo", "enunciado"), rec("pol_energetica", "correta"), rec("ass86", "analise", "Plataforma Assaad")],
        [cl(GEO, "Geografia: conceitos e população (complemento)", "Fontes de energia e matriz energética", "Geotermia e redução da demanda sobre hidrelétricas"),
         cl(GEO, DOM, "As questões ambientais contemporâneas", "Eficiência energética em edificações")],
        "**Objetivo:** relacionar uma inovação tecnológica à matriz elétrica brasileira.\n\n**O que facilita:** saber que o Brasil depende de hidrelétricas.\n\n**O que dificulta:** E pode confundir quem não sabe que a geotermia é renovável.\n\n" + inepch("H17", "mediana", 599),
        "Mostre um gráfico da matriz elétrica brasileira e peça que os alunos expliquem por que economizar energia em prédios ajuda a evitar crises como a de 2021 (ligue com a questão 59).",
        "Em anos de seca, o país aciona usinas termelétricas, mais caras e poluentes. Tecnologias de eficiência energética ajudam a reduzir essa necessidade.",
        recp("gradiente_geo", "pol_energetica"),
        (ASS.format(n=86), TM)),
    "87": mc(
        "O texto, do historiador Fustel de Coulanges, diz que, durante a realeza e nos primeiros anos da República romana, as **leis eram transmitidas oralmente**. Sem **lei escrita**, os **patrícios** (a aristocracia) podiam **manipular a justiça** de acordo com seus interesses.\n\nA pergunta: quem contestou essa situação?",
        "Os **plebeus**, que eram a maioria e não tinham acesso às regras nem aos cargos, lutaram durante décadas por **direitos políticos**. Uma das conquistas foi a **Lei das Doze Tábuas** (por volta de 450 a.C.), o primeiro código escrito de Roma, que tornou as leis conhecidas por todos. Resposta **B**.",
        {"A": "Na República não havia mais monarcas; e foram os plebeus que pressionaram por leis escritas.",
         "C": "Os nobres (patrícios) eram justamente os **beneficiados** pela lei oral.",
         "D": "A luta não era por jornada de trabalho.",
         "E": "Estrangeiros não são o grupo central desse conflito."},
        "Se um grupo se beneficia da situação (patrícios), quem a contesta é o grupo **prejudicado**. Em Roma: plebeus × patrícios.",
        [rec("doze_tabuas", "correta"), rec("plebe", "dica"), rec("desc87", "analise", "Descomplica")],
        [cl(HIS, HISC, "Grécia e Roma antigas", "Conflito entre patrícios e plebeus e a lei escrita"),
         cl(HIS, ORG, "Cidadania e democracia na Antiguidade", "Lei das Doze Tábuas e participação política")],
        "**Objetivo:** reconhecer o conflito social da República romana.\n\n**O que facilita:** é conteúdo clássico do ensino médio.\n\n**O que dificulta:** o texto não cita os plebeus; o aluno precisa deduzir.\n\n" + inepch("H25", "mediana", 616),
        "Faça uma dinâmica: um grupo recebe as regras de um jogo por escrito, outro só ouve as regras de um \"juiz\" que pode mudá-las. Discuta por que leis escritas protegem os mais fracos.",
        "O princípio de que as leis devem ser públicas é base do Estado de Direito. No Brasil, uma lei só vale depois de publicada no Diário Oficial.",
        recp("doze_tabuas", "plebe"),
        (DESC.format(s=S[87]), "https://aprovatotal.com.br/?p=60761")),
    "88": mc(
        "O texto é um trecho da **Declaração da ONU sobre os Direitos dos Povos Indígenas** (2007). Diz que esses povos têm direito de manter, controlar, proteger e desenvolver seu **patrimônio cultural**, seus conhecimentos, suas **ciências e tecnologias**, incluindo sementes, medicamentos, conhecimento da fauna e da flora, tradições orais, literaturas, desenhos, esportes, jogos e artes.\n\nA pergunta: o que esses direitos representam?",
        "A lista é longa e variada: vai da medicina às artes, das sementes aos jogos. Ela mostra que os conhecimentos indígenas formam um sistema **amplo e complexo**, que merece proteção. É a **complexidade dos saberes tradicionais**. Resposta **C**.",
        {"A": "Línguas aparecem indiretamente (tradições orais), mas o texto vai muito além delas.",
         "B": "O texto protege os saberes **contra** apropriações externas; não amplia influências externas.",
         "D": "Reduzir os saberes a \"práticas de sobrevivência\" ignora as artes, as ciências e as literaturas citadas.",
         "E": "Não se fala de economia de subsistência."},
        "Quando o texto faz uma **lista enorme**, a resposta certa costuma ser a que **resume o conjunto**, e não a que pega um item.",
        [rec("undrip", "enunciado"), rec("prop_int_indigena", "correta"), rec("desc88", "analise", "Descomplica"), rec("ass88", "D", "Plataforma Assaad")],
        [cl(SOC, SOCC, "Cultura, identidade e alteridade", "Saberes tradicionais indígenas e direitos culturais"),
         cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "Declaração da ONU sobre os Direitos dos Povos Indígenas")],
        "**Objetivo:** reconhecer a abrangência dos saberes tradicionais protegidos internacionalmente.\n\n**O que facilita:** a lista do texto é clara.\n\n**O que dificulta:** D reduz os saberes a sobrevivência e pode atrair por estereótipo.\n\n" + inepch("H3", "fácil", 557),
        "Peça que os alunos pesquisem um medicamento ou alimento de origem indígena (guaraná, jaborandi, mandioca) e discutam quem lucra com ele hoje.",
        "Casos de biopirataria (uso comercial de conhecimentos indígenas sem autorização) levaram a leis de proteção do patrimônio genético e do conhecimento tradicional no Brasil.",
        recp("undrip", "prop_int_indigena"),
        (DESC.format(s=S[88]), "https://plataformaassaad.com.br/questao-88-caderno-azul-enem-2025-dia-1/")),
    "89": mc(
        "Três textos sagrados. **Texto I** (Êxodo): Deus escolhe Bezalel e lhe dá habilidade para trabalhos artísticos: desenhos, ouro, prata, bronze, pedras, madeira, artesanato. **Texto II** (Atos): Moisés foi educado em toda a **sabedoria dos egípcios** e se tornou poderoso em palavras e obras. **Texto III** (Alcorão): se conhecessem a **ciência certa**, renunciariam à ostentação.\n\nA pergunta: o que os textos mostram sobre o papel da ciência (do conhecimento)?",
        "Os três valorizam o **conhecimento e a habilidade** para a vida em sociedade: o saber técnico para o trabalho artesanal (Bezalel), a formação para liderar (Moisés) e o saber que corrige comportamentos (Alcorão). O conhecimento aparece ligado ao **desenvolvimento social** e às **práticas de trabalho**. Resposta **E**.",
        {"A": "Universidades e escolas confessionais são instituições medievais posteriores; os textos não falam delas.",
         "B": "Os textos não tratam de expansão religiosa nem de seitas.",
         "C": "Não há intolerância nem rivalidade nacional.",
         "D": "Os textos não falam de rituais; falam de trabalho e conhecimento."},
        "Encontre o **ponto comum** dos três textos: trabalho artístico, educação, ciência. A alternativa que junta conhecimento e trabalho é a certa.",
        [rec("cnn89", "enunciado"), rec("desc89", "correta", "Descomplica"), rec("ass89", "analise", "Plataforma Assaad")],
        [cl(HIS, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Conhecimento e trabalho em textos sagrados"),
         cl(HIS, HISC, "Pré-história e Antiguidade oriental", "Saberes técnicos na Antiguidade")],
        "**Objetivo:** comparar fontes religiosas de épocas diferentes e identificar um tema comum.\n\n**O que facilita:** os textos são curtos.\n\n**O que dificulta:** A atrai quem associa religião e conhecimento a escolas confessionais.\n\n" + inepch("H4", "fácil", 577),
        "Peça que os alunos pesquisem contribuições de estudiosos do mundo islâmico medieval (álgebra, medicina, astronomia) e discutam a relação entre religião e ciência em diferentes épocas.",
        "A questão foi notícia por reunir Bíblia, Alcorão e ciência. O tema de diálogo inter-religioso aparece também nas questões 20 e 74 desta prova.",
        recp("cnn89"),
        (DESC.format(s=S[89]), ASS.format(n=89), "https://www.cnnbrasil.com.br/educacao/enem-2025-questao-desafia-candidatos-a-unir-biblia-alcorao-e-ciencia/")),
    "90": mc(
        "O texto conta que, em **1914**, uma **expedição estudantil russa** veio à América do Sul, enviada pelo Museu de Antropologia e Etnografia de São Petersburgo. Os cinco jovens cientistas (zoólogos, etnógrafos e um antropólogo) tinham como objetivo **coletar material biológico e etnográfico** para as coleções das instituições que financiaram a viagem. Passaram por Brasil, Paraguai e Argentina.\n\nA pergunta: além do valor científico, a que projeto nacionalista a expedição se ligava?",
        "No início do século XX, as grandes potências europeias (o Império Russo entre elas) competiam por **prestígio e influência**. Enviar expedições para estudar, catalogar e **levar para seus museus** plantas, animais e objetos de povos de outros continentes fazia parte dessa lógica: era uma forma de afirmar domínio sobre o conhecimento do mundo. O projeto tinha caráter **imperialista e colonizador**. Resposta **A**.",
        {"B": "A expedição era científica e estudantil; não tinha caráter militar.",
         "C": "Não era lazer nem caridade; tinha objetivos de coleta para museus.",
         "D": "O objetivo não era comércio; a coleta era para coleções científicas.",
         "E": "Não há objetivo religioso ou humanitário no texto."},
        "Expedições europeias do século XIX e início do XX que **coletavam** materiais de outros povos para museus estão ligadas ao **imperialismo**.",
        [rec("hist_ciencia_br", "dica"), rec("desc90", "correta", "Descomplica"), rec("tm_d1", "C", "Toda Matéria")],
        [cl(HIS, ORG, "Geopolítica e conflitos entre os séculos XIX e XX", "Expedições científicas e imperialismo: a expedição russa de 1914"),
         cl(HIS, HISC, "Historiografia e fontes históricas", "Coleções etnográficas e relações de poder")],
        "**Objetivo:** relacionar uma expedição científica ao contexto imperialista.\n\n**O que facilita:** a data (1914) e o objetivo de coleta.\n\n**O que dificulta:** o texto não fala em imperialismo, e a Rússia não costuma ser lembrada como potência colonizadora na América. Pela escala do INEP, é uma das questões mais difíceis da prova (nível \"impossível\").\n\n" + inepch("H7", "impossível", 799),
        "Discuta o debate atual sobre a devolução de objetos de museus europeus a seus povos de origem. O Brasil recebeu de volta, em 2024, um manto tupinambá que estava num museu da Dinamarca.",
        "A devolução do manto tupinambá ao Brasil, em 2024, mostrou como coleções formadas em contextos coloniais continuam gerando debate.",
        recp("hist_ciencia_br"),
        (DESC.format(s=S[90]), TM)),
}

salvar(PROVA, F)
