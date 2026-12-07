#!/usr/bin/env python3
"""ENEM 2022, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 36 a 45."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_regular_D1_CD1"
LP, ART_D = "Língua Portuguesa", "Artes"
TXT = "Estudo do texto"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
PSOC = "produção literária e processo social"
CONT = "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira"
REPR = "representação literária: natureza, função, organização e estrutura do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
DIG = "Estudo dos gêneros digitais"
PRA = "Produção e recepção de textos artísticos"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2022/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao_comentada/enem/2022/1dia/enem2022_1dia.pdf"

novo("obj", "Resolução comentada do 1º dia do ENEM 2022 (Curso Objetivo, PDF)", OBJ, "comentario")
SLUG = {
    36: "essa-noticia-alem-de-cumprir-sua-funcao-informativa-assume-o-papel-de",
    37: "associada-ao-ideario-de-uma-vida-perfeita-positividade-toxica-mencionada-no-texto-e-um-fenomeno",
    38: "produzida-no-inicio-seculo-xvii-obra-maneirista-distingue-se-pela",
    39: "de-acordo-com-os-textos-e-ii-compreende-se-que-obra-minimalista-e-uma",
    40: "passagem-registra-um-momento-em-que-expressividade-lirica-e-reforcada-pela",
    41: "no-texto-o-personagem-vincula-ao-carnaval-atitudes-e-reacoes-coletivas-diante-das-quais-expressa",
    42: "partir-da-intimacao-recebida-pelo-filho-de-9-anos-autora-faz-uma-reflexao-em-que-transparece",
    43: "pela-otica-narrador-trajetoria-da-empregada-de-sua-casa-assume-um-efeito-expressivo-decorrente",
    44: "instalacao-absentia-propoe-um-dialogo-com-o-ready-made-roda-de-bicicleta-demonstrando-que",
    45: "chico-science-foi-fundamental-para-renovacao-da-musica-pernambucana-fato-que-se-deu-pela",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
novo("midia_saude", "Uso de mídia digital e saúde mental", "https://pt.wikipedia.org/wiki/Uso_de_m%C3%ADdia_digital_e_sa%C3%BAde_mental", "wikipedia")
novo("maneirismo", "Maneirismo", "https://pt.wikipedia.org/wiki/Maneirismo", "wikipedia")
novo("renascimento", "Renascimento", "https://pt.wikipedia.org/wiki/Renascimento", "wikipedia")
novo("laocoon_en", "Laocoön, de El Greco (em inglês)", "https://en.wikipedia.org/wiki/Laoco%C3%B6n_(El_Greco)", "wikipedia")
novo("minimalismo", "Minimalismo (arte minimalista)", "https://pt.wikipedia.org/wiki/Arte_minimalista", "wikipedia")
novo("judd_en", "Donald Judd (em inglês)", "https://en.wikipedia.org/wiki/Donald_Judd", "wikipedia")
novo("arte_contemp", "Arte contemporânea", "https://pt.wikipedia.org/wiki/Arte_contempor%C3%A2nea", "wikipedia")
novo("cronistas", "Lista de cronistas brasileiros (inclui João do Rio)", "https://pt.wikipedia.org/wiki/Lista_de_cronistas_brasileiros", "wikipedia")
novo("quarto", "Quarto de Despejo (diário de Carolina Maria de Jesus)", "https://pt.wikipedia.org/wiki/Quarto_de_Despejo", "wikipedia")
novo("lit_confessional", "Literatura confessional", "https://pt.wikipedia.org/wiki/Literatura_confessional", "wikipedia")
novo("istoe_enem", "Enem traz questões sobre mulheres, skatista Rayssa e Carolina Maria de Jesus (IstoÉ)", "https://istoe.com.br/enem-traz-questoes-sobre-mulheres-skatista-rayssa-e-carolina-maria-de-jesus", "artigo")
novo("estrat_enem22", "Veja o que caiu no Enem 2022 (Estratégia Vestibulares)", "https://vestibulares.estrategia.com/portal/web-stories/veja-o-que-caiu-no-enem-2022", "artigo")


def fontes(n, *extra):
    return (DESC.format(s=SLUG[n]),) + tuple(extra) + (OBJ,)


F = {
    "36": mc(
        "A notícia informa que a Comissão de Saúde da Câmara Municipal de Belo Horizonte aprovou um projeto de lei para fazer **campanhas públicas de vacinação gratuita de cães contra a leishmaniose**. O texto explica que a leishmaniose é uma **doença grave**, transmitida pela picada do mosquito-palha, que atinge pessoas e cachorros, que é um **problema de saúde pública** e que há muitos casos na Grande BH.\n\nA pergunta: além de informar, que papel a notícia assume?",
        "Ao noticiar o projeto, o texto também **explica a doença**: diz que é grave, como se transmite, quem ela atinge e que é problema de saúde pública. Esses dados ajudam o leitor a entender o risco. A notícia assume o papel de **conscientizar a população sobre um grave problema de saúde pública**. Resposta **C**.",
        {"A": "A notícia não avalia nem cobra as ações de saúde da cidade; apenas relata a aprovação do projeto.",
         "B": "A gratuidade da vacina é um dado do projeto. O texto não defende serviços gratuitos de forma geral.",
         "D": "Quem propõe as campanhas é a Câmara (o projeto de lei), não a notícia.",
         "E": "Não há crítica a atrasos nem a agentes públicos."},
        "Para descobrir o papel \"além de informar\", veja o que o texto **acrescenta** à notícia principal. Aqui: explicações sobre a gravidade da doença.",
        [rec("desc36", "correta", "Descomplica")],
        [cl(LP, TXT, LEIT, "Notícia com função de conscientização em saúde"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Leishmaniose como problema de saúde pública")],
        "**Objetivo:** reconhecer uma função secundária de uma notícia.\n\n**O que facilita:** a expressão \"problema de saúde pública\" está no texto.\n\n**O que dificulta:** B e D misturam o que o projeto propõe com o que a notícia faz.\n\n**Dados do INEP:** habilidade H2 de Linguagens; dificuldade mediana (nota equivalente 576).",
        "Peça que a turma reescreva a notícia como um cartaz de conscientização (sintomas, transmissão, prevenção). Compare: o que muda quando o objetivo principal deixa de ser informar e passa a ser conscientizar?",
        "A leishmaniose visceral segue presente em várias capitais brasileiras; o Ministério da Saúde passou a distribuir coleiras repelentes para cães em áreas de risco.",
        recp("obj"),
        fontes(36)),
    "37": mc(
        "A reportagem da Agência Brasil diz que, nas redes sociais, os influenciadores digitais **estão sempre felizes** e mostram um estilo de vida sonhado por muitos: corpo esbelto, viagens incríveis, casas deslumbrantes, carros novos e \"alegria em tempo integral\", algo \"bem improvável de ocorrer o tempo todo\". Daí vem o conceito de **positividade tóxica**: uma pressão pela adoção de um discurso positivo, ligada a uma **vida editada** para as redes.\n\nA pergunta: com base em que se constitui a positividade tóxica?",
        "A positividade tóxica nasce de imagens de felicidade **fabricadas**: a vida \"editada\", a alegria \"em tempo integral\", sempre com os mesmos símbolos (corpo, viagem, casa, carro). São **representações estereotipadas e superficiais de felicidade**. Resposta **A**.",
        {"B": "O texto não trata de uma nova forma de entender a alegria; critica uma imagem falsa dela.",
         "C": "A vida mostrada pode ser cara, mas o problema apontado é ela ser **irreal** (editada, improvável), não inacessível ao brasileiro.",
         "D": "O texto não diz que os influenciadores se contradizem; diz que mostram uma vida editada.",
         "E": "O corpo esbelto é só um dos itens. A positividade tóxica envolve a felicidade como um todo, não apenas beleza física."},
        "Quando uma alternativa pega **um item** de uma lista do texto (só o corpo, só o luxo), desconfie. Procure a que resume a lista inteira.",
        [rec("midia_saude", "correta"), rec("desc37", "analise", "Descomplica")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Positividade tóxica e vida editada nas redes"),
         cl(LP, TXT, LEIT, "Reportagem com fala de especialistas sobre saúde mental")],
        "**Objetivo:** identificar a base de um fenômeno social descrito numa reportagem.\n\n**O que facilita:** o texto fala em vida \"editada\" e alegria \"improvável\".\n\n**O que dificulta:** quase nada; E e C pegam itens isolados.\n\n**Dados do INEP:** habilidade H30 de Linguagens; dificuldade facílima (nota equivalente 467).",
        "Peça que os alunos comparem um post de influenciador com a \"vida real\" por trás dele (bastidores, edição, filtros). Discuta frases de positividade tóxica (\"só pensa positivo\", \"não existe dia ruim\") e alternativas mais acolhedoras.",
        "Debates sobre filtros de beleza e regulação de influenciadores cresceram; alguns países passaram a exigir aviso quando uma foto publicitária é retocada.",
        recp("midia_saude", "obj"),
        fontes(37)),
    "38": mc(
        "**Texto I:** a pintura *Laocoonte*, de El Greco (c. 1610-1614): corpos nus, **alongados e contorcidos**, lutando com serpentes, sob um céu agitado, com uma cidade ao fundo.\n\n**Texto II:** explica o tema: o sacerdote Laocoonte, que tentou alertar os troianos sobre o Cavalo de Troia, é punido pelos deuses; serpentes marinhas matam ele e os dois filhos.\n\nA pergunta: o que distingue essa obra maneirista do início do século XVII?",
        "O Maneirismo rompeu com o equilíbrio e as proporções \"perfeitas\" do Renascimento. Na tela, os corpos estão **alongados**, torcidos, em posições instáveis. A marca maneirista é a **distorção ao representar a figura humana**. Resposta **B**.\n\n*Maneirismo* é o estilo europeu do século XVI (entre o Renascimento e o Barroco) que valorizava o estilo pessoal e efeitos incomuns.",
        {"A": "O nu masculino também aparece na arte grega e no Renascimento (como o *Davi* de Michelangelo); não distingue o Maneirismo.",
         "C": "Temas da cultura clássica eram comuns no Renascimento; o tema não é o que diferencia a obra.",
         "D": "A morte como punição é o **conteúdo do mito**, contado no Texto II, não um traço do estilo.",
         "E": "A perspectiva que integra os planos é marca do Renascimento. Aqui, os planos parecem soltos: a cidade ao fundo não se liga à cena da frente."},
        "\"Distingue-se pela\" pede o que é **próprio do estilo**, não o tema. Compare com o que já existia antes (Renascimento): o que é novo?",
        [rec("maneirismo", "correta"), rec("laocoon_en", "enunciado"), rec("desc38", "analise", "Descomplica")],
        [cl(ART_D, PRA, "Artes Visuais", "Maneirismo: figuras alongadas em El Greco"),
         cl(ART_D, PRA, "Conteúdos estruturantes das linguagens artísticas", "Renascimento × Maneirismo: proporção e perspectiva")],
        "**Objetivo:** reconhecer a característica estilística de uma obra maneirista.\n\n**O que facilita:** os corpos alongados são visíveis.\n\n**O que dificulta:** foi uma das questões mais difíceis da prova. Exige conhecimento de história da arte; A, C e D descrevem elementos reais da tela, mas que não distinguem o estilo.\n\n**Dados do INEP:** habilidade H12 de Linguagens; dificuldade \"impossível\", a faixa mais alta da escala (nota equivalente 738).",
        "Mostre lado a lado o *Laocoonte* de El Greco e a escultura grega *Laocoonte e seus filhos*. Peça que os alunos comparem proporções, movimento e fundo.",
        "Pinturas de El Greco continuam a ser restauradas e exibidas em grandes exposições; o artista é apontado como precursor do Expressionismo por sua deformação expressiva.",
        recp("maneirismo", "renascimento", "laocoon_en", "obj"),
        fontes(38)),
    "39": mc(
        "**Texto I:** obra sem título de Donald Judd (1969): dez caixas retangulares de metal, iguais, presas à parede uma acima da outra, com espaços iguais entre elas.\n\n**Texto II:** o Minimalismo foi um rótulo aplicado a estruturas aparentemente simples, feitas muitas vezes com **materiais industriais pré-fabricados**; críticos e público a acharam fria e anônima, e esses materiais \"não pareciam 'arte'\".\n\nA pergunta: o que é, segundo os textos, a obra minimalista?",
        "A obra de Judd não representa nada: são **formas geométricas simples** (caixas) repetidas e organizadas no **espaço** da parede e da sala. É uma **combinação de formas sintéticas no espaço utilizado**. Resposta **E**.\n\n*Formas sintéticas* são formas reduzidas ao essencial, como cubos e retângulos.",
        {"A": "É a armadilha. A obra **é** simples, mas não **representa** a simplicidade: não há algo retratado. O minimalismo trata a obra como objeto, não como imagem de alguma coisa.",
         "B": "O cubismo decompunha figuras (pessoas, objetos) em planos. Aqui não há figura; há caixas industriais.",
         "C": "Não há referência ao cotidiano; as caixas não são objetos de uso.",
         "D": "É o oposto: o minimalismo reduz os elementos ao mínimo."},
        "Em arte contemporânea, pergunte: a obra **representa** algo ou **é** o próprio objeto? No minimalismo, a forma no espaço é a obra.",
        [rec("minimalismo", "correta"), rec("judd_en", "enunciado"), rec("desc39", "A", "Descomplica")],
        [cl(ART_D, PRA, "Artes Visuais", "Minimalismo: caixas industriais de Donald Judd"),
         cl(ART_D, PRA, "Conteúdos estruturantes das linguagens artísticas", "Forma, repetição e espaço na escultura minimalista")],
        "**Objetivo:** compreender a proposta de uma obra minimalista a partir da imagem e de um texto teórico.\n\n**O que facilita:** a imagem mostra formas simples repetidas.\n\n**O que dificulta:** a diferença sutil entre **ser** simples e **representar** a simplicidade (alternativa A).\n\n**Dados do INEP:** habilidade H13 de Linguagens; dificuldade dificílima (nota equivalente 722).",
        "Peça que a turma monte uma \"obra minimalista\" com caixas de sapato ou blocos iguais, testando diferentes arranjos na parede ou no chão. Discuta: o arranjo muda a obra?",
        "Obras minimalistas de Judd estão em museus como o MoMA e na Fundação Chinati, no Texas; o minimalismo influencia hoje o design de produtos e a arquitetura.",
        recp("minimalismo", "judd_en", "arte_contemp", "obj"),
        fontes(39)),
    "40": mc(
        "No conto regionalista \"Firmo, o vaqueiro\", de Coelho Netto, o narrador pergunta ao cafuzo como vai o velho Raimundinho. O vaqueiro aponta a palhoça, olha \"comovido\" e conta: de madrugada, jogou um verso para provocar o velho (\"Pega, velho!\"), mas ele não respondeu. \"Tio Firmo, mesmo velho e doente, **não era homem para deixar um verso no chão**... Fui ver, coitado!... estava morto.\" E \"deu de esporas para que eu não lhe visse as **lágrimas**\".\n\nA pergunta: o que reforça a expressividade lírica da passagem?",
        "A emoção da cena está no jeito como o vaqueiro dá a notícia: o olhar comovido, a lembrança carinhosa do velho cantador que nunca deixava um verso sem resposta, o \"coitado!\" e as lágrimas escondidas. É a **afetividade demonstrada ao noticiar a morte do cantador**. Resposta **D**.",
        {"A": "Não há imagem do rebanho reunido; só a menção de que era a hora de saída do gado.",
         "B": "O vaqueiro não demonstra firmeza; ao contrário, fica comovido e chora.",
         "C": "A palhoça aparece, mas a pobreza não é o foco da cena.",
         "E": "Ele esconde as lágrimas, mas o que marca a passagem é a emoção, não uma preocupação com virilidade. O gesto reforça o afeto, em vez de negá-lo."},
        "\"Expressividade lírica\" = emoção. Procure no texto as palavras de sentimento (\"comovido\", \"coitado\", \"lágrimas\").",
        [rec("desc40", "correta", "Descomplica")],
        [cl(LP, LIT, GEN, "Lirismo num conto regionalista: a morte do cantador"),
         cl(LP, LIT, REPR, "Desafio de versos e cultura sertaneja em Coelho Netto")],
        "**Objetivo:** identificar o elemento que dá lirismo a uma passagem narrativa.\n\n**O que facilita:** as marcas de emoção são explícitas.\n\n**O que dificulta:** a fala do vaqueiro é truncada e cheia de reticências; E pode atrair quem lê o gesto de esconder as lágrimas como machismo.\n\n**Dados do INEP:** habilidade H16 de Linguagens; dificuldade fácil (nota equivalente 511).",
        "Apresente o desafio de versos (repente, cantoria) com um vídeo de repentistas e explique por que \"deixar um verso no chão\" era desonra para um cantador.",
        "O repente e a literatura de cordel foram reconhecidos como patrimônio cultural imaterial do Brasil pelo Iphan.",
        recp("obj"),
        fontes(40)),
    "41": mc(
        "No conto \"O bebê de tarlatana rosa\", de João do Rio, o narrador conta que, na terça de carnaval, \"caiu no mar alto da **depravação**\". Descreve a cidade inteira sem freios: paixões confessadas atrás das máscaras, a honra \"uma caceteação\", \"tudo é possível, os maiores absurdos, os maiores crimes\". Diz que estava com \"uma **ânsia de acanalhar-me**, quase mórbida\", buscando \"o deboche anônimo\". E comenta: \"**Era ignóbil.** Felizmente muita gente sofre do mesmo mal no carnaval.\"\n\nA pergunta: diante das atitudes coletivas do carnaval, o que o personagem expressa?",
        "Ele sente **atração**: tem \"ânsia\" de entrar no deboche, procura o prazer anônimo. Mas também sente **asco**: chama aquilo de \"depravação\", \"ignóbil\", \"mal\". O personagem expressa **atração e asco perante atitudes libertinas**. Resposta **B**.",
        {"A": "Não há celebração da alegria popular; ele descreve o carnaval como lugar de \"crimes\" e \"maus instintos\".",
         "C": "A quantidade de foliões não é comentada; o tema é o comportamento.",
         "D": "Ele busca o \"deboche anônimo\", não a confraternização.",
         "E": "O texto não trata o carnaval como manifestação cultural, mas como liberação dos instintos."},
        "Repare nas palavras que mostram **desejo** (ânsia, trepidante) e nas que mostram **julgamento** (ignóbil, depravação). Quando aparecem juntas, o sentimento é ambíguo.",
        [rec("cronistas", "enunciado"), rec("desc41", "correta", "Descomplica")],
        [cl(LP, LIT, CONT, "Pré-Modernismo: o carnaval decadente em João do Rio"),
         cl(LP, LIT, REPR, "Narrador ambíguo entre desejo e repulsa")],
        "**Objetivo:** identificar a atitude ambígua do narrador diante do carnaval.\n\n**O que facilita:** o vocabulário de julgamento é forte e repetido.\n\n**O que dificulta:** termos antigos (\"galarim\", \"acanalhar-me\", \"caceteação\").\n\n**Dados do INEP:** habilidade H17 de Linguagens; dificuldade facílima (nota equivalente 489).",
        "Leia o conto inteiro (é curto e tem final de terror) e discuta o tom: o narrador condena ou aproveita? Apresente João do Rio, cronista do Rio de Janeiro do início do século XX.",
        "O carnaval segue sendo tema de debates sobre consentimento; campanhas como \"Não é não\" circulam nos blocos de várias cidades.",
        recp("cronistas", "obj"),
        fontes(41)),
    "42": mc(
        "No diário *Quarto de despejo*, Carolina Maria de Jesus conta que foi à delegacia por causa de uma intimação do filho de 9 anos. Escreve: \"**Que homem amavel!** Se eu soubesse que ele era tão amavel, eu teria ido na delegacia na primeira intimação.\" O tenente diz que na favela as pessoas \"tem mais possibilidade de delinquir do que tornar-se util a patria\". Ela pensa: se ele sabe disso, **por que não faz um relatório para os políticos?** \"Agora falar para mim, que sou uma pobre lixeira.\" E conclui: \"O Brasil precisa ser dirigido por uma pessoa que já passou fome.\"\n\nA pergunta: que atitude transparece na reflexão da autora?",
        "Carolina finge elogiar o tenente (\"que homem amável!\"), mas logo mostra que a fala dele não serve para nada: ela, \"uma pobre lixeira\", não pode resolver o problema da favela; quem pode são os políticos. Há uma **resposta irônica ante o discurso da autoridade**. Resposta **D**.\n\n*Atenção:* o texto mantém a grafia original da autora (\"amavel\", \"util\"), sem acentos.",
        {"A": "Ela não aceita a fala do tenente como lição; questiona a quem ele deveria dizer aquilo.",
         "B": "Não há emoção materna em destaque; há crítica.",
         "C": "O texto não fala de ação política da comunidade; Carolina cita políticos de fora (Jânio, Kubitschek, Adhemar).",
         "E": "Ela não revela desejos íntimos; faz uma crítica social."},
        "Ironia é dizer uma coisa querendo dizer outra. Leia \"Que homem amável!\" à luz do que vem depois: o elogio é sincero?",
        [rec("quarto", "enunciado"), rec("istoe_enem", "analise", "IstoÉ"), rec("desc42", "correta", "Descomplica")],
        [cl(LP, LIT, PSOC, "Ironia e crítica social em Quarto de despejo"),
         cl(LP, LIT, GEN, "Diário como gênero literário")],
        "**Objetivo:** reconhecer a ironia na resposta da autora ao discurso de uma autoridade.\n\n**O que facilita:** o contraste entre \"que homem amável\" e \"agora falar para mim\".\n\n**O que dificulta:** a ironia não é marcada; o aluno precisa perceber a crítica por trás do elogio.\n\n**Dados do INEP:** habilidade H17 de Linguagens; dificuldade mediana (nota equivalente 575).",
        "Leia outros trechos de *Quarto de despejo* (\"A fome também é professora\") e apresente Carolina: catadora de papel, mãe de três filhos, que vendeu mais de 100 mil exemplares em 1960. Discuta por que a obra mantém a grafia original.",
        "Carolina Maria de Jesus recebeu título de doutora *honoris causa* póstumo da UFRJ em 2021 e teve sua obra reeditada pela Companhia das Letras.",
        recp("quarto", "lit_confessional", "obj"),
        fontes(42)),
    "43": mc(
        "Na crônica de Antonio Prata, Vanda \"vinha do interior de Minas Gerais e de **dentro de um livro de Charles Dickens**\". A mãe, pobre, a deu aos 7 anos a uma conhecida, que perguntou do que ela gostava de comer, anotou tudo e, \"**como uma vilã de folhetim**\", amassou a lista: \"A partir de hoje, você não vai mais nem sentir o cheiro dessas comidas!\". Vanda trabalhou lá até os 15 e fugiu para São Paulo. Quando as crianças da casa a incomodavam, ela contava \"histórias da infância de **gata-borralheira**\", fazia os meninos apertarem **seu nariz quebrado** por uma filha da patroa com um rolo de pão e os expulsava da cozinha.\n\nA pergunta: pela ótica do narrador, de onde vem o efeito expressivo da trajetória da empregada?",
        "A história de Vanda é de violência real: trabalho infantil, fome imposta, nariz quebrado. Mas o narrador a conta como se fosse **caso** de família ou conto de fadas (Dickens, folhetim, gata-borralheira), e a própria Vanda transforma o nariz quebrado em brincadeira com as crianças. O efeito vem da **representação anedótica de atos de violência**. Resposta **E**.\n\n*Anedótico* é o que é contado como um caso, uma historinha.",
        {"A": "As referências literárias existem, mas são o **meio**: elas servem para dar o tom de \"história contada\" a fatos violentos. O efeito expressivo está nessa combinação, não na citação em si.",
         "B": "As crianças do texto são \"mimadas\", não inocentes; e a época delas não é o assunto.",
         "C": "O narrador não questiona a bondade humana em geral; conta um caso concreto.",
         "D": "Não há descrição detalhada de pessoas do interior; Vanda é descrita por sua história, não pelo lugar de origem."},
        "Pergunte: **o que** é contado (violência) e **como** é contado (como caso, conto de fadas). O efeito expressivo vem do contraste entre os dois.",
        [rec("desc43", "correta", "Descomplica")],
        [cl(LP, LIT, GEN, "Crônica: violência contada como anedota"),
         cl(LP, LIT, PSOC, "Trabalho infantil doméstico na memória de uma empregada")],
        "**Objetivo:** reconhecer o efeito expressivo produzido pelo modo de narrar.\n\n**O que facilita:** o tom leve contrasta com os fatos graves.\n\n**O que dificulta:** A é muito atraente, já que o texto está cheio de referências literárias.\n\n**Dados do INEP:** habilidade H17 de Linguagens; dificuldade fácil (nota equivalente 550).",
        "Discuta com a turma o trabalho infantil doméstico, ainda presente no Brasil. Peça que reescrevam a história de Vanda do ponto de vista dela, sem humor, e comparem o efeito.",
        "O trabalho infantil doméstico é considerado uma das piores formas de trabalho infantil pela legislação brasileira; o dia 12 de junho marca o Dia Mundial contra o Trabalho Infantil.",
        recp("obj"),
        fontes(43)),
    "44": mc(
        "**Texto I:** a instalação *In absentia* (1983), de Regina Silveira, na Bienal de São Paulo: sobre um pedestal branco **não há objeto nenhum**, só a **sombra** enorme de uma roda de bicicleta montada num banquinho, pintada no chão e na parede.\n\n**Texto II:** explica o *ready-made*, criado por Marcel Duchamp: objetos comuns, produzidos em massa, escolhidos sem critério estético e expostos como arte. O primeiro foi *Roda de bicicleta* (1912, segundo o texto), uma roda presa a um banquinho. Ao transformar qualquer objeto em arte, o artista faz \"uma crítica radical ao sistema da arte\".\n\nA pergunta: o diálogo de *In absentia* com *Roda de bicicleta* demonstra o quê?",
        "Duchamp já tinha desafiado a ideia de arte ao expor um objeto comum. Regina Silveira vai além: expõe **a sombra de um objeto que não está lá** (\"in absentia\" quer dizer \"na ausência\"). As duas obras questionam o que se considera arte. Elas **desmistificam os valores estéticos estabelecidos**. Resposta **C**.",
        {"A": "A instalação não repete a crítica de Duchamp; cria uma nova (a ausência do objeto).",
         "B": "A questão não trata de temas que se repetem no fim do século XX; trata do diálogo entre duas obras.",
         "D": "O intervalo de tempo entre as obras não é o que explica o diálogo; ambas rompem com a estética tradicional.",
         "E": "A ausência do objeto não sugere \"degradação da forma\"; é uma escolha conceitual para discutir a obra de arte."},
        "Em questões de arte contemporânea, procure o que as obras **questionam** (o museu, o objeto, o belo). A palavra-chave costuma ser romper, desmistificar ou criticar.",
        [rec("arte_contemp", "correta"), rec("desc44", "analise", "Descomplica")],
        [cl(ART_D, PRA, "Artes Visuais", "Ready-made e instalação: Duchamp e Regina Silveira"),
         cl(ART_D, PRA, "Conteúdos estruturantes das linguagens artísticas", "Arte conceitual: a sombra do objeto ausente")],
        "**Objetivo:** relacionar duas obras de arte e reconhecer o questionamento estético comum.\n\n**O que facilita:** o Texto II já diz que o ready-made é uma crítica ao sistema da arte.\n\n**O que dificulta:** é preciso entender o que é instalação e perceber que a roda está ausente.\n\n**Dados do INEP:** habilidade H12 de Linguagens; dificuldade mediana (nota equivalente 583).",
        "Peça que a turma escolha um objeto da sala e crie uma \"obra\" só com a sombra dele (usando lanterna e papel). Discuta: a obra é o objeto, a sombra ou a ideia?",
        "Regina Silveira tem obras em espaços públicos e museus; o *ready-made* de Duchamp completou mais de cem anos e segue no centro do debate sobre o que é arte.",
        recp("arte_contemp", "obj"),
        fontes(44)),
    "45": mc(
        "O texto conta que, em 1992, um manifesto de Fred Zero Quatro deu origem ao **manguebeat** em Recife. O nome junta \"mangue\" (vegetação da região) e \"beat\" (batida). O **maracatu e suas alfaias** se misturaram com as batidas do **hip-hop**, as guitarras do **rock**, **elementos eletrônicos** e o sotaque recifense de Chico Science. Assim, Recife deixou de ser vista apenas como cidade do frevo e do carnaval.\n\nA pergunta: como Chico Science renovou a música pernambucana?",
        "O manguebeat **misturou**: tradição local (maracatu, alfaias, sotaque) com estilos de fora (hip-hop, rock, música eletrônica). Dessa mistura nasceu um som novo. É a **integração de referenciais culturais de diferentes origens, criando uma nova combinação estética**. Resposta **E**.",
        {"A": "Os eletrônicos entraram **junto** com os instrumentos tradicionais (as alfaias do maracatu), não no lugar deles.",
         "B": "O mangue é símbolo e nome do movimento, não local de shows.",
         "C": "O frevo não foi substituído; o texto diz que Recife deixou de ser **apenas** o lugar do frevo.",
         "D": "Não se trata de recuperar composições folclóricas como eram, mas de misturá-las com outros gêneros."},
        "Palavras como \"se misturaram\" no texto indicam **fusão**. Desconfie de alternativas com \"em lugar de\" ou \"substituição\".",
        [rec("estrat_enem22", "analise", "Estratégia Vestibulares"), rec("desc45", "correta", "Descomplica")],
        [cl(ART_D, PRA, "Música", "Manguebeat: maracatu, rock, hip-hop e eletrônica"),
         cl(ART_D, PRA, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Hibridismo cultural em Chico Science & Nação Zumbi")],
        "**Objetivo:** reconhecer o processo de hibridização cultural num movimento musical.\n\n**O que facilita:** o texto lista explicitamente os elementos misturados.\n\n**O que dificulta:** A e C usam elementos do texto (eletrônicos, frevo) com sentido de substituição.\n\n**Dados do INEP:** habilidade H14 de Linguagens; dificuldade fácil (nota equivalente 552).",
        "Ouça com a turma \"A cidade\" ou \"Da lama ao caos\" e peça que identifiquem os instrumentos: alfaia, guitarra, batida eletrônica. Depois, cada grupo propõe uma mistura de um ritmo regional da sua cidade com um estilo global.",
        "O manguebeat completou 30 anos em 2021-2022 com shows e documentários; o movimento foi tema de desfile de escola de samba no Rio.",
        recp("estrat_enem22", "obj"),
        fontes(45)),
}

salvar(PROVA, F)
