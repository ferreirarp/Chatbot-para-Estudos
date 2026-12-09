#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 146 a 155 (Matemática).

Todas as contas (resposta e valores dos distratores) foram conferidas em Python antes de gravar.
"""
from base import cl, mc, salvar
from r2016reg_D2_comum import MAT, PROVA, fontes, inep, nota, recs, recsp

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"

F = {
    "146": mc(
        "Uma pessoa vende picolés. Em cada dia compra **4 caixas de 20 picolés** a **R$ 16,00** a caixa. No 1º dia vendeu todos e teve **lucro de R$ 40,00**. No 2º dia quer um lucro **20% maior**, vendendo todos.\n\nA pergunta: qual deve ser o preço de cada picolé no 2º dia?",
        "1. Custo diário: 4 · 16 = **R$ 64,00** por 80 picolés.\n2. Lucro desejado: 40 · 1,2 = **R$ 48,00**.\n3. Receita necessária: 64 + 48 = **R$ 112,00**.\n4. Preço: 112 ÷ 80 = **R$ 1,40**.\n\nConferência: no 1º dia o preço foi (64 + 40) ÷ 80 = R$ 1,30; o lucro por picolé passa de R$ 0,50 para R$ 0,60, e 0,80 + 0,60 = 1,40. Resposta **C**.",
        {"A": "R$ 0,96 é o custo de cada picolé (R$ 0,80) aumentado em 20%; ignora o lucro do 1º dia.",
         "B": "R$ 1,00 é o custo (R$ 0,80) mais R$ 0,20; não corresponde ao lucro pedido.",
         "D": "R$ 1,50 soma R$ 0,20 ao preço do 1º dia (R$ 1,30), tratando os 20% como centavos.",
         "E": "R$ 1,56 aplica os 20% sobre o **preço** do 1º dia (1,30 · 1,2), e não sobre o lucro."},
        "Os 20% são sobre o **lucro**, não sobre o preço. Calcule o lucro novo e some ao custo.",
        recs(146),
        [cl(MAT, NUM, "porcentagem e juros", "Aumento de 20% no lucro"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Custo, receita e lucro")],
        "**Objetivo:** relacionar custo, receita e lucro com porcentagem.\n\n**O que facilita:** números redondos.\n\n**O que dificulta:** E é a armadilha principal: aplicar os 20% ao preço (1,30 · 1,2 = 1,56)."
        + nota(146) + inep(146),
        "Simule uma cantina na sala: os alunos definem preço de venda para atingir uma meta de lucro.",
        "Microempreendedores individuais (MEI) precisam calcular custo e lucro para formar preço, tema de cursos gratuitos do Sebrae.",
        recsp(146),
        fontes(146)),
    "147": mc(
        "Um clube tem **10 tenistas**: **4 canhotos** e **6 destros**. O técnico quer escolher **dois** para uma partida de exibição, mas **não podem ser ambos canhotos**.\n\nA pergunta: qual expressão dá o número de possibilidades?\n\nAlternativas (em imagem): A) 10!/(2!·8!) − 4!/(2!·2!); B) 10!/8! − 4!/2!; C) 10!/(2!·8!) − 2; D) 6!/4! + 4·4; E) 6!/4! + 6·4.",
        "A ordem dos dois jogadores não importa (é uma dupla), então usamos **combinação**.\n1. Total de duplas: C(10,2) = 10!/(2!·8!) = **45**.\n2. Duplas proibidas (dois canhotos): C(4,2) = 4!/(2!·2!) = **6**.\n3. Possibilidades: 45 − 6 = **39**.\n\nConferência por outro caminho: um destro e um canhoto (6·4 = 24) + dois destros (C(6,2) = 15) = 39. Resposta **A**.",
        {"B": "10!/8! − 4!/2! = 90 − 12 = 78 usa arranjos, contando a mesma dupla duas vezes (ordem importa).",
         "C": "Subtrai 2 em vez de 6: tira só \"uma dupla de canhotos\" contada nas duas ordens, e não todas as 6 duplas possíveis de canhotos (dá 43).",
         "D": "6!/4! = 30 conta pares **ordenados** de destros, e 4·4 = 16 não corresponde a destro com canhoto (seriam 6·4); dá 46.",
         "E": "6·4 = 24 está certo para destro com canhoto, mas 6!/4! = 30 conta os pares de destros com ordem (deveria ser 15); dá 54."},
        "Calcule o total de duplas e tire as duplas proibidas. Pergunte-se: a ordem dos dois jogadores importa?",
        recs(147),
        [cl(MAT, NUM, "princípios de contagem", "Combinação com restrição: total menos casos proibidos"),
         cl(MAT, NUM, "princípios de contagem", "Diferença entre arranjo e combinação")],
        "**Objetivo:** usar combinação com restrição.\n\n**O que facilita:** a estratégia \"total menos proibidos\" é direta.\n\n**O que dificulta:** reconhecer que a ordem não importa; B atrai quem usa arranjo."
        + nota(147) + inep(147),
        "Peça que a turma liste todas as duplas possíveis num grupo pequeno (5 pessoas) e confira com a fórmula.",
        "O tênis brasileiro voltou ao noticiário com conquistas recentes em torneios internacionais.",
        recsp(147),
        fontes(147)),
    "148": mc(
        "Um ábaco tem seis hastes com adesivos fora da ordem usual. Da esquerda para a direita, os adesivos e o número de argolas são: **U** (1 argola), **CM** (4), **D** (7), **M** (0), **C** (1), **DM** (6).\n\nA pergunta: que número está representado?",
        "Basta organizar pelas ordens, da maior para a menor:\nCM = 4, DM = 6, M = 0, C = 1, D = 7, U = 1 → **460 171**.\n\nResposta **D**.",
        {"A": "46 171 é o número certo sem o zero das unidades de milhar (a haste M vazia foi ignorada).",
         "B": "147 016 é a leitura das argolas da esquerda para a direita, sem olhar os adesivos.",
         "C": "171 064 não corresponde a nenhuma leitura direta das hastes; parece misturar as ordens.",
         "E": "610 741 é a leitura das argolas da direita para a esquerda, também sem olhar os adesivos."},
        "Escreva um quadro com CM, DM, M, C, D, U e preencha com o número de argolas de cada adesivo.",
        recs(148),
        [cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Sistema de numeração decimal posicional: ábaco"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Valor posicional e o zero")],
        "**Objetivo:** compreender o valor posicional.\n\n**O que facilita:** contar argolas.\n\n**O que dificulta:** não ler da esquerda para a direita e lembrar do zero (haste M vazia)."
        + nota(148) + inep(148),
        "Construa ábacos com palitos e argolas e proponha números com zeros intermediários.",
        "O sorobã (ábaco japonês) ainda é usado no ensino de matemática para pessoas cegas no Brasil.",
        recsp(148),
        fontes(148)),
    "149": mc(
        "Dois projéteis são lançados juntos. O gráfico (altura × tempo) mostra **A**, uma parábola que sobe de 0 até a altura máxima de **16 m em t = 4 s** e volta ao chão em t = 8 s, e **B**, uma reta pela origem que passa por (1, 2), (2, 4), (6, 12)... A meta é que B intercepte A **na altura máxima de A**.\n\nA pergunta: como deve mudar o coeficiente angular da reta de B?",
        "1. Coeficiente angular atual de B: 12/6 = **2** (sobe 2 m por segundo).\n2. Para passar por (4, 16), a reta pela origem precisa de coeficiente 16/4 = **4**.\n3. Mudança: de 2 para 4 → **aumentar em 2 unidades**.\n\nResposta **C**.",
        {"A": "Diminuir faria B subir mais devagar e passar abaixo do ponto (4, 16).",
         "B": "Diminuir em 4 daria coeficiente −2: B desceria.",
         "D": "4 é o **novo** coeficiente, não o aumento.",
         "E": "8 é a diferença de **alturas** em t = 4 s (16 − 8), não de coeficientes."},
        "Ache o ponto mais alto da parábola. A reta pela origem precisa passar por ele: qual é sua inclinação?",
        recs(149),
        [cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Coeficiente angular e vértice da parábola"),
         cl(MAT, ALG, "gráficos e funções", "Leitura de gráfico com reta e parábola")],
        "**Objetivo:** relacionar coeficiente angular e ponto de interseção.\n\n**O que facilita:** os pontos estão em malha quadriculada.\n\n**O que dificulta:** D (confundir o valor novo com a variação) e E (diferença de alturas)."
        + nota(149) + inep(149),
        "Use um software de gráficos para mover a inclinação de uma reta até ela tocar o vértice de uma parábola.",
        "Feiras de ciências com foguetes de garrafa PET são populares nas escolas e aparecem na Mostra Brasileira de Foguetes.",
        recsp(149),
        fontes(149)),
    "150": mc(
        "Isolamento acústico: numa parede de **9 m²**, com a fonte a **3 m**, o custo é **R$ 500,00**. A **espessura** do revestimento é inversamente proporcional ao **quadrado da distância** até a fonte, e o **custo** é diretamente proporcional ao **volume** de material.\n\nA pergunta: que expressão dá o custo para uma parede de área A a D metros?\n\nAlternativas (em imagem): A) 500·81/(A·D²); B) 500·A/D²; C) 500·D²/A; D) 500·A·D²/81; E) 500·3·D²/A.",
        "1. Espessura: e = k/D².\n2. Volume = área × espessura = A·k/D².\n3. Custo proporcional ao volume: C = K·A/D².\n4. Com A = 9, D = 3, C = 500: 500 = K·9/9 → K = 500.\n\nLogo **C = 500·A/D²**. Resposta **B**.\n\nAtenção: A, C e D também dão 500 com A = 9 e D = 3; o que decide é a proporcionalidade (custo cresce com A e diminui com D²).",
        {"A": "Coloca A no denominador: o custo diminuiria com o aumento da parede.",
         "C": "Inverte tudo: custo cresceria com a distância e diminuiria com a área.",
         "D": "Põe D² no numerador (proporção direta com o quadrado da distância), o contrário do enunciado.",
         "E": "Com A = 9 e D = 3 dá 1 500, e não 500; além disso, inverte as proporções."},
        "Escreva espessura = k/D², volume = A × espessura e custo = K × volume. Depois use o caso dado para achar K.",
        recs(150),
        [cl(MAT, NUM, "relações de dependência entre grandezas", "Proporção direta e inversa ao quadrado"),
         cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Modelagem de expressão algébrica")],
        "**Objetivo:** montar uma expressão com proporcionalidades combinadas.\n\n**O que facilita:** um caso numérico para achar a constante.\n\n**O que dificulta:** testar só o caso numérico engana, porque quatro alternativas dão 500 nele."
        + nota(150) + inep(150),
        "Peça que os alunos testem cada alternativa com A = 18 m² e D = 3 m: qual dá o dobro do custo, como deveria?",
        "A Norma de Desempenho de edificações (NBR 15575) passou a exigir níveis mínimos de isolamento acústico em prédios residenciais.",
        recsp(150),
        fontes(150)),
    "151": mc(
        "Gráfico da OMS de crescimento de meninas (3 a 5 anos), com as curvas p3, p15, p50, p85 e p97. Uma menina tinha **85 cm aos 3 anos** e, aos **4 anos e 4 meses**, sua altura está **exatamente sobre a curva p50**.\n\nA pergunta: qual foi o aumento percentual da altura, com uma casa decimal?",
        "1. No gráfico, a curva p50 em 4 anos e 4 meses marca **105 cm**.\n2. Aumento: 105 − 85 = 20 cm.\n3. Percentual: 20 ÷ 85 ≈ 0,2353 = **23,5%**.\n\nResposta **A**.",
        {"B": "21,2% = 18 ÷ 85: leitura de 103 cm no gráfico, valor da p50 próximo dos 4 anos, e não de 4 anos e 4 meses.",
         "C": "19,0% = 20 ÷ 105: divide pela altura **final**, e não pela inicial.",
         "D": "11,8% = 10 ÷ 85: usa 95 cm, que é a p50 aos 3 anos, e não aos 4 anos e 4 meses.",
         "E": "Não achamos leitura natural do gráfico que dê exatamente 10,0%; o valor fica abaixo de qualquer altura plausível na p50 depois dos 3 anos."},
        "Localize 4 anos e 4 meses no eixo horizontal, suba até a curva p50 e leia a altura. O percentual é sobre a altura **inicial**.",
        recs(151),
        [cl(MAT, EST, "representação e análise de dados", "Leitura de curvas de crescimento"),
         cl(MAT, NUM, "porcentagem e juros", "Aumento percentual")],
        "**Objetivo:** ler um gráfico e calcular variação percentual.\n\n**O que facilita:** o enunciado indica a curva (p50).\n\n**O que dificulta:** localizar 4 anos e 4 meses no eixo, que tem meses marcados de 2 em 2, e lembrar de dividir pela altura inicial."
        + nota(151) + inep(151),
        "Leve a Caderneta da Criança do Ministério da Saúde e peça que os alunos interpretem as curvas de crescimento.",
        "A Caderneta da Criança usa as curvas da OMS para acompanhar peso e altura nas consultas do SUS.",
        recsp(151),
        fontes(151)),
    "152": mc(
        "Um adolescente quer ir da entrada até a **área IV** de um parque sem conhecer o mapa. Em cada bifurcação, escolhe ao acaso, com chances iguais. Pelo mapa: da entrada saem dois caminhos. **De cima**: há uma bifurcação (seguir ou ir para III) e, depois, um nó com três opções (I, V ou IV). **De baixo**: há uma bifurcação (II ou seguir) e, depois, outra (III ou IV).\n\nA pergunta: qual a probabilidade de chegar a IV sem passar por outras áreas e sem voltar?\n\nAlternativas (em imagem): A) 1/96; B) 1/64; C) 5/24; D) 1/4; E) 5/12.",
        "Multiplique as probabilidades ao longo de cada caminho e some os caminhos.\n- **Caminho de cima:** 1/2 (subir) · 1/2 (não ir para III) · 1/3 (escolher IV entre I, V e IV) = **1/12**.\n- **Caminho de baixo:** 1/2 (descer) · 1/2 (não ir para II) · 1/2 (não ir para III) = **1/8**.\n- Total: 1/12 + 1/8 = 2/24 + 3/24 = **5/24**.\n\nResposta **C**.",
        {"A": "1/96 = 1/12 · 1/8: **multiplica** os dois caminhos em vez de somar (eles são alternativas, não etapas).",
         "B": "1/64 não corresponde a nenhuma combinação natural dos caminhos do mapa; seria (1/2)⁶, como se houvesse seis escolhas de 1/2 em sequência.",
         "D": "1/4 não sai de um erro de cálculo que conseguimos identificar; é maior que cada caminho e menor que a soma correta (≈ 0,21 < 0,25).",
         "E": "5/12 = 1/6 + 1/4: esquece a primeira escolha na entrada (1/2) nos dois caminhos."},
        "Siga cada caminho possível até IV multiplicando as chances de cada escolha; depois some os caminhos.",
        recs(152),
        [cl(MAT, EST, "noções de probabilidade", "Probabilidade em árvore de caminhos"),
         cl(MAT, EST, "noções de probabilidade", "Regra do produto e da soma")],
        "**Objetivo:** calcular probabilidade com eventos sucessivos e alternativos.\n\n**O que facilita:** o mapa permite montar a árvore.\n\n**O que dificulta:** é uma das questões mais difíceis da prova (\"dificílima\" segundo o INEP); exige perceber que o nó de cima tem **três** saídas e que os dois caminhos se **somam**."
        + nota(152) + inep(152),
        "Monte o mapa no pátio com giz e faça a turma \"jogar moeda e dado\" em cada bifurcação para estimar a probabilidade.",
        "Simulações de probabilidade como esta são usadas no planejamento de rotas e de sinalização em parques e eventos.",
        recsp(152),
        fontes(152)),
    "153": mc(
        "Casos de dengue em 8 regiões: Oeste 237, Centro 262, Norte 158, Sul 159, Noroeste 160, Leste 278, Centro-Oeste 300, Centro-Sul 278. A prefeitura contratará **10 funcionários** para cada região com casos **acima da média** e **7** para cada região com casos **menores ou iguais à média**.\n\nA pergunta: quantos funcionários serão contratados?",
        "1. Média: (237 + 262 + 158 + 159 + 160 + 278 + 300 + 278) ÷ 8 = 1 832 ÷ 8 = **229**.\n2. Acima de 229: Oeste, Centro, Leste, Centro-Oeste e Centro-Sul = **5 regiões** → 5 · 10 = 50.\n3. Abaixo: Norte, Sul, Noroeste = **3 regiões** → 3 · 7 = 21.\n4. Total: 50 + 21 = **71**.\n\nResposta **D**.",
        {"A": "59 = 1 · 10 + 7 · 7: só uma região acima da média.",
         "B": "65 = 3 · 10 + 5 · 7: inverte as quantidades (3 acima e 5 abaixo).",
         "C": "68 = 4 · 10 + 4 · 7: esquece uma das cinco regiões acima da média (por exemplo, o Oeste, com 237, que fica perto de 229).",
         "E": "80 = 8 · 10: dá 10 funcionários a todas as regiões."},
        "Calcule a média e conte quantas regiões ficam acima dela.",
        recs(153),
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Comparação de dados com a média"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de tabela de casos de dengue")],
        "**Objetivo:** calcular a média e classificar os dados.\n\n**O que facilita:** a média é inteira (questão facílima para o INEP).\n\n**O que dificulta:** contar com cuidado as regiões acima da média."
        + nota(153) + inep(153),
        "Use dados reais de dengue do município (boletins epidemiológicos) para repetir a análise.",
        "Os boletins de arboviroses do Ministério da Saúde mostram anos recentes com recordes de casos de dengue no Brasil.",
        recsp(153),
        fontes(153)),
    "154": mc(
        "Concentração de fibras de cinco marcas de pão integral: A = 2 g em 50 g; B = 5 g em 40 g; C = 5 g em 100 g; D = 6 g em 90 g; E = 7 g em 70 g. Deve-se escolher a de **maior concentração**.\n\nA pergunta: qual marca?",
        "Divida a massa de fibra pela massa de pão:\nA = 2/50 = 0,04; **B = 5/40 = 0,125**; C = 5/100 = 0,05; D = 6/90 ≈ 0,067; E = 7/70 = 0,10.\n\nA maior é a da marca **B**. Resposta **B**.",
        {"A": "0,04 é a menor concentração.",
         "C": "0,05: tem a mesma massa de fibra que B (5 g), mas em muito mais pão.",
         "D": "≈ 0,067.",
         "E": "0,10: tem a maior quantidade **absoluta** de fibra (7 g), mas a concentração é menor que a de B."},
        "Concentração é uma razão: fibra ÷ pão. Compare as razões, não só os gramas de fibra.",
        recs(154),
        [cl(MAT, NUM, "razões e proporções", "Comparação de razões: concentração de fibras"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação de frações e decimais")],
        "**Objetivo:** comparar razões.\n\n**O que facilita:** divisões simples.\n\n**O que dificulta:** E tem mais gramas de fibra, o que atrai quem compara só o numerador."
        + nota(154) + inep(154),
        "Peça que os alunos tragam rótulos de pães e calculem a concentração de fibras por 100 g.",
        "A nova rotulagem nutricional brasileira (RDC 429/2020) padronizou a tabela por 100 g, o que facilita esse tipo de comparação.",
        recsp(154),
        fontes(154)),
    "155": mc(
        "Cadeiras dobráveis do tipo \"diretor\" (encosto e assento de lona, pernas cruzadas em **X na frente e atrás**, braços laterais) foram fechadas e guardadas. Os alunos desenharam a **vista lateral** da cadeira fechada.\n\nA pergunta: qual é o esboço?\n\nAs alternativas são desenhos (perfil com encosto, braço e assento); as diferenças estão na parte de baixo: em A, só duas pernas verticais; em B, um X sem pernas verticais; em C, duas pernas verticais com uma barra horizontal embaixo; em D e E, um X entre as pernas.",
        "Na cadeira de diretor, o **X fica nos planos da frente e de trás**: a cadeira fecha \"de lado a lado\". Vista de lado, esse X aparece de perfil, como uma linha, e não como X. O que se vê de lado são a perna da frente e a de trás (verticais) e a **barra lateral de apoio no chão**, ligando as duas. Esse é o desenho da alternativa C. Resposta **C**.",
        {"A": "Falta a barra inferior que liga as pernas de cada lado, visível na figura da cadeira.",
         "B": "Mostra um X na lateral e sem as pernas verticais; o X não aparece de lado.",
         "D": "Mostra o X de lado; ele está na frente, não na lateral.",
         "E": "Também mostra o X de lado (com a barra), o que não corresponde à vista lateral."},
        "Na figura, onde está o X: na frente ou nas laterais? Vista de lado, o que acontece com uma figura que está num plano de frente?",
        recs(155),
        [cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Vistas ortogonais: vista lateral de objeto dobrável"),
         cl(MAT, GEO, "posições de retas", "Planos vistos de perfil")],
        "**Objetivo:** visualizar a vista lateral de um objeto.\n\n**O que facilita:** é um objeto conhecido (questão \"para não zerar\" segundo o INEP).\n\n**O que dificulta:** imaginar a cadeira fechada; quem lembra do X tende a desenhá-lo também de lado."
        + nota(155) + inep(155),
        "Leve uma cadeira dobrável e peça que os alunos desenhem as vistas frontal, lateral e superior, aberta e fechada.",
        "Desenho técnico com vistas ortogonais é a base de projetos de móveis e da impressão 3D.",
        recsp(155),
        fontes(155)),
}

salvar(PROVA, F)
