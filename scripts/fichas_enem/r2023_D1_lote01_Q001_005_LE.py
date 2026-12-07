#!/usr/bin/env python3
"""ENEM 2023, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 1 a 5 (inglês e espanhol)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_reaplicacao_D1_CD1"
ING, ESP = "Língua Inglesa", "Língua Espanhola"
LE = "Língua estrangeira: leitura e gramática (complemento)"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2023-ppl/dia-1-questao-{s}"
INEP = "https://download.inep.gov.br/enem/provas_e_gabaritos/2023_PV_reaplicacao_PPL_D1_CD1.pdf"

for n in range(1, 6):
    for l, nome in (("ingles", "inglês"), ("espanhol", "espanhol")):
        novo(f"mem{n}{l[0]}", f"Resolução passo a passo da questão {n} de {nome} (ENEM 2023 PPL)", MEM.format(s=f"{n}-{l}"), "comentario")
novo("ng1e", "Questão 1 de espanhol do ENEM 2023 PPL, com gabarito (No Gabarito)", "https://nogabarito.com.br/questao/enem-2023-d1-ppl-azul-001-esp", "comentario")
novo("ng2i", "Questão 2 de inglês do ENEM 2023 PPL, com resolução (No Gabarito)", "https://nogabarito.com.br/questao/enem-2023-d1-ppl-azul-002-ing", "comentario")
novo("quanta1i", "Questão 1 (inglês) do ENEM 2023 PPL com gabarito (Quanta Aulas)", "https://quantaaulas.com/enem/questoes/2023-ppl-q001-ingles/", "comentario")
novo("domus1", "ENEM 2023 PPL, questão 1: textos multimodais, com resolução (Domus Episteme)", "https://www.domus-episteme.com/questoes/enem-2023-ppl-questao-1", "comentario")
novo("prova_inep", "Prova do 1º dia, reaplicação/PPL 2023, caderno azul (INEP, PDF)", INEP, "dados")
novo("martian", "The Martian Chronicles (As Crônicas Marcianas)", "https://pt.wikipedia.org/wiki/The_Martian_Chronicles", "wikipedia")
novo("bradbury", "Ray Bradbury", "https://pt.wikipedia.org/wiki/Ray_Bradbury", "wikipedia")
novo("rushdie", "Salman Rushdie", "https://pt.wikipedia.org/wiki/Salman_Rushdie", "wikipedia")
novo("laviera", "Tato Laviera, poeta nuyorican (Poetry Foundation, em inglês)", "https://www.poetryfoundation.org/poets/tato-laviera", "artigo")
novo("liniers", "Liniers, cartunista argentino (Wikipedia em inglês)", "https://en.wikipedia.org/wiki/Liniers_(cartoonist)", "wikipedia")
novo("macanudo", "Macanudo, tira de Liniers (Wikipedia em inglês)", "https://en.wikipedia.org/wiki/Macanudo_(comic)", "wikipedia")
novo("coyotes_tv", "Coyotes, por trás do milionário tráfico de migrantes (América TeVé, em espanhol)", "https://www.americateve.com/international/coyotes-detras-millonario-trafico-migrantes-n718495", "artigo")

F = {
    "1-ingles": mc(
        "O cartaz traz as palavras **HOME SWEET HOME** (\"lar, doce lar\"), mas a palavra *SWEET* aparece **rasgada** e, no rasgo, surge **BROKEN** em amarelo: o lar doce vira \"lar destruído\". Embaixo, o texto diz que a falta de moradia \"despedaça\" vidas jovens, que 22 mil jovens enfrentam isso neste inverno e que **\"nosso fundo de moradia pode ajudar a acabar com isso\"**, com o site da campanha *End Youth Homelessness*.\n\nA pergunta: qual é o objetivo do cartaz?",
        "O papel rasgado (imagem) e a frase \"Homelessness tears young lives apart\" (texto) apresentam o problema: jovens **sem casa**. A parte final diz o que a campanha quer: **\"Our housing fund can help end this. Make change happen. Visit EYH.org.uk\"**. Ou seja, o cartaz chama o leitor para conhecer e apoiar um **fundo de ajuda a jovens desabrigados**. Resposta **D**.",
        {"A": "O cartaz não culpa os jovens. Eles aparecem como vítimas de uma situação (\"homelessness tears young lives apart\"), não como quem abandona o lar.",
         "B": "A palavra *broken* pode lembrar \"lar desfeito\" por brigas, mas o cartaz não discute causas de violência doméstica. O tema é a **falta de moradia**.",
         "C": "Não há relato de um drama pessoal nem foco em emoções. O texto informa um número (22 mil jovens) e pede apoio.",
         "E": "\"This winter\" marca a época em que o problema se agrava; o cartaz não fala da qualidade das construções."},
        "Em cartaz de campanha, procure o **verbo no imperativo** e o **site** no fim: ali está o que o anunciante quer do leitor (aqui, *Make change happen. Visit...*).",
        [rec("mem1i", "correta", "Memorize Vestibular"), rec("quanta1i", "enunciado", "Quanta Aulas"), rec("domus1", "analise", "Domus Episteme")],
        [cl(ING, ARG, "função sociocomunicativa do gênero", "Cartaz de campanha contra a falta de moradia entre jovens"),
         cl(ING, LE, "Compreensão global do texto", "Relação entre o rasgo na palavra SWEET e o pedido de apoio ao fundo")],
        "**Objetivo:** reconhecer a finalidade de um cartaz de campanha que combina recursos verbais e visuais.\n\n**O que facilita:** a frase \"Our housing fund can help end this\" praticamente nomeia a resposta.\n\n**O que dificulta:** *broken home* pode sugerir \"família desfeita\" e levar a B; quem não conhece *homelessness* pode ir para C.\n\n**Dados do INEP:** habilidade H7 (relacionar um texto em língua estrangeira, as estruturas linguísticas, sua função e seu uso social); fácil (cerca de 539 pontos). Segundo dados divulgados pela Memorize, cerca de 71% dos candidatos que escolheram inglês acertaram.",
        "Mostre o cartaz e peça que os alunos expliquem o efeito do \"rasgo\" antes de traduzir qualquer frase. Depois, eles criam um cartaz em inglês para uma causa local usando a mesma técnica: uma expressão conhecida que é \"quebrada\" por outra palavra.",
        "A população em situação de rua cresceu no Brasil nos últimos anos, segundo levantamentos do governo federal com base no Cadastro Único. O cartaz britânico permite comparar como cada país trata o tema.",
        recp("mem1i", "domus1"),
        (MEM.format(s="1-ingles"), "https://quantaaulas.com/enem/questoes/2023-ppl-q001-ingles/", INEP)),
    "2-ingles": mc(
        "Trecho de um conto de *As Crônicas Marcianas*, de Ray Bradbury. O capitão diz que os terráqueos **não vão estragar Marte**, porque o planeta é \"grande e bom demais\". O outro personagem discorda: \"nós, homens da Terra, temos **talento para estragar coisas grandes e bonitas**\". Ele lembra que só não montaram barracas de cachorro-quente no templo de Karnak, no Egito, porque não dava lucro, e prevê que vão rebatizar os canais e montanhas de Marte com nomes de magnatas e presidentes (Rockefeller, Dupont, Roosevelt...), \"e nunca vai ficar certo\".\n\nA pergunta: o que o personagem revela ao capitão?",
        "O personagem tem **medo do que os terráqueos vão fazer com Marte**: ocupar, explorar comercialmente (\"hot-dog stands\", \"commercial purpose\") e apagar a identidade do lugar trocando os nomes originais. Ele é pessimista e crítico, e isso é uma **preocupação com a exploração de um planeta**. Resposta **E**.",
        {"A": "Ele não tem **dúvida**: tem certeza de que os terráqueos vão estragar o lugar (\"we have a talent for ruining\"). E o foco é Marte, não lugares antigos em geral.",
         "B": "Não há entusiasmo. O tom é amargo e irônico; quem se mostra otimista é o capitão.",
         "C": "O Egito aparece só como **exemplo** do que os terráqueos fazem com lugares bonitos; ele não quer saber como o Egito se desenvolveu.",
         "D": "É o oposto de indiferença: ele se incomoda com a ocupação comercial e com a troca dos nomes."},
        "Em texto literário, identifique **quem fala e qual é a sua atitude** (otimista, pessimista, irônica). Aqui, o personagem responde ao otimismo do capitão com uma lista de estragos futuros.",
        [rec("ng2i", "correta", "No Gabarito"), rec("martian", "enunciado"), rec("mem2i", "analise", "Memorize Vestibular")],
        [cl(ING, LIT, GEN, "Conto de ficção científica: crítica à colonização de Marte"),
         cl(ING, LE, "Compreensão global do texto", "Atitude do personagem diante da ocupação comercial do planeta")],
        "**Objetivo:** inferir o posicionamento de um personagem a partir de sua fala.\n\n**O que facilita:** frases como \"we have a talent for ruining big, beautiful things\" são diretas.\n\n**O que dificulta:** o texto é longo e cheio de nomes próprios (Karnak, Rockefeller, Dupont, Coolidge). Quem se prende a eles pode marcar C (Egito) ou A (lugares antigos).\n\n**Dados do INEP:** habilidade H6 (usar a língua estrangeira para ampliar o acesso a informações, tecnologias e culturas); difícil (cerca de 633 pontos). Segundo dados divulgados pela Memorize e pelo No Gabarito, só cerca de 37% acertaram.",
        "Peça que os alunos listem, em duas colunas, o que o personagem diz que os terráqueos **fizeram** na Terra e o que **vão fazer** em Marte. Depois discutam: a crítica de Bradbury (escrita em 1950) vale para a exploração espacial de hoje?",
        "Agências e empresas privadas discutem missões tripuladas a Marte. O conto ajuda a debater quem decide os nomes, os usos e a proteção de lugares fora da Terra.",
        recp("martian", "bradbury", "mem2i"),
        (MEM.format(s="2-ingles"), "https://nogabarito.com.br/questao/enem-2023-d1-ppl-azul-002-ing", INEP)),
    "3-ingles": mc(
        "Salman Rushdie, escritor nascido na Índia que vive fora dela, fala de quem escreve sobre a Índia **estando longe**. A distância física faz com que não seja possível recuperar exatamente o que foi perdido; o escritor acaba criando **ficções**: \"cidades ou aldeias invisíveis\", **\"pátrias imaginárias, Índias da mente\"**. Ele lembra que \"o passado é um país do qual todos emigramos\", mas diz que o escritor que está **fora do país e até fora da língua** sente essa perda de forma mais intensa.\n\nA pergunta: que relação o autor destaca?",
        "Para Rushdie, a obra do escritor emigrado nasce da **distância**: como ele está afastado da terra e da língua de origem, a Índia que escreve é reconstruída pela memória e pela imaginação. A criação literária está ligada ao **distanciamento das raízes culturais**. Resposta **E**.",
        {"A": "O texto não fala em voltar. Ao contrário: diz que não dá para recuperar \"precisamente o que foi perdido\"; o que resta é criar pátrias imaginárias.",
         "B": "\"Cities or villages\" aparece, mas como exemplo do que é recriado na imaginação. O tema não são narrativas urbanas.",
         "C": "A imigração é o contexto, mas o autor não discute suas consequências sociais; discute o efeito da distância **sobre a escrita**.",
         "D": "\"Invisible\" se refere às cidades imaginadas, não aos autores. Rushdie não diz que escritores indianos são ignorados."},
        "Cuidado com palavras soltas que reaparecem nas alternativas (*invisible*, *cities*). Pergunte sempre: **qual é a ideia que liga o começo e o fim do trecho?** Aqui: distância → perda → criação de ficções.",
        [rec("mem3i", "correta", "Memorize Vestibular"), rec("rushdie", "enunciado")],
        [cl(ING, LIT, "produção literária e processo social", "Literatura da diáspora indiana: pátrias imaginárias"),
         cl(ING, LE, "Aspectos culturais e interculturalidade", "Escrita fora do país e da língua de origem")],
        "**Objetivo:** relacionar o fazer literário ao contexto de deslocamento do autor.\n\n**O que facilita:** expressões como \"physical alienation\", \"out-of-country\" e \"loss\" apontam a distância.\n\n**O que dificulta:** o texto é ensaístico e abstrato; D (\"invisibilidade\") e B (\"espaços urbanos\") reaproveitam palavras do trecho.\n\n**Dados do INEP:** habilidade H8 (reconhecer a produção cultural em língua estrangeira como representação da diversidade cultural e linguística); difícil (cerca de 621 pontos). Segundo dados divulgados pela Memorize, cerca de 40% acertaram.",
        "Peça que cada aluno escreva um parágrafo sobre um lugar da infância que não existe mais como era (uma rua, uma casa). Depois, compare com a ideia de \"pátrias imaginárias\": o lugar lembrado é sempre em parte inventado.",
        "Rushdie sofreu um atentado a faca em 2022, nos Estados Unidos, mais de três décadas depois da condenação religiosa que recebeu por *Os versos satânicos*. O caso reacendeu o debate sobre liberdade de expressão.",
        recp("rushdie", "mem3i"),
        (MEM.format(s="3-ingles"), INEP)),
    "4-ingles": mc(
        "No poema de Tato Laviera, poeta de origem porto-riquenha que viveu em Nova York, o eu lírico repete: **\"we gave birth to a new generation, AmeRícan\"**. A palavra mistura *American* e *Rican* (de *Puerto Rican*). Essa geração \"inclui tudo o que se pode imaginar\", \"saúda todos os folclores: europeu, indígena, negro, espanhol\". No fim, ele fala da \"segunda terra\" que ama e do sonho de ter **orgulho de se chamar americano**.\n\nA pergunta: que tom o eu lírico adota?",
        "O poema afirma com alegria uma identidade **mistura**: porto-riquenha e estadunidense, europeia, indígena, negra e espanhola, tudo junto. A repetição de \"we gave birth\" e o grito final \"AmeRícan, America!\" dão um tom de festa. É a **celebração de uma identidade plural**. Resposta **C**.",
        {"A": "Não há objeção a uma geração: a nova geração é justamente o que se celebra.",
         "B": "\"Lost gold\" (ouro perdido) é uma imagem de riqueza, não uma crítica à política monetária.",
         "D": "O eu lírico ama a \"segunda terra\", mas o que ele celebra é a identidade **híbrida** (AmeRícan), não a sociedade americana em si. Ele até fala em tirar o \"sotaque da altercação\", o que indica que essa relação tem conflitos.",
         "E": "As montanhas de Porto Rico aparecem numa comparação; o poema não exalta a geografia da ilha."},
        "Quando um poema cria uma **palavra nova** juntando duas (AmeRícan), a pergunta quase sempre gira em torno dessa mistura.",
        [rec("mem4i", "correta", "Memorize Vestibular"), rec("laviera", "enunciado", "Poetry Foundation")],
        [cl(ING, LIT, GEN, "Poema nuyorican: identidade híbrida porto-riquenha e estadunidense"),
         cl(ING, LE, "Aspectos culturais e interculturalidade", "Neologismo AmeRícan e diversidade de origens")],
        "**Objetivo:** identificar o tom de um poema a partir de seus recursos (repetição, neologismo, enumeração).\n\n**O que facilita:** a enumeração de folclores e o refrão positivo.\n\n**O que dificulta:** D parece certa para quem lê só o fim (\"be proud to call myself american\"); a diferença entre celebrar a identidade híbrida e homenagear os EUA é sutil.\n\n**Dados do INEP:** habilidade H8; dificuldade mediana (cerca de 609 pontos). Segundo dados divulgados pela Memorize, cerca de 36% acertaram, o que mostra que o distrator D atraiu muitos candidatos.",
        "Leia o poema em voz alta destacando a palavra AmeRícan. Peça que os alunos inventem uma palavra-valise para a própria identidade (bairro + cidade, origem da família + lugar onde vivem) e escrevam três versos com ela.",
        "Porto-riquenhos têm cidadania estadunidense, mas a ilha não é um estado dos EUA. A questão da identidade porto-riquenha voltou ao noticiário com artistas como Bad Bunny, que cantam em espanhol para o público dos Estados Unidos.",
        recp("laviera", "mem4i"),
        (MEM.format(s="4-ingles"), "https://www.poetryfoundation.org/poets/tato-laviera", INEP)),
    "5-ingles": mc(
        "Tirinha em quatro quadros. Um rapaz passa comendo batatas fritas de pacote. Uma **gaivota** diz: \"Nice jacket\" (bela jaqueta). Ele agradece. A gaivota continua: **\"Be a shame if something were to happen to it\"** (seria uma pena se algo acontecesse com ela). No último quadro: **\"Leave the chips\"** (deixe as batatas).\n\nA pergunta: o que o pássaro expressa com essa frase?",
        "\"Seria uma pena se algo acontecesse com ela\" é a frase clássica de **ameaça velada**, típica dos mafiosos de filmes: elogia-se algo da vítima e insinua-se que pode ser estragado, a menos que ela obedeça. O último quadro confirma: a gaivota quer as batatas. É uma **ameaça**. Resposta **A**.",
        {"B": "A gaivota não sugere um alimento para o rapaz: ela **exige** as batatas dele.",
         "C": "*Shame* aqui significa \"pena\" (\"seria uma pena\"), não \"vergonha\". É um falso amigo comum.",
         "D": "*Were to happen* fala de uma hipótese no futuro, não de algo que já aconteceu.",
         "E": "O elogio do primeiro quadro parece aproximação, mas a frase seguinte transforma tudo em intimidação."},
        "O humor da tirinha depende da **frase feita**. Leia os quadros em sequência: o último revela a intenção do primeiro (o elogio era o começo de uma chantagem).",
        [rec("mem5i", "correta", "Memorize Vestibular")],
        [cl(ING, LE, "Vocabulário e expressões em contexto", "Expressão be a shame if something were to happen to it como ameaça velada"),
         cl(ING, "Estudo do texto", "modos de organização da composição textual", "Tirinha: humor construído pela sequência dos quadros")],
        "**Objetivo:** interpretar o sentido pragmático de uma expressão (o que ela faz, não só o que diz).\n\n**O que facilita:** o último quadro (\"Leave the chips\") deixa clara a intenção.\n\n**O que dificulta:** *shame* lembra \"vergonha\" e leva a C; a estrutura *were to happen* pode confundir quem não domina condicionais.\n\n**Dados do INEP:** habilidade H5 (associar vocábulos e expressões de um texto em língua estrangeira ao seu tema); dificuldade mediana (cerca de 586 pontos). Segundo dados divulgados pela Memorize, cerca de 65% acertaram.",
        "Encene a tirinha com dois alunos. Depois peça exemplos de \"ameaças educadas\" em português (\"Seria uma pena se...\", \"Não vai querer que eu conte para...\") e discuta como o tom muda o sentido de frases gentis.",
        "Gaivotas que avançam sobre a comida das pessoas são um incômodo comum em praias e cidades litorâneas. A tirinha transforma esse problema do cotidiano em humor de \"filme de máfia\".",
        recp("mem5i"),
        (MEM.format(s="5-ingles"), INEP)),
    "1-espanhol": mc(
        "O título traz uma frase da Venezuela: **\"Ni para cotufas, estoy en la lona\"** (\"nem para pipoca, estou sem dinheiro\"). O texto explica que na Espanha se diria \"Ni para palomitas, estoy sin blanca\" e que argentinos, chilenos e mexicanos diriam de outros jeitos. Uma tabela compara palavras da Espanha, Argentina, Chile, México e Venezuela: *autobús* é *colectivo*, *micro*, *camión* ou *buseta*; *palomitas* é *pochoclo*, *cabritas* ou *cotufas*; e assim por diante. O texto se apresenta como um \"guia básico de entendimento entre os hispanofalantes\".\n\nA pergunta: o que o texto quer destacar?",
        "A tabela mostra que uma mesma coisa recebe **nomes diferentes** em cada país onde se fala espanhol. O próprio texto diz que é um guia para que os falantes se entendam. O foco é a **diversidade linguística do espanhol**. Resposta **E**.",
        {"A": "O texto não fala de um falante que se identifica com uma variedade; ele **compara várias** variedades lado a lado.",
         "B": "Há palavras emprestadas do inglês (*hot dog*, *bus*, *broder*), mas são poucas. O objetivo do texto não é discutir estrangeirismos.",
         "C": "Ampliar o vocabulário pode ser um efeito, mas o propósito declarado é mostrar as diferenças entre países (\"guía de entendimiento\").",
         "D": "Há diminutivos (*changuita*, *pololito*), mas aparecem em poucos itens; não são o tema da tabela."},
        "Quando o texto é uma **tabela comparativa**, a resposta costuma ser a ideia que explica por que a tabela existe. Aqui: um país, uma palavra diferente.",
        [rec("ng1e", "correta", "No Gabarito"), rec("mem1e", "analise", "Memorize Vestibular")],
        [cl(ESP, LE, "Aspectos culturais e interculturalidade", "Variação lexical do espanhol entre Espanha e países da América"),
         cl(ESP, LE, "Vocabulário e expressões em contexto", "Equivalentes regionais: cotufas, palomitas, pochoclo")],
        "**Objetivo:** reconhecer a variação linguística entre países que falam a mesma língua.\n\n**O que facilita:** a tabela torna a diversidade visível.\n\n**O que dificulta:** quase nada; os distratores se apoiam em detalhes (estrangeirismos, diminutivos).\n\n**Dados do INEP:** habilidade H8 (reconhecer a produção cultural em língua estrangeira como representação da diversidade cultural e linguística); facílima (cerca de 500 pontos). Segundo dados divulgados pela Memorize, cerca de 67% dos candidatos que escolheram espanhol acertaram.",
        "Monte com a turma uma tabela parecida para o português: como se chamam a pipoca, o ônibus ou o pão francês em diferentes regiões do Brasil e em Portugal. A comparação mostra que variação não é \"erro\".",
        "O espanhol é língua oficial em mais de 20 países. As academias da língua espanhola reúnem palavras regionais em obras como o *Diccionario de americanismos*, sinal de que a variação é reconhecida como parte da língua.",
        recp("ng1e", "mem1e"),
        ("https://nogabarito.com.br/questao/enem-2023-d1-ppl-azul-001-esp", MEM.format(s="1-espanhol"), INEP)),
    "2-espanhol": mc(
        "Letra da canção \"Pobre Juan\", da banda mexicana Maná. Juan vai **para o norte** em busca de uma vida digna; vai se casar com Maria, que está grávida, mas não tem dinheiro. Na fronteira, ele procura **\"el mero mayor de los coyotes\"** e pergunta: \"quero atravessar para San Diego ou Chicago, **que preço eu pago?**\". Juan nunca voltou: \"ou a *migra* o matou, ou o deserto o enterrou\".\n\nA pergunta: considerando o tema, o que a palavra \"coyotes\" representa?",
        "Na fronteira entre México e Estados Unidos, **coyote** é o nome dado a quem **cobra para atravessar migrantes** ilegalmente. A canção mostra Juan negociando o preço com o \"maior dos coiotes\" e depois morrendo no caminho. A palavra aponta para uma **rede de exploração** que lucra com o desespero de quem migra. Resposta **D**.",
        {"A": "O coiote é mesmo um animal de regiões áridas, mas na letra Juan **conversa e negocia** com o coiote: não é o animal.",
         "B": "O coiote conhece a rota, mas não é apresentado como um morador do deserto que ajuda; ele cobra pela travessia.",
         "C": "O preço aparece (\"qué precio le pago\"), mas é o pagamento pela **travessia**, não pelo casamento. E o coiote é quem cobra, não o preço em si.",
         "E": "O deserto é um perigo citado no fim (\"el desierto lo enterró\"), mas \"coyotes\" não se refere a ele."},
        "Palavra que parece \"de bicho\" em contexto humano costuma ter **sentido figurado**. Leia o que o \"coyote\" **faz** no texto: ele negocia, cobra e atravessa pessoas.",
        [rec("mem2e", "correta", "Memorize Vestibular"), rec("coyotes_tv", "enunciado", "América TeVé")],
        [cl(ESP, LE, "Vocabulário e expressões em contexto", "Coyote: atravessador de migrantes na fronteira México-EUA"),
         cl(ESP, LIT, GEN, "Letra de canção sobre a migração ilegal")],
        "**Objetivo:** atribuir sentido a um termo a partir do contexto social da canção.\n\n**O que facilita:** a cena de negociação do preço com o coiote.\n\n**O que dificulta:** quem não conhece o uso regional da palavra pode ficar com o sentido literal (A) ou ligar \"preço\" ao casamento (C).\n\n**Dados do INEP:** habilidade H5 (associar vocábulos e expressões ao tema do texto); dificuldade mediana (cerca de 570 pontos). Segundo dados divulgados pela Memorize, cerca de 40% acertaram.",
        "Ouça a canção com a turma e peça que os alunos marquem as palavras ligadas à viagem (norte, frontera, desierto, migra). Depois, discutam por que os atravessadores recebem nomes de animais (coyote para quem cobra, *pollo* para o migrante em algumas regiões) e o que isso diz sobre a relação entre eles.",
        "Mortes de migrantes na travessia continuam frequentes. Em 2022, mais de 50 pessoas morreram dentro de um caminhão abandonado em San Antonio, no Texas, num caso ligado a redes de coiotes.",
        recp("coyotes_tv", "mem2e"),
        (MEM.format(s="2-espanhol"), "https://www.americateve.com/international/coyotes-detras-millonario-trafico-migrantes-n718495", INEP)),
    "3-espanhol": mc(
        "Tirinha de Liniers. Uma menina, segurando um livro, conversa com seu ursinho, Madariaga: **\"nas férias é preciso ler livros gordos\"**, \"livros gigantescos, cheios de personagens\", **\"livros que pareçam viagens\"**. Último quadro: **\"Então você tem férias em dobro\"** (*doble vacación*).\n\nA pergunta: o que a menina conclui com a expressão \"doble vacación\"?",
        "Se o livro \"parece uma viagem\", quem lê nas férias **viaja duas vezes**: tira férias no mundo real e outras férias dentro da história, conhecendo lugares e pessoas novas. A menina conclui que **ler livros variados é um convite a conhecer outras realidades**. Resposta **E**.",
        {"A": "\"Libros gordos\" e \"gigantescos\" falam de tamanho, mas a menina não diz que são difíceis: ela os recomenda com entusiasmo.",
         "B": "\"Llenos de personajes\" é uma característica citada no caminho, não a conclusão. O \"doble vacación\" vem depois de \"libros que parezcan viajes\".",
         "C": "Ela não diz que os livros devem ser **sobre** viagens; diz que devem **parecer** viagens, ou seja, levar o leitor a outro mundo.",
         "D": "A tirinha não fala dos jovens em geral nem de conteúdo \"denso\"; fala do prazer de ler nas férias."},
        "Na tirinha, a **conclusão** está no último quadro e depende do quadro anterior. Ligue \"livros que pareçam viagens\" com \"férias em dobro\".",
        [rec("mem3e", "correta", "Memorize Vestibular"), rec("liniers", "enunciado"), rec("macanudo", "dica")],
        [cl(ESP, LE, "Vocabulário e expressões em contexto", "Doble vacación: a leitura como viagem"),
         cl(ESP, "Estudo do texto", "modos de organização da composição textual", "Tirinha: conclusão no último quadro")],
        "**Objetivo:** interpretar a conclusão de uma tirinha a partir da progressão dos quadros.\n\n**O que facilita:** a comparação \"libros que parezcan viajes\" está explícita.\n\n**O que dificulta:** C troca \"parecer viagem\" por \"ser sobre viagem\"; A e B se apoiam em quadros intermediários.\n\n**Dados do INEP:** habilidade H5; dificuldade mediana (cerca de 576 pontos). Segundo dados divulgados pela Memorize, cerca de 44% acertaram.",
        "Peça que cada aluno indique um livro (ou filme, ou série) que \"pareceu uma viagem\" e diga para onde foi levado. Depois, escrevam juntos uma tirinha de quatro quadros em espanhol com a mesma estrutura: três falas que preparam e uma que conclui.",
        "Pesquisas como a *Retratos da Leitura no Brasil* acompanham quantos brasileiros leem por prazer. A tirinha serve de ponto de partida para discutir hábitos de leitura da turma.",
        recp("liniers", "macanudo", "mem3e"),
        (MEM.format(s="3-espanhol"), INEP)),
    "4-espanhol": mc(
        "Reportagem da DW sobre **três mulheres do Equador** que fazem rádio na selva amazônica. As petroleiras ameaçam os territórios indígenas, e a pequena emissora delas virou um \"bastião\" contra essa exploração. Elas falam espanhol e as línguas de seus povos e viajam de canoa até aldeias distantes. Uma delas diz: \"queremos mostrar a vida cotidiana, **gravar suas histórias e canções antes que sejam esquecidas**\" (*antes de que se olviden*).\n\nA pergunta: que temor o trecho \"antes de que se olviden\" revela?",
        "O verbo *olvidarse* (esquecer-se) tem como sujeito o que vem antes: **\"sus historias y canciones\"**. A frase quer dizer que elas gravam as histórias e canções **antes que caiam no esquecimento**. O medo é que **as histórias do seu povo sejam esquecidas**. Resposta **C**.",
        {"A": "Não há menção a censura política. A ameaça citada vem das petroleiras, não do governo.",
         "B": "O texto não diz que as aldeias vão perder o rádio; ao contrário, a emissora vai até elas.",
         "D": "\"Nadie ha dado voz a las mujeres\" aparece antes, mas o trecho \"antes de que se olviden\" se liga a histórias e canções, não à voz das mulheres.",
         "E": "Os povos são ameaçados pelas petroleiras, e isso está no texto. Mas a pergunta é sobre o **trecho** \"antes de que se olviden\", que trata do esquecimento das histórias."},
        "Quando a pergunta destaca um **trecho**, volte a ele e descubra **o sujeito do verbo**. Aqui, quem pode ser esquecido são \"sus historias y canciones\".",
        [rec("mem4e", "correta", "Memorize Vestibular")],
        [cl(ESP, LE, "Gramática em contexto", "Antes de que se olviden: sujeito e sentido do verbo olvidarse"),
         cl(ESP, LE, "Compreensão global do texto", "Rádio comunitária indígena e preservação da memória oral")],
        "**Objetivo:** identificar o referente de uma oração e o temor que ela expressa.\n\n**O que facilita:** o trecho está colado a \"grabar sus historias y canciones\".\n\n**O que dificulta:** D e E repetem ideias verdadeiras do texto, mas não do **trecho** pedido. Quem responde pelo tema geral cai nelas.\n\n**Dados do INEP:** habilidade H6; difícil (cerca de 655 pontos). Segundo dados divulgados pela Memorize, cerca de 33% acertaram; foi a questão de espanhol com menor índice de acerto nessa lista.",
        "Peça que os alunos sublinhem todas as ameaças citadas no texto (petroleiras, esquecimento, silêncio das mulheres) e liguem cada uma ao trecho em que aparece. O exercício mostra a diferença entre \"o que o texto diz\" e \"o que este trecho diz\".",
        "Em 2023, os equatorianos aprovaram em consulta popular o fim da exploração de petróleo numa área do Parque Nacional Yasuní, na Amazônia. O tema da reportagem continua no centro do debate político do país.",
        recp("mem4e"),
        (MEM.format(s="4-espanhol"), INEP)),
    "5-espanhol": mc(
        "Infográfico de um órgão de governo da Andaluzia (Espanha): **\"Diversidad familiar en el aula\"**. Ele lista tipos de família dos alunos (tradicionais, adotivas, homoparentais, monoparentais, separadas, reconstituídas, numerosas, multiétnicas), com o lema **\"Familia NO solo hay una\"**. O texto final diz que **atender à diversidade** é reconhecer que cada aluno é único e que isso **exige que a escola ofereça respostas adequadas a cada criança**.\n\nA pergunta: com que objetivo o infográfico foi produzido?",
        "O infográfico mostra que os alunos vêm de famílias muito diferentes e termina com uma mensagem dirigida à **escola**: ela precisa reconhecer essa diversidade e responder a ela. O objetivo é **fazer refletir sobre o papel da escola no acolhimento da diversidade familiar**. Resposta **E**.",
        {"A": "O texto não defende uma política sobre como as famílias devem ser formadas; ele parte das famílias que já existem na sala de aula.",
         "B": "A convivência entre pais e filhos na escola não é o tema. O foco é como a escola trata a diversidade dos alunos.",
         "C": "O infográfico não pede que as famílias participem mais da vida escolar; quem recebe a tarefa é a escola.",
         "D": "As definições ajudam a nomear os tipos de família, mas são um meio. A conclusão (o texto final) mostra que o objetivo é a atitude da escola."},
        "Em infográfico, leia o **texto de fechamento** com atenção: ele costuma dizer para quem é a mensagem e o que se espera dela.",
        [rec("mem5e", "correta", "Memorize Vestibular")],
        [cl(ESP, ARG, "relação entre usos e propósitos comunicativos", "Infográfico institucional sobre diversidade familiar na escola"),
         cl(ESP, LE, "Aspectos culturais e interculturalidade", "Tipos de família: homoparental, monoparental, reconstituída")],
        "**Objetivo:** identificar o propósito de um infográfico institucional.\n\n**O que facilita:** o texto final explicita o papel da escola.\n\n**O que dificulta:** D atrai porque o infográfico é cheio de nomes e definições; C atrai porque fala de família e escola juntos.\n\n**Dados do INEP:** habilidade H7 (relacionar o texto, suas estruturas, sua função e seu uso social); dificuldade mediana (cerca de 572 pontos). Segundo dados divulgados pela Memorize, cerca de 45% acertaram.",
        "Peça que os alunos, em grupos, transformem o infográfico num cartaz para a própria escola, em português: que tipos de família existem na comunidade e o que a escola pode fazer para acolher todas elas (datas comemorativas, formulários, linguagem dos bilhetes).",
        "No Brasil, o STF reconheceu a união estável entre pessoas do mesmo sexo em 2011, e as escolas discutem como adaptar datas como Dia das Mães e dos Pais para incluir diferentes arranjos familiares.",
        recp("mem5e"),
        (MEM.format(s="5-espanhol"), INEP)),
}

salvar(PROVA, F)
