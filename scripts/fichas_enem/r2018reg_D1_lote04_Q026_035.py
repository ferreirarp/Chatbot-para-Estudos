#!/usr/bin/env python3
"""ENEM 2018, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 26 a 35."""
from base import cl, mc, salvar
from r2018reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar

registrar()
LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
LIT = "Estudo do texto literário"
REP = "representação literária: natureza, função, organização e estrutura do texto literário"
PROC = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
FUN = "Funções da linguagem e comunicação (complemento)"
GRA = "Gramática da língua portuguesa (complemento)"
PC = "Estudo das práticas corporais"
ARV = "Produção e recepção de textos artísticos"

F = {
    "26": mc(
        "Texto sobre os valores dos Jogos Olímpicos e Paralímpicos, ligados à filosofia de Pierre de Coubertin: os valores olímpicos são **amizade, excelência e respeito**; os paralímpicos, **determinação, coragem, igualdade e inspiração**.\n\nA pergunta: nas aulas de Educação Física, em qual alternativa a atitude do colega corresponde corretamente ao valor citado?",
        "Cada alternativa descreve uma atitude e dá um nome de valor; só em uma o nome combina com a atitude. Fair play, honestidade, consideração pelo outro, conhecer os próprios limites, cuidar da saúde e combater o doping são atitudes de **respeito** (a si, ao outro e às regras). Resposta **E**.",
        {"A": "Simpatia, empatia, confiança e solidariedade descrevem a **amizade**, não a igualdade.",
         "B": "Tratamento igual, imparcialidade e oportunidades iguais descrevem a **igualdade**, não a amizade.",
         "C": "Dar o melhor de si e progredir conforme os próprios objetivos é a **excelência**, não a coragem.",
         "D": "Enfrentar a dor, o medo e a intimidação descreve a **coragem**, não a determinação."},
        "Leia só a descrição de cada alternativa e dê você mesmo o nome do valor. Depois compare com o nome que a alternativa deu.",
        recs(26, "D"),
        [cl(EF, PC, "o esporte", "Valores olímpicos e paralímpicos na Educação Física escolar"),
         cl(EF, PC, "práticas corporais e autonomia", "Fair play e respeito nas práticas esportivas")],
        "**Objetivo:** relacionar atitudes concretas aos valores olímpicos e paralímpicos.\n\n**O que facilita:** o texto lista os valores.\n\n**O que dificulta:** o texto não define os valores; o aluno precisa saber o que cada um significa, e as alternativas trocam os nomes de forma convincente. Foi uma questão difícil, segundo os dados do INEP."
        + inep(26),
        "Peça que a turma, durante um jogo, anote atitudes dos colegas e depois classifique cada uma num dos sete valores.",
        "Casos de doping e de fair play em Olimpíadas e Paralimpíadas (como Paris 2024) rendem bons exemplos para discutir o valor do respeito.",
        recsp(26),
        fontes(26)),
    "27": mc(
        "Texto da *Veja* (2014) com o título **\"Mais big do que bang\"**: pesquisadores de Harvard obtiveram forte evidência de que o universo começou pelo Big Bang, **mas este não foi explosão, e sim uma súbita expansão** de matéria e energia concentradas num ponto microscópico (a \"singularidade\").\n\nA pergunta: ao separar os elementos da expressão *Big Bang* no título, que intenção a autora revela?",
        "Em inglês, *big* é \"grande\" e *bang* é o barulho de explosão (\"bum!\"). Dizer \"mais big do que bang\" é dizer: foi mais um grande crescimento do que uma explosão. O título **sintetiza a ideia de que a teoria da expansão substitui a da explosão**. Resposta **C**.",
        {"A": "O texto diz justamente que **não** foi explosão.",
         "B": "O texto traz evidências, mas o jogo de palavras do título destaca a diferença expansão x explosão, não um resumo geral da pesquisa.",
         "D": "O título não trata de experiência anterior que se confirma.",
         "E": "De novo fala em explosão, o que o texto nega."},
        "Traduza: *big* = grande; *bang* = barulho de explosão. O título diz que houve mais de qual dos dois?",
        recs(27, "A"),
        [cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Título de texto de divulgação científica: jogo de palavras com Big Bang"),
         cl(LP, GRA, "Semântica e sentido das palavras", "Ressignificação de uma expressão estrangeira")],
        "**Objetivo:** interpretar o efeito de sentido de um título.\n\n**O que facilita:** o texto explica a diferença entre explosão e expansão.\n\n**O que dificulta:** é preciso saber o sentido de *bang*; mas foi uma das questões mais fáceis da prova."
        + inep(27),
        "Peça que cada aluno crie um título com jogo de palavras para uma notícia de ciência do mês.",
        "O telescópio James Webb, em operação desde 2022, traz novos dados sobre as primeiras galáxias e reacende o interesse pela origem do universo.",
        recsp(27),
        fontes(27)),
    "28": mc(
        "Peça da campanha \"Separe o lixo e acerte na lata\" (governo federal): uma garrafa PET com desenhos de fita métrica, tesoura, linha e um molde de tecido costurado, e a frase manuscrita \"Plástico velho pode virar tecido novo\". Ao lado, as latas de lixo \"úmido\" e \"seco\". O texto diz que a garrafa reciclada vira tecido, madeira sintética ou plástico novo; que separar o lixo facilita o trabalho dos catadores, gera renda e poupa recursos naturais.\n\nA pergunta: a linguagem não verbal serve de argumento para quê?",
        "A imagem mostra a garrafa se transformando em tecido (molde, tesoura, linha, fita métrica). O que a parte visual argumenta é o **reaproveitamento de material**. Resposta **A**.",
        {"B": "A facilidade na separação é dita no texto verbal, não mostrada na imagem.",
         "C": "A melhoria para os catadores aparece só no texto verbal.",
         "D": "Poupar recursos naturais também está só no texto verbal.",
         "E": "Gerar renda está no texto verbal; a imagem não mostra trabalhadores nem dinheiro."},
        "A pergunta é sobre a imagem. Cubra o texto de baixo e veja: o que a figura mostra acontecendo com a garrafa?",
        recs(28, "C"),
        [cl(LP, FUN, "Linguagem verbal e não verbal", "Imagem como argumento em campanha de reciclagem"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Campanha publicitária de coleta seletiva")],
        "**Objetivo:** distinguir o que a imagem argumenta do que o texto verbal diz.\n\n**O que facilita:** a frase \"plástico velho pode virar tecido novo\".\n\n**O que dificulta:** todas as alternativas aparecem no texto verbal; quem não prestar atenção ao \"não verbal\" do enunciado pode marcar qualquer uma."
        + inep(28),
        "Peça que a turma refaça a campanha só com imagens, para outro material (vidro, papel), e teste se os colegas entendem a mensagem.",
        "A Política Nacional de Resíduos Sólidos (Lei 12.305/2010) prevê coleta seletiva e inclusão dos catadores; o Brasil ainda recicla uma parcela pequena do lixo urbano.",
        recsp(28),
        fontes(28)),
    "29": mc(
        "Texto I: fotogramas são imagens feitas **sem câmera**, pondo objetos em contato direto com uma superfície fotossensível exposta à luz. Os artistas de vanguarda transformaram a técnica, que representou a incorporação da fotografia à arte moderna e \"seu **distanciamento da representação figurativa**\". Texto II: *Rayograph* (1922), de Man Ray: formas claras e escuras sobrepostas, com contornos borrados, em que mal se reconhece uma mão e outros objetos.\n\nA pergunta: como o \"distanciamento da representação figurativa\" se manifesta no fotograma?",
        "Representação figurativa é retratar as coisas como as vemos. No *Rayograph*, as formas aparecem cortadas por uma faixa, sobrepostas, com bordas difusas, em tons de cinza: é uma **composição experimental, fragmentada e de contornos difusos**. Resposta **C**.",
        {"A": "Há luz e sombra, e Man Ray participou do surrealismo, mas o texto I não fala de surrealismo; e o jogo de luz é a própria técnica, não o que gera o distanciamento.",
         "B": "O texto não fala de acaso dominando a técnica nem de crítica à arte realista.",
         "D": "A imagem não é abstração radical: ainda se reconhecem formas (como uma mão).",
         "E": "Imitar formas humanas seria aproximar-se da figuração, não se distanciar dela."},
        "Descreva a imagem com três palavras. Elas aparecem em qual alternativa?",
        recs(29, "A"),
        [cl(ART, ARV, "Artes Visuais", "Fotograma (rayograph) de Man Ray e as vanguardas"),
         cl(ART, ARV, "Conteúdos estruturantes das linguagens artísticas", "Figurativo x não figurativo na fotografia")],
        "**Objetivo:** relacionar um conceito do texto (distanciamento da figuração) às características visuais da obra.\n\n**O que facilita:** a imagem é claramente difusa e fragmentada.\n\n**O que dificulta:** A e D usam termos de história da arte (surrealismo, abstração) que parecem plausíveis. Foi uma questão difícil, segundo os dados do INEP."
        + inep(29),
        "Faça fotogramas em sala com papel fotossensível (ou papel colorido ao sol) e objetos do estojo; discuta o quanto dá para reconhecer cada objeto.",
        "Fotografia experimental e manipulação de imagens ganharam novo fôlego com as imagens geradas por inteligência artificial, que também se afastam do registro fiel.",
        recsp(29),
        fontes(29)),
    "30": mc(
        "Poema de Stela do Patrocínio (que viveu décadas internada em instituições psiquiátricas; seus textos foram transcritos de suas falas): \"Eu sobrevivi do nada, do nada / Eu não existia [...] Comecei existir com quinhentos milhões / e quinhentos mil anos / Logo de uma vez, já velha / Eu não nasci criança, nasci já velha / Depois é que eu virei criança / E agora continuei velha\".\n\nA pergunta: em que se manifesta a singularidade da expressão lírica desse poema?",
        "O poema rompe com a lógica do tempo: começar a existir com 500 milhões de anos, nascer velha, depois virar criança, depois velha de novo. O que torna essa voz singular é a **transgressão à razão, ecoada na desconstrução de referências temporais**. Resposta **E**.",
        {"A": "A infância aparece, mas não como lembrança resgatada; aparece fora de ordem.",
         "B": "As imagens têm uma lógica interna (o percurso velha-criança-velha); chamar a fala de \"delirante\" e as imagens de \"desconexas\" reduz o poema a sintoma.",
         "C": "Não há relato de experiências com o outro (alteridade).",
         "D": "Os versos não são incoerentes nem há elementos fantásticos (seres mágicos); há inversão do tempo."},
        "Monte a linha do tempo da voz do poema: como ela começa, o que vira depois, como termina?",
        recs(30, "B"),
        [cl(LP, LIT, PROC, "Poesia de Stela do Patrocínio: ruptura com o tempo linear"),
         cl(LP, LIT, REP, "Singularidade da voz lírica")],
        "**Objetivo:** reconhecer o procedimento que singulariza a voz lírica.\n\n**O que facilita:** as inversões de tempo são evidentes.\n\n**O que dificulta:** B e D atraem quem conhece a história da autora e lê o poema como \"delírio\"."
        + inep(30),
        "Apresente a história de Stela do Patrocínio e discuta: quem pode ser considerado poeta? O que muda quando a obra nasce da fala, não da escrita?",
        "A luta antimanicomial e a Lei da Reforma Psiquiátrica (Lei 10.216/2001) mudaram o tratamento em saúde mental no Brasil; 18 de maio é o Dia Nacional da Luta Antimanicomial.",
        recsp(30),
        fontes(30)),
    "31": mc(
        "Trecho de Eduardo Galeano (*Futebol ao sol e à sombra*): \"A história do futebol é uma triste viagem do prazer ao dever\". O jogo virou espetáculo, \"com poucos protagonistas e muitos espectadores\", e um dos negócios mais lucrativos do mundo, \"organizado não para ser jogado, mas para impedir que se jogue\". A tecnocracia impôs velocidade e força, que \"renuncia à alegria, atrofia a fantasia e proíbe a ousadia\". Por sorte ainda aparece algum atrevido que dribla todo mundo \"pelo puro prazer\".\n\nA pergunta: o que o texto indica sobre as mudanças no futebol?",
        "Para Galeano, o futebol virou espetáculo e negócio: algo para ver e consumir, não para jogar com prazer, e a criatividade foi sufocada. As mudanças **tornaram a modalidade um produto a ser consumido, negando sua dimensão criativa**. Resposta **D**.",
        {"A": "A tecnocracia existe, mas ela proíbe a ousadia e renuncia à alegria; não promove vivência lúdica.",
         "B": "O texto diz o contrário: o atleta habilidoso e inovador é exceção (\"por sorte ainda aparece\").",
         "C": "Fruição e improviso são o que o futebol perdeu, segundo o texto.",
         "E": "Galeano fala em **poucos** protagonistas e muitos espectadores, e não vê isso como algo positivo."},
        "Procure as palavras ligadas a dinheiro e consumo: \"espetáculo\", \"negócio\", \"lucrativo\", \"espectadores\".",
        recs(31, "A"),
        [cl(EF, PC, "o esporte", "Espetacularização e mercantilização do futebol"),
         cl(EF, PC, "possibilidades de vivência crítica e emancipada do lazer", "Futebol como prazer x futebol como dever")],
        "**Objetivo:** identificar a crítica do autor à transformação do esporte em mercadoria.\n\n**O que facilita:** o texto é muito claro e opinativo.\n\n**O que dificulta:** A, B, C e E usam palavras do texto (tecnocracia, jogadores) com o sentido invertido."
        + inep(31),
        "Compare o futebol de rua ou de várzea com o de um grande clube: quem joga, quem assiste, quem lucra, onde está a criatividade?",
        "A transformação de clubes brasileiros em Sociedades Anônimas do Futebol (SAF), desde a Lei 14.193/2021, reacende o debate sobre o futebol como negócio.",
        recsp(31),
        fontes(31)),
    "32": mc(
        "Foto de um show do grupo **O Teatro Mágico**: um cantor caracterizado com chapéu e maquiagem toca violão enquanto duas artistas fazem acrobacias num aro suspenso, com luzes e fumaça. O grupo faz composições autorais com referências do rock, do pop e da música folclórica brasileira.\n\nA pergunta: a originalidade dos shows tem relação com a ópera europeia do século XIX a partir de quê?",
        "A ópera do século XIX juntava música, canto, teatro, cenário e figurino num só espetáculo (a ideia de \"obra de arte total\"). O Teatro Mágico também combina música, teatro, circo, figurino e iluminação. A relação está na **integração de diversas linguagens artísticas**. Resposta **B**.",
        {"A": "A posição dos artistas no palco não é o que liga o grupo à ópera.",
         "C": "Música e texto literário juntos existem em qualquer canção; não explica a semelhança com a ópera.",
         "D": "O diálogo com o público não é característica da ópera do século XIX.",
         "E": "A ópera tem enredo, mas o show do grupo é uma sequência de canções, sem uma história contínua."},
        "Conte quantas artes diferentes aparecem na foto: música, circo, teatro, figurino, luz...",
        recs(32, "E"),
        [cl(ART, ARV, "Música", "O Teatro Mágico e a ópera: integração de linguagens"),
         cl(ART, ARV, "Teatro", "Espetáculo multilinguagem (música, circo, teatro)")],
        "**Objetivo:** reconhecer a integração de linguagens como traço comum entre a ópera e um espetáculo contemporâneo.\n\n**O que facilita:** a foto mostra várias artes ao mesmo tempo.\n\n**O que dificulta:** é preciso saber o que caracteriza a ópera; E atrai quem lembra que óperas contam histórias."
        + inep(32),
        "Peça que grupos montem uma apresentação de 3 minutos de uma canção juntando pelo menos três linguagens (música, movimento, cenário).",
        "Musicais e espetáculos que misturam circo, dança e música, como os do Cirque du Soleil, mantêm vivo o ideal de integração das artes.",
        recsp(32),
        fontes(32)),
    "33": mc(
        "Texto do blog *O devorador de livros* sobre *A menina que roubava livros*: a trajetória de Liesel Meminger é contada por \"uma narradora mórbida, **surpreendentemente simpática**\": a Morte. Resume a história (Alemanha nazista, 1939 a 1943, o irmão morto, o primeiro livro roubado) e avalia: a Morte \"dá um tom leve e divertido à narrativa deste duro confronto [...], **um sucesso absoluto – e raro – de crítica e público**\".\n\nA pergunta: considerando os objetivos dos gêneros textuais, que gênero é esse fragmento?",
        "O texto apresenta uma obra (resume o enredo) **e** a avalia (\"surpreendentemente simpática\", \"sucesso absoluto e raro\"). Apresentar com olhar crítico é o que define a **resenha**. Resposta **E**.",
        {"A": "Reportagem é gênero jornalístico que investiga um fato; este texto fala de um livro.",
         "B": "Um resumo não teria opiniões como \"surpreendentemente simpática\" e \"sucesso absoluto\".",
         "C": "A sinopse é impessoal; este texto tem avaliações do autor.",
         "D": "Não ensina nada nem dá instruções."},
        "Sublinhe os trechos de opinião. Se há resumo **e** opinião sobre uma obra, o gênero é resenha.",
        recs(33, "C"),
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Resenha crítica x sinopse x resumo"),
         cl(LP, "Estudo do texto", "modos de organização da composição textual", "Gênero resenha: apresentação e avaliação de obra")],
        "**Objetivo:** identificar o gênero pelo objetivo e pelas marcas do texto.\n\n**O que facilita:** as opiniões estão explícitas.\n\n**O que dificulta:** C (sinopse) atrai porque o texto resume o enredo; é preciso perceber as avaliações."
        + inep(33),
        "Peça que os alunos escrevam uma sinopse e uma resenha do mesmo filme e comparem.",
        "Resenhas em vídeo (booktubers, booktok) movimentam o mercado editorial e trouxeram de volta à lista de mais vendidos livros como *A menina que roubava livros*.",
        recsp(33),
        fontes(33)),
    "34": mc(
        "Texto I: *Estrutura vertical dupla*, de Norma Grimberg: escultura de cerâmica branca, feita de várias peças ovais empilhadas de modo irregular, formando uma coluna. Texto II: urna cerimonial marajoara (cerâmica, 1400 a 400 a.C.), do Museu Nacional, usada para guardar restos mortais.\n\nA pergunta: em que a obra de Grimberg se distingue da urna marajoara?",
        "A urna tinha uso: guardar ossos num ritual funerário. A escultura de Grimberg não serve para guardar nada; é feita só para ser vista e pensada. Ela **materializa a técnica (cerâmica) sem função utilitária**. Resposta **B**.",
        {"A": "A escultura é justamente irregular, sem simetria.",
         "C": "A escultura é mesmo irregular, mas isso é um traço de composição, não o que a distingue da urna como produção: o enunciado destaca que as duas usam a mesma matéria-prima, e a diferença de natureza entre elas é a função (uma serve a um ritual, a outra não).",
         "D": "Uma obra de arte não anula leituras afetivas; ela as provoca.",
         "E": "\"Integrar o suporte\" não diferencia as duas peças; as duas são de cerâmica, e a escultura tem até uma base separada."},
        "Pergunte para cada peça: \"para que serve?\". A diferença está na resposta.",
        recs(34, "C"),
        [cl(ART, ARV, "Artes Visuais", "Cerâmica utilitária marajoara x escultura contemporânea"),
         cl(ART, ARV, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Arte indígena marajoara")],
        "**Objetivo:** comparar obras de mesma matéria-prima quanto à função.\n\n**O que facilita:** a legenda diz que a urna é cerimonial.\n\n**O que dificulta:** as alternativas usam conceitos de composição (simetria, regularidade, suporte) que confundem. Foi uma questão difícil, segundo os dados do INEP."
        + inep(34),
        "Peça que a turma modele em argila um objeto útil e um objeto sem função, e discuta o que torna cada um \"arte\".",
        "O incêndio do Museu Nacional, em 2018, destruiu parte do acervo de arqueologia; o museu está em reconstrução e recupera peças, inclusive marajoaras.",
        recsp(34),
        fontes(34)),
    "35": mc(
        "Poema de Angélica Freitas (*Um útero é do tamanho de um punho*): \"o que será que ela quer / essa mulher de vermelho [...] não pode ser apenas / uma escolha casual [...] ela escolheu vermelho / ela sabe o que ela quer / e ela escolheu vestido / e ela é uma mulher / então com base nesses fatos / eu já posso afirmar / que conheço o seu desejo / caro watson, elementar: / o que ela quer sou euzinho\".\n\nA pergunta: que identidade a autora confere ao eu lírico?",
        "O eu lírico é um homem que, imitando o raciocínio de Sherlock Holmes (\"caro Watson, elementar\"), tira uma conclusão absurda (\"ela quer a mim\") a partir de clichês machistas (mulher de vermelho e de vestido \"quer alguma coisa\"). A autora ironiza esse homem: ele representa a **hipocrisia do discurso alicerçado sobre o senso comum**. Resposta **A**.",
        {"B": "O eu lírico reforça a imagem antiga da mulher como objeto de desejo; não há mudança de paradigma.",
         "C": "Ele não estabelece preceitos de psicologia feminina; só projeta o próprio desejo.",
         "D": "A relação de causa e efeito é falsa e ridicularizada; o poema não a valoriza.",
         "E": "Não há valorização da sensibilidade; há um raciocínio preconceituoso."},
        "Quem fala no poema? Um homem ou uma mulher? A autora concorda com ele ou zomba dele?",
        recs(35, "B"),
        [cl(LP, LIT, REP, "Ironia e eu lírico masculino em Angélica Freitas"),
         cl(LP, LIT, "produção literária e processo social", "Poesia contemporânea e crítica ao machismo")],
        "**Objetivo:** perceber a ironia e a distância entre autora e eu lírico.\n\n**O que facilita:** a conclusão absurda (\"euzinho\") e a paródia de Sherlock Holmes.\n\n**O que dificulta:** confundir a voz do poema com a da autora e marcar B. Foi uma das questões mais difíceis da prova, segundo os dados do INEP."
        + inep(35),
        "Peça que a turma reescreva o poema com a voz da mulher de vermelho respondendo ao \"euzinho\".",
        "O debate sobre assédio e a ideia de que a roupa \"justifica\" investidas masculinas aparecem em campanhas como \"Não é Não\", criada no Carnaval e transformada em lei federal em 2023 (Lei 14.786).",
        recsp(35),
        fontes(35)),
}

salvar(PROVA, F)
