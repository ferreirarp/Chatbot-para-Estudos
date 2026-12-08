#!/usr/bin/env python3
"""ENEM 2021, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 6 a 15."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_regular_D1_CD1"
LP, ART = "Língua Portuguesa", "Artes"
TXT = "Estudo do texto"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
PDV = "formas de apresentação de diferentes pontos de vista"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
REG = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
FUN = "Funções da linguagem e comunicação (complemento)"
PAT = "produção de textos literários, sua recepção e a constituição do patrimônio literário nacional"
ARV = "Produção e recepção de textos artísticos"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2021/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/enem2021_1dia.aspx"
ELITE = "https://sisq.elitecampinas.com.br/GabaritoVestibulares/VisualizarProvaVestibularCompleta?vestibular=enem&ano=2021&sem_layout=&pagina=1&prova_vestibular_id=385189&fase="

novo("obj", "Resolução comentada do 1º dia do ENEM 2021 (Curso Objetivo)", OBJ, "comentario")
novo("elite", "Resolução da prova de Linguagens do ENEM 2021 (Elite Pré-Vestibular)", ELITE, "comentario")
SLUG = {
    6: "qual-estrategia-caracteriza-o-texto-como-uma-noticia-alarmante",
    7: "ao-criticar-o-preciosismo-linguistico-literato-e-ao-sugerir",
    8: "no-segundo-paragrafo-uma-citacao-afirma-que-o-documentario-foi-o-unico-trabalho-produzido-por-equi",
    9: "esse-texto-tem-importancia-singular-como-patrimonio-linguistico-para-preservacao-da-cultura-nacion",
    10: "resenha-e-normalmente-um-texto-de-base-argumentativa",
    11: "no-fragmento-da-letra-da-cancao-o-vocabulario-empregado-e-situacao-retratada",
    12: "associacao-entre-o-texto-verbal-e-imagens-da-garrafa-e-cao-configura-recurso-expressivo-que",
    13: "nessa-tirinha-produzida-na-decada-de-1970-os-recursos-verbais-e-nao-verbais-sinalizam-finalidade",
    14: "alem-de-apresentar-ao-publico-obra-balsa-de-lampedusa-essa-reportagem-cumpre-paralelamente",
    15: "o-conto-de-machado-de-assis-faz-uma-referencia-velada-maxixe-genero-musical-inicialmente-associad",
}
for k, s in SLUG.items():
    novo(f"desc{k}", f"Resolução da questão {k} (Descomplica)", DESC.format(s=s), "comentario")
AGATHA13 = "https://projetoagathaedu.com.br/resolucao-questoes-enem/artes/hq-e-charges/01-enem-2021-nessa-tirinha-produzida-na-decada-de-1970-os-recursos-verbais-e-nao-verbais.php"
novo("agatha13", "Questão 13: resolução comentada (Projeto Agatha Edu)", AGATHA13, "comentario")
novo("sagarana", "Sagarana (livro de contos de Guimarães Rosa, 1946)", "https://pt.wikipedia.org/wiki/Sagarana", "wikipedia")
novo("saul", "O Filho de Saul (Saul fia, filme húngaro de 2015)", "https://pt.wikipedia.org/wiki/Saul_fia", "wikipedia")
novo("graúna", "Graúna (personagem de Henfil)", "https://pt.wikipedia.org/wiki/Gra%C3%BAna", "wikipedia")
novo("henfil", "Henfil (Henrique de Souza Filho)", "https://pt.wikipedia.org/wiki/Henrique_de_Souza_Filho", "wikipedia")
novo("maxixe", "Maxixe (dança e gênero musical)", "https://pt.wikipedia.org/wiki/Tango_Brasileiro", "wikipedia")
novo("lei_crimes_amb", "Lei de Crimes Ambientais (Lei nº 9.605/1998)", "https://pt.wikipedia.org/wiki/Lei_de_Crimes_Ambientais", "wikipedia")
novo("museo_atl", "Museo Atlántico (página do artista Jason deCaires Taylor, em inglês)", "https://underwatersculpture.com/projects/museo-atlantico-lanzarote/", "artigo")
novo("pbs_atl", "Europe's first underwater museum offers a stark reminder of the refugee crisis (PBS, em inglês)", "https://www.pbs.org/newshour/arts/europes-first-underwater-museum-offers-a-stark-reminder-of-the-refugee-crisis", "artigo")


def fontes(k, *extra):
    return (DESC.format(s=SLUG[k]),) + tuple(extra) + (OBJ, ELITE)


INEP = "\n\n**Dados do INEP:** habilidade {h} de Linguagens; dificuldade {d} (nota equivalente {n})."

F = {
    "6": mc(
        "O texto conta que um asteroide de cerca de mil metros, a 288 mil km/h, passou perto da Terra (pouco mais do dobro da distância até a Lua) e só não bateu porque a Terra não estava naquele ponto. Em seguida, imagina o pior: **se** tivesse sido capturado e colidido, o impacto equivaleria a 40 mil bombas de hidrogênio; **se** caísse no continente, abriria uma cratera enorme; **se** desabasse no oceano, provocaria maremotos. \"Enfim, uma visão do Apocalipse.\"\n\nA pergunta: que estratégia caracteriza o texto como uma notícia alarmante?",
        "O que assusta o leitor não é o que aconteceu (o asteroide passou longe o bastante), mas o que **poderia ter acontecido**. O texto repete construções com \"se\" e verbos no futuro do pretérito (*equivaleria*, *abriria*, *destruiria*, *provocaria*). É a **recorrência de formulações hipotéticas**. Resposta **B**.",
        {"A": "A velocidade é um dado concreto e aparece só uma vez. Sozinha, ela informa; não alarma.",
         "C": "Os astrônomos aparecem como autores de **cálculos**, não de opiniões. E a citação deles serve de base para as hipóteses.",
         "D": "\"No mínimo\" reforça o tamanho da cratera, mas é um detalhe dentro de uma das hipóteses, não a estratégia do texto todo.",
         "E": "A comparação com a Lua dá uma ideia de distância. Ela até mostra que o asteroide passou perto, mas o tom alarmante vem das consequências imaginadas."},
        "Procure o que **se repete** no texto: aqui, \"se tivesse... se caísse... se desabasse\" e os verbos terminados em *-ia*.",
        [rec("desc6", "correta", "Descomplica")],
        [cl(LP, TXT, LEIT, "Notícia alarmante construída com hipóteses"),
         cl(LP, ASP, REG, "Futuro do pretérito e orações condicionais com efeito de alarme")],
        "**Objetivo:** reconhecer a estratégia linguística que dá tom alarmista a uma notícia.\n\n**O que facilita:** as três orações com \"se\" seguidas.\n\n**O que dificulta:** os números grandes (velocidade, toneladas de TNT) chamam a atenção e podem puxar para A." + INEP.format(h="H1", d="fácil", n=525),
        "Peça que a turma reescreva o texto só com o que **aconteceu** (sem as hipóteses) e compare o efeito. A notícia continua assustadora?",
        "Em 2022 a NASA testou a missão DART, que desviou a órbita de um asteroide, primeiro teste de defesa planetária. Notícias sobre asteroides \"que podem atingir a Terra\" costumam usar o mesmo recurso.",
        recp("obj"),
        fontes(6)),
    "7": mc(
        "No poema \"A draga\", Manoel de Barros fala de uma velha draga no porto onde moravam loucos e bêbados, entre eles seu amigo **Mário-pega-sapo**. Quando Mário morreu, um \"literato oficial\" escreveu um necrológio chamando-o de **Mário-Captura-Sapo**, porque achava a forma coloquial \"pega\" feia demais para a \"língua nacional\". O poeta reage (\"Ai que dor!\") e oferece ao dicionarista Aurélio Buarque de Holanda as expressões \"estar na draga\" e \"viver na draga\" (estar sem dinheiro), para que as registre, \"pois que o **povo já as registrou**\".\n\nA pergunta: que concepção de língua o poeta expressa?",
        "O poeta ironiza o literato que \"corrigiu\" o apelido do amigo e defende que as expressões criadas pelo povo entrem no dicionário, já que o uso já as consagrou. Ele **valoriza o uso de variedades populares**. Resposta **D**.",
        {"A": "O poema não compara escrita e fala; critica quem despreza a fala popular.",
         "B": "É o contrário: quem é ironizado é o literato preciosista, não a fala popular.",
         "C": "Trocar \"pega\" por \"captura\" é justamente o que o poeta **critica**.",
         "E": "Ele pede o registro de **expressões** no dicionário, não mudanças nas regras da gramática."},
        "Em questões sobre variação, veja de que lado o autor está: quem ele ironiza e quem ele defende.",
        [rec("desc7", "correta", "Descomplica")],
        [cl(LP, ASP, REG, "Preconceito linguístico e dicionarização de expressões populares"),
         cl(LP, LIT, "produção literária e processo social", "Manoel de Barros e a valorização da fala popular")],
        "**Objetivo:** reconhecer a concepção de língua defendida no poema.\n\n**O que facilita:** o próprio enunciado diz que o poeta critica o \"preciosismo\" do literato.\n\n**O que dificulta:** o \"(sic)\" e o tom irônico podem confundir quem lê rápido." + INEP.format(h="H25", d="mediana", n=562),
        "Peça que os alunos listem gírias ou expressões da região deles que não estão no dicionário e escrevam uma \"carta ao dicionarista\" como a do poema.",
        "Dicionários como o Houaiss e a Academia Brasileira de Letras incluem novas palavras a cada edição a partir do uso (por exemplo, termos surgidos na internet).",
        recp("obj"),
        fontes(7)),
    "8": mc(
        "O texto conta que o documentário *O menino que fez um museu*, de Sérgio Utsch, gravado em 2016 num distrito rural do Crato (CE), foi premiado em Londres pela Foreign Press Association, a associação de correspondentes estrangeiros mais antiga do mundo. Segundo o diretor, foi **o único trabalho produzido fora do eixo Estados Unidos-Europa entre os finalistas**. O filme mostra Pedro Lucas, que aos 10 anos criou um museu de Luiz Gonzaga na casa da bisavó.\n\nA pergunta: a citação do diretor reforça o quê?",
        "Se todos os outros finalistas vinham dos Estados Unidos ou da Europa, ganhar o prêmio com uma história do interior do Nordeste é um **feito notável**. A citação reforça a **proeza da premiação de uma história ambientada no interior do Nordeste brasileiro**. Resposta **C**.",
        {"A": "A iniciativa do menino é original, mas a citação fala da **origem das equipes** entre os finalistas, não do museu.",
         "B": "A citação não diz que faltaram concorrentes: havia outros finalistas, todos do eixo Estados Unidos-Europa.",
         "D": "O texto não fala de falta de dinheiro para o cinema independente.",
         "E": "A parceria entre brasileiros e britânicos é citada no primeiro parágrafo, mas não é o que a frase do diretor destaca."},
        "Pergunte: por que o autor achou importante dizer que o filme era **o único** de fora do eixo? O que isso aumenta?",
        [rec("desc8", "correta", "Descomplica")],
        [cl(LP, ARG, PDV, "Citação de autoridade para valorizar uma conquista"),
         cl(LP, TXT, LEIT, "Notícia sobre documentário premiado no exterior")],
        "**Objetivo:** reconhecer a função argumentativa de uma citação.\n\n**O que facilita:** a palavra \"único\" na citação.\n\n**O que dificulta:** várias alternativas retomam informações verdadeiras do texto (a homenagem a Gonzaga, a parceria com britânicos)." + INEP.format(h="H24", d="mediana", n=586),
        "Peça que a turma reescreva o parágrafo sem a citação e discuta o que se perde. Depois procurem notícias que usem \"o único\", \"o primeiro\" para valorizar um feito.",
        "Produções nordestinas como *Bacurau* (2019) e *O Agente Secreto* (2025) ganharam prêmios internacionais e reacenderam o debate sobre o cinema feito fora do eixo Rio-São Paulo.",
        recp("obj"),
        fontes(8)),
    "9": mc(
        "No trecho de \"A volta do marido pródigo\" (*Sagarana*, de Guimarães Rosa), Lalino chega atrasado ao trabalho e dá desculpas ao chefe, seu Marra (\"Amanheci com uma nevralgia...\"). Os colegas comentam com ditados: \"**Quem não tem brio engorda!**\" e \"**P'ra uns, as vacas morrem... p'ra outros até boi pega a parir...**\". No fim, o chefe aceita a desculpa.\n\nA pergunta: por que o texto tem importância singular como patrimônio linguístico para a preservação da cultura nacional?",
        "Os ditados populares que os trabalhadores usam guardam o saber e o jeito de falar do povo do sertão mineiro. Ao registrá-los, o conto preserva **memórias e saberes coletivos**. Resposta **D**.",
        {"A": "A nevralgia é uma desculpa de Lalino para o atraso, não um sinal de descuido com a saúde, e não tem valor de patrimônio linguístico.",
         "B": "Os personagens trabalham com enxadão e pedras, atividades que existem até hoje; o texto não fala de profissões extintas.",
         "C": "Nomes como Generoso e seu Marra podem ter sentido, mas a pergunta é sobre patrimônio linguístico coletivo, e os nomes são individuais.",
         "E": "O trecho não descreve costumes nem desfaz crenças; mostra uma conversa de trabalho."},
        "\"Patrimônio linguístico\" e \"saberes coletivos\" combinam com ditados e provérbios: frases que o povo repete de geração em geração.",
        [rec("sagarana", "enunciado"), rec("desc9", "correta", "Descomplica")],
        [cl(LP, LIT, PAT, "Ditados populares em Sagarana, de Guimarães Rosa"),
         cl(LP, ASP, REG, "Registro oral e regional na fala dos personagens")],
        "**Objetivo:** reconhecer marcas linguísticas que fazem do texto literário um patrimônio cultural.\n\n**O que facilita:** os ditados entre aspas no fim do trecho.\n\n**O que dificulta:** a linguagem regional e as reticências podem cansar a leitura." + INEP.format(h="H20", d="fácil", n=525),
        "Peça que os alunos perguntem a pais e avós três ditados populares e o que eles querem dizer. Depois compare com os do conto.",
        "Guimarães Rosa publicou *Sagarana* em 1946; o livro foi adaptado para o cinema e segue em listas de leituras de vestibulares.",
        recp("sagarana", "obj"),
        fontes(9)),
    "10": mc(
        "A resenha de *Son of Saul* (O Filho de Saul), da *Carta Capital*, diz que o filme húngaro de László Nemes, vencedor em Cannes, acompanha apenas um personagem: Saul, prisioneiro de Auschwitz encarregado de conduzir execuções, que tenta dar enterro digno a um menino morto. A câmera fica o tempo todo colada nele. No fim, o resenhista comenta que, se o filme levar o Oscar, alguns dirão que a Academia prefere filmes sobre a Segunda Guerra, mas que **premiar uma abordagem tão ousada \"não deixaria de ser um passo à frente dos votantes\"**.\n\nA pergunta: qual trecho constitui uma **opinião implícita**?",
        "\"Não deixaria de ser um passo à frente\" é um jeito indireto (com dupla negação) de dizer \"seria um avanço\". O resenhista avalia o filme como ousado e merecedor do prêmio, mas sem dizer isso abertamente. É a opinião implícita. Resposta **E**.",
        {"A": "Dizer que o diretor é estreante e venceu em Cannes é **informação** verificável.",
         "B": "Apresentar o personagem é **resumo** do enredo.",
         "C": "A posição da câmera é **descrição** de como o filme foi feito.",
         "D": "A busca de Saul pelo rabino também é **resumo** do enredo."},
        "Separe **fato** (pode ser conferido), **resumo** (conta o enredo) e **opinião** (avalia). A opinião implícita costuma vir disfarçada, por exemplo com dupla negação.",
        [rec("saul", "enunciado"), rec("desc10", "correta", "Descomplica")],
        [cl(LP, ARG, PDV, "Fato, resumo e opinião implícita na resenha"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Resenha crítica de filme")],
        "**Objetivo:** distinguir informação de opinião numa resenha.\n\n**O que facilita:** as alternativas A a D são claramente informativas ou descritivas.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova." + INEP.format(h="H18", d="facílima", n=476),
        "Dê à turma um parágrafo de resenha e peça que pintem de cores diferentes os trechos de fato, de resumo e de opinião.",
        "O Filho de Saul ganhou o Oscar de filme estrangeiro em 2016. Em 2024, *Zona de Interesse* também tratou de Auschwitz e também foi premiado.",
        recp("saul", "obj"),
        fontes(10)),
    "11": mc(
        "Na canção \"Sinhá\", de Chico Buarque e João Bosco, um escravizado jura à senhora que não olhou a \"dona\" tomar banho: estava na roça, não tem mais cobiça, nem enxerga bem. E pergunta: \"Para que me pôr no **tronco**\", \"para que me **aleijar**\", \"por que **talhar meu corpo**\", para que \"meus olhos vai furar\". Diz que chora em **iorubá**, mas ora por Jesus.\n\nA pergunta: por que o vocabulário e a situação são relevantes para o patrimônio linguístico e identitário do país?",
        "A letra usa palavras do tempo da escravidão (sinhá, vosmecê, tronco) e mostra os castigos físicos e a imposição da religião e da cultura do senhor. Ela remete à **violência física e simbólica contra os povos escravizados**. Resposta **A**.",
        {"B": "O iorubá aparece, mas a letra não exalta a influência africana na música; mostra o sofrimento do escravizado.",
         "C": "\"Choro em iorubá, mas oro por Jesus\" mostra o sincretismo, mas a canção não o relativiza; o foco é a violência.",
         "D": "Não há relação amorosa: o escravizado nega ter olhado a sinhá e implora para não ser castigado.",
         "E": "A canção mostra só um lado, o do escravizado ameaçado. Não discute visões de mundo diferentes."},
        "Ache as palavras mais fortes da letra (tronco, aleijar, talhar, furar os olhos). Elas apontam o tema.",
        [rec("desc11", "correta", "Descomplica")],
        [cl(LP, LIT, "produção literária e processo social", "Escravidão e castigo na canção Sinhá"),
         cl(LP, ASP, REG, "Formas de tratamento do período escravista: sinhá, vosmecê, vassuncê")],
        "**Objetivo:** relacionar vocabulário e situação da canção ao contexto histórico.\n\n**O que facilita:** as imagens de castigo são explícitas.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova." + INEP.format(h="H20", d="para não zerar", n=429),
        "Mostre a evolução de \"Vossa Mercê\" para \"vosmecê\", \"vassuncê\" e \"você\" e discuta o que a forma de tratamento revela sobre a relação entre as pessoas.",
        "O debate sobre reparação histórica da escravidão ganhou força com o pedido de desculpas do Banco do Brasil em 2023 e com políticas de cotas raciais.",
        recp("obj"),
        fontes(11)),
    "12": mc(
        "A campanha mostra uma imagem dividida ao meio: à esquerda, metade de uma **garrafa PET**; à direita, metade de um **cachorro**. Os textos dizem: \"Esse pet é descartável.\" / \"Esse **não**.\" Embaixo: \"Abandono é crime. Lei Federal nº 9.605/98\".\n\nA pergunta: a associação entre o texto verbal e as imagens da garrafa e do cão busca o quê?",
        "A campanha brinca com as duas palavras \"pet\": a garrafa PET (plástico) pode ser jogada fora; o pet (animal de estimação) não. Juntando as metades, ela mostra que abandonar um animal é tratá-lo como lixo. O objetivo é **sensibilizar o público em relação ao abandono de animais domésticos**. Resposta **D**.",
        {"A": "A campanha não pede que as pessoas denunciem; fala com quem pensa em abandonar.",
         "B": "É o contrário: a campanha **liga** o descarte à negligência, mostrando que o animal não pode ser descartado.",
         "C": "Adoção não é mencionada.",
         "E": "A lei aparece no rodapé, mas a pergunta é sobre a associação **entre o texto e as imagens** (garrafa e cão), que serve para sensibilizar, não para explicar punições."},
        "Quando a pergunta fala da relação entre palavras e imagens, procure o **trocadilho**: aqui, PET (garrafa) e pet (animal).",
        [rec("lei_crimes_amb", "E"), rec("desc12", "correta", "Descomplica")],
        [cl(LP, FUN, "Linguagem verbal e não verbal", "Trocadilho entre garrafa PET e pet em campanha contra o abandono"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Campanha de conscientização")],
        "**Objetivo:** reconhecer o efeito da articulação entre texto e imagem numa campanha.\n\n**O que facilita:** a imagem dividida é muito clara.\n\n**O que dificulta:** a menção à lei pode puxar para E." + INEP.format(h="H2", d="facílima", n=454),
        "Peça que a turma crie uma campanha com o mesmo recurso (imagem dividida + trocadilho) sobre outro tema.",
        "A Lei 14.064/2020 (Lei Sansão) aumentou a pena para maus-tratos a cães e gatos, alterando a Lei de Crimes Ambientais.",
        recp("lei_crimes_amb", "obj"),
        fontes(12)),
    "13": mc(
        "Na tirinha de Henfil (anos 1970), a Graúna, no sertão, anuncia: \"Quando neném nascer, renunciarei aos prazeres mundanos\", \"à vida folgazã\", \"à busca da beleza física\", \"à vida social\", \"aos projetos individualistas\". Os quadros passam em silêncio, sob o sol, ao lado de um cacto. No último, ela conclui: \"**Assim termina mais um capítulo na luta da mulher por sua emancipação...**\"\n\nA pergunta: os recursos verbais e não verbais sinalizam qual finalidade?",
        "A Graúna lista tudo de que vai abrir mão por causa do filho, e no fim diz que isso \"termina mais um capítulo na luta da mulher pela emancipação\". A frase é **irônica**: a maternidade, como é cobrada da mulher, encerra a liberdade dela, e não há divisão igual dos cuidados. A tirinha serve para **ironizar as condições de igualdade**. Resposta **C**.",
        {"A": "A tirinha não reforça a luta por direitos: ela mostra, com ironia, como essa luta \"termina\" diante das obrigações impostas à mãe.",
         "B": "Não há autonomia: a personagem renuncia a tudo. A palavra \"emancipação\" é usada com ironia.",
         "D": "A tirinha não **estimula** a renúncia à vida social; ela a expõe criticamente.",
         "E": "É a armadilha. A tirinha mostra as obrigações da maternidade, mas a crítica vai além: a última fala liga essas renúncias à desigualdade entre homens e mulheres, ou seja, ironiza a ideia de que já haveria igualdade."},
        "A última fala de uma tirinha costuma mudar o sentido de tudo. Pergunte: ela é sincera ou irônica?",
        [rec("graúna", "enunciado"), rec("desc13", "correta", "Descomplica"), rec("agatha13", "E", "Projeto Agatha Edu")],
        [cl(LP, FUN, "Linguagem verbal e não verbal", "Ironia na tirinha da Graúna, de Henfil"),
         cl(LP, ARG, PDV, "Crítica à desigualdade de gênero na maternidade")],
        "**Objetivo:** reconhecer a ironia e a crítica de uma tirinha.\n\n**O que facilita:** a palavra \"emancipação\" no fim, contradita por tudo o que vem antes.\n\n**O que dificulta:** E descreve bem o que se vê na tirinha (as obrigações da maternidade), e a distinção entre \"criticar a maternidade\" e \"ironizar a igualdade\" é sutil. O INEP classificou a questão como de dificuldade \"impossível\", a mais difícil da prova de Linguagens. As resoluções consultadas (Descomplica, Projeto Agatha) concordam com o gabarito C." + INEP.format(h="H21", d="impossível", n=962),
        "Mostre a tirinha sem o último quadro e pergunte o que ela critica. Depois mostre o último quadro e discuta como a frase muda o alvo da crítica.",
        "Pesquisas do IBGE mostram que as mulheres dedicam quase o dobro de horas que os homens aos cuidados e afazeres domésticos, tema da redação do ENEM 2023.",
        recp("graúna", "henfil", "agatha13"),
        fontes(13, AGATHA13)),
    "14": mc(
        "A reportagem apresenta *A balsa de Lampedusa*, instalação do britânico Jason deCaires Taylor no Museu Atlântico, primeiro museu submarino da Europa, a 14 metros de profundidade em Lanzarote (Canárias). Lampedusa é a ilha italiana aonde muitos refugiados da África e do Oriente Médio tentam chegar. Na balsa há dez pessoas com expressão de abandono, entre elas uma menina debruçada olhando o horizonte. \"A imagem é tão forte que dispensa qualquer palavra. **Exatamente o papel da arte.**\"\n\nA pergunta: além de apresentar a obra, a reportagem chama a atenção para quê?",
        "O título fala da crise dos refugiados \"imortalizada para sempre\" e o fim diz que esse é \"o papel da arte\". A reportagem destaca **a arte como perpetuadora de episódios marcantes da humanidade**, que precisam ser lembrados para não se repetirem. Resposta **E**.",
        {"A": "Lanzarote aparece só como localização do museu; a reportagem não fala de turismo.",
         "B": "O texto trata da crise atual, não de travessias \"ao longo dos séculos\", e não fala de mortes.",
         "C": "O fato de o museu ficar no fundo do mar é citado, mas a reportagem não discute inovação nem mergulhadores.",
         "D": "O texto não diz que o museu foi construído como memorial de imigrantes mortos; a balsa é uma das instalações do acervo."},
        "Leia com atenção o **título** e a **última frase** de uma reportagem: aqui, \"imortalizada para sempre\" e \"exatamente o papel da arte\".",
        [rec("museo_atl", "enunciado"), rec("pbs_atl", "analise"), rec("desc14", "correta", "Descomplica")],
        [cl(ART, ARV, "Artes Visuais", "Escultura submarina sobre a crise dos refugiados"),
         cl(LP, TXT, LEIT, "Reportagem sobre obra de arte e sua função social")],
        "**Objetivo:** reconhecer a função de uma reportagem sobre arte.\n\n**O que facilita:** o título e a frase final.\n\n**O que dificulta:** D parece plausível para quem associa a obra a mortes no mar, mas o texto não diz isso. B e C trazem dados parcialmente ligados ao texto." + INEP.format(h="H3", d="difícil", n=657),
        "Compare a obra com *A Jangada da Medusa*, de Géricault (1819), que Taylor reinterpretou segundo reportagens sobre o museu. Pergunte o que mudou e o que permaneceu em 200 anos.",
        "A rota do Mediterrâneo Central segue sendo uma das mais mortais para migrantes, segundo a Organização Internacional para as Migrações.",
        recp("museo_atl", "pbs_atl", "obj"),
        fontes(14, "https://www.pbs.org/newshour/arts/europes-first-underwater-museum-offers-a-stark-reminder-of-the-refugee-crisis")),
    "15": mc(
        "O Texto I, do conto \"Um homem célebre\", de Machado de Assis, mostra Pestana ao piano: sem esforço, compõe mais uma **polca** animada, \"sem interrogar os olhos de Mozart\". O Texto II, de José Miguel Wisnik, explica o drama do personagem: famoso nos bailes do Rio por suas músicas dançantes, ele se tranca num quarto cheio de retratos dos grandes compositores europeus, quer fazer uma obra-prima clássica, mas sempre acaba compondo outra polca. O enunciado lembra que o conto faz referência velada ao **maxixe**, gênero ligado à escravidão e à mestiçagem.\n\nA pergunta: o conflito do personagem representa o quê?",
        "Pestana quer ser compositor **erudito** (como Mozart e Beethoven), mas seu talento o leva sempre à música **popular** e dançante. Esse conflito representa a **tensa relação entre o erudito e o popular na constituição da música brasileira**. Resposta **D**.",
        {"A": "O texto não diz que as polcas de Pestana são simples; diz que são irresistíveis e que ele não consegue fugir delas.",
         "B": "O maxixe tem origem afro-brasileira, mas o conflito de Pestana não é sobre a presença de referências africanas no imaginário do povo.",
         "C": "As polcas de Pestana dão a ele fama nos salões e ruas; o problema é que ele não valoriza esse prestígio.",
         "E": "A música clássica é importante **para Pestana**, mas o texto não fala do peso dela na sociedade; ao contrário, o público quer as polcas."},
        "Identifique os dois polos do conflito: os retratos de Mozart (erudito) e as polcas dos bailes (popular).",
        [rec("maxixe", "enunciado"), rec("desc15", "correta", "Descomplica")],
        [cl(LP, LIT, "relações entre literatura, outras artes e outros saberes", "Erudito e popular em Um homem célebre, de Machado de Assis"),
         cl(ART, ARV, "Música", "Polca e maxixe na formação da música brasileira")],
        "**Objetivo:** relacionar um conto e um texto crítico à história da música brasileira.\n\n**O que facilita:** o Texto II explica o conflito com clareza (\"sublimidade da obra-prima clássica\" × \"saltitante polca\").\n\n**O que dificulta:** o enunciado fala em maxixe, escravidão e mestiçagem, o que puxa para B." + INEP.format(h="H14", d="difícil", n=625),
        "Toque um trecho de uma polca de Chiquinha Gonzaga ou de Ernesto Nazareth e um trecho de Mozart. Peça que a turma imagine o drama de Pestana.",
        "O debate entre erudito e popular continua vivo, por exemplo, em orquestras sinfônicas que gravam arranjos de samba e de funk.",
        recp("maxixe", "obj"),
        fontes(15)),
}

salvar(PROVA, F)
