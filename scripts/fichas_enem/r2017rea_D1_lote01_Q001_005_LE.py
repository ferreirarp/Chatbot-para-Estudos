#!/usr/bin/env python3
"""ENEM 2017, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 1 a 5 (inglês e espanhol)."""
from base import cl, mc, rec, recp, salvar
from r2017rea_D1_comum import (ARG, DIG, ESP, ING, LE, LEIT, LIT, PROVA, REPLIT, TX, ag, dc, inep, pa)

H5 = "associar vocábulos e expressões de um texto em língua estrangeira ao seu tema"
H6 = "usar a língua estrangeira para ampliar o acesso a informações, tecnologias e culturas"
H7 = "relacionar um texto em língua estrangeira, suas estruturas linguísticas, sua função e seu uso social"
H8 = "reconhecer a importância da produção cultural em língua estrangeira como representação da diversidade cultural e linguística"
IND = "dc17r_indice"

d1i, v1i = dc("1-ingles", "fábula The Four Oxen and the Lion")
p1i, w1i = pa("1-ingles", "fábula The Four Oxen and the Lion")
d2i, v2i = dc("2-ingles", "incêndios residenciais e móveis de plástico")
p2i, w2i = pa("2-ingles", "incêndios residenciais e móveis de plástico")
d3i, v3i = dc("3-ingles", "capa da Time sobre a guerra ao aquecimento global")
p3i, w3i = pa("3-ingles", "capa da Time sobre a guerra ao aquecimento global")
d4i, v4i = dc("4-ingles", "sinopse do documentário Waste Land")
p4i, w4i = pa("4-ingles", "sinopse do documentário Waste Land")
a4i, x4i = ag("4-ingles", "Vik Muniz e o documentário Waste Land")
d5i, v5i = dc("5-ingles", "canção If You're Out There, de John Legend")
d1e, v1e = dc("1-espanhol", "Día de los Muertos no México")
p1e, w1e = pa("1-espanhol", "Día de los Muertos no México")
d2e, v2e = dc("2-espanhol", "Felipe (Mafalda) e o \"tratar de encajarle\"")
d3e, v3e = dc("3-espanhol", "água potável na República Democrática do Congo")
d4e, v4e = dc("4-espanhol", "anúncio do Greenpeace Chile")
d5e, v5e = dc("5-espanhol", "pinturas rupestres mais antigas, no norte da Espanha")
p5e, w5e = pa("5-espanhol", "pinturas rupestres mais antigas, no norte da Espanha")

F = {
    "1-ingles": mc(
        "Fábula de Esopo **\"The Four Oxen and the Lion\"** (Os quatro bois e o leão): um leão rondava o campo onde viviam quatro bois. Sempre que tentava atacar, os bois **viravam as caudas uns para os outros**, e de qualquer lado que chegasse ele encontrava os chifres de um deles. Um dia, porém, eles **brigaram entre si** e cada um foi pastar sozinho num canto do campo. Então o leão os atacou um a um e acabou com os quatro.\n\nA pergunta: qual é a moral (o tema) da fábula?",
        "Enquanto estavam juntos, os bois se protegiam e o leão não conseguia vencer; separados, foram derrotados um por um. A moral é **\"A união faz a força\"**. Resposta **B**.",
        {"A": "O leão só vence depois que os bois se separam; juntos, eles eram mais fortes que ele. A fábula não diz que o mais forte sempre vence.",
         "C": "Não há discussão sobre justiça no texto.",
         "D": "Os bois não atacam; eles se **defendem** juntos. A estratégia vencedora é a união, não o ataque.",
         "E": "A frase é genérica e não se apoia em nenhum fato da história."},
        "Compare o que acontece **antes** e **depois** da briga entre os bois (*they quarreled among themselves*).",
        [rec(d1i, "correta", "Descomplica"), rec(p1i, "correta", "Plataforma Assaad")],
        [cl(ING, LE, "Compreensão global do texto", "Moral de fábula de Esopo"),
         cl(ING, LIT, REPLIT, "Fábula: narrativa curta com preceito moral")],
        "**Objetivo:** reconhecer o tema (a moral) de uma fábula a partir do enredo.\n\n**O que facilita:** o provérbio em português é muito conhecido e a sequência \"juntos / separados\" é clara.\n\n**O que dificulta:** A pode atrair quem olha só para o fim (o leão vence), sem perceber a causa da derrota dos bois.\n\n" + inep("H5", "mediana", 610, H5),
        "Peça aos alunos que encontrem no texto as palavras que marcam a virada da história (*At last, however*) e reescrevam a fábula com outro final.",
        "Fábulas de Esopo continuam a ser adaptadas em livros infantis, animações e campanhas sobre cooperação.",
        recp(d1i, p1i, IND),
        (v1i, w1i)),
    "2-ingles": mc(
        "Notícia do *New York Times*, \"As Furniture Burns Quicker, Firefighters Reconsider Tactics\": os incêndios em casas mudaram. **Enchimentos de plástico em sofás e colchões queimam muito mais rápido** que os antigos (como o algodão), o que transformou o comportamento do fogo nas últimas décadas; com mais plástico nas casas, o fogo tende a consumir todo o oxigênio do cômodo antes de queimar todo o material. Um chefe dos bombeiros diz que antes o fogo levava vários minutos para se desenvolver depois que se quebrava uma janela; agora leva cerca de um minuto.\n\nA pergunta: por que os incêndios residenciais se propagam mais rápido hoje?",
        "O segundo parágrafo dá a causa: *plastic fillings in sofas and mattresses burn much faster*. O plástico é um material sintético; logo, a causa é **a composição sintética dos móveis**. Resposta **A**.",
        {"B": "O texto não fala da estrutura das construções; fala do que há dentro delas (móveis).",
         "C": "O problema não é a quantidade de tecidos, e sim o tipo de enchimento (plástico em vez de algodão).",
         "D": "Os bombeiros estão revendo a tática, mas o texto não diz que faltam recursos.",
         "E": "Abrir a janela acelera o fogo hoje, mas isso é consequência do novo comportamento do incêndio, não sua causa. O texto não fala de ventilação inadequada das casas."},
        "Procure a frase que compara materiais novos e antigos: *Plastic fillings ... burn much faster than older fillings like cotton*.",
        [rec(d2i, "correta", "Descomplica"), rec(p2i, "correta", "Plataforma Assaad")],
        [cl(ING, LE, "Compreensão global do texto", "Causa da propagação rápida de incêndios residenciais"),
         cl(ING, TX, LEIT, "Notícia de jornal sobre combate a incêndios")],
        "**Objetivo:** localizar no texto a causa de um fenômeno.\n\n**O que facilita:** a palavra *plastic* e a comparação com *cotton*.\n\n**O que dificulta:** E pega a fala do bombeiro sobre a janela (*vent that window*), que é detalhe, não causa.\n\n" + inep("H6", "fácil", 546, H6),
        "Proponha que os alunos montem um esquema causa → consequência com as informações da notícia, usando conectivos em inglês (*because*, *so*).",
        "Normas de segurança contra incêndio passaram a exigir materiais com retardantes de chama em estofados em vários países.",
        recp(d2i, p2i, IND),
        (v2i, w2i)),
    "3-ingles": mc(
        "Capa da revista *Time*: um grupo de soldados ergue, em vez de uma bandeira, **uma árvore**, numa cena que imita a famosa foto da bandeira americana em Iwo Jima (Segunda Guerra Mundial). A manchete diz **\"How to Win The War On Global Warming\"** (como vencer a guerra contra o aquecimento global).\n\nA pergunta: que mensagem a capa transmite, juntando texto e imagem?",
        "Tanto a manchete (*win the war*) quanto a imagem (soldados em ação de combate) tratam o aquecimento global como um inimigo a ser vencido. O combate a ele **é visto como uma guerra**. Resposta **A**.",
        {"B": "A capa fala em *how to win* (como vencer): supõe que o problema pode ser superado.",
         "C": "Os soldados são uma metáfora; a capa não propõe que o Exército resolva o problema.",
         "D": "A capa não relaciona as guerras ao aquecimento; ela usa a imagem de guerra como comparação.",
         "E": "Plantar a árvore é símbolo; não se trata de uma notícia sobre reflorestamento feito pelo Exército."},
        "Leia a manchete: *How to Win The War On...*. A imagem reforça a mesma ideia.",
        [rec(d3i, "correta", "Descomplica"), rec(p3i, "B", "Plataforma Assaad")],
        [cl(ING, LE, "Compreensão global do texto", "Metáfora da guerra em capa de revista"),
         cl(ING, ARG, "relação entre usos e propósitos comunicativos", "Relação entre texto verbal e não verbal")],
        "**Objetivo:** articular linguagem verbal e imagem numa capa de revista.\n\n**O que facilita:** a palavra *war* aparece na manchete e a imagem é de soldados.\n\n**O que dificulta:** C e E leem a imagem ao pé da letra, sem perceber a metáfora.\n\n" + inep("H7", "facílima", 485, H7),
        "Mostre a foto original de Iwo Jima (1945) e discuta por que a revista escolheu imitá-la; depois peça aos alunos que criem uma capa com outra metáfora.",
        "As conferências do clima (COP) usam com frequência o vocabulário de \"luta\" e \"combate\" às mudanças climáticas.",
        recp(d3i, p3i, IND),
        (v3i, w3i)),
    "4-ingles": mc(
        "Sinopse do documentário **Waste Land** (\"Lixo Extraordinário\"), filmado ao longo de **quase três anos**: o artista **Vik Muniz** sai de sua base no Brooklyn rumo ao Brasil e ao **maior lixão do mundo, o Jardim Gramacho, na periferia do Rio de Janeiro** (*on the outskirts of Rio de Janeiro*). Ali fotografa os catadores de materiais recicláveis, que recriam imagens de si mesmos com lixo; o filme mostra a dignidade e o desespero deles e o poder transformador da arte.\n\nA pergunta: que informação sobre o documentário a sinopse traz?",
        "O texto diz que o cenário foi o Jardim Gramacho, *located on the outskirts of Rio de Janeiro* (na periferia do Rio). Ou seja, **o cenário foi um aterro sanitário na periferia carioca**. Resposta **C**.",
        {"A": "A filmagem durou quase três **anos** (*nearly three years*), não três meses.",
         "B": "Os personagens são os próprios catadores, não atores do Brooklyn; o Brooklyn é onde o artista mora.",
         "D": "Quem fotografa é Vik Muniz; os catadores recriam imagens de si mesmos com lixo, não fotografam onde moram.",
         "E": "A sinopse não fala de continuação do trabalho."},
        "Procure as palavras *garbage dump* (lixão) e *outskirts* (arredores, periferia).",
        [rec(d4i, "correta", "Descomplica"), rec(p4i, "correta", "Plataforma Assaad"), rec(a4i, "dica", "Projeto Agatha")],
        [cl(ING, LE, "Compreensão global do texto", "Sinopse do documentário Waste Land"),
         cl(ING, TX, LEIT, "Sinopse de filme")],
        "**Objetivo:** localizar informações explícitas numa sinopse.\n\n**O que facilita:** as alternativas erradas trocam dados fáceis de conferir (anos/meses, atores/catadores).\n\n**O que dificulta:** o vocabulário (*outskirts*, *garbage dump*), mas \"Jardim Gramacho\" e \"Rio de Janeiro\" ajudam.\n\n" + inep("H6", "facílima", 522, H6),
        "Exiba um trecho de *Lixo Extraordinário* e peça aos alunos que escrevam uma sinopse curta em inglês de outro filme brasileiro.",
        "O aterro de Jardim Gramacho foi fechado em 2012; a situação dos catadores e a Política Nacional de Resíduos Sólidos continuam em debate.",
        recp(d4i, p4i, a4i, IND),
        (v4i, w4i, x4i)),
    "5-ingles": mc(
        "Trecho da canção **\"If You're Out There\"**, de John Legend (2008): \"Se você ouvir esta mensagem, onde quer que esteja, **estou chamando toda mulher, chamando todo homem**. Somos a geração que não pode se dar ao luxo de esperar; o futuro começou ontem e já estamos atrasados. [...] **Se você está aí, cante comigo** [...] **levante-se e diga em voz alta** [...] Podemos destruir a fome, podemos vencer o ódio. **Abaixem as armas e levantem a voz**, estamos dando as mãos hoje.\"\n\nA pergunta: o que a letra revela sobre a canção?",
        "A letra chama todos (*calling every woman, calling every man*) a se levantar, cantar juntos e agir já contra a fome e o ódio. É **um apelo ao engajamento social**. Resposta **B**.",
        {"A": "A canção pede o contrário: *Put down the arms* (abaixem as armas).",
         "C": "Não há saudade do passado; a letra fala do futuro que já começou.",
         "D": "A letra não critica atitudes impensadas; ela convoca à ação.",
         "E": "Não se trata de aceitar as coisas como estão, e sim de mudar o mundo (*looking for the world to change*)."},
        "Repare nos verbos no imperativo: *Sing along*, *Stand up*, *say it loud*, *raise your voice*.",
        [rec(d5i, "correta", "Descomplica")],
        [cl(ING, LE, "Compreensão global do texto", "Letra de canção engajada"),
         cl(ING, ARG, "relação entre usos e propósitos comunicativos", "Convocação ao engajamento social em canção")],
        "**Objetivo:** reconhecer a finalidade de uma letra de música.\n\n**O que facilita:** os imperativos e as palavras *Hunger* e *Hate*.\n\n**O que dificulta:** A pode atrair quem lê \"luta\" e \"conquistar\" sem perceber o *Put down the arms*.\n\n" + inep("H7", "fácil", 535, H7),
        "Ouça a canção com a turma e peça que listem os verbos no imperativo e o que cada um pede ao ouvinte.",
        "Canções com mensagens de mobilização acompanham campanhas como as de combate à fome e de participação eleitoral dos jovens.",
        recp(d5i, IND),
        (v5i,)),
    "1-espanhol": mc(
        "Notícia (Univision) sobre o **Día de los Muertos** na Cidade do México: José Rodríguez leva o neto ao altar gigante do Zócalo, **uma tradição pré-hispânica** dos dias 1 e 2 de novembro, porque quer que ele veja que a morte não é só o que aparece nos noticiários. As famílias montam mesas com as comidas e bebidas favoritas dos mortos, músicos fazem serenatas nos cemitérios. **Embora a influência do Halloween seja cada vez mais palpável, o México resiste** e conserva a festa; uma pesquisa da Profeco (2009) mostrou que **81% dos entrevistados celebram o Día de los Muertos**, contra 4% que preferem o Halloween.\n\nA pergunta: segundo a notícia, por que essa festa perdura?",
        "A festa é uma tradição **pré-hispânica** (anterior à colonização espanhola) e continua viva porque a população a celebra em massa (81%), passa aos netos e resiste à moda do Halloween. A festa perdura pelo **engajamento da população em propagar uma crença tradicional anterior à colonização**. Resposta **E**.",
        {"A": "A festa homenageia os mortos da família (*sus difuntos*), não os que morreram pela glória do país.",
         "B": "O estudo da Profeco apenas **mede** quantos celebram; não é a causa de a festa perdurar.",
         "C": "A fala do avô sobre os noticiários é um detalhe pessoal, não a razão de a festa existir há séculos.",
         "D": "Não há proibição: o texto diz que o México **resiste** às tendências dos EUA, por escolha da população."},
        "Procure no primeiro parágrafo a palavra *prehispánica* e, no fim, os números da pesquisa: o que eles dizem sobre a participação do povo?",
        [rec(d1e, "correta", "Descomplica"), rec(p1e, "correta", "Plataforma Assaad")],
        [cl(ESP, LE, "Aspectos culturais e interculturalidade", "Día de los Muertos e resistência ao Halloween"),
         cl(ESP, TX, LEIT, "Notícia sobre tradição cultural mexicana")],
        "**Objetivo:** identificar o fator que explica a permanência de uma tradição cultural.\n\n**O que facilita:** os dados de 81% contra 4% e a palavra *prehispánica*.\n\n**O que dificulta:** questão difícil; B, C e D usam informações verdadeiras do texto (estudo, noticiário, Halloween) que não são a causa pedida. D exagera \"resistir\" para \"proibir\".\n\n" + inep("H8", "difícil", 670, H8),
        "Mostre imagens de altares do Día de los Muertos e do filme *Viva: a vida é uma festa* (Coco) e compare com o Dia de Finados no Brasil.",
        "O Día de los Muertos é patrimônio cultural imaterial da humanidade pela Unesco desde 2008.",
        recp(d1e, p1e, IND),
        (v1e, w1e)),
    "2-espanhol": mc(
        "Tirinha de Quino (*Toda Mafalda*): **Felipe** pensa: \"**No dejes para mañana el tratar de encajarle a otro lo que tengas que hacer hoy**\" (não deixe para amanhã a tentativa de empurrar para outro o que você tem de fazer hoje). A frase brinca com o ditado \"não deixe para amanhã o que você pode fazer hoje\".\n\nA pergunta: o que significa \"tratar de encajarle\" na reflexão de Felipe?",
        "*Encajarle algo a alguien* é, na linguagem informal, empurrar para alguém uma coisa incômoda. Felipe não quer fazer sua tarefa e pensa em passá-la para outra pessoa. A expressão significa **delegar a outras pessoas os seus afazeres**. Resposta **B**.",
        {"A": "A armadilha é ler *encajar* só no sentido literal de \"encaixar\": a frase fala em passar a tarefa **a otro** (a outra pessoa), não em encaixá-la em outro dia.",
         "C": "Felipe não diz que é incapaz; ele planeja se livrar da tarefa.",
         "D": "É o contrário: ele não aceita a tarefa e quer passá-la adiante.",
         "E": "Adiar é o que o ditado original condena; aqui o plano é transferir a tarefa, não adiá-la para fazer melhor."},
        "Repare no complemento: *encajarle **a otro***. Quem recebe a tarefa?",
        [rec(d2e, "correta", "Descomplica")],
        [cl(ESP, LE, "Vocabulário e expressões em contexto", "Expressão \"encajarle algo a alguien\""),
         cl(ESP, LIT, REPLIT, "Humor em tirinha: trocadilho com ditado popular")],
        "**Objetivo:** inferir o sentido de uma expressão informal a partir do contexto.\n\n**O que facilita:** o ditado original é conhecido em português.\n\n**O que dificulta:** ler *encajar* só no sentido literal (\"encaixar\") leva à A; na expressão *encajarle algo a alguien*, o sentido é empurrar algo para outra pessoa.\n\n" + inep("H5", "mediana", 592, H5),
        "Peça aos alunos que criem outras versões humorísticas de ditados populares, em português e em espanhol.",
        "Mafalda, de Quino, continua sendo uma das tirinhas mais lidas da América Latina; Quino morreu em 2020.",
        recp(d2e, IND),
        (v2e,)),
    "3-espanhol": mc(
        "Texto da *National Geographic* (Espanha): na **República Democrática do Congo**, menos de 29% da população rural tem acesso a água potável e menos de 31% a saneamento; a diarreia mata 14% das crianças menores de 5 anos e a cólera mais de 20 mil pessoas por ano. Para aliviar a situação, a **Fundação We Are Water realizou um projeto do Unicef**: escavação de poços, instalações para extrair água e **formação de agentes de saúde** para melhorar a higiene. Com isso, 20 mil pessoas de 30 aldeias melhoraram o acesso à água e ficarão livres da ameaça da cólera.\n\nA pergunta: considerando as informações e o gênero do texto, qual é a função do texto?",
        "Os dados iniciais servem de contexto; o foco é **relatar ao público o projeto** (poços, extração de água, formação de agentes) e seus resultados. A função é **levar ao conhecimento público as práticas que visam à melhoria da saúde na região**. Resposta **B**.",
        {"A": "Os números aparecem só no começo, como contexto; o texto não se limita a divulgar estatísticas.",
         "C": "O texto não se dirige a quem quer visitar a região (não é um aviso a turistas).",
         "D": "O texto **relata** um projeto já realizado; não oferece serviços a ninguém.",
         "E": "Foi publicado numa revista espanhola, para o público em geral; não orienta a população do Congo."},
        "Pergunte-se: a maior parte do texto descreve o problema ou o que foi feito para resolvê-lo?",
        [rec(d3e, "correta", "Descomplica")],
        [cl(ESP, ARG, "função sociocomunicativa do gênero", "Texto informativo sobre projeto de saneamento"),
         cl(ESP, LE, "Compreensão global do texto", "Acesso à água potável na República Democrática do Congo")],
        "**Objetivo:** reconhecer a função social de um texto informativo.\n\n**O que facilita:** a expressão *Con el objetivo de paliar esta situación* marca a virada para o projeto.\n\n**O que dificulta:** A atrai pela quantidade de números no começo do texto.\n\n" + inep("H7", "mediana", 600, H7),
        "Proponha que os alunos dividam o texto em \"problema\" e \"solução\" e contem quantas linhas cada parte ocupa.",
        "O acesso universal à água e ao saneamento é o Objetivo de Desenvolvimento Sustentável 6 da ONU; surtos de cólera ainda ocorrem na África Central.",
        recp(d3e, IND),
        (v3e,)),
    "4-espanhol": mc(
        "Anúncio do **Greenpeace Chile**: o rosto de um homem aparece **rachado como terra seca**, com chaminés de fábrica soltando fumaça ao fundo. Texto: **\"Lo que le haces al planeta, te lo haces a ti\"** (o que você faz ao planeta, faz a si mesmo) e \"Actúa ahora, hazte socio hoy\" (aja agora, associe-se hoje).\n\nA pergunta: que relação o anúncio estabelece entre as atitudes negativas do ser humano e o planeta?",
        "A pele do homem racha como o solo degradado: o dano feito ao planeta volta para quem o causou. O anúncio pressupõe que as atitudes negativas contra o planeta **prejudicam o próprio homem**. Resposta **D**.",
        {"A": "As rachaduras no rosto são metáfora; o anúncio não fala de envelhecimento da pele.",
         "B": "A seca aparece na imagem, mas é só um exemplo de dano; a frase generaliza para \"tudo o que você faz\".",
         "C": "O anúncio não se restringe a danos atmosféricos.",
         "E": "A fábrica ao fundo é um exemplo de agressão, mas a mensagem é sobre a consequência para o próprio homem, não sobre a origem da poluição."},
        "Leia a frase com atenção: *te lo haces a ti* = \"faz a você mesmo\".",
        [rec(d4e, "correta", "Descomplica")],
        [cl(ESP, LE, "Compreensão global do texto", "Anúncio do Greenpeace: o dano ao planeta volta ao homem"),
         cl(ESP, ARG, "relação entre usos e propósitos comunicativos", "Publicidade de campanha ambiental: texto e imagem")],
        "**Objetivo:** relacionar texto verbal e imagem numa peça publicitária.\n\n**O que facilita:** a frase é transparente para o falante de português.\n\n**O que dificulta:** B, C e E isolam um elemento da imagem (seca, fumaça, fábrica).\n\n" + inep("H5", "\"para não zerar\"", 448, H5),
        "Peça aos alunos que criem um anúncio com a mesma estrutura (\"o que você faz a X, faz a si mesmo\") para outro tema.",
        "Os relatórios do IPCC relacionam o aquecimento global a efeitos diretos na saúde humana, como ondas de calor e doenças.",
        recp(d4e, IND),
        (v4e,)),
    "5-espanhol": mc(
        "Notícia (BBC Mundo): **pinturas rupestres** (um disco vermelho, silhuetas de mãos e figuras de animais) em cavernas do norte da Espanha são as mais antigas já encontradas (cerca de 40 mil anos). As datas coincidem com a chegada do *Homo sapiens* à Europa, mas os **neandertais** ainda viviam ali. **Se se comprovar** que os artistas foram os neandertais, isso indicaria que **o pensamento humano abstrato e avançado, e provavelmente a linguagem, surgiram centenas de milhares de anos antes do que se acreditava**.\n\nA pergunta: por que o achado pode ser de grande relevância?",
        "A notícia termina dizendo que o achado pode mudar o que se sabe sobre **quando surgiram o pensamento abstrato e a linguagem**. O achado pode **ressignificar o conhecimento sobre o desenvolvimento do pensamento e da linguagem**. Resposta **C**.",
        {"A": "A migração do *Homo sapiens* aparece só para explicar as datas; o achado não traz informações novas sobre migrações.",
         "B": "O texto trata a autoria neandertal como **hipótese** (*si [...] se comprueba*); o achado não comprova nada ainda.",
         "D": "O que importa é a idade das pinturas, não a variedade de imagens.",
         "E": "O texto chama os neandertais de \"primos\", mas não discute grau de parentesco."},
        "Repare na condição *si [...] se comprueba* e leia a última frase do texto: o que mudaria no conhecimento?",
        [rec(p5e, "correta", "Plataforma Assaad")],
        [cl(ESP, LE, "Compreensão global do texto", "Pinturas rupestres e origem do pensamento abstrato"),
         cl(ESP, TX, LEIT, "Notícia de divulgação científica")],
        "**Objetivo:** identificar a relevância de uma descoberta científica relatada em notícia.\n\n**O que facilita:** a última frase resume a importância do achado.\n\n**O que dificulta:** B usa termos do próprio texto (*sofisticación*, *capacidades*), mas transforma hipótese em certeza.\n\n" + inep("H6", "mediana", 643, H6) + "\n\n**Observação:** o resumo automático de uma busca atribuiu a letra B ao site Descomplica, o que não pôde ser conferido (a página não abriu nesta sessão); a ficha segue o gabarito oficial, C, que é também a leitura da resolução da Plataforma Assaad (o texto fala de hipótese, não de comprovação). Por isso a página da Descomplica fica só nas fontes consultadas, e não entre os recursos.",
        "Mostre fotos das cavernas de El Castillo e Altamira e discuta como os cientistas datam pinturas rupestres.",
        "Em 2018, novas datações atribuíram a neandertais pinturas de cavernas espanholas com mais de 64 mil anos, reforçando a hipótese do texto.",
        recp(p5e, IND),
        (v5e, w5e)),
}

salvar(PROVA, F)
