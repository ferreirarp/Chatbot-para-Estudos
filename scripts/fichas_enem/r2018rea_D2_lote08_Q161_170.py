#!/usr/bin/env python3
"""ENEM 2018, reaplicação/PPL, 2º dia (caderno 19, azul): fichas das questões 161 a 170.

Todas as fichas têm resolução publicada (Plataforma Assaad): a da Q161 veio da sessão original; as
demais, de uma rodada de buscas posterior só para links. As análises mantêm a conferência por dois caminhos.
"""
from base import cl, mc, novo, rec, recp, salvar
from r2018rea_D2_comum import inep

PROVA = "2018_reaplicacao_D2_CD19"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

novo("ass161", "Questão 161 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23876", "comentario")

SEM = ("Há resolução publicada desta questão (ver recursos); além disso, "
       "resolvi duas vezes por caminhos diferentes, ")

# páginas cujo título (ou resumo) identifica a questão do ENEM PPL 2018, caderno azul,
# vistas em resultados de busca na rodada de links
novo("ass162", "Questão 162 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23886", "comentario")
novo("ass163", "Questão 163 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23885", "comentario")
novo("ass164", "Questão 164 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23884", "comentario")
novo("ass165", "Questão 165 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23883", "comentario")
novo("ass166", "Questão 166 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23882", "comentario")
novo("ass167", "Questão 167 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23881", "comentario")
novo("ass168", "Questão 168 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23880", "comentario")
novo("ass169", "Questão 169 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23879", "comentario")
novo("ass170", "Questão 170 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23878", "comentario")

F = {
    "161": mc(
        "Um carro tem tanque de **T litros** e pode usar o combustível **A** (preço P_A, rende **18 km/L**) ou **B** (preço P_B, rende **12 km/L**). Em duas estratégias, ele abastece duas vezes (do tanque vazio, e de novo quando esvaziar):\n- 1ª: meio tanque de **A**, depois um quarto de tanque de **B**;\n- 2ª: meio tanque de **B**, depois um quarto de tanque de **A**.\n\nAs alternativas trazem expressões para o custo C, como (A) C = (T/2)·P_A + (T/4)·P_B e (D) C = (T/2)·P_B + (T/4)·P_B.\n\nA pergunta: qual é o custo da estratégia que permite percorrer a **maior distância**?",
        "**1. Distâncias:**\n- 1ª: (T/2)·18 + (T/4)·12 = 9T + 3T = **12T** km\n- 2ª: (T/2)·12 + (T/4)·18 = 6T + 4,5T = **10,5T** km\n\nA 1ª vai mais longe.\n\n**2. Custo da 1ª:** litros × preço de cada combustível: **C = (T/2)·P_A + (T/4)·P_B**. Resposta **A**.",
        {"B": "Soma os rendimentos (18 e 12) ao custo, misturando km/L com reais; as parcelas nem têm a mesma unidade.",
         "C": "Usa 15 km/L (a média dos rendimentos) somado e multiplicado ao custo; não tem sentido como preço.",
         "D": "Usa só o preço de B nas duas parcelas; a 1ª estratégia compra meio tanque de A.",
         "E": "Multiplica o custo pelo rendimento e corresponde à 2ª estratégia (meio tanque de B), que percorre menos (10,5T)."},
        "Primeiro descubra qual estratégia vai mais longe (litros × km/L). Depois o custo é litros × preço, sem rendimento.",
        [rec("ass161", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Expressões algébricas de custo e distância"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Rendimento em km/L e custo por litro")],
        "**Objetivo:** montar expressões algébricas de distância e de custo e comparar estratégias.\n\n**O que facilita:** a comparação de distâncias é direta (12T contra 10,5T).\n\n**O que dificulta:** separar o que entra na distância (rendimento) do que entra no custo (preço); B, C e E misturam os dois.\n\n" + inep(161),
        "Peça aos alunos que comparem etanol e gasolina com preços atuais de um posto, calculando o custo por quilômetro de cada um.",
        "A regra prática dos 70% (o etanol compensa se custar até 70% da gasolina) vem justamente da razão entre os rendimentos dos dois combustíveis.",
        recp("ass161"),
        ("https://plataformaassaad.com.br/?p=23876",)),
    "162": mc(
        "Num jogo, 1 ficha **vermelha** vale 1 ponto; 3 vermelhas = 1 **azul**; 3 azuis = 1 **branca**; 3 brancas = 1 **verde**. Ao final:\n- Jogador A: 3 verdes, 1 branca, 1 azul, 4 vermelhas\n- Jogador B: 2 verdes, 4 brancas, 0 azul, 9 vermelhas\n- Jogador C: 1 verde, 5 brancas, 8 azuis, 2 vermelhas\n\nA pergunta: quem ficou em 1º, 2º e 3º lugar?",
        "Valores em pontos: vermelha = 1; azul = 3; branca = 9; verde = 27.\n\n- A: 3·27 + 1·9 + 1·3 + 4 = **97**\n- B: 2·27 + 4·9 + 0 + 9 = **99**\n- C: 1·27 + 5·9 + 8·3 + 2 = **98**\n\nOrdem: **B (99), C (98), A (97)**. Resposta **D**. (Conferido em Python.)",
        {"A": "A, B e C é a ordem pelo número de fichas **verdes** (3, 2, 1), ignorando as outras.",
         "B": "B, A e C não corresponde à pontuação: C (98) fica à frente de A (97).",
         "C": "C, B e A é a ordem pelo **total de fichas** (16, 15, 9), como se todas valessem o mesmo (conferido).",
         "E": "C, A e B põe B em último, mas B tem a maior pontuação."},
        "Converta tudo em pontos: azul = 3, branca = 9, verde = 27.",
        [rec("ass162", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Sistema de trocas em base 3 (potências de 3)"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Conversão entre unidades de valor")],
        "**Objetivo:** converter quantidades num sistema de trocas (base 3) e comparar totais.\n\n**O que facilita:** as contas são pequenas.\n\n**O que dificulta:** perceber que a verde vale 27 (3 × 3 × 3), não 3 ou 9; e as pontuações ficam muito próximas (97, 98, 99). " + SEM + "convertendo em pontos e, depois, convertendo tudo em fichas brancas (A: 10 + 7/9; B: 11; C: 10 + 8/9).\n\n" + inep(162),
        "Use material dourado ou fichas coloridas para simular trocas em base 3 e comparar com o sistema decimal (base 10).",
        "Sistemas de numeração em bases diferentes de 10 são usados na computação (base 2 e base 16).",
        recp("ass162"),
        ("https://plataformaassaad.com.br/?p=23886",)),
    "163": mc(
        "A magnitude Richter é **R = log(A/A₀)**. O terremoto do Japão (2011) teve **R = 9,0** e o da Argentina, **R = 7,0**.\n\nA pergunta: qual é a razão entre as amplitudes do Japão e da Argentina?",
        "Da definição: A = A₀·10^R.\n\n- Japão: A_J = A₀·10⁹\n- Argentina: A_Ar = A₀·10⁷\n\nRazão: A_J ÷ A_Ar = 10⁹ ÷ 10⁷ = 10² = **100**. Resposta **D**.\n\n(Ou: R_J − R_Ar = log(A_J/A_Ar) = 2 → razão = 10² = 100.)",
        {"A": "1,28 ≈ 9 ÷ 7: dividiu as magnitudes, como se a escala fosse linear (conferido).",
         "B": "2,0 = 9 − 7 é a diferença dos logaritmos; falta fazer 10² para voltar às amplitudes.",
         "C": "10^(9/7) divide os expoentes em vez de subtraí-los; na divisão de potências de mesma base, os expoentes se **subtraem**.",
         "E": "10⁹ − 10⁷ é a **diferença** das amplitudes relativas (e sem A₀), não a razão."},
        "Escreva A = A₀·10^R para cada terremoto e divida. O que acontece com os expoentes numa divisão de potências?",
        [rec("ass163", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Escala logarítmica (Richter) e razão de amplitudes"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Divisão de potências de mesma base")],
        "**Objetivo:** interpretar uma escala logarítmica.\n\n**O que facilita:** a fórmula é dada e os números são inteiros.\n\n**O que dificulta:** entender que 2 graus a mais significam 100 vezes mais amplitude; B (2,0) e A (1,28) são as armadilhas de quem trata a escala como linear. " + SEM + "pela razão das potências e pela diferença dos logaritmos.\n\n" + inep(163),
        "Compare a escala Richter com outras escalas logarítmicas (pH, decibéis) e peça que os alunos calculem quantas vezes um som de 80 dB é mais intenso que um de 60 dB.",
        "Hoje os sismólogos usam mais a escala de magnitude de momento (Mw), também logarítmica; o terremoto de Tohoku (Japão, 2011) teve Mw 9,0 a 9,1.",
        recp("ass163"),
        ("https://plataformaassaad.com.br/?p=23885",)),
    "164": mc(
        "Uma **anticlepsidra** é o sólido que sobra quando se retiram de um **cilindro equilátero** dois cones opostos pelo vértice, com as bases coincidindo com as bases do cilindro (o vértice comum fica no centro do cilindro). Ela também pode ser obtida girando uma figura plana em torno de um eixo. As alternativas mostram figuras ao lado de um eixo vertical, como: (B) um triângulo com um vértice no **meio do eixo** e o lado oposto **vertical, afastado do eixo**; (C) dois triângulos encostados no eixo em cima e embaixo, com ponta no meio do eixo; (E) um triângulo com um lado sobre o eixo e o vértice oposto apontando para fora.\n\nA pergunta: qual figura, girando em torno do eixo, gera a anticlepsidra?",
        "Pense num corte da anticlepsidra por um plano que contém o eixo: de cada lado do eixo aparece a parte do retângulo (cilindro) que **não** pertence aos cones.\n\nOs cones têm vértice no centro do eixo e base nas tampas; no corte, eles são triângulos que encostam no eixo. O que sobra, de um lado, é um triângulo com **um vértice no meio do eixo** e o **lado oposto vertical, na parede do cilindro**. Girando esse triângulo, a distância ao eixo vai de zero (no meio) até o raio (nas tampas), formando a anticlepsidra. Resposta **B**.",
        {"A": "Os triângulos sombreados ficam encostados na parede externa, com o vértice apontando para dentro: girando, retira-se um duplo cone unido pelas bases (um pião), não dois cones opostos pelos vértices.",
         "C": "Os triângulos sombreados são os próprios cones retirados: girando, gera a **clepsidra** (ampulheta de dois cones), o oposto do pedido.",
         "D": "Tem um triângulo sombreado com um lado sobre o eixo (largo no meio da altura); girando, ele gera material maciço junto ao eixo, justamente onde a anticlepsidra tem o vértice dos cones vazios.",
         "E": "Um triângulo com lado sobre o eixo e vértice para fora gera um duplo cone unido pelas bases (pião), não a anticlepsidra."},
        "Corte a anticlepsidra ao meio por um plano que passa pelo eixo. Que forma aparece de cada lado?",
        [rec("ass164", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Sólidos de revolução: cilindro menos dois cones"),
         cl(MAT, "Conhecimentos geométricos", "simetrias de figuras planas ou espaciais", "Figura plana geratriz de um sólido de revolução")],
        "**Objetivo:** reconhecer a figura plana que gera um sólido de revolução.\n\n**O que facilita:** pensar no corte longitudinal do sólido.\n\n**O que dificulta:** C gera a clepsidra (os cones retirados) e é a troca mais provável. " + SEM + "pelo corte longitudinal e pelo raio em cada altura (zero no meio, máximo nas tampas).\n\n" + inep(164),
        "Recorte as figuras das alternativas em papel, cole num palito e gire rapidamente (ou use um software de geometria 3D) para ver o sólido formado.",
        "Tornos mecânicos produzem peças de revolução (eixos, vasos, pés de mesa) girando o material e cortando o perfil da figura geratriz.",
        recp("ass164"),
        ("https://plataformaassaad.com.br/?p=23884",)),
    "165": mc(
        "O comerciante quer pôr na prateleira de melhor visibilidade o produto com **maior índice de aumento** das vendas de agosto para setembro na loja concorrente:\n- I: 400 → 450\n- II: 210 → 295\n- III: 200 → 220\n- IV: 300 → 390\n- V: 180 → 240\n\nA pergunta: qual produto deve ir para a terceira prateleira?",
        "Índice de aumento = aumento ÷ vendas de agosto:\n\n- I: 50/400 = **12,5%**\n- II: 85/210 ≈ **40,5%**\n- III: 20/200 = **10%**\n- IV: 90/300 = **30%**\n- V: 60/180 ≈ **33,3%**\n\nO maior é o do produto **II**. Resposta **B**. (Conferido em Python.)",
        {"A": "O I tem as maiores vendas absolutas, mas aumento relativo de só 12,5%.",
         "C": "O III teve o menor aumento (10%).",
         "D": "O IV teve o maior aumento **absoluto** (90 unidades), mas o índice (relativo) é 30%, menor que o do II (conferido).",
         "E": "O V tem o segundo maior índice (33,3%), abaixo do II."},
        "Índice de aumento é relativo: divida o aumento pelas vendas de agosto.",
        [rec("ass165", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Variação percentual (aumento relativo)")],
        "**Objetivo:** distinguir aumento absoluto de aumento relativo (percentual).\n\n**O que facilita:** as divisões são simples.\n\n**O que dificulta:** o IV tem o maior aumento em unidades; a armadilha é escolher D. " + SEM + "calculando as porcentagens e comparando as razões setembro/agosto (II: 1,405; V: 1,333; IV: 1,30).\n\n" + inep(165),
        "Leve notícias com crescimentos em números absolutos e percentuais e discuta qual informação é mais útil em cada caso.",
        "Redes de supermercados usam dados de vendas para decidir a posição dos produtos nas gôndolas (o chamado merchandising de prateleira).",
        recp("ass165"),
        ("https://plataformaassaad.com.br/?p=23883",)),
    "166": mc(
        "Uma planta de loteamento tem escala **1 : 1 000**. Nela, uma praça circular tem **8 cm** de diâmetro.\n\nA pergunta: qual é o diâmetro real da praça, em metros?",
        "Escala 1 : 1 000 significa que 1 cm na planta vale 1 000 cm na realidade.\n\n8 cm × 1 000 = 8 000 cm = **80 m**. Resposta **D**.",
        {"A": "1 250 não sai de nenhuma conversão natural de 8 cm com escala 1 : 1 000; seria 1 000 ÷ 8 multiplicado por 10, uma operação sem sentido.",
         "B": "800 m = 8 000 ÷ 10: converteu centímetro em metro dividindo por 10 em vez de 100.",
         "C": "125 = 1 000 ÷ 8: dividiu a escala pela medida em vez de multiplicar.",
         "E": "8 m = 8 000 ÷ 1 000: dividiu por 1 000 na conversão de unidade (como se fosse de milímetro para metro)."},
        "Multiplique a medida da planta pela escala e converta centímetros em metros (÷ 100).",
        [rec("ass166", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Escala numérica e conversão de cm para m")],
        "**Objetivo:** usar escala e conversão de unidades.\n\n**O que facilita:** a conta é uma multiplicação.\n\n**O que dificulta:** a conversão de cm para m (÷ 100); errar o fator gera B ou E. " + SEM + "pela regra de três (1 cm : 10 m, logo 8 cm : 80 m) e pela conversão direta.\n\n" + inep(166),
        "Use um mapa da cidade com escala e peça que os alunos meçam o tamanho real de uma praça conhecida.",
        "Plantas de loteamento e projetos urbanos aprovados pelas prefeituras usam escalas como 1 : 500 e 1 : 1 000.",
        recp("ass166"),
        ("https://plataformaassaad.com.br/?p=23882",)),
    "167": mc(
        "Numa empresa, **70%** dos funcionários são homens (logo 30% são mulheres). Fumam **5% dos homens** e **5% das mulheres**. Sorteia-se a ficha de um funcionário e ele é **fumante**.\n\nA pergunta: qual é a probabilidade de ser mulher?",
        "Use uma empresa de 1 000 funcionários:\n\n- homens: 700 → fumantes: 35\n- mulheres: 300 → fumantes: 15\n- total de fumantes: 50\n\nP(mulher | fumante) = 15 ÷ 50 = **30%**. Resposta **B**.\n\n(Como a taxa de fumantes é a mesma nos dois sexos, saber que a pessoa fuma não muda a proporção de mulheres.)",
        {"A": "50% supõe que, por haver duas categorias (homem e mulher), cada uma teria metade das chances; ignora que há mais homens.",
         "C": "16,7% ≈ 5% ÷ 30%: dividiu a taxa de fumantes pela fração de mulheres (conferido), conta sem sentido probabilístico.",
         "D": "5% é a porcentagem de fumantes entre as mulheres, P(fumante | mulher), não P(mulher | fumante).",
         "E": "1,5% = 30% × 5%: é a probabilidade de a pessoa ser mulher **e** fumante, sem a condição de já saber que é fumante (conferido)."},
        "Imagine 1 000 funcionários e conte quantos fumantes são homens e quantos são mulheres.",
        [rec("ass167", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade condicional (eventos independentes)")],
        "**Objetivo:** calcular uma probabilidade condicional.\n\n**O que facilita:** a taxa de fumantes é igual nos dois grupos, então a resposta é a própria fração de mulheres.\n\n**O que dificulta:** confundir P(mulher | fumante) com P(fumante | mulher) (D) ou com P(mulher e fumante) (E). " + SEM + "pela tabela de 1 000 funcionários e pela fórmula 0,3 × 0,05 ÷ 0,05.\n\n" + inep(167),
        "Monte com a turma uma tabela de dupla entrada (sexo × fumante) e calcule probabilidades condicionais nos dois sentidos.",
        "Segundo o Vigitel, do Ministério da Saúde, a proporção de fumantes adultos no Brasil caiu para cerca de 10%, e é maior entre homens do que entre mulheres.",
        recp("ass167", "tabagismo"),
        ("https://plataformaassaad.com.br/?p=23881",)),
    "168": mc(
        "O telhado é um plano quadrado ABCD apoiado sobre o forro ABOE; o triângulo **BOC** é retângulo em O, com **b = OB = 10 m** e altura **h = OC**. A inclinação ideal é **i = h × 100 ÷ b = 40%**. O número de telhas é **N = d² × 10,5**, com d = AB (lado do quadrado), e as telhas são vendidas só em **milheiros**.\n\nA pergunta: quantos milheiros, no mínimo, ele deve comprar?",
        "**1. Altura:** 40 = h × 100 ÷ 10 → **h = 4 m**.\n\n**2. Lado do quadrado:** ABCD é quadrado, então d = AB = BC, e BC é a hipotenusa de BOC: d² = 10² + 4² = **116**.\n\n**3. Telhas:** N = 116 × 10,5 = **1 218** telhas. Como só se vende em milheiros, são necessários **2 milheiros**. Resposta **B**. (Conferido em Python.)",
        {"A": "1 milheiro não basta: são 1 218 telhas. Mesmo com d = 10 (ignorando a inclinação), N = 1 050, ainda acima de 1 000; arredondar para baixo deixaria o telhado incompleto.",
         "C": "3 milheiros: vem de somar d = b + h = 14 m (2 058 telhas) em vez de usar Pitágoras (conferido).",
         "D": "6 milheiros corresponderiam a mais de 5 000 telhas (d acima de 21 m); não reproduzi esse valor por um erro comum.",
         "E": "8 milheiros: vem de inverter a fórmula da inclinação (i = b × 100 ÷ h), o que dá h = 1 000 ÷ 40 = 25 m; então d² = 10² + 25² = 725 e N = 725 × 10,5 = 7 612,5 telhas, que exigem 8 milheiros (conferido em Python). Um telhado de 25 m de altura sobre 10 m de base seria absurdo."},
        "Ache h pela inclinação, use Pitágoras no triângulo BOC para achar o lado do quadrado, calcule N e arredonde **para cima** em milheiros.",
        [rec("ass168", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "relações métricas nos triângulos", "Teorema de Pitágoras no telhado"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Inclinação percentual (h/b × 100)")],
        "**Objetivo:** combinar porcentagem de inclinação, Pitágoras e arredondamento por excesso.\n\n**O que facilita:** os números dão valores inteiros (h = 4; d² = 116).\n\n**O que dificulta:** perceber que d = BC (lado do quadrado) e arredondar para cima. C (somar b + h) e E (inverter a fórmula da inclinação, h = 25 m) foram reproduzidos; D não." + SEM + "pelo caminho h → d² → N e testando os limites (1 000 < 1 218 ≤ 2 000).\n\n" + inep(168),
        "Peça que os alunos meçam a inclinação de uma rampa ou telhado da escola (altura ÷ base × 100) e comparem com a recomendação de um fabricante de telhas.",
        "Fabricantes de telhas cerâmicas indicam inclinações mínimas (em geral entre 30% e 45%) para evitar infiltrações.",
        recp("ass168"),
        ("https://plataformaassaad.com.br/?p=23880",)),
    "169": mc(
        "A tabela traz o custo total e a receita (em milhares de reais) de um restaurante em cinco anos:\n- 1º: custo 250; receita 325\n- 2º: 270; 355\n- 3º: 290; 350\n- 4º: 280; 365\n- 5º: 260; 305\n\nLucro = receita − custo.\n\nA pergunta: qual é a média anual do lucro, em milhares de reais?",
        "Lucros anuais: 75; 85; 60; 85; 45.\n\nSoma = 350 → média = 350 ÷ 5 = **70** mil reais. Resposta **B**. (Conferido em Python; também: média das receitas 340 − média dos custos 270 = 70.)",
        {"A": "60 é o lucro do 3º ano, não a média dos cinco anos.",
         "C": "75 é a **mediana** dos lucros (45, 60, 75, 85, 85) e também o lucro do 1º ano (conferido).",
         "D": "80 não foi reproduzido por um erro comum testado; não é média, mediana nem moda dos lucros.",
         "E": "85 é a **moda** (aparece duas vezes) e o maior lucro."},
        "Calcule o lucro de cada ano e faça a média.",
        [rec("ass169", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média aritmética de valores calculados de uma tabela")],
        "**Objetivo:** calcular a média de uma grandeza derivada (lucro).\n\n**O que facilita:** os valores são inteiros e a soma é redonda.\n\n**O que dificulta:** confundir média com mediana (C) ou moda (E). " + SEM + "pela média dos lucros e pela diferença entre as médias de receita e de custo.\n\n" + inep(169),
        "Peça aos alunos que montem a planilha de lucro de uma cantina escolar fictícia e calculem média, mediana e moda.",
        "O Sebrae orienta pequenos negócios a acompanhar o lucro mês a mês, pois a média anual pode esconder meses de prejuízo.",
        recp("ass169"),
        ("https://plataformaassaad.com.br/?p=23879",)),
    "170": mc(
        "Uma mistura de tinta tem **40% de azul** (e, portanto, 60% de branco). A oficina tem **6 litros de branco**, que serão usados por inteiro.\n\nA pergunta: quantos litros de azul ela deve comprar?",
        "Os 6 L de branco são **60%** da mistura:\n\n0,6 × total = 6 → total = **10 L**.\n\nAzul = 40% de 10 = **4 L** (ou 10 − 6 = 4). Resposta **C**.",
        {"A": "2,4 = 40% de 6: aplicou a porcentagem de azul sobre o branco, e não sobre a mistura total (conferido).",
         "B": "3,6 = 60% de 6: aplicou a porcentagem do branco sobre o próprio branco (conferido).",
         "D": "9 = 6 × 1,5: tratou os 6 L de branco como 40% da mistura e calculou o restante (6 ÷ 0,4 − 6 = 9) (conferido).",
         "E": "10 L é o volume **total** da mistura, não a quantidade de azul."},
        "Se o azul é 40%, o branco é 60%. Os 6 L de branco correspondem a que porcentagem do total?",
        [rec("ass170", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Porcentagem de uma mistura: achar o total a partir de uma parte"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Proporção entre componentes (2 : 3)")],
        "**Objetivo:** usar porcentagem para encontrar o todo a partir de uma parte.\n\n**O que facilita:** os números são simples (6 L = 60%).\n\n**O que dificulta:** perceber que 40% é do **total**, não do branco (A). " + SEM + "pelo total (0,6·T = 6) e pela proporção azul : branco = 40 : 60 = 2 : 3 (azul = 6 × 2/3 = 4).\n\n" + inep(170),
        "Faça misturas de suco concentrado com água em porcentagens diferentes e peça que os alunos calculem as quantidades a partir de uma delas.",
        "Sistemas de mistura de tintas em lojas usam fórmulas em porcentagem para reproduzir exatamente a mesma cor em qualquer volume.",
        recp("ass170"),
        ("https://plataformaassaad.com.br/?p=23878",)),
}

salvar(PROVA, F)
