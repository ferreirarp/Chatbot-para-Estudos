#!/usr/bin/env python3
"""ENEM 2013, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 166 a 175 (Matemática).

Todas as contas (resposta e valores dos distratores) foram refeitas antes de gravar; figuras conferidas nas
páginas 27-30 do PDF renderizadas com pdftoppm (Q168 quadro de classificação, Q174 mapas, Q175 plano cartesiano).
"""
from base import cl, mc, salvar
from r2013reg_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Firecrawl sem créditos: letras lidas no resultado do WebSearch (21/12/2026) para a página de cada questão no
# Descomplica, todas iguais ao gabarito oficial. Q169: a busca trouxe a resposta (Caio e Eduardo) e as contas, mas
# disse que a letra não aparece no trecho: sem_letra. Endereços copiados de docs/status/listas/descomplica_2013_D2.txt
# (os mesmos apareceram na busca).
registrar("166", "em-setembro-de-1987-goiania-foi-palco-maior-acidente-radioativo-ocorrido-no-brasil/")
registrar("167", "ceramica-constitui-se-em-um-artefato-bastante-presente-na-historia-da-humanidade/")
registrar("168", "uma-fabrica-de-parafusos-possui-duas-maquinas-e-ii-para-producao-de-certo-tipo-de-parafuso-em/")
registrar("169", "considere-o-seguinte-jogo-de-apostas-numa-cartela-com-60-numeros-disponiveis-um-apostador-escolhe/",
          sem_letra=True)
registrar("170", "nos-estados-unidos-unidade-de-medida-de-volume-mais-utilizada-em-latas-de-refrigerante-e-onca/")
registrar("171", "na-afericao-de-um-novo-semaforo-os-tempos-sao-ajustados-de-modo-que-em-cada-ciclo-completo/")
registrar("172", "temperatura-t-de-um-forno-em-graus-centigrados-e-reduzida-por-um-sistema-partir-instante/")
registrar("173", "o-ciclo-de-atividade-magnetica-sol-tem-um-periodo-de-11-anos-o-inicio-primeiro-ciclo-registra/")
registrar("174", "figura-apresenta-dois-mapas-em-que-o-estado-rio-de-janeiro-e-visto-em-diferentes-escalas/")
registrar("175", "nos-ultimos-anos-televisao-tem-passado-por-uma-verdadeira-revolucao-em-termos-de-qualidade/")

SEMORIGEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."
NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
AG = "Conhecimentos algébricos/geométricos"
PROB = "noções de probabilidade"
RAZ = "razões e proporções"
DEP = "relações de dependência entre grandezas"
PORC = "porcentagem e juros"
VOL = "comprimentos, áreas e volumes"
ESC = "grandezas, unidades de medida e escalas"
FUNC = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"
EQ = "equações e inequações"

F = {
    "166": mc(
        "Em setembro de 1987, Goiânia foi palco do maior acidente radioativo do Brasil, com uma amostra de césio-137. A **meia-vida** de um material radioativo é o tempo para sua massa se reduzir à metade; a do césio-137 é **30 anos**. A massa restante após t anos é M(t) = A · (2,7)^(kt), em que A é a massa inicial e k é uma constante negativa. Use **log 2 ≈ 0,3**.\n\nQual é o tempo, em anos, para que a massa de césio-137 se reduza a **10%** da inicial?",
        "**Meia-vida:** M(30) = A/2 → (2,7)^(30k) = 1/2.\n\n**Queremos:** (2,7)^(kt) = 1/10.\n\nAplicando logaritmo de base 10 nas duas igualdades:\n\n- 30k · log 2,7 = log(1/2) = −log 2 = −0,3;\n- kt · log 2,7 = log(1/10) = −1.\n\nDividindo a segunda pela primeira: t/30 = −1/(−0,3) = 10/3 → t = 30 × 10/3 = **100 anos**. Resposta **E**.",
        {"A": SEMORIGEM,
         "B": SEMORIGEM,
         "C": SEMORIGEM,
         "D": SEMORIGEM},
        "Escreva duas equações: uma para a metade da massa (t = 30) e outra para 10% da massa. Aplique logaritmo nas duas e divida uma pela outra.",
        recs("166"),
        [cl(MAT, ALG, FUNC, "Função exponencial e logaritmo"),
         cl(MAT, ALG, EQ, "Equação exponencial resolvida com logaritmo")],
        prof("166",
             "usar a meia-vida e logaritmos para resolver uma equação exponencial.",
             "o valor de log 2 é dado e a constante log 2,7 se cancela na divisão.",
             "a constante k e a base 2,7 assustam; o aluno precisa perceber que não é preciso calcular k, só comparar as duas equações.",
             "A H21 pede resolver situação-problema cuja modelagem envolva conhecimentos algébricos: o aluno usa o modelo exponencial do decaimento para calcular o tempo."),
        "Monte com a turma uma tabela com a massa restante após 30, 60, 90 e 120 anos (metade, um quarto, um oitavo, um dezesseis avos) e localize onde fica 10%.",
        "O acidente com o césio-137 em Goiânia, em 1987, citado na questão, é estudado até hoje como exemplo dos riscos do descarte inadequado de material radioativo.",
        recsp("166"),
        fontes("166")),
    "167": mc(
        "Na queima, a cerâmica sofre **retração**: a evaporação da água reduz em até 20% as dimensões lineares da peça. Uma peça moldada em argila tinha base retangular de **30 cm por 15 cm**; após o cozimento, esses lados foram **reduzidos em 20%**.\n\nEm relação à área original, a área da base ficou reduzida em quanto?",
        "**Área original:** 30 × 15 = 450 cm².\n\n**Lados após o cozimento** (80% dos originais): 24 cm e 12 cm. **Área nova:** 24 × 12 = 288 cm².\n\n288/450 = 0,64: a área nova é 64% da original, ou seja, a área ficou **reduzida em 36%**. Resposta **C**.\n\n(Atalho: cada lado é multiplicado por 0,8; a área, por 0,8 × 0,8 = 0,64.)",
        {"A": "Eleva ao quadrado a redução (0,2² = 0,04), em vez de elevar ao quadrado o que sobra (0,8² = 0,64).",
         "B": "Supõe que a área diminui na mesma porcentagem que os lados; mas a área depende dos dois lados, e a redução se acumula.",
         "D": "64% é o que sobrou da área, e não quanto ela diminuiu.",
         "E": "Faz 100% − 4%, partindo do mesmo erro de elevar 20% ao quadrado."},
        "Se cada lado fica com 80% do tamanho, a área fica com quanto da original? A pergunta é sobre o que sobrou ou sobre o que diminuiu?",
        recs("167"),
        [cl(MAT, GEO, VOL, "Área do retângulo após redução dos lados"),
         cl(MAT, NUM, PORC, "Redução percentual da área")],
        prof("167",
             "relacionar a redução percentual das medidas lineares com a redução percentual da área.",
             "as medidas dadas permitem calcular as duas áreas diretamente.",
             "o aluno tende a achar que a área também cai 20% (B) ou a confundir o que sobra (64%) com o que diminui (36%).",
             "A H13 pede avaliar o resultado de uma medição na construção de um argumento consistente: o aluno avalia como a retração afeta a área da peça."),
        "Peça que os alunos desenhem um retângulo, reduzam os lados em 20% e comparem as áreas contando quadradinhos numa malha.",
        "Ceramistas e fábricas de cerâmica moldam as peças maiores que o tamanho final para compensar a retração na queima.",
        recsp("167"),
        fontes("167")),
    "168": mc(
        "Uma fábrica tem duas máquinas de parafusos. Em setembro, a máquina I produziu **54/100** do total; **25/1 000** dos parafusos dela eram defeituosos. Dos parafusos da máquina II, **38/1 000** eram defeituosos. O desempenho conjunto é classificado pela probabilidade P de um parafuso escolhido ao acaso ser defeituoso:\n\n- 0 ≤ P < 2/100: excelente;\n- 2/100 ≤ P < 4/100: bom;\n- 4/100 ≤ P < 6/100: regular;\n- 6/100 ≤ P < 8/100: ruim;\n- 8/100 ≤ P ≤ 1: péssimo.\n\nComo pode ser classificado o desempenho conjunto em setembro?",
        "A máquina II produziu 1 − 54/100 = **46/100** do total.\n\nP = (54/100 × 25/1 000) + (46/100 × 38/1 000) = 0,0135 + 0,01748 = **0,03098 ≈ 3,1%**.\n\nComo 2/100 ≤ 0,031 < 4/100, o desempenho é **bom**. Resposta **B**.",
        {"A": "Excelente exigiria P menor que 2%; a probabilidade conjunta é cerca de 3,1%.",
         "C": "Regular exigiria P entre 4% e 6%; a probabilidade conjunta é cerca de 3,1%.",
         "D": "Soma as duas taxas de defeito (2,5% + 3,8% = 6,3%) sem ponderar pela produção de cada máquina.",
         "E": "Péssimo exigiria P de pelo menos 8%, bem acima do valor conjunto."},
        "Que fração dos parafusos veio de cada máquina? Multiplique essa fração pela taxa de defeito da máquina e some as duas partes.",
        recs("168"),
        [cl(MAT, EST, PROB, "Probabilidade total (média ponderada)"),
         cl(MAT, NUM, RAZ, "Operações com frações")],
        prof("168",
             "calcular a probabilidade de defeito combinando duas fontes com pesos diferentes.",
             "as frações têm denominadores 100 e 1 000, o que permite usar porcentagens.",
             "o aluno precisa ponderar cada taxa pela produção da máquina; somar as taxas leva a D.",
             "A H29 pede utilizar conhecimentos de estatística e probabilidade como recurso para a construção de argumentação: o aluno calcula P e usa o quadro para classificar o desempenho."),
        "Simule com a turma duas \"máquinas\" (dois sacos com bolinhas de cores diferentes) e calcule a chance de tirar uma bolinha defeituosa ao misturar os dois sacos.",
        "Indústrias acompanham a taxa de peças defeituosas por linha de produção para decidir onde investir em manutenção.",
        recsp("168"),
        fontes("168")),
    "169": mc(
        "Num jogo, a cartela tem 60 números; o apostador escolhe de 6 a 10 números e são sorteados 6. Ganha quem tiver os 6 sorteados entre os escolhidos numa mesma cartela. Preço da cartela: 6 números, R$ 2; 7, R$ 12; 8, R$ 40; 9, R$ 125; 10, R$ 250. Cada apostador tem R$ 500:\n\n- Arthur: 250 cartelas de 6 números;\n- Bruno: 41 cartelas de 7 e 4 de 6;\n- Caio: 12 cartelas de 8 e 10 de 6;\n- Douglas: 4 cartelas de 9;\n- Eduardo: 2 cartelas de 10.\n\nQuais são os dois apostadores com maiores probabilidades de serem premiados?",
        "Uma cartela com n números cobre todas as combinações de 6 números escolhidos entre os n. Número de combinações de 6 cobertas:\n\n- 6 números: 1; 7 números: C(7,6) = 7; 8 números: C(8,6) = 28; 9 números: C(9,6) = 84; 10 números: C(10,6) = 210.\n\nTotal de combinações de cada apostador:\n\n- Arthur: 250 × 1 = 250\n- Bruno: 41 × 7 + 4 × 1 = 291\n- Caio: 12 × 28 + 10 × 1 = 346\n- Douglas: 4 × 84 = 336\n- Eduardo: 2 × 210 = 420\n\nOs maiores são **Eduardo (420)** e **Caio (346)**. Resposta **A**.",
        {"B": "Arthur tem o maior número de cartelas (250), mas cada uma cobre só 1 combinação: é o que tem menos chance.",
         "C": "Bruno (291) tem menos combinações que Douglas (336) e que Eduardo (420).",
         "D": "Arthur (250) e Bruno (291) são os dois com menos combinações.",
         "E": "Douglas (336) fica perto, mas Caio (346) tem mais combinações."},
        "Quantos grupos de 6 números diferentes cabem numa cartela com 7 números marcados? E com 8? Conte quantos grupos de 6 cada apostador cobre.",
        recs("169"),
        [cl(MAT, NUM, "princípios de contagem", "Combinações simples"),
         cl(MAT, EST, PROB, "Comparação de probabilidades")],
        prof("169",
             "usar combinações para comparar as probabilidades de apostadores com estratégias diferentes.",
             "todos gastam o mesmo valor, e a comparação depende só do número de combinações.",
             "é preciso calcular C(n, 6) para cada tamanho de cartela e somar; Douglas (336) e Caio (346) ficam muito próximos.",
             "A H30 pede avaliar propostas de intervenção na realidade utilizando conhecimentos de estatística e probabilidade: o aluno avalia qual estratégia de aposta dá mais chance de prêmio."),
        "Peça que os alunos listem todas as combinações de 2 números escolhidos entre 4 marcados e comparem com a fórmula C(4,2).",
        "Loterias com regras parecidas, em que se marcam mais números por um preço maior, mostram nas regras quantas combinações cada aposta cobre.",
        recsp("169"),
        fontes("169")),
    "170": mc(
        "Nos Estados Unidos, o volume das latas de refrigerante é medido em **onça fluida (fl oz)**, que equivale a aproximadamente **2,95 centilitros (cL)**. O centilitro é a centésima parte do litro. A lata comum no Brasil tem **355 mL**.\n\nQual é, aproximadamente, o volume da lata de 355 mL em onças fluidas?",
        "**Converter para centilitros:** 1 L = 100 cL = 1 000 mL, então 1 cL = 10 mL e 355 mL = **35,5 cL**.\n\n**Converter para onças:** 35,5 ÷ 2,95 ≈ **12,03 fl oz**. Resposta **C**.",
        {"A": "Inverte a divisão e erra a conversão: 2,95 ÷ 3,55 ≈ 0,83.",
         "B": "Converte 355 mL em 3,55 cL (dividindo por 100 em vez de 10): 3,55 ÷ 2,95 ≈ 1,20.",
         "D": "Multiplica em vez de dividir: 35,5 × 2,95 ≈ 104,73.",
         "E": "Divide os mililitros direto por 2,95, sem converter para centilitros: 355 ÷ 2,95 ≈ 120,34."},
        "Quantos mililitros há em 1 centilitro? Depois de passar 355 mL para centilitros, quantas vezes 2,95 cabe nesse valor?",
        recs("170"),
        [cl(MAT, GEO, ESC, "Conversão de unidades de volume"),
         cl(MAT, NUM, RAZ, "Regra de três simples")],
        prof("170",
             "converter unidades de volume entre sistemas diferentes.",
             "a equivalência é dada e a conta final é uma divisão.",
             "o aluno precisa converter mL em cL corretamente (dividir por 10) e decidir entre multiplicar e dividir; cada erro leva a uma alternativa.",
             "A H12 pede resolver situação-problema que envolva medidas de grandezas: o aluno converte o volume da lata para outra unidade."),
        "Leve rótulos de produtos importados com medidas em onças, libras ou polegadas e peça que os alunos convertam para o sistema métrico.",
        "Produtos importados trazem no rótulo medidas em unidades americanas, como a onça fluida, ao lado das unidades do sistema métrico.",
        recsp("170"),
        fontes("170")),
    "171": mc(
        "Num semáforo, em cada ciclo completo (verde-amarelo-vermelho), a luz **amarela** fica acesa **5 segundos** e o tempo da luz **verde** é **2/3 do tempo da vermelha**. A verde fica acesa **X** segundos e o ciclo dura **Y** segundos.\n\nQual expressão relaciona X e Y?",
        "**Vermelho:** se X = (2/3) × vermelho, então vermelho = **3X/2**.\n\n**Ciclo:** Y = X + 5 + 3X/2.\n\nMultiplicando tudo por 2: 2Y = 2X + 10 + 3X → 2Y = 5X + 10 → **5X − 2Y + 10 = 0**. Resposta **B**.",
        {"A": "Inverte a relação, usando vermelho = 2X/3: Y = X + 5 + 2X/3 → 3Y = 5X + 15 → 5X − 3Y + 15 = 0.",
         "C": SEMORIGEM,
         "D": SEMORIGEM,
         "E": SEMORIGEM},
        "Se o verde dura 2/3 do vermelho, o vermelho dura quantas vezes o verde? Some os três tempos para obter o ciclo.",
        recs("171"),
        [cl(MAT, ALG, EQ, "Equação com duas variáveis"),
         cl(MAT, NUM, RAZ, "Fração de uma grandeza")],
        prof("171",
             "traduzir uma situação em uma equação com duas variáveis.",
             "o ciclo é a soma de três tempos, e a amarela é constante.",
             "o aluno precisa escrever o vermelho em função do verde (3X/2, e não 2X/3) e organizar a equação; inverter a fração leva a A.",
             "A H19 pede identificar representações algébricas que expressem a relação entre grandezas: o aluno identifica a equação que relaciona o verde com o ciclo."),
        "Cronometre com a turma um semáforo perto da escola e escreva a equação que relaciona os tempos de cada cor.",
        "Os tempos dos semáforos são calculados pelos órgãos de trânsito a partir do fluxo de veículos e de pedestres.",
        recsp("171"),
        fontes("171")),
    "172": mc(
        "A temperatura T de um forno (em °C), a partir do desligamento (t = 0), segue T(t) = −t²/4 + 400, com t em minutos. A trava só é liberada quando o forno atinge **39 °C**.\n\nQual é o tempo mínimo de espera, em minutos, para que a porta possa ser aberta?",
        "Igualando a temperatura a 39:\n\n−t²/4 + 400 = 39 → t²/4 = 361 → t² = 1 444 → t = **38 minutos** (o tempo é positivo). Resposta **D**.",
        {"A": "Esquece o 4 do denominador: t² = 361 → t = 19.",
         "B": SEMORIGEM,
         "C": "20 é a raiz de 400, a temperatura inicial; não considera os 39 °C.",
         "E": "39 é a temperatura de liberação da trava, não o tempo."},
        "Troque T(t) por 39 e isole t². Não esqueça do 4 que divide t².",
        recs("172"),
        [cl(MAT, ALG, FUNC, "Função do 2º grau"),
         cl(MAT, ALG, EQ, "Equação do 2º grau incompleta")],
        prof("172",
             "resolver uma equação do 2º grau incompleta a partir de uma função que modela o resfriamento.",
             "a equação não tem termo em t, e a raiz é exata (√1 444 = 38).",
             "é preciso multiplicar por 4 antes de tirar a raiz; esquecer isso leva a A.",
             "A H23 pede avaliar propostas de intervenção na realidade utilizando conhecimentos algébricos: o aluno usa a função para decidir quando a trava pode ser liberada."),
        "Peça que os alunos montem uma tabela de T(t) para t = 0, 10, 20, 30 e 38 e desenhem o gráfico do resfriamento.",
        "Fornos industriais e de cozinha profissional têm travas de segurança que só liberam a porta abaixo de certa temperatura.",
        recsp("172"),
        fontes("172")),
    "173": mc(
        "O ciclo de atividade magnética do Sol dura **11 anos**. O primeiro ciclo registrado começou no início de **1755** e foi até o fim de **1765**; desde então todos os ciclos foram registrados (G1, 2013).\n\nEm **2101**, o Sol estará em qual ciclo?",
        "Os anos de início dos ciclos formam uma **progressão aritmética**: 1755, 1766, 1777, ..., com razão 11. O ciclo n começa em 1755 + (n − 1) × 11.\n\nDe 1755 a 2101 passam 2101 − 1755 = 346 anos; 346 ÷ 11 ≈ 31,45. Então, até 2101, já se completaram **31 ciclos** inteiros, e 2101 está no **32º ciclo**.\n\n(Conferência: o 32º ciclo começa em 1755 + 31 × 11 = 2096 e vai até 2106.) Resposta **A**.",
        {"B": SEMORIGEM,
         "C": SEMORIGEM,
         "D": SEMORIGEM,
         "E": "31 é o número de ciclos completos antes de 2101; o ano 2101 já está no ciclo seguinte, o 32º."},
        "Em que ano começa o 2º ciclo? E o 3º? Escreva a regra para o início do ciclo n e veja em qual ciclo 2101 cai.",
        recs("173"),
        [cl(MAT, NUM, "sequências e progressões", "Termo geral da progressão aritmética"),
         cl(MAT, NUM, "divisibilidade", "Divisão com resto em contagem de ciclos")],
        prof("173",
             "usar a progressão aritmética (ou a divisão com resto) para localizar um ano em ciclos periódicos.",
             "o período (11 anos) e o primeiro ciclo são dados.",
             "o aluno precisa interpretar o 31,45: 31 ciclos completos significam que 2101 está no 32º; quem para em 31 marca E.",
             "A H3 pede resolver situação-problema envolvendo conhecimentos numéricos: o aluno usa a divisão para contar os ciclos."),
        "Peça que os alunos calculem em que ciclo solar nasceram e em que ano esse ciclo começou.",
        "Os ciclos de atividade magnética do Sol são acompanhados por agências espaciais porque afetam satélites e comunicações.",
        recsp("173"),
        fontes("173")),
    "174": mc(
        "A figura mostra dois mapas: o Brasil na escala **1 : 25 000 000** e, ampliado, o estado do Rio de Janeiro na escala **1 : 4 000 000**.\n\nQuantas vezes foi ampliada a área do estado do Rio de Janeiro em relação ao mapa do Brasil?",
        "**Ampliação linear:** no mapa do Rio, 1 cm representa 4 000 000 cm; no do Brasil, 25 000 000 cm. As medidas no mapa do Rio são 25 000 000 ÷ 4 000 000 = **6,25 vezes** maiores.\n\n**Ampliação da área:** a área cresce com o quadrado da ampliação linear: 6,25² ≈ **39,06**.\n\nEsse número está entre 30 e 40. Resposta **D**.",
        {"A": "Usa a ampliação linear (6,25) como se fosse a da área; a área cresce com o quadrado.",
         "B": SEMORIGEM,
         "C": SEMORIGEM,
         "E": SEMORIGEM},
        "Quantas vezes as medidas de comprimento ficaram maiores de um mapa para o outro? E se cada lado de uma figura aumenta 6,25 vezes, quantas vezes a área aumenta?",
        recs("174"),
        [cl(MAT, GEO, ESC, "Comparação de escalas"),
         cl(MAT, GEO, "congruência e semelhança de triângulos", "Razão de áreas de figuras semelhantes")],
        prof("174",
             "comparar duas escalas e obter a razão entre as áreas representadas.",
             "as escalas são números redondos e a razão é 25/4.",
             "o aluno precisa saber que a razão das áreas é o quadrado da razão das escalas; quem para em 6,25 marca A.",
             "A H11 pede utilizar a noção de escalas na leitura de representação de situação do cotidiano: o aluno compara as escalas dos dois mapas."),
        "Use mapas do mesmo lugar em duas escalas e peça que os alunos meçam o comprimento de uma estrada e comparem a área de uma região em cada mapa.",
        "Atlas escolares e aplicativos de mapas mostram o mesmo lugar em várias escalas; ao aproximar, detalhes pequenos ficam visíveis.",
        recsp("174"),
        fontes("174")),
    "175": mc(
        "Uma emissora quer construir uma torre de transmissão **equidistante** de três antenas, cujas posições no plano cartesiano (em km) são A(30, 20), B(70, 20) e C(60, 50).\n\nEm que ponto deve ficar a torre?",
        "O ponto equidistante de A, B e C é o **centro da circunferência que passa pelos três pontos**.\n\n**Equidistante de A e B:** A e B têm o mesmo y, então o ponto fica na mediatriz de AB, a reta **x = 50** (meio de 30 e 70).\n\n**Equidistante de A e C:** com x = 50, a distância ao quadrado até A é (50 − 30)² + (y − 20)², e até C é (50 − 60)² + (y − 50)². Igualando:\n\n400 + (y − 20)² = 100 + (y − 50)² → 400 + y² − 40y + 400 = 100 + y² − 100y + 2 500 → 60y = 1 800 → **y = 30**.\n\nA torre fica em **(50 ; 30)**, a 10√5 ≈ 22,4 km de cada antena. Resposta **E**.",
        {"A": "(65 ; 35) é o ponto médio de B e C; está mais perto dessas duas antenas que de A.",
         "B": "(53 ; 30) é aproximadamente o baricentro do triângulo ((30 + 70 + 60)/3 ≈ 53; (20 + 20 + 50)/3 = 30), que não é equidistante dos vértices.",
         "C": "(45 ; 35) é o ponto médio de A e C; fica longe de B.",
         "D": "(50 ; 20) é o ponto médio de A e B; está bem mais perto delas do que de C."},
        "O ponto que fica à mesma distância de A e de B está em qual reta? Depois, procure nessa reta o ponto que também está à mesma distância de C.",
        recs("175"),
        [cl(MAT, AG, "plano cartesiano", "Distância entre pontos e mediatriz"),
         cl(MAT, AG, "circunferências", "Centro da circunferência que passa por três pontos")],
        prof("175",
             "encontrar o ponto equidistante de três pontos dados no plano cartesiano.",
             "A e B têm o mesmo y, o que dá x = 50 imediatamente.",
             "as alternativas trazem pontos médios e o baricentro, que parecem \"centrais\" mas não são equidistantes dos três; o aluno precisa calcular ou testar as distâncias.",
             "A H22 pede utilizar conhecimentos algébricos/geométricos como recurso para a construção de argumentação: o aluno usa distâncias no plano para justificar o local da torre."),
        "Marque três pontos no pátio da escola e peça que os alunos encontrem, com barbante, o ponto que fica à mesma distância dos três.",
        "A escolha do lugar de torres de transmissão de TV e de celular leva em conta a distância até as áreas que precisam receber o sinal.",
        recsp("175"),
        fontes("175")),
}

salvar(PROVA, F)
