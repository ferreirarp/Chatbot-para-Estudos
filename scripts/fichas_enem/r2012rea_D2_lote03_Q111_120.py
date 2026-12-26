#!/usr/bin/env python3
"""ENEM 2012, 2ª aplicação, 2º dia (caderno 6): fichas das questões 111 a 120 (Linguagens)."""
from base import cl, mc, salvar
from r2012rea_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 26/12/2026 (finais da lista docs/status/listas/descomplica_2012rea_D2.txt).
# Nas 10, a frase "A resposta correta da questão N do segundo dia do Enem 2012 Segunda Aplicação ... é a alternativa X"
# traz o número da questão e a letra do gabarito oficial.
registrar("111", "segundo-dia/cientistas-solucionam-origem-de-particulas-de-agua-em-saturno/")
registrar("112", "segundo-dia/unidade-de-sentido-de-um-texto-se-constroi-partir-daquilo-que-e-dito-daquilo-que-nao-e-dito/")
registrar("113", "segundo-dia/imagens-representam-respectivamente-obras-futebol-artista-plastico-nelson-leirner/")
registrar("114", "segundo-dia/cegueira-afastou-da-escola-atrasou-enquanto-os-filhos-de-seu-jose-galvao-se-internavam/")
registrar("115", "segundo-dia/quando-propaganda-e-decisiva-na-troca-de-marcas-todo-supermercadista-sabe-que-quando-um-produto/")
registrar("116", "segundo-dia/essa-peca-publicitaria-foi-construida-relacionando-elementos-verbais-e-nao-verbais/")
registrar("117", "segundo-dia/devemos-dar-apoio-emocional-especifico-trabalhando-o-sentimento-de-culpa-que-maes/")
registrar("118", "segundo-dia/o-internetes-na-escola-o-internetes-expressao-grafolinguistica-criada-na-internet-pelos/")
registrar("119", "segundo-dia/uma-tuiteratura-novidades-sobre-o-twitter-ja-nao-cabem-em-140-toques-informacoes-vindas-dos-eua/")
registrar("120", "segundo-dia/era-uma-vez-um-rei-leao-que-nao-era-rei-um-pato-que-nao-fazia-qua-qua-um-cao-que-nao-latia/")

EF = "Educação Física"
ARTES = "Artes"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
CONTEXTO = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
            "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
COESAO = ("uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos textos "
          "ou à construção da micro estrutura do texto")
FUN = "Funções da linguagem e comunicação (complemento)"
COR = "Estudo das práticas corporais"
DIG = "Estudo dos gêneros digitais"
PRT = "Produção e recepção de textos artísticos"
LIT = "Estudo do texto literário"
REPR = "representação literária: natureza, função, organização e estrutura do texto literário"
PATRIM = "produção de textos literários, sua recepção e a constituição do patrimônio literário nacional"
GRA = "Gramática da língua portuguesa (complemento)"

F = {
    "111": mc(
        "Notícia da Folha de S.Paulo (2011), com linhas numeradas: \"Cientistas solucionam origem de partículas de água em Saturno\". O telescópio espacial Herschel \"resolveu um problema que ficou sem solução durante 14 anos\" (l. 1-2). Na frase seguinte: \"A origem dos vapores de água na atmosfera superior de Saturno encontra-se nas partículas que saem de uma de suas luas, a Enceladus\" (l. 3-5). Depois: \"A descoberta\" faz de Enceladus a única lua capaz de influenciar \"a composição química do planeta que orbita\" (l. 7-10); \"O volume despejado\" (l. 11) é de cerca de 250 kg de vapor por segundo; \"O fenômeno\" (l. 17) pôde ser compreendido graças ao \"avanço da tecnologia\" (l. 18), pois os astrônomos não o detectavam \"por causa da transparência dos vapores\" (l. 20); coube às ondas infravermelhas do Herschel \"esse encargo e achado\" (l. 21-22).\n\nO enunciado diz que um texto se articula por palavras e expressões que remetem a trechos já apresentados ou que ainda vão aparecer. A pergunta: qual análise da construção do texto está correta?",
        "\"Um problema\" (l. 1) não diz qual é o problema; o leitor só descobre na frase seguinte: \"A origem dos vapores de água na atmosfera superior de Saturno\" (l. 3). A expressão aponta para a frente, para um trecho que ainda vai aparecer. Resposta **A**.",
        {"B": "\"A descoberta\" retoma a solução apresentada antes (os vapores vêm de Enceladus), e não o problema sem solução.",
         "C": "\"O volume despejado\" se refere ao vapor expelido por Enceladus, explicado em seguida (250 kg por segundo), e não à composição química do planeta.",
         "D": "\"O fenômeno\" retoma a passagem de vapor de Enceladus para Saturno; a transparência dos vapores é o motivo de ele não ter sido detectado antes.",
         "E": "\"Esse encargo e achado\" retoma a tarefa de detectar o fenômeno, cumprida pelo Herschel, e não o avanço da tecnologia."},
        "Leia \"um problema\" na primeira frase. O texto diz qual é o problema ali mesmo ou só depois?",
        recs("111"),
        [cl(POR, ALP, COESAO, "Referenciação: retomar e antecipar"),
         cl(POR, ARG, "organização e progressão textual", "Notícia de divulgação científica")],
        prof("111",
             "reconhecer como as expressões do texto retomam ou antecipam outros trechos.",
             "as alternativas indicam as linhas, o que ajuda a conferir cada caso.",
             "o aluno precisa conferir cinco relações de referência, e as distratoras ligam expressões a trechos próximos, mas errados.",
             "A H18 pede identificar os elementos que concorrem para a progressão temática e para a organização e estruturação de textos de diferentes gêneros e tipos; aqui o passo decisivo é perguntar, para cada expressão, a que ideia do texto ela se refere."),
        "Peça que os alunos circulem no texto as expressões \"um problema\", \"a descoberta\", \"o volume\", \"o fenômeno\" e \"esse encargo\" e liguem cada uma, com uma seta, ao trecho a que se refere.",
        "A sonda Cassini, que estudou Saturno até 2017, fotografou jatos de vapor de água saindo da lua Enceladus.",
        recsp("111"),
        fontes("111")),
    "112": mc(
        "Charge: uma placa de trânsito redonda, com uma faixa diagonal de proibição, mostra no centro a silhueta de uma garrafa. Em cima, a frase \"NOVO SINAL DE TRÂNSITO\".\n\nO enunciado diz que o sentido de um texto se constrói pelo que é dito, pelo que não é dito, pelo modo de dizer e pelo contexto. A pergunta: o que se depreende da leitura do anúncio?",
        "A charge usa o formato conhecido das placas de proibição (círculo com faixa diagonal) e coloca nele uma garrafa. Sem dizer \"não beba e dirija\", a imagem passa essa mensagem pela relação com as placas de trânsito. Resposta **A**: a proibição de beber no trânsito é feita pela intertextualidade entre a placa, que lembra proibição, e a imagem da garrafa.",
        {"B": "O público da charge são os motoristas em geral, e não só pessoas envolvidas com o álcool.",
         "C": "A placa não existe de fato; \"novo sinal\" é um modo de dizer, para chamar atenção para a proibição de beber e dirigir.",
         "D": "A charge não fala de saúde; trata de beber no trânsito.",
         "E": "A charge não mostra os motivos de não beber ao dirigir; apenas indica a proibição."},
        "O que normalmente significa uma placa com um círculo e uma faixa diagonal? O que muda quando há uma garrafa dentro dela?",
        recs("112"),
        [cl(POR, FUN, "Intertextualidade", "Placa de trânsito e charge"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Campanha contra beber e dirigir")],
        prof("112",
             "reconhecer que a charge transmite a proibição de beber e dirigir pela intertextualidade com a placa de trânsito.",
             "a placa de proibição é conhecida por todos.",
             "C e D parecem leituras possíveis: o aluno precisa notar que a placa é figurada e que o tema é o trânsito, e não a saúde.",
             "A H21 pede reconhecer em textos de diferentes gêneros recursos verbais e não verbais utilizados com a finalidade de criar e mudar comportamentos e hábitos; aqui o passo decisivo é ligar o formato da placa (proibição) à garrafa (álcool) e à frase (trânsito)."),
        "Peça que os alunos criem uma placa de \"novo sinal de trânsito\" para outro comportamento perigoso (celular ao volante, por exemplo) e expliquem como a imagem passa a mensagem sem palavras.",
        "A chamada Lei Seca, de 2008, ficou mais rígida em 2012, quando passou a punir qualquer quantidade de álcool no sangue do motorista.",
        recsp("112"),
        fontes("112")),
    "113": mc(
        "Duas obras da Pop Art brasileira dos anos 1960. \"Futebol\", de Nelson Leirner: a foto de um time posado, em duas fileiras, com os rostos apagados (só a silhueta cinza da cabeça) e uma fileira de bolinhas brancas embaixo. \"Superhomens\", de Rubens Gerchman: um time de camisas listradas posado para a foto, com a inscrição \"OS SUPERHOMENS\" e o placar \"2 x 0\". O enunciado explica que a Pop Art se apropria de imagens da vida diária e da cultura de massa e as transforma em arte.\n\nA pergunta: numa perspectiva crítica do esporte como elemento da cultura corporal, o que as imagens permitem?",
        "As duas obras partem da imagem mais comum do futebol: a foto oficial do time. Ao transformá-la em arte, os artistas mostram como o futebol faz parte da cultura de massa e da identidade do país. As imagens **permitem refletir sobre como as artes visuais se apropriaram do futebol como uma tradição nacional**. Resposta **C**.",
        {"A": "As obras não banalizam o esporte; elas o tomam como tema de reflexão artística.",
         "B": "Não há como saber pelas obras se os artistas preferem o futebol a outros esportes.",
         "D": "As obras não mostram violência; mostram times posados para a foto.",
         "E": "As obras não tratam do futebol como atividade física de lazer, e sim como imagem da cultura de massa."},
        "As duas obras usam a mesma imagem do futebol. Que imagem é essa, e onde ela costuma aparecer?",
        recs("113"),
        [cl(ARTES, PRT, "Artes Visuais", "Pop Art brasileira e futebol"),
         cl(EF, COR, "o esporte", "Futebol como tradição nacional")],
        prof("113",
             "reconhecer que as obras da Pop Art tomam o futebol como imagem da cultura de massa e da tradição nacional.",
             "o enunciado explica o que é a Pop Art e já fala em \"cultura de massa\".",
             "o aluno precisa ligar a explicação da Pop Art às obras; quem olha só o tema \"futebol\" pode escolher E.",
             "A H9 pede reconhecer as manifestações corporais de movimento como originárias de necessidades cotidianas de um grupo social; aqui o passo decisivo é ver o futebol, nas obras, como uma prática enraizada na vida e na cultura do país."),
        "Mostre a foto oficial de um time e peça que os alunos digam o que mudariam nela para transformá-la numa obra de Pop Art. Depois, compare com as escolhas de Leirner (rostos apagados) e de Gerchman (título e placar).",
        "Em 2014, o Brasil sediou pela segunda vez a Copa do Mundo de futebol.",
        recsp("113"),
        fontes("113")),
    "114": mc(
        "Trecho de \"Infância\", livro de memórias de Graciliano Ramos, no capítulo \"Cegueira\". O narrador conta que uma doença nos olhos o afastou da escola na infância: passava semanas no escuro, com o rosto coberto por um pano, tropeçando nos móveis; as pálpebras inflamadas grudavam, e ele precisava mergulhar o rosto na água por muito tempo para abri-las; no espelho via \"dois bugalhos sangrentos\"; qualquer luz \"feria-me como pontas de agulha\". No fim, diz que sua aparência \"inspirava repugnância\", que a família se impacientava e que a mãe lhe dava os apelidos de \"bezerro-encourado\" e \"cabra-cega\".\n\nA pergunta: como se revela, no texto memorialista, o impacto da doença na infância?",
        "O narrador descreve a dor com muitos detalhes concretos (as pálpebras coladas, a água, o espelho, a luz como agulhas) e não pede pena: chega a dizer que seu aspecto \"sem dúvida\" era desagradável. A atitude é **recompor, em minúcias e sem autopiedade, a sensação da dor**. Resposta **E**.",
        {"A": "É o contrário: ele lembra a doença em detalhes.",
         "B": "Ele relata a antipatia da mãe, mas não se coloca como vítima; até reconhece que seu aspecto incomodava.",
         "C": "O texto não fala de tratamento médico.",
         "D": "A impaciência da família aparece só no fim e é contada sem queixa; o centro do trecho é a descrição da dor."},
        "O narrador reclama ou descreve? Procure no texto as imagens que mostram como ele sentia a doença.",
        recs("114"),
        [cl(POR, LIT, REPR, "Memórias de infância e descrição da dor"),
         cl(POR, LIT, PATRIM, "Graciliano Ramos e a literatura memorialista")],
        prof("114",
             "reconhecer no relato a descrição minuciosa e sem autopiedade do sofrimento da infância.",
             "o texto é rico em imagens concretas da dor.",
             "o relato da antipatia da mãe pode levar o aluno a B ou D; ele precisa perceber que o tom do narrador é de constatação, e não de queixa.",
             "A H17 pede reconhecer a presença de valores sociais e humanos atualizáveis e permanentes no patrimônio literário nacional; aqui o passo decisivo é notar o tom seco do narrador, que conta a dor e a rejeição sem pedir compaixão."),
        "Peça que os alunos sublinhem as imagens de dor do texto e classifiquem cada uma pelo sentido a que se refere (visão, tato). Depois, discuta o efeito do tom sem lamento.",
        "A Lei Brasileira de Inclusão, de 2015, garante a estudantes com deficiência visual recursos de acessibilidade na escola.",
        recsp("114"),
        fontes("114")),
    "115": mc(
        "Reportagem \"Quando a propaganda é decisiva na troca de marcas\", sobre uma pesquisa com 400 consumidores. Ela diz que a propaganda não é o motivo mais citado para trocar de marca, mas que em algumas categorias um terço dos entrevistados atribui a troca à publicidade. Um executivo afirma que a propaganda cria uma relação \"emocional\" com a marca, mas \"nada disso adianta se o produto não cumprir as promessas\". Um gráfico de barras mostra as categorias em que a propaganda influencia mais de 20% dos consumidores: creme dental (31%), biscoito e margarina (29%), bebida energética (27%), condicionador, xampu e sabonete (26%), prato congelado e achocolatado líquido (21%).\n\nA pergunta: de acordo com o texto e o gráfico, o que é necessário para aumentar as vendas?",
        "O texto e o gráfico mostram que a propaganda leva parte dos consumidores a trocar de marca; mas o executivo avisa que isso não adianta se o produto não cumprir o que promete. São necessárias as duas coisas: que **a propaganda influencie na troca de marca e que o consumidor valorize a qualidade do produto**. Resposta **C**.",
        {"A": "O gráfico não recomenda focar em alimentos; além disso, biscoito e margarina estão entre os percentuais mais altos.",
         "B": "A necessidade emocional, segundo o texto, é dos consumidores (ser \"aceitos\"), e não das marcas; e a alternativa ignora a qualidade do produto.",
         "D": "O texto não diz que os produtos mais vendidos não devam ser divulgados.",
         "E": "O texto não fala em focar a publicidade em marcas de qualidade inferior; diz que o produto precisa cumprir as promessas."},
        "O executivo diz que a propaganda funciona, mas faz uma ressalva. Qual é ela?",
        recs("115"),
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Propaganda e troca de marcas"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Texto e gráfico de barras")],
        prof("115",
             "relacionar o texto e o gráfico para concluir que a propaganda precisa ser acompanhada da qualidade do produto.",
             "a ressalva do executivo (\"nada disso adianta se o produto não cumprir as promessas\") é clara.",
             "o gráfico tem muitos números e pode atrair a atenção para detalhes (A); B repete palavras do texto (\"emocional\") de forma distorcida.",
             "A H2 pede recorrer aos conhecimentos sobre as linguagens dos sistemas de comunicação e informação para resolver problemas sociais; aqui o passo decisivo é somar a informação do gráfico (a propaganda influencia) à ressalva do texto (a qualidade precisa confirmar)."),
        "Pergunte aos alunos se já trocaram de marca por causa de uma propaganda e se voltaram à marca antiga depois. Use as respostas para discutir a ressalva do executivo.",
        "Hoje as marcas usam influenciadores digitais como parte importante da propaganda.",
        recsp("115"),
        fontes("115")),
    "116": mc(
        "Anúncio do Ministério do Turismo com a foto de uma praia de águas calmas cheia de barcos. Num quadro, o texto: \"Se você quiser ver esta paisagem que parece uma pintura, aonde você tem que ir? A) Florianópolis, SC B) Búzios, RJ C) Maragogi, AL D) Aracaju, SE. Se você é brasileiro e não sabe a resposta, está na hora de conhecer melhor o Brasil.\" Embaixo: \"Nas férias, viaje pelo Brasil. É bom pra você. É bom para o país.\"\n\nA pergunta: por que a linguagem verbal explora, predominantemente, a função apelativa?",
        "A função apelativa (ou conativa) é a que se dirige ao leitor para convencê-lo. O anúncio fala diretamente com quem lê: \"Se **você** quiser\", \"aonde **você** tem que ir\", \"Se **você** é brasileiro\", \"É bom pra **você**\", além do imperativo \"viaje\". Ele **mantém o foco do texto no leitor, pelo emprego repetido de \"você\", marca de interlocução**. Resposta **C**.",
        {"A": "O texto não traz a opinião pessoal do autor; ele fala com o leitor (a opinião pessoal marcaria a função emotiva).",
         "B": "Há repetições, mas a função apelativa se define pelo foco no leitor, e não pela repetição em si.",
         "D": "O anúncio não descreve as características físicas do lugar; nem diz qual é a praia.",
         "E": "A comparação com uma pintura existe, mas é um recurso descritivo, e não o que define a função apelativa."},
        "Conte quantas vezes aparece a palavra \"você\" no anúncio. Com quem o texto está falando?",
        recs("116"),
        [cl(POR, FUN, "Funções da linguagem", "Função apelativa em propaganda"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Anúncio de turismo")],
        prof("116",
             "reconhecer a função apelativa pelo foco no interlocutor, marcado pelo uso repetido de \"você\".",
             "o \"você\" se repete várias vezes e o anúncio termina com um verbo no imperativo (\"viaje\").",
             "B e E descrevem recursos que de fato estão no anúncio, mas não explicam a função apelativa.",
             "A H19 pede analisar a função da linguagem predominante nos textos em situações específicas de interlocução; aqui o passo decisivo é ligar a função apelativa ao foco no receptor, marcado pelo \"você\"."),
        "Peça que os alunos reescrevam o anúncio sem nenhum \"você\" e sem o imperativo. O que muda no efeito sobre o leitor?",
        "Campanhas de turismo dentro do país costumam ganhar força em períodos de dólar alto, quando viajar para o exterior fica mais caro.",
        recsp("116"),
        fontes("116")),
    "117": mc(
        "Relato de uma enfermeira que cuida de gestantes e mães soropositivas (com HIV), que não devem amamentar. Ela conta que é preciso trabalhar o sentimento de culpa das mães, que querem amamentar e ainda enfrentam cobranças da família e das outras mães da maternidade. E termina: \"Assim, criamos a técnica de mamadeirar. O que é isso? É substituir o seio materno por amor, oferecendo a mamadeira, e não o peito!\"\n\nA pergunta: o uso da palavra \"mamadeirar\" consiste em qual recurso da língua?",
        "\"Mamadeirar\" não existe no dicionário: foi criada pela equipe a partir de \"mamadeira\" + a terminação de verbo \"-ar\", para nomear uma prática nova (dar a mamadeira com o mesmo afeto da amamentação). Uma palavra nova criada assim é um **neologismo**. Resposta **B**.",
        {"A": "Não há preconceito linguístico; a palavra foi criada com intenção afetiva.",
         "C": "A palavra é uma criação nova, e não uma marca de linguagem coloquial.",
         "D": "A palavra não é ambígua; a própria enfermeira explica seu sentido.",
         "E": "A palavra não foi formada por justaposição (junção de duas palavras, como \"guarda-chuva\"), e sim por derivação: \"mamadeira\" + \"-ar\"."},
        "Procure \"mamadeirar\" no dicionário. Se não estiver lá, de onde veio a palavra?",
        recs("117"),
        [cl(POR, GRA, "Morfologia (classes de palavras)", "Neologismo por derivação"),
         cl(POR, ALP, CONTEXTO, "Seleção lexical e expressividade")],
        prof("117",
             "reconhecer \"mamadeirar\" como neologismo.",
             "a enfermeira explica que \"criamos\" a técnica e define a palavra.",
             "E usa um termo de formação de palavras que pode confundir; o aluno precisa distinguir justaposição de derivação.",
             "A H22 pede relacionar, em diferentes textos, opiniões, temas, assuntos e recursos linguísticos; aqui o passo decisivo é relacionar a palavra criada ao tema do relato: nomear uma prática nova de cuidado afetivo."),
        "Peça que os alunos criem verbos novos a partir de substantivos (como \"mamadeirar\") para práticas do dia a dia e expliquem o sentido de cada um. Depois, discuta quando um neologismo entra no dicionário.",
        "No Brasil, o SUS fornece fórmula infantil gratuita para bebês de mães que vivem com HIV, que são orientadas a não amamentar.",
        recsp("117"),
        fontes("117")),
    "118": mc(
        "Texto \"O internetês na escola\", da revista Língua. O internetês (escrita da internet com abreviações como \"ksa\" para \"casa\" e \"aki\" para \"aqui\") assustou gramáticos, que temiam prejuízo à norma culta. Mas, segundo o texto, ele \"não passa de um simpático bichinho de uma cabecinha só\": sua presença em provas escolares, vestibulares e concursos é \"insignificante\", e ele fica restrito ao \"seu hábitat natural\". A questão é saber separar a hora de escrever \"de qq jto\" da hora em que não se pode. Um professor da USP diz que a facilidade de trocar o internetês pela norma culta depende do contato do adolescente com textos cultos, como jornais e livros.\n\nA pergunta: o que se infere sobre a influência do internetês no uso da norma culta?",
        "O texto mostra que o internetês quase não aparece em provas e concursos: os jovens sabem quando usar cada forma de escrever. Trocar de uma forma para outra conforme a situação é uma habilidade de quem usa a língua. Infere-se que **a alternância de variante linguística é uma habilidade dos usuários da língua e é acionada pelos jovens de acordo com suas necessidades discursivas**. Resposta **E**.",
        {"A": "O texto diz que a ocorrência do internetês em situações formais é insignificante.",
         "B": "O texto não afirma que os adolescentes não conseguem escrever textos complexos por causa da internet.",
         "C": "O texto não fala de falta de vocabulário culto na fala dos jovens.",
         "D": "O texto não diz que o internetês restringe a compreensão de textos formais."},
        "O texto chama o internetês de \"bicho de sete cabeças\" ou de \"bichinho de uma cabecinha só\"? O que essa mudança quer dizer?",
        recs("118"),
        [cl(POR, DIG, "a função social das novas tecnologias", "Internetês e norma culta"),
         cl(POR, ALP, CONTEXTO, "Adequação da linguagem à situação")],
        prof("118",
             "reconhecer que o texto trata o internetês como variedade adequada a um contexto, que os jovens sabem alternar com a norma culta.",
             "a imagem do \"bichinho de uma cabecinha só\" e o dado de ocorrência \"insignificante\" deixam a posição do texto clara.",
             "as distratoras repetem o discurso alarmista que o texto contesta e podem soar familiares ao aluno.",
             "A H28 pede reconhecer a função e o impacto social das diferentes tecnologias da comunicação e informação; aqui o passo decisivo é perceber que o texto mede o impacto do internetês e conclui que ele fica restrito ao ambiente digital."),
        "Peça que os alunos escrevam a mesma mensagem de dois jeitos: para um amigo, num aplicativo, e para a direção da escola, num e-mail. Depois, compare o que mudou e por quê.",
        "Hoje emojis, figurinhas e áudios também fazem parte da escrita na internet, ao lado das abreviações.",
        recsp("118"),
        fontes("118")),
    "119": mc(
        "Crônica \"Uma tuiteratura?\", de Zuenir Ventura (O Globo, 2010). O autor diz que o Twitter alcançou 100 milhões de usuários, que a Biblioteca do Congresso dos EUA vai guardar todos os tweets, que o Brasil é o segundo país em número de usuários e que a Academia Brasileira de Letras abriu um concurso de microcontos de até 140 caracteres. Fala ainda das possibilidades literárias \"desse meio que se caracteriza pela concisão\" e do neologismo \"tuiteratura\". E termina: \"querer fazer literatura com palavras de menos não é pretensão demais?\".\n\nA pergunta: qual característica relevante a linguagem do Twitter apresenta?",
        "O texto destaca que o Twitter \"se caracteriza pela concisão\": as mensagens têm um limite de 140 caracteres (\"toques\"), e o concurso da ABL segue essa regra. A característica é **a concisão relativa ao texto ao adotar como regra o uso de uma quantidade predefinida de toques**. Resposta **A**.",
        {"B": "O texto cita um neologismo (\"tuiteratura\"), mas não diz que o Twitter cria muitos neologismos para popularizar mensagens.",
         "C": "O texto não fala em substituir palavras usuais por expressões exclusivas.",
         "D": "O texto não fala em palavras pouco usuais; destaca a brevidade.",
         "E": "O texto mostra o crescimento do número de usuários, e não uma restrição à participação."},
        "Qual número aparece no título e no texto ligado ao Twitter? O que ele limita?",
        recs("119"),
        [cl(POR, DIG, "a função social das novas tecnologias", "Twitter e concisão"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Crônica jornalística sobre a internet")],
        prof("119",
             "identificar a concisão, imposta pelo limite de caracteres, como marca da linguagem do Twitter.",
             "o texto usa a palavra \"concisão\" e cita o limite de 140 caracteres duas vezes.",
             "a menção ao neologismo \"tuiteratura\" pode levar a B.",
             "A H29 pede identificar, pela análise de suas linguagens, as tecnologias da comunicação e informação; aqui o passo decisivo é ligar o limite de caracteres à principal marca da linguagem dessa rede."),
        "Peça que os alunos resumam um conto ou um filme em até 140 caracteres. Depois, discutam o que precisaram cortar e se o resultado ainda é literatura.",
        "Em 2017, o Twitter ampliou o limite de cada mensagem para 280 caracteres; em 2023, a rede passou a se chamar X.",
        recsp("119"),
        fontes("119")),
    "120": mc(
        "Poema de Laura Araújo Cunha: \"Era uma vez / Um rei leão que não era rei. / Um pato que não fazia quá-quá. / Um cão que não latia. / Um peixe que não nadava. / Um pássaro que não voava. / Um tigre que não comia. / Um gato que não miava. / Um homem que não pensava... / E, enfim, era uma natureza sem nada. / Acabada. Depredada. / Pelo homem que não pensava.\"\n\nA pergunta: qual estratégia linguística contribui para o desenvolvimento das ideias, dando continuidade ao texto?",
        "O poema avança repetindo a mesma estrutura, \"Um [animal] que não [ação]\", e a cada verso troca o animal e a ação. A repetição liga os versos, e as informações novas fazem o texto progredir até o \"homem que não pensava\" e a natureza destruída. A estratégia é a **repetição de estrutura sintática com novas informações**. Resposta **D**.",
        {"A": "As palavras pertencem quase todas ao mesmo campo semântico, o dos animais.",
         "B": "As negações se referem às ações dos animais (latir, nadar, voar); só no fim aparece o homem.",
         "C": "\"Era uma vez\" lembra os contos de fadas, mas não é isso que liga os versos entre si.",
         "E": "O ponto final entre \"Acabada. Depredada.\" aparece só uma vez e não sustenta a continuidade do poema."},
        "Leia os versos do segundo ao nono. O que se repete e o que muda em cada um?",
        recs("120"),
        [cl(POR, ALP, COESAO, "Paralelismo e progressão"),
         cl(POR, LIT, REPR, "Poema e crítica ambiental")],
        prof("120",
             "reconhecer o paralelismo sintático com acréscimo de informação como estratégia de progressão do poema.",
             "a repetição de \"Um ... que não ...\" é muito visível.",
             "B usa palavras do poema (\"negação\", \"homem\") e pode parecer correta; o aluno precisa ver que as negações recaem sobre os animais.",
             "A H18 pede identificar os elementos que concorrem para a progressão temática e para a organização e estruturação de textos de diferentes gêneros e tipos; aqui o passo decisivo é ver que a repetição da estrutura mantém a unidade, e a troca do animal faz o texto avançar."),
        "Peça que os alunos acrescentem dois versos ao poema no mesmo molde, antes do verso do homem. Depois, discutam por que o poema termina no homem.",
        "Relatórios da ONU alertam para a perda acelerada de espécies no planeta, ligada sobretudo à destruição de ambientes naturais.",
        recsp("120"),
        fontes("120")),
}

if __name__ == "__main__":
    salvar(PROVA, F)
