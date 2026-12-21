#!/usr/bin/env python3
"""ENEM 2013, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 146 a 155 (Matemática).

Todas as contas (resposta e valores dos distratores) foram refeitas antes de gravar; figuras conferidas nas
páginas 21-25 do PDF renderizadas com pdftoppm (Q151: figuras D e E ampliadas para ver a posição da parábola).
"""
from base import cl, mc, salvar
from r2013reg_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Firecrawl sem créditos: letras lidas no resultado do WebSearch (21/12/2026) para a página de cada questão no
# Descomplica, todas iguais ao gabarito oficial. Q153: a busca trouxe a expressão, mas o campo do gabarito veio em
# branco: sem_letra. Endereços copiados de docs/status/listas/descomplica_2013_D2.txt (os mesmos apareceram na busca).
registrar("146", "uma-loja-acompanhou-o-numero-de-compradores-de-dois-produtos-e-b-durante-os-meses-de-janeiro/")
registrar("147", "para-o-reflorestamento-de-uma-area-deve-se-cercar-totalmente-com-tela-os-lados-de-um-terreno/")
registrar("148", "um-dos-grandes-problemas-enfrentados-nas-rodovias-brasileiras-e-o-excesso-de-carga-transportada-pelo/")
registrar("149", "projecoes-para-producao-de-arroz-no-periodo-de-2012-2021-em-uma-determinada-regiao-produtora/")
registrar("150", "numa-escola-com-1-200-alunos-foi-realizada-uma-pesquisa-sobre-o-conhecimento-desses-em-duas-linguas/")
registrar("151", "durante-uma-aula-de-matematica-o-professor-sugere-aos-alunos-que-seja-fixado-um-sistema-de/")
registrar("152", "parte-interior-de-uma-taca-foi-gerada-pela-rotacao-de-uma-parabola-em-torno-de-um-eixo-z-conforme/")
registrar("153", "muitos-processos-fisiologicos-e-bioquimicos-tais-como-batimentos-cardiacos-e-taxa-de-respiracao/",
          sem_letra=True)
registrar("154", "lei-da-gravitacao-universal-de-isaac-newton-estabelece-intensidade-da-forca-de-atracao-entre/")
registrar("155", "uma-industria-tem-um-reservatorio-de-agua-com-capacidade-para-900-m3-quando-ha-necessidade/")

SEMORIGEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."
NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
AG = "Conhecimentos algébricos/geométricos"
PROB = "noções de probabilidade"
DADOS = "representação e análise de dados"
RAZ = "razões e proporções"
DEP = "relações de dependência entre grandezas"
FUNC = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"

F = {
    "146": mc(
        "Uma loja acompanhou o número de compradores dos produtos A e B em janeiro, fevereiro e março de 2012. Gráfico de colunas:\n\n- Produto A: janeiro 10, fevereiro 30, março 60;\n- Produto B: janeiro 20, fevereiro 20, março 80.\n\nA loja sorteará um brinde entre os compradores de A e outro entre os compradores de B. Qual é a probabilidade de que os dois sorteados tenham comprado em fevereiro?",
        "**Produto A:** 10 + 30 + 60 = 100 compradores; 30 em fevereiro → probabilidade 30/100 = 3/10.\n\n**Produto B:** 20 + 20 + 80 = 120 compradores; 20 em fevereiro → probabilidade 20/120 = 1/6.\n\nOs dois sorteios são independentes e os dois eventos precisam acontecer, então **multiplicamos**: 3/10 × 1/6 = 3/60 = **1/20**. Resposta **A**.",
        {"B": "Junta os compradores de A e B num total só (220) e usa esse total nos dois sorteios: (30 × 20)/(220 × 220) = 600/48 400 = 3/242.",
         "C": "Divide o total de compradores de fevereiro (30 + 20 = 50) pelo total geral (220): 50/220 = 5/22. Isso ignora que há dois sorteios separados.",
         "D": SEMORIGEM,
         "E": "Soma as probabilidades em vez de multiplicar: 3/10 + 1/6 = 14/30 = 7/15."},
        "Faça dois sorteios separados: qual é a chance em A? E em B? Quando os dois eventos precisam acontecer, você soma ou multiplica?",
        recs("146"),
        [cl(MAT, EST, PROB, "Probabilidade de eventos independentes"),
         cl(MAT, EST, DADOS, "Leitura de gráfico de colunas duplas")],
        prof("146",
             "calcular a probabilidade de dois eventos independentes acontecerem juntos, com dados de um gráfico.",
             "os valores estão escritos sobre as colunas.",
             "o aluno precisa separar os dois sorteios (cada um com seu total) e multiplicar as probabilidades; somar leva a E e usar um total só leva a B ou C.",
             "A H28 pede resolver situação-problema que envolva conhecimentos de estatística e probabilidade: o aluno lê o gráfico e aplica a regra do produto para eventos independentes."),
        "Faça dois sorteios na turma (um entre meninas e outro entre meninos, por exemplo) e peça que os alunos calculem a chance de os dois sorteados terem uma mesma característica.",
        "Em sorteios e loterias, a chance de ganhar em dois sorteios independentes é o produto das chances de cada um, como nesta questão.",
        recsp("146"),
        fontes("146")),
    "147": mc(
        "Para reflorestar uma área, é preciso cercar com tela os lados de um terreno retangular, **exceto o lado do rio**. Na figura, os lados a cercar medem 81 m, 190 m e 81 m. Cada rolo de tela tem **48 m**.\n\nQual é a quantidade mínima de rolos a comprar?",
        "**Comprimento a cercar:** 81 + 190 + 81 = **352 m** (o lado do rio fica sem tela).\n\n**Rolos:** 352 ÷ 48 ≈ 7,33. Sete rolos dão só 7 × 48 = 336 m, que não bastam; é preciso arredondar **para cima**: **8 rolos**. Resposta **C**.",
        {"A": "Esquece um dos lados de 81 m: 271 ÷ 48 ≈ 5,6, arredondado para 6.",
         "B": "Arredonda 7,33 para baixo; 7 rolos (336 m) não cobrem os 352 m.",
         "D": "Cerca também o lado do rio (542 m) e arredonda 11,3 para baixo.",
         "E": "Cerca também o lado do rio: 81 + 190 + 81 + 190 = 542 m; 542 ÷ 48 ≈ 11,3, ou 12 rolos."},
        "Quais lados levam tela? Depois de dividir por 48, o resultado deu número quebrado: dá para comprar parte de um rolo?",
        recs("147"),
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Perímetro parcial de um retângulo"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Divisão com arredondamento para cima")],
        prof("147",
             "calcular um perímetro parcial e decidir como arredondar o resultado de uma divisão em um contexto real.",
             "a figura traz as medidas e o enunciado diz qual lado não leva tela.",
             "o aluno precisa avaliar que 7,33 rolos exige 8 rolos inteiros; quem arredonda para o inteiro mais próximo marca B.",
             "A H4 pede avaliar a razoabilidade de um resultado numérico na construção de argumentos sobre afirmações quantitativas: o aluno decide que o resultado 7,33 precisa virar 8."),
        "Proponha situações em que a divisão não é exata (ônibus para uma excursão, caixas para livros) e discuta quando se arredonda para cima ou para baixo.",
        "O Código Florestal prevê faixas de vegetação protegida às margens de rios, as Áreas de Preservação Permanente.",
        recsp("147"),
        fontes("147")),
    "148": mc(
        "Um caminhão pode carregar, no máximo, **1 500 telhas** ou **1 200 tijolos**. Ele já está carregado com **900 telhas**.\n\nQuantos tijolos, no máximo, ainda podem ser acrescentados sem ultrapassar a carga máxima?",
        "As 900 telhas ocupam 900/1 500 = **3/5** da carga máxima. Sobram **2/5** da carga.\n\nEm tijolos, 2/5 da carga são 2/5 × 1 200 = **480 tijolos**. Resposta **D**.\n\n(Outro caminho: sobram 600 telhas de folga; como 1 500 telhas equivalem a 1 200 tijolos, 600 telhas equivalem a 600 × 1 200/1 500 = 480 tijolos.)",
        {"A": "Subtrai números de coisas diferentes: 1 200 tijolos − 900 telhas = 300.",
         "B": SEMORIGEM,
         "C": SEMORIGEM,
         "E": "600 é a folga em telhas (1 500 − 900); falta converter telhas em tijolos."},
        "Que fração da carga máxima as 900 telhas já ocupam? Que fração sobra? Quanto é essa fração em tijolos?",
        recs("148"),
        [cl(MAT, NUM, RAZ, "Proporção entre cargas equivalentes"),
         cl(MAT, NUM, DEP, "Grandezas diretamente proporcionais")],
        prof("148",
             "usar proporção para converter a folga de carga de uma unidade (telhas) em outra (tijolos).",
             "os números são redondos e as frações se simplificam bem (3/5 e 2/5).",
             "telhas e tijolos têm pesos diferentes, e o aluno precisa converter; quem subtrai direto marca A ou E.",
             "A H16 pede resolver situação-problema envolvendo a variação de grandezas, direta ou inversamente proporcionais: a carga é proporcional ao número de telhas e ao de tijolos."),
        "Peça que os alunos montem uma tabela de equivalência (telhas × tijolos) e completem com 300, 600 e 900 telhas.",
        "O excesso de peso em caminhões é fiscalizado em balanças nas rodovias, porque danifica o asfalto e aumenta o risco de acidentes.",
        recsp("148"),
        fontes("148")),
    "149": mc(
        "As projeções para a produção de arroz de 2012 a 2021 numa região apontam **crescimento constante** a cada ano. Quadro (toneladas): 2012: 50,25; 2013: 51,50; 2014: 52,75; 2015: 54,00.\n\nQual será a quantidade total produzida de 2012 a 2021?",
        "A produção cresce sempre **1,25 t** por ano: é uma **progressão aritmética** (PA) com a₁ = 50,25 e razão r = 1,25. De 2012 a 2021 são **10 anos**.\n\n**Último termo (2021):** a₁₀ = 50,25 + 9 × 1,25 = 61,50.\n\n**Soma:** S₁₀ = (a₁ + a₁₀) × 10 ÷ 2 = (50,25 + 61,50) × 5 = **558,75 t**. Resposta **D**.",
        {"A": "Soma só 9 anos (até 2020): (50,25 + 60,25) × 9 ÷ 2 = 497,25.",
         "B": SEMORIGEM,
         "C": SEMORIGEM,
         "E": SEMORIGEM},
        "Quanto a produção aumenta de um ano para o outro? Quantos anos há de 2012 a 2021, contando os dois?",
        recs("149"),
        [cl(MAT, NUM, "sequências e progressões", "Soma dos termos de uma progressão aritmética"),
         cl(MAT, EST, DADOS, "Leitura de tabela de projeção")],
        prof("149",
             "reconhecer uma progressão aritmética numa tabela e calcular a soma de seus termos.",
             "o enunciado diz que o crescimento é constante, e a razão aparece logo na tabela.",
             "é preciso contar 10 anos de 2012 a 2021 (e não 9, erro que leva a A) e calcular o último termo antes de somar.",
             "A H24 pede utilizar informações expressas em gráficos ou tabelas para fazer inferências: o aluno usa a regularidade da tabela para projetar a produção total."),
        "Peça que os alunos montem a tabela completa até 2021 numa planilha e comparem a soma direta com a fórmula da soma da PA.",
        "A Conab (Companhia Nacional de Abastecimento) publica previsões de safra de grãos como o arroz, usadas para planejar o abastecimento.",
        recsp("149"),
        fontes("149")),
    "150": mc(
        "Numa escola com **1 200 alunos**, uma pesquisa constatou que **600** falam inglês, **500** falam espanhol e **300** não falam nenhum desses idiomas.\n\nEscolhendo-se um aluno ao acaso e sabendo que ele **não fala inglês**, qual é a probabilidade de ele falar espanhol?",
        "**Quem fala pelo menos uma língua:** 1 200 − 300 = 900.\n\n**Quem fala as duas:** 600 + 500 − 900 = 200.\n\n**Só espanhol:** 500 − 200 = 300.\n\n**Quem não fala inglês:** 1 200 − 600 = 600 (300 que só falam espanhol + 300 que não falam nenhuma).\n\nProbabilidade = 300/600 = **1/2**. Resposta **A**.",
        {"B": SEMORIGEM,
         "C": "300/1 200: divide os que só falam espanhol pelo total da escola, em vez de dividir só pelos que não falam inglês.",
         "D": "500/600: usa todos os que falam espanhol, incluindo os 200 que também falam inglês e por isso não fazem parte do grupo.",
         "E": "500/1 400: divide os que falam espanhol pela soma 600 + 500 + 300, que conta duas vezes quem fala as duas línguas."},
        "Desenhe dois círculos que se cruzam (inglês e espanhol). Quantos alunos ficam na parte comum? Quem está fora do círculo do inglês?",
        recs("150"),
        [cl(MAT, EST, PROB, "Probabilidade condicional"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Diagrama de Venn com dois conjuntos")],
        prof("150",
             "usar o diagrama de Venn para calcular uma probabilidade condicional.",
             "os números são redondos e o enunciado traz todos os dados.",
             "o aluno precisa achar a interseção (200) e restringir o espaço amostral aos que não falam inglês; quem usa o total da escola marca C.",
             "A H28 pede resolver situação-problema que envolva conhecimentos de estatística e probabilidade: o aluno organiza os dados em conjuntos e calcula a probabilidade condicional."),
        "Faça uma pesquisa rápida na turma (quem gosta de futebol, quem gosta de vôlei) e monte o diagrama de Venn no quadro antes de calcular probabilidades.",
        "Pesquisas sobre o ensino de línguas estrangeiras nas escolas brasileiras costumam apresentar seus dados em gráficos e diagramas parecidos com este.",
        recsp("150"),
        fontes("150")),
    "151": mc(
        "Num sistema de coordenadas cartesianas, o professor descreve cinco conjuntos:\n\n- I: circunferência x² + y² = 9;\n- II: parábola y = −x² − 1, com x de −1 a 1;\n- III: quadrado de vértices (−2, 1), (−1, 1), (−1, 2) e (−2, 2);\n- IV: quadrado de vértices (1, 1), (2, 1), (2, 2) e (1, 2);\n- V: o ponto (0, 0).\n\nEle desenha os cinco numa malha quadriculada. As alternativas mostram figuras parecidas com um rosto: nas A e B a circunferência vai até 9; nas C, D e E vai até 3; a parábola aparece com a abertura para cima (B e C), com a abertura para baixo acima da origem (D) ou com a abertura para baixo abaixo da origem (A e E).\n\nQual figura o professor desenhou?",
        "**Circunferência:** x² + y² = 9 tem centro (0, 0) e raio **√9 = 3** (não 9). Ficam C, D e E.\n\n**Parábola:** y = −x² − 1 tem o sinal **negativo** antes de x², então a abertura é **para baixo**; o vértice é (0, −1), **abaixo da origem**. Para x = ±1, y = −2. Só a figura **E** mostra isso.\n\nOs quadrados (\"olhos\") e o ponto (0, 0) aparecem em todas. Resposta **E**.",
        {"A": "A parábola está certa, mas a circunferência foi desenhada com raio 9; o raio é √9 = 3.",
         "B": "Raio 9 em vez de 3, e a parábola com a abertura para cima, como se fosse y = x² − 1.",
         "C": "O raio está certo (3), mas a parábola está com a abertura para cima; o sinal negativo antes de x² vira a abertura para baixo.",
         "D": "O raio está certo e a abertura para baixo também, mas o vértice está acima da origem, em (0, 1); o de y = −x² − 1 é (0, −1)."},
        "Na equação x² + y² = 9, o raio é 9 ou a raiz de 9? Na parábola y = −x² − 1, o sinal antes de x² diz para que lado ela abre? Quanto vale y quando x = 0?",
        recs("151"),
        [cl(MAT, AG, "circunferências", "Equação reduzida da circunferência"),
         cl(MAT, AG, "plano cartesiano", "Localização de pontos, parábola e quadrados no plano")],
        prof("151",
             "relacionar equações e coordenadas à sua representação gráfica no plano cartesiano.",
             "as figuras são bem diferentes entre si e os quadrados e o ponto coincidem em todas.",
             "o aluno precisa saber que o raio é a raiz de 9 e interpretar o sinal negativo e o termo −1 da parábola; cada erro leva a uma alternativa.",
             "A H20 pede interpretar gráfico cartesiano que represente relações entre grandezas: o aluno lê as equações e escolhe o gráfico que as representa."),
        "Peça que os alunos desenhem num papel quadriculado um \"rosto\" próprio e escrevam as equações e coordenadas que o descrevem, para um colega desenhar.",
        "Programas de computador e jogos desenham figuras na tela a partir de coordenadas e equações, como as desta questão.",
        recsp("151"),
        fontes("151")),
    "152": mc(
        "A parte interior de uma taça foi gerada pela rotação de uma parábola em torno do eixo z. No plano cartesiano da figura, a parábola é dada por f(x) = (3/2)x² − 6x + C, em que **C** é a altura do líquido na taça, em centímetros. O **vértice V** da parábola está **sobre o eixo x**.\n\nQual é a altura do líquido, em centímetros?",
        "Se o vértice está sobre o eixo x, a parábola **toca o eixo x em um único ponto**: a equação f(x) = 0 tem uma só raiz, ou seja, **Δ = 0**.\n\nΔ = b² − 4ac = (−6)² − 4 × (3/2) × C = 36 − 6C.\n\n36 − 6C = 0 → **C = 6**. Resposta **E**.\n\n(Conferência: o x do vértice é −b/(2a) = 6/3 = 2; f(2) = 6 − 12 + C = 0 dá C = 6.)",
        {"A": SEMORIGEM,
         "B": "2 é o x do vértice (−b/2a = 6/3), não a altura do líquido.",
         "C": SEMORIGEM,
         "D": SEMORIGEM},
        "Se o vértice está em cima do eixo x, quantas vezes a parábola toca esse eixo? O que isso diz sobre o Δ?",
        recs("152"),
        [cl(MAT, ALG, FUNC, "Vértice e discriminante da função do 2º grau"),
         cl(MAT, ALG, "equações e inequações", "Equação do 2º grau com raiz dupla")],
        prof("152",
             "usar a condição de vértice sobre o eixo x (Δ = 0) para descobrir um coeficiente da função do 2º grau.",
             "a função é dada e a figura mostra o vértice no eixo x.",
             "o aluno precisa traduzir \"vértice sobre o eixo x\" em Δ = 0 ou em f(x_v) = 0; quem para no x do vértice marca B.",
             "A H21 pede resolver situação-problema cuja modelagem envolva conhecimentos algébricos: o aluno usa a função do 2º grau que modela a taça para achar a altura."),
        "Peça que os alunos desenhem parábolas com Δ positivo, nulo e negativo num software gratuito de geometria e observem quantas vezes cada uma toca o eixo x.",
        "Antenas parabólicas e faróis de carro usam superfícies geradas pela rotação de parábolas, como a taça da questão.",
        recsp("152"),
        fontes("152")),
    "153": mc(
        "Uma escala usada em fisiologia considera que \"o cubo da área S da superfície de um mamífero é proporcional ao quadrado de sua massa M\" (Hughes-Hallett e outros, Cálculo e aplicações, 1999).\n\nIsso equivale a dizer que, para uma constante k > 0, S pode ser escrita em função de M por qual expressão?\n\nA) S = k·M\nB) S = k·M^(1/3)\nC) S = k^(1/3)·M^(1/3)\nD) S = k^(1/3)·M^(2/3)\nE) S = k^(1/3)·M²",
        "\"O cubo de S é proporcional ao quadrado de M\" se escreve: **S³ = k·M²**.\n\nPara isolar S, tiramos a **raiz cúbica** dos dois lados (elevamos a 1/3):\n\nS = (k·M²)^(1/3) = k^(1/3) · M^(2/3).\n\nResposta **D**.",
        {"A": "Escreve S proporcional a M, sem os expoentes 3 e 2 da frase.",
         "B": "Não aplica a raiz cúbica à constante k e usa o expoente 1/3 para M, que corresponderia a S³ = k·M.",
         "C": "Aplica a raiz cúbica, mas esquece o quadrado de M: daria S³ = k·M.",
         "E": "Aplica a raiz cúbica só à constante k e deixa M², sem dividir o expoente 2 por 3."},
        "Escreva a frase como equação: o cubo de S é igual a k vezes o quadrado de M. Como isolar S quando ele está elevado ao cubo?",
        recs("153"),
        [cl(MAT, ALG, FUNC, "Potências de expoente fracionário"),
         cl(MAT, NUM, DEP, "Proporcionalidade entre potências de grandezas")],
        prof("153",
             "traduzir uma relação de proporcionalidade em linguagem algébrica e isolar a variável usando expoentes fracionários.",
             "a frase da relação é curta e as alternativas mostram as formas possíveis.",
             "é preciso aplicar a raiz cúbica a todo o produto k·M² e lembrar a propriedade (M²)^(1/3) = M^(2/3).",
             "A H19 pede identificar representações algébricas que expressem a relação entre grandezas: o aluno escolhe a expressão algébrica que corresponde à relação descrita em palavras."),
        "Peça que os alunos traduzam frases como \"o quadrado de x é proporcional ao cubo de y\" em equações e isolem uma das variáveis.",
        "Relações entre tamanho, área e massa de animais são estudadas na biologia, por exemplo para comparar o metabolismo de animais pequenos e grandes.",
        recsp("153"),
        fontes("153")),
    "154": mc(
        "A Lei da Gravitação Universal diz que a força de atração entre duas massas é F = G·m₁·m₂/d², em que d é a distância entre elas. Um esquema mostra cinco satélites **de mesma massa**, em **órbitas circulares** em torno da Terra: E na órbita mais próxima, depois D, C, B e, mais distante, A.\n\nQual gráfico expressa as intensidades das forças que a Terra exerce sobre cada satélite em função do tempo?\n\n(As alternativas A e B mostram retas horizontais, uma para cada satélite; nas C, D e E a força aumenta com o tempo. Na A, a reta de A está no alto; na B, a de E está no alto e a de A embaixo.)",
        "**Força constante no tempo:** na órbita circular, a distância d de cada satélite à Terra não muda; como as massas também não mudam, a força é **constante**. O gráfico de cada satélite é uma **reta horizontal**. Ficam A e B.\n\n**Qual satélite tem força maior:** a força é inversamente proporcional a d²; quanto **mais perto**, **maior** a força. E está mais perto (força maior) e A mais longe (força menor). Isso é o gráfico **B**. Resposta **B**.",
        {"A": "As forças são constantes, mas a ordem está invertida: A, o satélite mais distante, teria a maior força.",
         "C": "Mostra a força crescendo com o tempo; em órbita circular a distância não muda, então a força é constante.",
         "D": "Mostra a força crescendo com o tempo de forma linear; a força não depende do tempo em órbita circular.",
         "E": "Também mostra a força crescendo com o tempo, ainda que com E e D no alto; a força em cada órbita é constante."},
        "Na órbita circular, a distância do satélite até a Terra muda com o tempo? E, na fórmula, d está no numerador ou no denominador?",
        recs("154"),
        [cl(MAT, NUM, DEP, "Grandeza inversamente proporcional ao quadrado da distância"),
         cl(MAT, ALG, "gráficos e funções", "Função constante no gráfico força × tempo")],
        prof("154",
             "relacionar uma fórmula com proporcionalidade inversa ao quadrado a gráficos de força em função do tempo.",
             "a fórmula é dada e o esquema mostra claramente a ordem das órbitas.",
             "o aluno precisa perceber duas coisas: a força não varia com o tempo (distância fixa) e é maior para o satélite mais próximo; a alternativa A atrai quem inverte a relação.",
             "A H15 pede identificar a relação de dependência entre grandezas: o aluno reconhece que a força depende da distância (e não do tempo) e de forma inversa."),
        "Peça que os alunos calculem, com G·m₁·m₂ = 1, a força para d = 1, 2 e 3 e observem quanto ela diminui quando a distância dobra ou triplica.",
        "Satélites de comunicação e de observação da Terra ficam em órbitas a alturas diferentes, escolhidas conforme a função de cada um.",
        recsp("154"),
        fontes("154")),
    "155": mc(
        "Um reservatório de **900 m³** é esvaziado por **seis ralos** em **6 horas**. Um novo reservatório, de **500 m³**, deverá ser esvaziado em **4 horas**, com ralos idênticos aos do antigo.\n\nQuantos ralos o novo reservatório deverá ter?",
        "**Vazão de cada ralo:** 900 m³ ÷ 6 ralos ÷ 6 h = **25 m³ por hora**.\n\n**Vazão necessária no novo:** 500 m³ ÷ 4 h = 125 m³ por hora.\n\n**Ralos:** 125 ÷ 25 = **5 ralos**. Resposta **C**.",
        {"A": SEMORIGEM,
         "B": SEMORIGEM,
         "D": SEMORIGEM,
         "E": "Considera só o tempo (menos horas → mais ralos: 6 × 6 ÷ 4 = 9) e esquece que o volume também diminuiu."},
        "Quanto cada ralo esvazia por hora no reservatório antigo? Quanto o novo precisa esvaziar por hora?",
        recs("155"),
        [cl(MAT, NUM, DEP, "Regra de três composta"),
         cl(MAT, NUM, RAZ, "Vazão como razão entre volume e tempo")],
        prof("155",
             "resolver um problema de proporcionalidade com três grandezas (volume, tempo e número de ralos).",
             "os números se dividem bem (vazão de 25 m³/h por ralo).",
             "é preciso considerar ao mesmo tempo a redução do volume (direta) e a do tempo (inversa); quem considera só o tempo marca E.",
             "A H18 pede avaliar propostas de intervenção na realidade envolvendo variação de grandezas: o aluno dimensiona o número de ralos do novo reservatório."),
        "Use garrafas PET com furos para medir quanto tempo leva para esvaziar volumes diferentes com um ou dois furos, e discuta a regra de três composta.",
        "Indústrias e estações de tratamento dimensionam ralos e bombas a partir da vazão, medida em volume por tempo.",
        recsp("155"),
        fontes("155")),
}

salvar(PROVA, F)
