#!/usr/bin/env python3
"""ENEM 2014, 3ª aplicação, 2º dia (caderno 6): fichas das questões 126 a 135 (fim de Linguagens)."""
from base import cl, mc, salvar
from r2014ter_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/"
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 21/12/2026). Chaves em texto.
# Letra vista nos resumos: 127 B, 128 A, 130 D, 131 D, 134 B, 135 D (todas = gabarito oficial).
# 126: duas buscas não acharam resolução desta aplicação (o Descomplica tem outra questão 126, da 2ª aplicação).
# 131: o ?p=41927 apareceu com título de propaganda; usamos o endereço com o nome da questão.
registrar("127", AS + "questao-127-caderno-cinza-enem-2014-terceira-aplicacao-2-dia/")
registrar("128", AS + "?p=41924")
registrar("130", AS + "?p=41926")
registrar("131", AS + "questao-131-caderno-cinza-enem-2014-terceira-aplicacao-2-dia/",
          AG + "literatura/pre-modernismo/05-enem-2014-3-aplicacao-a-sua-concepcao-de-governo-do-marechal-floriano-peixoto-nao-era-o-despotismo-nem.php")
registrar("134", AS + "?p=41930")
registrar("135", AS + "questao-135-caderno-cinza-enem-2014-terceira-aplicacao-2-dia/")
# Letra não vista nos resumos das páginas da Assaad.
for k, p in [("129", "41925"), ("132", "41928"), ("133", "41929")]:
    registrar(k, AS + "?p=" + p, sem_letra=True)

EF, ARTES = "Educação Física", "Artes"
TXT = "Estudo do texto"
ESFERAS = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
COR = "Estudo das práticas corporais"
ART = "Produção e recepção de textos artísticos"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
COES = ("uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos "
        "textos ou à construção da micro estrutura do texto")
GRA = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"

F = {
    "126": mc(
        "Texto da Superinteressante, \"É possível ter cãibras no coração?\": \"É impossível ter cãibras no coração, **apesar de** ser comum pacientes se queixarem de dores semelhantes a uma contratura no órgão.\" O texto explica que o músculo do coração é diferente do músculo das pernas e braços: contrai e relaxa sozinho, e não há registro de que fique contraído sem relaxar, que é como a cãibra se apresenta.\n\nA pergunta: o que o conectivo \"apesar de\" expressa no contexto?",
        "\"Apesar de\" introduz um fato que **parece contrariar** a afirmação principal, mas não a anula: os pacientes sentem dores parecidas com cãibra, e mesmo assim é impossível ter cãibra no coração. Essa relação se chama **concessão**. Resposta **B**.",
        {"A": "Os motivos (a musculatura diferente) vêm nas frases seguintes, não depois de \"apesar de\".",
         "C": "\"Apesar de\" não introduz causa; e o texto não fala da razão de uma doença no coração.",
         "D": "O conectivo não conclui nada; ele acrescenta um fato que parece contrário.",
         "E": "O trecho não apresenta efeitos das cãibras."},
        "Troque \"apesar de\" por \"embora\": a frase continua com o mesmo sentido? Que relação há entre as duas partes?",
        recs("126"),
        [cl(POR, ALP, COES, "Conectivo concessivo \"apesar de\""),
         cl(POR, GRA, "Semântica e sentido das palavras", "Relações de sentido entre orações")],
        prof("126",
             "identificar o valor concessivo de \"apesar de\".",
             "o conectivo é muito comum e pode ser trocado por \"embora\".",
             "A atrai porque o texto realmente explica os motivos, só que em outra frase."),
        "Peça que a turma reescreva a frase com \"embora\", \"mesmo que\" e \"ainda que\" e confira se o sentido se mantém.",
        "Dor no peito pode ter várias causas, inclusive infarto; a orientação médica é procurar atendimento logo, sem tentar adivinhar a causa.",
        recsp("126"),
        fontes("126")),
    "127": mc(
        "Infográfico da revista Veja sobre o conflito na **Síria**: mapa com as principais cidades e o número de mortos (Homs 3060, Hama 1131, Idlib 1101, Deraa 772, Damasco 977, Latakia 373, Dayr az Zawr 301, Alepo 231, Tartus 173), setas de entrada de armas e combatentes e de saída de refugiados, e símbolos das **relações de Bashar Assad com os governos vizinhos**: afinidade (Líbano, Iraque e Irã), perda de apoio (Turquia e Jordânia) e rixa antiga (Israel).\n\nA pergunta: os símbolos do quadro, dispostos sobre o mapa, levam a que compreensão?",
        "Contando os símbolos: **três** vizinhos têm afinidade com o governo sírio (Líbano, Iraque, Irã) e **três** estão contra ele (Turquia e Jordânia, que retiraram o apoio, e Israel, com rixa antiga). Esse **equilíbrio** entre apoiadores e opositores mostra um conflito ainda **indefinido**. Resposta **B**.",
        {"A": "O mapa mostra o Iraque com afinidade; nada indica preocupação desnecessária da comunidade internacional.",
         "C": "As setas de refugiados mostram justamente pessoas saindo do país.",
         "D": "O maior número de mortos está em Homs (3060), longe do rio Eufrates; Dayr az Zawr, à margem do Eufrates, tem 301.",
         "E": "Israel aparece com \"rixa antiga\", e não com mudança de posição."},
        "Quantos países têm o símbolo de afinidade? E quantos têm perda de apoio ou rixa antiga?",
        recs("127"),
        [cl(POR, FUN, "Linguagem verbal e não verbal", "Infográfico: mapa, números e legenda"),
         cl(POR, TXT, ESFERAS, "Infográfico jornalístico sobre o conflito na Síria")],
        prof("127",
             "ler um infográfico relacionando legenda, símbolos e números.",
             "basta contar os símbolos da legenda sobre os países vizinhos.",
             "D exige localizar o rio Eufrates no mapa e comparar números; E exige ler a legenda de Israel."),
        "Peça que a turma monte um infográfico simples (mapa, legenda e números) sobre um tema da cidade.",
        "A guerra civil na Síria, iniciada em 2011, gerou milhões de refugiados; o governo de Bashar al-Assad caiu em dezembro de 2024.",
        recsp("127"),
        fontes("127")),
    "128": mc(
        "Texto de Veronica Stigger: José tinha um verso de um poeta morto tatuado na barriga. A família do poeta viu José na praia, com o verso à vista, e, \"horrorizada com o acinte\", **processou-o**: era um \"oferecimento da obra ao conhecimento público\". A família **ganhou a causa e a tatuagem**, que hoje está **emoldurada** na sala de estar.\n\nA pergunta: qual é o objetivo do texto?",
        "A história é absurda de propósito: a família consegue a própria pele tatuada de José, como se o verso fosse uma propriedade que pode ser retirada do corpo de alguém. O exagero leva o leitor a pensar até onde vão os **direitos autorais**, isto é, quais são seus **limites**. Resposta **A**.",
        {"B": "O texto mostra uma forma incomum de circulação do verso, mas o centro da história é a disputa judicial pela obra.",
         "C": "No texto, a família vence; não há explicação de que a poesia pertence à coletividade.",
         "D": "O local da tatuagem faz parte do humor, mas o texto não trata do caráter sagrado da poesia.",
         "E": "O texto não fala de políticas de divulgação de obras literárias."},
        "Por que a família processou José? O que é absurdo no final da história?",
        recs("128"),
        [cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Narrativa curta absurda e crítica"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Limites dos direitos autorais")],
        prof("128",
             "reconhecer a crítica aos limites dos direitos autorais por meio do absurdo.",
             "o processo judicial e o \"oferecimento da obra ao conhecimento público\" apontam o tema.",
             "B e D tratam de aspectos reais do texto (circulação, local da tatuagem), mas secundários."),
        "Peça que a turma pesquise quando uma obra cai em domínio público no Brasil e discuta se a família do texto teria razão.",
        "Pela Lei de Direitos Autorais (Lei 9.610/1998), os direitos sobre a obra duram 70 anos depois da morte do autor; depois disso ela entra em domínio público.",
        recsp("128"),
        fontes("128")),
    "129": mc(
        "Texto de Eduardo Galeano, \"Futebol ao sol e à sombra\": \"A história do futebol é uma **triste viagem do prazer ao dever**.\" O esporte virou **indústria** e foi \"desterrando a beleza que nasce da alegria de jogar só pelo prazer de jogar\". O jogo virou **espetáculo**, \"com poucos protagonistas e muitos espectadores\", e um dos negócios mais lucrativos do mundo. A tecnocracia impôs um futebol de velocidade e força, \"que **renuncia à alegria, atrofia a fantasia e proíbe a ousadia**\".\n\nA pergunta: como se caracterizam as transformações do futebol identificadas no texto?",
        "Galeano lamenta que o futebol profissional tenha perdido o que vinha da **brincadeira**: a alegria, a fantasia, a ousadia, o jogar \"sem relógio e sem juiz\". Ou seja, há uma tendência de **desaparecimento dos sentidos sociais e estéticos** próprios dos jogos e brincadeiras populares. Resposta **D**.",
        {"A": "O texto fala em mais pressão por resultado e rentabilidade, não em redução da competitividade.",
         "B": "O texto fala em espetáculo com \"poucos protagonistas e muitos espectadores\", e não em mais praticantes.",
         "C": "O texto não menciona regionalismos na forma de jogar.",
         "E": "Para Galeano, o espetáculo atrofia a fantasia; a beleza do jogo diminui, não aumenta."},
        "Segundo Galeano, o que o futebol perdeu ao virar indústria e espetáculo?",
        recs("129"),
        [cl(EF, COR, "o esporte", "Futebol: do jogo ao espetáculo e à mercadoria"),
         cl(EF, COR, "os jogos", "O lúdico e a brincadeira no futebol")],
        prof("129",
             "reconhecer a crítica à perda dos sentidos lúdicos e estéticos no futebol profissional.",
             "as expressões \"renuncia à alegria\" e \"atrofia a fantasia\" são diretas.",
             "B e E começam com ideias do texto (mercadorização, espetacularização) e terminam com conclusões que o texto contradiz."),
        "Peça que a turma compare uma partida de futebol de rua ou de várzea com uma partida profissional transmitida pela TV: quem decide as regras, o horário e o ritmo?",
        "A Lei da Sociedade Anônima do Futebol (Lei 14.193/2021) permitiu que clubes brasileiros se tornassem empresas, o que reacendeu o debate sobre o futebol como negócio.",
        recsp("129"),
        fontes("129")),
    "130": mc(
        "Trecho do conto \"A máquina extraviada\", de José J. Veiga: numa cidade do interior, uma **máquina** (cuja origem e função o texto não explica) virou o centro das festas cívicas: os feriados, antes comemorados no coreto ou no campo de futebol, agora acontecem \"ao pé da máquina\"; em época de eleição, todos os candidatos querem fazer comício à sombra dela. Só o vigário ainda não lhe rendeu homenagem.\n\nA pergunta: a situação de singularidade vivida pelas personagens se constrói a partir do quê?",
        "O estranho do conto é ver uma máquina sem explicação **mudar os costumes** da cidade: festas, comícios e conflitos passam a girar em torno dela. A singularidade vem do **impacto sociocultural** de uma **inovação** na vida da comunidade. Resposta **D**.",
        {"A": "Só o vigário é citado, e ele continua na cidade; o texto não fala de afastamento da religião.",
         "B": "Não há medo da máquina: ela é celebrada e protegida.",
         "C": "Há disputas entre candidatos pelo espaço ao lado da máquina, mas não desrespeito político em geral.",
         "E": "O texto não trata de conflito entre classes sociais."},
        "O que mudou nas festas e nos comícios da cidade depois que a máquina chegou?",
        recs("130"),
        [cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Conto fantástico de José J. Veiga"),
         cl(POR, LIT, "produção literária e processo social", "Inovação e mudança de costumes")],
        prof("130",
             "identificar o impacto da inovação (a máquina) na vida social como fonte do inusitado.",
             "o texto mostra claramente as festas e os comícios mudando de lugar.",
             "A atrai por causa da menção ao vigário; C, pela menção aos comícios."),
        "Peça que a turma escreva um parágrafo imaginando um objeto novo que mude os costumes da cidade, à maneira de José J. Veiga.",
        "Novas tecnologias, como os celulares e a inteligência artificial, também mudam costumes e viram tema de debate político.",
        recsp("130"),
        fontes("130")),
    "131": mc(
        "Trecho de \"Triste fim de Policarpo Quaresma\", de Lima Barreto: a concepção de governo do marechal **Floriano Peixoto** \"não era o despotismo, nem a democracia, nem a aristocracia; era a de uma **tirania doméstica**. O bebê portou-se mal, castiga-se.\" Fazer oposição era \"portar-se mal\", e o castigo era prisão e morte. Sem dinheiro no tesouro, punham-se notas recolhidas em circulação, \"como se faz em casa quando chegam visitas e a sopa é pouca: põe-se mais água\".\n\nA pergunta: o que significa a expressão \"tirania doméstica\"?",
        "Floriano governa o país **como um pai autoritário governa a casa**: castiga quem \"se porta mal\" (os opositores) e resolve a falta de dinheiro como quem põe água na sopa. A política e a economia seguem um modelo **patriarcal**, o do chefe da família. Resposta **D**.",
        {"A": "O governo não é omisso: castiga com prisão e morte.",
         "B": "Quem é tratado como criança é a oposição; a visão do governo é a de um pai autoritário, não infantil.",
         "C": "\"Doméstica\" não se refere a empregar parentes; refere-se ao modo de governar como um chefe de família.",
         "E": "O texto não fala de imagem populista nem de busca de popularidade; fala de autoritarismo."},
        "Quem castiga o \"bebê\" que se portou mal? Quem põe mais água na sopa? Que papel Floriano assume?",
        recs("131"),
        [cl(POR, LIT, "produção literária e processo social", "Lima Barreto e a crítica à Primeira República"),
         cl(POR, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Pré-Modernismo")],
        prof("131",
             "interpretar a metáfora \"tirania doméstica\" como governo patriarcal e autoritário.",
             "as duas comparações (o castigo ao bebê e a sopa com água) vêm da vida familiar.",
             "B e E também usam a imagem da família; C lê \"doméstica\" ao pé da letra."),
        "Peça que a turma relacione o trecho ao contexto histórico do governo Floriano (Revolta da Armada, Revolução Federalista).",
        "Floriano Peixoto, presidente de 1891 a 1894, ficou conhecido como \"Marechal de Ferro\" pela forma dura com que reprimiu revoltas.",
        recsp("131"),
        fontes("131")),
    "132": mc(
        "Trecho de \"Memórias póstumas de Brás Cubas\", de Machado de Assis: \"E vejam agora com que destreza, com que arte faço eu a maior transição deste livro. Vejam: o meu delírio começou em presença de **Virgília**; Virgília foi o meu grão pecado de **juventude**; não há juventude sem **meninice**; meninice supõe **nascimento**; e eis aqui como chegamos nós, sem esforço, ao dia 20 de outubro de 1805, em que nasci. Viram?\"\n\nA pergunta: com que objetivo as repetições foram usadas?",
        "Cada frase retoma a última palavra da anterior (Virgília → juventude → meninice → nascimento), numa corrente que leva o leitor de um assunto a outro bem distante. O próprio narrador anuncia que vai fazer \"a maior **transição** deste livro\": as repetições marcam a passagem do **amor por Virgília** ao **nascimento** do narrador. Resposta **A**.",
        {"B": "A transição é rápida (\"sem esforço\"), não lenta; e o nascimento não é o tema principal do livro.",
         "C": "As repetições afastam o texto de Virgília em vez de reforçar o amor por ela.",
         "D": "Não há monotonia: o narrador se gaba da \"destreza\" e da \"arte\" da passagem.",
         "E": "A corrente vai para trás no tempo e serve à brincadeira do narrador, não à precisão dos fatos."},
        "Que palavra cada frase repete da frase anterior? Onde a corrente começa e onde termina?",
        recs("132"),
        [cl(POR, ALP, COES, "Repetição e progressão textual (encadeamento)"),
         cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Narrador de Brás Cubas e a conversa com o leitor")],
        prof("132",
             "reconhecer a repetição encadeada como recurso de transição entre dois momentos da narrativa.",
             "o narrador anuncia que vai fazer uma transição.",
             "C atrai quem associa a repetição de \"Virgília\" à ênfase no amor; E atrai porque há datas."),
        "Peça que a turma crie uma corrente de frases encadeadas (cada uma retomando a última palavra da anterior) que ligue dois assuntos distantes.",
        "Em 2020, uma nova tradução em inglês de \"Memórias póstumas de Brás Cubas\" esgotou em poucas horas nos Estados Unidos e levou Machado de Assis a novos leitores.",
        recsp("132"),
        fontes("132")),
    "133": mc(
        "Texto do Jornal de Brasília: numa floresta do Rio de Janeiro, ao som de uma batucada, tucanos, garças, canários e araras fazem uma coreografia \"tipo 'a cara do Brasil'\". A cena é da animação **Rio**, de Carlos Saldanha. \"Ao fundo, **Real in Rio**\" (na versão brasileira, \"Favo de Mel\"), música de Sérgio Mendes e Carlinhos Brown, letra de Siedah Garrett, e \"**esperança brasileira na cerimônia de entrega do Oscar 2012**\". O texto critica a letra por vender \"o eterno clichê de samba-suor-futebol\".\n\nA pergunta: para que a música \"Real in Rio\" foi composta?",
        "O texto apresenta \"Real in Rio\" como a música da animação Rio, concorrendo ao **Oscar** (que tem a categoria de canção original feita para um filme). Ela foi composta para ser o **tema central da trilha sonora** do filme de Carlos Saldanha. Resposta **C**.",
        {"A": "O texto não diz que a música reúne os gêneros e estilos da música carioca.",
         "B": "A letra é em inglês, mas o texto não diz que a intenção era provar que isso é possível.",
         "D": "O texto fala em batucada e carnaval, mas não diz que a música é um samba-enredo nem que quer promover esse gênero.",
         "E": "A música toca na cena das aves, mas foi feita para o filme como um todo, como tema da trilha."},
        "Por que o texto diz que a música era a \"esperança brasileira\" no Oscar? Para que tipo de obra ela foi feita?",
        recs("133"),
        [cl(ARTES, ART, "Música", "Canção-tema de filme de animação"),
         cl(ARTES, ART, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Clichês sobre o Brasil no cinema estrangeiro")],
        prof("133",
             "identificar a função da canção como tema da trilha sonora do filme.",
             "a menção ao Oscar indica que a canção foi feita para o filme.",
             "E é a armadilha: o texto descreve a música tocando na cena das aves; o aluno precisa ver que ela é o tema do filme inteiro, e não só da cena."),
        "Peça que a turma assista a um trecho de Rio e discuta quais clichês sobre o Brasil a música e as imagens reforçam.",
        "\"Real in Rio\" foi indicada ao Oscar de melhor canção original de 2012, mas não venceu.",
        recsp("133"),
        fontes("133")),
    "134": mc(
        "Editorial da Folha de S.Paulo, \"Tragédia anunciada\": burocracia, incompetência e conveniências políticas fazem o Estado ter **dificuldade de transformar recursos do Orçamento em investimentos**. Exemplo dessa \"**inépcia**\": a baixa execução de verbas para **prevenção de desastres naturais** (controle de cheias, contenção de encostas). Remediar sai mais caro do que prevenir. Nota positiva: o Cenad foi inaugurado e já emitiu alertas, mas \"de pouco valerão esses esforços se o **descaso** e a **omissão** continuarem\".\n\nA pergunta: que característica do editorial é exemplificada por esse texto?",
        "O editorial é a **opinião do próprio jornal**, publicada num **espaço fixo** (a página de editoriais), sobre **assuntos atuais**. O texto opina sobre um tema do momento (a prevenção de desastres) com palavras como \"inépcia\", \"descaso\" e \"omissão\". Resposta **B**.",
        {"A": "O editorial não é assinado: expressa a opinião do veículo, não de um jornalista.",
         "C": "O texto não apresenta estudos científicos.",
         "D": "O editorial argumenta e opina; não narra fatos.",
         "E": "O texto não é imparcial: critica o governo com palavras fortes."},
        "O texto dá opinião? Quem assina essa opinião: um jornalista ou o jornal?",
        recs("134"),
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Editorial"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Crítica à gestão da prevenção de desastres")],
        prof("134",
             "reconhecer as características do gênero editorial.",
             "o próprio enunciado define o editorial como ponto de vista do jornal.",
             "A atrai quem confunde editorial com artigo de opinião assinado ou coluna."),
        "Peça que a turma compare um editorial e um artigo de opinião do mesmo dia: quem assina, onde aparece e como argumenta.",
        "As enchentes no Rio Grande do Sul em 2024 reacenderam o debate sobre investimento em prevenção de desastres e sistemas de alerta.",
        recsp("134"),
        fontes("134")),
    "135": mc(
        "Notícia da Superinteressante: uma lei **recém-aprovada em Israel** obriga anúncios a informar se houve uso de software para **manipular imagens** de pessoas, para evitar a divulgação de modelos magras demais. \"O **parlamento francês** está discutindo uma **medida similar**, porém mais dura\": até embalagens e campanhas políticas teriam de avisar o uso de editor de imagens.\n\nA pergunta: com que finalidade foi usada a expressão \"medida similar\"?",
        "\"Medida similar\" retoma a lei israelense e a compara com a proposta francesa: as duas são parecidas. A expressão serve para **relacionar a lei discutida na França com a lei aprovada em Israel**, fazendo o texto avançar. Resposta **D**.",
        {"A": "A expressão compara, não critica; a diferença (\"mais dura\") vem depois e também não é uma crítica.",
         "B": "\"Medida similar\" não é expressão erudita nem foi usada para impressionar o leitor.",
         "C": "A lei francesa ainda está em discussão e não corrige a lei israelense; são leis de países diferentes.",
         "E": "A informação sobre embalagens e campanhas vem depois, introduzida por \"porém mais dura\", e não pela expressão \"medida similar\"."},
        "A medida francesa é \"similar\" a quê? O que a expressão retoma do começo do texto?",
        recs("135"),
        [cl(POR, ALP, COES, "Retomada por expressão nominal (\"medida similar\")"),
         cl(POR, TXT, ESFERAS, "Notícia sobre leis de edição de imagens")],
        prof("135",
             "reconhecer a função coesiva de uma expressão que retoma e compara informações.",
             "a lei israelense aparece logo antes da expressão.",
             "C e E misturam informações reais do texto com conclusões que ele não permite."),
        "Peça que a turma sublinhe, numa notícia, as expressões que retomam algo já dito (\"a medida\", \"essa lei\", \"o caso\") e indique o que cada uma retoma.",
        "Filtros de redes sociais e imagens geradas por inteligência artificial renovam o debate sobre avisos obrigatórios de edição de imagens.",
        recsp("135"),
        fontes("135")),
}

salvar(PROVA, F)
