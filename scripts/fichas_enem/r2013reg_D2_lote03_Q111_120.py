#!/usr/bin/env python3
"""ENEM 2013, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 111 a 120 (Linguagens)."""
from base import cl, mc, salvar
from r2013reg_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas nesta sessão (firecrawl, 21/12/2026): em todas a letra publicada aparece
# e coincide com o gabarito oficial do banco. Endereços copiados de docs/status/listas/descomplica_2013_D2.txt.
registrar("111", "diversas-formas-de-danca-sao-demonstracoes/")
registrar("112", "no-fragmento-opta-se-por-uma-construcao-linguistica/")
registrar("113", "os-diferentes-generos-textuais-desempenham-funcoes/")
registrar("114", "pertencentes-ao-patrimonio-cultural-brasileiro-carta/")
registrar("115", "no-discurso-reporter-repeticao-causa/")
registrar("116", "coerente-com-proposta-parnasiana-de-cuidado-formal/")
registrar("117", "mesmo-tendo-trajetoria-movimento-interrompida-com/")
registrar("118", "o-autor-utiliza-marcas-linguisticas-que-dao-ao-texto/")
registrar("119", "nessa-charge-o-recurso-morfossintatico-que-colabora/")
registrar("120", "pelas-caracteristicas-da-linguagem-visual-e-pelas-escolhas/")

EF = "Educação Física"
ARTES = "Artes"
LIT = "Estudo do texto literário"
REPR = "representação literária: natureza, função, organização e estrutura do texto literário"
ARTIC = ("articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado "
         "ao momento de sua produção")
GENEROS = ("associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros "
           "(épico/narrativo, lírico e dramático) e formas diversas")
PATRIM = "produção de textos literários, sua recepção e a constituição do patrimônio literário nacional"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
CONTEXTO = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
            "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
GRA = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"
COR = "Estudo das práticas corporais"
PRT = "Produção e recepção de textos artísticos"

F = {
    "111": mc(
        "Verbete de L. C. Cascudo (Dicionário do folclore brasileiro, 1976). A quadrilha, própria dos festejos juninos, nasceu como dança aristocrática dos salões franceses e se espalhou pela Europa. No Brasil, chegou como dança de salão e foi apropriada e adaptada pelo gosto popular. Precisa de um mestre \"marcante\" ou \"marcador\", que comanda as figurações com marcações como \"Tour\", \"En avant\", \"Balancê\", \"Caminho da roça\", \"Olha a chuva\", \"Garranchê\". No Rio de Janeiro urbano, surgem novas figurações, o francês aportuguesado desaparece, as gravações substituem a música ao vivo e aparecem os festivais de competição promovidos por órgãos de turismo.\n\nA pergunta: entre as danças que mostram a diversidade cultural do país, a quadrilha é considerada folclórica por quê?",
        "O texto mostra que a quadrilha foi **apropriada e adaptada pelo gosto popular** e que muda conforme o lugar (no Rio urbano ela ganha outras figurações e vira competição). Ela é folclórica porque expressa **as tradições e os costumes de povos ou regiões distintas de uma mesma nação**. Resposta **B**.",
        {"A": "A quadrilha está ligada às festas juninas, mas o texto não fala de atributos divinos ou religiosos como sua característica principal.",
         "C": "O caráter de espetáculo e competição aparece só no Rio urbano, como transformação; não é o que a torna folclórica.",
         "D": "O texto não fala de vestuário.",
         "E": "Acontecer em salões foi a origem aristocrática da dança; o que a faz folclórica é a apropriação popular."},
        "O que o texto diz que o \"gosto popular\" fez com a quadrilha quando ela chegou ao Brasil?",
        recs("111"),
        [cl(EF, COR, "a dança", "Quadrilha junina como dança folclórica"),
         cl(EF, COR, "o corpo no mundo dos símbolos e como produção da cultura", "Apropriação popular de uma dança de salão")],
        prof("111",
             "reconhecer a quadrilha como manifestação folclórica ligada às tradições de diferentes regiões do Brasil.",
             "o texto diz que a dança foi \"apropriada e adaptada pelo gosto popular\", o que leva à ideia de tradição.",
             "as alternativas C e E usam informações do texto (competição, salões) que descrevem a origem ou as transformações, não o caráter folclórico.",
             "A H9 pede reconhecer as manifestações corporais de movimento como originárias de necessidades cotidianas de um grupo social: a quadrilha foi adaptada pelos grupos populares às suas festas e costumes."),
        "Peça que os alunos listem as marcações de quadrilha que conhecem e descubram de que palavras francesas algumas vieram (\"balancê\", \"anavantu\").",
        "As matrizes tradicionais do forró, música muito presente nas festas juninas, foram registradas pelo Iphan como Patrimônio Cultural do Brasil em 2021.",
        recsp("111"),
        fontes("111")),
    "112": mc(
        "Texto \"Jogar limpo\" (revista Língua Portuguesa, 2011). Argumentar não é ganhar uma discussão a qualquer preço; convencer é uma alternativa a ganhar no grito ou na violência física, \"ou não física. Não física, dois pontos.\" Seguem exemplos: um político que mente pode cativar eleitores; uma publicidade que joga baixo pode levar multidões a consumir um produto danoso; há manipulações psicológicas não só na religião. O texto conclui que argumentar é matéria da vida cotidiana, que tenta convencer sem ser mero cálculo manipulativo.\n\nA pergunta: no fragmento, o autor escreve por extenso o sinal de pontuação (\"Não física, dois pontos\"). Nesse contexto, essa escolha faz o quê?",
        "Os dois-pontos costumam anunciar uma explicação ou uma lista. Ao escrevê-los por extenso, o autor chama atenção para o que vem depois e introduz os **exemplos de violência não física**: o político que mente, a publicidade que joga baixo, as manipulações psicológicas. É **um recurso estilístico que promove a sequenciação de ideias, introduzindo apostos exemplificativos**. Resposta **C**.",
        {"A": "Escrever \"dois pontos\" não reforça nenhuma metáfora; o texto fala de argumentação de forma direta.",
         "B": "Embora fale de um sinal de pontuação, a expressão não serve para analisar a estrutura do enunciado; ela anuncia os exemplos.",
         "D": "Não há linguagem conotativa (figurada) nesse recurso; o uso é denotativo.",
         "E": "O recurso não prejudica a sequência: logo depois vêm os exemplos que desenvolvem a ideia."},
        "O que vem logo depois de \"Não física, dois pontos\"? Que função os dois-pontos normalmente têm?",
        recs("112"),
        [cl(POR, GRA, "Sintaxe e pontuação", "Dois-pontos e aposto exemplificativo"),
         cl(POR, ARG, "organização e progressão textual", "Introdução de exemplos na argumentação")],
        prof("112",
             "reconhecer a função de um sinal de pontuação, aqui escrito por extenso, na progressão do texto.",
             "basta ler as frases seguintes para ver que são exemplos de violência não física.",
             "as alternativas usam termos técnicos (metalinguagem, conotação, aposto) que exigem domínio de nomenclatura; a B atrai porque o texto fala de um sinal gráfico.",
             "A H18 pede identificar os elementos que concorrem para a progressão temática e para a organização de textos: os dois-pontos por extenso anunciam os exemplos que fazem o texto avançar."),
        "Peça que os alunos reescrevam o trecho usando o sinal (:) e comparem: o que se perde e o que se ganha ao escrever \"dois pontos\" por extenso?",
        "O debate sobre notícias falsas nas redes sociais retoma a diferença entre argumentar e manipular.",
        recsp("112"),
        fontes("112")),
    "113": mc(
        "Poema \"A diva\", de Adélia Prado (Oráculos de maio, 1999): \"Vamos ao teatro, Maria José? / Quem me dera, / desmanchei em rosca quinze kilos de farinha, / tou podre. Outro dia a gente vamos. / Falou meio triste, culpada, / e um pouco alegre por recusar com orgulho. / TEATRO! Disse no espelho. / TEATRO! Mais alto, desgrenhada. / TEATRO! E os cacos voaram / sem nenhum aplauso. / Perfeita.\"\n\nA pergunta: os gêneros textuais têm funções sociais reconhecidas pelo leitor. Assim, o que o texto \"A diva\" faz?",
        "O poema começa com uma cena comum (o convite recusado por cansaço) e termina de forma inesperada: sozinha diante do espelho, Maria José grita \"TEATRO!\", quebra o espelho e faz sua própria cena, \"perfeita\", sem plateia. Essa virada e a força das imagens produzem um **efeito poético que surpreende o leitor**. Resposta **B**.",
        {"A": "É um texto literário; não há indicação de que narre um fato real.",
         "C": "Maria José não é atriz profissional; ela faz roscas e encena sozinha diante do espelho.",
         "D": "Ela não é apresentada como sonhadora: está cansada do trabalho e expressa uma frustração.",
         "E": "O poema não defende nenhuma opinião sobre o teatro."},
        "Que cena acontece depois que Maria José recusa o convite? Por que o poema chama essa cena de \"Perfeita\"?",
        recs("113"),
        [cl(POR, LIT, REPR, "Poema narrativo e efeito de surpresa"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Reconhecer o gênero poema e sua função")],
        prof("113",
             "reconhecer a função estética de um poema que parte de uma cena do cotidiano.",
             "as alternativas erradas descrevem funções de outros gêneros (relato, notícia, artigo), que se descartam logo quando o texto é identificado como poema.",
             "o poema exige perceber a virada da cena final e o sentido irônico do título e da última palavra.",
             "A H3 pede relacionar informações geradas nos sistemas de comunicação e informação, considerando a função social desses sistemas: o aluno reconhece que o texto é um poema e que sua função é estética, provocando efeito no leitor."),
        "Peça que os alunos leiam o poema em voz alta, marcando a mudança de tom entre a primeira parte (conversa) e a segunda (\"TEATRO!\").",
        "Poemas que partem de cenas do cotidiano, como o de Adélia Prado, aparecem com frequência nas provas de Linguagens.",
        recsp("113"),
        fontes("113")),
    "114": mc(
        "Texto I: trecho da carta de Pero Vaz de Caminha. Na praia apareceram oito ou dez indígenas, depois muitos mais (talvez quatrocentos ou quatrocentos e cinquenta); alguns traziam arcos e flechas, que trocaram por carapuças ou qualquer coisa; andavam \"tão bem-dispostos, tão bem feitos e galantes com suas tinturas que muito agradavam\". Texto II: a tela \"O descobrimento do Brasil\", de Candido Portinari (1956). Em primeiro plano, indígenas com o corpo pintado, alguns segurando lanças ou bastões, um deles apontando, olham para o mar, onde se veem velas de navios.\n\nA pergunta: a carta e a tela retratam a chegada dos portugueses. O que se constata da leitura dos dois textos?",
        "A carta é um **testemunho histórico-político**: o narrador é português e descreve os indígenas pelo olhar do colonizador (como \"bem-dispostos\" e \"galantes\", que \"muito agradavam\"). Já a tela de Portinari põe **em primeiro plano os nativos**, de pé, armados, um deles apontando para os navios: a cena mostra a **inquietação** deles. Resposta **C**.",
        {"A": "A carta tem valor de documento histórico; não se preocupa apenas com a estética literária.",
         "B": "A pintura é moderna (1956), não é uma afirmação da arte acadêmica.",
         "D": "As duas obras não têm a mesma função: uma é relato de viagem para o rei, a outra é obra de arte moderna.",
         "E": "Foram produzidas com mais de quatro séculos de diferença (1500 e 1956)."},
        "Quem escreve a carta, e de que ponto de vista? Na tela, quem está em primeiro plano e o que essas figuras estão fazendo?",
        recs("114"),
        [cl(ARTES, PRT, "Artes Visuais", "Pintura de Portinari e o ponto de vista indígena"),
         cl(POR, LIT, "relações entre literatura, outras artes e outros saberes", "Carta de Caminha e pintura em diálogo")],
        prof("114",
             "comparar dois registros de um mesmo fato histórico, de épocas e linguagens diferentes.",
             "as datas (1500 e 1956) e a posição das figuras na tela ajudam a eliminar D e E.",
             "o aluno precisa ler a imagem (quem está em primeiro plano, que gestos fazem) e reconhecer o ponto de vista do colonizador na carta.",
             "A H14 pede reconhecer o valor da diversidade artística e das inter-relações de elementos que se apresentam nas manifestações de vários grupos sociais e étnicos: a carta e a tela mostram o mesmo encontro a partir de olhares diferentes."),
        "Peça que os alunos escrevam um pequeno relato da chegada dos portugueses do ponto de vista de um dos indígenas da tela e comparem com a carta.",
        "Os painéis \"Guerra e Paz\", de Portinari, foram um presente do governo brasileiro às Nações Unidas e ficam na sede da ONU, em Nova York.",
        recsp("114"),
        fontes("114")),
    "115": mc(
        "Fragmento da peça \"Querô\", de Plínio Marcos. O delegado manda \"descer\" o menino para arrancar informações; Sarará avisa que ele é menor, e o delegado diz para ir \"com jeito\" e depois entregar ao juiz. A luz passa para o repórter, que fala ao público: \"E o Querô foi espremido, empilhado, esmagado de corpo e alma num cubículo imundo, com outros meninos. Meninos todos espremidos, empilhados, esmagados de corpo e alma, alucinados pelos seus desesperos, cegados por muitas aflições. Muitos meninos, com seus desesperos e seus ódios, empilhados, espremidos, esmagados de corpo e alma no imundo cubículo do reformatório. E foi lá que o Querô cresceu.\"\n\nA pergunta: no discurso do repórter, a repetição intensifica o sentido e constrói a ideia de quê?",
        "Os verbos repetidos (\"espremido, empilhado, esmagado de corpo e alma\") mostram uma **opressão física e moral** (\"de corpo e alma\"), e o texto diz que os meninos ficam com \"seus desesperos e seus ódios\": a opressão **gera rancor**. Resposta **A**.",
        {"B": "Há repressão policial, mas os meninos não ficam apáticos: o texto fala em desespero e ódio.",
         "C": "Não há polêmica judicial ou na mídia; o repórter descreve as condições do reformatório.",
         "D": "O texto não discute uma concepção educacional, e o que os meninos sentem é ódio, não comoção.",
         "E": "A fala do repórter é crítica, mas o sentimento dos meninos vem da opressão que sofrem, não de informação jornalística."},
        "Que palavras se repetem na fala do repórter? E que sentimentos o texto diz que os meninos têm?",
        recs("115"),
        [cl(POR, LIT, ARTIC, "Repetição e denúncia social no teatro"),
         cl(POR, LIT, GENEROS, "Texto dramático: rubrica e fala ao público")],
        prof("115",
             "interpretar o efeito da repetição num texto dramático de denúncia social.",
             "as palavras \"ódios\" e \"de corpo e alma\" levam diretamente às duas partes da alternativa A.",
             "todas as alternativas combinam um tipo de pressão e um sentimento; é preciso conferir as duas metades com o texto.",
             "A H16 pede relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário: a repetição é o procedimento que intensifica a denúncia da violência contra os meninos."),
        "Leia o trecho em voz alta com a turma, primeiro sem as repetições e depois com elas, e discuta a diferença de efeito.",
        "O Estatuto da Criança e do Adolescente prevê medidas socioeducativas para adolescentes que cometem atos infracionais, sendo a internação reservada aos casos mais graves.",
        recsp("115"),
        fontes("115")),
    "116": mc(
        "Soneto \"Mal secreto\", de Raimundo Correia (Parnasianismo). O eu lírico imagina: se a cólera, a dor e tudo o que devora o coração aparecessem no rosto, e se fosse possível ver o espírito que chora \"através da máscara da face\", quanta gente que hoje causa inveja causaria piedade. \"Quanta gente que ri, talvez, consigo / Guarda um atroz, recôndito inimigo\"; \"Quanta gente que ri, talvez existe, / Cuja ventura única consiste / Em parecer aos outros venturosa!\"\n\nA pergunta: na concepção do eu lírico, o julgamento social das emoções do indivíduo revela o quê?",
        "O poema diz que muitas pessoas escondem a dor atrás da \"máscara da face\" e que a única felicidade de algumas é **parecer felizes aos outros**. Para ser aceito e invejado, o indivíduo **age de forma dissimulada**, fingindo alegria. Resposta **A**.",
        {"B": "O poema fala de dor escondida, não compartilhada com um grupo.",
         "C": "O poema não trata de perdão nem de aceitação das diferenças.",
         "D": "A piedade aparece como hipótese (se a dor fosse visível), não como instinto de solidariedade que guia as pessoas.",
         "E": "O poema mostra a dor disfarçada de alegria, mas não a julga nociva ao convívio social."},
        "O que é a \"máscara da face\" no poema? Por que as pessoas a usariam?",
        recs("116"),
        [cl(POR, LIT, PATRIM, "Parnasianismo: Raimundo Correia"),
         cl(POR, LIT, REPR, "Soneto e reflexão sobre aparência e sentimento")],
        prof("116",
             "interpretar a reflexão de um soneto parnasiano sobre a diferença entre aparência e sentimento.",
             "os versos finais (\"Cuja ventura única consiste / Em parecer aos outros venturosa\") resumem a ideia.",
             "o vocabulário (\"punge\", \"recôndito\", \"ventura\") e a sintaxe com orações condicionais longas exigem leitura atenta.",
             "A H17 pede reconhecer a presença de valores sociais e humanos atualizáveis e permanentes no patrimônio literário nacional: a ideia de esconder a dor para parecer feliz continua atual."),
        "Proponha uma comparação entre o soneto e as fotos sempre felizes das redes sociais: o que o poema diria delas?",
        "A pressão para parecer feliz nas redes sociais é tema frequente de debates sobre saúde mental dos jovens.",
        recsp("116"),
        fontes("116")),
    "117": mc(
        "Texto de J. R. Tinhorão (1986): mesmo com a prisão de seus dois líderes, o tropicalismo cumpriu seu papel de vanguarda na música popular; a partir dos anos 1970, em vez do produto musical de exportação prometido pelos baianos, instituiu-se nos meios de comunicação e na indústria do lazer \"uma nova era musical\".\n\nA pergunta: essa nova era evidencia um gênero que incorporou a cultura de massa e se adequou à realidade brasileira. Que trecho de letra o representa?",
        "A nova era dos anos 1970, ligada aos meios de comunicação e à indústria do lazer, é a do rock e do pop brasileiros, que incorporaram a cultura de massa. O trecho de \"Ovelha negra\", de Rita Lee, com o \"Baby Baby\" em inglês e a linguagem do rock em português, representa esse gênero. Resposta **D**.",
        {"A": "\"As pastorinhas\", de Noel Rosa e João de Barro, é uma marchinha de carnaval de época anterior.",
         "B": "\"A noite do meu bem\", de Dolores Duran, é um samba-canção, gênero anterior ao tropicalismo.",
         "C": "\"No rancho fundo\" é uma canção de temática rural de época anterior.",
         "E": "\"Chega de saudade\" é um marco da bossa nova, movimento anterior ao tropicalismo."},
        "O texto fala de uma era que começa nos anos 1970, ligada à indústria do lazer. Qual dos trechos mistura inglês e português no estilo do rock?",
        recs("117"),
        [cl(ARTES, PRT, "Música", "Tropicalismo e a música de massa dos anos 1970"),
         cl(ARTES, PRT, "Conteúdos estruturantes das linguagens artísticas", "Gêneros da música popular brasileira")],
        prof("117",
             "relacionar um texto de história da música a um gênero da música popular brasileira.",
             "o \"Baby Baby\" em inglês destaca o trecho de Rita Lee dos demais.",
             "a questão exige repertório: reconhecer marchinha, samba-canção e bossa nova como gêneros de épocas anteriores aos anos 1970.",
             "A H13 pede analisar as diversas produções artísticas como meio de explicar diferentes culturas, padrões de beleza e preconceitos: a canção de Rita Lee mostra como a cultura de massa e o rock foram adaptados à realidade brasileira."),
        "Monte uma linha do tempo com a turma: marchinha, samba-canção, bossa nova, tropicalismo e rock brasileiro, com um trecho de música de cada.",
        "Plataformas de streaming tornaram-se o principal meio de circulação da música, inclusive da música popular brasileira de várias épocas.",
        recsp("117"),
        fontes("117")),
    "118": mc(
        "Reportagem de R. Andreucci (Caros Amigos, 2011) sobre Afonsinho, primeiro jogador brasileiro a conquistar o passe livre. Em 1972, Pelé, que estava se aposentando pela primeira vez, disse: \"Homem livre no futebol só conheço um: o Afonsinho.\" O texto comenta que, apesar da chacota da mídia e dos torcedores, \"o Atleta do Século acertou. E provavelmente acertaria novamente hoje.\"\n\nA pergunta: o autor usa marcas que dão caráter informal ao texto. Qual delas aparece?",
        "\"Pra valer\" é uma expressão da fala do dia a dia: \"pra\" é a forma coloquial de \"para\", e \"pra valer\" significa \"de verdade\". Resposta **D**: \"Pelé estava se aposentando pra valer pela primeira vez\".",
        {"A": "\"O Atleta do Século acertou\" está na norma padrão; \"Atleta do Século\" é um título dado a Pelé, não uma marca informal.",
         "B": "\"Titubear\" (hesitar) é uma palavra do registro formal.",
         "C": "A frase segue a norma padrão.",
         "E": "Começar uma frase com \"Pela\" é um recurso de estilo, mas o vocabulário e a construção são formais."},
        "Qual das frases tem uma palavra que você usaria conversando, mas escreveria de outro jeito numa prova?",
        recs("118"),
        [cl(POR, ALP, CONTEXTO, "Marcas de informalidade na reportagem"),
         cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Registro e aproximação do leitor")],
        prof("118",
             "identificar marcas do registro informal num texto jornalístico.",
             "\"pra\" é uma marca de oralidade muito conhecida dos alunos.",
             "as expressões \"Rei\" e \"Atleta do Século\" podem parecer informais por serem apelidos, mas não são marcas de registro.",
             "A H25 pede identificar, em textos de diferentes gêneros, as marcas linguísticas que singularizam as variedades linguísticas sociais, regionais e de registro: \"pra valer\" é marca do registro informal."),
        "Peça que os alunos sublinhem, numa reportagem esportiva atual, palavras e expressões informais e as reescrevam na norma padrão.",
        "A Lei 9.615/1998, conhecida como Lei Pelé, acabou com o passe, que prendia o jogador ao clube mesmo depois do fim do contrato.",
        recsp("118"),
        fontes("118")),
    "119": mc(
        "Tirinha do blog Clube da Mafalda. Um menino está jogado numa cadeira, dormindo, e no balão diz: \"A preguiça é a mãe de todos os vícios, mas uma mãe é uma mãe e é preciso respeitá-la, pronto!\"\n\nA pergunta: nessa charge, qual recurso morfossintático colabora para o efeito de humor?",
        "A primeira oração repete um ditado que condena a preguiça. A conjunção **\"mas\"** introduz uma **oração adversativa** que muda o rumo: se a preguiça é \"mãe\", merece respeito, e o menino usa isso como desculpa para continuar dormindo. A **quebra da expectativa** no final provoca o humor. Resposta **A**.",
        {"B": "A conjunção que muda o sentido é adversativa (\"mas\"); o \"e\" apenas soma ideias e não cria causa e efeito.",
         "C": "A retomada de \"mãe\" não desfaz ambiguidade; ela brinca com o sentido figurado e o literal da palavra.",
         "D": "O pronome \"la\" é exigido pela forma verbal \"respeitar\" (respeitá-la) e não mostra tratamento formal do filho.",
         "E": "A repetição de \"é\" não cria a quebra de expectativa que faz rir."},
        "O ditado \"a preguiça é a mãe de todos os vícios\" critica a preguiça. Que palavra da fala muda esse sentido, e para quê?",
        recs("119"),
        [cl(POR, GRA, "Morfologia (classes de palavras)", "Conjunção adversativa e quebra de expectativa"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Humor e argumento às avessas")],
        prof("119",
             "reconhecer o papel de uma conjunção adversativa na construção do humor.",
             "a fala é curta e o \"mas\" é a conjunção adversativa mais conhecida.",
             "as alternativas usam nomenclatura gramatical (aditiva, pronominal, retomada), o que exige conhecer as classes de palavras.",
             "A H24 pede reconhecer no texto estratégias argumentativas empregadas para o convencimento do público: o menino usa o \"mas\" para virar o argumento do ditado a seu favor, e isso gera o humor."),
        "Peça que os alunos criem outras frases que comecem com um ditado e virem o sentido com \"mas\" (por exemplo, \"Devagar se vai ao longe, mas...\").",
        "Tirinhas e memes usam com frequência a quebra de expectativa para criar humor nas redes sociais.",
        recsp("119"),
        fontes("119")),
    "120": mc(
        "Charge com o título \"Não há movimento\". Mostra um congestionamento enorme, com carros, ônibus e caminhões parados em várias filas. Um balão diz: \"Certo estava Parmênides... 'Não há movimento!!!'\"\n\nA pergunta: pela linguagem visual e pelas escolhas de vocabulário, o texto permite refletir sobre que problemática contemporânea?",
        "Parmênides foi um filósofo grego antigo conhecido por negar o movimento. A charge brinca com essa ideia: no congestionamento, ninguém sai do lugar, então \"não há movimento\" mesmo. A crítica, com ironia, é aos **problemas de locomoção no trânsito urbano, causados pelo grande fluxo de veículos**. Resposta **B**.",
        {"A": "Há caminhões na imagem, mas também carros e ônibus; a crítica é ao trânsito parado, não ao transporte rodoviário de cargas.",
         "C": "A frase de Parmênides é usada com ironia; a charge não diz que o movimento é um problema desde a Antiguidade.",
         "D": "A charge não propõe soluções nem separa veículos particulares de transporte público.",
         "E": "A charge não propõe ampliar vias."},
        "Por que a frase \"Não há movimento\" combina com a imagem? O tom da charge é sério ou irônico?",
        recs("120"),
        [cl(POR, FUN, "Linguagem verbal e não verbal", "Charge sobre o trânsito"),
         cl(POR, FUN, "Intertextualidade", "Citação de Parmênides com ironia")],
        prof("120",
             "interpretar a crítica irônica de uma charge que cita um filósofo.",
             "a imagem do congestionamento é clara mesmo para quem não conhece Parmênides.",
             "a alternativa C usa a citação ao pé da letra, e a A destaca os caminhões; é preciso perceber a ironia.",
             "A H24 pede reconhecer no texto estratégias argumentativas empregadas para o convencimento do público: a ironia, ao aplicar a frase de Parmênides ao trânsito, reforça a crítica."),
        "Peça que os alunos criem uma charge sobre outro problema da cidade usando uma frase famosa de forma irônica.",
        "A Política Nacional de Mobilidade Urbana (Lei 12.587/2012) determina que os planos de mobilidade priorizem o transporte não motorizado e o transporte público coletivo.",
        recsp("120"),
        fontes("120")),
}

salvar(PROVA, F)
