#!/usr/bin/env python3
"""ENEM 2025, reaplicação (2ª aplicação/PPL), 1º dia (caderno 1, azul): fichas das questões 31 a 40."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_reaplicacao_D1_CD1"
LP = "Língua Portuguesa"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
LIT = "Estudo do texto literário"
DIG = "Estudo dos gêneros digitais"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
HP = "https://hplusmed.com.br/resolve/enem/2025/segunda-aplicacao/questao-{n}/"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2025-ppl/dia-1-questao-{n}"

for n in range(31, 41):
    novo(f"hp{n}", f"Resolução comentada da questão {n} (2ª aplicação)", HP.format(n=n), "comentario")
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2025 PPL)", MEM.format(n=n), "comentario")
novo("galhardo", "Caco Galhardo", "https://pt.wikipedia.org/wiki/Caco_Galhardo", "wikipedia")
novo("atencao", "Economia da atenção", "https://pt.wikipedia.org/wiki/Economia_da_aten%C3%A7%C3%A3o", "wikipedia")
novo("trafico", "Tráfico de animais", "https://pt.wikipedia.org/wiki/Tr%C3%A1fico_de_animais", "wikipedia")
novo("psitacideos", "Psitacídeos (araras e papagaios, alvos do tráfico)", "https://pt.wikipedia.org/wiki/Psitac%C3%ADdeos", "wikipedia")
novo("resenha", "Resenha", "https://pt.wikipedia.org/wiki/Resenha", "wikipedia")
novo("genero_textual", "Gênero textual", "https://pt.wikipedia.org/wiki/G%C3%AAnero_textual", "wikipedia")
novo("incendios24", "Incêndios florestais no Brasil em 2024", "https://pt.wikipedia.org/wiki/Inc%C3%AAndios_florestais_no_Brasil_em_2024", "wikipedia")
novo("linguas_br", "Línguas do Brasil", "https://pt.wikipedia.org/wiki/L%C3%ADnguas_do_Brasil", "wikipedia")
novo("recife_coral", "Recife de coral (inclui o branqueamento)", "https://pt.wikipedia.org/wiki/Recife_de_coral", "wikipedia")
novo("porto_galinhas", "Porto de Galinhas", "https://pt.wikipedia.org/wiki/Praia_do_Porto_de_Galinhas", "wikipedia")
novo("hilst", "Hilda Hilst", "https://pt.wikipedia.org/wiki/Hilda_de_Almeida_Prado_Hilst", "wikipedia")
novo("ponciá", "Ponciá Vicêncio (romance de Conceição Evaristo)", "https://pt.wikipedia.org/wiki/Ponci%C3%A1_Vic%C3%AAncio", "wikipedia")
novo("caju", "Caju (álbum de Liniker, com a canção \"Tudo\")", "https://pt.wikipedia.org/wiki/Caju_(%C3%A1lbum)", "wikipedia")
novo("registro", "Registro (sociolinguística)", "https://pt.wikipedia.org/wiki/Registro_(sociolingu%C3%ADstica)", "wikipedia")
novo("coloquial", "Linguagem coloquial", "https://pt.wikipedia.org/wiki/Linguagem_coloquial", "wikipedia")


def ft(n):
    return (HP.format(n=n), MEM.format(n=n))


F = {
    "31": mc(
        "Tirinha de Caco Galhardo. No 1º quadro, um coelho com celular na mão diz: \"Esse lugar é bom pra se desligar da tecnologia e meditar\" (o lugar se chama \"Remoto\"). Um homem sobe no alto de um pico isolado, senta em posição de meditação e diz \"Ok\". No último quadro, ele pega o celular: **\"Baixando app de meditação\"**.\n\nA pergunta: que impacto social das tecnologias aparece no texto?",
        "O homem foi a um lugar isolado **justamente para se desligar** da tecnologia. Mesmo assim, para meditar, recorre ao celular e baixa um aplicativo. A graça está aí: ele não consegue fazer nem uma atividade simples sem um aparelho. A tirinha mostra a **dependência das tecnologias no cotidiano**. Resposta **E**.",
        {"A": "O homem não tem dificuldade de sobreviver no mundo tecnológico; ao contrário, depende dele.",
         "B": "A necessidade de se afastar é a **sugestão** do coelho no início. O que a tirinha mostra é que o homem não consegue fazer isso.",
         "C": "Não se trata de \"impossibilidade\" geral de juntar tecnologia e descanso; o humor está no comportamento do personagem.",
         "D": "A tirinha não avalia se a meditação por aplicativo funciona ou não."},
        "Em tirinhas, a fala do **último quadro** costuma contradizer a intenção do início. Pergunte: o que o personagem fez de diferente do que planejava?",
        [rec("galhardo", "enunciado"), rec("atencao", "correta"), rec("mem31", "analise", "Memorize Vestibular"), rec("hp31", "B", "Hplus Medicina")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Dependência tecnológica (app de meditação num lugar remoto)"),
         cl(LP, "Funções da linguagem e comunicação (complemento)", "Linguagem verbal e não verbal", "Humor por quebra de expectativa em tirinha")],
        "**Objetivo:** reconhecer, numa tirinha, a crítica à dependência tecnológica.\n\n**O que facilita:** a contradição entre o primeiro e o último quadro é clara.\n\n**O que dificulta:** quase nada; B atrai quem se fixa na fala do primeiro quadro.\n\n**Dados do INEP:** habilidade H28; facílima (cerca de 492 pontos).",
        "Proponha um desafio: passar uma hora do fim de semana sem celular e anotar o que sentiu vontade de fazer com ele. Em sala, compare as anotações com a tirinha.",
        "Aplicativos de meditação e bem-estar estão entre os mais baixados do mundo. Ao mesmo tempo, cresce o interesse por \"detox digital\", com retiros e hotéis que recolhem o celular dos hóspedes.",
        recp("galhardo", "atencao"),
        ft(31)),
    "32": mc(
        "Cartaz do governo do Amazonas, **\"Turismo sem penas\"**. No centro, uma gaiola vazia com um adereço de penas coloridas pendurado. O texto diz: \"Seu adereço pode custar a vida de um **animal**. O comércio e uso de **penas naturais em artesanatos é crime**\". E pede: \"Denuncie\" maus-tratos no site da ouvidoria federal.\n\nA pergunta: que problema a campanha quer combater?",
        "As penas usadas nos adereços vêm de **aves silvestres** (como araras), que podem ser capturadas, presas e mortas para isso. A gaiola vazia representa o animal que perdeu a vida. A campanha combate a **exploração animal** ligada ao artesanato vendido para turistas. Resposta **C**.",
        {"A": "O turismo é o **contexto** (turistas compram os adereços), mas o problema é o uso das aves, não um turismo ilegal.",
         "B": "A campanha **pede** denúncias; não combate denúncias falsas.",
         "D": "O cartaz não fala da criação de pássaros em casa.",
         "E": "O crime é usar **penas naturais**, não vender artesanato sem registro."},
        "Em campanhas, junte a **imagem central** (gaiola vazia) com a **palavra em destaque** (\"ANIMAL\"). Elas mostram o problema.",
        [rec("trafico", "correta"), rec("psitacideos", "enunciado"), rec("mem32", "analise", "Memorize Vestibular"), rec("hp32", "A", "Hplus Medicina")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Campanha governamental contra a exploração de aves (penas em artesanato)"),
         cl(LP, "Funções da linguagem e comunicação (complemento)", "Linguagem verbal e não verbal", "Gaiola vazia como símbolo")],
        "**Objetivo:** identificar o problema social combatido por uma campanha verbo-visual.\n\n**O que facilita:** a palavra \"ANIMAL\" em destaque e a frase sobre o crime.\n\n**O que dificulta:** quase nada; A atrai quem lê só o título (\"Turismo\").\n\n**Dados do INEP:** habilidade H2 (recorrer aos conhecimentos sobre as linguagens dos sistemas de comunicação e informação para resolver problemas sociais); facílima (cerca de 465 pontos).",
        "Peça que os alunos pesquisem que produtos vendidos em feiras turísticas podem envolver animais silvestres (penas, cascos, peles) e criem um cartaz de campanha com imagem e frase de impacto.",
        "O tráfico de animais silvestres é um dos maiores do mundo, e a maior parte dos animais capturados no Brasil é vendida dentro do próprio país. Araras e papagaios estão entre os mais visados.",
        recp("trafico", "psitacideos"),
        ft(32)),
    "33": mc(
        "Texto de um site sobre dois filmes recentes a respeito de Elvis Presley: *Elvis*, de Baz Luhrmann, e *Priscilla*, de Sofia Coppola. Logo no início, diz que **só um deles** estava à altura do \"rei\". Resume cada filme: o primeiro é um tributo grandioso ao ídolo; o segundo mostra Elvis como marido terno e, ao mesmo tempo, abusivo. Termina: os dois pintam Elvis por inteiro, mas só um será lembrado como definitivo.\n\nA pergunta: o texto é uma resenha porque cumpre qual propósito?",
        "Resenha é um texto que **descreve e avalia** uma obra. Aqui, o autor apresenta os dois filmes, compara a forma como cada um retrata Elvis (homenagem × lado sombrio) e emite um juízo (\"só um\" é adequado). O propósito central é **contrastar filmes sobre o mesmo assunto**. Resposta **E**.",
        {"A": "Quem homenageia o ídolo é o filme *Elvis*, segundo o texto. A resenha avalia; não homenageia.",
         "B": "O texto não é uma notícia de estreias; ele analisa e compara os filmes.",
         "C": "Os gêneros (cinebiografia, musical) são citados, mas o texto não explica esses gêneros.",
         "D": "O texto menciona que *Priscilla* muda o livro em que se baseia, mas não se dedica a listar diferenças entre filme e vida real."},
        "Resenha = **resumo + avaliação**. Procure frases em que o autor julga (\"só uma delas era adequada\").",
        [rec("resenha", "correta"), rec("genero_textual", "dica"), rec("mem33", "analise", "Memorize Vestibular"), rec("hp33", "B", "Hplus Medicina")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Resenha comparativa de dois filmes"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Juízo de valor sobre obras")],
        "**Objetivo:** reconhecer o propósito de uma resenha (descrever e avaliar), aqui na forma comparativa.\n\n**O que facilita:** o texto anuncia a comparação logo na primeira frase.\n\n**O que dificulta:** B e A descrevem partes do texto; o estudante precisa ver que a estrutura toda é de comparação.\n\n**Dados do INEP:** habilidade H3 (relacionar informações geradas nos sistemas de comunicação e informação, considerando a função social desses sistemas); dificuldade mediana (cerca de 607 pontos).",
        "Peça que os alunos escrevam uma resenha curta comparando duas versões de uma mesma história (filme e livro, duas séries, duas músicas regravadas). Exija: um resumo de cada e um julgamento justificado.",
        "Cinebiografias de músicos são um gênero em alta no cinema. Elas sempre levantam a mesma discussão: até onde um filme pode mudar fatos para contar uma boa história?",
        recp("resenha", "genero_textual"),
        ft(33)),
    "34": mc(
        "Carta de leitor enviada a um jornal de Porto Alegre em 2024. O leitor comenta que o **Dia da Amazônia** (5 de setembro) foi \"abafado pelo fogo\": mais de mil cidades em alerta pela baixa umidade, incêndios na Amazônia, no Pantanal e em São Paulo. Diz que tudo parece voltar ao normal até surgirem novos focos, e termina com duas perguntas: **\"O que será do país no próximo verão? E o que nós e as autoridades... poderemos fazer com urgência?\"**\n\nA pergunta: qual é a finalidade dessa carta?",
        "O leitor retoma os fatos da reportagem, critica a volta à \"normalidade\" e fecha com perguntas que **não têm resposta pronta**: são um convite a pensar no que fazer, e logo. A carta busca **refletir sobre a urgência** de enfrentar os problemas ambientais tratados na matéria. Resposta **D**.",
        {"A": "Os novos focos são citados de passagem. A carta comenta a reportagem; não traz informação nova.",
         "B": "Não há apelo direto para o leitor agir na preservação; há perguntas sobre o que fazer.",
         "C": "A carta não aponta culpados; fala em incêndios \"provocados pela baixa umidade e pelo ser humano\" de forma geral.",
         "E": "A carta é de um **leitor**, não do jornal. O posicionamento do jornal estaria num editorial."},
        "Na carta de leitor, o remetente **reage** a uma matéria. Perguntas no final, sem resposta, costumam indicar um convite à **reflexão**.",
        [rec("incendios24", "enunciado"), rec("mem34", "analise", "Memorize Vestibular"), rec("hp34", "B", "Hplus Medicina")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Carta de leitor: reflexão sobre a urgência ambiental"),
         cl(LP, ARG, "papéis sociais e comunicativos dos interlocutores", "Leitor que comenta reportagem")],
        "**Objetivo:** reconhecer a finalidade de uma carta de leitor.\n\n**O que facilita:** as perguntas finais com a palavra \"urgência\".\n\n**O que dificulta:** B parece próxima de D; a diferença é que a carta não ensina nem convoca o leitor a uma ação específica, mas levanta a questão.\n\n**Dados do INEP:** habilidade H3; fácil (cerca de 502 pontos).",
        "Escolha uma notícia ambiental recente e peça que cada aluno escreva uma carta de leitor de até dez linhas, com identificação (iniciais e cidade), como no exemplo. Compare as finalidades: informar, criticar, refletir, pedir providências.",
        "As queimadas de 2024 atingiram milhões de hectares no Brasil e levaram fumaça a cidades distantes dos focos. O Dia da Amazônia, 5 de setembro, é usado por organizações para chamar atenção para o desmatamento.",
        recp("incendios24"),
        ft(34)),
    "35": mc(
        "Texto de jornal sobre a **estreia** da série documental *Línguas da nossa língua*, em quatro episódios, numa plataforma de streaming. Ele informa a produtora, os temas (cerca de 270 línguas nativas e africanas faladas no Brasil, falares regionais como o \"mineirês\"), a trilha de Arnaldo Antunes, a participação de Maria Bethânia, Caetano Veloso e da pesquisadora Yeda Pessoa de Castro, e traz uma fala do diretor.\n\nA pergunta: que gênero o texto é, de acordo com sua função?",
        "O texto responde às perguntas típicas de uma **notícia**: o quê (estreia de uma série), onde (plataforma de streaming), quem (produtora, artistas, diretor) e sobre o quê (as línguas faladas no Brasil). O objetivo é **informar o lançamento**. A opinião aparece só na fala do diretor, entre aspas. Resposta **B**.",
        {"A": "Os artistas participam da série, mas o texto não é uma reportagem sobre eles.",
         "C": "Não há opinião do autor do texto; ele relata. A pergunta final é do diretor.",
         "D": "Ensaio acadêmico teria argumentação e referências teóricas, não informações de estreia.",
         "E": "O texto não explica conceitos da linguística; divulga um produto audiovisual."},
        "Para identificar uma notícia, procure o **fato novo** (estreia, lançamento) e as respostas a \"o quê, quem, onde, quando\".",
        [rec("linguas_br", "enunciado"), rec("mem35", "analise", "Memorize Vestibular"), rec("hp35", "C", "Hplus Medicina")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Notícia de lançamento de série documental"),
         cl(LP, "Funções da linguagem e comunicação (complemento)", "Funções da linguagem", "Predomínio da função referencial")],
        "**Objetivo:** reconhecer o gênero notícia pela função de informar.\n\n**O que facilita:** o texto começa anunciando a estreia.\n\n**O que dificulta:** o tema (diversidade linguística) parece acadêmico e pode levar a D ou E.\n\n**Dados do INEP:** habilidade H1; fácil (cerca de 552 pontos).",
        "Assista com a turma a um trecho de documentário sobre falares regionais e peça que os alunos escrevam uma notícia de lançamento (até 8 linhas) de um vídeo imaginário sobre o falar da sua cidade.",
        "A pergunta do diretor (\"Os brasileiros ainda falam português ou já temos uma língua brasileira?\") é um debate antigo entre linguistas e pode render uma boa discussão em sala.",
        recp("linguas_br"),
        ft(35)),
    "36": mc(
        "Notícia sobre os recifes de Porto de Galinhas (PE). Os corais são **seres vivos** e estão diminuindo (estimativas de 30% a 80% de redução). Numa **biofábrica**, pesquisadores usam **impressoras 3D** para fazer os **\"berços\"**: estruturas em que se colocam **fragmentos de corais** para que cresçam. Os berços vão para piscinas protegidas. A destruição ainda é mais rápida que a recuperação, mas a tecnologia ajuda.\n\nA pergunta: para que contribui a impressora 3D?",
        "A impressora fabrica o suporte em que **pedaços de coral crescem** antes de voltar ao ambiente. Com isso, ajuda a **recompor os recifes** que perderam cobertura. Resposta **B**.",
        {"A": "As piscinas naturais já existem; são formadas pelos próprios recifes.",
         "C": "Não se criam espécies novas; os fragmentos são de espécies que já existem.",
         "D": "Os voluntários são citados, mas a impressora não serve para atraí-los.",
         "E": "Os berçários ficam em lugares **protegidos** da correnteza; a impressora não serve para contê-la."},
        "Em textos de divulgação científica, siga a cadeia: **ferramenta → o que ela produz → para quê**.",
        [rec("recife_coral", "correta"), rec("porto_galinhas", "enunciado"), rec("mem36", "analise", "Memorize Vestibular"), rec("hp36", "C", "Hplus Medicina")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Impressão 3D na restauração de recifes de corais"),
         cl(LP, "Estudo dos aspectos linguísticos em diferentes textos", "organização da macroestrutura semântica e a articulação entre ideias e proposições (relações lógico- semânticas)", "Localização de informação em texto de divulgação")],
        "**Objetivo:** localizar a função de uma tecnologia num texto de divulgação científica.\n\n**O que facilita:** o terceiro parágrafo explica diretamente o uso.\n\n**O que dificulta:** A e E usam palavras do texto (piscinas, correntezas) em relações erradas.\n\n**Dados do INEP:** habilidade H30 (relacionar as tecnologias de comunicação e informação ao desenvolvimento das sociedades e ao conhecimento que elas produzem); fácil (cerca de 529 pontos).\n\n**Integração:** a questão conversa com Biologia (corais como animais coloniais e branqueamento).",
        "Junte com Biologia: explique o que é um coral (animal colonial em simbiose com algas) e por que o aquecimento da água causa branqueamento. Depois, discuta outras tecnologias usadas na restauração ambiental (drones para plantar sementes, por exemplo).",
        "O branqueamento de corais em massa tem sido registrado em vários oceanos com o aquecimento da água, inclusive no litoral brasileiro. Projetos como o de Porto de Galinhas tentam ganhar tempo enquanto as causas do problema não são resolvidas.",
        recp("recife_coral", "porto_galinhas"),
        ft(36)),
    "37": mc(
        "Trecho de poema de Hilda Hilst. O eu lírico chama os amigos para **\"brincar de ver beleza nas coisas\"**: beleza no desatino, no amor descuidado, **na pobreza**, **na morte** e, mais ainda, na vida. No fim, convida a cantar de mãos dadas a sua \"feliz invenção\": beleza \"em tudo que não se vê\".\n\nA pergunta: a que o eu lírico convida o leitor?",
        "O poema procura beleza em lugares onde normalmente **não a vemos**: desatino, pobreza, morte, o invisível. Ao fazer isso, mostra que o belo **não é fixo**: depende do olhar de quem vê. O convite é a **reconhecer a relatividade do belo**. Resposta **A**.",
        {"B": "O poema não fala de monotonia nem de superar desafios.",
         "C": "\"Brincar\" e \"de mãos dadas\" são o **modo** do convite, mas o conteúdo é ver beleza. Quem marca C toma a imagem ao pé da letra.",
         "D": "Não há oposição entre fantasia e realidade; a \"invenção\" é a nova forma de olhar.",
         "E": "A morte é só um dos lugares em que se procura beleza, e o poema diz que há mais beleza na vida. O belo não é apresentado como remédio contra a morte."},
        "Liste os lugares onde o eu lírico procura algo. Se são lugares **inesperados**, a ideia costuma ser ampliar ou relativizar um conceito.",
        [rec("hilst", "correta"), rec("mem37", "analise", "Memorize Vestibular"), rec("hp37", "C", "Hplus Medicina")],
        [cl(LP, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Relatividade do belo na poesia de Hilda Hilst"),
         cl(LP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Repetição (\"beleza\") e convite ao leitor")],
        "**Objetivo:** interpretar a reflexão sobre o belo proposta por um poema.\n\n**O que facilita:** a lista de lugares inesperados (pobreza, morte).\n\n**O que dificulta:** C e E se apoiam em versos reais (\"brincar\", \"de mãos dadas\", \"morte\"), mas de forma literal ou parcial.\n\n**Dados do INEP:** habilidade H17; dificuldade mediana (cerca de 607 pontos).",
        "Peça que cada aluno fotografe algo considerado \"feio\" ou banal (uma rachadura, uma poça, uma parede velha) e escreva uma legenda mostrando a beleza que vê ali. Ligue com Arte: estética e ponto de vista.",
        "Hilda Hilst (1930-2004) foi homenageada pela Festa Literária Internacional de Paraty (Flip) em 2018, o que aumentou o interesse por sua obra entre leitores jovens.",
        recp("hilst"),
        ft(37)),
    "38": mc(
        "Crônica de Ruy Castro, \"Escrever bem\". A tese: **ninguém escreve bem de primeira; alguns reescrevem bem**. Para reescrever, é preciso cortar excessos. Ele conta que certa vez revisou o livro de um **autor famoso**, cortou uma enorme quantidade de \"naturalmentes\" e \"principalmentes\", e **o livro melhorou muito**. Depois critica expressões como \"vale ressaltar que\".\n\nA pergunta: em que trecho está o argumento por **exemplificação**?",
        "Argumento por exemplificação usa um **caso concreto** para provar a tese. No trecho C, o autor conta uma experiência real: revisou um livro, cortou palavras desnecessárias e o resultado melhorou. Isso **prova na prática** que reescrever e cortar excessos funciona. Resposta **C**.",
        {"A": "É a apresentação da **tese** (\"ninguém escreve bem\"), não um exemplo.",
         "B": "É uma **explicação** de como reescrever, de forma geral.",
         "D": "É uma afirmação geral sobre o que a reescrita exige.",
         "E": "É uma **conclusão** de efeito, que contrapõe papel e leitores."},
        "Exemplo = **um caso específico** (\"certa vez\", \"por exemplo\", um nome, uma situação). Afirmações gerais não são exemplos.",
        [rec("mem38", "analise", "Memorize Vestibular"), rec("hp38", "B", "Hplus Medicina")],
        [cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Argumento por exemplificação (caso pessoal do autor)"),
         cl(LP, ARG, "organização e progressão textual", "Tese, explicação, exemplo e conclusão numa crônica argumentativa")],
        "**Objetivo:** identificar o tipo de argumento (exemplificação) num texto opinativo.\n\n**O que facilita:** \"Certa vez\" marca claramente um caso concreto.\n\n**O que dificulta:** todas as alternativas são trechos reais do texto; é preciso saber diferenciar tese, explicação e exemplo.\n\n**Dados do INEP:** habilidade H24; dificuldade mediana (cerca de 573 pontos).",
        "Use a crônica numa oficina de reescrita: cada aluno pega uma redação antiga, corta todas as expressões do tipo \"vale ressaltar\" e \"é importante destacar\" e compara o antes e o depois. Ótimo para preparar a redação do ENEM.",
        "Ruy Castro é colunista e biógrafo; seu livro de crônicas *O ouvidor do Brasil: 99 vezes Tom Jobim* recebeu o prêmio de livro do ano no Jabuti. A ideia de que escrever é reescrever é defendida por muitos escritores e professores de redação.",
        [],
        ft(38)),
    "39": mc(
        "Dois textos:\n- **Texto I**, de Conceição Evaristo, explica a **escrevivência**: a escrita de mulheres negras que parte da imagem da \"Mãe Preta\" escravizada, cuja voz era controlada pelos senhores; hoje, \"a letra, a escrita nos pertencem também\".\n- **Texto II**, canção de Luedji Luna: \"Atravessei o mar\", \"Eu sou um corpo, um ser\", \"tem cor, tem corte / e a história do meu lugar\", \"Eu sou a minha própria embarcação\".\n\nA pergunta: o que os dois textos têm em comum?",
        "Os dois falam de **quem se é**: o texto I, da identidade de mulheres negras que retomam a própria voz pela escrita; o texto II, de um corpo com cor, história e lugar, que atravessou o mar (lembrando a diáspora africana) e se afirma dono do próprio destino. O ponto comum são os **elementos identitários**. Resposta **B**.",
        {"A": "\"Um corpo só\" no texto II não expressa solidão, e sim afirmação de si; o texto I não fala de solidão.",
         "C": "A figura materna (\"Mãe Preta\") aparece só no texto I.",
         "D": "O texto I trata de uma experiência **coletiva** de mulheres negras, não individual.",
         "E": "A \"oração\" na mala é um detalhe do texto II; o texto I não trata de religiosidade."},
        "Em \"característica comum\", teste cada alternativa nos **dois** textos. Só fica a que vale para ambos.",
        [rec("ponciá", "dica"), rec("mem39", "analise", "Memorize Vestibular"), rec("hp39", "D", "Hplus Medicina")],
        [cl(LP, "Funções da linguagem e comunicação (complemento)", "Intertextualidade", "Identidade negra e diáspora em ensaio e letra de canção"),
         cl(LP, LIT, "produção literária e processo social", "Escrevivência (Conceição Evaristo) e afirmação identitária")],
        "**Objetivo:** identificar o tema comum entre um texto teórico e uma letra de canção.\n\n**O que facilita:** as marcas de identidade (cor, corpo, história, voz) são fortes nos dois.\n\n**O que dificulta:** C, D e E valem para um texto só, o que pede atenção à comparação.\n\n**Dados do INEP:** habilidade H22; fácil (cerca de 547 pontos).",
        "Toque a canção de Luedji Luna e leia o trecho de Evaristo. Peça que os alunos escrevam um pequeno texto de \"escrevivência\": uma experiência sua que também é de um grupo (família, bairro, comunidade).",
        "O conceito de escrevivência, criado por Conceição Evaristo, é hoje estudado em universidades e dá nome a disciplinas, coletâneas e prêmios. Luedji Luna lançou *Um corpo no mundo* como álbum de estreia e foi premiada depois no Grammy Latino.",
        recp("ponciá"),
        ft(39)),
    "40": mc(
        "Trecho da canção \"Tudo\", de Liniker. A letra fala de paixão e usa formas como **\"cê\"** (você), **\"tar\"** (estar), **\"dá barato\"** (dá prazer), **\"Deixa eu ficar\"**, \"rolar na grama\", \"pra\".\n\nA pergunta: essas formas mostram uma variedade motivada por quê?",
        "As formas reduzidas (\"cê\", \"tar\", \"pra\"), a gíria \"dá barato\" e a construção \"deixa eu\" são próprias da fala **espontânea e próxima**, de conversa entre pessoas íntimas. A letra é uma declaração amorosa, situação naturalmente **informal**. Resposta **E**.",
        {"A": "\"Cê\" e \"pra\" são usados em quase todo o Brasil; não indicam uma região específica.",
         "B": "É o contrário: várias formas fogem da norma-padrão (\"deixa eu\", \"tar\").",
         "C": "Nada indica que as formas sejam de uma geração específica; são comuns na fala informal de pessoas de várias idades.",
         "D": "A canção mostra **proximidade** entre o eu lírico e a pessoa amada, e não distância."},
        "Para classificar a variação, pergunte o que a explica: **lugar** (regional), **idade/grupo** (social) ou **situação** (formal/informal).",
        [rec("caju", "enunciado"), rec("registro", "correta"), rec("coloquial", "C"), rec("mem40", "analise", "Memorize Vestibular"), rec("hp40", "C", "Hplus Medicina")],
        [cl(LP, ASP, CTX, "Registro informal em letra de canção (\"cê\", \"tar\", \"deixa eu\")"),
         cl(LP, "Gramática da língua portuguesa (complemento)", "Concordância, regência e colocação", "\"Deixa eu ficar\": construção coloquial")],
        "**Objetivo:** identificar a variação linguística situacional (registro informal).\n\n**O que facilita:** as marcas de oralidade são muitas e claras.\n\n**O que dificulta:** C atrai quem associa gírias a jovens; é preciso perceber que \"cê\" e \"pra\" não são exclusivos de uma geração.\n\n**Dados do INEP:** habilidade H25 (identificar, em textos de diferentes gêneros, as marcas linguísticas que singularizam as variedades linguísticas sociais, regionais e de registro); dificuldade mediana (cerca de 594 pontos).",
        "Peça que os alunos reescrevam a primeira estrofe na norma-padrão (\"Você atravessando a rua fez meu coração parar...\") e comparem o efeito. Discuta por que a informalidade combina com canções de amor.",
        "O álbum *Caju*, de Liniker, lançado em 2024, ganhou o prêmio de Álbum do Ano no Prêmio Multishow e o Grammy Latino de melhor álbum de pop contemporâneo em língua portuguesa em 2025.",
        recp("caju", "registro", "coloquial"),
        ft(40)),
}

salvar(PROVA, F)
