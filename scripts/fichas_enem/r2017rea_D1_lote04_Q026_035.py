#!/usr/bin/env python3
"""ENEM 2017, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 26 a 35 (Linguagens).

Todas as questões deste lote têm resolução publicada do Descomplica (endereços vistos em busca, em
r2017rea_D1_comum.py). As que antes não tinham link mantêm a conferência por dois caminhos (regra 8)
registrada na análise do professor.
"""
from base import cl, mc, rec, recp, salvar
from r2017rea_D1_comum import (ARG, ART, ARTIC, ASP, COES, DIG, FUN, GENLIT, GRA, HIS, HISC, LEIT, LIT, MODOS, PA,
                               PC, EF, POR, PROVA, REG, REPLIT, TX, dc, inep)

IND = "dc17r_indice"
R8D = ("\n\n**Resolução publicada localizada** (Descomplica, nos recursos); conferência por dois caminhos (regra 8): ")
d26, v26 = dc("26", "anedota \"Pra onde vai essa estrada?\"")
d29, v29 = dc("29", "o chat como conversa escrita")
d30, v30 = dc("30", "frevo: verbete e notícia")
d32, v32 = dc("32", "Duchamp e os ready-mades")
d33, v33 = dc("33", "português de Portugal em José Luís Peixoto")
d35, v35 = dc("35", "Tapscott: internet e prensa de Gutenberg")
d27, v27 = dc("27", "escultura de Vera Múkhina e o realismo socialista")
d28, v28 = dc("28", "editorial \"veio do meu umbigo\"")
d31, v31 = dc("31", "Vermelho amargo, de Bartolomeu Campos de Queirós")
d34, v34 = dc("34", "\"Fazer 70 anos\", de Drummond")

F = {
    "26": mc(
        "Anedota de Perdizes (MG): \"— Sô Augusto, **pra onde vai essa estrada**? / — Eu moro aqui há 30 anos, **ela nunca foi pra parte nenhuma**, não. / — Sô Augusto, eu estou dizendo se a gente for andando aonde a gente vai? / — Vai sair até nas Oropas, se o mar der vau.\" (*Vau*: trecho raso de rio ou mar que se atravessa a pé.)\n\nA pergunta: que recurso faz desse texto uma anedota?",
        "A graça está no duplo sentido do verbo **ir**: o viajante pergunta aonde a estrada **leva** (sentido figurado); Seu Augusto responde no sentido literal, de **sair do lugar**: a estrada nunca \"foi\" a lugar nenhum, está sempre ali. É a **ambiguidade do verbo \"ir\"**. Resposta **C**.",
        {"A": "A negação aparece (\"nunca\", \"nenhuma\", \"não\"), mas reforça a resposta literal; não é ela que cria o riso.",
         "B": "\"Oropas\" (Europas) é marca do falar popular, mas a piada já aconteceu antes dela.",
         "D": "As perguntas do viajante são sinceras, não irônicas; a graça está na resposta.",
         "E": "Há palavras coloquiais (\"Sô\", \"pra\"), mas elas só ambientam a cena."},
        "Releia: \"pra onde vai essa estrada?\" e \"ela nunca foi pra parte nenhuma\". O verbo \"ir\" tem o mesmo sentido nas duas falas?",
        [rec(d26, "correta", "Descomplica")],
        [cl(POR, GRA, "Semântica e sentido das palavras", "Ambiguidade do verbo \"ir\" em anedota"),
         cl(POR, TX, MODOS, "Anedota: estrutura que provoca o riso")],
        "**Objetivo:** identificar o mecanismo linguístico do humor.\n\n**O que facilita:** a resposta inesperada de Seu Augusto.\n\n**O que dificulta:** o texto tem vários traços chamativos (negação, \"Oropas\", coloquialismo) que não são a fonte do humor.\n\n" + inep("H1", "fácil", 567),
        "Peça aos alunos que tragam piadas baseadas em ambiguidade e expliquem qual palavra tem dois sentidos.",
        "Memes e trocadilhos nas redes sociais exploram o mesmo recurso da ambiguidade das palavras.",
        recp(d26, IND),
        (v26,)),
    "27": mc(
        "Escultura de **Vera Múkhina**, *Operário e mulher kolkosiana* (aço inoxidável, 24,5 m, Moscou, 1937): um operário erguendo um **martelo** e uma camponesa de fazenda coletiva (*kolkhoz*) erguendo uma **foice**, juntos, em pose heroica, avançando com o corpo jovem e forte e as roupas ao vento.\n\nA pergunta: produzida na ditadura stalinista, o que a escultura representa?",
        "A obra é exemplo do **realismo socialista**, arte oficial da URSS sob Stálin: mostra trabalhadores fortes, jovens e confiantes, símbolos do martelo e da foice, como heróis da construção do socialismo. É a **exaltação idealizada da capacidade de trabalho do povo soviético**. Resposta **C**.",
        {"A": "Uma obra oficial de Stálin não mostraria a luta contra o próprio sistema vigente.",
         "B": "Apesar do nome \"realismo socialista\", a arte oficial **idealizava** o trabalhador; não mostrava a realidade dura da época (fome, expurgos).",
         "D": "O martelo e a foice são símbolos do regime soviético, que derrubou o czarismo; não há defesa da volta do czar.",
         "E": "A pose é triunfante; a obra propagandística não mostraria sofrimento nem opressão."},
        "Observe a pose: corpos atléticos, olhar para a frente, martelo e foice no alto. É um retrato do sofrimento ou uma imagem de propaganda?",
        [rec(d27, "correta", "Descomplica")],
        [cl(ART, PA, "Artes Visuais", "Realismo socialista: Operário e mulher kolkosiana"),
         cl(HIS, HISC, "Historiografia e fontes históricas", "Arte como propaganda no stalinismo")],
        "**Objetivo:** relacionar uma obra de arte ao contexto político de sua produção.\n\n**O que facilita:** a informação \"ditadura stalinista\" no enunciado.\n\n**O que dificulta:** B engana quem conhece o nome \"realismo socialista\" e o toma ao pé da letra.\n\n" + inep("H12", "mediana", 599) + R8D + "(1) pelo contexto: arte oficial de uma ditadura funciona como propaganda, o que elimina A, D e E e aponta exaltação; (2) pela forma: corpos idealizados, pose heroica e escala monumental (24,5 m) não são retrato fiel da realidade, o que elimina B. Os dois caminhos dão C.",
        "Compare a escultura com cartazes de propaganda do Estado Novo brasileiro e discuta como regimes autoritários usam a arte.",
        "A escultura foi restaurada e reinstalada em Moscou em 2009; ela segue como símbolo da estética oficial soviética.",
        recp(d27, IND),
        (v27,)),
    "28": mc(
        "Editorial da *Superinteressante* (2014), de Denis Burgierman: \"Este mês, a reportagem de capa **veio do meu umbigo**\": o autor, \"meio italiano, pizzaiolo dos bons\", começou a ter mal-estar e alergias; os exames não mostravam nada, \"mas eu sentia, pô\"; uma nutricionista descobriu **intolerância a glúten e a lactose**. \"Arrivederci, pizza. Tchau, cervejinha.\" Ele notou prateleiras cheias de produtos sem glúten; a imprensa faz escarcéu e muitos médicos dizem que é modismo, \"mas eu sei muito bem que não é só modismo — eu sinto na barriga\". Por isso a revista decidiu \"separar o joio do trigo\".\n\nA pergunta: considerando como o autor se dirige aos leitores, qual é uma característica da argumentação?",
        "O editorial convence o leitor da relevância da matéria contando **a experiência pessoal do autor** (o mal-estar, a descoberta da intolerância), que leva ao tema específico da reportagem: o debate sobre o glúten. É o **relato pessoal, que especifica o debate do assunto abordado**. Resposta **A**.",
        {"B": "O caso pessoal não desmonta fatos gerais; ao contrário, o autor percebe que o fenômeno é geral (\"em todo Ocidente industrializado\").",
         "C": "\"Pizzaiolo\", \"arrivederci\" e \"separar o joio do trigo\" são brincadeiras pontuais; não há intertextualidade como estratégia argumentativa.",
         "D": "O autor comenta as prateleiras cheias, mas não denuncia oportunismo da indústria; ele até se sente atendido (\"pareciam ser feitos para mim\").",
         "E": "Há marcas coloquiais (\"pô\", \"cervejinha\"), mas elas são o estilo do relato; o recurso argumentativo central é a experiência pessoal."},
        "O autor começa falando de quem? Por que contar a própria história ajuda a vender a reportagem de capa?",
        [rec(d28, "correta", "Descomplica")],
        [cl(POR, ARG, "papéis sociais e comunicativos dos interlocutores", "Relato pessoal como estratégia em editorial de revista"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Editorial de revista: apresentar a matéria de capa")],
        "**Objetivo:** reconhecer estratégia argumentativa num editorial.\n\n**O que facilita:** o texto é todo em primeira pessoa e começa com \"veio do meu umbigo\".\n\n**O que dificulta:** E descreve um traço real do texto (o tom coloquial), mas não a estratégia que convence.\n\n" + inep("H24", "facílima", 473) + R8D + "(1) pela estrutura: três dos quatro parágrafos narram a experiência do autor, que desemboca no tema da capa; (2) por eliminação: não há denúncia (D), desconstrução (B) nem intertexto (C), e o coloquial (E) é estilo, não argumento. Os dois caminhos dão A.",
        "Compare editoriais de revistas diferentes e classifique as estratégias usadas (relato pessoal, dados, pergunta ao leitor).",
        "Produtos sem glúten e sem lactose continuam em alta; nutricionistas alertam que a dieta sem glúten só é necessária para quem tem doença celíaca ou sensibilidade diagnosticada.",
        recp(d28, IND),
        (v28,)),
    "29": mc(
        "Texto acadêmico sobre os **chats** da internet: neles os leitores-escritores fazem uma conversação, mas não nos moldes tradicionais. A interação é **sincrônica, em tempo real, como numa conversa telefônica**, porém os interlocutores **precisam escrever**: \"apesar da sensação de estarem falando\", produzem um **\"texto falado por escrito\"**, uma **\"conversação com expressão gráfica\"**. A interação \"tela a tela\" exige habilidades técnicas, linguísticas, paralinguísticas e socioculturais.\n\nA pergunta: qual é uma característica desse tipo de interação?",
        "O texto define o chat como \"texto falado por escrito\": é uma **conversa que articula elementos das modalidades oral e escrita da língua**. Resposta **D**.",
        {"A": "O texto diz que **não** é uma conversação nos moldes tradicionais.",
         "B": "O texto fala de conhecimentos paralinguísticos, mas não diz que elementos iconográficos (emojis) são obrigatórios.",
         "C": "A comparação com a conversa telefônica é sobre o **tempo real**, não sobre elementos discursivos semelhantes; aliás, o texto marca a diferença (no chat é preciso escrever).",
         "E": "Agilidade na troca de temas e turnos não é mencionada."},
        "Procure as expressões entre aspas: \"texto falado por escrito\" e \"conversação com expressão gráfica\".",
        [rec(d29, "correta", "Descomplica")],
        [cl(POR, DIG, "os recursos linguísticos e os gêneros digitais", "Chat: fala e escrita ao mesmo tempo"),
         cl(POR, DIG, "a caracterização dos interlocutores na comunicação tecnológica", "Interação \"tela a tela\"")],
        "**Objetivo:** reconhecer características de um gênero digital.\n\n**O que facilita:** as duas expressões entre aspas resumem a ideia.\n\n**O que dificulta:** C usa a comparação com o telefone, que está no texto, mas com outro sentido.\n\n" + inep("H29", "mediana", 614),
        "Mostre prints de conversas de aplicativo e peça aos alunos que apontem marcas de oralidade (abreviações, interjeições, risadas escritas).",
        "Mensagens de voz e áudios transcritos automaticamente misturam ainda mais a fala e a escrita nos aplicativos de conversa.",
        recp(d29, IND),
        (v29,)),
    "30": mc(
        "**Texto I** (*Dicionário do folclore brasileiro*, Câmara Cascudo): \"**Frevo**: Dança de rua e de salão, é a grande alucinação do Carnaval pernambucano. Trata-se de uma marcha de ritmo frenético [...]. E foi dessa ideia de fervura (o povo pronuncia frevura, frever) que se criou o nome frevo.\" **Texto II** (notícia do *Diario de Pernambuco*): \"Frevo é Patrimônio Imaterial da Humanidade\": o anúncio foi feito em Paris, nesta quarta-feira, em cerimônia da Unesco.\n\nA pergunta: que funções sociais cumprem os gêneros dos textos I e II, respectivamente?",
        "O texto I é um **verbete** de dicionário: diz o que é o frevo e de onde vem o nome, ou seja, **define**. O texto II é uma **notícia**: relata um fato recente (o reconhecimento pela Unesco), ou seja, **informa**. Resposta **C**.",
        {"A": "O verbete não resume outro texto, e a notícia não avalia; ela relata.",
         "B": "O verbete não analisa; a notícia, de fato, reporta, mas o par começa errado.",
         "D": "O verbete não comenta, e a notícia não explana (explica em detalhe).",
         "E": "Nenhum dos dois discute ou procura conscientizar o leitor."},
        "Qual a função de um dicionário? E a de uma notícia de jornal?",
        [rec(d30, "correta", "Descomplica")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Verbete de dicionário e notícia sobre o frevo"),
         cl(EF, PC, "a dança", "Frevo, patrimônio imaterial da humanidade")],
        "**Objetivo:** distinguir a função social de dois gêneros.\n\n**O que facilita:** os gêneros (dicionário e jornal) estão nas referências.\n\n**O que dificulta:** quase nada; B acerta metade.\n\n" + inep("H3", "facílima", 457),
        "Peça aos alunos que escrevam um verbete e uma notícia sobre a mesma manifestação cultural da sua região.",
        "O frevo foi reconhecido pela Unesco em 2012; a cada Carnaval, o Recife e Olinda reúnem milhões de foliões ao som do frevo.",
        recp(d30, IND),
        (v30,)),
    "31": mc(
        "Trecho de *Vermelho amargo*, de **Bartolomeu Campos de Queirós**: o narrador lembra da **madrasta** cortando um tomate em fatias \"tão finas, capaz de envenenar a todos\", transparentes; ela afiava a faca na pia e cortava o tomate \"vermelho, sanguíneo\" **\"como se degolasse cada um de nós. Seis\"**. O pai, cheirando a álcool, reparava na fome dos filhos. Havia tomate todos os dias; ele frutificava \"sem demandar adubo além do **ciúme**\". \"As fatias delgadas **escreviam um ódio** e só aqueles que se sentem intrusos ao amor podem tragar.\"\n\nA pergunta: o que a insistência na imagem do tomate evidencia?",
        "O corte do tomate é descrito com imagens de violência (envenenar, degolar, sangue) e ligado a **ciúme** e **ódio**: as fatias finas são o modo de a madrasta mostrar que os enteados são \"intrusos\". A imagem evidencia a **convivência conflituosa entre o menino e a esposa do pai**. Resposta **E**.",
        {"A": "Há saudade (\"com a saudade evaporando pelos olhos\"), mas a imagem do tomate fala da madrasta, não da mãe.",
         "B": "O pai \"reparava na fome dos filhos\", mas o texto não fala em insegurança dele; a imagem insistente é a da madrasta cortando.",
         "C": "O ciúme da madrasta é dos enteados, não reação à indiferença do marido.",
         "D": "Não há carinho da madrasta; as fatias \"escreviam um ódio\"."},
        "Junte as palavras ligadas ao tomate: envenenar, degolasse, ciúme, ódio, intrusos. Que relação elas descrevem?",
        [rec(d31, "correta", "Descomplica")],
        [cl(POR, LIT, REPLIT, "Imagem simbólica do tomate em Vermelho amargo"),
         cl(POR, LIT, GENLIT, "Prosa poética e memória da infância")],
        "**Objetivo:** interpretar uma imagem simbólica na prosa poética.\n\n**O que facilita:** as metáforas de violência são fortes.\n\n**O que dificulta:** A e B usam detalhes reais do texto (saudade, fome) que não são o foco da imagem.\n\n" + inep("H16", "fácil", 536) + R8D + "(1) pelo campo semântico: veneno, degola, sangue, ciúme e ódio cercam o gesto da madrasta e dirigem-se aos \"seis\" enteados, o que aponta conflito entre ela e as crianças; (2) por eliminação: nenhuma passagem mostra raiva do marido (C), carinho recusado (D) ou insegurança do pai (B), e a mãe não aparece na cena (A). Os dois caminhos dão E.",
        "Peça aos alunos que escolham um objeto que marque uma lembrança de infância e escrevam um parágrafo em que ele revele um sentimento.",
        "*Vermelho amargo* (2011), lançado pouco antes da morte de Bartolomeu Campos de Queirós (em janeiro de 2012), foi premiado e é muito usado em leituras escolares.",
        recp(d31, IND),
        (v31,)),
    "32": mc(
        "**Texto I**: *Roda de bicicleta* (1913), de **Marcel Duchamp**: uma roda de bicicleta presa de cabeça para baixo sobre um banquinho de madeira. **Texto II**: questionado sobre como escolhia os **ready-mades**, Duchamp disse que era preciso chegar ao objeto \"com uma **indiferença** tal que você não tenha nenhuma emoção estética\"; a escolha \"é sempre baseada na **indiferença visual** e, ao mesmo tempo, numa **ausência total de bom ou mau gosto**\".\n\nA pergunta: que modo de fazer arte Duchamp inaugurou com os ready-mades?",
        "Ao escolher objetos comuns sem nenhum critério de beleza ou gosto e expô-los como arte, Duchamp pôs em xeque o que se considerava necessário para uma obra (habilidade manual, beleza, emoção estética). Ele passou a **criticar os princípios que determinam o que é uma obra de arte**. Resposta **D**.",
        {"A": "Duchamp não define uma \"tarefa\" para o artista de vanguarda; ele questiona o próprio conceito de arte.",
         "B": "Ele afirma escolher os objetos com **indiferença visual**: a forma não é o essencial.",
         "C": "O ready-made não revitaliza o belo clássico; ele recusa o critério do belo (\"ausência total de bom ou mau gosto\").",
         "E": "É a armadilha mais forte: o ready-made de fato usa objetos industriais, mas o texto mostra que o objetivo não é dar \"status\" a esses objetos, e sim questionar quem e o que define a arte."},
        "Duchamp diz que escolhe sem emoção estética e sem bom ou mau gosto. O que ele está questionando?",
        [rec(d32, "correta", "Descomplica")],
        [cl(ART, PA, "Artes Visuais", "Duchamp, ready-made e a crítica ao conceito de obra de arte"),
         cl(ART, PA, "Conteúdos estruturantes das linguagens artísticas", "Dadaísmo e arte conceitual")],
        "**Objetivo:** relacionar fala do artista e obra para compreender uma proposta de vanguarda.\n\n**O que facilita:** a fala sobre indiferença e ausência de gosto.\n\n**O que dificulta:** E descreve corretamente o procedimento (usar objetos prontos), mas não o sentido da proposta; é preciso ler a pergunta como \"o que ele inaugurou\", não \"o que ele fez\".\n\n" + inep("H13", "fácil", 564),
        "Leve objetos do cotidiano para a sala e organize uma \"exposição\": a turma discute se aquilo vira arte e por quê.",
        "Obras como a banana presa com fita adesiva de Maurizio Cattelan, vendida por milhões de dólares em 2024, retomam o debate aberto por Duchamp.",
        recp(d32, IND),
        (v32,)),
    "33": mc(
        "Trecho de *Livro*, do português **José Luís Peixoto**: o menino Ilídio, de seis anos, teve pena de haver tantos assuntos que não compreendia, mas uma mosca o distraiu. \"**Se calhar estava a falar de tratar da cabra: nunca esqueças de tratar da cabra.**\" Ele não gostava de ser interrompido quando contava histórias a um guarda-chuva; fazia birras; a mãe o chamava de \"velhaco\", os homens o chamavam de \"reguila\".\n\nA pergunta: que trecho confirma o uso característico do português de Portugal?",
        "Em \"Se calhar estava a falar de tratar da cabra: nunca esqueças...\" há três marcas do português europeu: **\"se calhar\"** (= talvez), **\"estava a falar\"** (estar + a + infinitivo, onde no Brasil se diz \"estava falando\") e o imperativo com **tu** (\"nunca esqueças\"). Resposta **D**.",
        {"A": "Frase possível no português do Brasil (\"esmoreceu\" é palavra comum aos dois países).",
         "B": "Nada nesta frase é típico de Portugal.",
         "C": "A ênclise (\"dava-lhe\") é mais comum em Portugal, mas também aparece na escrita formal brasileira; \"se lhe apetecesse\" é formal, não exclusivo. As marcas de D são mais claras.",
         "E": "Frase plenamente brasileira."},
        "Procure expressões que um brasileiro diria de outro jeito: como se diz \"se calhar\" e \"estava a falar\" no Brasil?",
        [rec(d33, "correta", "Descomplica")],
        [cl(POR, ASP, REG, "Português europeu: \"se calhar\" e \"estar a + infinitivo\""),
         cl(POR, GRA, "Sintaxe e pontuação", "Variação entre o português do Brasil e o de Portugal")],
        "**Objetivo:** reconhecer marcas de variação geográfica entre Brasil e Portugal.\n\n**O que facilita:** \"se calhar\" é muito estranho ao leitor brasileiro.\n\n**O que dificulta:** C tem ênclise e \"apetecesse\", que soam lusitanos, mas não são exclusivos de Portugal.\n\n" + inep("H25", "fácil", 527),
        "Monte com a turma uma tabela \"Brasil × Portugal\" com palavras e construções diferentes (ônibus/autocarro, estou falando/estou a falar).",
        "O Acordo Ortográfico unificou a grafia, mas não o vocabulário nem a sintaxe; séries e vídeos portugueses circulam cada vez mais no Brasil.",
        recp(d33, IND),
        (v33,)),
    "34": mc(
        "Poema \"Fazer 70 anos\", de **Carlos Drummond de Andrade**: \"**Fazer 70 anos** não é simples. / A vida exige, **para o conseguirmos**, / perdas e perdas no íntimo do ser [...] / Ó José Carlos, irmão-em-Escorpião! / **Nós o conseguimos**... / E sorrimos / de uma vitória comprada por que preço?\"\n\nA pergunta: que segmento o pronome oblíquo \"o\" retoma em \"para o conseguirmos\" e \"Nós o conseguimos\"?",
        "O que se consegue? **Fazer 70 anos**. \"Para **o** conseguirmos\" = para conseguirmos **fazer 70 anos**; \"Nós **o** conseguimos\" = nós conseguimos fazer 70 anos. Resposta **D**.",
        {"A": "José Carlos é o interlocutor (vocativo); ninguém \"consegue\" José Carlos.",
         "B": "As \"perdas\" são o preço exigido, não o que se conseguiu; além disso, \"perdas\" é plural e pediria \"as\".",
         "C": "\"A vida exige\" é a oração em que o pronome aparece, não o que ele retoma.",
         "E": "\"Irmão-em-Escorpião\" é aposto de José Carlos (os dois são do signo de Escorpião)."},
        "Substitua o \"o\" pelas opções e veja qual faz sentido: \"Nós conseguimos ___\".",
        [rec(d34, "correta", "Descomplica")],
        [cl(POR, ASP, COES, "Pronome oblíquo \"o\" retomando uma oração"),
         cl(POR, LIT, REPLIT, "Drummond e a reflexão sobre a velhice")],
        "**Objetivo:** identificar o referente de um pronome (coesão referencial).\n\n**O que facilita:** a substituição direta funciona.\n\n**O que dificulta:** o pronome retoma uma oração inteira, não um substantivo; B atrai quem procura o substantivo mais próximo.\n\n" + inep("H18", "facílima", 487) + R8D + "(1) pela substituição: \"para conseguirmos fazer 70 anos\" e \"nós conseguimos fazer 70 anos\" fazem sentido, as outras trocas não; (2) pela concordância: \"o\" é masculino singular e pode retomar uma oração inteira, ao contrário de \"perdas\" (feminino plural), e José Carlos é vocativo, não objeto. Os dois caminhos dão D.",
        "Peça aos alunos que reescrevam o poema trocando os pronomes pelos termos retomados e observem a repetição que surge.",
        "O envelhecimento da população brasileira, mostrado pelo Censo 2022, torna atual a reflexão de Drummond sobre chegar aos 70 anos.",
        recp(d34, IND),
        (v34,)),
    "35": mc(
        "Entrevista de **Don Tapscott** à *Veja*: internet, iPad, Facebook e Google são tecnologias que **revolucionam a história**, como a **prensa móvel de Gutenberg**. Antes, o conhecimento estava concentrado em oligopólios; \"a invenção de Gutenberg **começou a democratizar o conhecimento**\" e levou a revoluções, à Reforma, às universidades, ao capitalismo. \"Com a prensa móvel, ganhamos acesso à palavra escrita. **Com a internet, cada um de nós pode ser seu próprio editor.**\"\n\nA pergunta: segundo o texto, o que as duas invenções provocaram de maneira semelhante?",
        "Nas duas, o conhecimento deixa de ficar concentrado e passa a circular: com a prensa, pelos livros impressos; com a internet, pelas publicações de qualquer pessoa. Ambas provocaram a **democratização do conhecimento pela divulgação de ideias por meio de publicações**. Resposta **E**.",
        {"A": "As revoluções são consequência da prensa, segundo o texto; não se diz que a internet as provocou.",
         "B": "\"Conhecimento produzido em papel\" vale só para a prensa; a internet dá acesso ao que está \"no cérebro de outras pessoas\".",
         "C": "As universidades aparecem como consequência da prensa, não da internet.",
         "D": "O texto não fala de comércio do conhecimento."},
        "Qual verbo o entrevistado usa para dizer o que a prensa fez com o conhecimento? (\"democratizar\").",
        [rec(d35, "correta", "Descomplica")],
        [cl(POR, DIG, "a função social das novas tecnologias", "Internet e prensa de Gutenberg: democratização do conhecimento"),
         cl(POR, TX, LEIT, "Entrevista com analogia histórica")],
        "**Objetivo:** identificar o ponto comum de uma comparação histórica.\n\n**O que facilita:** a palavra \"democratizar\" e a frase sobre ser o próprio editor.\n\n**O que dificulta:** A e C trazem consequências reais da prensa citadas no texto, mas que não valem para as duas invenções.\n\n" + inep("H30", "fácil", 525),
        "Proponha um debate: a internet democratizou o conhecimento ou também espalhou desinformação? Use exemplos atuais.",
        "A inteligência artificial generativa reabriu a discussão sobre quem produz e quem controla o conhecimento que circula na rede.",
        recp(d35, IND),
        (v35,)),
}

salvar(PROVA, F)
