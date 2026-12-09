#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 96 a 105 (Linguagens)."""
from base import cl, mc, salvar
from r2016reg_D2_comum import ART, POR, PROVA, fontes, inep, nota, recs, recsp, sem_fonte

FUN = "Funções da linguagem e comunicação (complemento)"
GRA = "Gramática da língua portuguesa (complemento)"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
DIG = "Estudo dos gêneros digitais"
TXT = "Estudo do texto"
LIT = "Estudo do texto literário"
COES = "uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos textos ou à construção da micro estrutura do texto"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"

F = {
    "96": mc(
        "Trecho de Marisa Lajolo: \"Ler não é decifrar, como num jogo de adivinhações, o sentido de um texto. É, a partir do texto, ser capaz de atribuir-lhe significado, relacioná-lo a outros textos, reconhecer o tipo de leitura que o autor pretendia e, dono da própria vontade, entregar-se a essa leitura ou rebelar-se contra ela.\"\n\nA pergunta: a autora usa a **metalinguagem**. Por que fato isso fica evidente?",
        "**Metalinguagem** é usar a linguagem para falar da própria linguagem (o código explicando o código). Lajolo escreve um texto **sobre o ato de ler**: é a leitura falando da leitura. Por isso a função metalinguística fica evidente porque o texto **discorre sobre o ato de leitura**. Resposta **D**.",
        {"A": "O texto menciona a relação com outros textos (intertextualidade), mas isso é um dos aspectos da leitura, não o que caracteriza a metalinguagem.",
         "B": "Propor outra leitura é uma das possibilidades do leitor citadas no texto; não explica a função metalinguística.",
         "C": "Apresentar o ponto de vista do autor pode ocorrer em qualquer texto opinativo; não é marca de metalinguagem.",
         "E": "A participação do leitor é tema do texto, mas o que torna o texto metalinguístico é falar da leitura (linguagem) usando a linguagem."},
        "Metalinguagem = linguagem falando de linguagem. Sobre o que o texto fala?",
        recs(96),
        [cl(POR, FUN, "Funções da linguagem", "Função metalinguística: texto que discute o ato de ler"),
         cl(POR, TXT, "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Concepção de leitura como produção de sentidos")],
        "**Objetivo:** reconhecer a função metalinguística.\n\n**O que facilita:** o próprio enunciado já diz qual é a função; falta achar a justificativa.\n\n**O que dificulta:** todas as alternativas descrevem algo verdadeiro sobre o texto; só D explica **por que** ele é metalinguístico."
        + nota(96) + inep(96),
        "Mostre exemplos de metalinguagem em outras linguagens: poema sobre poesia, filme sobre cinema, dicionário.",
        "A discussão sobre leitura crítica ganhou força com as notícias falsas nas redes sociais.",
        recsp(96),
        fontes(96)),
    "97": mc(
        "Texto do TechTudo sobre o **hoax** (boato ou farsa na internet): falsos sorteios de celular, frases que Clarice Lispector nunca disse. Em geral são **mensagens dramáticas ou alarmantes, com imagens chocantes**, que falam de crianças doentes ou avisam sobre falsos vírus. Quem cria quer se divertir, prejudicar empresas ou espalhar ideologia. Se o hoax for do tipo *phishing* (\"pescaria\"), pode roubar dados pessoais ou bancários. \"Por isso é tão importante ficar atento.\"\n\nA pergunta: que estratégia o texto sugere para evitar a ameaça?",
        "O texto descreve **como as mensagens são escritas**: tom dramático, alarmante, com imagens chocantes. Ao mostrar essas marcas e pedir que o leitor \"fique atento\", ele sugere **analisar a linguagem utilizada nas mensagens recebidas**. Resposta **B**.",
        {"A": "Brincadeira aparece como motivo de quem cria o hoax; o texto não manda recusar jogos pela internet.",
         "C": "Não se fala em classificar os contatos.",
         "D": "Programas antivírus não são mencionados.",
         "E": "Mensagens com comoção são um sinal de alerta, mas o texto não manda desprezar toda mensagem emocionante; manda observar as características."},
        "O texto descreve o **jeito** como o hoax é escrito. Para que serve essa descrição?",
        recs(97),
        [cl(POR, DIG, "os recursos linguísticos e os gêneros digitais", "Hoax e phishing: marcas linguísticas de boatos"),
         cl(POR, DIG, "a função social das novas tecnologias", "Segurança digital e leitura crítica")],
        "**Objetivo:** inferir uma recomendação a partir das características descritas.\n\n**O que facilita:** o texto lista as marcas do hoax.\n\n**O que dificulta:** a recomendação não está escrita de forma explícita; E é uma generalização exagerada."
        + nota(97) + inep(97),
        "Peça que a turma traga uma mensagem falsa que circulou no WhatsApp e marque as características de linguagem que denunciam o boato.",
        "Golpes por mensagem com links falsos (phishing) seguem entre as fraudes mais comuns no Brasil.",
        recsp(97),
        fontes(97)),
    "98": mc(
        "Foto do mural **Colcha de retalhos**, de Claudio Tozzi, um mosaico na Estação Sé do metrô de São Paulo: grandes quadrados coloridos, cada um com padrões diferentes (listras, flores, bolinhas), como os retalhos de uma colcha de costura.\n\nA pergunta: a que o mural convida o público?",
        "O título e a composição lembram uma **colcha de retalhos**, objeto comum do dia a dia doméstico. O mural está numa estação de metrô, por onde passam milhares de pessoas apressadas. Ele leva para o espaço público uma imagem do cotidiano, convidando o passante a **apreciar a estética do cotidiano**. Resposta **A**.",
        {"B": "O mural é um mosaico fixo na parede; o público não mexe nos elementos.",
         "C": "Não há referência ao inconsciente; as formas são geométricas e reconhecíveis.",
         "D": "A estética clássica valoriza proporção e temas greco-romanos; os retalhos coloridos fogem dela.",
         "E": "Quem passa pela estação se movimenta, mas a obra não depende do movimento para ser vista (como na arte cinética)."},
        "Pense no título: onde costumamos ver uma colcha de retalhos?",
        recs(98),
        [cl(ART, "Produção e recepção de textos artísticos", "Artes Visuais", "Mosaico em espaço público: Claudio Tozzi na Estação Sé"),
         cl(ART, "Produção e recepção de textos artísticos", "Conteúdos estruturantes das linguagens artísticas", "Arte e cotidiano")],
        "**Objetivo:** relacionar uma obra visual ao seu tema e ao local onde está.\n\n**O que facilita:** o título remete a um objeto doméstico.\n\n**O que dificulta:** B e E parecem combinar com uma obra num espaço de passagem; é preciso perceber que o mosaico é contemplativo e figurativo."
        + sem_fonte("o título remete a um objeto doméstico e a obra está num lugar de passagem diária, ou seja, leva o cotidiano para a arte",
                    "eliminamos B e E (o mosaico é fixo e não pede interação nem movimento), C (não há referência ao inconsciente) e D (não segue padrões clássicos)", "A")
        + inep(98),
        "Proponha que os alunos montem uma \"colcha de retalhos\" coletiva com desenhos de objetos do dia a dia de cada um.",
        "Estações de metrô de São Paulo têm um acervo de arte pública com dezenas de obras de artistas brasileiros.",
        recsp(98),
        fontes(98)),
    "99": mc(
        "Trecho de *O santo e a porca*, de Ariano Suassuna. Euricão diz à irmã Benona que não quer falar com Eudoro, que foi noivo dela: \"E **o peste** me traiu. [...] Vive farejando ouro, como um **cachorro da molest'a**, como um urubu, atrás do sangue dos outros.\"\n\nA pergunta: para que contribuem as expressões \"o peste\" e \"cachorro da molest'a\"?",
        "\"O peste\" (pessoa ruim) e \"da molest'a\" (forma reduzida de \"da moléstia\", intensificador) são expressões típicas do **falar nordestino**. Suassuna, autor paraibano, ambienta suas peças no Nordeste. As expressões **caracterizam usos linguísticos de uma região**. Resposta **B**.",
        {"A": "Euricão é avarento e tem patrimônio; as expressões não marcam classe social, mas origem regional.",
         "C": "As expressões são ditas sobre Eudoro, que não é da família.",
         "D": "Não há relação com gênero (masculino/feminino) na escolha das palavras.",
         "E": "Euricão está irritado, mas não dá ordens; o tom é de raiva, não de autoridade."},
        "Onde se fala \"da molesta\" e \"o peste\"? Lembre de onde é Ariano Suassuna.",
        recs(99),
        [cl(POR, ASP, CTX, "Variação regional: expressões nordestinas em texto teatral"),
         cl(POR, LIT, "relações entre a dialética cosmopolitismo/localismo e a produção literária nacional", "Ariano Suassuna e o regionalismo")],
        "**Objetivo:** reconhecer marcas de variação regional.\n\n**O que facilita:** as expressões são bem conhecidas.\n\n**O que dificulta:** A e E confundem variação regional com social ou com o tom da fala."
        + nota(99) + inep(99),
        "Monte com a turma um pequeno glossário de expressões regionais de várias partes do Brasil.",
        "Novelas e séries ambientadas no Nordeste ajudam a divulgar a variedade de falares do país e a combater o preconceito linguístico.",
        recsp(99),
        fontes(99)),
    "100": mc(
        "*Soneto VII*, de Cláudio Manuel da Costa (Arcadismo): o eu lírico volta a um lugar e não o reconhece: \"Onde estou? Este sítio desconheço\". Onde havia uma fonte, um vale virou monte; as árvores floridas de \"perpétua primavera\" sumiram. No fim: \"Eu me engano: a região esta não era; / Mas que venho a estranhar, se estão presentes / **Meus males, com que tudo degenera!**\"\n\nA pergunta: que reflexão a contemplação da paisagem permite?",
        "O eu lírico percebe a paisagem destruída e, no último terceto, liga essa destruição aos **seus próprios males**: onde ele está com seu sofrimento, \"tudo degenera\". Há uma identificação entre a dor do eu e a decadência da natureza, ou seja, uma **empatia entre os sofrimentos do eu e a agonia da terra**. Resposta **E**.",
        {"A": "Não há menção à solidão; o sofrimento é ligado à transformação da paisagem.",
         "B": "Não há resignação: ele se espanta (\"Onde estou?\") e se lamenta.",
         "C": "A dúvida inicial (\"Onde estou?\") é resolvida no fim: o lugar mudou por causa dos males dele; não é uma dúvida existencial.",
         "D": "Ele lembra o passado, mas não quer recriá-lo; constata a perda."},
        "Leia com atenção o último terceto: o que o eu lírico diz que faz \"tudo degenerar\"?",
        recs(100),
        [cl(POR, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Arcadismo: Cláudio Manuel da Costa e a paisagem"),
         cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Soneto: relação entre eu lírico e natureza")],
        "**Objetivo:** interpretar a relação entre eu lírico e paisagem num soneto árcade.\n\n**O que facilita:** o último verso explica a mudança.\n\n**O que dificulta:** linguagem do século XVIII e alternativas que pegam só a primeira estrofe (C) ou o tema ambiental (B)."
        + nota(100) + inep(100),
        "Compare o soneto com um poema romântico sobre a natureza: o que muda na relação entre o eu lírico e a paisagem?",
        "A degradação de paisagens por mineração, tema de Minas Gerais desde o tempo de Cláudio Manuel da Costa, voltou ao debate com os rompimentos de barragens.",
        recsp(100),
        fontes(100)),
    "101": mc(
        "Entrevista da GloboNews sobre o riso: o riso básico (da brincadeira) é compartilhado com animais. Em ratos, observaram-se vocalizações ultrassônicas durante a brincadeira. \"**Acontecendo de o cientista provocar um dano em um local específico no cérebro**, o rato deixa de fazer essa vocalização e a brincadeira vira briga séria.\"\n\nA pergunta: que relação o trecho destacado estabelece com a oração seguinte?",
        "\"Acontecendo de...\" é uma oração reduzida de gerúndio. Desenvolvida, fica: \"**Se** o cientista provocar um dano..., o rato deixa de vocalizar\". O dano é a **condição** para que a vocalização pare. Resposta **C**.",
        {"A": "O texto não diz que o dano é feito **para** acabar com a vocalização; diz o que acontece **se** ele ocorrer.",
         "B": "Não há oposição entre as orações; uma é condição da outra.",
         "D": "A ideia de causa/consequência é próxima, mas a construção \"Acontecendo de\" equivale a \"Caso aconteça\", que é condição (uma hipótese).",
         "E": "Proporção exigiria \"à medida que\"; não há graduação."},
        "Troque \"Acontecendo de\" por uma conjunção: \"___ o cientista provocar um dano...\". Qual cabe?",
        recs(101),
        [cl(POR, ASP, COES, "Oração reduzida de gerúndio com valor condicional"),
         cl(POR, GRA, "Sintaxe e pontuação", "Orações subordinadas adverbiais condicionais")],
        "**Objetivo:** identificar a relação lógica entre orações.\n\n**O que facilita:** o verbo \"provocar\" no infinitivo depois de \"Acontecendo de\" sugere hipótese.\n\n**O que dificulta:** D é muito tentadora, porque o dano de fato causa a perda da vocalização; o enunciado pede a relação expressa pela construção, que é de condição."
        + nota(101) + inep(101),
        "Dê frases com orações reduzidas de gerúndio e peça que os alunos as desenvolvam com conjunções (se, quando, porque, embora).",
        "Pesquisas sobre o riso em animais (como ratos que \"riem\" ao receber cócegas) continuam sendo divulgadas pela neurociência.",
        recsp(101),
        fontes(101)),
    "102": mc(
        "Verbete do livro *O pulo do gato 3*: **Mandinga** era o nome que os portugueses davam à costa ocidental da África na época das grandes navegações. Virou sinônimo de feitiçaria porque os exploradores consideravam bruxos os africanos dali, que davam indicações sobre a existência de ouro. Em idioma nativo, *manding* significava \"terra de feiticeiros\".\n\nA pergunta: de que resulta o significado da palavra mandinga?",
        "O sentido de \"feitiço\" surgiu num momento histórico (as grandes navegações) e numa relação social específica (exploradores portugueses diante dos africanos que indicavam ouro). O significado resulta de um **contexto sócio-histórico**. Resposta **A**.",
        {"B": "A diversidade de povos não explica a mudança de sentido; o que explica é o olhar dos portugueses numa época.",
         "C": "A costa já era conhecida; o sentido veio da relação com os habitantes, não da descoberta do lugar.",
         "D": "Não houve uma religião que se apropriou da palavra.",
         "E": "Há choque cultural, mas o texto enfatiza o momento histórico (navegações, busca de ouro) que produziu o novo sentido."},
        "O texto começa situando a palavra num período: \"no período das grandes navegações\".",
        recs(102),
        [cl(POR, GRA, "Semântica e sentido das palavras", "Mudança de sentido: mandinga"),
         cl(POR, ASP, CTX, "Origem histórica de palavras do português")],
        "**Objetivo:** reconhecer a origem histórica de um significado.\n\n**O que facilita:** o texto cita a época logo no início.\n\n**O que dificulta:** E parece razoável (portugueses e africanos), mas o foco do texto é o momento histórico."
        + nota(102) + inep(102),
        "Pesquise com a turma outras palavras de origem africana no português (moleque, cafuné, quitanda) e suas histórias.",
        "O estudo das palavras de origem africana no português ganhou espaço com a lei que torna obrigatório o ensino de história e cultura afro-brasileira.",
        recsp(102),
        fontes(102)),
    "103": mc(
        "**Texto I** (Observatório da Imprensa): no fim de ano, comprar compulsivamente vira preocupação de muitos; a mídia propaga o consumismo. Citando Marx, diz que as coisas são personificadas e as pessoas, coisificadas: carro de luxo, mansão e marcas dão mais visibilidade social a alguém.\n\n**Texto II** (*Le Monde Diplomatique*): o consumo atinge nossa vida, modifica relações, rege sentimentos; \"consumimos e somos consumidos\"; felicidade, lazer, saúde, família e corpo viraram \"reféns da engrenagem do consumo\".\n\nA pergunta: de que ponto de vista os dois partem?",
        "Os dois mostram que o consumo **muda o que as pessoas valorizam**: no Texto I, o valor da pessoa passa a depender do que ela tem; no Texto II, felicidade, família e saúde viram \"reféns\" do consumo. Ambos partem da ideia de que o consumismo **provoca mudanças nos valores sociais**. Resposta **B**.",
        {"A": "A ascensão social aparece no Texto I, mas não no Texto II.",
         "C": "A mídia aparece no Texto I; o Texto II não fala de publicidade.",
         "D": "Nenhum dos textos diz que o consumismo vem de uma busca natural por felicidade.",
         "E": "As datas (fim de ano) aparecem só no início do Texto I."},
        "A pergunta pede o que é comum aos **dois** textos. Teste cada alternativa nos dois.",
        recs(103),
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Comparação de textos sobre consumismo"),
         cl(POR, TXT, "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Artigos de opinião: crítica ao consumo")],
        "**Objetivo:** identificar o ponto comum entre dois textos de opinião.\n\n**O que facilita:** os dois são claramente críticos.\n\n**O que dificulta:** A, C e E são verdadeiras para o Texto I, mas não aparecem no Texto II."
        + nota(103) + inep(103),
        "Peça que os alunos comparem duas propagandas de Natal e discutam que valores elas associam aos produtos.",
        "Datas como a Black Friday reacendem todo ano o debate sobre consumismo e endividamento.",
        recsp(103),
        fontes(103)),
    "104": mc(
        "Trecho de Amós Oz: \"Quem procura a essência de um conto no espaço que fica entre a obra e seu autor comete um erro**:** é muito melhor procurar não no terreno que fica entre o escritor e sua obra, mas justamente no terreno que fica entre o texto e seu leitor.\"\n\nA pergunta: com que finalidade são usados os dois-pontos?",
        "Antes dos dois-pontos, o autor afirma que há um erro; depois, explica **qual é o caminho certo** (procurar entre o texto e o leitor). Os dois-pontos **introduzem um argumento esclarecedor**. Resposta **D**.",
        {"A": "Há duas ideias contrastadas (autor × leitor), mas os dois-pontos não servem para comparar; servem para explicar a afirmação anterior.",
         "B": "Não há informações em gradação.",
         "C": "O que vem depois não intensifica o problema; resolve-o, mostrando a alternativa.",
         "E": "Não há consequência hipotética (\"se... então\")."},
        "Pergunte-se: o que vem depois dos dois-pontos faz com o que veio antes? Explica, conclui, enumera?",
        recs(104),
        [cl(POR, GRA, "Sintaxe e pontuação", "Dois-pontos introduzindo explicação"),
         cl(POR, ARG, "organização e progressão textual", "Pontuação e progressão temática")],
        "**Objetivo:** reconhecer a função da pontuação na progressão do texto.\n\n**O que facilita:** é um texto curto, com uma única ocorrência dos dois-pontos.\n\n**O que dificulta:** A, porque o texto realmente opõe dois \"terrenos\"."
        + nota(104) + inep(104),
        "Peça que a turma escreva frases com dois-pontos em funções diferentes (enumerar, explicar, citar) e troque com o colega para identificar a função.",
        "A pontuação ganhou novos usos na escrita digital (como os dois-pontos em emojis), o que rende boas discussões sobre norma e uso.",
        recsp(104),
        fontes(104)),
    "105": mc(
        "Campanha da *National Geographic Brasil*, **A água invisível**: a água compõe muito do que comemos, vestimos e usamos, \"ainda que indiretamente\". Cada quilo de carne bovina exige em média 15 mil litros de água; o cartaz traz também os litros gastos para um copo de cerveja, um quilo de pão, um ovo e um lençol de algodão; o Brasil \"exporta água\" na forma de soja e cereais. No rodapé: **ECONOMIZAR BENS DE CONSUMO E EVITAR O DESPERDÍCIO TAMBÉM É POUPAR ÁGUA**.\n\nA pergunta: a que o leitor é incitado?",
        "A frase final é o apelo da campanha: economizar **bens de consumo** e evitar desperdício também poupa água, porque cada produto gastou muita água para ser feito. O leitor é incitado a **adotar práticas de consumo consciente**. Resposta **A**.",
        {"B": "Banho e limpeza da casa são as formas \"visíveis\" de economia; a campanha fala justamente da água **invisível**, gasta na produção.",
         "C": "A exportação de água em soja é uma informação, não um pedido para o leitor se opor a ela.",
         "D": "O lençol de algodão é só um exemplo; a campanha não fala de tecidos reciclados.",
         "E": "O público da revista é o consumidor, não o produtor rural."},
        "O apelo está na frase em letras maiúsculas no rodapé do cartaz.",
        recs(105),
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Campanha publicitária: água invisível e consumo consciente"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Infográfico em campanha de conscientização")],
        "**Objetivo:** identificar o apelo principal de uma campanha.\n\n**O que facilita:** a frase final resume o objetivo.\n\n**O que dificulta:** B é a ideia mais comum de economia de água, mas não é a que o cartaz defende."
        + sem_fonte("a frase em destaque no rodapé pede economia de bens de consumo, que é consumo consciente",
                    "o título (água \"invisível\") e os exemplos (carne, pão, lençol) mostram que o foco é a água gasta na produção, não no banho ou na limpeza", "A")
        + inep(105),
        "Peça que os alunos calculem a \"pegada hídrica\" de uma refeição comum com dados da campanha ou de sites especializados.",
        "O conceito de pegada hídrica é usado em relatórios ambientais e em debates sobre exportação de commodities.",
        recsp(105),
        fontes(105)),
}

salvar(PROVA, F)
