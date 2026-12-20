#!/usr/bin/env python3
"""ENEM 2014, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 116 a 125 (Linguagens)."""
from base import cl, mc, salvar
from r2014reg_D2_comum import PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/"
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026).
# Assaad: ?p= cujo resumo na busca descreve o conteúdo da questão; em 118, 119 e 120, endereço com o número no título.
# 116: a busca mostrou a página do Descomplica sem a letra visível.
registrar(116, "o-museu-da-imprensa-exibe-duas-linotipos-trata-se-de-um-tipo-de-maquina/", AS + "?p=29724", sem_letra=True)
registrar(117, "cordel-resiste-tecnologia-grafica-o-cariri-mantem-uma-das-mais-ricas-tradicoes-da-cultura-popular/", AS + "?p=29723")
registrar(118, "em-bom-portugues-no-brasil-palavras-envelhecem-e-caem-como-folhas-secas/", AS + "questao-118-caderno-azul-do-enem-2014/")
registrar(119, "psicologia-de-um-vencido-eu-filho-carbono-e-amoniaco/", AS + "questao-119-caderno-azul-do-enem-2014/",
          AG + "literatura/pre-modernismo/04-enem-2014-a-poesia-de-augusto-dos-anjos-revela-aspectos-de-uma-literatura-de-transicao-designada-como-pre.php")
registrar(120, "o-negocio-grande-sorriso-canino-de-ouro-o-velho-abilio-propoe-donas/", AS + "questao-120-caderno-azul-do-enem-2014/")
registrar(121, "ultima-edicao-deste-periodico-apresenta-mais-uma-vez-tema-relacionado-ao-tratamento/", AS + "?p=30308",
          AG + "linguagens/elementos-textuais/20-enem-2014-a-ultima-edicao-deste-periodico-apresenta-mais-uma-vez-tema-relacionado-ao-tratamento-dado-ao-lixo-caseiro.php")
registrar(122, "o-objeto-escultorico-produzido-por-lygia-clark-representante-neoconcretismo/", AS + "?p=30583")
registrar(123, "por-onde-houve-colonizacao-portuguesa-musica-popular-se-desenvolveu/", AS + "?p=30582")
registrar(124, "vida-obscura-ninguem-sentiu-o-teu-espasmo-obscuro/", AS + "?p=30581",
          AG + "literatura/simbolismo-e-o-parnasianismo/03-enem-2014-com-uma-obra-densa-e-expressiva-no-simbolismo-brasileiro-cruz-e-souza-transpos-para-seu.php")
registrar(125, "historia-mais-ou-menos-negocio-seguinte-tres-reis-magrinhos-ouviram-um-pla-de-que/", AS + "?p=30580")

LP, ART = "Língua Portuguesa", "Artes"
TXT = "Estudo do texto"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
GRA = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"
DIG = "Estudo dos gêneros digitais"
ARTE = "Produção e recepção de textos artísticos"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
CTX = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, "
       "temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
CONC = ("associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros "
        "(épico/narrativo, lírico e dramático) e formas diversas")
ARTIC = ("articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado "
         "ao momento de sua produção")

F = {
    116: mc(
        "Texto do portal da Imprensa Nacional sobre as linotipos expostas no Museu da Imprensa. A linotipo, máquina que compõe linhas de tipos de chumbo, foi inventada em 1884 por Ottmar Mergenthaler. Ela venceu a lentidão da tipografia tradicional, em que o texto era montado à mão, letra por letra, e foi o principal meio de composição até 1950. A partir do fim do século XIX, passou a produzir impressos a baixo custo, levou informação às massas e democratizou a informação. Antes dela, jornais, revistas e livros didáticos eram escassos e caros.\n\nA pergunta: em termos sociais, a contribuição da linotipo teve impacto direto em quê?",
        "A pergunta pede o impacto **social**, não o técnico. O texto diz que a linotipo passou a produzir impressos **a baixo custo**, o que **levou informação às massas** e **democratizou a informação**: jornais, revistas e livros didáticos deixaram de ser escassos e caros. Isso é a **produção acessível de materiais informacionais**. Resposta **D**.",
        {"A": "É o contrário: a linotipo acelerou a produção; os livros didáticos eram caros antes dela.",
         "B": "A composição de tipos de chumbo é o funcionamento da máquina, um ganho técnico, não o impacto social.",
         "C": "A montagem mais rápida é verdadeira, mas é o ganho técnico; o impacto social foi o acesso à informação que essa rapidez e o baixo custo permitiram.",
         "E": "O texto não fala de impressão de imagens."},
        "Separe o que a máquina fazia (efeito técnico) do que isso mudou na vida das pessoas (efeito social). Qual das alternativas fala das pessoas?",
        recs(116),
        [cl(LP, DIG, "a função social das novas tecnologias", "Linotipo e democratização da informação impressa"),
         cl(LP, TXT, LEIT, "Texto informativo histórico de museu")],
        prof(116,
             "distinguir o impacto social da linotipo (acesso à informação) do seu ganho técnico (rapidez na composição).",
             "o texto usa expressões diretas: \"baixo custo\", \"levou informação às massas\", \"democratizou a informação\".",
             "C é verdadeira em relação ao texto e atrai muitos alunos; o que a elimina é a palavra \"sociais\" no enunciado.",
             "A H30 pede relacionar as tecnologias de comunicação e informação ao desenvolvimento das sociedades e ao conhecimento que elas geram; aqui o passo decisivo é ligar a linotipo ao barateamento dos impressos e, por isso, à democratização da informação."),
        "Monte com a turma uma linha do tempo das tecnologias de difusão de texto (prensa de Gutenberg, linotipo, computador, internet) e, para cada uma, anote quem passou a ter acesso à informação.",
        "O debate sobre acesso à informação continua com a inclusão digital: parte da população brasileira ainda tem conexão precária ou nenhuma.",
        recsp(116),
        fontes(116)),
    117: mc(
        "Reportagem \"Cordel resiste à tecnologia gráfica\". No Cariri (CE), a Lira Nordestina, de Juazeiro do Norte, e a Academia dos Cordelistas do Crato conservam máquinas antigas: a chapa de impressão é montada à mão, letra por letra, e impressa numa impressora manual; manter esse sistema \"faz parte da filosofia do trabalho\". A capa leva uma xilogravura, gravura talhada em madeira, técnica que teria sido ensinada aos índios por missionários portugueses.\n\nA pergunta: a união da impressão manual com a xilogravura nos folhetos de cordel serve para quê?",
        "O texto mostra que, **na contramão do progresso**, as oficinas mantêm de propósito a **impressão manual** e a **xilogravura**, porque isso \"faz parte da filosofia do trabalho\". Conservar essas técnicas é conservar o **jeito tradicional** de fazer cordel, aquilo que o identifica como **tradição popular**. Por isso, essa estratégia **auxilia na manutenção da essência identitária** do cordel. Resposta **E**.",
        {"A": "O clichê aparece só como informação histórica no fim; o texto não compara a importância dos dois.",
         "B": "O texto fala em resistir à modernização, não em renovar o cordel.",
         "C": "A catequese aparece na origem da xilogravura, não como uso dos folhetos de cordel.",
         "D": "O texto diz que a origem da xilogravura é ignorada, mas não defende buscá-la; o foco é a preservação."},
        "Por que as oficinas mantêm máquinas antigas se poderiam usar computadores? O que o texto diz sobre a \"filosofia do trabalho\"?",
        recs(117),
        [cl(LP, LIT, "produção literária e processo social", "Literatura de cordel e tradição popular nordestina"),
         cl(ART, ARTE, "Artes Visuais", "Xilogravura nas capas de cordel")],
        prof(117,
             "reconhecer a manutenção das técnicas tradicionais como forma de preservar a identidade do cordel.",
             "o título (\"Cordel resiste\") e a expressão \"filosofia do trabalho\" indicam a intenção de preservar.",
             "C e D usam informações reais do último parágrafo (catequese, origem ignorada) e atraem quem não separa o histórico da xilogravura do sentido atual da prática.",
             "A H29 pede identificar, pela análise de suas linguagens, as tecnologias da comunicação e informação; aqui o passo decisivo é reconhecer a impressão manual e a xilogravura como tecnologias mantidas de propósito, porque fazem parte da identidade do cordel."),
        "Proponha uma oficina de gravura com isopor ou linóleo (sem estiletes para os mais novos) para fazer capas de cordéis escritos pela turma.",
        "A literatura de cordel foi reconhecida como Patrimônio Cultural Imaterial do Brasil pelo Iphan em 2018, e cordelistas também publicam hoje em redes sociais.",
        recsp(117),
        fontes(117)),
    118: mc(
        "Crônica de Fernando Sabino (1984), \"Em bom português\". O autor diz que no Brasil as palavras envelhecem e caem como folhas secas: a linguagem corrente se renova e parte do vocabulário cai em desuso. Quem acha natural dizer \"assisti a uma fita de cinema com um artista que representa muito bem\" não saberá dizer \"vi um filme com um ator que trabalha bem\"; irá ao \"banho de mar\" em vez de ir à praia, pegará um \"defluxo\" em vez de um resfriado, comprará um \"automóvel\" em vez de um carro.\n\nA pergunta: a língua varia no tempo, no espaço e entre classes sociais. O que o texto evidencia?",
        "Os pares do texto (fita × filme, defluxo × resfriado, automóvel × carro) mostram palavras de **épocas diferentes**: quem usa as antigas é de uma **geração mais velha**. A variação é **no tempo** (histórica), e as **inovações no vocabulário** (léxico) aparecem quando se **comparam gerações**. Resposta **B**.",
        {"A": "O autor registra a mudança, não prescreve que se usem palavras novas no lugar das antigas.",
         "C": "Os pares não opõem regiões; opõem épocas.",
         "D": "O texto trata de vocabulário de épocas diferentes, não de pronúncia nem de classe social.",
         "E": "O texto não fala em todas as regiões; fala do Brasil de modo geral e da mudança no tempo."},
        "Quem diria \"fita de cinema\" e \"defluxo\" hoje: um jovem ou alguém mais velho? A variação mostrada é de lugar, de classe ou de época?",
        recs(118),
        [cl(LP, ALP, CTX, "Variação linguística histórica (diacrônica): renovação do léxico"),
         cl(LP, GRA, "Semântica e sentido das palavras", "Arcaísmos e palavras em uso: fita × filme, defluxo × resfriado")],
        prof(118,
             "reconhecer a variação linguística no tempo, percebida pela comparação entre gerações.",
             "o próprio texto diz que as palavras \"envelhecem\" e dá vários pares de palavras antigas e atuais.",
             "E atrai porque também fala em faixa etária; o aluno precisa notar o acréscimo \"frequente em todas as regiões\", que o texto não sustenta.",
             "A H25 pede identificar, em textos de diferentes gêneros, as marcas linguísticas que singularizam as variedades linguísticas sociais, regionais e de registro; aqui o passo decisivo é reconhecer nas palavras antigas (fita, defluxo, automóvel) a marca de uma variedade de outra geração."),
        "Peça que os alunos entrevistem avós ou vizinhos mais velhos e montem uma lista de palavras que caíram em desuso, com a palavra atual correspondente.",
        "Gírias da internet surgem e envelhecem em poucos anos, e dicionários incluem novas palavras a cada edição, o que mostra a mesma renovação do léxico em ritmo mais rápido.",
        recsp(118),
        fontes(118)),
    119: mc(
        "Soneto \"Psicologia de um vencido\", de Augusto dos Anjos. O eu lírico se diz \"filho do carbono e do amoníaco\", \"monstro de escuridão e rutilância\", \"profundíssimamente hipocondríaco\"; sente repugnância pelo ambiente e uma ânsia como a de um cardíaco. Nos tercetos, o verme, \"operário das ruínas\", espreita seus olhos para roê-los e há de deixar-lhe só os cabelos \"na frialdade inorgânica da terra\".\n\nA pergunta: que marcas da literatura de transição (Pré-Modernismo) aparecem no soneto?",
        "O poema **mantém a forma** das escolas anteriores: soneto, versos metrificados, rimas ricas (herança **parnasiana**) e imagens de escuridão e brilho (herança **simbolista**). Mas **inova na expressão**: usa um vocabulário científico e mórbido (carbono, amoníaco, verme, inorgânica), estranho à poesia da época. E o tema é o **desconcerto existencial**: o eu lírico se vê como matéria que apodrece. Essa mistura de forma antiga, expressão nova e angústia é a marca da transição. Resposta **D**.",
        {"A": "Soneto, metrificação e rimas são heranças das escolas anteriores, não antecipações do Modernismo, que valorizou o verso livre.",
         "B": "Há imagens próximas do Simbolismo, mas o poema não tenta resgatar essa escola; mistura elementos e inova.",
         "C": "O vocabulário científico existe, mas não serve para restituir a visão naturalista; ele é usado de forma nova, para expressar angústia.",
         "E": "O poema não é descritivo nem incorpora valores morais; é a expressão de um eu angustiado."},
        "Olhe primeiro a forma: o poema segue modelos antigos ou rompe com eles? Depois o vocabulário: é comum na poesia? E o tema: o eu lírico está em paz?",
        recs(119),
        [cl(LP, LIT, CONC, "Pré-Modernismo: forma parnasiana, imagens simbolistas e vocabulário científico em Augusto dos Anjos"),
         cl(LP, LIT, ARTIC, "Cientificismo e angústia existencial na virada do século XX")],
        prof(119,
             "reconhecer no soneto de Augusto dos Anjos as marcas da literatura de transição: forma herdada, expressão inovadora e angústia.",
             "o soneto é muito marcado: forma fixa, vocabulário científico evidente, tema mórbido.",
             "todas as alternativas citam elementos reais do poema; a diferença está no que cada uma conclui (A e E dizem \"antecipa o Modernismo\", C diz \"restitui o Naturalismo\"). O aluno precisa avaliar a conclusão, não só os exemplos.",
             "A H15 pede estabelecer relações entre o texto literário e o momento de sua produção, situando aspectos do contexto histórico, social e político; aqui o passo decisivo é situar o soneto na transição do início do século XX: forma das escolas anteriores, expressão nova e desconcerto existencial."),
        "Peça que a turma marque no soneto, com duas cores, os elementos herdados (forma, rimas, imagens) e os inovadores (palavras científicas, imagens de decomposição).",
        "Augusto dos Anjos continua entre os poetas mais lidos e citados do Brasil, e seus versos sobre a morte e o verme circulam com frequência em redes sociais.",
        recsp(119),
        fontes(119)),
    120: mc(
        "Crônica \"O negócio\", de Dalton Trevisan. O velho Abílio, de canino de ouro, pergunta às mulheres que compram pão e banana: \"Como é o negócio?\". De cada três, dá certo com uma. Dona Julietinha aceita: de madrugada, com o marido viajando, há um sinal combinado (duas batidas na porta da cozinha) e o encontro no quintal. Um vizinho espiona, aprende o sinal e tenta imitar; diante da recusa, ameaça: \"Então você quer o velho e não quer o moço? Olhe que eu conto!\"\n\nA pergunta: quanto ao tema e aos recursos expressivos, que caráter tem a crônica?",
        "O narrador conta casos de **traição** na vizinhança sem condenar ninguém, com **humor e malícia**: o \"negócio\" é um eufemismo, o velho conquistador tem sucesso, e o vizinho que tenta copiá-lo é rejeitado e recorre à chantagem. O sentido de \"negócio\" e o desfecho cômico criam **ironia**. Assim, a crônica tem caráter **irônico**, pois apresenta com malícia a convivência entre vizinhos. Resposta **C**.",
        {"A": "Não há reflexão filosófica nem sofrimento dos vizinhos; há uma situação cômica.",
         "B": "Não há nostalgia nem lirismo; o tom é malicioso.",
         "D": "O narrador não julga nem deprecia as relações; mostra-as com humor.",
         "E": "A crônica não ensina como se comportar; não há lição explícita."},
        "O narrador critica, ensina ou se diverte com o que conta? O que significa, de fato, \"o negócio\"?",
        recs(120),
        [cl(LP, LIT, CONC, "Crônica de Dalton Trevisan: humor, malícia e ironia"),
         cl(LP, TXT, "modos de organização da composição textual", "Crônica narrativa: diálogo e desfecho")],
        prof(120,
             "reconhecer o caráter irônico de uma crônica de Dalton Trevisan.",
             "a repetição de \"Como é o negócio?\" e o desfecho com a chantagem do vizinho são claramente cômicos.",
             "D atrai porque o tema (traição) pode parecer pedir condenação; o aluno precisa ver que o narrador não julga.",
             "A H1 pede identificar as diferentes linguagens e seus recursos expressivos como elementos de caracterização dos sistemas de comunicação; aqui o passo decisivo é reconhecer os recursos expressivos (o eufemismo \"negócio\", a repetição e o desfecho cômico) que caracterizam o tom irônico."),
        "Compare esta crônica com outra de tom lírico (de Rubem Braga, por exemplo) e peça que a turma liste as marcas que diferenciam o tom de cada uma.",
        "A crônica curta e irônica sobre a vida de bairro tem parentes atuais em perfis de humor nas redes que narram situações do cotidiano.",
        recsp(120),
        fontes(120)),
    121: mc(
        "Editorial de um jornal de Rio Claro (SP). O texto retoma uma reportagem do próprio jornal: lixo doméstico jogado na estrada vicinal que liga a cidade ao distrito de Ajapi. O editorialista diz que muitos moradores levam o lixo para outras regiões em vez de dar o destino correto, chama isso de falta de educação, defende a reciclagem e alerta para o mau exemplo dado aos mais jovens.\n\nA pergunta: o editorial faz uma leitura diferenciada de uma notícia do jornal. Que função social do gênero isso revela?",
        "A **notícia** relata o fato (lixo na estrada). O **editorial** vai além: **comenta e julga** o fato (\"É muita falta de educação\"), propõe uma saída (reciclagem) e aponta consequências (o mau exemplo aos jovens). A função do editorial é **interpretar criticamente fatos noticiados** e relevantes para a opinião pública, expressando a posição do jornal. Resposta **D**.",
        {"A": "Apresentar fatos é função da notícia; o editorial os comenta.",
         "B": "O próprio editorial diz que o tema aparece \"mais uma vez\"; não é raro no jornal.",
         "C": "Há tom de indignação, mas a função do gênero é interpretar e opinar, não apenas provocar indignação.",
         "E": "O editorial expressa a opinião do jornal, não o ponto de vista do autor da notícia."},
        "Compare: o que a notícia fez com o caso do lixo e o que o editorial fez com ele?",
        recs(121),
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Editorial: interpretação crítica de fatos noticiados"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "A opinião do jornal sobre o descarte de lixo")],
        prof(121,
             "reconhecer a função social do editorial em relação à notícia.",
             "o texto mistura relato e julgamento explícito (\"falta de educação\", \"Um perigo!\").",
             "C e E têm elementos parecidos com o texto; o aluno precisa saber que o editorial expressa a opinião do veículo, e não a do repórter.",
             "A H3 pede relacionar informações geradas nos sistemas de comunicação e informação, considerando a função social desses sistemas; aqui o passo decisivo é relacionar a notícia e o editorial do mesmo jornal e reconhecer a função social do editorial: interpretar criticamente o fato."),
        "Escolha uma notícia de jornal local e peça que a turma escreva um editorial sobre ela; depois compare o que muda entre os dois textos.",
        "O descarte irregular de lixo em estradas e terrenos baldios segue como problema em muitas cidades brasileiras, e a Política Nacional de Resíduos Sólidos prevê o fim dos lixões.",
        recsp(121),
        fontes(121)),
    122: mc(
        "Fotografia da obra \"Bicho de bolso\" (1966), de Lygia Clark, artista do Neoconcretismo. A peça é formada por placas de metal unidas por dobradiças e aparece nas mãos de uma pessoa, que a manipula e muda sua forma.\n\nA pergunta: a obra marca o início de uma vertente da arte contemporânea que amplia as funções da arte. Como se identifica essa vertente?",
        "Os \"Bichos\" de Lygia Clark **só se completam quando alguém os manipula**: as dobradiças permitem que cada pessoa crie formas diferentes. O público deixa de apenas olhar e passa a **participar** da obra. A própria artista preferia chamá-lo de \"participador\". Essa vertente se identifica pela **participação efetiva do espectador**, o que **aproxima arte e vida**. Resposta **A**.",
        {"B": "As placas de metal foram feitas para a obra; não são objetos do cotidiano reaproveitados.",
         "C": "A obra não destaca técnicas artesanais tradicionais nem valores culturais.",
         "D": "Não se trata de fotografia ou de outro meio ótico de captar imagens.",
         "E": "A obra não discute produção em série; o centro é a interação com o público."},
        "Observe a foto: onde está a obra? O que a pessoa está fazendo com ela?",
        recs(122),
        [cl(ART, ARTE, "Artes Visuais", "Neoconcretismo: os \"Bichos\" de Lygia Clark"),
         cl(ART, ARTE, "Conteúdos estruturantes das linguagens artísticas", "Arte participativa: o espectador como participador")],
        prof(122,
             "reconhecer, nos \"Bichos\" de Lygia Clark, o início da arte participativa.",
             "a fotografia mostra a obra nas mãos de alguém, sendo manipulada.",
             "B atrai quem associa arte contemporânea a objetos do cotidiano (como os ready-mades); o aluno precisa ver que a novidade aqui é a participação.",
             "A H12 pede reconhecer diferentes funções da arte, do trabalho da produção dos artistas em seus meios culturais; aqui o passo decisivo é reconhecer a nova função que Lygia Clark dá à arte: ser vivida e manipulada pelo público, aproximando arte e vida."),
        "Proponha que os alunos construam um \"bicho\" de papelão com placas unidas por fita adesiva, que possa ser dobrado de várias formas, e troquem entre si para manipular.",
        "Exposições imersivas e interativas, em que o público toca, entra e transforma a obra, se tornaram comuns em museus e centros culturais.",
        recsp(122),
        fontes(122)),
    123: mc(
        "Texto de Henrique Cazes sobre a música popular nos lugares de colonização portuguesa. Em Cabo Verde, em Jacarta (Indonésia), em Goa e no Brasil, a música popular se desenvolveu com o mesmo instrumental: cavaquinho e violão juntos. O caráter nostálgico e sentimental também é comum. O kronjong, de Jacarta, é como um lundu mais lento, tocado com flauta, cavaquinho e violão.\n\nA pergunta: no Brasil, que gêneros de música popular usam esses mesmos instrumentos?",
        "O **choro** tem como base o regional de **flauta (ou bandolim), cavaquinho e violão**, formação muito parecida com a do kronjong citado no texto. O **samba** também tem o **cavaquinho e o violão** (inclusive o de sete cordas) como base harmônica. Resposta **C**.",
        {"A": "O maracatu se apoia em percussão (alfaias, caixas, agbê), e a ciranda em bumbo, ganzá e outros instrumentos de percussão.",
         "B": "O carimbó usa tambores (curimbós), banjo e maracas; o baião se apoia na sanfona, na zabumba e no triângulo.",
         "D": "O siriri, de Mato Grosso, se apoia na viola de cocho e no ganzá; o nome \"chula\" designa tradições diferentes (no Sul e na Bahia), e o par não é o exemplo típico de cavaquinho com violão.",
         "E": "O xote se apoia na sanfona, na zabumba e no triângulo, e o frevo nos metais de orquestra."},
        "Pense num grupo de choro ou numa roda de samba: que instrumentos de corda aparecem?",
        recs(123),
        [cl(ART, ARTE, "Música", "Choro e samba: cavaquinho e violão"),
         cl(ART, ARTE, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Herança musical da colonização portuguesa")],
        prof(123,
             "relacionar o instrumental citado no texto a gêneros da música popular brasileira.",
             "choro e samba são gêneros muito conhecidos e fortemente associados ao cavaquinho.",
             "o texto não cita gêneros brasileiros; o aluno precisa trazer o conhecimento prévio sobre a formação instrumental de cada um.",
             "A H14 pede reconhecer o valor da diversidade artística e das inter-relações de elementos que se apresentam nas manifestações de vários grupos sociais e étnicos; aqui o passo decisivo é reconhecer a herança comum (cavaquinho e violão) que liga o choro e o samba a músicas de outras ex-colônias portuguesas."),
        "Ouça com a turma um choro (Pixinguinha, por exemplo) e um samba, peça que identifiquem os instrumentos e compare com um baião e um frevo.",
        "O samba de roda do Recôncavo Baiano é Patrimônio Cultural Imaterial da Humanidade pela Unesco, e o choro foi registrado como patrimônio cultural do Brasil pelo Iphan.",
        recsp(123),
        fontes(123)),
    124: mc(
        "Soneto \"Vida obscura\", de Cruz e Sousa. O eu lírico se dirige a um \"ser humilde entre os humildes seres\": ninguém sentiu seu \"espasmo obscuro\"; o mundo foi para ele \"negro e duro\"; atravessou \"no silêncio escuro\" a vida presa a \"trágicos deveres\" e chegou ao \"saber de altos saberes\", tornando-se mais simples e puro. Ninguém viu seu sentimento \"magoado, oculto\", mas o eu lírico, que o seguiu, sabe \"que cruz infernal\" lhe prendeu os braços.\n\nA pergunta: no soneto, como se traduz a sensibilidade em conflito com a realidade vivida?",
        "O poema fala de um sofrimento **que ninguém vê** (\"Ninguém sentiu\", \"Ninguém te viu\", \"silêncio escuro\", \"oculto\") de alguém para quem o mundo foi \"**negro** e duro\", preso por uma \"**cruz infernal**\". Cruz e Sousa, filho de pessoas escravizadas, enfrentou o racismo da sociedade do século XIX, e o poema traduz esse **sofrimento calado diante dos limites impostos pela discriminação**. Resposta **A**.",
        {"B": "\"Embriagado, tonto de prazeres\" é imagem do sofrimento intenso, não tendência ao vício.",
         "C": "\"Trágicos deveres\" fala de um destino pesado, não de uma rotina de tarefas degradantes.",
         "D": "Não há frustração amorosa no poema.",
         "E": "A \"cruz infernal\" é imagem de sofrimento, não sinal de vocação religiosa."},
        "Repare nas palavras que se repetem: \"ninguém\", \"silêncio\", \"oculto\", \"negro\". Que tipo de sofrimento é esse? O que você sabe da vida de Cruz e Sousa?",
        recs(124),
        [cl(LP, LIT, "produção literária e processo social", "Simbolismo: Cruz e Sousa e o sofrimento diante do racismo"),
         cl(LP, LIT, ARTIC, "Imagens de escuridão, silêncio e cruz em \"Vida obscura\"")],
        prof(124,
             "reconhecer no soneto de Cruz e Sousa o sofrimento silencioso diante da discriminação.",
             "o poema insiste no sofrimento que ninguém vê e usa imagens de escuridão e prisão.",
             "o soneto não fala de racismo de forma explícita; o aluno precisa unir as imagens (\"negro e duro\", \"cruz infernal\") à biografia do poeta. As alternativas B, C e E leem imagens isoladas ao pé da letra.",
             "A H17 pede reconhecer a presença de valores sociais e humanos atualizáveis e permanentes no patrimônio literário nacional; aqui o passo decisivo é reconhecer no soneto a dor de quem sofre discriminação em silêncio, tema que segue atual."),
        "Leia com a turma o poema em prosa \"Emparedado\", de Cruz e Sousa, e compare com \"Vida obscura\": como o poeta fala do racismo em cada texto?",
        "A obra de Cruz e Sousa vem sendo relida e celebrada como parte da literatura negra brasileira, e o debate sobre racismo estrutural está presente em escolas, universidades e na imprensa.",
        recsp(124),
        fontes(124)),
    125: mc(
        "Crônica \"A História, mais ou menos\", de Luis Fernando Verissimo. O narrador reconta a visita dos Reis Magos com gírias: \"Negócio seguinte. Três reis magrinhos ouviram um plá de que tinha nascido um Guri\"; os profetas \"já tinham dicado o troço\"; os magos \"deram o maior fora\" ao contar tudo a Herodes, que \"ficou grilado\" e perguntou: \"Onde é que esse guri vai se apresentar? Em que canal? Quem é o empresário? Tem baixo elétrico?\".\n\nA pergunta: de onde vem o efeito de humor na crônica?",
        "O assunto é **sagrado e solene**: o nascimento de Jesus e a visita dos Reis Magos, narrado na Bíblia. A linguagem é **gíria informal** (\"plá\", \"dicado\", \"grilado\", \"magrinhos\") e cheia de referências modernas (canal, empresário, baixo elétrico). O humor nasce do **contraste entre o tema abordado e a linguagem utilizada**. Resposta **E**.",
        {"A": "A linguagem não é rebuscada; é informal, cheia de gírias.",
         "B": "As perguntas de Herodes são engraçadas pelo vocabulário moderno, não por serem perguntas diretas.",
         "C": "Belém e Jerusalém são apenas citadas, sem descrição.",
         "D": "Os termos bíblicos (Belém, Herodes, Oriente) aparecem no lugar certo; o que está fora de contexto é a gíria."},
        "Pense na história original dos Reis Magos: que tipo de linguagem ela costuma ter? E a crônica, que linguagem usa?",
        recs(125),
        [cl(LP, ALP, CTX, "Registro informal e gírias como recurso de humor"),
         cl(LP, FUN, "Intertextualidade", "Paródia de narrativa bíblica")],
        prof(125,
             "identificar o contraste entre tema solene e linguagem informal como fonte de humor.",
             "as gírias são muito marcadas, e o tema bíblico é conhecido.",
             "D atrai porque o texto mistura o bíblico e o moderno; é preciso perceber que o deslocado é a gíria, não os termos bíblicos.",
             "A H23 pede inferir em um texto quais são os objetivos de seu produtor e quem é seu público-alvo, pela análise dos procedimentos argumentativos utilizados; aqui o passo decisivo é inferir que o objetivo de Verissimo é provocar riso e reconhecer o procedimento que o realiza: contar um episódio sagrado com gírias."),
        "Peça que a turma reconte um episódio histórico ou um conto de fadas conhecido em gíria atual e depois discuta por que o resultado fica engraçado.",
        "Paródias de histórias clássicas recontadas com gírias e memes atuais são um formato frequente em vídeos curtos nas redes sociais.",
        recsp(125),
        fontes(125)),
}

salvar(PROVA, {str(k): v for k, v in F.items()})  # o JSON guarda chaves em texto
