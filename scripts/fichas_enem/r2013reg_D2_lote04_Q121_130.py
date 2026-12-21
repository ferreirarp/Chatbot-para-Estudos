#!/usr/bin/env python3
"""ENEM 2013, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 121 a 130 (Linguagens)."""
from base import cl, mc, salvar
from r2013reg_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas nesta sessão (firecrawl, 21/12/2026): em todas a letra publicada aparece
# e coincide com o gabarito oficial do banco. Endereços copiados de docs/status/listas/descomplica_2013_D2.txt.
registrar("121", "gripado-penso-entre-espirros-em-como-palavra/")
registrar("122", "o-capitulo-apresenta-o-instante-em-que-bras-cubas/")
registrar("123", "para-carr-internet-atua-no-comercio-da-distracao/")
registrar("124", "tudo-no-mundo-comecou-com-um-sim-uma-molecula-disse-sim/")
registrar("125", "frequentemente-circulam-na-midia-textos-de-divulgacao-cientifica/")
registrar("126", "ao-tecer-consideracoes-sobre-tecnologias-da-contemporaneidade/")
registrar("127", "contemporaneidade-identificada-na-performance-instalacao-artista-mineiro/")
registrar("128", "os-objetivos-que-motivam-os-seres-humanos-estabelecer/")
registrar("129", "o-poema-de-oswald-de-andrade-remonta-ideia/")
registrar("130", "considerando-se-informacoes-abordadas-no-texto/")

ARTES = "Artes"
TXT = "Estudo do texto"
ORG = "modos de organização da composição textual"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
LIT = "Estudo do texto literário"
REPR = "representação literária: natureza, função, organização e estrutura do texto literário"
GENEROS = ("associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros "
           "(épico/narrativo, lírico e dramático) e formas diversas")
RUPTURA = "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira"
NACIONAL = "processos de formação literária e de formação nacional"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
GRA = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"
DIG = "Estudo dos gêneros digitais"
FSOC = "a função social das novas tecnologias"
PRT = "Produção e recepção de textos artísticos"

F = {
    "121": mc(
        "Texto de S. Rodrigues (Veja, 2011) sobre a origem da palavra \"gripe\": \"Partiu da Itália em 1743 a epidemia de gripe que disseminou pela Europa, além do vírus propriamente dito, dois vocábulos virais: o italiano influenza e o francês grippe. O primeiro era um termo derivado do latim medieval influentia, que significava 'influência dos astros sobre os homens'. O segundo era apenas a forma nominal do verbo gripper, isto é, 'agarrar'. Supõe-se que fizesse referência ao modo violento como o vírus se apossa do organismo infectado.\"\n\nA pergunta: a coesão do trecho se faz pela retomada de termos e pela elipse. Em que fragmento há coesão por elipse do sujeito?",
        "Elipse é a omissão de um termo que o leitor recupera pelo contexto. Em \"Supõe-se que **fizesse** referência ao modo violento...\", o sujeito de \"fizesse\" não aparece: é \"o segundo\" vocábulo, o francês *grippe*, mencionado na frase anterior. Resposta **E**.",
        {"A": "O sujeito está escrito: \"a palavra gripe\".",
         "B": "O sujeito está escrito, apenas depois do verbo: \"a epidemia de gripe\" partiu.",
         "C": "O sujeito está escrito: \"O primeiro\", que retoma *influenza* (coesão por retomada, não por elipse).",
         "D": "O sujeito está escrito: \"O segundo\", que retoma *grippe* (coesão por retomada)."},
        "Em cada alternativa, pergunte ao verbo principal: quem? Em qual delas a resposta não está escrita na frase?",
        recs("121"),
        [cl(POR, TXT, ORG, "Coesão por elipse e por retomada"),
         cl(POR, GRA, "Sintaxe e pontuação", "Sujeito elíptico")],
        prof("121",
             "identificar a coesão por elipse do sujeito, distinguindo-a da coesão por retomada.",
             "a pergunta já informa os dois mecanismos (retomada e elipse), e quatro alternativas têm sujeito escrito.",
             "na alternativa B o sujeito vem depois do verbo, e nas C e D o sujeito é um termo que retoma outro, o que pode confundir quem não separa retomada de elipse.",
             "A H18 pede identificar os elementos que concorrem para a progressão temática e para a organização de textos: o sujeito elíptico de \"fizesse\" liga a última frase à anterior sem repetir a palavra."),
        "Peça que os alunos reescrevam a última frase com o sujeito explícito (\"Supõe-se que o termo grippe fizesse...\") e comparem as duas versões.",
        "A palavra \"influenza\" continua sendo usada em campanhas de saúde para nomear o vírus da gripe.",
        recsp("121"),
        fontes("121")),
    "122": mc(
        "Capítulo LIV, \"A pêndula\", de Memórias póstumas de Brás Cubas, de Machado de Assis. Depois de beijar Virgília, casada com Lobo Neves, Brás não dorme e ouve todas as horas da noite. Conta que, quando perdia o sono, o tique-taque do relógio parecia dizer que ele ia ter \"um instante menos de vida\"; imaginava um velho diabo contando: \"— Outra de menos...\". Mesmo assim, dava corda ao relógio para contar todos os seus instantes perdidos, pois \"o relógio é definitivo e perpétuo\". Naquela noite, porém, a sensação foi outra, deleitosa: não ouvia \"os instantes perdidos, mas os minutos ganhados\".\n\nA pergunta: nesse contexto, por que a metáfora do relógio desconstrói certos paradigmas (modelos) românticos?",
        "No Romantismo, o amor costuma ser idealizado, fora do tempo. Aqui, o relógio **materializa o tempo**: Brás mede o amor em minutos \"ganhados\" e a vida em instantes \"perdidos\". A emoção do beijo é traduzida em contagem de tempo, o que **redireciona o comportamento idealista** do narrador. Resposta **D**.",
        {"A": "Brás tem plena percepção do tempo: ouve \"as horas todas da noite\".",
         "B": "Brás é \"defunto autor\", mas o capítulo não fala da inutilidade de acompanhar o tempo; ele dá corda ao relógio para contar os instantes.",
         "C": "O relógio mede a vida e o prazer, não o desejo de enriquecer.",
         "E": "O narrador não compara a duração do beijo à perpetuidade do relógio; ele diz que, naquela noite, contou minutos ganhados."},
        "O que Brás faz com o relógio quando ele para? Como ele \"mede\" a noite depois do beijo?",
        recs("122"),
        [cl(POR, LIT, RUPTURA, "Realismo de Machado e ruptura com a idealização romântica"),
         cl(POR, LIT, REPR, "Metáfora do relógio em Memórias póstumas")],
        prof("122",
             "reconhecer como uma metáfora realista quebra a idealização romântica do amor.",
             "o texto deixa claro que Brás conta o tempo, tanto o perdido quanto o \"ganhado\".",
             "é preciso conhecer o que eram os \"paradigmas românticos\" e perceber a ironia machadiana; as alternativas B e E usam expressões do texto (\"defunto autor\", \"perpétuo\") fora do sentido.",
             "A H16 pede relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário: a metáfora do relógio é o procedimento que marca a ruptura realista com o idealismo romântico."),
        "Compare o trecho com um poema romântico de amor e peça que os alunos apontem onde o tempo aparece (ou não aparece) em cada um.",
        "A obra de Machado de Assis está em domínio público e pode ser lida gratuitamente em bibliotecas digitais.",
        recsp("122"),
        fontes("122")),
    "123": mc(
        "Reportagem de E. Roxo (Folha de S.Paulo, 2012) com o título \"Para Carr, internet atua no comércio da distração\". O jornalista Nicholas Carr, autor de \"A geração superficial\", acredita que a internet não estimula a inteligência, torna o raciocínio mais raso e fragmenta a atenção. Mais: há empresas obtendo lucro com a fragilidade da nossa atenção: \"Quanto mais tempo passamos on-line e quanto mais rápido passamos de uma informação para a outra, mais dinheiro as empresas de internet fazem\". \"Essas empresas estão no comércio da distração\".\n\nA pergunta: que crítica de Carr justifica o título do texto?",
        "O título fala em \"comércio da distração\": a ideia de que alguém ganha dinheiro com a nossa distração. A crítica que justifica isso é a de que a internet **garante a empresas a obtenção de mais lucro com a recente fragilidade de nossa atenção**. Resposta **E**.",
        {"A": "O texto não fala da qualidade da informação.",
         "B": "É uma crítica de Carr, mas fala de raciocínio e atenção, não do comércio que o título menciona.",
         "C": "Também é uma ideia de Carr, mas não explica a palavra \"comércio\" do título.",
         "D": "É ideia do texto, mas não justifica o título; falta a relação com o lucro."},
        "Que palavra do título indica dinheiro? Qual alternativa fala de dinheiro?",
        recs("123"),
        [cl(POR, DIG, FSOC, "Internet, atenção e economia da distração"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Relação entre título e argumento")],
        prof("123",
             "relacionar o título de uma reportagem à crítica específica que o justifica.",
             "a palavra \"comércio\" do título aponta para a única alternativa que fala de lucro.",
             "B, C e D trazem ideias verdadeiras do texto; o aluno que não volta ao título escolhe uma delas.",
             "A H4 pede reconhecer posições críticas aos usos sociais que são feitos das linguagens e dos sistemas de comunicação e informação: Carr critica o uso da internet pelas empresas para lucrar com a distração."),
        "Peça que os alunos contem quantas vezes trocam de aplicativo em dez minutos de uso do celular e discutam quem ganha com isso.",
        "O tempo que jovens passam em redes sociais e aplicativos é tema de debate entre educadores e especialistas em saúde.",
        recsp("123"),
        fontes("123")),
    "124": mc(
        "Fragmento de A hora da estrela (1977), de Clarice Lispector. O narrador começa: \"Tudo no mundo começou com um sim. Uma molécula disse sim a outra molécula e nasceu a vida.\" Diz que continuará a escrever enquanto tiver perguntas sem resposta; pergunta-se \"Como começar pelo início, se as coisas acontecem antes de acontecer?\"; afirma \"Pensar é um ato. Sentir é um fato. Os dois juntos — sou eu que escrevo o que estou escrevendo\"; e diz que precisa registrar os fatos antecedentes antes de contar a história.\n\nA pergunta: nesse fragmento, a voz narrativa peculiar de Clarice se nota porque o narrador faz o quê?",
        "O narrador não conta fatos: ele reflete sobre a origem da vida (\"Tudo no mundo começou com um sim\"), sobre suas perguntas sem resposta e sobre **como escrever a própria história** (\"Como começar pelo início?\", \"sou eu que escrevo o que estou escrevendo\"). É **um sujeito que reflete sobre questões existenciais e sobre a construção do discurso**. Resposta **C**.",
        {"A": "O narrador não é distante nem indiferente: ele se coloca no texto e se envolve com o que escreve.",
         "B": "Ele diz o contrário: quer descobrir \"os porquês\" e registrar os fatos antecedentes.",
         "D": "O narrador hesita sobre como começar, não sobre escolher palavras exatas.",
         "E": "Ele discute questões filosóficas, mas a afirmação de que isso é incomum na ficção é falsa e não descreve o fragmento."},
        "O narrador conta uma história ou fala sobre como vai contá-la? Que perguntas ele se faz?",
        recs("124"),
        [cl(POR, LIT, GENEROS, "Narrador reflexivo em Clarice Lispector"),
         cl(POR, LIT, REPR, "Metaficção e questões existenciais")],
        prof("124",
             "caracterizar o narrador reflexivo de Clarice Lispector, que pensa sobre a existência e sobre o próprio ato de narrar.",
             "o fragmento está cheio de perguntas e de comentários sobre a escrita, o que aponta para a alternativa C.",
             "o texto não segue uma sequência de fatos e exige leitura paciente; as alternativas D e E parecem próximas da correta.",
             "A H16 pede relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário: a voz narrativa que reflete sobre o próprio discurso é o procedimento característico da obra."),
        "Peça que os alunos escrevam o começo de uma história em que o narrador hesita sobre como começar, imitando o tom do fragmento.",
        "A protagonista de A hora da estrela, Macabéa, é uma migrante nordestina no Rio de Janeiro, o que liga o romance ao tema da migração interna no Brasil.",
        recsp("124"),
        fontes("124")),
    "125": mc(
        "Texto I (site de saúde): a vitamina D pode ser produzida naturalmente pela exposição ao sol, mas também existe em alguns alimentos comuns, como manteiga, nata, gema de ovo e fígado. Texto II: \"Mas a vitamina D é realmente uma vitamina? Está presente nas comidas que os humanos normalmente consomem?\" Embora exista em algum percentual na gordura do peixe, ela não está em nossas dietas, a não ser que se enriqueça artificialmente um alimento, como o leite com vitamina D. \"A natureza planejou que você a produzisse em sua pele, e não a colocasse direto em sua boca.\"\n\nA pergunta: comparando os dois textos, em que o Texto II se contrapõe ao I?",
        "O Texto I diz que a vitamina D vem do sol e também de alimentos comuns. O Texto II discorda: diz que ela quase não está nos alimentos e que a natureza planejou sua produção **na pele**. Ou seja, enfatiza que a vitamina D é **mais produzida pelo corpo do que absorvida pelos alimentos**. Resposta **C**.",
        {"A": "O Texto II apenas pergunta se ela é mesmo uma vitamina; não comprova nada cientificamente.",
         "B": "Os dois textos concordam que a vitamina D é importante; esse não é o ponto de oposição.",
         "D": "O Texto II diz que há um pouco na gordura do peixe e que o leite só a contém quando enriquecido artificialmente.",
         "E": "O corpo produz a vitamina D naturalmente, na pele; artificial é o enriquecimento de alimentos."},
        "Segundo cada texto, de onde vem a vitamina D? Em qual ponto eles discordam?",
        recs("125"),
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Textos de divulgação científica com informações divergentes"),
         cl(POR, TXT, LEIT, "Leitura comparativa de textos de divulgação")],
        prof("125",
             "comparar dois textos de divulgação científica e identificar o ponto em que divergem.",
             "a frase final do Texto II (\"produzisse em sua pele, e não a colocasse direto em sua boca\") resume a oposição.",
             "as alternativas A, D e E distorcem detalhes do Texto II (pergunta tomada como prova, leite, \"artificialmente\").",
             "A H22 pede relacionar, em diferentes textos, opiniões, temas, assuntos e recursos linguísticos: o aluno compara o que cada texto afirma sobre a origem da vitamina D."),
        "Ligue a questão à Biologia: discuta com a turma por que a exposição ao sol é importante para a vitamina D e por que o protetor solar continua necessário.",
        "A vitamina D é produzida na pele em resposta à luz do sol, e a exposição solar e a suplementação são temas de pesquisa na área da saúde.",
        recsp("125"),
        fontes("125")),
    "126": mc(
        "Texto \"O bit na galáxia de Gutenberg\" (L. C. Neitzel). Neste século, a escrita divide terreno com vários meios de comunicação. É preciso relativizar a postura diante da informática: ela é novidade, mas suas bases estão nos modelos informativos anteriores, inclusive na tradição oral. \"A impressão é a matriz que deflagrou todo esse processo comunicacional eletrônico.\" O autor enfatiza o parentesco entre o computador e a escrita, vendo a informática como um \"desdobramento daquilo que a produção literária impressa e, anteriormente, a tradição oral já traziam consigo\".\n\nA pergunta: segundo o texto, a escrita contribui para a evolução das novas tecnologias por quê?",
        "O texto diz que a impressão é \"a matriz\" do processo comunicacional eletrônico e que a informática é um \"desdobramento\" da produção impressa. Logo, a escrita **fornece base essencial para o progresso das tecnologias de comunicação e informação**. Resposta **E**.",
        {"A": "O texto não diz que a escrita se desenvolve em paralelo; diz que ela é a base das novas tecnologias.",
         "B": "O texto não fala da importância atual das impressões em papel.",
         "C": "A transição da tradição oral é mencionada, mas o ponto é a escrita como base da informática.",
         "D": "O texto não fala de padrão de vida nem de desenvolvimento social."},
        "Que palavras o texto usa para ligar a impressão à informática (\"matriz\", \"desdobramento\")? O que elas indicam?",
        recs("126"),
        [cl(POR, DIG, FSOC, "Escrita, impressão e informática"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Relativizar o novo a partir do antigo")],
        prof("126",
             "compreender a relação, defendida pelo texto, entre a escrita impressa e as novas tecnologias.",
             "as palavras \"matriz\" e \"desdobramento\" indicam que a escrita é a base da informática.",
             "o vocabulário (\"imbricação\", \"novidativo\", \"deflagrou\") é pouco usual, e a alternativa C retoma a tradição oral, citada no texto.",
             "A H30 pede relacionar as tecnologias de comunicação e informação ao desenvolvimento das sociedades e ao conhecimento que elas produzem: o texto mostra a informática como continuação da escrita e da imprensa."),
        "Monte com a turma uma linha do tempo: fala, escrita à mão, imprensa, rádio, TV, computador, celular. O que cada meio herdou do anterior?",
        "Livros digitais e audiolivros convivem hoje com o livro impresso, mostrando a coexistência de meios descrita no texto.",
        recsp("126"),
        fontes("126")),
    "127": mc(
        "Fotografia da performance/instalação \"Mercado de Artes / Mercado de Bananas\", do artista mineiro Paulo Nazareth (Miami Art Basel, EUA, 2011). O artista está em pé ao lado de uma Kombi abarrotada de bananas, segurando uma placa em espanhol com a frase traduzida como \"Não me esqueçam quando eu for um nome importante\".\n\nA pergunta: em que reside principalmente a contemporaneidade da obra?",
        "A obra junta elementos que remetem ao Brasil e à América Latina (a Kombi, as bananas, a placa em espanhol) a uma das maiores feiras de arte dos Estados Unidos, e brinca com o duplo sentido de \"mercado\" (de arte e de bananas). Assim, ela **articula questões de identidade, território e códigos de linguagens**, típicas da arte contemporânea. Resposta **C**.",
        {"A": "Não há referências ao modernismo mineiro na obra.",
         "B": "A obra não usa técnicas e suportes tradicionais (pintura, escultura); usa o próprio corpo, objetos e um veículo.",
         "D": "A placa ironiza a ideia de fama, mas o artista não imita celebridades.",
         "E": "A montagem é bem visível (a Kombi cheia de bananas); nada está camuflado."},
        "O que a Kombi, as bananas e a placa em espanhol lembram? E onde a obra foi apresentada?",
        recs("127"),
        [cl(ARTES, PRT, "Artes Visuais", "Performance e instalação na arte contemporânea"),
         cl(ARTES, PRT, "Conteúdos estruturantes das linguagens artísticas", "Identidade e território na arte")],
        prof("127",
             "reconhecer características da arte contemporânea numa performance/instalação.",
             "a imagem é chamativa e o título (\"Mercado de Artes / Mercado de Bananas\") sugere o jogo de sentidos.",
             "o aluno precisa ler a imagem como obra de arte, e não como cena do cotidiano, e conhecer a ideia de performance.",
             "A H13 pede analisar as diversas produções artísticas como meio de explicar diferentes culturas, padrões de beleza e preconceitos: a obra discute a imagem da América Latina no mercado de arte internacional."),
        "Discuta com a turma o duplo sentido de \"mercado\" no título e peça que criem um título com o mesmo tipo de jogo para outra obra.",
        "Feiras internacionais de arte reúnem galerias de vários países e são espaços importantes de circulação da arte contemporânea.",
        recsp("127"),
        fontes("127")),
    "128": mc(
        "Quadrinho \"Quadrinho quadrado\", de C. Xavier, com o título \"Definições intangíveis\". Os quadros dizem: \"Um livro é feito de letras que formam palavras e de palavras dispostas em sentenças\" (e alguém pergunta: \"Será um livro uma sentença?\"); \"Um livro é feito de papel costurado ou colado em páginas\"; \"Um livro é feito de histórias e sonhos (d)escritos\"; \"Mas um livro só é um livro quando é feito sobretudo de...\" e, no último quadro, um leitor com o livro aberto: \"— OLHOS!\"\n\nA pergunta: que função de linguagem predomina no texto?",
        "O quadrinho tenta definir o que é um livro: fala da forma (letras, palavras, sentenças, papel, páginas) e do conteúdo (histórias e sonhos), até concluir que o livro precisa do leitor. É um **exercício de reflexão sobre os princípios que estruturam a forma e o conteúdo de um livro**: predomina a função metalinguística. Resposta **D**.",
        {"A": "O quadrinho não tenta convencer o leitor a fazer nada.",
         "B": "Não há foco nos sentimentos do autor; as frases são definições.",
         "C": "A conclusão valoriza o leitor (\"olhos\"), o oposto de um contato superficial e automático.",
         "E": "O quadrinho não descreve etapas de produção; ele define o que é um livro."},
        "O quadrinho conta uma história ou tenta definir alguma coisa? O que ele define?",
        recs("128"),
        [cl(POR, FUN, "Funções da linguagem", "Função metalinguística em quadrinho"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Quadrinho e definição")],
        prof("128",
             "identificar a função de linguagem predominante num quadrinho que define o que é um livro.",
             "o título \"Definições intangíveis\" e a repetição de \"Um livro é feito de\" indicam que o texto fala de si mesmo.",
             "a alternativa E também fala de livro e de leitor, e a B cita \"sonhos e histórias\", que aparecem no quadrinho.",
             "A H19 pede analisar a função da linguagem predominante nos textos em situações específicas de interlocução: o quadrinho usa a linguagem para refletir sobre o próprio objeto livro, o que caracteriza a metalinguagem."),
        "Peça que os alunos completem a frase \"Um livro é feito de...\" de várias formas e montem um quadrinho coletivo.",
        "Feiras e bienais do livro mantêm o livro impresso em circulação ao lado das versões digitais.",
        recsp("128"),
        fontes("128")),
    "129": mc(
        "Painel \"brasilidade em construção\", da exposição \"Oswald de Andrade: o culpado de tudo\" (Museu da Língua Portuguesa, 2011-2012). Mostra o poema de Oswald: \"a europa curvou-se ante o Brasil / 7 a 2 / 3 a 1 / A injustiça de Cette / 4 a 0 / 2 a 1 / 2 a 0 / 3 a 1 / E meia dúzia na cabeça dos portugueses\". Em volta, anotações à mão: \"País do FUTEBOL\", \"Números como versos\", \"Cette = ?? Não! Clube francês!\", \"Meia dúzia = 6\" e \"Vitórias do Clube Paulistano\".\n\nA pergunta: quanto à identidade nacional, o que constituem as anotações em torno dos versos?",
        "As anotações explicam referências históricas e culturais do poema (os placares são vitórias do Clube Paulistano numa excursão à Europa; Cette era um clube francês) e apontam recursos de construção (\"Números como versos\"). Elas são **direcionamentos possíveis para uma leitura crítica de dados histórico-culturais**. Resposta **A**.",
        {"B": "O poema, modernista, rompe com a forma clássica (versos feitos de placares).",
         "C": "As anotações não rejeitam a ideia de \"país do futebol\"; apenas a assinalam.",
         "D": "Nada indica que as anotações sejam de um leitor estrangeiro; elas explicam referências para o público do museu.",
         "E": "As anotações não substituem palavras do poema por outras."},
        "Leia as anotações em volta do poema. Elas trocam palavras, criticam o poema ou ajudam a entendê-lo?",
        recs("129"),
        [cl(POR, LIT, RUPTURA, "Modernismo de Oswald de Andrade"),
         cl(POR, LIT, NACIONAL, "Futebol e identidade nacional")],
        prof("129",
             "reconhecer o papel de anotações que orientam a leitura crítica de um poema modernista.",
             "as anotações são curtas e claramente explicativas (\"Meia dúzia = 6\", \"Clube francês!\").",
             "o aluno precisa entender que o poema faz uma leitura irônica da identidade nacional e que as anotações orientam essa leitura, sem rejeitá-la.",
             "A H20 pede reconhecer a importância do patrimônio linguístico para a preservação da memória e da identidade nacional: as anotações recuperam a memória histórica que dá sentido ao poema."),
        "Peça que os alunos escrevam um poema só com placares de jogos marcantes do Brasil e anotem, em volta, o que cada um significa.",
        "O Museu da Língua Portuguesa, em São Paulo, foi reinaugurado em 2021, depois do incêndio que o atingiu em 2015.",
        recsp("129"),
        fontes("129")),
    "130": mc(
        "Texto de R. Azzi (\"As razões de ser guarani-kaiowá\", 2012): \"Na verdade, o que se chama genericamente de índios é um grupo de mais de trezentos povos que, juntos, falam mais de 180 línguas diferentes.\" Cada povo tem suas histórias, tradições e olhares sobre a vida; em comum, têm comunhão com o ambiente, respeito aos mais velhos, preocupação com as futuras gerações e o senso de que a felicidade individual depende do êxito do grupo. Essas ideias são indispensáveis para qualquer noção moderna de civilização. \"Os verdadeiros representantes do atraso no nosso país não são os índios, mas aqueles que se pautam por visões preconceituosas e ultrapassadas de 'progresso'.\"\n\nA pergunta: ao iniciar o texto com \"Na verdade\", qual é o principal objetivo do autor?",
        "\"Na verdade\" anuncia uma correção a uma ideia comum: o que se chama genericamente de \"índios\" são, de fato, mais de trezentos povos diferentes. O autor traz **informações pouco divulgadas** para **defender esses povos como civilizações**, contra as **visões preconcebidas** de atraso. Resposta **E**.",
        {"A": "O texto expõe características comuns, mas o objetivo de \"Na verdade\" é corrigir uma visão preconceituosa.",
         "B": "O autor não busca ser reconhecido como especialista.",
         "C": "A comunhão com a natureza é citada, mas o texto não sugere, a partir dela, respeitar o meio ambiente.",
         "D": "O texto nega que o modo de vida indígena seja ultrapassado; ultrapassadas são as visões preconceituosas."},
        "\"Na verdade\" corrige alguma ideia. Que ideia comum sobre os indígenas o autor quer corrigir?",
        recs("130"),
        [cl(POR, ARG, "organização e progressão textual", "Expressão \"Na verdade\" e introdução do argumento"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Combate a visões preconcebidas")],
        prof("130",
             "inferir o objetivo do autor a partir da expressão que abre o texto.",
             "a última frase do texto (\"Os verdadeiros representantes do atraso...\") confirma a intenção de combater preconceitos.",
             "as alternativas A e C descrevem partes do texto, e a D inverte o sentido de \"ultrapassadas\".",
             "A H23 pede inferir em um texto quais são os objetivos de seu produtor e quem é seu público-alvo: \"Na verdade\" mostra que o autor escreve para corrigir a visão de um leitor que generaliza os indígenas."),
        "Peça que os alunos pesquisem o nome de três povos indígenas do seu estado e uma característica de cada um.",
        "O Censo 2022 do IBGE registrou 391 etnias e 295 línguas indígenas no Brasil, números maiores que os do Censo anterior.",
        recsp("130"),
        fontes("130")),
}

salvar(PROVA, F)
