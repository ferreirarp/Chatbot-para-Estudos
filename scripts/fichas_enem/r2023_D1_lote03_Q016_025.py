#!/usr/bin/env python3
"""ENEM 2023, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 16 a 25."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_reaplicacao_D1_CD1"
POR, ART = "Língua Portuguesa", "Artes"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ARTE = "Produção e recepção de textos artísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2023-ppl/dia-1-questao-{n}"
INEP = "https://download.inep.gov.br/enem/provas_e_gabaritos/2023_PV_reaplicacao_PPL_D1_CD1.pdf"
NG22 = "https://nogabarito.com.br/questao/enem-2023-d1-ppl-azul-022"

for n in range(16, 26):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2023 PPL)", MEM.format(n=n), "comentario")
novo("ng22", "Questão 22 do ENEM 2023 PPL, com resolução (No Gabarito)", NG22, "comentario")
novo("carta", "Carta de Pero Vaz de Caminha", "https://pt.wikipedia.org/wiki/Carta_de_Pero_Vaz_de_Caminha", "wikipedia")
novo("lit_info", "Literatura de informação", "https://pt.wikipedia.org/wiki/Literatura_de_Informa%C3%A7%C3%A3o", "wikipedia")
novo("variacao", "Variação linguística", "https://pt.wikipedia.org/wiki/Varia%C3%A7%C3%A3o_lingu%C3%ADstica", "wikipedia")
novo("norma", "Norma-padrão", "https://pt.wikipedia.org/wiki/Norma-padr%C3%A3o", "wikipedia")
novo("bagno", "Marcos Bagno (linguista, autor de Preconceito linguístico)", "https://pt.wikipedia.org/wiki/Marcos_Bagno", "wikipedia")
novo("amarelo", "Emicida: AmarElo - É Tudo pra Ontem (documentário)", "https://pt.wikipedia.org/wiki/Emicida:_Amarelo_-_%C3%89_Tudo_pra_Ontem", "wikipedia")
novo("joao_rio", "Paulo Barreto (João do Rio)", "https://pt.wikipedia.org/wiki/Paulo_Barreto", "wikipedia")
novo("verissimo", "Luis Fernando Verissimo", "https://pt.wikipedia.org/wiki/Luis_Fernando_Ver%C3%ADssimo", "wikipedia")
novo("afro_atlanticas", "Histórias Afro-Atlânticas (exposição com obra de Rosana Paulino)", "https://pt.wikipedia.org/wiki/Hist%C3%B3rias_Afro-Atl%C3%A2nticas_(exposi%C3%A7%C3%A3o)", "wikipedia")
novo("autorretrato_br", "Autorretratística no Brasil (cita Rosana Paulino)", "https://pt.wikipedia.org/wiki/Autorretrat%C3%ADstica_no_Brasil", "wikipedia")
novo("vertumnus", "Arcimboldo, Rodolfo II como Vertumnus (página da imagem na Wikipédia, domínio público)", "https://pt.wikipedia.org/wiki/Ficheiro:Giuseppe_Arcimboldo_-_Rudolf_II_of_Habsburg_as_Vertumnus_-_Google_Art_Project.jpg", "wikipedia")
novo("maneirismo", "Maneirismo", "https://pt.wikipedia.org/wiki/Estilo_maneirista", "wikipedia")
novo("warhol", "Andy Warhol", "https://pt.wikipedia.org/wiki/Andrew_Warhol", "wikipedia")
novo("monalisa", "Mona Lisa (inclui as releituras de Warhol)", "https://pt.wikipedia.org/wiki/Monalisa", "wikipedia")
novo("figuracao_livre", "Figuração livre (movimento de Basquiat e Keith Haring)", "https://pt.wikipedia.org/wiki/Figura%C3%A7%C3%A3o_livre", "wikipedia")
novo("grafite", "Grafite (arte urbana)", "https://pt.wikipedia.org/wiki/Grafiteiro", "wikipedia")
novo("vida_menina", "Minha Vida de Menina", "https://pt.wikipedia.org/wiki/Minha_Vida_de_Menina", "wikipedia")
novo("morley", "Helena Morley", "https://pt.wikipedia.org/wiki/Helena_Morley", "wikipedia")

F = {
    "16": mc(
        "Trecho da carta de Pero Vaz de Caminha ao rei de Portugal, escrita em 1500. Ele conta que ainda não acharam ouro nem prata, mas que a terra tem **bons ares**, **águas infinitas** e é tão \"graciosa\" que, se aproveitada, **\"dar-se-á nela tudo\"**. Diz que o melhor fruto será **\"salvar esta gente\"** (converter os indígenas) e que a terra serviria de parada para a navegação até Calicute.\n\nA pergunta: em que reside a importância documental da carta?",
        "A carta é o primeiro texto escrito sobre a terra que viria a ser o Brasil. Ela registra **o que os portugueses viram e pretendiam** (procurar metais, aproveitar a terra, catequizar, apoiar a rota das Índias) e, ao mesmo tempo, **mostra como se escrevia o português em 1500** (\"lha\", \"dar-se-á\", \"em ela\", \"acrescentamento\"). É um **registro histórico e linguístico** da época. Resposta **E**.",
        {"A": "As formas antigas (\"lha\", \"em ela\") eram o português **comum** da época, não usos raros. Por isso elas são valiosas como registro.",
         "B": "O trecho mostra entusiasmo e interesse, não estranhamento. Além disso, a importância documental vai além da reação pessoal do autor.",
         "C": "A carta não lista as rotinas de bordo; ela descreve a terra e as intenções da Coroa.",
         "D": "A carta é formal e dirigida ao rei, mas isso não é o que a torna um documento importante: o valor está no que ela registra sobre o momento histórico e a língua."},
        "\"Importância documental\" = o que o texto **guarda** para quem vem depois. Uma carta antiga guarda **fatos** (história) e **jeito de escrever** (língua).",
        [rec("mem16", "correta", "Memorize Vestibular"), rec("carta", "enunciado"), rec("lit_info", "dica")],
        [cl(POR, LIT, "processos de formação literária e de formação nacional", "Carta de Caminha como registro histórico e linguístico de 1500"),
         cl(POR, "Estudo do texto", "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Literatura de informação: carta ao rei")],
        "**Objetivo:** reconhecer o valor de um texto antigo como patrimônio histórico e linguístico.\n\n**O que facilita:** a carta é muito estudada no ensino médio.\n\n**O que dificulta:** D descreve uma característica verdadeira da carta (formalidade diante do rei), mas não a sua importância documental; A confunde marcas antigas com usos raros.\n\n**Dados do INEP:** habilidade H20 (reconhecer a importância do patrimônio linguístico para a preservação da memória e da identidade nacional); dificuldade mediana (cerca de 603 pontos). Segundo dados divulgados pela Memorize, cerca de 41% acertaram.",
        "Peça que os alunos \"traduzam\" o trecho para o português de hoje e listem as palavras e construções que mudaram (\"lha\", \"dar-se-á\", \"em ela\"). Depois, discutam o que a carta revela sobre os interesses portugueses: metais, terra, conversão e rota comercial.",
        "A carta de Caminha foi inscrita em 2005 no Programa Memória do Mundo da UNESCO, que reúne documentos considerados patrimônio da humanidade.",
        recp("carta", "lit_info", "mem16"),
        (MEM.format(n=16), INEP)),
    "17": mc(
        "Postagem do rapper Emicida numa rede social, em maio de 2020: **\"Aí, maloqueiro, aí, maloqueira / Levanta essa cabeça / Enxuga essas lágrimas, certo? / Respira fundo e volta pro ringue / Cê vai sair dessa prisão / Cê vai atrás desse diploma / [...] tendeu? / Faz isso por nóiz [...] / Te vejo no pódio\"**.\n\nA pergunta: que tipo de linguagem o autor usa?",
        "As marcas são de uma fala **jovem e urbana**, típica das periferias de grandes cidades como São Paulo: o vocativo **\"maloqueiro/maloqueira\"**, as formas reduzidas **\"cê\"** e **\"tendeu?\"** (entendeu?), a grafia **\"nóiz\"**, a interjeição **\"aí\"**. É a linguagem **empregada por falantes urbanos jovens de determinada região**. Resposta **D**.",
        {"A": "O texto está em versos e tem ritmo, mas a pergunta é sobre a **variedade linguística**. As marcas (\"cê\", \"nóiz\", \"tendeu\") não são próprias da poesia, e sim de um grupo de falantes.",
         "B": "\"Ringue\" e \"pódio\" são metáforas esportivas para \"não desistir\" e \"vencer\". O vocabulário não é o de uma área esportiva.",
         "C": "As formas usadas não seguem a norma-padrão escrita (\"cê\", \"nóiz\"); por isso não é a linguagem atribuída a falantes escolarizados em situação formal.",
         "E": "É o contrário: o tom é de **proximidade** (\"Aí\", \"tendeu?\", \"por nóiz\", \"te vejo\")."},
        "Para identificar uma variedade linguística, liste as **marcas**: palavras de grupo (gírias), formas reduzidas e grafias que imitam a fala. Depois pergunte **quem** fala assim.",
        [rec("mem17", "correta", "Memorize Vestibular"), rec("variacao", "dica"), rec("amarelo", "enunciado")],
        [cl(POR, ALP, CTX, "Variedade urbana jovem em postagem de Emicida"),
         cl(POR, "Estudo dos gêneros digitais", "os recursos linguísticos e os gêneros digitais", "Postagem em rede social com marcas de oralidade")],
        "**Objetivo:** relacionar marcas linguísticas a um grupo de falantes.\n\n**O que facilita:** as marcas são muitas e evidentes.\n\n**O que dificulta:** a forma em versos atrai para A; as metáforas \"ringue\" e \"pódio\" atraem para B.\n\n**Dados do INEP:** habilidade H26 (relacionar as variedades linguísticas a situações específicas de uso social); facílima (cerca de 486 pontos). Segundo dados divulgados pela Memorize, cerca de 73% acertaram.",
        "Projete a postagem e peça que os alunos sublinhem as marcas de oralidade. Depois, reescrevam a mensagem em linguagem formal (como um discurso de formatura) e discutam o que se ganha e o que se perde em cada versão.",
        "Emicida lançou em 2020 o documentário *AmarElo – É Tudo pra Ontem*, que liga sua obra à história da cultura negra no Brasil. A postagem da questão é de maio de 2020, durante uma transmissão ao vivo feita na pandemia (#EmicidaLiveEmCasa).",
        recp("variacao", "amarelo", "mem17"),
        (MEM.format(n=17), INEP)),
    "18": mc(
        "Trecho de João do Rio, cronista do Rio de Janeiro do início do século XX. O narrador descreve o salão de um hotel elegante: senhoras com **boás de plumas**, uma escritora americana que mastigava \"gravemente\", engenheiros americanos bebendo **champanhe Mumm** com **\"gargalhadas brutais e decerto inconvenientes\"**, as filhas de um rico argentino \"perlando risadinhas de flerte\" e o \"solitário e divino\" Alberto Guerra, **\"seguro dos seus bíceps, dos seus brilhantes e quiçá dos seus versos\"**. Ele chama o ambiente de **\"bizarra sociedade\"**.\n\nA pergunta: que perspectiva o narrador revela?",
        "O narrador observa a elite com **ironia**: chama a sociedade de \"bizarra\", as gargalhadas de \"brutais\", e diminui o poeta com o \"quiçá dos seus versos\" (talvez nem os versos sejam bons). Ao mesmo tempo, o ambiente está cheio de **coisas e pessoas estrangeiras**: champanhe francês, americanos, argentinos, palavras de fora (*debinage*, *yatch-recorderman*). É uma **percepção irônica da importação de valores e modismos**. Resposta **A**.",
        {"B": "Não há euforia: o tom é de deboche, não de entusiasmo com a modernidade.",
         "C": "As mulheres aparecem de forma caricata (plumas, risadinhas de flerte); não há visão otimista sobre emancipação.",
         "D": "O narrador não faz propaganda do luxo; ele zomba dele (\"bizarra\", \"inconvenientes\", \"quiçá\").",
         "E": "As palavras estrangeiras fazem parte do retrato irônico, mas o narrador não discute a pureza da língua."},
        "Procure **adjetivos e advérbios avaliativos** (\"bizarra\", \"brutais\", \"quiçá\"): eles revelam a posição do narrador por trás da descrição.",
        [rec("mem18", "correta", "Memorize Vestibular"), rec("joao_rio", "enunciado")],
        [cl(POR, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Ironia de João do Rio sobre a elite da Belle Époque carioca"),
         cl(POR, LIT, "produção literária e processo social", "Importação de modismos estrangeiros no início do século XX")],
        "**Objetivo:** perceber a ironia de um narrador e relacioná-la ao contexto social da Belle Époque.\n\n**O que facilita:** os termos avaliativos são fortes.\n\n**O que dificulta:** o vocabulário é rebuscado (azáfama, chalravam, escol, entalhe) e há palavras estrangeiras; quem não percebe a ironia pode ler a descrição como elogio (D) ou euforia (B).\n\n**Dados do INEP:** habilidade H15 (relacionar o texto literário ao momento de sua produção); dificuldade mediana (cerca de 613 pontos). Segundo dados divulgados pela Memorize, cerca de 37% acertaram.",
        "Peça que os alunos marquem com uma cor tudo o que é estrangeiro no trecho e, com outra, todas as palavras que mostram julgamento do narrador. A sobreposição das duas cores mostra a resposta.",
        "No início do século XX, o Rio passou por reformas urbanas inspiradas em Paris. A crônica de João do Rio é um retrato do desejo da elite de parecer europeia, tema que ainda aparece em debates sobre consumo de marcas importadas.",
        recp("joao_rio", "mem18"),
        (MEM.format(n=18), INEP)),
    "19": mc(
        "Crônica de Luis Fernando Verissimo. Ele compara a **máquina de escrever** e o **computador**. A máquina \"a gente olha de cima, com superioridade\" e ela faz tudo o que você manda. O computador \"nos olha na cara\", **você é que faz tudo o que ele manda**, ele é \"mais inteligente que você\" e, quando você erra, **faz \"bip\" em público**, como quem diz: \"O burro errou!\".\n\nA pergunta: que perspectiva o cronista adota?",
        "Todo o texto é construído por **contraste**: máquina obediente × computador que manda; máquina que a gente domina × computador mais inteligente; máquina discreta × computador que denuncia o erro. O cronista **evidencia a diferença (disparidade) entre as duas tecnologias**, com humor. Resposta **A**.",
        {"B": "Ele diz que nunca vai aproveitar metade dos recursos do computador, mas não critica a quantidade de recursos; o problema é a sensação de inferioridade.",
         "C": "Ele sente saudade da relação com a máquina de escrever, mas não defende que se volte a usá-la.",
         "D": "É o contrário: o cronista diz que o computador \"é mais inteligente que você\".",
         "E": "Não há recusa do progresso; o texto é uma brincadeira sobre a relação entre o usuário e a nova máquina."},
        "Quando um texto compara duas coisas o tempo todo, a resposta costuma estar na **comparação** em si. Desconfie de alternativas que invertem quem é \"mais inteligente\".",
        [rec("mem19", "correta", "Memorize Vestibular"), rec("verissimo", "enunciado")],
        [cl(POR, "Estudo dos gêneros digitais", "a função social das novas tecnologias", "Crônica: máquina de escrever × computador"),
         cl(POR, LIT, GEN, "Crônica humorística de Verissimo com personificação do computador")],
        "**Objetivo:** reconhecer a perspectiva de um cronista sobre tecnologias de comunicação.\n\n**O que facilita:** as comparações são diretas e engraçadas.\n\n**O que dificulta:** o tom nostálgico pode levar a C ou E; quem lê rápido pode inverter a ideia da inteligência (D).\n\n**Dados do INEP:** habilidade H30 (relacionar as tecnologias de comunicação e informação ao desenvolvimento das sociedades); dificuldade mediana (cerca de 583 pontos). Segundo dados divulgados pela Memorize, cerca de 49% acertaram.",
        "Peça que os alunos escrevam uma crônica curta no mesmo estilo, comparando o celular com outra tecnologia (o caderno, o telefone fixo, o rádio), personificando os aparelhos como Verissimo faz.",
        "A crônica é de 1990, quando o computador chegava às redações. Hoje, a mesma sensação de \"a máquina sabe mais que eu\" aparece em discussões sobre assistentes de inteligência artificial.",
        recp("verissimo", "mem19"),
        (MEM.format(n=19), INEP)),
    "20": mc(
        "A obra *Bastidores* (1997), de Rosana Paulino, é feita com objetos do cotidiano: um **bastidor de bordado** (aro de madeira) com a fotografia do rosto de uma **mulher negra** impressa no tecido. A **boca** dela está **costurada com linha preta**.\n\nA pergunta: considerando que o artista trabalha com o que o toca profundamente, o que a boca costurada expressa?",
        "O bastidor e a linha lembram o **trabalho doméstico**, historicamente atribuído às mulheres. A boca costurada sugere **silenciamento**: a mulher que não pode falar, que sofre calada. Como a artista é uma mulher negra e trabalha com o que a toca, a obra expressa a **condição vivida por parte das mulheres afro-brasileiras trabalhadoras**, silenciadas e invisibilizadas. Resposta **D**.",
        {"A": "Não há elementos religiosos na obra; os materiais remetem ao trabalho doméstico.",
         "B": "A obra parte da experiência da artista, mas não está \"deslocada\" do contexto: ela fala de uma condição social compartilhada por muitas mulheres negras.",
         "C": "O bastidor não indica um passado em que as mulheres bordavam; ele é usado como símbolo do trabalho e do silêncio.",
         "E": "A obra trata de uma situação real, que se aplica a parcelas da população; não de algo apenas sugerido."},
        "Em arte contemporânea, pergunte: **por que esse material?** O bastidor (trabalho doméstico) + a linha na boca (silêncio) + o rosto de uma mulher negra = o tema da obra.",
        [rec("mem20", "correta", "Memorize Vestibular"), rec("afro_atlanticas", "analise"), rec("autorretrato_br", "B")],
        [cl(ART, ARTE, "Artes Visuais", "Bastidores, de Rosana Paulino: silenciamento de mulheres negras"),
         cl(ART, ARTE, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Raça, gênero e trabalho doméstico na arte contemporânea")],
        "**Objetivo:** interpretar uma obra contemporânea a partir dos materiais e do contexto social.\n\n**O que facilita:** a boca costurada é uma imagem forte de silenciamento.\n\n**O que dificulta:** B usa a ideia de \"condição particular da artista\" (o enunciado fala em trabalhar com \"as coisas que o tocam\") e pode atrair quem não pensa no alcance coletivo da obra.\n\n**Dados do INEP:** habilidade H14 (reconhecer o valor da diversidade artística e das inter-relações entre manifestações de vários grupos); dificuldade mediana (cerca de 606 pontos). Segundo dados divulgados pela Memorize, cerca de 60% acertaram.",
        "Mostre outras obras da série e peça que os alunos descrevam o que foi costurado em cada uma (boca, olhos, garganta) e o que cada escolha significa. Em seguida, discutam dados sobre trabalho doméstico no Brasil e quem o realiza.",
        "Rosana Paulino participou da exposição *Histórias Afro-Atlânticas*, que reuniu artistas que tratam da escravidão e de seus efeitos. O trabalho doméstico remunerado no Brasil ainda é exercido principalmente por mulheres negras, tema frequente em debates sobre desigualdade.",
        recp("afro_atlanticas", "autorretrato_br", "mem20"),
        (MEM.format(n=20), INEP)),
    "21": mc(
        "Duas obras com alimentos.\n\n**Texto I:** Vik Muniz, *Segundo Warhol: dupla Mona Lisa* (1999): fotografia de duas Mona Lisas lado a lado, uma feita com **geleia** e outra com **pasta de amendoim**.\n\n**Texto II:** Arcimboldo, *Vertumnus* (c. 1590): retrato do imperador Rodolfo II montado com frutas, legumes e flores.\n\nO enunciado diz que em Arcimboldo os alimentos fazem parte de um **jogo de representação**, e em Muniz são **matéria-prima**.\n\nA pergunta: o que isso sinaliza na obra de Muniz?",
        "Muniz recria a obra mais famosa do Renascimento (a Mona Lisa) **\"segundo Warhol\"**: duplicada, como nas serigrafias da Pop Art, e feita com o sanduíche mais popular dos EUA (pasta de amendoim e geleia). É uma **paródia** que junta a tradição (Leonardo) com a cultura de massa (Warhol, comida industrializada). Resposta **D**.",
        {"A": "A obra de Muniz não é minimalista, e Arcimboldo é ligado ao Maneirismo, não ao Barroco.",
         "B": "Muniz usa o cânone para dialogar com ele de forma bem-humorada, e não para discutir se Leonardo é importante.",
         "C": "Os alimentos são material da obra; a obra não trata de mudanças nos hábitos alimentares.",
         "E": "A obra não reafirma a estética renascentista; ela a desloca, com humor, para a linguagem da Pop Art."},
        "O título dá a pista: **\"Segundo Warhol\"**. Quando uma obra cita outra (Mona Lisa) por meio de um terceiro artista (Warhol), pense em **paródia** e **diálogo** entre épocas.",
        [rec("mem21", "correta", "Memorize Vestibular"), rec("monalisa", "analise"), rec("vertumnus", "enunciado"), rec("maneirismo", "A")],
        [cl(ART, ARTE, "Artes Visuais", "Paródia de Vik Muniz: Mona Lisa com geleia e pasta de amendoim"),
         cl(ART, ARTE, "Conteúdos estruturantes das linguagens artísticas", "Alimento como tema (Arcimboldo) e como matéria-prima (Muniz)")],
        "**Objetivo:** reconhecer a intenção parodística e o diálogo entre Pop Art e tradição.\n\n**O que facilita:** o título \"Segundo Warhol\" e a duplicação da imagem.\n\n**O que dificulta:** exige repertório (Warhol, Pop Art, Maneirismo); B e E também citam a tradição e confundem quem não identifica o tom de paródia.\n\n**Dados do INEP:** habilidade H12 (reconhecer diferentes funções da arte e do trabalho dos artistas); difícil (cerca de 626 pontos). Segundo dados divulgados pela Memorize, só cerca de 29% acertaram.",
        "Mostre a Mona Lisa original, uma serigrafia de Warhol com várias Mona Lisas e a obra de Muniz. Peça que os alunos criem uma releitura de uma obra famosa com materiais do dia a dia (grãos, papel, embalagens) e fotografem o resultado, como faz Muniz.",
        "Warhol fez serigrafias com várias Mona Lisas depois da passagem da pintura pelos Estados Unidos, em 1963. Vik Muniz ficou conhecido também pelo documentário *Lixo Extraordinário*, sobre obras feitas com catadores de um aterro no Rio de Janeiro.",
        recp("monalisa", "warhol", "maneirismo", "mem21"),
        (MEM.format(n=21), INEP)),
    "22": mc(
        "O texto apresenta Basquiat, artista estadunidense vindo de uma classe social que em geral **não tem acesso à arte**. Suas obras são cheias de **sinais, textos transcritos, símbolos populares, gírias de rua** e citações de obras famosas, em ritmo de **pintura gráfica**.\n\nA pergunta: a que obra brasileira essas características se aproximam?",
        "Basquiat começou na **rua** (grafite) e levou para a pintura sinais gráficos e a cultura popular urbana. Entre as opções, a que mais se aproxima é um **mural de rua**, acessível a qualquer pessoa que passa, feito com **pastilhas** (fragmentos que formam uma imagem gráfica) e com o tema da **imprensa** (texto, sinais, comunicação de massa): o painel *Imprensa*, de Di Cavalcanti, em São Paulo. Resposta **C**.",
        {"A": "Os azulejos barrocos são decorativos e ligados a igrejas e palácios coloniais; não usam escrita urbana nem gírias.",
         "B": "*A Batalha do Riachuelo* é pintura acadêmica de tema histórico, feita para exaltar um feito oficial; o oposto da linguagem de rua.",
         "D": "O *Abaporu* é óleo sobre tela, sem textos ou sinais gráficos; seu tema é a antropofagia modernista.",
         "E": "As telas de Volpi (como as bandeirinhas) simplificam formas em composições geométricas, sem a mistura de escrita, gírias e citações que marca Basquiat."},
        "Compare **onde a obra está** e **com que linguagem fala**. Basquiat = rua + sinais gráficos + cultura popular. Procure a opção que é **arte pública** com essas marcas.",
        [rec("ng22", "correta", "No Gabarito"), rec("figuracao_livre", "enunciado"), rec("grafite", "dica"), rec("mem22", "analise", "Memorize Vestibular")],
        [cl(ART, ARTE, "Artes Visuais", "Basquiat e a aproximação com o muralismo urbano de Di Cavalcanti"),
         cl(ART, ARTE, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Arte de rua e acesso da população à arte")],
        "**Objetivo:** relacionar características de uma produção estrangeira a obras brasileiras.\n\n**O que facilita:** apenas uma alternativa é arte de rua.\n\n**O que dificulta:** exige conhecer as obras citadas só pelo nome; D e E também são modernistas e podem confundir. A relação entre Basquiat e o mural é feita por características gerais (rua, gráfico, popular), o que torna a questão menos óbvia.\n\n**Dados do INEP:** habilidade H13 (analisar produções artísticas como meio de explicar diferentes culturas e preconceitos); dificuldade mediana (cerca de 608 pontos). Segundo dados divulgados pela Memorize e pelo No Gabarito, cerca de 48% acertaram.",
        "Faça um passeio (real ou virtual) pelos murais e grafites da cidade. Peça que os alunos fotografem obras com textos, símbolos e gírias e comparem com imagens de Basquiat. Discuta: quem tem acesso à arte de museu e quem tem acesso à arte de rua?",
        "O grafite brasileiro tem projeção internacional; artistas como Zezão contam que se inspiraram em Basquiat para romper regras da cultura hip hop. O debate entre \"grafite\" e \"pichação\" continua presente nas grandes cidades.",
        recp("figuracao_livre", "grafite", "mem22"),
        (NG22, MEM.format(n=22), INEP)),
    "23": mc(
        "Texto de revista sobre a bióloga **Joanne Chory**, que aos 60 anos e **com diagnóstico de Parkinson** decidiu desenvolver plantas que capturem mais gás carbônico e o guardem nas raízes. Se der certo, a pesquisa pode reduzir em 46% o excesso de CO₂ lançado por ano. Ela diz: **\"Provavelmente não estarei aqui para ver os resultados. Mas prefiro ser parte da solução a me sentar e reclamar\"**.\n\nA pergunta: que trecho faz referência **indireta** à condição física dela?",
        "A frase \"Provavelmente **não estarei aqui** para ver os resultados\" fala, sem dizer abertamente, da **possibilidade de morrer** antes de a pesquisa dar frutos, o que se liga à idade e à doença. É uma referência **indireta** ao Parkinson. Resposta **D**.",
        {"A": "Fala da decisão de se dedicar ao projeto, não da condição física.",
         "B": "Descreve o início da pesquisa com as plantas.",
         "C": "Fala do potencial do projeto para o clima.",
         "E": "É o desejo da jornalista de que as plantas deem certo; não se refere à saúde da bióloga."},
        "\"Referência indireta\" = algo que **não é dito com todas as letras**. Procure o trecho que só faz sentido se você souber da doença.",
        [rec("mem23", "correta", "Memorize Vestibular")],
        [cl(POR, "Estudo do texto", "modos de organização da composição textual", "Referência indireta à doença em texto jornalístico"),
         cl(POR, "Gramática da língua portuguesa (complemento)", "Semântica e sentido das palavras", "Implícito em \"não estarei aqui\"")],
        "**Objetivo:** identificar uma referência implícita num texto informativo.\n\n**O que facilita:** só uma alternativa fala do futuro da própria bióloga.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H18 (identificar elementos que concorrem para a progressão temática e a organização de textos); facílima (cerca de 478 pontos). Segundo dados divulgados pela Memorize, cerca de 68% acertaram.",
        "Trabalhe implícitos e eufemismos: dê frases como \"ele partiu\", \"não estarei aqui\", \"passou dessa para melhor\" e peça que os alunos expliquem o que está dito sem estar escrito. Depois, procurem exemplos em notícias.",
        "Pesquisas sobre captura de carbono por plantas e solos ganharam espaço nas discussões sobre clima, como as da COP30, realizada em Belém em 2025.",
        recp("mem23"),
        (MEM.format(n=23), INEP)),
    "24": mc(
        "Poema \"Proclamação do amor antigramática\", de Mário Lago. A amada diz \"Dá-me um beijo\" e o eu lírico nunca mais volta: **\"Quem fala 'dá-me' não ama, / Quem ama fala 'me dá'\"**. \"Dá-me\" é \"linguagem de doutor\", mas **\"me dá\" tem mais afeto**. Ele brinca que o professor de gramática, em casa, diz à mulher \"te gosto\". E pede que a amada \"mande às favas a gramática\".\n\nA pergunta: o que legitima o uso de \"me dá\" e \"te gosto\" no poema?",
        "O poema inteiro discute a **situação de uso**: uma conversa **amorosa e íntima**. Nesse contexto, a forma formal (\"dá-me\", \"amo-te\") soa fria, e a forma do português brasileiro falado (\"me dá\") \"tem mais afeto\". O que justifica essas formas é **o contexto de situação discutido ao longo do poema**. Resposta **A**.",
        {"B": "O gênero poema não exige formas fora da norma; o poema poderia usar \"dá-me\". O que pesa é a situação amorosa.",
         "C": "O interlocutor do eu lírico é a **amada**, não os leitores; e a justificativa vem do tipo de relação (amor), não do diálogo com quem lê.",
         "D": "Há ritmo e rima, mas não é a função poética que legitima \"me dá\"; o argumento do poema é sobre afeto e intimidade.",
         "E": "É o contrário: o poema questiona a variedade de prestígio (\"linguagem de doutor\") nesse contexto."},
        "Adequação linguística depende de **situação**: quem fala, com quem, para quê. Quando um texto defende um uso fora da norma, procure a **situação** que ele descreve.",
        [rec("mem24", "correta", "Memorize Vestibular"), rec("norma", "E"), rec("bagno", "dica")],
        [cl(POR, ALP, CTX, "Colocação pronominal: me dá × dá-me e adequação ao contexto"),
         cl(POR, "Gramática da língua portuguesa (complemento)", "Concordância, regência e colocação", "Próclise no português brasileiro falado")],
        "**Objetivo:** reconhecer que a adequação linguística depende do contexto de uso.\n\n**O que facilita:** o poema explica a própria tese (\"me dá tem mais afeto\").\n\n**O que dificulta:** B, C e D citam elementos reais de um poema (gênero, interlocução, função poética) e confundem quem não identifica o argumento central.\n\n**Dados do INEP:** habilidade H27 (reconhecer os usos da norma-padrão nas diferentes situações de comunicação); dificuldade mediana (cerca de 599 pontos). Segundo dados divulgados pela Memorize, cerca de 44% acertaram.",
        "Monte com a turma situações (bilhete para a mãe, requerimento à escola, mensagem para um amigo, discurso de formatura) e peça que escolham entre \"me dá\" e \"dá-me\", justificando. Os versos finais do poema (\"menas\", \"vou se indo\") ajudam a discutir o humor e os limites da brincadeira.",
        "O debate sobre preconceito linguístico, popularizado no Brasil por autores como Marcos Bagno, aparece com frequência no ENEM e nas redes sociais, quando alguém é ridicularizado pelo jeito de falar.",
        recp("norma", "bagno", "mem24"),
        (MEM.format(n=24), INEP)),
    "25": mc(
        "Trecho de *Minha vida de menina*, de Helena Morley, com a data **\"Terça-feira, 30 de maio de 1893\"**. A narradora conta, em primeira pessoa, a festa do Rosário em Diamantina: uma ex-escrava da avó, Júlia, foi sorteada **rainha**, gastou tudo o que juntava para comprar um rancho e ainda ficou devendo. A menina comenta: **\"Agora é que eu vi como fica caro para os pobres dos negros serem reis por um dia\"**.\n\nA pergunta: por que o tom é informal?",
        "As marcas apontam para um **diário**: a **data** no alto, o **\"eu\"** que narra o próprio dia, as **reflexões pessoais** (\"Coitada de Júlia!\", \"Eu acho graça\") e a escrita sem intenção de fazer literatura. Num diário, quem escreve fala consigo mesmo, por isso o tom é informal. Resposta **C**.",
        {"A": "O texto não é ficção regionalista que reproduz falas de personagens; é o registro pessoal da autora, sem diálogos.",
         "B": "Não há destinatário (nenhum \"querida...\", nenhuma despedida); a autora escreve para si.",
         "D": "A data mostra que o texto foi escrito **no mesmo dia** dos fatos, não muito tempo depois. Não há dificuldade de lembrar.",
         "E": "É um texto escrito; o tom informal vem do gênero diário, não de uma narrativa oral."},
        "Data no topo + primeira pessoa + desabafo sobre o próprio dia = **diário**. Compare com a carta (tem destinatário) e as memórias (escritas muito depois).",
        [rec("mem25", "correta", "Memorize Vestibular"), rec("vida_menina", "enunciado"), rec("morley", "D")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Diário: marcas que justificam a linguagem informal"),
         cl(POR, LIT, "produção literária e processo social", "Festa do Rosário em Diamantina logo após a abolição")],
        "**Objetivo:** reconhecer as marcas do gênero diário e relacioná-las ao registro informal.\n\n**O que facilita:** a data no início é uma pista forte.\n\n**O que dificulta:** D (memórias) atrai quem sabe que o livro foi publicado décadas depois; é preciso olhar para a forma do texto, não para a história da publicação.\n\n**Dados do INEP:** habilidade H26 (relacionar as variedades linguísticas a situações específicas de uso social); dificuldade mediana (cerca de 568 pontos). Segundo dados divulgados pela Memorize, cerca de 56% acertaram.",
        "Peça que os alunos escrevam uma entrada de diário sobre um evento da comunidade, no estilo de Helena Morley, e depois transformem o mesmo relato numa notícia. Compare as marcas de cada gênero. Em parceria com História, discuta as irmandades do Rosário e o que a festa revela sobre a vida dos negros logo após a abolição.",
        "O diário, escrito entre 1893 e 1895, é considerado uma fonte rara sobre o cotidiano após a abolição. Foi traduzido para o inglês por Elizabeth Bishop e adaptado para o cinema no filme *Vida de Menina*.",
        recp("vida_menina", "morley", "mem25"),
        (MEM.format(n=25), INEP)),
}

salvar(PROVA, F)
