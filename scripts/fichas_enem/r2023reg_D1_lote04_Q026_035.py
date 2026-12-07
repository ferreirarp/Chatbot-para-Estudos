#!/usr/bin/env python3
"""ENEM 2023, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 26 a 35."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_regular_D1_CD1"
LP, ART, EF, HIS = "Língua Portuguesa", "Artes", "Educação Física", "História"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
PSOC = "produção literária e processo social"
ARTIC = "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
COES = "uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos textos ou à construção da micro estrutura do texto"
FUN = "Funções da linguagem e comunicação (complemento)"
ARTE = "Produção e recepção de textos artísticos"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2023/enem-dia-1-prova-azul-05-11-2023-dia-1-azul/questao-{n}-geral-dia-1-azul-enem-2023"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2023/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2023/1dia/enem2023_1dia.pdf"

novo("obj", "Resolução comentada do 1º dia do ENEM 2023 (Curso Objetivo, PDF)", OBJ, "comentario")
SLUG = {
    26: "publicado-em-1902-o-texto-de-olavo-bilac-enfatiza-mazelas-da-escravidao-no-brasil-ao",
    27: "o-recurso-que-promove-progressao-textual-contribuindo-para-construcao-da-ideia",
    28: "funcao-emotiva-presente-no-poema-cumpre-o-proposito-eu-lirico-de",
    29: "descrevendo-seu-gato-o-narrador-remete-ao-contexto-e-protagonistas-da-inconfidencia-para-criar-um",
    30: "sob-perspectiva-menino-que-narra-os-fatos-ficcionais-oferecem-um-esboco-momento-politico",
    31: "nesse-poema-representacao-sentimento-amoroso-recupera-tradicao-lirica",
    32: "interpretacao-musical-de-jurandy-sax-codinome-de-jose-jurandy-felix-apresenta-caracterizado",
    33: "quase-cinquenta-obras-de-lasar-segall-foram-confiscadas-pelo-regime-totalitario-alemao-na-primeira-m",
    35: "o-contexto-em-que-o-esporte-eletronico-e-apresentado-no-texto-demonstra-oa",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
for n in range(26, 36):
    novo(f"pol{n}", f"Questão {n}, caderno azul: gabarito e resolução (Poliedro)", POL.format(n=n), "comentario")
novo("abolic", "Abolicionismo no Brasil", "https://pt.wikipedia.org/wiki/Abolicionismo_no_Brasil", "wikipedia")
novo("escrav_br", "Escravidão no Brasil", "https://pt.wikipedia.org/wiki/Escravid%C3%A3o_no_Brasil", "wikipedia")
novo("funcoes", "Funções da linguagem", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%B5es_da_linguagem", "wikipedia")
novo("estrela_dalva", "Roberta Estrela D'Alva", "https://pt.wikipedia.org/wiki/Roberta_Estrela_D'Alva", "wikipedia")
novo("slam_br", "SLAM BR - Campeonato Brasileiro de Poesia Falada", "https://pt.wikipedia.org/wiki/SLAM_BR_-_Campeonato_Brasileiro_de_Poesia_Falada", "wikipedia")
novo("inconfidencia", "Inconfidência Mineira", "https://pt.wikipedia.org/wiki/Conjura%C3%A7%C3%A3o_Mineira", "wikipedia")
novo("tiradentes", "Tiradentes", "https://pt.wikipedia.org/wiki/Joaquim_Jos%C3%A9_da_Silva_Xavier", "wikipedia")
novo("figuras", "Figuras de linguagem", "https://pt.wikipedia.org/wiki/Figuras_de_linguagem", "wikipedia")
novo("bolero", "Bolero (Ravel)", "https://pt.wikipedia.org/wiki/Bolero_(Ravel)", "wikipedia")
novo("arte_degenerada", "Arte degenerada", "https://pt.wikipedia.org/wiki/Arte_degenerada", "wikipedia")
novo("arte_nazista", "Arte na Alemanha Nazista", "https://pt.wikipedia.org/wiki/Arte_na_Alemanha_Nazista", "wikipedia")
novo("expressionismo", "Expressionismo", "https://pt.wikipedia.org/wiki/Movimento_expressionista", "wikipedia")
novo("pederneiras", "Rodrigo Pederneiras, coreógrafo do Grupo Corpo", "https://pt.wikipedia.org/wiki/Rodrigo_Pederneiras", "wikipedia")
novo("esports", "Esporte eletrônico", "https://pt.wikipedia.org/wiki/Esporte_eletr%C3%B4nico", "wikipedia")


def fontes(n):
    f = [DESC.format(s=SLUG[n])] if n in SLUG else []
    return tuple(f) + (POL.format(n=n), OBJ)


F = {
    "26": mc(
        "No texto \"A escravidão\", publicado por Olavo Bilac em 1902 (14 anos depois da abolição), o narrador olha para **meninos que brincam de peteca** e diz que eles **nunca viram um escravo**. Quando crescerem, **saberão** que houve escravidão e **verão nos museus** os instrumentos de tortura (troncos, vira-mundos, bacalhaus). Mas a indignação deles **nunca será tão grande** quanto a de quem nasceu e cresceu \"em pleno horror\", ouvindo o \"longo gemer da raça mártir\".\n\nA pergunta: como o texto enfatiza as mazelas da escravidão?",
        "**Gabarito oficial: C.** O texto projeta o futuro: para as novas gerações, a escravidão deixará de ser **vivência** e virá só como **notícia e peça de museu**. A indignação de quem não viveu \"nunca poderá ser tão grande\". Ou seja, Bilac **antecipa o apagamento das marcas da escravidão** na vida social, e é justamente ao lamentar esse apagamento que ele descreve com tanta força os horrores, para que não sejam esquecidos. Resposta **C**.\n\n**Atenção:** este gabarito foi contestado. O Curso Objetivo e o Poliedro indicaram **B** em suas resoluções (veja a análise do professor). Para estudar, entenda os dois raciocínios, mas saiba que o INEP manteve **C**.",
        {"A": "O texto não é impessoal: está cheio de adjetivos de indignação (\"hedionda\", \"maldita\", \"bestial\", \"satânica\").",
         "B": "É a alternativa defendida por cursinhos. O texto contrapõe os meninos de hoje a quem viveu a escravidão, mas não descreve a **infância** das crianças escravizadas: a contraposição é entre **gerações** (quem só vai saber pelos museus × quem viveu o horror), não entre duas infâncias. Por isso o INEP não a aceitou.",
         "D": "O texto não critica os museus. Ao contrário, diz que eles guardarão a \"coleção hedionda\" de instrumentos de tortura.",
         "E": "Não há indiferença dos contemporâneos aos libertos. O texto fala de uma indignação **menor** de quem não viveu, não de indiferença."},
        "Em textos que olham para o futuro (\"quando crescerem, saberão...\"), pergunte: **o que vai mudar** entre quem viveu e quem só vai ouvir falar? A resposta costuma estar nessa diferença.",
        [rec("abolic", "correta"), rec("obj", "B", "Curso Objetivo"), rec("pol26", "B", "Poliedro"), rec("desc26", "analise", "Descomplica")],
        [cl(LP, LIT, ARTIC, "Olavo Bilac e a memória da escravidão no pós-abolição"),
         cl(HIS, "História: períodos e historiografia (complemento)", "Brasil República (1889-1930)", "Memória da escravidão no início da República")],
        "**Objetivo:** relacionar os recursos do texto (projeção para o futuro, contraste entre gerações) ao modo como ele trata a escravidão.\n\n**Gabarito contestado:** o gabarito oficial é **C**. O Curso Objetivo afirmou que \"a resposta do gabarito oficial desconsiderou o fato de que os museus terão, no seu acervo, os instrumentos de tortura\", ou seja, as marcas não seriam apagadas; e defendeu **B**. O Poliedro também marcou B. A leitura do INEP entende \"apagamento\" como o fim da **experiência viva** da escravidão no cotidiano: as marcas passam a estar só nos museus e nos livros. Seguimos o gabarito oficial, mas vale discutir a controvérsia em sala.\n\n**O que dificulta:** o vocabulário (\"vira-mundos\", \"bacalhaus\", \"melopeia\"), a ambiguidade da palavra \"apagamento\" e a força da alternativa B. A combinação explica o desempenho muito baixo.\n\n**Dados do INEP:** habilidade H17 de Linguagens; dificuldade \"impossível\" (nota equivalente 765), a maior nota da prova de Linguagens.",
        "Divida a turma em dois grupos para defender B e C com trechos do texto. Depois, discuta: hoje, mais de cem anos depois, as marcas da escravidão foram apagadas ou permanecem (desigualdade, racismo)? A previsão de Bilac se cumpriu?",
        "O debate sobre a memória da escravidão está vivo: o Cais do Valongo, no Rio, principal porto de desembarque de africanos escravizados, foi reconhecido como Patrimônio Mundial pela UNESCO em 2017, e há discussões sobre museus e monumentos dedicados a esse passado.",
        recp("abolic", "escrav_br", "obj"),
        fontes(26)),
    "27": mc(
        "No trecho do romance *Rakushisha*, de Adriana Lisboa, o narrador diz que os encontros entre os dois personagens podiam durar duas horas ou duas décadas, \"mas em algum momento necessariamente seria o fim\". E segue uma longa lista: \"De **todos** os grandes amores. De **todos** os pequenos. De **todas** as juras, das promessas, de **todos** os na-alegria-e-na-tristeza. De **todos** os não amores [...] de **todos**.\"\n\nA pergunta: que recurso faz o texto avançar e constrói a ideia de que as relações amorosas têm um enredo comum?",
        "A repetição de **\"todos/todas\"** vai somando tipos de relação (grandes amores, pequenos, juras, casamentos, rancores...) e diz que **todos** têm o mesmo destino: o fim. Esse pronome indefinido **generaliza**: o que vale para um amor vale para todos. É assim que se constrói o \"enredo comum\". Resposta **A**.",
        {"B": "O travessão aparece uma vez (\"— nada poderia ser definitivo\") para introduzir um comentário. Não é o que faz o texto avançar nem cria a ideia de enredo comum.",
         "C": "\"Isso\" (em \"duas vezes isso\") retoma \"duas horas ou duas décadas\". É uma retomada local, que não generaliza as relações.",
         "D": "O \"mas\" anuncia que haveria um fim, mas é a lista com \"todos\" que estende esse fim a todas as relações.",
         "E": "\"Os na-alegria-e-na-tristeza\", \"os não amores\" são de fato substantivações, mas são **itens** da lista. O que os liga e generaliza é o \"todos\"."},
        "Para \"ideia de algo comum a tudo\", procure palavras que **generalizam**: todos, cada, qualquer, sempre. Quando uma delas se repete muito, ela é o recurso central.",
        [rec("figuras", "correta"), rec("desc27", "analise", "Descomplica"), rec("pol27", "C", "Poliedro")],
        [cl(LP, ASP, COES, "Repetição do pronome indefinido todos como recurso de progressão"),
         cl(LP, "Gramática da língua portuguesa (complemento)", "Morfologia (classes de palavras)", "Pronome indefinido com valor generalizante")],
        "**Objetivo:** reconhecer um recurso coesivo (repetição de pronome indefinido) e seu efeito de sentido.\n\n**O que facilita:** a repetição de \"todos\" é visível.\n\n**O que dificulta:** todas as alternativas descrevem recursos que de fato aparecem no trecho; é preciso escolher o que produz o efeito pedido.\n\n**Dados do INEP:** habilidade H18 de Linguagens; dificuldade fácil (nota equivalente 521).",
        "Peça que a turma reescreva o trecho **sem** a palavra \"todos\" e compare: o que se perde? Depois, que escrevam um parágrafo sobre outro tema (amizades, férias) usando a mesma estratégia de enumeração com pronome indefinido.",
        "Adriana Lisboa é uma das escritoras brasileiras contemporâneas mais premiadas. *Rakushisha* tem como pano de fundo uma viagem ao Japão e o diário do poeta Bashô.",
        recp("figuras", "obj"),
        fontes(27)),
    "28": mc(
        "No poema de Roberta Estrela D'Alva, \"a garganta é a gruta que guarda o som\" e fica \"entre a mente e o coração\". Vem coisa de cima, vem coisa de baixo e \"de repente um **nó** (e o que eu quero dizer?)\". E termina: \"Quando eu quero falar eu grito, quando eu quero gritar eu falo, o resultado / **Calo**.\"\n\nA pergunta: a função emotiva do poema serve a que propósito do eu lírico?",
        "A **função emotiva** aparece quando quem fala expressa o que sente, em 1ª pessoa. Aqui, o eu lírico expõe um conflito interno: um **nó na garganta**, a dúvida (\"o que eu quero dizer?\"), a troca entre falar e gritar e, por fim, o silêncio (\"Calo\"). O propósito é **expressar a dificuldade de comunicação**. Resposta **C**.",
        {"A": "Não há nada sobre amor ou desilusão amorosa. O \"coração\" aparece como lugar das emoções, ao lado da mente.",
         "B": "O silêncio não vem de alguém que censura: vem do próprio eu lírico, que não consegue organizar o que sente.",
         "D": "O que \"vem de cima\" e \"vem de baixo\" são a mente e o coração, ou seja, forças **internas**, não pressões de fora.",
         "E": "O poema não fala de escrever ou criar. Fala da dificuldade de se expressar no dia a dia."},
        "**Função emotiva** = foco em quem fala (1ª pessoa, sentimentos). Depois de identificá-la, pergunte: **o que** esse eu está sentindo? Aqui, o nó na garganta.",
        [rec("funcoes", "correta"), rec("estrela_dalva", "analise"), rec("desc28", "B", "Descomplica")],
        [cl(LP, FUN, "Funções da linguagem", "Função emotiva: o nó na garganta e o silêncio"),
         cl(LP, LIT, GEN, "Poesia falada (slam): dificuldade de comunicação")],
        "**Objetivo:** relacionar a função emotiva ao conteúdo expresso pelo eu lírico.\n\n**O que facilita:** o último verso (\"Calo\") e a pergunta entre parênteses.\n\n**O que dificulta:** quase nada; B (censura) pode atrair quem associa o silêncio a repressão externa.\n\n**Dados do INEP:** habilidade H19 de Linguagens; dificuldade facílima (nota equivalente 486).",
        "Mostre um vídeo de *slam* e peça que a turma observe como a voz, o ritmo e o corpo reforçam a emoção. Depois, cada aluno escreve três versos sobre um momento em que \"travou\" para falar.",
        "Roberta Estrela D'Alva é apontada como uma das responsáveis por trazer o *poetry slam* ao Brasil e organizou o primeiro SLAM BR, campeonato nacional de poesia falada. Os slams hoje ocupam praças e escolas de todo o país.",
        recp("funcoes", "estrela_dalva", "slam_br"),
        fontes(28)),
    "29": mc(
        "No conto de João Alphonsus, o narrador descreve seu **gato preto, gordo e lerdo**, que já nem afugenta os ratos. Os ratos de Ouro Preto, diz ele, são \"**dignos e solenes**\", \"**tradicionalistas**\", descendentes dos ratos que passeavam entre as pernas dos **inconfidentes** no sobrado de Tomás Antônio Gonzaga. E vai além: os antepassados deles podem ter subido pelo poste onde estava a **cabeça de Tiradentes** e até ter **entrado naquele crânio** \"onde verdadeiramente ardera a literatura\".\n\nA pergunta: que efeito desconcertante o narrador cria?",
        "O narrador trata os ratos com um tom **pomposo e solene** (dignos, tradicionalistas, testemunhas da história) e, no meio disso, joga uma imagem **repugnante**: ratos roendo o crânio de Tiradentes exposto. A mistura de solenidade com nojo é o que desconcerta. É o **contraste entre austeridade pomposa e imagem repugnante**. Resposta **E**.",
        {"A": "Os casarões aparecem como cenário, mas o efeito desconcertante não vem da descrição do casario, e sim da cena dos ratos e do crânio.",
         "B": "O narrador usa fatos históricos com liberdade, mas o efeito não é confundir ficção e realidade; é chocar pelo contraste.",
         "C": "O gato é \"cultor das boas letras\" e o crânio é onde \"ardera a literatura\", mas a ligação entre animais e literatura é um detalhe irônico, não o centro do efeito.",
         "D": "Os inconfidentes são chamados de \"sonhadores\", com respeito. Não há dúvida sobre a sanidade deles."},
        "Quando a questão fala em efeito **desconcertante**, procure **o choque**: duas coisas que não combinam postas lado a lado (aqui, linguagem solene + cena nojenta).",
        [rec("inconfidencia", "correta"), rec("tiradentes", "analise"), rec("desc29", "C", "Descomplica"), rec("obj", "analise", "Curso Objetivo")],
        [cl(LP, LIT, GEN, "Humor e ironia: tom solene aplicado aos ratos de Ouro Preto"),
         cl(LP, LIT, "relações entre literatura, outras artes e outros saberes", "Inconfidência Mineira como pano de fundo de um conto")],
        "**Objetivo:** reconhecer o efeito de contraste entre registro elevado e imagem grotesca.\n\n**O que facilita:** a imagem final (ratos no crânio de Tiradentes) é forte.\n\n**O que dificulta:** o vocabulário (\"austeridade\", \"ignomínia\", \"ancestres\") e o repertório histórico exigido. C atrai porque o texto cita literatura duas vezes. Isso explica a dificuldade alta.\n\n**Dados do INEP:** habilidade H15 de Linguagens; dificuldade dificílima (nota equivalente 707).",
        "Mostre a pintura *Tiradentes esquartejado*, de Pedro Américo, e leia o trecho. Peça que a turma compare: como a pintura e o conto tratam o mesmo fato? Um com solenidade trágica, o outro com humor macabro.",
        "Ouro Preto, antiga Vila Rica, é Patrimônio Mundial da UNESCO. A Praça Tiradentes fica onde, segundo a tradição, a cabeça do inconfidente foi exposta em 1792.",
        recp("inconfidencia", "tiradentes"),
        fontes(29)),
    "30": mc(
        "No romance *Sombras de reis barbudos*, de José J. Veiga, um menino narra como a **Companhia** baixa proibições na cidade: umas **absurdas** (não cuspir para cima, não tapar o sol com peneira), outras irritantes (não pular muro). Além de castigos rigorosos, manda pôr **cacos de vidro** nos muros. O pai explica: a Companhia não admite **nenhuma brecha**; quem conseguisse pular \"era apanhado pela proibição, **nhoc**\" (e faz o gesto de torcer o pescoço de um frango).\n\nA pergunta: que traço do momento político dos anos 1970 o texto representa?",
        "Proibições sem sentido, castigos duros, vigilância total, ameaça de violência (\"nhoc\"): tudo serve para que as pessoas tenham **medo** e obedeçam, até nas coisas mais banais do dia a dia. É o **culto ao medo, infiltrado no cotidiano**, um retrato alegórico da ditadura militar. Resposta **A**.",
        {"B": "Não há dúvida sobre se as informações são verdadeiras. As proibições são claras; o problema é o controle.",
         "C": "O romance tem elementos estranhos e fantásticos, mas o que o trecho mostra é o controle opressor, não um clima de sonho.",
         "D": "\"Companhia\" lembra empresa, mas ela não incentiva o desenvolvimento econômico: proíbe e pune. Funciona como um poder autoritário.",
         "E": "Os meninos pulam muros, mas as proibições valem para \"quase todo mundo\". Não há uma política para isolar crianças."},
        "Em alegorias políticas, troque o nome da instituição ficcional (a \"Companhia\") por \"governo\" e releia. O que ela faz com a população revela o momento histórico.",
        [rec("desc30", "correta", "Descomplica"), rec("obj", "analise", "Curso Objetivo"), rec("pol30", "D", "Poliedro")],
        [cl(LP, LIT, ARTIC, "Alegoria da ditadura em Sombras de reis barbudos"),
         cl(HIS, "História: períodos e historiografia (complemento)", "Ditadura militar (1964-1985)", "Proibições e medo como forma de controle social")],
        "**Objetivo:** relacionar a narrativa ficcional ao contexto político de sua produção.\n\n**O que facilita:** o enunciado já informa o momento (anos 1970) e o gesto do pai é explícito.\n\n**O que dificulta:** a palavra \"Companhia\" pode puxar para D; o caráter fantástico do romance, para C.\n\n**Dados do INEP:** habilidade H15 de Linguagens; dificuldade fácil (nota equivalente 545).",
        "Peça que a turma liste as proibições do trecho e classifique-as em \"absurdas\" e \"razoáveis\". Discuta: para que serve proibir até o absurdo? Relacione com o AI-5 (1968) e a censura.",
        "A literatura do realismo fantástico ou alegórico foi uma das formas de escritores brasileiros tratarem da ditadura sob censura. O tema volta ao debate público em datas como os 60 anos do golpe de 1964, lembrados em 2024.",
        recp("desc30", "obj"),
        fontes(30)),
    "31": mc(
        "No poema \"Migalhas\", de Ana Martins Marques, o eu lírico diz que, entre a toalha branca e um bule de café, seria **inapropriado** dizer \"eu não te amo mais\". Seria preciso algo **mais solene**: um jardim japonês, uma noite de tempestade, uma praia de pedras para chorar, uma janela para o abismo. **No entanto**, a outra pessoa apenas **abaixa os olhos e recolhe as migalhas de pão** da mesa posta para dois.\n\nA pergunta: como o poema ajusta a tradição lírica à visão contemporânea?",
        "A tradição lírica ligava o fim de um amor a cenários grandiosos e dramáticos (tempestade, abismo), e o poema lembra esses cenários. Mas o fim acontece na cena mais comum possível: café da manhã, alguém juntando migalhas. A dor é **diluída na banalidade** do cotidiano. Resposta **C**.",
        {"A": "Não há convite para o outro agir. A pessoa amada só abaixa os olhos, em silêncio.",
         "B": "O poema não diz que o amor romântico não vale a pena. Fala de **como** ele acaba.",
         "D": "Não há paz. O gesto de recolher migalhas mostra contenção, não reconciliação.",
         "E": "É o contrário: o poema lista os espaços idealizados e mostra que o fim **não** acontece neles."},
        "Repare no **\"No entanto\"**: ele separa o que seria esperado (a lista de cenários solenes) do que de fato acontece (as migalhas). Em poemas assim, a resposta está no que vem depois do contraste.",
        [rec("desc31", "correta", "Descomplica"), rec("obj", "A", "Curso Objetivo"), rec("pol31", "analise", "Poliedro")],
        [cl(LP, LIT, GEN, "Lirismo amoroso contemporâneo: o fim do amor no cotidiano"),
         cl(LP, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Diálogo com a tradição lírica romântica")],
        "**Objetivo:** reconhecer como um poema contemporâneo retoma e transforma a tradição lírica.\n\n**O que facilita:** o contraste marcado por \"No entanto\".\n\n**O que dificulta:** a expressão \"diluir em banalidade\" pode soar negativa e afastar o aluno; E inverte a lógica do poema e atrai quem lê só a lista de lugares.\n\n**Dados do INEP:** habilidade H16 de Linguagens; dificuldade difícil (nota equivalente 629).",
        "Compare o poema com um soneto romântico de despedida (por exemplo, de Álvares de Azevedo). Peça que a turma liste os cenários de cada um e discuta o que muda na forma de falar de amor.",
        "Ana Martins Marques é uma das poetas brasileiras contemporâneas mais lidas e premiadas; *A vida submarina* (2021) reúne seus primeiros livros. Poemas curtos sobre o cotidiano circulam muito nas redes sociais.",
        recp("desc31", "obj"),
        fontes(31)),
    "32": mc(
        "A reportagem descreve o pôr do sol na praia do Jacaré, em Cabedelo (PB). Enquanto o sol desce, o saxofonista **Jurandy do Sax** toca o **Bolero**, do compositor erudito francês **Maurice Ravel**. Depois, **Asa branca**, de **Luiz Gonzaga**, e **Meu sublime torrão**, de Genival Macedo, espécie de hino não oficial da Paraíba.\n\nA pergunta: o que caracteriza o repertório de Jurandy?",
        "No mesmo fim de tarde convivem música **erudita europeia** (Ravel), **baião nordestino** (Luiz Gonzaga) e uma canção **regional paraibana**. São referências estéticas que parecem distantes, mas são tocadas lado a lado, sem hierarquia. É a **inter-relação de referenciais estéticos aparentemente distanciados**. Resposta **A**.",
        {"B": "A serenidade vem do cenário (pôr do sol), não das mensagens das músicas. *Asa branca*, por exemplo, fala de seca e de partida.",
         "C": "Ravel abre o repertório, mas divide o espaço com Luiz Gonzaga e uma canção regional. Não há consagração do erudito sobre o popular.",
         "D": "O espetáculo pode atrair turistas, mas a pergunta é sobre o **repertório**, não sobre o efeito para a cidade.",
         "E": "É o contrário: não há divisão hierárquica, as músicas se misturam."},
        "Quando a pergunta é sobre um **repertório**, olhe para **de onde vem** cada obra (erudita/popular, estrangeira/regional). A mistura costuma ser o ponto.",
        [rec("bolero", "correta"), rec("desc32", "C", "Descomplica"), rec("obj", "analise", "Curso Objetivo")],
        [cl(ART, ARTE, "Música", "Repertório que une erudito (Ravel) e popular (Luiz Gonzaga)"),
         cl(ART, ARTE, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Diálogo entre referências musicais distantes")],
        "**Objetivo:** reconhecer o diálogo entre tradições musicais distintas numa prática cultural.\n\n**O que facilita:** os três nomes de músicas e compositores dados no texto.\n\n**O que dificulta:** reconhecer Ravel como compositor erudito e Luiz Gonzaga como popular exige repertório; o cenário do pôr do sol puxa para B e D.\n\n**Dados do INEP:** habilidade H14 de Linguagens; dificuldade difícil (nota equivalente 617).",
        "Toque trechos do *Bolero* e de *Asa branca*. Peça que a turma compare instrumentos, ritmo e origem. Discuta: por que a mistura funciona naquele lugar? Que outras misturas entre erudito e popular eles conhecem (orquestras que tocam funk, sertanejo sinfônico)?",
        "O *Bolero*, composto em 1928, é famoso pelo ritmo que se repete do início ao fim, num crescendo contínuo. O pôr do sol ao som do saxofone virou atração turística da Grande João Pessoa.",
        recp("bolero"),
        fontes(32)),
    "33": mc(
        "- **Texto I**: a pintura *Eternos caminhantes* (1919), de **Lasar Segall**: rostos alongados e deformados, olhos fechados, cores fortes, figuras amontoadas.\n- **Texto II**: em 1933 a obra entrou nas exposições de **Arte Degenerada** promovidas por nazistas, e em 1937 foi **confiscada** pelo Ministério da Propaganda alemão.\n\nA pergunta: por que o regime nazista considerou a obra \"degenerada\"?",
        "O nazismo defendia uma arte que exaltasse um ideal de corpo \"perfeito\", harmônico e heroico, ligado à propaganda do regime. A pintura de Segall é **expressionista**: deforma os corpos para mostrar dor e angústia de pessoas errantes. Essa estética foi vista como **inconveniente para o ideário político** nazista. Resposta **A**.",
        {"B": "A obra não foi feita por grupos de oposição organizados. O critério nazista era estético-ideológico: rejeitava a arte moderna em geral.",
         "C": "Os corpos não estão representados \"em parte\"; estão **deformados**. E o motivo da perseguição não era mostrar pedaços do corpo, e sim fugir do padrão que o regime queria.",
         "D": "É o contrário: a obra se afastava do \"imaginário germânico\" que o nazismo queria impor.",
         "E": "Não era um motivo de perseguição. O regime não queria debate sobre o papel da arte."},
        "Em questões sobre arte e regimes totalitários, lembre: esses regimes perseguem a arte que **não serve à sua propaganda**. A pergunta é sempre: o que essa obra mostra que o regime não queria ver?",
        [rec("arte_degenerada", "correta"), rec("expressionismo", "C"), rec("desc33", "analise", "Descomplica")],
        [cl(ART, ARTE, "Artes Visuais", "Lasar Segall e a perseguição nazista à arte moderna"),
         cl(HIS, "Formas de organização social, movimentos sociais, pensamento político e ação do Estado", "Os sistemas totalitários na Europa do século XX", "Arte Degenerada: censura estética no nazismo")],
        "**Objetivo:** relacionar uma obra de arte à recepção política que ela teve num regime totalitário.\n\n**O que facilita:** o Texto II dá o contexto (nazismo, confisco).\n\n**O que dificulta:** o aluno precisa saber que o nazismo perseguia a arte moderna por razões estéticas e ideológicas; a alternativa A é escrita de modo abstrato (\"estética tida como inconveniente\"). B e C atraem quem pensa em oposição política direta ou em detalhes da imagem. Isso explica o desempenho baixo.\n\n**Dados do INEP:** habilidade H13 de Linguagens; dificuldade dificílima (nota equivalente 680).",
        "Mostre lado a lado *Eternos caminhantes* e uma obra da arte oficial nazista (corpos idealizados). Peça que a turma descreva as diferenças e explique por que uma foi exaltada e a outra perseguida. Visite virtualmente o acervo do Museu Lasar Segall.",
        "Segall, judeu nascido em Vilna (atual Lituânia), viveu no Brasil a partir dos anos 1920. A exposição \"Arte degenerada\" foi aberta em Munique em julho de 1937 com centenas de obras confiscadas de museus alemães, e o tema da restituição de obras saqueadas pelo nazismo segue em discussão.",
        recp("arte_degenerada", "arte_nazista", "expressionismo"),
        fontes(33)),
    "34": mc(
        "- **Texto I**: no início do espetáculo *Gira* (Grupo Corpo), sete bailarinas, de olhos fechados, com o tronco oscilando, sugerem um **transe**. Mas \"**engana-se quem pensa que vai assistir a uma representação mimética dos cultos afro-brasileiros**\".\n- **Texto II**: foto do espetáculo, com bailarinos de saias brancas e torso nu, em movimentos curvados.\n\nA pergunta: no diálogo com as religiões afro-brasileiras, o que a dança exprime?",
        "O espetáculo se inspira nos rituais (transe, roupas brancas, giros), mas o próprio texto avisa: **não é cópia** (\"representação mimética\") dos cultos. É uma companhia de dança profissional, num palco de teatro, **recriando artisticamente** práticas religiosas populares. Resposta **C**: **reelaboração estética erudita de práticas religiosas populares**.",
        {"A": "Não há crítica ao balé clássico no texto nem na imagem.",
         "B": "As religiões afro-brasileiras **existem** e são praticadas hoje. Não são rituais extintos.",
         "D": "Não há ironia. A dança trata o sagrado com seriedade, transformando-o em linguagem artística.",
         "E": "Não há oposição entre tradição e efemeridade. O \"caráter volátil\" citado no texto se refere ao clima da cena."},
        "Fique atento a frases como \"engana-se quem pensa que...\": elas dizem o que a obra **não** é e ajudam a eliminar alternativas (aqui, a de cópia ou representação literal).",
        [rec("pederneiras", "correta"), rec("obj", "B", "Curso Objetivo"), rec("pol34", "analise", "Poliedro")],
        [cl(ART, ARTE, "Dança", "Grupo Corpo: reelaboração artística de rituais afro-brasileiros"),
         cl(ART, ARTE, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Diálogo entre dança cênica e religiões de matriz africana")],
        "**Objetivo:** reconhecer a relação entre dança cênica (erudita) e práticas culturais populares.\n\n**O que facilita:** a frase \"engana-se quem pensa que vai assistir a uma representação mimética\".\n\n**O que dificulta:** o vocabulário (\"mimética\", \"reelaboração estética erudita\") e B, que trata as religiões como extintas.\n\n**Dados do INEP:** habilidade H14 de Linguagens; dificuldade difícil (nota equivalente 657).",
        "Mostre trechos de *Gira* e de uma gira de umbanda documentada (com respeito e contexto). Peça que a turma aponte semelhanças e diferenças de movimento, figurino e finalidade. Trabalhe o respeito às religiões de matriz africana e o combate à intolerância religiosa.",
        "Casos de intolerância religiosa contra terreiros de umbanda e candomblé seguem sendo registrados no Brasil. Obras artísticas inspiradas nessas tradições ajudam a dar visibilidade e respeito a elas.",
        recp("pederneiras", "obj"),
        fontes(34)),
    "35": mc(
        "O texto fala do **esporte eletrônico**: um mercado que cresce mais rápido que a economia mundial; mais de 64% dos brasileiros que jogam videogame já ouviram falar dele; o público praticante subiu de 44,7% para 55,4% em um ano; o Brasil está entre os três países com mais espectadores, com crescimento de 20% na audiência em 2020; e o **Comitê Olímpico Internacional** deu o primeiro passo para um **evento olímpico oficial** de jogos eletrônicos.\n\nA pergunta: o que o contexto apresentado demonstra?",
        "Todos os dados apontam na mesma direção: mais praticantes, mais público, reconhecimento do COI. É um cenário de **condições favoráveis à expansão** dessa modalidade. Resposta **A**.",
        {"B": "A dedicação dos *gamers* é citada como **um** dos fatores do reconhecimento, mas o texto não fala de jogadores promovendo a prática.",
         "C": "Marketing não é mencionado. Os dados são de público e de mercado, não de campanhas publicitárias.",
         "D": "As desenvolvedoras aparecem como parceiras do COI, mas o texto não diz que elas são favorecidas.",
         "E": "A audiência cresceu, mas o texto não fala de televisão."},
        "Quando todos os números de um texto apontam para **crescimento**, a resposta tende a ser a mais geral sobre esse crescimento, e não a que pega um detalhe isolado.",
        [rec("esports", "correta"), rec("desc35", "analise", "Descomplica"), rec("pol35", "B", "Poliedro")],
        [cl(EF, "Estudo das práticas corporais", "o esporte", "Esporte eletrônico: expansão e reconhecimento olímpico"),
         cl(EF, "Estudo das práticas corporais", "os jogos", "Jogos eletrônicos como prática esportiva")],
        "**Objetivo:** interpretar dados sobre uma prática esportiva emergente.\n\n**O que facilita:** os números de crescimento são explícitos.\n\n**O que dificulta:** quase nada; os distratores se apoiam em palavras soltas do texto (\"gamers\", \"desenvolvedoras\", \"audiência\").\n\n**Dados do INEP:** habilidade H11 de Linguagens; dificuldade facílima (nota equivalente 470).",
        "Promova um debate: esporte eletrônico é esporte? Peça que um grupo defenda e outro conteste, usando critérios como regras, competição, preparo físico e mental, federações.",
        "O COI tem dado passos para incluir jogos eletrônicos no movimento olímpico, e o tema segue em debate. Se o *e-sport* é ou não \"esporte de verdade\" continua sendo uma discussão aberta.",
        recp("esports"),
        fontes(35)),
}

salvar(PROVA, F)
