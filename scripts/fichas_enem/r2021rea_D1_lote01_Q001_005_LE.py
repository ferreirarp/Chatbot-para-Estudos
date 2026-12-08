#!/usr/bin/env python3
"""ENEM 2021, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 1 a 5 (inglês e espanhol)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_reaplicacao_D1_CD1"
ING, ESP = "Língua Inglesa", "Língua Espanhola"
LE = "Língua estrangeira: leitura e gramática (complemento)"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
TX = "Estudo do texto"
# Resoluções do Kuadro (as URLs apareceram na listagem "ENEM PPL 2021" lida nesta sessão)
K = "https://old.kuadro.com.br/gabarito/enem%20ppl/2021/"


def kq(chave, caminho, desc):
    novo(chave, f"{desc}: resolução comentada (Kuadro)", K + caminho, "comentario")
    return K + caminho


u1i = kq("k1i", "ingles/enem-ppl-2021-what-is-it-about-serena-that-inspire/72262", "ENEM PPL 2021, inglês: texto sobre Serena Williams")
u2i = kq("k2i", "ingles/enem-ppl-2021-tendo-em-vista-a-abrangncia-do-ingls/72263", "ENEM PPL 2021, inglês: cartum sobre variedades do inglês")
u3i = kq("k3i", "ingles/enem-ppl-2021-a-guide-to-harvarda-cappella-a-cappe/72264", "ENEM PPL 2021, inglês: A Guide to Harvard A Cappella")
u4i = kq("k4i", "ingles/enem-ppl-2021-anyway-you-can-spend-your-whole-life/72266", "ENEM PPL 2021, inglês: canção Anyway")
u5i = kq("k5i", "ingles/enem-ppl-2021-how-on-line-gamers-are-solving-scien/72267", "ENEM PPL 2021, inglês: gamers e ciência")
u1e = kq("k1e", "espanhol/enem-ppl-2021-no-se-raje-chicanita-para-missy-anza/72268", "ENEM PPL 2021, espanhol: poema No se raje, chicanita")
u2e = kq("k2e", "espanhol/enem-ppl-2021-las-empanadas-nos-pican-la-lengua-un/72269", "ENEM PPL 2021, espanhol: Las empanadas nos pican la lengua")
u3e = kq("k3e", "espanhol/enem-ppl-2021-disponvel-em-www-publibace-com-acess/72272", "ENEM PPL 2021, espanhol: anúncio Échémosle la mano al planeta")
u4e = kq("k4e", "espanhol/enem-ppl-2021-dobru-mi-suriname-nuestro-caribe-un-/72273", "ENEM PPL 2021, espanhol: o poeta Dobru, do Suriname")
u5e = kq("k5e", "espanhol/enem-ppl-2021-coleccin-material-de-lectura-un-acie/72274", "ENEM PPL 2021, espanhol: coleção Material de Lectura")

EH = "https://enemhub.com.br/questao/"
novo("eh1i", "ENEM PPL 2021, inglês: What is it about Serena (EnemHub)", EH + "enem-2021-ppl-ingles-002", "comentario")
novo("eh4i", "ENEM PPL 2021, inglês: Anyway (EnemHub)", EH + "enem-2021-ppl-ingles-005", "comentario")
novo("eh5i", "ENEM PPL 2021, inglês: How On-line Gamers are Solving Science's Biggest Problems (EnemHub)", EH + "enem-2021-ppl-ingles-003", "comentario")
novo("eh5e", "ENEM PPL 2021, espanhol: Colección Material de Lectura (EnemHub)", EH + "enem-2021-ppl-espanhol-004", "comentario")
novo("est1i", "ENEM PPL 2021, questão sobre Serena Williams (Estuda.com)", "https://app.estuda.com/questoes/?id=7813141", "comentario")
G1 = "https://g1.globo.com/pi/piaui/ingresso-universitario/noticia/2022/10/28/responda-5-questoes-de-ingles-e-veja-se-esta-preparado-para-o-enem-2022.ghtml"
novo("g1ing", "Responda 5 questões de inglês e veja se está preparado para o Enem (g1), com questões do ENEM PPL 2021", G1, "artigo")
novo("dogbone", "Dog and bone: significado da gíria rimada cockney (The Phrase Finder, em inglês)", "https://www.phrases.org.uk/idioms/dog-and-bone.html", "artigo")
novo("cockney", "Let's take a butcher's at cockney rhyming slang (blog Nossas Línguas, governo do Canadá, em inglês)", "https://our-languages.canada.ca/en/blogue-blog/cockney-rhyming-slang-eng", "artigo")
novo("anzaldua", "Gloria Anzaldúa: apresentação da autora e de Borderlands (Universidade da Pensilvânia, em espanhol)", "https://ccat.sas.upenn.edu/romance/spanish/219/13eeuu/anzaldua.html", "artigo")

F = {
    "1-ingles": mc(
        "Trecho de um texto do site *The Undefeated* sobre a tenista **Serena Williams**. O autor faz uma série de perguntas: o que nela inspira tanto ódio (*vitriol*)? Seria por dominar um esporte antes visto como de elite? Por ser considerada agressiva demais (se John McEnroe e Boris Becker eram piores)? Por vencer demais? Ou por ser **assumidamente negra**, uma mulher que fala o que pensa e cuja única adversária real é ela mesma?\n\nA pergunta: qual é o objetivo do texto?",
        "O texto é construído com **perguntas em sequência** (\"Is it that...? Is it because...?\"), e cada uma testa uma possível razão para as críticas que Serena recebe. O autor descarta várias (elitismo do tênis, agressividade, excesso de vitórias) e sugere a última: o racismo. Ou seja, ele **examina as razões das frequentes críticas** à atleta. Resposta **D**.",
        {"A": "Althea Gibson e Arthur Ashe aparecem só como exemplo de que o tênis deixou de ser exclusivo; o texto não conta a evolução do esporte.",
         "B": "A hashtag *#CarefreeBlackGirl* descreve Serena, mas o texto não apresenta nenhuma campanha de incentivo.",
         "C": "O texto não discute o nível de competitividade do tênis; discute por que a atleta é atacada.",
         "E": "O autor **rebate** a acusação de agressividade (lembra que McEnroe e Becker \"levam o prêmio\" nisso); não condena a atleta."},
        "Quando um texto é feito de **perguntas encadeadas**, ele está investigando causas. Veja qual hipótese o autor rejeita e qual ele deixa por último.",
        [rec("k1i", "correta", "Kuadro"), rec("eh1i", "enunciado", "EnemHub"), rec("g1ing", "enunciado", "g1")],
        [cl(ING, ARG, "formas de apresentação de diferentes pontos de vista", "Texto opinativo sobre as críticas a Serena Williams"),
         cl(ING, LE, "Compreensão global do texto", "Perguntas retóricas como estratégia de argumentação")],
        "**Objetivo:** reconhecer o propósito de um texto opinativo em inglês.\n\n**O que facilita:** a primeira frase (\"What is it about Serena that inspires such vitriol?\") já anuncia o tema: as razões do ódio.\n\n**O que dificulta:** a palavra *vitriol* é pouco conhecida, e o aluno que não a entende pode cair em E, lendo \"too aggressive\" como acusação do autor. Na verdade o autor cita a agressividade para descartá-la.\n\n**Dados do INEP:** habilidade H7 (relacionar um texto em língua estrangeira, as estruturas linguísticas, sua função e seu uso social); difícil (cerca de 625 pontos).",
        "Peça que os alunos listem as quatro perguntas do texto e, ao lado de cada uma, a resposta que o próprio autor dá (sim, não, sugere). Assim fica visível que o texto é um exame de hipóteses.",
        "O debate sobre racismo e misoginia nos ataques a atletas negras continua: casos com Serena Williams, Naomi Osaka e jogadores de futebol vítimas de injúria racial em estádios aparecem com frequência no noticiário.",
        recp("k1i", "eh1i"),
        (u1i, EH + "enem-2021-ppl-ingles-002", "https://app.estuda.com/questoes/?id=7813141", G1)),
    "2-ingles": mc(
        "Cartum de M. Flanagan. Um homem ao lado de um telefone público diz: **\"Please, mate, bung us some dosh for the dog and bone!\"**. O outro, de turbante, responde: **\"I don't understand. I only speak English!\"**.\n\nA pergunta: considerando que o inglês é falado no mundo todo, por que a comunicação falha?",
        "O primeiro homem fala a **gíria cockney** de Londres: *mate* (amigo), *bung* (passar, dar), *dosh* (dinheiro) e *dog and bone* (telefone, pela rima com *phone*). Ele pede dinheiro para o telefone. O outro fala inglês, mas outra variedade, e não reconhece essas expressões. A graça está em que **os dois falam inglês**, só que **variedades distintas** da língua. Resposta **A**.",
        {"B": "Ninguém comete erro: a gíria cockney é uma variedade legítima, com regras próprias.",
         "C": "O cartum não mostra ninguém aprendendo inglês; o segundo homem diz que **só** fala inglês.",
         "D": "As frases são adequadas a cada variedade; o problema é que uma não é conhecida pelo outro falante.",
         "E": "Não há resistência a mudanças da língua; há desconhecimento de uma variedade regional."},
        "Quando dois personagens falam \"a mesma língua\" e não se entendem, pense em **variação linguística** (regional, social).",
        [rec("k2i", "correta", "Kuadro"), rec("dogbone", "dica", "The Phrase Finder"), rec("cockney", "analise", "Governo do Canadá")],
        [cl(ING, LE, "Aspectos culturais e interculturalidade", "Variedades do inglês: a gíria rimada cockney"),
         cl(ING, LE, "Vocabulário e expressões em contexto", "dosh, bung, mate e dog and bone")],
        "**Objetivo:** reconhecer a variação linguística no inglês como língua global.\n\n**O que facilita:** a fala \"I only speak English\" mostra que o problema não é falta de inglês.\n\n**O que dificulta:** o aluno não conhece as gírias e pode achar que o primeiro homem fala \"errado\" (B ou D), o que é uma visão preconceituosa da variação.\n\n**Dados do INEP:** habilidade H8 (reconhecer a importância da produção cultural em língua estrangeira como representação da diversidade cultural e linguística); dificuldade mediana (cerca de 580 pontos).",
        "Mostre exemplos de *rhyming slang* (\"apples and pears\" = stairs; \"dog and bone\" = phone) e peça um paralelo com gírias regionais brasileiras que um falante de outro estado não entenderia.",
        "O inglês tem hoje mais falantes não nativos do que nativos, e se fala em \"Englishes\" (inglês indiano, nigeriano, australiano etc.), cada um com vocabulário próprio.",
        recp("k2i", "dogbone", "cockney"),
        (u2i, "https://www.phrases.org.uk/idioms/dog-and-bone.html", "https://our-languages.canada.ca/en/blogue-blog/cockney-rhyming-slang-eng")),
    "3-ingles": mc(
        "Post do site da Universidade Harvard: **\"A Guide to Harvard 'A Cappella!'\"**. A autora diz que **\"A cappella is such a big deal on all college campuses these days\"**, por isso resolveu escrever sobre o que Harvard oferece: muitos grupos talentosos, encontros frequentes, turnês. A questão explica que *a cappella* é cantar sem instrumentos.\n\nA pergunta: o que indica a expressão *big deal*?",
        "*Big deal* significa \"algo muito importante, que faz sucesso\". Dizer que o canto a cappella é *a big deal on all college campuses* é dizer que essa atividade é **valorizada em todas as universidades**. O resto do texto confirma: muitos grupos, shows, turnês. Resposta **C**.",
        {"A": "O texto não fala em contratação nem em competições.",
         "B": "*Deal* também pode ser \"acordo, negócio\", mas aqui a expressão *big deal* não tem esse sentido; não há contratos lucrativos.",
         "D": "O texto diz que os grupos são talentosos, não que **todos os grandes talentos** de Harvard estão neles.",
         "E": "*Big* não se refere ao tamanho dos grupos, e o texto diz que a cappella é importante em **todos** os campi, não só em Harvard."},
        "Expressões idiomáticas não se traduzem palavra por palavra: *big deal* não é \"grande acordo\", é \"coisa importante\".",
        [rec("k3i", "correta", "Kuadro")],
        [cl(ING, LE, "Vocabulário e expressões em contexto", "Sentido da expressão idiomática big deal"),
         cl(ING, TX, "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Post de blog universitário sobre grupos a cappella")],
        "**Objetivo:** inferir o sentido de expressão idiomática pelo contexto.\n\n**O que facilita:** o contexto (muitos grupos, shows, turnês) deixa claro que é algo valorizado.\n\n**O que dificulta:** a tradução literal de *deal* (acordo, negócio) leva a B, e a de *big* (grande) leva a E.\n\n**Dados do INEP:** habilidade H5 (associar vocábulos e expressões de um texto em língua estrangeira ao seu tema); dificuldade mediana (cerca de 601 pontos).",
        "Monte com a turma uma lista de expressões com *deal* (\"big deal\", \"no big deal\", \"it's a deal\", \"deal with\") e peça que deduzam o sentido de cada uma a partir de frases-exemplo.",
        "Grupos vocais a cappella ficaram populares com filmes e séries (como *A Escolha Perfeita*) e com vídeos de redes sociais; no Brasil, corais universitários também mantêm essa tradição.",
        recp("k3i"),
        (u3i,)),
    "4-ingles": mc(
        "Fragmento da canção **\"Anyway\"**, de Martina McBride. Cada estrofe apresenta uma dificuldade e termina com uma ordem: você pode passar a vida construindo algo e uma tempestade levar tudo, **\"Build it anyway\"**; o sonho pode nunca chegar, **\"Dream it anyway\"**; é difícil crer que o amanhã será melhor, **\"Believe it anyway\"**; a pessoa amada pode ir embora, **\"Love 'em anyway\"**.\n\nA pergunta: com base na palavra *anyway*, o que o fragmento faz?",
        "*Anyway* quer dizer \"mesmo assim, de qualquer jeito\". A canção lista obstáculos (tempestade, sonho distante, mundo louco, abandono) e, depois de cada um, manda continuar: construa, sonhe, acredite, ame **mesmo assim**. É um **incentivo à persistência diante das dificuldades**. Resposta **E**.",
        {"A": "A canção diz que uma tempestade pode **destruir** o que se construiu; não exalta construções sólidas.",
         "B": "O verso \"This world's gone crazy\" mostra preocupação, mas a canção responde a ela com \"Believe it anyway\"; o foco é a persistência, não o temor.",
         "C": "Ao contrário: o texto admite que é difícil acreditar que o amanhã será melhor.",
         "D": "A canção reconhece que a pessoa amada pode partir, mas manda amar **mesmo assim**; não expõe descrença."},
        "Em letras de música, procure o **refrão** ou a palavra repetida: ela costuma resumir a mensagem. Aqui, *anyway* = \"mesmo assim\".",
        [rec("k4i", "correta", "Kuadro"), rec("eh4i", "enunciado", "EnemHub"), rec("g1ing", "enunciado", "g1")],
        [cl(ING, LE, "Vocabulário e expressões em contexto", "Sentido de anyway (mesmo assim) na canção"),
         cl(ING, LE, "Compreensão global do texto", "Mensagem de persistência em letra de canção")],
        "**Objetivo:** relacionar a palavra-título ao sentido global da canção.\n\n**O que facilita:** a estrutura repetitiva (dificuldade + \"... it anyway\").\n\n**O que dificulta:** quem lê só um verso isolado (\"This world's gone crazy\", \"they can choose to walk away\") pode marcar B ou D.\n\n**Dados do INEP:** habilidade H5 (associar vocábulos e expressões de um texto em língua estrangeira ao seu tema); fácil (cerca de 558 pontos).",
        "Ouça a canção com a turma e peça que cada aluno escreva uma estrofe nova no mesmo molde: uma dificuldade real da vida escolar + \"... it anyway\".",
        "O tema da resiliência aparece muito em discursos de atletas e em campanhas de saúde mental; vale discutir a diferença entre persistir e se cobrar demais.",
        recp("k4i", "eh4i"),
        (u4i, EH + "enem-2021-ppl-ingles-005", G1)),
    "5-ingles": mc(
        "Reportagem do jornal *The Guardian*: **\"How On-line Gamers are Solving Science's Biggest Problems\"**. Gamers e cientistas parecem uma união estranha, mas os dois resolvem problemas dentro de regras. A análise genética, por exemplo, procura **padrões** em dados aparentemente aleatórios; transformada num jogo parecido com Candy Crush, os jogadores ajudam a achar mutações ligadas a câncer e Alzheimer. A neurocientista Erinma Ochu explica: **\"Our brains are geared up to recognise patterns, and we do it better than computers\"**.\n\nA pergunta: por que os jogadores podem ajudar os cientistas?",
        "A explicação está na fala da cientista: nosso cérebro é preparado para **reconhecer padrões**, e faz isso melhor que os computadores. Por isso, pôr dados genéticos na forma de jogo de \"achar padrões\" permite que milhares de jogadores ajudem a pesquisa. Resposta **C**.",
        {"A": "Seguir regras aparece como ponto comum entre jogos e ciência, mas o texto não diz que é por isso que os gamers ajudam; o motivo destacado é reconhecer padrões.",
         "B": "O texto não diz que os jogadores se interessam por estudar ciência; eles jogam, e a ciência aproveita.",
         "D": "Quem programa os jogos são os **desenvolvedores** (game developers), não os jogadores.",
         "E": "O texto não fala em desejo de ajudar a humanidade; fala de uma habilidade cognitiva."},
        "Em perguntas \"por quê?\", procure **conectivos de causa** e falas de especialistas: aqui, a citação de Erinma Ochu traz a resposta.",
        [rec("k5i", "correta", "Kuadro"), rec("eh5i", "enunciado", "EnemHub")],
        [cl(ING, LE, "Compreensão global do texto", "Ciência cidadã: jogos on-line e reconhecimento de padrões"),
         cl(ING, TX, "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Reportagem de divulgação científica")],
        "**Objetivo:** localizar informação explícita em reportagem em inglês.\n\n**O que facilita:** a palavra *patterns* aparece várias vezes, inclusive na fala da cientista.\n\n**O que dificulta:** a alternativa A usa uma informação verdadeira do primeiro parágrafo (\"solving problems within a given set of rules\"), que não é a resposta à pergunta.\n\n**Dados do INEP:** habilidade H6 (utilizar os conhecimentos da língua estrangeira e de seus mecanismos como meio de ampliar as possibilidades de acesso a informações, tecnologias e culturas); dificuldade mediana (cerca de 564 pontos).",
        "Apresente um projeto real de ciência cidadã (como Foldit ou Zooniverse) e discuta com o professor de Biologia por que o olho humano ainda supera máquinas em certas tarefas.",
        "Projetos de ciência cidadã seguem ativos; ao mesmo tempo, a inteligência artificial avançou muito no reconhecimento de padrões (por exemplo, na previsão da estrutura de proteínas), o que rende um bom debate sobre a afirmação da cientista.",
        recp("k5i", "eh5i"),
        (u5i, EH + "enem-2021-ppl-ingles-003")),
    "1-espanhol": mc(
        "Fragmento do poema **\"No se raje, chicanita\"**, de Gloria Anzaldúa (do livro *Borderlands/La frontera*). A voz do poema fala a uma menina chicana (de origem mexicana nos EUA): **não desista**, aguente firme; sua linhagem é antiquíssima, suas **raízes** são como as das algarobeiras, bem plantadas. Admite que \"nos tiraram as terras\", mas diz que **nunca tirarão o orgulho** de ser mexicana, chicana, tejana, nem o espírito indígena, e termina: \"y vivas, m'ijita, retevivas\".\n\nA pergunta: em que se fundamenta o apelo do eu lírico?",
        "O apelo central (\"No se raje\" = não se acovarde, não desista) se apoia nas **origens**: linhagem antiquíssima, raízes profundas, \"tu origen\", orgulho de ser chicana, espírito indígena. O eu lírico pede que a menina **valorize suas origens** para resistir. Resposta **B**.",
        {"A": "O poema não promete uma sociedade sem dificuldades; prevê que os chicanos podem continuar \"muriéndonos de hambre como siempre\".",
         "C": "O poema admite a perda das terras (\"nos han quitado las tierras\") e não fala em recuperá-las; o que não se perde é o orgulho.",
         "D": "A morte por ganância dos invasores não aparece; o poema diz que os *gringos* se matam entre si.",
         "E": "Não há revolta contra a resignação dos chicanos; o poema elogia a resistência (\"derechitas caminamos\")."},
        "Ache as palavras que se repetem no poema: *linaje, raíces, origen, orgullo*. Elas apontam a base do apelo.",
        [rec("k1e", "correta", "Kuadro"), rec("anzaldua", "analise", "Universidade da Pensilvânia")],
        [cl(ESP, LIT, "produção literária e processo social", "Poesia chicana: identidade e resistência em Gloria Anzaldúa"),
         cl(ESP, LE, "Aspectos culturais e interculturalidade", "Identidade chicana na fronteira México-Estados Unidos")],
        "**Objetivo:** reconhecer a literatura em língua espanhola como expressão de identidade cultural.\n\n**O que facilita:** palavras transparentes como *origen, raíces, orgullo*.\n\n**O que dificulta:** o verbo *rajarse* (desistir, acovardar-se) é pouco conhecido; e o trecho sobre as terras perdidas pode levar a C.\n\n**Dados do INEP:** habilidade H8 (reconhecer a importância da produção cultural em língua estrangeira como representação da diversidade cultural e linguística); dificuldade mediana (cerca de 563 pontos).",
        "Explique quem são os chicanos e o que foi a perda de territórios mexicanos para os EUA no século XIX (com o professor de História). Depois, peça que os alunos achem no poema as marcas de mistura de línguas (*gringos*, *m'ijita*, *retevivas*).",
        "Políticas migratórias na fronteira entre México e Estados Unidos seguem no centro do debate político americano, e a identidade latina é tema frequente na música e no cinema.",
        recp("k1e", "anzaldua"),
        (u1e, "https://ccat.sas.upenn.edu/romance/spanish/219/13eeuu/anzaldua.html")),
    "2-espanhol": mc(
        "Reportagem do jornal colombiano *El Colombiano*: **\"Las empanadas nos pican la lengua\"**. A empanada, prato típico da culinária *paisa* (de Antioquia), terá um festival. O texto lembra que ela aparece num conto de Tomás Carrasquilla e em poemas e **ditados populares**. Uma linguista diz que a cultura de um povo pode ser rastreada **por seus refrões**, e que \"en Antioquia los dichos usan bastante la comida\".\n\nA pergunta: o que se conclui sobre os alimentos da culinária paisa para essa população?",
        "O texto mostra que a empanada vai **além da cozinha**: está na literatura, em poemas e sobretudo nos **ditados** (*dichos, refranes*). A linguista confirma que a comida aparece muito nas expressões da língua local. Ou seja, os alimentos **transcendem a culinária**, chegando ao campo cultural e linguístico. O próprio título brinca com isso: as empanadas \"picam a língua\" (no sentido de estar na boca do povo). Resposta **C**.",
        {"A": "\"Pican la lengua\" é uma brincadeira do título; o texto não diz que a empanada causa ardência.",
         "B": "O texto fala de um festival da empanada, não de festivais para **cada** prato.",
         "D": "Poemas e escritos aparecem, mas a ideia central é a presença da comida na língua e na cultura, não a \"paixão\" dos poetas.",
         "E": "As \"noites de verão\" são do trecho do conto de Carrasquilla; não é uma informação sobre o sabor da empanada."},
        "Títulos de reportagem muitas vezes fazem **jogo de palavras**. Leia o texto inteiro para ver qual sentido se confirma.",
        [rec("k2e", "correta", "Kuadro")],
        [cl(ESP, LE, "Aspectos culturais e interculturalidade", "Culinária paisa e ditados populares de Antioquia (Colômbia)"),
         cl(ESP, LE, "Compreensão global do texto", "Relação entre comida, cultura e linguagem")],
        "**Objetivo:** reconhecer marcas culturais e linguísticas num texto jornalístico em espanhol.\n\n**O que facilita:** a fala da linguista resume a ideia (\"los alimentos, la religión y en general la cultura de una población se pueden rastrear por sus refranes\").\n\n**O que dificulta:** o título figurado (A) e detalhes verdadeiros mas laterais (B, E).\n\n**Dados do INEP:** habilidade H8 (reconhecer a importância da produção cultural em língua estrangeira como representação da diversidade cultural e linguística); dificuldade mediana (cerca de 591 pontos).",
        "Peça que a turma pesquise ditados brasileiros com comida (\"farinha do mesmo saco\", \"enfiar o pé na jaca\") e compare com *dichos* em espanhol.",
        "Festivais gastronômicos e o reconhecimento de pratos como patrimônio imaterial (no Brasil, o ofício das baianas de acarajé, por exemplo) mostram a ligação entre comida e identidade.",
        recp("k2e"),
        (u2e,)),
    "3-espanhol": mc(
        "Anúncio da empresa gráfica HECA. No topo: **\"Únete a nuestro esfuerzo...\"** (junte-se ao nosso esforço). Abaixo: conheça nossos produtos reciclados e cuide do meio ambiente; **\"Echémosle la mano al planeta\"**; a empresa diz buscar alternativas para cuidar do ambiente. A imagem mostra **duas mãos** segurando o planeta, de onde sai uma árvore.\n\nA pergunta: considerando texto e imagem, a que a expressão \"echémosle la mano\" convoca o leitor?",
        "*Echar una mano* é \"dar uma mão, ajudar\". A forma *echémosle* está na 1ª pessoa do plural (\"vamos dar uma mão\"), o que inclui empresa e leitor juntos. As mãos que seguram o planeta reforçam a ideia. A expressão convoca o leitor a **atuar em conjunto na preservação do planeta**. Resposta **B**.",
        {"A": "O anúncio divulga produtos reciclados, mas a expressão pedida não fala de consumo; fala de ajudar o planeta junto.",
         "C": "Não há oferta de emprego; \"Únete\" é convite a participar do esforço ambiental.",
         "D": "O anúncio não pede que o leitor divulgue alternativas ao desperdício de papel.",
         "E": "A colaboração pedida é com o planeta (\"al planeta\"), não com as indústrias gráficas."},
        "Em anúncio, junte **verbo + imagem**: *echar una mano* (ajudar) + mãos segurando a Terra.",
        [rec("k3e", "correta", "Kuadro")],
        [cl(ESP, LE, "Vocabulário e expressões em contexto", "Expressão echar una mano (ajudar) em anúncio"),
         cl(ESP, ARG, "relação entre usos e propósitos comunicativos", "Linguagem verbal e não verbal em publicidade ambiental")],
        "**Objetivo:** relacionar expressão idiomática e imagem num anúncio.\n\n**O que facilita:** o desenho das mãos e o tema ambiental explícito.\n\n**O que dificulta:** quase nada; é a questão mais fácil do bloco de espanhol. Quem se fixa em \"productos reciclados\" pode marcar A.\n\n**Dados do INEP:** habilidade H5 (associar vocábulos e expressões de um texto em língua estrangeira ao seu tema); facílima (cerca de 495 pontos).",
        "Use o anúncio para ensinar o imperativo na 1ª pessoa do plural (*echemos, cuidemos, unámonos*) e peça que os alunos criem um cartaz ambiental com essa forma verbal.",
        "As conferências do clima (COP) e o debate sobre reciclagem de papel e plástico mantêm a publicidade ambiental, e o chamado *greenwashing* (propaganda verde enganosa), em evidência.",
        recp("k3e"),
        (u3e,)),
    "4-espanhol": mc(
        "Texto do jornal cubano *Granma* sobre o poeta **Robin \"Dobru\" Raveles**, do Suriname. Quando estudante, um professor de holandés dizia que o **sranantongo** (a língua popular do país) era pobre demais para a poesia. Indignado, o jovem levou no dia seguinte **um poema escrito em sranantongo**, desmentindo o professor. Depois, Dobru lutou pela identidade cultural e política do Suriname, foi preso por criticar o governo colonial e virou Poeta Nacional. Sua biografia foi lançada na Feira do Livro de Havana.\n\nA pergunta: pelo que foi marcada a criação poética de Dobru?",
        "O episódio central é a resposta ao professor: Dobru escreveu poesia justamente na língua que diziam ser \"pobre demais\". Sua obra é marcada pela **valorização do sranantongo como língua de cultura**, ligada à luta pela identidade do Suriname. Resposta **C**.",
        {"A": "A avó não escreveu obra nenhuma: ela ficou brava ao ler um poema do neto sobre sua \"morte\".",
         "B": "A Feira do Livro de Havana foi onde se lançou o livro **sobre** Dobru, anos depois; não orientou sua poesia.",
         "D": "Dobru criticou o governo colonialista holandês; não defendeu a presença colonial.",
         "E": "O texto não fala do bloqueio econômico a Cuba."},
        "Biografias trazem **episódios-chave** que resumem a vida do personagem. Aqui é o poema escrito na língua desprezada pelo professor.",
        [rec("k4e", "correta", "Kuadro")],
        [cl(ESP, LE, "Aspectos culturais e interculturalidade", "Línguas crioulas e identidade: o sranantongo no Suriname"),
         cl(ESP, LIT, "produção literária e processo social", "Poesia e resistência anticolonial de Robin Dobru Raveles")],
        "**Objetivo:** identificar informação central em texto biográfico em espanhol.\n\n**O que facilita:** o episódio do professor é contado em detalhe no início.\n\n**O que dificulta:** o texto cita vários elementos (avó, prisão, Feira de Havana) que viram distratores.\n\n**Dados do INEP:** habilidade H6 (utilizar os conhecimentos da língua estrangeira como meio de ampliar o acesso a informações, tecnologias e culturas); dificuldade mediana (cerca de 574 pontos).",
        "Relacione o caso de Dobru ao preconceito linguístico no Brasil: que variedades do português são vistas como \"pobres\"? Mostre poetas que escrevem em variedades populares (Patativa do Assaré, por exemplo).",
        "A valorização de línguas indígenas e crioulas é tema da Década Internacional das Línguas Indígenas (2022-2032), proclamada pela ONU.",
        recp("k4e"),
        (u4e,)),
    "5-espanhol": mc(
        "Texto do jornal mexicano *Excélsior* sobre a coleção **Material de Lectura**, da UNAM. É apresentada como \"fetiche literário, documento histórico e instrumento de iniciação à leitura\"; há 40 anos oferece aos jovens \"una probadita\" da melhor poesia, conto e ensaio ibero-americanos. Os folhetos **conquistaram gerações**; a versão impressa **ainda se esgota** nas feiras, e a digital é a mais lida da universidade, com **cinco milhões de leitores**.\n\nA pergunta: qual é a função do texto?",
        "O texto acumula elogios (\"un acierto literario\", \"han conquistado a diversas generaciones\") e números de sucesso (vendas esgotadas, cinco milhões de leitores). Ele **celebra o êxito** da coleção na universidade. Resposta **E**.",
        {"A": "Há dados históricos (1977, 40 anos), mas servem para mostrar o sucesso duradouro; o texto não é uma contextualização histórica.",
         "B": "O formato dos folhetos (11 x 20 cm, 45 páginas) é só um detalhe descritivo.",
         "C": "A versão digital é **gratuita** (\"consulta gratuita\"); o texto não busca aumentar vendas.",
         "D": "As feiras aparecem como lugar onde a coleção esgota, não como tema a ser defendido."},
        "Veja o **título**: \"un acierto literario\" (um acerto, um sucesso). Títulos de notícia costumam indicar o tom do texto.",
        [rec("k5e", "correta", "Kuadro"), rec("eh5e", "enunciado", "EnemHub")],
        [cl(ESP, ARG, "função sociocomunicativa do gênero", "Notícia que celebra a coleção Material de Lectura da UNAM"),
         cl(ESP, LE, "Compreensão global do texto", "Identificação da finalidade do texto pelo título e pelos dados")],
        "**Objetivo:** reconhecer a função de um texto jornalístico em espanhol.\n\n**O que facilita:** o título e o vocabulário elogioso.\n\n**O que dificulta:** cada distrator pega um detalhe verdadeiro (história, formato, feiras, versão digital).\n\n**Dados do INEP:** habilidade H7 (relacionar um texto em língua estrangeira, as estruturas linguísticas, sua função e seu uso social); dificuldade mediana (cerca de 586 pontos).",
        "Peça que os alunos sublinhem no texto as palavras de avaliação positiva e os números. Depois, discuta: que projeto de leitura da escola ou da cidade mereceria uma notícia como essa?",
        "Programas de incentivo à leitura com livros baratos ou gratuitos (bibliotecas digitais públicas, coleções de bolso) seguem como estratégia de formação de leitores na América Latina.",
        recp("k5e", "eh5e"),
        (u5e, EH + "enem-2021-ppl-espanhol-004")),
}

salvar(PROVA, F)
