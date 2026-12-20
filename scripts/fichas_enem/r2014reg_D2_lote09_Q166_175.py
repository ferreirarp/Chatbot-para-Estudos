#!/usr/bin/env python3
"""ENEM 2014, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 166 a 175 (Matemática).

Todas as contas (resposta e valores dos distratores) foram conferidas em Python antes de gravar.
"""
from base import cl, mc, salvar
from r2014reg_D2_comum import PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026).
# Assaad: título "Questão NNN, caderno azul do ENEM 2014" (166-169) ou resumo da busca descrevendo a questão (170-175).
# 173: só o endereço do Descomplica apareceu (sem a letra) e não apareceu página da Assaad.
registrar(166, "no-brasil-ha-varias-operadoras-e-planos-de-telefonia-celular/", AS + "31824")
registrar(167, "uma-empresa-farmaceutica-produz-medicamentos-em-pilulas-cada-uma-na-forma-de-um-cilindro/", AS + "31823")
registrar(168, "o-brasil-e-um-pais-com-uma-vantagem-economica-clara-no-terreno-dos-recursos-naturais/", AS + "31822")
registrar(169, "a-figura-1-representa-uma-gravura-retangular-com-8-m-de-comprimento-e-6-m-de-altura/", AS + "31821")
registrar(170, "uma-empresa-que-organiza-eventos-de-formatura-confecciona-canudos-de-diplomas-a-partir-de-folhas-de/", AS + "31820")
registrar(171, "uma-ponte-precisa-ser-dimensionada-de-forma-que-possa-ter-tres-pontos-de-sustentacao/", AS + "31846")
registrar(172, "os-incas-desenvolveram-uma-maneira-de-registrar-quantidades-e-representar-numeros-utilizando-um/", AS + "31837")
registrar(173, "a-maior-piscina-do-mundo-registrada-no-livro-guiness-esta-localizada-no-chile-em-san-alfonso-del/", sem_letra=True)
registrar(174, "durante-uma-epidemia-de-uma-gripe-viral-o-secretario-de-saude-de-um-municipio-comprou-16-galoes-de/", AS + "31839")
registrar(175, "os-vidros-para-veiculos-produzidos-por-certo-fabricante-tem-transparencias-entre-70-e-90/", AS + "31838")

MAT = "Matemática"
NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
VOL = "comprimentos, áreas e volumes"
UNI = "grandezas, unidades de medida e escalas"
POR = "porcentagem e juros"
SEMORIGEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."

F = {
    166: mc(
        "Um gráfico mostra o valor mensal (em reais) de cinco planos de celular (A, B, C, D e E) em função do tempo de chamadas (em minutos), de 0 a 60 min:\n- A: reta que começa em cerca de R$ 24 e sobe devagar (até cerca de R$ 44 em 60 min);\n- B: linha horizontal em R$ 50;\n- C: reta que começa em cerca de R$ 5 e sobe até cerca de R$ 56 em 60 min;\n- D: reta que começa em R$ 30 e sobe até cerca de R$ 62;\n- E: reta que começa em R$ 0 e sobe depressa (cerca de R$ 78 em 60 min).\n\nA pessoa quer gastar **exatamente R$ 30** por mês.\n\nA pergunta: qual plano dá mais tempo de chamada por esse valor?",
        "Trace uma linha horizontal em **R$ 30** e veja onde ela corta cada plano. Quanto mais à **direita**, mais minutos:\n- D: corta em **0 min** (R$ 30 é a mensalidade sem ligar);\n- A: corta perto de **18 min**;\n- E: corta perto de **23 min**;\n- C: corta perto de **30 min**, o ponto mais à direita;\n- B: nunca vale R$ 30 (custa sempre R$ 50).\n\nO plano mais vantajoso para R$ 30 é o **C**. Resposta **C**.",
        {"A": "A tem a menor inclinação (fica barato para muito tempo), mas começa em cerca de R$ 24; com R$ 30, dá só uns 18 minutos.",
         "B": "B custa sempre R$ 50; não há como gastar exatamente R$ 30.",
         "D": "D já começa em R$ 30: com esse valor, não sobra tempo de chamada.",
         "E": "E começa em R$ 0, mas sobe muito depressa; com R$ 30, dá cerca de 23 minutos."},
        "Imagine uma régua horizontal na altura de R$ 30. Qual reta ela corta mais à direita (mais minutos)?\n\nNum gráfico de custo × tempo, para o mesmo custo, o ponto mais à direita dá mais tempo.",
        recs(166),
        [cl(MAT, ALG, "gráficos e funções", "Leitura de gráficos de funções afins"),
         cl(MAT, ALG, "equações e inequações", "Interseção com a reta y = 30")],
        prof(166,
             "comparar várias retas num gráfico a partir de um valor fixo no eixo vertical.",
             "basta traçar uma linha em R$ 30 e comparar os pontos de corte.",
             "não se deixar levar pela reta que começa mais baixo (E) ou pela de menor inclinação (A); o que importa é o corte com R$ 30.",
             "A H20 pede interpretar gráfico cartesiano que represente relações entre grandezas; aqui o passo decisivo é interpretar o ponto em que cada reta atinge R$ 30 como o tempo de chamada que esse valor permite."),
        "Peça que a turma pesquise planos de celular reais e monte um gráfico parecido, decidindo qual vale mais a pena para diferentes perfis de uso.",
        "Hoje os planos cobram principalmente pelo pacote de dados, mas a comparação de custo por uso continua sendo a mesma ideia.",
        recsp(166),
        fontes(166)),
    167: mc(
        "Uma pílula tem forma de **cilindro com uma semiesfera em cada ponta**, do mesmo raio do cilindro. O cilindro tem sempre **10 mm** de comprimento. O raio vai passar de **5 mm** para **4 mm**. Use π = 3.\n\nA pergunta: de quanto será a redução do volume, em mm³?",
        "As duas semiesferas juntas formam **uma esfera**. Então o volume é: cilindro + esfera = π·r²·10 + (4/3)·π·r³.\n1. Raio 5: 3 × 25 × 10 + (4/3) × 3 × 125 = 750 + 500 = **1 250 mm³**.\n2. Raio 4: 3 × 16 × 10 + (4/3) × 3 × 64 = 480 + 256 = **736 mm³**.\n3. Redução: 1 250 − 736 = **514 mm³**.\n\nResposta **E**.",
        {"A": SEMORIGEM + " Para comparar: só a redução do cilindro dá 270 mm³, e só a da esfera, 244 mm³.",
         "B": SEMORIGEM,
         "C": SEMORIGEM,
         "D": SEMORIGEM},
        "Junte as duas semiesferas: que sólido elas formam? Calcule o volume da pílula com raio 5 e com raio 4 e subtraia.\n\nVolume do cilindro: π·r²·h. Volume da esfera: (4/3)·π·r³.",
        recs(167),
        [cl(MAT, GEO, VOL, "Volume de cilindro e esfera (sólido composto)"),
         cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Cilindro com semiesferas nas extremidades")],
        prof(167,
             "calcular a variação de volume de um sólido composto (cilindro + duas semiesferas).",
             "π = 3 deixa as contas inteiras.",
             "perceber que as duas semiesferas formam uma esfera e lembrar que o comprimento do cilindro não muda; é comum esquecer uma das partes.",
             "A H14 pede avaliar proposta de intervenção na realidade utilizando conhecimentos geométricos relacionados a grandezas e medidas; aqui o passo decisivo é avaliar a mudança de raio calculando o volume da pílula antes e depois (1 250 e 736 mm³)."),
        "Peça que a turma modele a pílula com massinha (cilindro + duas meias bolas) e discuta por que diminuir o raio reduz tanto o volume.",
        "A indústria farmacêutica ajusta forma e tamanho de comprimidos para facilitar a deglutição, especialmente para crianças e idosos.",
        recsp(167),
        fontes(167)),
    168: mc(
        "Segundo um texto de jornal (2011), dos **853 milhões de hectares** do Brasil, cerca de 470 milhões são cidades, reservas indígenas e áreas de preservação; cerca de **280 milhões** vão para a agropecuária, sendo **200 milhões** de pastagens e **80 milhões** de agricultura.\n\nA pergunta: que percentual do território a agricultura ocupa, aproximadamente?",
        "Percentual = parte ÷ todo:\n80 milhões ÷ 853 milhões ≈ **0,0938**, ou seja, cerca de **9,4%**.\n\nEstimativa rápida: 10% de 853 é 85,3; como 80 é um pouco menos, o resultado fica um pouco abaixo de 10%. Resposta **D**.",
        {"A": "32,8% ≈ 280 ÷ 853 é a área de **agropecuária** (pastagem + agricultura), não só de agricultura.",
         "B": "28,6% ≈ 80 ÷ 280 é a agricultura em relação à **agropecuária**, não ao território.",
         "C": "10,7 ≈ 853 ÷ 80: inverte a divisão (todo ÷ parte).",
         "E": "8,0% trata 80 milhões como se fossem 80 em 1 000; o território tem 853 milhões, não 1 000 milhões."},
        "Qual é a parte (agricultura) e qual é o todo (território)? Divida a parte pelo todo.\n\nPara conferir uma porcentagem, compare com 10% do todo.",
        recs(168),
        [cl(MAT, NUM, POR, "Percentual de uma parte em relação ao todo"),
         cl(MAT, NUM, "razões e proporções", "Razão entre áreas")],
        prof(168,
             "calcular o percentual da área agrícola em relação ao território.",
             "a conta é uma divisão simples e pode ser estimada.",
             "escolher a parte e o todo certos entre vários números do texto (80, 280, 853); A e B atraem quem usa a agropecuária.",
             "A H3 pede resolver situação-problema envolvendo conhecimentos numéricos; aqui o passo decisivo é identificar a parte (80 milhões) e o todo (853 milhões) e calcular a razão."),
        "Peça que a turma calcule, com os mesmos dados, o percentual de pastagens e o de áreas protegidas, e monte um gráfico de setores.",
        "A recuperação de pastagens degradadas é apontada por pesquisadores como forma de ampliar a agricultura sem desmatar novas áreas.",
        recsp(168),
        fontes(168)),
    169: mc(
        "Uma gravura retangular mede **8 m × 6 m**. Ela será reproduzida numa folha de **42 cm × 30 cm**, deixando **3 cm** livres em cada margem, ocupando o máximo possível da região disponível e mantendo as proporções.\n\nA pergunta: qual será a escala da reprodução?",
        "1. **Região disponível:** 42 − 6 = **36 cm** por 30 − 6 = **24 cm**.\n2. **Gravura em cm:** 800 cm × 600 cm (proporção 4 : 3).\n3. **Testando os lados:**\n- pela largura: 36 ÷ 800 = 1 : 22,2, mas aí a altura seria 600 ÷ 22,2 = 27 cm, maior que 24 → **não cabe**;\n- pela altura: 24 ÷ 600 = **1 : 25**; a largura fica 800 ÷ 25 = 32 cm ≤ 36 ✔.\n\nA escala é **1 : 25**. Resposta **D**.",
        {"A": SEMORIGEM,
         "B": SEMORIGEM,
         "C": "1 : 20 = 30 ÷ 600: usa a altura total da folha (30 cm), sem descontar as margens; a gravura não caberia na região disponível.",
         "E": "32 é a **largura** da reprodução em centímetros (800 ÷ 25), não a escala."},
        "Desconte as margens. Depois teste: se a largura da gravura ocupar os 36 cm, a altura cabe nos 24 cm? E se a altura ocupar os 24 cm?\n\nPara caber, vale a escala do lado mais \"apertado\".",
        recs(169),
        [cl(MAT, GEO, UNI, "Escala de redução com proporções mantidas"),
         cl(MAT, NUM, "razões e proporções", "Razão entre medidas do desenho e reais")],
        prof(169,
             "determinar a maior escala que faz a gravura caber na região disponível, mantendo a proporção.",
             "as contas são divisões simples (24 ÷ 600, 36 ÷ 800).",
             "descontar as margens nos dois lados e testar qual dimensão limita a reprodução; quem usa só a largura chega a 1 : 22,2 e a figura não cabe.",
             "A H11 pede utilizar a noção de escalas na leitura de representação de situação do cotidiano; aqui o passo decisivo é perceber que a altura (24 cm para 600 cm) limita a reprodução e dá a escala 1 : 25."),
        "Peça que cada aluno reproduza uma foto retangular numa folha com margens, escolhendo a maior escala possível.",
        "Gráficas e programas de impressão fazem esse cálculo ao \"ajustar à página\" uma imagem sem distorcê-la.",
        recsp(169),
        fontes(169)),
    170: mc(
        "Canudos de diploma são feitos com folhas de papel **quadradas**, enroladas sem folga em torno de um cilindro de madeira de **diâmetro d**, dando **5 voltas completas**. A espessura do papel é desprezível.\n\nA pergunta: quanto mede o lado da folha?",
        "1. Uma volta em torno do cilindro tem o comprimento da circunferência: **π·d** (ou 2·π·r, com r = d/2).\n2. Cinco voltas: **5·π·d**.\n3. Esse é o lado da folha que é enrolado; como a folha é quadrada, o lado mede **5πd**.\n\nResposta **D**.",
        {"A": "π·d é o comprimento de **uma** volta só.",
         "B": SEMORIGEM,
         "C": SEMORIGEM,
         "E": "10πd = 5 × 2πd: usa a fórmula 2πr com o **diâmetro** no lugar do raio."},
        "Quanto mede uma volta em torno de um cilindro de diâmetro d? E cinco voltas?\n\nComprimento da circunferência = π × diâmetro = 2 × π × raio.",
        recs(170),
        [cl(MAT, GEO, "circunferências", "Comprimento da circunferência: πd"),
         cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Expressão algébrica em função de d")],
        prof(170,
             "relacionar o lado da folha ao comprimento de cinco voltas em torno do cilindro.",
             "a ideia de \"enrolar\" leva diretamente ao comprimento da circunferência.",
             "usar o diâmetro corretamente (πd, não 2πd); quem aplica 2πr com d marca E.",
             "A H19 pede identificar representações algébricas que expressem a relação entre grandezas; aqui o passo decisivo é identificar 5πd como a expressão que relaciona o lado da folha ao diâmetro do cilindro."),
        "Peça que os alunos enrolem uma tira de papel em volta de um copo cinco vezes, meçam a tira e comparem com 5 × π × diâmetro do copo.",
        "Bobinas de papel, fios e cabos são vendidos por comprimento, calculado a partir do número de voltas e do diâmetro do carretel.",
        recsp(170),
        fontes(170)),
    171: mc(
        "Uma ponte terá **três pontos de sustentação** e carga máxima de **12 t**. O ponto central recebe **60%** da carga, e o restante é dividido **igualmente** entre os outros dois.\n\nA pergunta: com carga máxima, quanto recebe cada ponto (lateral, central, lateral)?",
        "1. Ponto central: 60% de 12 = **7,2 t**.\n2. Restante: 12 − 7,2 = 4,8 t.\n3. Cada ponto lateral: 4,8 ÷ 2 = **2,4 t**.\n\nConferindo: 2,4 + 7,2 + 2,4 = 12 ✔. Resposta **C**: 2,4 t; 7,2 t; 2,4 t.",
        {"A": "8,4 t é 70% de 12; o central recebe 60%.",
         "B": "6,0 t é 50% de 12 no ponto central.",
         "D": "4,8 t no centro é 40% de 12 (troca o central pelo restante); cada lateral teria 30%.",
         "E": "Inverte a distribuição: o central fica com menos carga que os laterais."},
        "Calcule 60% de 12. O que sobra é dividido em duas partes iguais.\n\n60% = 60/100 = 0,6.",
        recs(171),
        [cl(MAT, NUM, POR, "Porcentagem de uma quantidade"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Divisão do restante em partes iguais")],
        prof(171,
             "aplicar uma porcentagem e dividir o restante igualmente.",
             "as contas são diretas e a soma confere o resultado.",
             "poucos obstáculos; atenção à ordem pedida (lateral, central, lateral).",
             "A H3 pede resolver situação-problema envolvendo conhecimentos numéricos; aqui o passo decisivo é calcular 60% de 12 t e repartir os 40% restantes entre os dois apoios laterais."),
        "Monte com a turma uma \"ponte\" de régua apoiada em três pilhas de livros e discuta onde a carga se concentra.",
        "Engenheiros calculam a distribuição de carga em pontes e viadutos; inspeções periódicas verificam se os apoios suportam o tráfego atual.",
        recsp(171),
        fontes(171)),
    172: mc(
        "Os incas registravam números com o **quipus**: uma corda principal com cordas pendentes, em que os nós, conforme a posição, valem **milhares, centenas, dezenas e unidades**; o **zero** é representado por **nenhum nó**. Na Figura 1, o quipus representa 2 453. Na Figura 2, a corda tem, de cima para baixo: **3 nós** na faixa dos milhares, **nenhum nó** nas centenas, **6 nós** nas dezenas e **4 nós** nas unidades.\n\nA pergunta: que número a Figura 2 representa?",
        "Leia posição por posição:\n- milhares: 3 → 3 000;\n- centenas: nenhum nó → **0**;\n- dezenas: 6 → 60;\n- unidades: 4 → 4.\n\nNúmero: **3 064**. Resposta **C**.",
        {"A": "364 ignora o zero das centenas e junta os algarismos.",
         "B": "463 lê os algarismos na ordem inversa e ignora o zero.",
         "D": "3 640 põe o zero no lugar errado (nas unidades, em vez das centenas).",
         "E": "4 603 lê as posições de baixo para cima."},
        "Use a Figura 1 para entender qual faixa é de milhares, centenas, dezenas e unidades. Uma faixa sem nós vale zero.\n\nNum sistema posicional, o lugar do algarismo define seu valor.",
        recs(172),
        [cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Sistema de numeração decimal posicional")],
        prof(172,
             "ler um número num sistema posicional diferente (quipus), incluindo o zero.",
             "a Figura 1 serve de modelo e o enunciado explica a regra do zero.",
             "não esquecer a posição vazia (zero nas centenas); A e D atraem quem não marca o zero no lugar certo.",
             "A H1 pede reconhecer, no contexto social, diferentes significados e representações dos números e operações; aqui o passo decisivo é reconhecer no quipus um sistema decimal posicional em que a faixa sem nós representa o zero."),
        "Peça que a turma represente com barbante e nós números como 1 005 e 2 340 e troque com colegas para a leitura.",
        "Pesquisadores ainda estudam os quipus incas: parte deles registrava números, mas alguns podem guardar outras informações que não foram decifradas.",
        recsp(172),
        fontes(172)),
    173: mc(
        "A maior piscina do mundo, em San Alfonso del Mar (Chile), cobre um terreno de **8 hectares**. **1 hectare = 1 hectômetro quadrado**.\n\nA pergunta: qual é a área do terreno em metros quadrados?",
        "1. 1 hectômetro = **100 m**.\n2. 1 hectômetro quadrado = 100 m × 100 m = **10 000 m²**.\n3. 8 hectares = 8 × 10 000 = **80 000 m²**.\n\nResposta **E**.",
        {"A": "8 é o número de hectares, sem conversão.",
         "B": "80 = 8 × 10: usa o fator de conversão do decâmetro (1 dam = 10 m) para comprimento.",
         "C": "800 = 8 × 100: converte como se fosse comprimento (1 hm = 100 m), sem elevar ao quadrado.",
         "D": "8 000 = 8 × 1 000: usa um fator que não corresponde nem ao comprimento (100) nem à área (10 000)."},
        "Quantos metros tem 1 hectômetro? Um quadrado de 1 hm de lado tem quantos m²?\n\nEm unidades de área, o fator de conversão é o quadrado do fator de comprimento.",
        recs(173),
        [cl(MAT, GEO, UNI, "Conversão de unidades de área: hectare e metro quadrado"),
         cl(MAT, GEO, VOL, "Área do quadrado de 1 hm de lado")],
        prof(173,
             "converter hectares em metros quadrados.",
             "o enunciado dá a equivalência 1 ha = 1 hm².",
             "elevar ao quadrado o fator de conversão (100² = 10 000); C atrai quem converte área como comprimento.",
             "A H10 pede identificar relações entre grandezas e unidades de medida; aqui o passo decisivo é identificar que 1 hm² = (100 m)² = 10 000 m²."),
        "Marque no pátio um quadrado de 10 m × 10 m (100 m²) e peça que a turma estime quantos caberiam num hectare.",
        "O hectare é a unidade usada para medir áreas de lavouras, desmatamento e queimadas nos relatórios oficiais.",
        recsp(173),
        fontes(173)),
    174: mc(
        "O secretário de saúde comprou **16 galões de 4 litros** de álcool em gel para dividir igualmente entre **10 escolas**. Cada escola receberá **20 recipientes** iguais, cheios até a capacidade máxima, usando todo o gel. Recipientes à venda: I 0,125 L; II 0,250 L; III **0,320 L**; IV 0,500 L; V 0,800 L.\n\nA pergunta: que recipiente ele deve comprar?",
        "1. Total de gel: 16 × 4 = **64 litros**.\n2. Total de recipientes: 10 × 20 = **200**.\n3. Capacidade de cada recipiente: 64 ÷ 200 = **0,32 litro**.\n\nO recipiente III (0,320 L) usa todo o gel. Resposta **C**.",
        {"A": "0,125 L × 200 = 25 L: sobrariam 39 litros de gel.",
         "B": "0,250 L × 200 = 50 L: sobrariam 14 litros.",
         "D": "0,500 L × 200 = 100 L: faltariam 36 litros para encher todos.",
         "E": "0,800 L × 200 = 160 L: faltaria muito gel."},
        "Quanto gel há ao todo? Quantos recipientes serão enchidos no total? Divida um pelo outro.\n\nConfira sempre: capacidade × número de recipientes = total de gel.",
        recs(174),
        [cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Divisão com decimais"),
         cl(MAT, NUM, "razões e proporções", "Distribuição igual de um volume")],
        prof(174,
             "dividir um volume total igualmente entre recipientes e escolher a capacidade adequada.",
             "as contas são simples e a resposta é exata.",
             "dividir pelo total de recipientes (200), e não só pelos 20 de uma escola (que daria 3,2 L).",
             "A H18 pede avaliar propostas de intervenção na realidade envolvendo variação de grandezas; aqui o passo decisivo é avaliar cada tipo de recipiente pela conta 64 L ÷ 200 = 0,32 L, que usa todo o gel."),
        "Peça que a turma refaça o problema com outro número de escolas e veja se algum recipiente da lista continua servindo.",
        "Durante a pandemia de covid-19, a distribuição de álcool em gel para escolas e serviços públicos exigiu exatamente esse tipo de planejamento.",
        recsp(174),
        fontes(174)),
    175: mc(
        "Os vidros de um fabricante deixam passar entre **70% e 90%** da luz, conforme o lote. As películas instaladas deixam passar entre **50% e 70%**. Uma porcentagem **P** da luz atravessa o vidro **e** a película.\n\nA pergunta: qual é o intervalo possível de P?",
        "A luz passa primeiro pelo vidro e depois pela película: as porcentagens se **multiplicam**.\n- **Mínimo:** vidro menos transparente × película menos transparente = 0,70 × 0,50 = **0,35 = 35%**.\n- **Máximo:** vidro mais transparente × película mais transparente = 0,90 × 0,70 = **0,63 = 63%**.\n\nP varia de **35% a 63%**. Resposta **A**: [35; 63].",
        {"B": SEMORIGEM + " O mínimo correto é 0,70 × 0,50 = 35%.",
         "C": "[50; 70] é só a transparência da película; ignora a perda no vidro.",
         "D": "[50; 90] junta o menor valor da película e o maior do vidro, sem multiplicar.",
         "E": "[70; 90] é só a transparência do vidro; ignora a película."},
        "Se o vidro deixa passar 70% e a película deixa passar 50% do que chegou nela, quanto da luz original atravessa os dois?\n\nPorcentagens aplicadas em sequência se multiplicam.",
        recs(175),
        [cl(MAT, NUM, POR, "Porcentagens sucessivas (produto)"),
         cl(MAT, NUM, "desigualdades", "Intervalo de valores mínimo e máximo")],
        prof(175,
             "obter o intervalo de um produto de porcentagens a partir dos intervalos de cada fator.",
             "as contas são produtos simples (0,7 × 0,5 e 0,9 × 0,7).",
             "perceber que as porcentagens se multiplicam (não se somam nem se escolhem); C, D e E atraem quem não combina os dois efeitos.",
             "A H4 pede avaliar a razoabilidade de um resultado numérico na construção de argumentos sobre afirmações quantitativas; aqui o passo decisivo é avaliar que, com vidro e película, a luz que passa tem de ser menor que a de cada um sozinho, o que leva ao produto (35% a 63%)."),
        "Use duas folhas de papel-celofane e um luxímetro de celular para medir quanta luz atravessa uma, a outra e as duas juntas.",
        "As regras de trânsito brasileiras fixam uma transparência mínima para os vidros com película, e a fiscalização usa medidores para conferir.",
        recsp(175),
        fontes(175)),
}

salvar(PROVA, {str(k): v for k, v in F.items()})  # o JSON guarda chaves em texto
