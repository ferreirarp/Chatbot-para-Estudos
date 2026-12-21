#!/usr/bin/env python3
"""ENEM 2013, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 176 a 180 (fim de Matemática).

Todas as contas foram refeitas antes de gravar; figuras conferidas nas páginas 30-31 do PDF renderizadas com
pdftoppm (Q177: gráfico do Pisa ampliado; Q180: alternativas desenhadas).
"""
from base import cl, mc, salvar
from r2013reg_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Firecrawl sem créditos: letras lidas no resultado do WebSearch (21/12/2026) para a página de cada questão no
# Descomplica, todas iguais ao gabarito oficial. Q178: a resolução publicada usa l = 2BD + 2AC (as bases dentro da
# bandeja e as bordas dos copos encostadas), o que dá 24/5 = D, igual ao gabarito; a ficha explica essa leitura.
# Endereços copiados de docs/status/listas/descomplica_2013_D2.txt (os mesmos apareceram na busca).
registrar("176", "uma-cozinheira-especialista-em-fazer-bolos-utiliza-uma-forma-no-formato-representado-na-figura/")
registrar("177", "uma-falsa-relacao-o-cruzamento-da-quantidade-de-horas-estudadas-com-o-desempenho-no-programa/")
registrar("178", "um-restaurante-utiliza-para-servir-bebidas-bandejas-com-bases-quadradas/")
registrar("179", "o-dono-de-um-sitio-pretende-colocar-uma-haste-de-sustentacao-para-melhor-firmar-dois-postes/")
registrar("180", "gangorra-e-um-brinquedo-que-consiste-de-uma-tabua-longa-e-estreita-equilibrada-e-fixada-no-seu-ponto/")

SEMORIGEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
FIG = "características das figuras geométricas planas e espaciais"
DADOS = "representação e análise de dados"

F = {
    "176": mc(
        "Uma cozinheira usa uma forma de bolo como a da figura: por fora, a forma é mais larga embaixo e mais estreita em cima, com laterais inclinadas; no centro há um tubo, cujas linhas tracejadas também se aproximam de baixo para cima.\n\nNa forma identificam-se duas figuras geométricas tridimensionais. Quais são elas?",
        "**Parte externa:** um cone cortado por um plano paralelo à base, sem a ponta: as duas bases são círculos de tamanhos diferentes. É um **tronco de cone**.\n\n**Tubo central:** as linhas tracejadas mostram que ele também fica mais estreito para cima, com bases circulares de tamanhos diferentes: outro **tronco de cone**.\n\nResposta **D**: **dois troncos de cone**.",
        {"A": "Acerta a parte externa, mas o tubo central não é um cilindro: as laterais dele se aproximam para cima, como num tronco de cone.",
         "B": "A parte externa não termina em ponta, então não é um cone; e o tubo central não é cilindro.",
         "C": "Tronco de pirâmide tem bases poligonais (com lados retos); a forma tem bases circulares.",
         "E": "Num cilindro as duas bases têm o mesmo tamanho; tanto a forma quanto o tubo são mais estreitos em cima."},
        "As duas bases de cada parte (de cima e de baixo) têm o mesmo tamanho? A parte termina em ponta? As bases são círculos ou polígonos?",
        recs("176"),
        [cl(MAT, GEO, FIG, "Tronco de cone"),
         cl(MAT, GEO, FIG, "Reconhecimento de sólidos em objetos do cotidiano")],
        prof("176",
             "identificar sólidos geométricos (troncos de cone) num objeto do cotidiano.",
             "a forma de bolo é um objeto conhecido e as bases são claramente circulares.",
             "o tubo central parece um cilindro à primeira vista; o aluno precisa observar as linhas tracejadas, que se aproximam para cima.",
             "A H7 pede identificar características de figuras planas ou espaciais: o aluno reconhece os sólidos pela forma das bases e das laterais."),
        "Leve objetos da cozinha (copo, funil, balde, forma) e peça que os alunos classifiquem cada um como cilindro, cone ou tronco de cone.",
        "Formas, baldes e copos descartáveis costumam ter formato de tronco de cone, o que permite empilhá-los uns dentro dos outros.",
        recsp("176"),
        fontes("176")),
    "177": mc(
        "Gráfico \"Uma falsa relação\" (Nova Escola, 2010): no eixo horizontal, as horas de estudo dos 7 aos 14 anos (de 4 500 a 9 000); no vertical, as notas no Pisa em matemática; o cruzamento dos eixos marca a média. Acima da média ficam Finlândia, Coreia do Sul, Japão, Holanda e Austrália; abaixo, da esquerda para a direita (menos horas para mais horas), Rússia, Portugal, México, Itália e Israel.\n\nDos países com notas abaixo da média, qual tem a maior quantidade de horas de estudo?",
        "**Abaixo da média** são os países que ficam **abaixo do eixo horizontal**: Rússia, Portugal, México, Itália e Israel.\n\n**Maior quantidade de horas** é o que fica **mais à direita**. Entre esses, é **Israel**, um pouco à direita da Itália. Resposta **C**.",
        {"A": "A Finlândia fica acima da média (nota alta) e com poucas horas de estudo.",
         "B": "A Holanda fica acima da média, então não entra no grupo pedido.",
         "D": "O México tem a menor nota do gráfico, mas fica à esquerda de Itália e Israel: estuda menos horas que eles.",
         "E": "A Rússia está abaixo da média, mas é o país desse grupo mais à esquerda, ou seja, com menos horas."},
        "Quais países ficam abaixo da linha da média? Entre eles, qual está mais à direita no gráfico?",
        recs("177"),
        [cl(MAT, EST, DADOS, "Leitura de gráfico de dispersão com eixos cruzados na média"),
         cl(MAT, "Conhecimentos algébricos/geométricos", "plano cartesiano", "Localização de pontos em relação a eixos")],
        prof("177",
             "ler um gráfico com dois eixos e selecionar um ponto que satisfaz duas condições.",
             "os países estão nomeados no gráfico e a média é marcada pelo cruzamento dos eixos.",
             "é preciso aplicar as duas condições na ordem (primeiro abaixo da média, depois mais horas); Itália e Israel ficam muito próximos no eixo das horas.",
             "A H10 pede identificar relações entre grandezas e unidades de medida: o aluno relaciona as horas de estudo e as notas de cada país no gráfico."),
        "Peça que os alunos montem um gráfico parecido com dados da turma (horas de sono e nota numa atividade) e discutam se há relação entre as duas grandezas.",
        "O Pisa é uma avaliação internacional aplicada a estudantes de 15 anos; o Brasil participa e os resultados são divulgados pelo Inep.",
        recsp("177"),
        fontes("177")),
    "178": mc(
        "Um restaurante serve bebidas em bandejas de **base quadrada**, de lado **l**. Os copos têm o formato da figura: largos em cima e com base menor. Na figura, AC é o raio da parte mais larga do copo (A no eixo, C na borda) e BD é o raio da base (B no eixo, D na borda). Sabe-se que **AC = (7/5)·BD**.\n\nQual é o menor valor da razão l/BD para que a bandeja carregue exatamente **quatro copos** de uma vez?",
        "Os quatro copos ficam em **2 fileiras de 2**. O que precisa caber **dentro** da bandeja são as **bases** dos copos; a parte larga fica no alto e pode passar da borda da bandeja, mas os copos vizinhos não podem se chocar.\n\n**Entre dois copos vizinhos:** as partes mais largas se encostam, então os eixos ficam a 2·AC de distância.\n\n**Nas pontas:** do eixo do copo até a borda da bandeja basta o raio da base, BD.\n\nLado da bandeja: l = BD + 2·AC + BD = 2·BD + 2·(7/5)·BD = (2 + 14/5)·BD = **(24/5)·BD**.\n\nl/BD = **24/5**. Resposta **D**.",
        {"A": SEMORIGEM,
         "B": "14/5 é só a distância entre os eixos de dois copos vizinhos (2·AC = 14/5·BD); faltam os raios das bases nas pontas.",
         "C": "Encosta as bases dos copos (l = 4·BD); mas as partes de cima, mais largas, se chocariam.",
         "E": "Coloca a parte mais larga dos copos inteira dentro da bandeja (l = 4·AC = 28/5·BD); para o menor valor basta que as bases caibam."},
        "O que precisa ficar dentro da bandeja: a base do copo ou a parte mais larga? Qual parte do copo encosta no copo vizinho?",
        recs("178"),
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Dimensionamento com circunferências tangentes"),
         cl(MAT, GEO, "circunferências", "Raio e diâmetro em arranjo de copos")],
        prof("178",
             "dimensionar a bandeja a partir das medidas do copo, distinguindo o que encosta (a parte larga) do que precisa caber (a base).",
             "a razão AC = (7/5)·BD é dada e as contas são simples.",
             "a questão exige interpretar a situação real: as bordas podem passar da bandeja, mas os copos não podem se chocar; quem exige a borda inteira dentro da bandeja marca E, e quem encosta as bases marca C.",
             "A H9 pede utilizar conhecimentos geométricos de espaço e forma na seleção de argumentos propostos como solução de problemas do cotidiano: o aluno argumenta qual tamanho de bandeja resolve o problema."),
        "Use quatro copos largos em cima e uma folha de papel e peça que os alunos achem o menor quadrado de papel em que as bases cabem sem que os copos se choquem.",
        "Embalagens e bandejas são projetadas para aproveitar o espaço; garrafas e copos com partes de larguras diferentes exigem atenção ao ponto em que encostam.",
        recsp("178"),
        fontes("178")),
    "179": mc(
        "Dois postes verticais, AC de **4 m** e BD de **6 m**, ficam nas pontas A e B de um trecho de solo AB. Dois cabos de aço ligam A ao topo D e B ao topo C, cruzando-se no ponto E. Uma haste vertical EF vai do cruzamento E até o solo (F em AB).\n\nQual deve ser o comprimento da haste EF?",
        "Chame de h o comprimento EF e de d a distância AB.\n\n**Triângulos ABD e AFE** (semelhantes, porque EF e BD são verticais): EF/BD = AF/AB → h/6 = AF/d.\n\n**Triângulos BAC e BFE** (semelhantes, porque EF e AC são verticais): EF/AC = FB/AB → h/4 = FB/d.\n\nSomando: h/6 + h/4 = (AF + FB)/d = d/d = 1 → h·(2 + 3)/12 = 1 → **h = 12/5 = 2,4 m**. Resposta **C**.\n\n(Repare que o resultado não depende da distância entre os postes.)",
        {"A": SEMORIGEM,
         "B": "2 é a diferença entre os postes (6 − 4), que não tem relação com a altura do cruzamento.",
         "D": SEMORIGEM,
         "E": "2√6 ≈ 4,9 é a média geométrica √(4 × 6); a haste fica abaixo dos dois postes, então não pode passar de 4 m."},
        "Encontre dois pares de triângulos semelhantes: um com o poste de 6 m e outro com o de 4 m. O que acontece se você somar as duas proporções?",
        recs("179"),
        [cl(MAT, GEO, "congruência e semelhança de triângulos", "Semelhança com cabos cruzados"),
         cl(MAT, GEO, "teorema de Tales", "Proporção entre segmentos paralelos")],
        prof("179",
             "usar semelhança de triângulos para calcular a altura do cruzamento de dois cabos.",
             "a figura mostra os triângulos e os postes têm medidas inteiras.",
             "a distância AB não é dada, e o aluno precisa perceber que ela se cancela ao somar as proporções.",
             "A H8 pede resolver situação-problema que envolva conhecimentos geométricos de espaço e forma: o aluno usa semelhança para dimensionar a haste."),
        "Peça que os alunos montem a situação com dois lápis de alturas diferentes e dois barbantes, meçam a altura do cruzamento e comparem com a fórmula.",
        "Estruturas com cabos cruzados, como as de pontes e torres, usam semelhança de triângulos no cálculo das peças de sustentação.",
        recsp("179"),
        fontes("179")),
    "180": mc(
        "Uma gangorra é uma tábua fixada no ponto central (pivô); as pessoas nas pontas A e B se impulsionam e a tábua sobe e desce. A e B ficam à mesma distância do pivô.\n\nQual é a **projeção ortogonal** da trajetória dos pontos A e B sobre o plano do chão, com a gangorra em movimento?\n\n(As alternativas mostram, sobre as letras A e B: A) dois pontos; B) dois segmentos horizontais; C) dois arcos; D) dois segmentos verticais; E) duas linhas em forma de V.)",
        "**Trajetória:** cada ponta gira em torno do pivô, descrevendo um **arco de circunferência** num plano vertical.\n\n**Projeção ortogonal no chão:** é a \"sombra\" do movimento com a luz vindo de cima, na vertical. O arco sobe e desce, mas sua sombra no chão só avança e recua na direção da tábua: vira um **segmento de reta** no chão, na direção da gangorra.\n\nA alternativa **B** mostra esses dois segmentos. Resposta **B**.",
        {"A": "Um ponto seria a projeção de um movimento só vertical; mas as pontas também se aproximam e se afastam do pivô ao girar.",
         "C": "Os arcos são a trajetória vista de lado, e não a projeção no chão.",
         "D": "Segmentos verticais mostram só o sobe e desce, que desaparece quando se projeta no chão.",
         "E": SEMORIGEM},
        "Imagine uma lanterna bem acima da gangorra, apontada para baixo. Que desenho a sombra da ponta faz no chão enquanto ela sobe e desce?",
        recs("180"),
        [cl(MAT, GEO, FIG, "Projeção ortogonal de uma trajetória"),
         cl(MAT, GEO, "circunferências", "Arco descrito por um ponto em rotação")],
        prof("180",
             "determinar a projeção ortogonal no chão de uma trajetória em forma de arco.",
             "a gangorra é conhecida e as alternativas mostram desenhos simples.",
             "o aluno precisa separar a trajetória (arco, visto de lado) da projeção no chão (segmento); quem desenha a vista lateral marca C.",
             "A H6 pede interpretar a localização e a movimentação de pessoas/objetos no espaço tridimensional e sua representação no espaço bidimensional: o aluno representa no chão o movimento das pontas."),
        "Com uma lanterna e uma régua presa no meio, peça que os alunos girem a régua e observem a sombra das pontas numa folha no chão.",
        "Desenhos técnicos usam projeções ortogonais (vistas de cima, de frente e de lado) para representar objetos e movimentos em papel.",
        recsp("180"),
        fontes("180")),
}

salvar(PROVA, F)
