#!/usr/bin/env python3
"""ENEM 2013, 2ª aplicação, 2º dia (caderno 6 cinza): fichas das questões 141 a 150 (Matemática).

Figuras conferidas nos blocos do banco: latas de 350 mL (h, r) e 175 mL (h/2, r') (141); esboço do quarto com camas de
1,2 m e 0,4 m nas paredes (142); gráfico da produção de trigo 4,87 / 2,44 / 4,09 / 6,01 / 5,4 (143); rosto com M1, M2,
M3 e a fórmula M1/M3 = M3/M5 = Φ (145; na prova está "M5", mas a medida dada é M2); logomarca AEFG (146); quadrado
ABCD e os cinco gráficos das alternativas (148). Contas dos distratores refeitas nesta sessão.
"""
from base import cl, mc, salvar
from r2013rea_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas nesta sessão (job do firecrawl, 22/12/2026): em todas a letra publicada ("caderno
# cinza") aparece e coincide com o gabarito oficial do banco. Q143: a página só traz a letra, sem comentário.
registrar("141", "um-fabricante-de-bebidas-numa-jogada-de-marketing-quer-lancar-no-mercado-novas-embalagens-de-latas/")
registrar("142", "uma-dona-de-casa-pretende-comprar-uma-escrivaninha-para-colocar-entre-duas-camas-quarto/")
registrar("143", "media-da-producao-brasileira-de-trigo-de-2005-06-2009-10/")
registrar("144", "6670/")
registrar("145", "estudos-revelam-que-independentemente-de-etnia-idade-e-condicao-social-pessoas-tem-padroes/")
registrar("146", "logomarca-de-uma-empresa-de-computacao-e-um-quadrado-aefg-com-partes-pintadas/")
registrar("147", "vulcao-puyehue-transforma-paisagem-de-cidades-na-argentina-um-vulcao-de-2-440-m-de-altura/")
registrar("148", "o-quadrado-abcd-de-centro-o-e-lado-2-cm-corresponde-trajetoria-de-uma-particula-p/")
registrar("149", "o-dono-de-uma-empresa-produtora-de-agua-mineral-explora-uma-fonte-de-onde-extrai-20-000-litros/")
registrar("150", "uma-pequena-fabrica-vende-seus-bones-em-pacotes-com-quantidades-de-unidades-variaveis/")

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
CAV = "comprimentos, áreas e volumes"
GUE = "grandezas, unidades de medida e escalas"
RP = "razões e proporções"
FUNC = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"
SEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."

F = {
    "141": mc(
        "Um fabricante quer trocar as latas cilíndricas de **350 mL** por latas com metade do volume, **175 mL**. A figura mostra a lata de 350 mL com altura h e raio r, e a nova lata com altura **h/2** e raio r'.\n\nA pergunta: qual é a relação entre o raio r' da lata de 175 mL e o raio r da lata de 350 mL?",
        "1. Volume do cilindro = π · raio² · altura. Lata grande: V = π r² h.\n2. Lata nova: V' = π (r')² · h/2. Ela deve ter metade do volume: π (r')² · h/2 = π r² h / 2.\n3. Cancelando π e h/2 dos dois lados: (r')² = r², logo **r' = r**. A metade da altura já basta para reduzir o volume à metade. Resposta **C**.",
        {"A": "Com r' = √r, a igualdade (r')² = r² não vale; a relação nem é coerente com as unidades de medida.",
         "B": "Se o raio também caísse à metade, o volume ficaria com 1/8 do original (1/4 pelo raio × 1/2 pela altura), cerca de 44 mL.",
         "D": "Com r' = 2r e altura h/2, o volume dobraria (4 × 1/2 = 2): seriam 700 mL, não 175 mL.",
         "E": "∛2 é um número fixo, que nem depende de r; não pode ser a relação entre os dois raios."},
        "Escreva o volume das duas latas. Se a altura já caiu à metade, o que precisa acontecer com o raio para o volume cair só à metade?",
        recs("141"),
        [cl(MAT, GEO, CAV, "Volume do cilindro"),
         cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Cilindro: raio e altura")],
        prof("141",
             "relacionar as dimensões de dois cilindros a partir da razão entre seus volumes.",
             "a figura já mostra a altura h/2, e a equação fica simples depois de cancelar os termos comuns.",
             "muitos alunos acham que, se o volume cai à metade, todas as medidas devem diminuir; B atrai quem divide também o raio."),
        "Peça que os alunos calculem o volume de latas reais (medindo raio e altura) e testem o que acontece ao dobrar ou dividir cada medida.",
        "Embalagens menores de bebidas são vendidas como opção de porção individual.",
        recsp("141"),
        fontes("141")),
    "142": mc(
        "Um quarto retangular de 4 m × 5 m tem duas camas com as cabeceiras encostadas na parede de **5 m**. Cada cama tem **1,2 m** de largura e fica a **0,4 m** da parede lateral. A escrivaninha vai entre as camas, com **0,4 m** de distância de cada cama para circulação.\n\nA pergunta: qual é a largura máxima da escrivaninha?",
        "Ao longo da parede de 5 m, somam-se: 0,4 (parede–cama) + 1,2 (cama) + 0,4 (circulação) + **x** (escrivaninha) + 0,4 (circulação) + 1,2 (cama) + 0,4 (cama–parede) = 5.\n\n4 + x = 5, logo **x = 1,0 m**. Resposta **B**.",
        {"A": "0,8 m sai de usar a parede de 4 m: 4 − 2,4 (camas) − 0,8 (só as duas circulações da escrivaninha) = 0,8.",
         "C": "1,4 m sai de descontar só três espaços de 0,4 m: 5 − 2,4 − 1,2 = 1,4.",
         "D": "1,6 m sai de usar a parede de 4 m e descontar só as camas: 4 − 2,4 = 1,6.",
         "E": "1,8 m esquece os 0,4 m de circulação entre a escrivaninha e as camas: 5 − 2,4 − 0,8 = 1,8."},
        "Faça uma lista de todas as medidas na parede de 5 m, da esquerda para a direita. Quantos espaços de 0,4 m existem?",
        recs("142"),
        [cl(MAT, GEO, CAV, "Soma de comprimentos em planta"),
         cl(MAT, ALG, "equações e inequações", "Equação do 1º grau")],
        prof("142",
             "montar uma equação com medidas de uma planta baixa, incluindo os espaços de circulação.",
             "todas as medidas estão no esboço ou no enunciado, e a equação é do 1º grau.",
             "o esboço mostra só dois dos quatro espaços de 0,4 m; os outros dois (entre escrivaninha e camas) estão apenas no texto."),
        "Peça que os alunos meçam a sala de aula e planejem onde caberia um móvel novo, respeitando espaços de circulação.",
        "Plantas baixas e simuladores digitais de móveis ajudam a planejar ambientes antes de comprar.",
        recsp("142"),
        fontes("142")),
    "143": mc(
        "Gráfico da produção brasileira de trigo (Globo Rural, 2009), em milhões de toneladas: 2005/06: 4,87; 2006/07: 2,44; 2007/08: 4,09; 2008/09: 6,01; 2009/10: 5,4.\n\nA pergunta: qual é a média da produção de 2005/06 a 2009/10?",
        "1. Somar as cinco safras: 4,87 + 2,44 + 4,09 + 6,01 + 5,4 = **22,81**.\n2. Dividir pelo número de safras: 22,81 ÷ 5 = **4,562**.\n3. Aproximadamente **4,56** milhões de toneladas. Resposta **C**.",
        {"A": "4,87 é a produção de 2005/06; também é o valor do meio quando as safras são postas em ordem crescente, não a média.",
         "B": SEM,
         "D": SEM,
         "E": "4,09 é a produção de 2007/08, a safra do meio do gráfico, não a média."},
        "Quantas safras há no gráfico? Some todas e divida por esse número.",
        recs("143"),
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Média aritmética"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de gráfico de colunas")],
        prof("143",
             "calcular a média aritmética de dados lidos num gráfico de colunas.",
             "os valores estão escritos sobre as colunas.",
             "a soma de cinco decimais exige atenção; A e E são valores do próprio gráfico e atraem quem não faz a conta."),
        "Peça que os alunos calculem também o valor do meio dos dados em ordem e comparem com a média, discutindo por que são diferentes.",
        "Estimativas de safra de grãos são divulgadas periodicamente por órgãos públicos e usadas no planejamento agrícola.",
        recsp("143"),
        fontes("143")),
    "144": mc(
        "Luíza vai pintar os cabelos dela e os da mãe com as cores B e C. Para a mãe (muitos fios brancos), a proporção C : B é de **1 para 3**, e são necessários **60 g** de tintura. Para Luíza (poucos fios brancos), a proporção é de **3 partes de C para 1 de B**, e são necessários **120 g**.\n\nA pergunta: quantos gramas da cor B Luíza deve comprar para as duas?",
        "1. Mãe: 1 + 3 = 4 partes; 60 ÷ 4 = 15 g por parte. Cor B = 3 partes = **45 g**.\n2. Luíza: 3 + 1 = 4 partes; 120 ÷ 4 = 30 g por parte. Cor B = 1 parte = **30 g**.\n3. Total da cor B: 45 + 30 = **75 g**. Resposta **B**.",
        {"A": "60 g é a tintura inteira da mãe, não a quantidade da cor B.",
         "C": "90 g é a quantidade da cor C para Luíza (3 × 30), não da cor B.",
         "D": "105 g é o total da cor C (15 + 90), trocando as cores.",
         "E": "180 g é a soma das duas tinturas (60 + 120), com as duas cores juntas."},
        "Em cada mistura, quantas partes há no total? Quanto vale cada parte, em gramas?",
        recs("144"),
        [cl(MAT, NUM, RP, "Divisão em partes proporcionais"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Problema com várias etapas")],
        prof("144",
             "dividir quantidades em partes proporcionais e combinar dois resultados.",
             "os números são redondos (60 ÷ 4 e 120 ÷ 4).",
             "as proporções são invertidas entre mãe e filha, e é comum trocar as cores; D é exatamente o total da cor C."),
        "Peça que os alunos resolvam o problema com uma tabela (pessoa, partes de B, partes de C, gramas) antes de fazer as contas.",
        "Embalagens de tinturas de cabelo trazem instruções sobre como misturar os produtos.",
        recsp("144"),
        fontes("144")),
    "145": mc(
        "Uma agência de modelos usa a proporção áurea, Φ = 1,618..., como critério de beleza. Mede no rosto: M1 (largura na altura dos olhos), M2 (largura do nariz) e M3 (largura da boca), e espera que M1/M3 e M3/M2 se aproximem de Φ. Medidas: I: M1 = 11, M2 = 5,5, M3 = 7. II: 10,5; 4,5; 6,5. III: 11,5; 3,5; 6,5. IV: 10; 4; 6,5. V: **10,5; 4; 6,5** (em cm).\n\nA pergunta: qual candidata foi escolhida?",
        "Calcular as duas razões de cada candidata:\n- I: 11 ÷ 7 ≈ 1,57 e 7 ÷ 5,5 ≈ 1,27.\n- II: 10,5 ÷ 6,5 ≈ 1,615 e 6,5 ÷ 4,5 ≈ 1,44.\n- III: 11,5 ÷ 6,5 ≈ 1,77 e 6,5 ÷ 3,5 ≈ 1,86.\n- IV: 10 ÷ 6,5 ≈ 1,54 e 6,5 ÷ 4 = 1,625.\n- **V: 10,5 ÷ 6,5 ≈ 1,615 e 6,5 ÷ 4 = 1,625.**\nSó a candidata V tem as **duas** razões próximas de 1,618. Resposta **E**.",
        {"A": "A candidata I tem razões 1,57 e 1,27; a segunda está longe de 1,618.",
         "B": "A candidata II acerta a primeira razão (≈ 1,615), mas a segunda dá 1,44.",
         "C": "A candidata III tem as duas razões acima de 1,75.",
         "D": "A candidata IV acerta a segunda razão (1,625), mas a primeira dá 1,54."},
        "São duas razões para cada candidata. Alguma delas tem as duas perto de 1,618?",
        recs("145"),
        [cl(MAT, NUM, RP, "Razão áurea"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Divisão com decimais e comparação")],
        prof("145",
             "calcular razões e compará-las com um valor de referência.",
             "as candidatas II, IV e V têm medidas parecidas, e basta testar as duas razões.",
             "a figura da prova escreve a segunda razão como M3/M5, mas a medida dada é M2; o aluno precisa entender que a razão é M3/M2. B e D acertam só uma das razões.",
             "Na figura da prova, a fórmula traz \"M5\" no lugar de \"M2\"; vale avisar a turma antes da resolução."),
        "Peça que os alunos discutam se uma fórmula matemática pode medir beleza e como os padrões de beleza variam entre culturas e épocas.",
        "A ligação entre proporção áurea e beleza é muito divulgada, mas é tema de debate, e padrões de beleza mudam com o tempo e a cultura.",
        recsp("145"),
        fontes("145")),
    "146": mc(
        "A logomarca é o quadrado AEFG. No lado AE, AB = BC = CD = DE. Todos os ângulos agudos da figura medem 45°. No centro há um quadrado branco com vértices nos pontos médios dos lados (como C); nos quatro cantos há triângulos cinza; entre eles, faixas pretas. Pintar as partes cinza de todas as logomarcas custou **R$ 320,00**, e as três tintas têm o mesmo preço.\n\nA pergunta: quanto custará pintar as partes pretas e as partes brancas?",
        "Chame AB = 1, então o lado do quadrado é 4 e a área total é **16**.\n1. **Branco:** o quadrado com vértices nos pontos médios dos lados tem metade da área: **8**.\n2. **Cinza:** em cada canto há um triângulo retângulo com catetos 1 (por exemplo, A, B e o ponto a 1 unidade de A no lado AG): área 1/2. Quatro cantos: **2**.\n3. **Preto:** 16 − 8 − 2 = **6**.\nO cinza (área 2) custou R$ 320,00, então cada unidade de área custa R$ 160,00. Preto: 6 × 160 = **R$ 960,00**; branco: 8 × 160 = **R$ 1 280,00**. Resposta **C**.",
        {"A": SEM,
         "B": SEM,
         "D": "R$ 1 280,00 é o custo do branco, e R$ 2 240,00 é o total menos o cinza (2 560 − 320): mistura as partes.",
         "E": "R$ 2 240,00 é o total menos o cinza, e R$ 2 560,00 é o custo da logomarca inteira."},
        "Tome AB = 1. Qual é a área do quadrado todo? Que fração dela é branca? E cinza?",
        recs("146"),
        [cl(MAT, GEO, CAV, "Áreas de quadrados e triângulos"),
         cl(MAT, NUM, RP, "Custo proporcional à área")],
        prof("146",
             "calcular frações de área numa figura composta e transformar a proporção de áreas em proporção de custos.",
             "a escolha AB = 1 deixa as áreas inteiras ou meias (16, 8, 2, 6).",
             "é preciso ver que o quadrado branco tem metade da área do quadrado maior e identificar os triângulos cinza; a figura não traz medidas numéricas."),
        "Peça que os alunos recortem a logomarca em papel quadriculado e contem os quadradinhos de cada cor.",
        "Orçamentos de pintura costumam ser calculados pela área a ser pintada, em metros quadrados.",
        recsp("146"),
        fontes("146")),
    "147": mc(
        "O vulcão Puyehue, no Chile, tem **2 440 m** de altura; o Mauna Loa, no Havaí, tem **12 000 m**. Estudantes fizeram maquetes dos dois na escala **1 : 40 000**.\n\nA pergunta: qual é a diferença, em centímetros, entre as alturas das duas maquetes?",
        "1. Diferença real: 12 000 − 2 440 = **9 560 m** = 956 000 cm.\n2. Na escala 1 : 40 000, cada 40 000 cm reais viram 1 cm: 956 000 ÷ 40 000 = **23,9 cm**.\n(Conferindo: maquetes de 30 cm e 6,1 cm.) Resposta **E**.",
        {"A": SEM,
         "B": SEM,
         "C": SEM,
         "D": SEM},
        "Converta as alturas para centímetros antes de dividir pela escala. Quantos centímetros há em 1 metro?",
        recs("147"),
        [cl(MAT, GEO, GUE, "Escala em maquetes"),
         cl(MAT, GEO, GUE, "Conversão de metros em centímetros")],
        prof("147",
             "aplicar uma escala e converter unidades de comprimento.",
             "a conta é uma subtração e uma divisão; os números dão resultado exato.",
             "o aluno precisa converter metros para centímetros; quem divide 9 560 por 40 000 encontra 0,239 (em metros) e pode errar a vírgula."),
        "Peça que os alunos façam a maquete de um prédio da cidade em escala e calculem as medidas antes de construir.",
        "Erupções vulcânicas podem lançar cinzas que atrasam ou cancelam voos, como o próprio texto da questão relata.",
        recsp("147"),
        fontes("147")),
    "148": mc(
        "Um quadrado ABCD tem centro O e lado 2 cm. Uma partícula P parte de M, ponto médio de AB, e percorre os lados passando por B, C, D, A até voltar a M (percurso total de 8 cm). F(x) é a distância de P ao centro O depois de percorrer x cm.\n\nA pergunta: qual gráfico representa F(x)? As alternativas mostram, para x de 0 a 8: A) curvas que começam em 1, sobem até cerca de 1,4 em x = 1, 3, 5, 7 e voltam a 1 em x = 2, 4, 6, 8; B) uma reta horizontal em y = 1; C) zigue-zague de segmentos retos entre 1 e 2, com picos em x = 1, 3, 5, 7; D) zigue-zague de segmentos retos começando em 2; E) curvas que começam em cerca de 1,4.",
        "1. **Início (x = 0):** P está em M, ponto médio do lado. Distância a O = metade do lado = **1**.\n2. **Em B (x = 1):** P está num vértice. A distância a O é a diagonal de um quadradinho de lado 1: **√2 ≈ 1,41**.\n3. Depois volta a 1 no meio do lado seguinte (x = 2), sobe a √2 no vértice C (x = 3), e assim por diante.\n4. Entre esses pontos a distância varia como √(1 + d²) (Pitágoras), por isso o gráfico é **curvo**, não feito de segmentos retos. Resposta **A**.",
        {"B": "A distância seria constante só se a partícula andasse num círculo; num quadrado, ela aumenta nos vértices.",
         "C": "O valor nos vértices é √2 ≈ 1,41, não 2; e entre os pontos a variação é curva, não reta.",
         "D": "Começa em 2, mas em M a distância é 1; e os trechos não são retos.",
         "E": "Começa em cerca de 1,4, valor de um vértice; P parte de M, onde a distância é 1."},
        "Qual é a distância de M até O? E de B até O? Use o desenho do quadrado dividido em quatro quadradinhos.",
        recs("148"),
        [cl(MAT, ALG, "gráficos e funções", "Gráfico de distância em função do percurso"),
         cl(MAT, GEO, "relações métricas nos triângulos", "Teorema de Pitágoras e diagonal do quadrado")],
        prof("148",
             "construir o gráfico de uma função a partir de uma situação geométrica, usando valores-chave e a forma da curva.",
             "dois valores (x = 0 e x = 1) já eliminam B, C, D e E.",
             "o aluno precisa calcular a diagonal √2 e perceber que entre os pontos a variação não é linear; C atrai quem imagina segmentos retos."),
        "Peça que os alunos calculem F(x) em x = 0; 0,5; 1; 1,5; 2 e marquem os pontos num gráfico para ver a curva.",
        "Programas de geometria dinâmica permitem simular trajetórias como esta e ver o gráfico se formar.",
        recsp("148"),
        fontes("148")),
    "149": mc(
        "Uma empresa extrai **20 000 L** de água por dia de uma fonte e guarda num reservatório de **30 m³**. Vai explorar outra fonte, com mais **25 000 L** por dia, e quer aproveitar a capacidade que sobra no reservatório atual.\n\nA pergunta: qual é o volume interno mínimo do novo reservatório?",
        "1. Converter: **1 m³ = 1 000 L**, então o reservatório atual guarda 30 000 L.\n2. Total por dia com as duas fontes: 20 000 + 25 000 = **45 000 L**.\n3. Falta guardar: 45 000 − 30 000 = **15 000 L = 15 m³**. Resposta **A**.",
        {"B": "25 m³ é só a água da nova fonte, sem aproveitar os 10 m³ livres no reservatório atual.",
         "C": SEM,
         "D": "45 m³ é o total extraído por dia; ignora o reservatório que já existe.",
         "E": SEM},
        "Quanto cabe no reservatório atual, em litros? Quanto de água haverá por dia com as duas fontes?",
        recs("149"),
        [cl(MAT, GEO, GUE, "Conversão entre litros e metros cúbicos"),
         cl(MAT, GEO, CAV, "Capacidade de reservatórios")],
        prof("149",
             "converter unidades de volume e calcular a capacidade que falta.",
             "a conversão 1 m³ = 1 000 L deixa as contas com números redondos.",
             "o enunciado mistura litros e m³; B atrai quem esquece a capacidade ociosa do reservatório atual."),
        "Peça que os alunos calculem o volume da caixa-d'água da escola (ou de casa) em m³ e em litros.",
        "Caixas-d'água e reservatórios costumam ser vendidos pela capacidade em litros, e projetos de obra usam metros cúbicos.",
        recsp("149"),
        fontes("149")),
    "150": mc(
        "O lucro de uma fábrica de bonés é dado por **L(x) = −x² + 12x − 20**, em que x é o número de bonés por pacote.\n\nA pergunta: quantos bonés o pacote deve ter para o lucro ser máximo?",
        "1. L(x) é uma função do 2º grau com coeficiente de x² negativo (a = −1): o gráfico é uma parábola com a abertura para baixo, e o ponto mais alto é o **vértice**.\n2. x do vértice = −b ÷ (2a) = −12 ÷ (2 · (−1)) = **6**.\n3. Lucro máximo: L(6) = −36 + 72 − 20 = 16. Resposta **B**.",
        {"A": SEM,
         "C": SEM,
         "D": "10 é uma das raízes da função: L(10) = −100 + 120 − 20 = 0, ou seja, lucro zero.",
         "E": SEM},
        "O gráfico de L(x) é uma parábola com a abertura para baixo. Em que ponto ela atinge o valor mais alto?",
        recs("150"),
        [cl(MAT, ALG, FUNC, "Vértice da parábola e valor máximo"),
         cl(MAT, ALG, "gráficos e funções", "Função do 2º grau em problema de lucro")],
        prof("150",
             "usar o vértice da parábola para encontrar o máximo de uma função do 2º grau.",
             "a fórmula do x do vértice resolve a questão em uma linha.",
             "D é uma raiz da função e atrai quem confunde raiz (lucro zero) com máximo."),
        "Peça que os alunos montem uma tabela de L(x) para x de 2 a 10 e vejam onde o lucro é maior.",
        "Empresas usam modelos matemáticos para estimar preços e quantidades que dão maior lucro.",
        recsp("150"),
        fontes("150")),
}

salvar(PROVA, F)
