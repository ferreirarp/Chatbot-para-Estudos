#!/usr/bin/env python3
"""ENEM 2012, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 171 a 180 (Matemática)."""
from base import cl, mc, salvar
from r2012reg_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 26/12/2026 (endereços da lista docs/status/listas/descomplica_2012_D2.txt).
# Em todas as 10, a frase "A resposta correta da questão N do segundo dia do Enem 2012 ... é a alternativa X"
# traz o número certo da questão e a letra do gabarito oficial.
registrar("171", "em-20-de-fevereiro-de-2011-ocorreu-grande-erupcao-vulcao-bulusan-nas-filipinas/")
registrar("172", "agencia-espacial-norte-americana-nasa-informou-que-o-asteroide-yu-55-cruzou-o-espaco/")
registrar("173", "ha-em-virtude-da-demanda-crescente-de-economia-de-agua-equipamentos-e-utensilios/")
registrar("174", "tabela-seguir-mostra-evolucao-da-receita-bruta-anual-nos-tres-ultimos-anos-de-cinco/")
registrar("175", "um-laboratorio-realiza-exames-em-que-e-possivel-observar-taxa-de-glicose-de-uma-pessoa/")
registrar("176", "um-produtor-de-cafe-irrigado-em-minas-gerais-recebeu-um-relatorio-de-consultoria-estatistica/")
registrar("177", "o-designer-portugues-miguel-neiva-criou-um-sistema-de-simbolos-que-permite-que-pessoas-daltonicas/")
registrar("178", "jose-paulo-e-antonio-estao-jogando-dados-nao-viciados-nos-quais-em-cada-uma-das-seis-faces/")
registrar("179", "o-grafico-apresenta-o-comportamento-de-emprego-formal-surgido-segundo-o-caged-no-periodo/")
registrar("180", "ceramica-possui-propriedade-da-contracao-que-consiste-na-evaporacao-da-agua-existente/")

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ESC = "grandezas, unidades de medida e escalas"
VOL = "comprimentos, áreas e volumes"
RAZ = "razões e proporções"
DADOS = "representação e análise de dados"
PROB = "noções de probabilidade"
OPER = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
PORC = "porcentagem e juros"
CONT = "princípios de contagem"
MEDIA = "medidas de tendência central (médias, moda e mediana)"
DESV = "desvios e variância"

F = {
    "171": mc(
        "Em 20 de fevereiro de 2011, o vulcão Bulusan, nas Filipinas, teve uma grande erupção. Pelo GPS (Sistema de Posicionamento Global), sua longitude é **124° 3' 0\"** a leste do Meridiano de Greenwich. Dado: 1° = 60' (minutos) e 1' = 60\" (segundos).\n\nA pergunta: como fica essa longitude na forma decimal?\n\nA) 124,02°\nB) 124,05°\nC) 124,20°\nD) 124,30°\nE) 124,50°",
        "Os graus já estão inteiros (124°); falta transformar os minutos:\n\n3' = 3 ÷ 60 graus = **0,05°**\n\nLongitude: 124 + 0,05 = **124,05°**. Resposta **B**.",
        {"A": "Não corresponde a 3 ÷ 60; 0,02° seriam 1,2'.",
         "C": "Não corresponde a 3 ÷ 60; 0,20° seriam 12'.",
         "D": "Escreve os 3 minutos como décimo de grau, como se 1° tivesse 10 minutos.",
         "E": "Não corresponde a 3 ÷ 60; 0,50° seriam 30'."},
        "Um grau tem 60 minutos. Que fração do grau são 3 minutos?",
        recs("171"),
        [cl(MAT, GEO, ESC, "Conversão de minutos de grau em decimal"),
         cl(MAT, NUM, OPER, "Divisão e números decimais")],
        prof("171",
             "converter minutos de arco em fração decimal do grau.",
             "só há minutos a converter; os segundos são zero.",
             "o aluno pode tratar a notação sexagesimal como decimal (D).",
             "A H10 pede identificar relações entre grandezas e unidades de medida; aqui o passo decisivo é usar a relação 1° = 60'."),
        "Compare com as horas: 1 h 30 min são 1,5 h, e não 1,3 h. Peça que os alunos convertam outras coordenadas de mapas.",
        "O vulcão Bulusan fica na ilha de Luzon, nas Filipinas, país do Círculo de Fogo do Pacífico, região de muitos vulcões e terremotos.",
        recsp("171"),
        fontes("171")),
    "172": mc(
        "A NASA informou que o asteroide YU 55 passou entre a Terra e a Lua em novembro de 2011. A ilustração mostra a Terra, a órbita da Lua e o caminho do asteroide, com a indicação **\"Proximidade da Terra: 325 mil km\"**, a menor distância entre o asteroide e a superfície da Terra. O asteroide tem cerca de 400 m de diâmetro.\n\nA pergunta: qual é essa menor distância em notação científica?\n\nA) 3,25 × 10² km\nB) 3,25 × 10³ km\nC) 3,25 × 10⁴ km\nD) 3,25 × 10⁵ km\nE) 3,25 × 10⁶ km",
        "325 mil = 325 000 = 3,25 × 100 000 = **3,25 × 10⁵ km**. Resposta **D**.",
        {"A": "3,25 × 10² = 325 km: esquece o \"mil\".",
         "B": "3,25 × 10³ = 3 250 km: cem vezes menos que a distância certa.",
         "C": "3,25 × 10⁴ = 32 500 km: uma casa a menos.",
         "E": "3,25 × 10⁶ = 3 250 000 km: mais de oito vezes a distância da Terra à Lua."},
        "Escreva 325 mil com todos os zeros. Quantas casas a vírgula anda para ficar 3,25?",
        recs("172"),
        [cl(MAT, NUM, OPER, "Notação científica"),
         cl(MAT, GEO, ESC, "Grandes distâncias")],
        prof("172",
             "escrever em notação científica um número lido na ilustração.",
             "a distância está escrita na figura.",
             "o aluno precisa transformar \"mil\" em potência de 10 e contar as casas.",
             "A H1 pede reconhecer, no contexto social, diferentes significados e representações dos números; aqui o passo decisivo é passar de \"325 mil\" para potência de 10."),
        "Peça que os alunos escrevam em notação científica a distância Terra-Lua e Terra-Sol e comparem com a do asteroide.",
        "A distância média da Terra à Lua é de cerca de 384 mil km; o asteroide passou mais perto do que a Lua.",
        recsp("172"),
        fontes("172")),
    "173": mc(
        "Uma bacia sanitária **ecológica** gasta **6 litros** por descarga, e uma comum gasta **15 litros** (dados da ABNT, Associação Brasileira de Normas Técnicas). Uma bacia comum gasta cerca de **60 litros por dia**.\n\nA pergunta: qual é a economia diária de água ao trocar a bacia comum pela ecológica?\n\nA) 24 litros\nB) 36 litros\nC) 40 litros\nD) 42 litros\nE) 50 litros",
        "- Descargas por dia: 60 ÷ 15 = **4**.\n- Gasto com a ecológica: 4 × 6 = **24 litros**.\n- Economia: 60 − 24 = **36 litros**.\n\nResposta **B**.",
        {"A": "É o gasto diário da bacia ecológica, não a economia.",
         "C": "Não sai de 60 − 4 × 6; a economia é 36 litros.",
         "D": "Não sai de 60 − 4 × 6; a economia é 36 litros.",
         "E": "Não sai de 60 − 4 × 6; a economia é 36 litros."},
        "Quantas descargas por dia a bacia comum dá para gastar 60 litros? Quanto a ecológica gastaria com o mesmo número de descargas?",
        recs("173"),
        [cl(MAT, NUM, RAZ, "Proporção direta entre descargas e litros"),
         cl(MAT, NUM, OPER, "Problema de várias etapas")],
        prof("173",
             "calcular a economia diária a partir do número de descargas.",
             "as divisões são exatas.",
             "o aluno pode parar no gasto da ecológica (A) e não fazer a subtração.",
             "A H16 pede resolver situação-problema envolvendo a variação de grandezas direta ou inversamente proporcionais; aqui o passo decisivo é manter o número de descargas e trocar o gasto por descarga."),
        "Peça que os alunos estimem o gasto de água da escola com descargas e calculem a economia com bacias ecológicas.",
        "Bacias com caixa acoplada de 6 litros por descarga passaram a ser padrão nas construções novas no Brasil.",
        recsp("173"),
        fontes("173")),
    "174": mc(
        "A tabela mostra a receita bruta anual, em milhares de reais, de cinco microempresas (ME) à venda:\n\n| ME | 2009 | 2010 | 2011 |\n|---|---|---|---|\n| Alfinetes V | 200 | 220 | 240 |\n| Balas W | 200 | 230 | 200 |\n| Chocolates X | 250 | 210 | 215 |\n| Pizzaria Y | 230 | 230 | 230 |\n| Tecelagem Z | 160 | 210 | 245 |\n\nUm investidor vai comprar as **duas empresas de maior média anual** nesses três anos.\n\nA pergunta: quais empresas ele escolhe?\n\nA) Balas W e Pizzaria Y\nB) Chocolates X e Tecelagem Z\nC) Pizzaria Y e Alfinetes V\nD) Pizzaria Y e Chocolates X\nE) Tecelagem Z e Alfinetes V",
        "Médias (soma ÷ 3):\n\n- Alfinetes V: 660 ÷ 3 = 220\n- Balas W: 630 ÷ 3 = 210\n- Chocolates X: 675 ÷ 3 = **225**\n- Pizzaria Y: 690 ÷ 3 = **230**\n- Tecelagem Z: 615 ÷ 3 = 205\n\nAs duas maiores são **Pizzaria Y** e **Chocolates X**. Resposta **D**.",
        {"A": "Balas W tem média 210, abaixo de Chocolates X (225) e Alfinetes V (220).",
         "B": "Tecelagem Z tem a menor média (205), apesar de ter a maior receita em 2011.",
         "C": "Alfinetes V (220) fica em terceiro, atrás de Chocolates X (225).",
         "E": "Escolhe as empresas que mais cresceram, não as de maior média."},
        "Some as três receitas de cada empresa. Como todas são divididas por 3, basta comparar as somas.",
        recs("174"),
        [cl(MAT, EST, MEDIA, "Média aritmética"),
         cl(MAT, EST, DADOS, "Leitura de tabela")],
        prof("174",
             "calcular e comparar as médias de cinco empresas.",
             "todas as médias são exatas, e comparar somas já basta.",
             "o aluno pode se deixar levar pelo crescimento (E) ou pelo valor de 2011 (B).",
             "A H29 pede utilizar conhecimentos de estatística e probabilidade como recurso para a construção de argumentação; aqui o passo decisivo é usar a média como critério, e não a tendência."),
        "Discuta com a turma se a média é o melhor critério: uma empresa que cresce todo ano seria uma compra melhor?",
        "No Brasil, a classificação de microempresa depende da receita bruta anual, com limites definidos em lei.",
        recsp("174"),
        fontes("174")),
    "175": mc(
        "Um laboratório classifica a taxa de glicose no sangue assim:\n\n- **Hipoglicemia**: até 70 mg/dL\n- **Normal**: mais de 70 e até 100 mg/dL\n- **Pré-diabetes**: mais de 100 e até 125 mg/dL\n- **Diabetes melito**: mais de 125 e até 250 mg/dL\n- **Hiperglicemia**: mais de 250 mg/dL\n\nUm paciente com taxa de **300 mg/dL** fez um tratamento em duas etapas: na primeira reduziu a taxa em **30%** e na segunda em **10%**.\n\nA pergunta: em que categoria ele ficou depois das duas reduções?\n\nA) hipoglicemia\nB) normal\nC) pré-diabetes\nD) diabetes melito\nE) hiperglicemia",
        "Cada redução vale sobre o valor **da etapa anterior**:\n\n- 1ª etapa: 300 × 0,70 = **210 mg/dL**\n- 2ª etapa: 210 × 0,90 = **189 mg/dL**\n\n189 está entre 125 e 250: **diabetes melito**. Resposta **D**.",
        {"A": "Seria preciso chegar a 70 mg/dL ou menos; a taxa ficou em 189.",
         "B": "Seria preciso chegar a 100 mg/dL ou menos; a taxa ficou em 189.",
         "C": "Seria preciso chegar a 125 mg/dL ou menos; a taxa ficou em 189.",
         "E": "É a categoria de antes do tratamento (300 mg/dL); depois das reduções a taxa ficou abaixo de 250."},
        "Calcule 70% de 300 e depois 90% do resultado. Em que faixa do quadro cai o valor final?",
        recs("175"),
        [cl(MAT, NUM, PORC, "Reduções percentuais sucessivas"),
         cl(MAT, EST, DADOS, "Leitura de quadro de faixas")],
        prof("175",
             "aplicar dois descontos percentuais sucessivos e localizar o resultado numa faixa.",
             "mesmo quem soma os descontos (40%) chega a 180, na mesma faixa.",
             "o aluno precisa ler com cuidado os limites \"maior que\" e \"menor ou igual\" do quadro.",
             "A H25 pede resolver problema com dados apresentados em tabelas ou gráficos; aqui o passo decisivo é aplicar as reduções e comparar o resultado com as faixas do quadro."),
        "Mostre que dois descontos de 30% e 10% não equivalem a um de 40%: compare 189 com 180.",
        "O diabetes é uma doença crônica comum no Brasil; o exame de glicemia em jejum é usado no diagnóstico.",
        recsp("175"),
        fontes("175")),
    "176": mc(
        "Um produtor de café recebeu um relatório estatístico: os **talhões** (lotes de plantação) têm a mesma área de **30 000 m²**, e o **desvio padrão** das produções foi de **90 kg por talhão**. Ele precisa informar a **variância** em **(sacas de 60 kg por hectare)²**, sabendo que 1 hectare = 10 000 m².\n\nA pergunta: qual é a variância em (sacas/hectare)²?\n\nA) 20,25\nB) 4,50\nC) 0,71\nD) 0,50\nE) 0,25",
        "Primeiro converta o desvio padrão; depois eleve ao quadrado:\n\n- Cada talhão tem 30 000 ÷ 10 000 = **3 hectares**. Então 90 kg/talhão = 90 ÷ 3 = **30 kg/hectare**.\n- Em sacas: 30 ÷ 60 = **0,5 saca/hectare**.\n- A **variância** é o quadrado do desvio padrão: 0,5² = **0,25**.\n\nResposta **E**.",
        {"A": "Multiplica por 3 em vez de dividir (90 ÷ 60 × 3 = 4,5) e depois eleva ao quadrado (4,5² = 20,25).",
         "B": "Multiplica por 3 em vez de dividir (90 ÷ 60 × 3 = 4,5) e não eleva ao quadrado.",
         "C": "É a raiz quadrada de 0,5, e não o quadrado.",
         "D": "É o desvio padrão convertido; falta elevar ao quadrado para obter a variância."},
        "Quantos hectares tem um talhão? Converta o desvio padrão para sacas por hectare. Como a variância se relaciona com o desvio padrão?",
        recs("176"),
        [cl(MAT, EST, DESV, "Variância como quadrado do desvio padrão"),
         cl(MAT, GEO, ESC, "Conversão de unidades (kg, sacas, m², hectare)")],
        prof("176",
             "converter o desvio padrão para outra unidade e obter a variância.",
             "as conversões são divisões exatas.",
             "o aluno precisa saber que a variância é o quadrado do desvio padrão e acertar o sentido da conversão de área.",
             "A H27 pede calcular medidas de tendência central ou de dispersão; aqui o passo decisivo é converter antes e elevar ao quadrado depois."),
        "Dê aos alunos as produções de alguns talhões, peça que calculem o desvio padrão em kg/talhão e em sacas/hectare e comparem.",
        "Minas Gerais é o maior estado produtor de café do Brasil, e o café é vendido em sacas de 60 kg.",
        recsp("176"),
        fontes("176")),
    "177": mc(
        "O designer português Miguel Neiva criou um sistema de símbolos para que pessoas daltônicas identifiquem cores:\n\n- Há um símbolo para cada **cor primária** (azul, amarelo e vermelho).\n- Juntar dois símbolos indica uma **cor secundária** (por exemplo, verde = amarelo + azul).\n- **Preto** é um quadradinho cheio e **branco**, um quadradinho vazio.\n- Os símbolos de preto e branco podem ser associados aos de uma cor para indicar se ela é **escura** ou **clara**.\n\nA pergunta: quantas cores podem ser representadas pelo sistema?\n\nA) 14\nB) 18\nC) 20\nD) 21\nE) 23",
        "- Cores primárias: **3**.\n- Secundárias (pares de primárias): azul + amarelo, azul + vermelho, amarelo + vermelho = **3**.\n- Essas 6 cores podem aparecer de 3 jeitos: pura, clara (com branco) ou escura (com preto): 6 × 3 = **18**.\n- Mais o preto e o branco: 18 + 2 = **20**.\n\nResposta **C**.",
        {"A": "Conta só as versões clara e escura (6 × 2 = 12) e soma preto e branco, esquecendo a cor pura.",
         "B": "Conta as 18 cores, mas esquece o preto e o branco.",
         "D": "Não corresponde à contagem 6 × 3 + 2.",
         "E": "Não corresponde à contagem 6 × 3 + 2."},
        "Quantas cores existem antes de usar o preto e o branco? De quantos jeitos cada uma pode aparecer?",
        recs("177"),
        [cl(MAT, NUM, CONT, "Contagem por casos (princípio multiplicativo)"),
         cl(MAT, NUM, OPER, "Problema de contagem")],
        prof("177",
             "contar as cores do sistema organizando os casos.",
             "o texto descreve as regras passo a passo.",
             "o aluno precisa lembrar de contar a cor pura, a clara e a escura, e ainda o preto e o branco.",
             "A H3 pede resolver situação-problema envolvendo conhecimentos numéricos; aqui o passo decisivo é organizar a contagem em etapas."),
        "Peça que os alunos desenhem os símbolos de todas as 20 cores numa tabela de 6 linhas e 3 colunas, mais preto e branco.",
        "O sistema de Miguel Neiva chama-se ColorADD e é usado em materiais escolares, mapas de transporte e etiquetas.",
        recsp("177"),
        fontes("177")),
    "178": mc(
        "José, Paulo e Antônio jogam, cada um, **dois dados** comuns (faces de 1 a 6). José aposta que a soma será **7**, Paulo aposta em **4** e Antônio, em **8**.\n\nA pergunta: quem tem a maior probabilidade de acertar?\n\nA) Antônio, porque sua soma é a maior.\nB) José e Antônio, porque há 6 possibilidades para cada um e só 4 para Paulo.\nC) José e Antônio, porque há 3 possibilidades para cada um e só 2 para Paulo.\nD) José, porque há 6 possibilidades para sua soma, 5 para a de Antônio e só 3 para a de Paulo.\nE) Paulo, porque sua soma é a menor.",
        "Os dois dados são diferentes, então (1, 6) e (6, 1) são resultados distintos. São 36 resultados possíveis:\n\n- Soma 7: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1) = **6**\n- Soma 8: (2,6), (3,5), (4,4), (5,3), (6,2) = **5**\n- Soma 4: (1,3), (2,2), (3,1) = **3**\n\nJosé tem a maior chance (6/36). Resposta **D**.",
        {"A": "A probabilidade não aumenta com o tamanho da soma; a soma 8 tem menos casos que a 7.",
         "B": "A soma 8 tem 5 casos, e não 6; a soma 4 tem 3, e não 4.",
         "C": "Conta pares sem ordem ({1,6} como um só caso); com dois dados, (1,6) e (6,1) são resultados diferentes.",
         "E": "A soma 4 é das menos prováveis: só 3 dos 36 resultados."},
        "Monte uma tabela 6 × 6 com as somas dos dois dados. Quantas casas têm 7? E 8? E 4?",
        recs("178"),
        [cl(MAT, EST, PROB, "Probabilidade com dois dados"),
         cl(MAT, NUM, CONT, "Contagem de pares ordenados")],
        prof("178",
             "contar os resultados favoráveis a cada soma no lançamento de dois dados.",
             "a tabela 6 × 6 resolve de forma visual.",
             "o aluno costuma contar pares sem ordem (C) ou achar que somas maiores são mais prováveis (A).",
             "A H29 pede utilizar conhecimentos de estatística e probabilidade como recurso para a construção de argumentação; aqui o passo decisivo é tratar os dois dados como distintos."),
        "Faça os alunos jogarem dois dados 100 vezes em grupos, registrarem as somas e compararem com as contagens da tabela.",
        "Em muitos jogos de tabuleiro com dois dados, a soma 7 é a mais frequente, o que influencia as regras.",
        recsp("178"),
        fontes("178")),
    "179": mc(
        "O gráfico mostra os empregos formais criados no Brasil de janeiro a outubro de 2010, segundo o CAGED (Cadastro Geral de Empregados e Desempregados):\n\n| Mês | Empregos |\n|---|---|\n| Jan | 181 419 |\n| Fev | 209 425 |\n| Mar | 266 415 |\n| Abr | 305 068 |\n| Mai | 298 041 |\n| Jun | 212 952 |\n| Jul | 181 796 |\n| Ago | 299 415 |\n| Set | 246 875 |\n| Out | 204 804 |\n\nA pergunta: qual é a parte inteira da **mediana** desses valores?\n\nA) 212 952\nB) 229 913\nC) 240 621\nD) 255 496\nE) 298 041",
        "A mediana exige os valores **em ordem**:\n\n181 419 · 181 796 · 204 804 · 209 425 · **212 952** · **246 875** · 266 415 · 298 041 · 299 415 · 305 068\n\nSão 10 valores (número par): a mediana é a média dos dois do meio:\n\n(212 952 + 246 875) ÷ 2 = 459 827 ÷ 2 = 229 913,5\n\nParte inteira: **229 913**. Resposta **B**.",
        {"A": "É só o 5º valor em ordem; com 10 valores, a mediana é a média do 5º e do 6º.",
         "C": "É a média aritmética dos 10 meses (2 406 210 ÷ 10), não a mediana.",
         "D": "É a média dos dois valores do meio **sem ordenar** (maio e junho).",
         "E": "É o 5º valor na ordem dos meses, sem ordenar os dados."},
        "Coloque os 10 valores em ordem crescente. Quais ficam no meio?",
        recs("179"),
        [cl(MAT, EST, MEDIA, "Mediana com número par de dados"),
         cl(MAT, EST, DADOS, "Leitura de gráfico de linhas")],
        prof("179",
             "calcular a mediana de 10 valores lidos num gráfico.",
             "os valores estão escritos no gráfico.",
             "o aluno costuma esquecer de ordenar (D, E) ou confundir mediana com média (C).",
             "A H27 pede calcular medidas de tendência central ou de dispersão de dados expressos em gráficos; aqui o passo decisivo é ordenar os valores antes de achar o meio."),
        "Peça que os alunos calculem média e mediana do mesmo conjunto e discutam por que dão valores diferentes.",
        "O CAGED é o registro mensal de admissões e demissões com carteira assinada, mantido pelo Ministério do Trabalho.",
        recsp("179"),
        fontes("179")),
    "180": mc(
        "Ao ser cozida, a cerâmica de argila perde água e **encolhe**: suas dimensões lineares (comprimento, largura, altura) diminuem **20%**. Uma travessa de argila tem forma de **cubo de aresta a** e volume V.\n\nA pergunta: depois do cozimento, o volume fica\n\nA) 20% menor que V, porque o volume do cubo é diretamente proporcional ao lado.\nB) 36% menor que V, porque a área da base diminui de a² para ((1 − 0,2)a)².\nC) 48,8% menor que V, porque o volume diminui de a³ para (0,8a)³.\nD) 51,2% menor que V, porque cada lado diminui para 80% do comprimento original.\nE) 60% menor que V, porque cada lado diminui 20%.",
        "Cada aresta passa a medir 0,8a. O novo volume é:\n\n(0,8a)³ = 0,512 · a³ = 0,512 V\n\nO volume ficou com **51,2%** do original, ou seja, **48,8% menor**. Resposta **C**.",
        {"A": "O volume do cubo depende do cubo da aresta (a³), não da aresta.",
         "B": "36% é a redução da área de uma face (1 − 0,8² = 0,36), não do volume.",
         "D": "51,2% é quanto **sobra** do volume, não quanto ele diminui.",
         "E": "Soma as três reduções de 20% (3 × 20%), mas porcentagens sobre medidas que se multiplicam não se somam."},
        "Se a aresta vira 0,8a, quanto vale o novo volume? Que porcentagem do volume antigo ele representa?",
        recs("180"),
        [cl(MAT, GEO, VOL, "Volume do cubo e redução linear"),
         cl(MAT, NUM, PORC, "Variação percentual")],
        prof("180",
             "relacionar a redução linear de 20% com a redução do volume do cubo.",
             "as alternativas trazem as justificativas, o que ajuda a conferir o raciocínio.",
             "o aluno precisa distinguir \"fica com 51,2%\" de \"diminui 51,2%\" (D).",
             "A H17 pede analisar informações envolvendo a variação de grandezas como recurso para a construção de argumentação; aqui o passo decisivo é elevar o fator 0,8 ao cubo."),
        "Monte um cubo com 125 cubinhos (5 × 5 × 5) e outro com 64 (4 × 4 × 4): o lado diminuiu 20% e o volume, de 125 para 64.",
        "Olarias e ceramistas levam em conta a contração da argila ao fazer as peças maiores antes de levá-las ao forno.",
        recsp("180"),
        fontes("180")),
}

salvar(PROVA, F)
