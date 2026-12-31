#!/usr/bin/env python3
"""ENEM 2011, 2ª aplicação, 2º dia (caderno 6): fichas das questões 171 a 180 (Matemática)."""
from base import cl, mc, salvar
from r2011rea_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 31/12/2026 (finais da lista docs/status/listas/descomplica_2011rea_D2.txt).
# Nas 10, a frase "A resposta correta da questão N ... é a alternativa X" traz a mesma letra do banco.
registrar("171", "torre-de-hanoi-e-um-jogo-que-tem-o-objetivo-de-mover-todos-os-discos-de-uma-haste-para-outra/")
registrar("172", "o-quadro-indica-quantidade-de-pontos-marcados-em-quatro-partidas-por-cinco-jogadores-de-uma/")
registrar("173", "fabiana-murer-garante-mais-uma-medalha-de-ouro-na-noruega-atleta-brasileira-saltou-460-m/")
registrar("174", "numa-sementeira-cinco-canteiros-quadrados-serao-preparados-para-plantar-em-cada-um-dois-tipos/")
registrar("175", "toda-esfera-visivel-ao-longo-ano-nos-hemisferios-celestes-norte-e-sul-esta-dividida-em-88/")
registrar("176", "celia-e-uma-confeiteira-renomada-na-pequena-cidade-onde-mora-herdou-de-sua-avo-uma-receita/")
registrar("177", "o-grafico-faz-uma-comparacao-entre-os-crescimentos-das-acoes-da-vale-e-da-ibovespa-de-janeiro/")
registrar("178", "um-caminhao-precisa-recolher-o-lixo-das-ruas-de-um-certo-bairro-por-questoes-economicas/")
registrar("179", "na-zona-rural-utilizacao-de-unidades-de-medida-como-o-hectare-e-bastante-comum/")
registrar("180", "de-acordo-com-os-numeros-divulgados-pela-agencia-nacional-de-telecomunicacoes-anatel/")

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
OPER = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
RAZ = "razões e proporções"
PORC = "porcentagem e juros"
SEQ = "sequências e progressões"
CONT = "princípios de contagem"
DESV = "desvios e variância"
MEDIAS = "medidas de tendência central (médias, moda e mediana)"
DADOS = "representação e análise de dados"
ESC = "grandezas, unidades de medida e escalas"
AREAS = "comprimentos, áreas e volumes"
FIG = "características das figuras geométricas planas e espaciais"
GRAF = "gráficos e funções"
FUNC = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"
SEM_CONTA = "Não identificamos a conta que leva a esse valor com os dados do enunciado."

F = {
    "171": mc(
        "A torre de Hanói é um jogo em que se movem todos os discos de uma haste para outra, com o menor número de movimentos, seguindo as regras: um disco maior não pode ficar sobre um menor; move-se um disco por vez; todo disco fica sempre numa das três hastes ou em movimento. A tabela relaciona o número de peças (X) e o número mínimo de movimentos (Y): 1 → 1; 2 → 3; 3 → 7; 4 → 15.\n\nA pergunta: qual é a relação entre X e Y?",
        "Os valores 1, 3, 7, 15 são uma unidade menores que as potências de 2: 2, 4, 8, 16.\n- X = 1: 2¹ − 1 = 1;\n- X = 2: 2² − 1 = 3;\n- X = 3: 2³ − 1 = 7;\n- X = 4: 2⁴ − 1 = 15.\n\nA relação é **Y = 2ˣ − 1**. Resposta **A**.",
        {"B": "Com X = 2 dá 2¹ = 2, e não 3.",
         "C": "Com X = 1 dá 2¹ = 2, e não 1.",
         "D": "Vale para X = 1 e X = 2, mas com X = 3 dá 5, e não 7.",
         "E": "Com X = 1 dá −2, um número negativo de movimentos."},
        "Some 1 a cada número de movimentos da tabela. Que números aparecem?",
        recs("171"),
        [cl(MAT, ALG, FUNC, "Função exponencial a partir de tabela"),
         cl(MAT, NUM, SEQ, "Padrão numérico")],
        prof("171",
             "identificar a lei exponencial que relaciona o número de peças ao número mínimo de movimentos.",
             "basta testar cada fórmula com os valores da tabela.",
             "D atrai quem testa só as duas primeiras linhas; é preciso conferir com todas.",
             "A H19 pede identificar representações algébricas que expressem a relação entre grandezas; aqui o passo decisivo é reconhecer as potências de 2 escondidas na sequência 1, 3, 7, 15."),
        "Peça que os alunos joguem a torre de Hanói (com moedas de tamanhos diferentes) com 3 peças e confiram que o mínimo é 7 movimentos.",
        "A torre de Hanói é usada em cursos de computação para ensinar algoritmos recursivos.",
        recsp("171"),
        fontes("171")),
    "172": mc(
        "O quadro mostra os pontos marcados por cinco jogadores de basquete em quatro partidas:\n\n| Jogador | 1ª | 2ª | 3ª | 4ª |\n|---|---|---|---|---|\n| A | 31 | 22 | 18 | 9 |\n| B | 15 | 25 | 25 | 15 |\n| C | 20 | 23 | 19 | 18 |\n| D | 18 | 22 | 24 | 16 |\n| E | 17 | 19 | 20 | 24 |\n\nTodos tiveram a mesma média por partida, e o técnico escolheu o de maior regularidade.\n\nA pergunta: qual jogador ele escolheu?",
        "Todos têm média 80 ÷ 4 = 20. O mais regular é o que se afasta menos dessa média. Somando os quadrados dos desvios em relação a 20:\n- A: 11² + 2² + 2² + 11² = 250;\n- B: 5² + 5² + 5² + 5² = 100;\n- **C: 0² + 3² + 1² + 2² = 14**;\n- D: 2² + 2² + 4² + 4² = 40;\n- E: 3² + 1² + 0² + 4² = 26.\n\nO jogador C tem a menor variância: é o mais regular. Resposta **C**.",
        {"A": "A tem os pontos mais espalhados (de 9 a 31): é o menos regular.",
         "B": "B varia 5 pontos para cima e para baixo em todas as partidas (variância 100 ÷ 4 = 25), mais que C.",
         "D": "D varia até 4 pontos em relação à média (variância 40 ÷ 4 = 10), mais que C.",
         "E": "E varia até 4 pontos em relação à média (variância 26 ÷ 4 = 6,5), mais que C."},
        "A média de todos é 20. Quem tem pontos mais próximos de 20 em todas as partidas?",
        recs("172"),
        [cl(MAT, EST, DESV, "Variância e regularidade"),
         cl(MAT, EST, MEDIAS, "Média aritmética")],
        prof("172",
             "usar a dispersão (variância ou desvio) para escolher o jogador mais regular entre os de mesma média.",
             "C tem todos os valores muito perto de 20, o que já se vê no quadro.",
             "o aluno precisa saber que regularidade se mede pela dispersão, e não pela média.",
             "A H27 pede calcular medidas de tendência central ou de dispersão de um conjunto de dados expressos em uma tabela de frequências de dados agrupados (não em classes) ou em gráficos; aqui o passo decisivo é comparar as variâncias, já que as médias são iguais."),
        "Peça que os alunos comparem as notas de dois colegas com a mesma média e calculem qual deles foi mais regular.",
        "Treinadores e analistas esportivos usam estatísticas de regularidade, e não só médias, para avaliar atletas.",
        recsp("172"),
        fontes("172")),
    "173": mc(
        "Notícia (*Globo Esporte*): Fabiana Murer saltou 4,60 m numa etapa da Diamond League, na Noruega, e ficou em primeiro lugar no salto com vara. Classificação: 1º Fabiana Murer, 4,60 m; 2º Aleksandra Kiryashiva, 4,50 m; 3º Anna Rogowska, 4,40 m; 4º Monika Pyrek, 4,30 m.\n\nA pergunta: a diferença entre as marcas da 1ª e da 4ª colocadas pode ser comparada com a altura de que animal adulto?",
        "Diferença: 4,60 − 4,30 = 0,30 m = **30 cm**.\n\nEntre os animais, o que tem cerca de 30 cm de altura quando adulto é o **gato**. Resposta **A**.",
        {"B": "Um leão adulto tem bem mais de 30 cm de altura (cerca de 1 m nos ombros).",
         "C": "Uma pulga tem poucos milímetros.",
         "D": "Um elefante adulto tem alguns metros de altura.",
         "E": "Um gafanhoto tem poucos centímetros."},
        "Calcule a diferença em centímetros. Que animal tem mais ou menos essa altura?",
        recs("173"),
        [cl(MAT, GEO, ESC, "Diferença de medidas e estimativa"),
         cl(MAT, NUM, OPER, "Subtração com decimais")],
        prof("173",
             "calcular a diferença entre as marcas e compará-la com uma medida conhecida do cotidiano.",
             "a conta é uma subtração simples.",
             "o aluno precisa converter 0,30 m em 30 cm e ter noção do tamanho dos animais.",
             "A H13 pede avaliar o resultado de uma medição na construção de um argumento consistente; aqui o passo decisivo é dar sentido aos 30 cm comparando com algo conhecido."),
        "Peça que os alunos estimem a altura de objetos da sala e depois meçam com a régua para comparar.",
        "Fabiana Murer foi campeã mundial de salto com vara em 2011.",
        recsp("173"),
        fontes("173")),
    "174": mc(
        "Numa sementeira há cinco canteiros quadrados, cada um com 1 m², e as regiões sombreadas recebem sementes do tipo A; o resto recebe sementes do tipo B. Os sombreados são: (I) dois triângulos opostos formados pelas diagonais; (II) metade do quadrado, cortado pela diagonal; (III) um quadradinho num canto, de lado igual à metade do lado; (IV) um triângulo com base num lado e vértice no centro; (V) dois quadradinhos em cantos opostos, cada um de lado igual à metade do lado.\n\nA pergunta: qual é a área total, em m², reservada para as sementes do tipo B?",
        "Área do tipo A em cada canteiro:\n- I: 2 dos 4 triângulos das diagonais = **1/2**;\n- II: metade = **1/2**;\n- III: 1 dos 4 quadradinhos = **1/4**;\n- IV: 1 dos 4 triângulos das diagonais = **1/4**;\n- V: 2 dos 4 quadradinhos = **1/2**.\n\nTotal do tipo A: 0,5 + 0,5 + 0,25 + 0,25 + 0,5 = 2 m².\n\nTipo B: 5 − 2 = **3 m²**. Resposta **D**.",
        {"A": SEM_CONTA,
         "B": "É a área do tipo A (sombreada), e não a do tipo B.",
         "C": "É a metade da área total; mas as partes sombreadas não somam a metade.",
         "E": "É a área dos cinco canteiros inteiros."},
        "Em cada canteiro, que fração está sombreada? Some as frações e tire do total de 5 m².",
        recs("174"),
        [cl(MAT, GEO, AREAS, "Frações de área"),
         cl(MAT, NUM, OPER, "Soma de frações")],
        prof("174",
             "identificar a fração sombreada de cada canteiro e calcular a área restante.",
             "as frações são 1/2 e 1/4 e aparecem com clareza nas figuras.",
             "a pergunta pede a área do tipo B (não sombreada); quem calcula a sombreada marca B.",
             "A H10 pede identificar relações entre grandezas e unidades de medida; aqui o passo decisivo é relacionar cada parte sombreada à fração da área de 1 m²."),
        "Peça que os alunos dobrem quadrados de papel para montar os cinco canteiros e confiram as frações sombreadas.",
        "Hortas comunitárias e escolares dividem os canteiros por tipo de semente para organizar o plantio.",
        recsp("174"),
        fontes("174")),
    "175": mc(
        "Texto da *Scientific American Brasil*: o céu está dividido em 88 constelações. A área de uma constelação é medida em graus quadrados. Erídano, no hemisfério Sul, ocupa 1 138 graus quadrados; Norma, no mesmo hemisfério, não passa de 165 graus quadrados.\n\nA pergunta: num mapa do hemisfério celeste feito na escala 1:1 000, que áreas, em graus quadrados, ocuparão Erídano e Norma, respectivamente?",
        "O gabarito trata a escala 1:1 000 como divisão das áreas por 1 000:\n- Erídano: 1 138 ÷ 1 000 = **1,138**;\n- Norma: 165 ÷ 1 000 = **0,165**.\n\nResposta **C**.\n\nAtenção: numa escala, quem fica 1 000 vezes menor é o comprimento. A área fica 1 000 × 1 000 = 1 000 000 de vezes menor, o que daria 0,001138 e 0,000165, valores que não estão nas alternativas. A única alternativa que reduz as duas áreas na mesma proporção, com a divisão por 1 000, é a C.",
        {"A": "Divide 1 138 por 10 000 e 165 por 10 000: as duas áreas não foram divididas por 1 000.",
         "B": "Divide 1 138 por 10 000 e 165 por 1 000: as duas áreas foram reduzidas em proporções diferentes.",
         "D": "Multiplica por 10 em vez de reduzir: o mapa fica maior, e não menor.",
         "E": "Multiplica por 1 000 em vez de dividir: numa escala 1:1 000, o mapa é menor que o real."},
        "Num mapa em escala 1:1 000, as medidas ficam maiores ou menores? As duas áreas devem ser reduzidas na mesma proporção?",
        recs("175"),
        [cl(MAT, GEO, ESC, "Escala e redução de medidas"),
         cl(MAT, NUM, RAZ, "Divisão por potência de 10")],
        prof("175",
             "aplicar a escala para reduzir as duas áreas na mesma proporção.",
             "as alternativas erradas aumentam as áreas ou as reduzem em proporções diferentes.",
             "o gabarito aplica a escala diretamente à área (÷ 1 000), o que não é rigoroso: em escala linear 1:1 000, a área fica 1 000 000 de vezes menor.",
             "A H11 pede utilizar a noção de escalas na leitura de representação de situação do cotidiano; aqui o passo decisivo é reduzir as duas áreas pelo mesmo fator.",
             extra="O gabarito oficial (C) divide as áreas por 1 000. Com o significado usual de escala (razão entre comprimentos), a área ficaria dividida por 1 000², resultado que não aparece nas alternativas. Vale discutir com a turma a diferença entre escala de comprimento e razão entre áreas."),
        "Peça que os alunos desenhem um retângulo de 10 cm por 20 cm na escala 1:10 e comparem a razão entre os comprimentos e a razão entre as áreas.",
        "A União Astronômica Internacional definiu oficialmente os limites das 88 constelações no século XX.",
        recsp("175"),
        fontes("175")),
    "176": mc(
        "Célia faz brigadeiros com uma receita que enche uma panela cilíndrica de 40 cm de altura e 30 cm de diâmetro. Agora ela faz brigadeiros em forma de cone, em forminhas de 5 cm de altura e 1,5 cm de raio da base. (V do cilindro = πR²h; V do cone = πR²h/3.)\n\nA pergunta: quantos cones de brigadeiro Célia consegue obter com cada receita?",
        "Panela: raio = 30 ÷ 2 = 15 cm. V = π · 15² · 40 = π · 225 · 40 = **9 000π cm³**.\n\nForminha: V = π · 1,5² · 5 ÷ 3 = π · 2,25 · 5 ÷ 3 = **3,75π cm³**.\n\nNúmero de cones: 9 000π ÷ 3,75π = **2 400**. Resposta **C**.",
        {"A": SEM_CONTA,
         "B": "É 9 000π ÷ 11,25π = 800: calcula o volume da forminha sem dividir por 3, como se fosse um cilindro.",
         "D": SEM_CONTA,
         "E": "É 36 000π ÷ 3,75π = 9 600: usa o diâmetro da panela (30 cm) como se fosse o raio."},
        "Calcule o volume da panela (cuidado: 30 cm é o diâmetro) e o de uma forminha. Quantas forminhas cabem na panela?",
        recs("176"),
        [cl(MAT, GEO, AREAS, "Volume do cilindro e do cone"),
         cl(MAT, NUM, RAZ, "Quantas vezes um volume cabe em outro")],
        prof("176",
             "calcular os volumes do cilindro e do cone e dividir um pelo outro.",
             "as fórmulas estão no enunciado e o π se cancela.",
             "usar o diâmetro como raio leva a E; esquecer o 1/3 do cone leva a B.",
             "A H9 pede utilizar conhecimentos geométricos de espaço e forma na seleção de argumentos propostos como solução de problemas do cotidiano; aqui o passo decisivo é comparar os dois volumes com as medidas certas."),
        "Peça que os alunos meçam um copo cilíndrico e um copinho cônico e estimem quantos copinhos enchem o copo; depois testem com água.",
        "O brigadeiro é um doce criado no Brasil e muito presente em festas de aniversário.",
        recsp("176"),
        fontes("176")),
    "177": mc(
        "O gráfico (*Exame*, 2010) compara o crescimento das ações da Vale e do Ibovespa de janeiro a abril de 2010, partindo de 100 em janeiro: Vale 100 (jan.), 100 (fev.), 103 (mar.), 121 (abr.); Ibovespa 100 (jan.), 95 (fev.), 96 (mar.), 105 (abr.).\n\nA pergunta: qual foi o crescimento das ações da Vale e do Ibovespa de janeiro a abril de 2010, respectivamente?",
        "Os dois começam em 100, então a variação em pontos é a variação em porcentagem:\n- Vale: 121 − 100 = 21 → **21,0%**;\n- Ibovespa: 105 − 100 = 5 → **5,0%**.\n\nResposta **C**.",
        {"A": "Os valores estão trocados: 21% é a Vale, e 5% é o Ibovespa.",
         "B": SEM_CONTA,
         "D": "10,5% é a alta do Ibovespa a partir do ponto mais baixo (95 em fevereiro), e não a partir de janeiro.",
         "E": SEM_CONTA},
        "As duas linhas começam em 100 em janeiro. Quanto valem em abril?",
        recs("177"),
        [cl(MAT, NUM, PORC, "Variação percentual a partir de base 100"),
         cl(MAT, EST, DADOS, "Leitura de gráfico de linhas")],
        prof("177",
             "ler os valores inicial e final no gráfico e calcular a variação percentual.",
             "a base 100 transforma a diferença diretamente em porcentagem.",
             "D atrai quem parte do ponto mais baixo do Ibovespa, e não de janeiro.",
             "A H25 pede resolver problema com dados apresentados em tabelas ou gráficos; aqui o passo decisivo é comparar abril com janeiro em cada linha."),
        "Peça que os alunos acompanhem o preço de um produto do mercado por quatro semanas e montem um gráfico com base 100.",
        "O Ibovespa é o principal índice da bolsa de valores brasileira, a B3.",
        recsp("177"),
        fontes("177")),
    "178": mc(
        "Um caminhão de lixo deve passar por todas as ruas de um bairro, começando e terminando no ponto A, percorrendo a menor distância possível; se não der para passar em cada rua só uma vez, repete-se o menor número de ruas. O esquema tem 17 ruas (linhas entre esquinas), cada uma com 150 m. Duas esquinas têm um número ímpar de ruas chegando: a esquina central (7 ruas) e a esquina de baixo, à esquerda (5 ruas), e essas duas são ligadas diretamente por uma rua.\n\nA pergunta: qual é a distância da melhor rota?",
        "Para passar por todas as ruas uma vez só e voltar ao início, cada esquina precisa ter um número par de ruas (entra por uma, sai por outra). No esquema, duas esquinas têm número ímpar: a central (7) e a de baixo, à esquerda (5).\n\nComo elas são ligadas por uma rua, basta repetir essa rua uma vez: a rota tem 17 + 1 = **18 ruas**.\n\nDistância: 18 × 150 = **2 700 m**. Resposta **C**.",
        {"A": SEM_CONTA,
         "B": "É 17 × 150 = 2 550 m: passa por cada rua só uma vez, o que é impossível com duas esquinas de número ímpar de ruas.",
         "D": "É 19 × 150 = 2 850 m: repete duas ruas, uma a mais que o necessário.",
         "E": SEM_CONTA},
        "Conte as ruas que chegam a cada esquina. Onde o número é ímpar? Quantas ruas é preciso repetir?",
        recs("178"),
        [cl(MAT, NUM, CONT, "Percurso em grafo (caminho euleriano)"),
         cl(MAT, GEO, AREAS, "Comprimento total de um percurso")],
        prof("178",
             "usar a paridade do número de ruas em cada esquina para descobrir quantas ruas o caminhão precisa repetir.",
             "contar as ruas e multiplicar por 150 é direto.",
             "a ideia de que esquinas com número ímpar de ruas obrigam a repetir trechos não é intuitiva; quem não a conhece marca B.",
             "A H9 pede utilizar conhecimentos geométricos de espaço e forma na seleção de argumentos propostos como solução de problemas do cotidiano; aqui o passo decisivo é perceber que só a rua entre as duas esquinas de número ímpar precisa ser repetida."),
        "Peça que os alunos desenhem o mapa de algumas ruas perto da escola e verifiquem se é possível percorrer todas sem repetir.",
        "Essa ideia vem do problema das pontes de Königsberg, resolvido por Leonhard Euler no século XVIII.",
        recsp("178"),
        fontes("178")),
    "179": mc(
        "Na zona rural é comum medir áreas em hectares: 1 hectare é a área de um quadrado de 100 m de lado. Numa malha em que cada quadrado vale 1 hectare, um terreno ocupa 12 quadrados. Ele foi vendido por R$ 3 600 000,00.\n\nA pergunta: qual foi o valor do metro quadrado desse terreno?",
        "1 hectare = 100 m × 100 m = 10 000 m². O terreno tem 12 hectares = **120 000 m²**.\n\nValor do m²: 3 600 000 ÷ 120 000 = **R$ 30,00**. Resposta **A**.",
        {"B": "É 3 600 000 ÷ 12 000 = 300: considera 1 hectare como 1 000 m², e não 10 000 m².",
         "C": SEM_CONTA,
         "D": SEM_CONTA,
         "E": "É 3 600 000 ÷ 12 = 300 000: o preço de cada hectare, e não de cada metro quadrado."},
        "Conte os quadrados do terreno. Quantos m² tem 1 hectare? Divida o preço pela área em m².",
        recs("179"),
        [cl(MAT, GEO, ESC, "Hectare e metro quadrado"),
         cl(MAT, NUM, RAZ, "Preço por metro quadrado")],
        prof("179",
             "contar os hectares na malha, converter para m² e calcular o preço por m².",
             "a malha permite contar os hectares diretamente.",
             "o aluno precisa saber que 1 hectare tem 10 000 m²; parar no preço por hectare leva a E.",
             "A H12 pede resolver situação-problema que envolva medidas de grandezas; aqui o passo decisivo é converter hectares em metros quadrados antes de dividir."),
        "Peça que os alunos pesquisem o preço do m² de um terreno urbano e de um rural na região e comparem.",
        "O hectare é a unidade mais usada no Brasil para medir propriedades rurais.",
        recsp("179"),
        fontes("179")),
    "180": mc(
        "Segundo a Anatel, há no país 91 celulares para cada 100 pessoas. Uma operadora oferece: R$ 25,00 por mês para até 40 minutos de conversa e R$ 1,00 por minuto que passar disso. As alternativas mostram gráficos de y (gasto, em reais) por x (minutos): (A) uma reta crescente desde 25, passando por 35 em 50 minutos; (B) constante em 25 até 40 minutos e depois crescente, passando por 35 em 50 minutos; (C) constante em 25 até 40 minutos e depois decrescente; (D) uma reta decrescente desde 25; (E) crescente de 25 a 35 até 40 minutos e depois constante em 35.\n\nA pergunta: qual gráfico representa os gastos mensais em função do tempo usado?",
        "Até 40 minutos o cliente paga sempre R$ 25,00: o gráfico é **constante** em 25.\n\nDepois de 40 minutos, cada minuto custa R$ 1,00 a mais: o gráfico **cresce**. Com 50 minutos: 25 + 10 × 1 = **R$ 35,00**.\n\nÉ o gráfico da alternativa **B**. Resposta **B**.",
        {"A": "Cresce desde 0 minutos; mas até 40 minutos o valor é fixo em R$ 25,00.",
         "C": "Depois de 40 minutos o gasto aumenta; ele não pode diminuir.",
         "D": "O gasto não diminui com o tempo de uso.",
         "E": "Inverte as partes: o valor fixo vem primeiro (até 40 minutos), e o aumento vem depois."},
        "Quanto o cliente paga com 10, 20 e 40 minutos? E com 50 minutos?",
        recs("180"),
        [cl(MAT, ALG, GRAF, "Função definida por partes"),
         cl(MAT, ALG, FUNC, "Função do 1º grau")],
        prof("180",
             "reconhecer o gráfico de uma função constante até 40 minutos e crescente depois.",
             "três gráficos têm partes decrescentes ou crescem desde o início, o que se descarta logo.",
             "E atrai quem troca a ordem das duas partes do plano.",
             "A H15 pede identificar a relação de dependência entre grandezas; aqui o passo decisivo é ver que o gasto só depende do tempo depois dos 40 minutos."),
        "Peça que os alunos comparem dois planos de celular reais e montem os gráficos para ver a partir de quantos minutos um fica mais barato.",
        "Hoje os planos de celular costumam ser cobrados por pacote de internet, e não por minuto de ligação.",
        recsp("180"),
        fontes("180")),
}

if __name__ == "__main__":
    salvar(PROVA, F)
