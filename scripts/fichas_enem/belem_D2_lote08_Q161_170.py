#!/usr/bin/env python3
"""ENEM 2025, aplicação especial de Belém (COP 30), 2º dia (caderno 7, azul): fichas das questões 161 a 170."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_belem_D2_CD7"
MAT = "Matemática"
NUM, GEO, EST, ALG = "Conhecimentos numéricos", "Conhecimentos geométricos", "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2025-belem/dia-2-questao-{n}"

for n in range(161, 171):
    novo(f"mem{n}", f"Resolução da questão {n} do ENEM 2025 Belém (caderno azul)", MEM.format(n=n), "comentario")
W = "https://pt.wikipedia.org/wiki/"
novo("desvio_padrao", "Desvio padrão", W + "Desvio_padr%C3%A3o", "wikipedia")
novo("variancia", "Variância", W + "Vari%C3%A2ncia", "wikipedia")
novo("imc", "Índice de massa corporal", W + "%C3%8Dndice_de_massa_corporal", "wikipedia")
novo("coroa_circular", "Coroa circular", W + "Coroa_circular", "wikipedia")
novo("area_circulo", "Área de um círculo", W + "%C3%81rea_de_um_c%C3%ADrculo", "wikipedia")
novo("fukushima", "Acidente nuclear de Fukushima I", W + "Acidente_nuclear_de_Fukushima_I", "wikipedia")
novo("escala", "Escala (medidas)", W + "Escala_(medidas)", "wikipedia")
novo("bps", "Bit por segundo", W + "Bit_por_segundo", "wikipedia")
novo("taxa_transf", "Taxa de transferência de dados", W + "Taxa_de_transfer%C3%AAncia_de_dados", "wikipedia")
novo("funcao_afim", "Função afim", W + "Fun%C3%A7%C3%A3o_afim", "wikipedia")
novo("mediana", "Mediana (estatística)", W + "Mediana_(estat%C3%ADstica)", "wikipedia")
novo("tendencia_central", "Tendência central", W + "Tend%C3%AAncia_central", "wikipedia")
novo("cep", "Controle estatístico de processos", W + "Controle_estat%C3%ADstico_de_processos", "wikipedia")
novo("prob", "Probabilidade", W + "Probabilidade", "wikipedia")
novo("conjunto", "Conjunto (união de conjuntos)", W + "Conjunto", "wikipedia")

F = {
    "161": mc(
        "Um investimento é classificado pelo **desvio padrão (dₚ)** dos retornos: muito baixo (dₚ < 5%), baixo (5% a 10%), moderado (10% a 20%), alto (20% a 30%) e muito alto (30% ou mais). Os retornos de cinco meses foram **3%, 15%, 6%, 9% e 12%**.\n\nA pergunta: qual é a classificação do risco?",
        "**1. Média:** (3 + 15 + 6 + 9 + 12) ÷ 5 = 45 ÷ 5 = **9%**.\n\n**2. Desvios em relação à média:** −6, 6, −3, 0, 3.\n\n**3. Quadrados dos desvios:** 36, 36, 9, 0, 9 → soma = **90**.\n\n**4. Variância:** 90 ÷ 5 = **18**.\n\n**5. Desvio padrão:** √18 ≈ **4,24%**, menor que 5% → **muito baixo**. Resposta **A**.\n\n(Mesmo usando a fórmula amostral, dividindo por 4, o resultado seria √22,5 ≈ 4,74%: ainda abaixo de 5%.)",
        {"B": "\"Baixo\" exigiria desvio entre 5% e 10%; quem confunde o desvio padrão com a **média** (9%) cai aqui.",
         "C": "\"Moderado\" (10% a 20%) aparece usando a **amplitude** (15 − 3 = 12) ou a **variância** (18) no lugar do desvio padrão.",
         "D": "\"Alto\" (20% a 30%) aparece usando a variância amostral (90 ÷ 4 = 22,5) como se fosse o desvio padrão; faltou tirar a raiz.",
         "E": "Nenhuma medida dos dados chega a 30% ou mais."},
        "Roteiro do desvio padrão: **média → desvios → quadrados → média dos quadrados (variância) → raiz**. Não pare na variância.",
        [rec("desvio_padrao", "correta"), rec("variancia", "D"), rec("mem161", "analise", "Memorize Vestibular")],
        [cl(MAT, EST, "desvios e variância", "Cálculo do desvio padrão de cinco retornos mensais"),
         cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Média aritmética como etapa do desvio padrão")],
        "**Objetivo:** calcular o desvio padrão e usá-lo para classificar um risco.\n\n**O que facilita:** os desvios são inteiros pequenos.\n\n**O que dificulta:** o cálculo tem várias etapas, e cada distrator corresponde a parar no lugar errado (média, amplitude, variância). Foi uma das questões mais difíceis da prova na escala do INEP.\n\n**Dados do INEP:** habilidade H29; dificílima.",
        "Compare dois investimentos fictícios com a mesma média e desvios diferentes (por exemplo, 9, 9, 9, 9, 9 e 0, 18, 0, 18, 0). Peça que os alunos digam qual preferem e por quê, antes de fazer as contas.",
        "O desvio padrão é a medida de risco mais usada no mercado financeiro; ela também aparece em boletins de qualidade industrial e em pesquisas eleitorais (margem de erro).",
        recp("desvio_padrao", "variancia")),
    "162": mc(
        "O **IMC** é a razão entre a **massa** da pessoa (em kg) e o **quadrado da altura** (em m).\n\nA pergunta: qual é a unidade do IMC?",
        "IMC = massa ÷ altura² → unidade = kg ÷ m² = **kg · m⁻²** (quilograma por metro quadrado). Lembre: dividir por m² é o mesmo que multiplicar por m⁻². Resposta **A**.",
        {"B": "kg · m⁻¹ seria massa dividida pela altura (sem elevar ao quadrado).",
         "C": "kg · m² seria massa **vezes** altura ao quadrado.",
         "D": "m · kg⁻¹ seria altura dividida pela massa (razão invertida).",
         "E": "m² · kg⁻¹ é o inverso da unidade correta."},
        "Escreva a fórmula com as unidades e simplifique: **dividir por** algo elevado a n é **multiplicar por** esse algo elevado a −n.",
        [rec("imc", "correta"), rec("mem162", "analise", "Memorize Vestibular")],
        [cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Unidade composta do IMC (kg/m²)"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Potências de expoente negativo em unidades")],
        "**Objetivo:** obter a unidade de uma grandeza definida por uma fórmula.\n\n**O que facilita:** a fórmula está descrita no texto.\n\n**O que dificulta:** transformar \"dividido por m²\" em expoente negativo.\n\n**Dados do INEP:** habilidade H10; dificuldade mediana.",
        "Peça que os alunos calculem o IMC de pessoas fictícias e escrevam a unidade em cada passo. Aproveite para discutir os limites do IMC (não distingue músculo de gordura), sem expor dados dos próprios alunos.",
        "O IMC é usado pela Organização Mundial da Saúde para classificar sobrepeso e obesidade em populações; para avaliar uma pessoa, médicos combinam o IMC com outras medidas, como a circunferência da cintura.",
        recp("imc")),
    "163": mc(
        "Após o acidente nuclear de Fukushima (2011), a questão considera uma área de isolamento circular de **raio 30 km** que é ampliada para **raio 40 km**, com o mesmo centro. Use π = 3.\n\nA pergunta: de quanto aumentou a área?",
        "O aumento é a área entre os dois círculos (uma **coroa circular**):\n\nÁrea nova − área antiga = π · 40² − π · 30² = 3 · 1.600 − 3 · 900 = 4.800 − 2.700 = **2.100 km²**. Resposta **B**.",
        {"A": "300 km² = 3 · (40 − 30)²: subtrai os raios antes de elevar ao quadrado, o que não dá a diferença das áreas.",
         "C": "4.800 km² é a área **total** do círculo novo, não o aumento.",
         "D": "7.500 km² não corresponde à diferença entre as áreas.",
         "E": "14.700 km² = 3 · (40 + 30)²: soma os raios antes de elevar ao quadrado."},
        "Aumento de área = **área nova − área antiga**. Cuidado: (40 − 30)² **não** é igual a 40² − 30².",
        [rec("coroa_circular", "correta"), rec("area_circulo", "dica"), rec("fukushima", "enunciado"), rec("mem163", "analise", "Memorize Vestibular")],
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Área da coroa circular: diferença entre áreas de círculos"),
         cl(MAT, GEO, "circunferências", "Círculos concêntricos")],
        "**Objetivo:** calcular a diferença entre as áreas de dois círculos concêntricos.\n\n**O que facilita:** π = 3 e raios redondos.\n\n**O que dificulta:** o erro de \"elevar a diferença\" (A) e o de responder a área total (C).\n\n**Dados do INEP:** habilidade H14; dificuldade mediana.\n\n**Observação:** segundo a Wikipédia, a zona de exclusão real foi inicialmente de 20 km e depois ampliada para 30 km; a ampliação para 40 km é uma situação hipotética da questão.",
        "Desenhe no pátio dois círculos concêntricos com barbante e giz e peça que os alunos estimem qual é maior: a área do círculo de dentro ou a da \"faixa\" entre os dois. Depois calculem.",
        "Zonas de exclusão também foram criadas em Chernobyl (1986); no Brasil, o acidente com césio-137 em Goiânia (1987) exigiu isolamento e descontaminação de áreas da cidade.",
        recp("coroa_circular", "area_circulo", "fukushima")),
    "164": mc(
        "Um terreno **quadrado** tem área de **360.000 m²**. Ele foi desenhado num mapa na escala **1:2.500** e depois num novo mapa na escala **1:1.600**.\n\nA pergunta: quanto o lado do terreno aumentou no desenho, em metros, de um mapa para o outro (arredondando para duas casas)?",
        "**1. Lado real:** √360.000 = **600 m**.\n\n**2. Lado no mapa antigo (1:2.500):** 600 ÷ 2.500 = **0,24 m**.\n\n**3. Lado no mapa novo (1:1.600):** 600 ÷ 1.600 = **0,375 m**.\n\n**4. Aumento:** 0,375 − 0,24 = 0,135 m ≈ **0,14 m**. Resposta **D**.",
        {"A": "0,02 m não corresponde à diferença entre os dois desenhos do lado.",
         "B": "0,05 m também não sai das escalas dadas.",
         "C": "0,07 m é cerca da metade do valor correto.",
         "E": "0,67 m não corresponde a uma diferença de medidas no mapa; ele é maior até que o lado inteiro no mapa novo (0,375 m)."},
        "Escala 1:N → **medida no mapa = medida real ÷ N**. Quanto **menor** o N, **maior** o desenho.",
        [rec("escala", "correta"), rec("mem164", "analise", "Memorize Vestibular")],
        [cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Comparação do mesmo comprimento em duas escalas"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Raiz quadrada e arredondamento")],
        "**Objetivo:** usar duas escalas para representar a mesma medida e comparar os resultados.\n\n**O que facilita:** a raiz de 360.000 é exata (600).\n\n**O que dificulta:** lembrar de tirar a raiz para achar o lado (e não usar a área), lidar com as divisões e com o arredondamento de 0,135.\n\n**Dados do INEP:** habilidade H11; difícil.",
        "Use mapas da cidade em escalas diferentes (por exemplo, de aplicativos com zoom) e peça que os alunos meçam a mesma rua nos dois e calculem o comprimento real.",
        "Mapas em escalas maiores mostram mais detalhes; órgãos como o IBGE produzem cartas topográficas em várias escalas para usos diferentes.",
        recp("escala")),
    "165": mc(
        "**1 byte = 8 bits**, então **1 MB/s = 8 Mbps**. Duas ofertas de internet:\n- **Empresa X:** 50 **Mbps** (megabits) por R$ 50;\n- **Empresa Y:** 50 **MB/s** (megabytes) por R$ 100.\n\nA pergunta: qual empresa o consumidor deve escolher (maior taxa, menor custo) e por quê?",
        "**1. Tudo em Mbps:** Y = 50 MB/s × 8 = **400 Mbps**. X = **50 Mbps**. Y é **8 vezes** mais rápida.\n\n**2. Custo por Mbps:**\n- X: 50 ÷ 50 = **R$ 1,00 por Mbps**;\n- Y: 100 ÷ 400 = **R$ 0,25 por Mbps**.\n\nY custa **1/4** de X por Mbps. Resposta **D**.",
        {"A": "Inverte as velocidades: é Y que tem 8 vezes a taxa de X.",
         "B": "Também inverte as velocidades.",
         "C": "As taxas não são iguais: 50 MB/s é 8 vezes 50 Mbps. O \"50\" igual nos dois anúncios é a armadilha.",
         "E": "Acerta a empresa e a razão de velocidades, mas o custo por Mbps de Y é 1/4 (e não 1/8), porque Y também cobra o dobro."},
        "Antes de comparar, **converta para a mesma unidade**. b minúsculo = bit; B maiúsculo = byte (8 bits).",
        [rec("bps", "correta"), rec("taxa_transf", "dica"), rec("mem165", "analise", "Memorize Vestibular")],
        [cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Conversão entre Mbps e MB/s"),
         cl(MAT, NUM, "razões e proporções", "Custo por unidade de taxa de transferência")],
        "**Objetivo:** converter unidades de taxa de transferência e comparar custo por unidade.\n\n**O que facilita:** a relação 1 MB/s = 8 Mbps está no texto.\n\n**O que dificulta:** os dois anúncios usam o mesmo número (50), o que induz a achar as taxas iguais; e é preciso combinar a razão de velocidades (8) com a de preços (2) para chegar a 1/4.\n\n**Dados do INEP:** habilidade H17; dificuldade mediana.",
        "Peça que os alunos façam um teste de velocidade da internet (em Mbps) e convertam o resultado para MB/s, estimando quanto tempo levaria para baixar um arquivo de 1 GB.",
        "Os planos de internet no Brasil são anunciados em megabits por segundo; um plano de \"100 mega\" baixa, no máximo, cerca de 12,5 megabytes por segundo.",
        recp("bps", "taxa_transf")),
    "166": mc(
        "Uma empresa de água cobra **R$ 40** fixos para até **5 m³** por mês e, acima disso, **R$ 12 por m³ que exceder 5 m³**.\n\nA pergunta: qual expressão dá o valor V para um consumo **x maior que 5 m³**?",
        "O que passa de 5 m³ é **x − 5**. Cada m³ excedente custa R$ 12:\n\nV = 40 + 12 · (x − 5) = 40 + 12x − 60 = **12x − 20**.\n\nConferindo: x = 6 → V = 72 − 20 = 52 = 40 + 12. Certo. Resposta **A**.",
        {"B": "12x − 40 dá R$ 32 para x = 6, menos do que a taxa mínima.",
         "C": "12x − 60 é só a parte do excedente, 12(x − 5); esqueceu os R$ 40 fixos.",
         "D": "12x cobra R$ 12 por **todo** o consumo, sem a regra dos 5 m³ e da taxa mínima.",
         "E": "52x multiplica (40 + 12) pelo consumo inteiro, misturando a taxa fixa com o preço por m³."},
        "Tarifa \"fixa + excedente\": escreva **V = fixo + preço · (x − limite)** e só depois simplifique. Teste com um valor fácil.",
        [rec("funcao_afim", "correta"), rec("mem166", "analise", "Memorize Vestibular")],
        [cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função afim de tarifa com taxa mínima e excedente"),
         cl(MAT, ALG, "equações e inequações", "Simplificação de expressão algébrica")],
        "**Objetivo:** modelar uma tarifa por uma função afim.\n\n**O que facilita:** é um contexto conhecido (conta de água).\n\n**O que dificulta:** lembrar que só o **excedente** (x − 5) é cobrado a R$ 12 e simplificar a expressão; a alternativa C (só o excedente) é a armadilha mais comum.\n\n**Dados do INEP:** habilidade H19; difícil.",
        "Traga uma conta de água real (sem dados pessoais) e peça que os alunos montem a função da tarifa por faixas. Depois façam o gráfico, que tem um trecho constante e um trecho inclinado.",
        "Tarifas progressivas de água (que ficam mais caras por m³ a partir de certo consumo) são usadas para estimular o uso consciente, principalmente em períodos de seca.",
        recp("funcao_afim")),
    "167": mc(
        "O gráfico mostra a taxa de pobreza no Brasil de 2012 a 2021: 27,36; 25,48; 23,72; 24,93; 26,51; 26,79; 26,86; 26,05; 25,08; 29,62 (em %).\n\nA pergunta: qual é a **mediana** dessas taxas?",
        "**1. Ordene os 10 valores:**\n23,72 · 24,93 · 25,08 · 25,48 · **26,05** · **26,51** · 26,79 · 26,86 · 27,36 · 29,62\n\n**2. Número par de valores** → a mediana é a **média dos dois centrais** (5º e 6º): (26,05 + 26,51) ÷ 2 = 52,56 ÷ 2 = **26,28%**. Resposta **C**.",
        {"A": "26,00% não é a média dos dois valores centrais.",
         "B": "26,24% é a **média aritmética** dos dez valores, não a mediana.",
         "D": "26,65% é a média de 26,51 e 26,79, os valores centrais **na ordem dos anos** (2016 e 2017). Sem ordenar os dados, a mediana sai errada.",
         "E": "26,67% não corresponde aos dois valores centrais depois de ordenados."},
        "Mediana: **primeiro ordene**, depois pegue o do meio (ou a média dos dois do meio, se a quantidade for par).",
        [rec("mediana", "correta"), rec("tendencia_central", "B"), rec("mem167", "analise", "Memorize Vestibular")],
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Mediana de 10 valores lidos num gráfico"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de gráfico de linha com rótulos")],
        "**Objetivo:** calcular a mediana de um conjunto com número par de dados.\n\n**O que facilita:** os valores estão escritos no gráfico.\n\n**O que dificulta:** ordenar dez números com casas decimais e não confundir com a média (B, que está nas alternativas justamente como armadilha).\n\n**Dados do INEP:** habilidade H27; dificuldade mediana.",
        "Peça que os alunos calculem média e mediana dos dados e discutam qual descreve melhor a década, considerando o salto de 2021. Repita retirando 2021 e veja qual medida muda mais.",
        "A pobreza aumentou em 2021, durante a pandemia, segundo o estudo citado; indicadores como esse orientam programas de transferência de renda.",
        recp("mediana", "tendencia_central")),
    "168": mc(
        "Um processo está **sob controle** se o comprimento C dos parafusos satisfaz **M − 3d ≤ C ≤ M + 3d** (M = média, d = desvio padrão). Com a máquina antiga: **M = 5,0 cm** e **d = 1,2 cm**. Com a nova: **M = 5,6 cm**, e nenhum parafuso pode ficar fora das medidas mínima e máxima da máquina antiga.\n\nA pergunta: qual o maior desvio padrão possível para a nova máquina?",
        "**1. Limites antigos:**\n- mínimo: 5,0 − 3 · 1,2 = **1,4 cm**;\n- máximo: 5,0 + 3 · 1,2 = **8,6 cm**.\n\n**2. Novo intervalo [5,6 − 3d ; 5,6 + 3d] precisa caber dentro de [1,4 ; 8,6]:**\n- lado de baixo: 5,6 − 3d ≥ 1,4 → 3d ≤ 4,2 → d ≤ 1,4;\n- lado de cima: 5,6 + 3d ≤ 8,6 → 3d ≤ 3,0 → **d ≤ 1,0**.\n\nAs duas condições valem ao mesmo tempo, então vale a mais restritiva: **d ≤ 1,00 cm**. Resposta **B**.",
        {"A": "0,60 cm satisfaz as condições, mas não é o **máximo** possível.",
         "C": "1,12 cm faria o limite superior passar de 8,6 cm (5,6 + 3,36 = 8,96).",
         "D": "1,2 cm é o desvio antigo; com a média deslocada para 5,6, o limite superior passaria de 8,6 cm.",
         "E": "1,80 cm é ainda maior que o antigo, contrariando a redução da variabilidade."},
        "Com duas desigualdades, resolva **as duas** e fique com a **mais restritiva** (o menor valor máximo).",
        [rec("cep", "correta"), rec("desvio_padrao", "dica"), rec("mem168", "analise", "Memorize Vestibular")],
        [cl(MAT, EST, "desvios e variância", "Limites de controle M ± 3d e desvio padrão máximo"),
         cl(MAT, NUM, "desigualdades", "Sistema de inequações e condição mais restritiva")],
        "**Objetivo:** usar desigualdades com média e desvio padrão para encontrar um valor máximo.\n\n**O que facilita:** as contas são simples.\n\n**O que dificulta:** interpretar o enunciado (o novo intervalo deve caber no antigo) e perceber que a média deslocada para cima torna o **limite superior** decisivo. O INEP classificou a questão como dificílima.\n\n**Dados do INEP:** habilidade H30; dificílima.",
        "Desenhe numa reta numérica o intervalo antigo [1,4; 8,6] e o novo centro 5,6. Peça que os alunos \"abram\" o novo intervalo simetricamente até encostar num dos limites. A geometria da reta mostra a resposta.",
        "Indústrias usam gráficos de controle com limites de três desvios padrão para detectar quando uma máquina começa a produzir peças fora do padrão.",
        recp("cep", "desvio_padrao")),
    "169": mc(
        "Uma vacina foi testada em **15 mulheres** e **15 homens**; imunizou **80% das mulheres** e **60% dos homens**. Um repórter liga para um número escolhido ao acaso entre os 30.\n\nA pergunta: qual é a probabilidade de a pessoa ser **homem ou** ter sido **imunizada**?",
        "**1. Contagens:**\n- mulheres imunizadas: 80% de 15 = **12**;\n- homens imunizados: 60% de 15 = **9**.\n\n**2. Casos favoráveis (homem ou imunizado):** todos os **15 homens** (imunizados ou não) + as **12 mulheres imunizadas** = **27** pessoas.\n\n(Pela fórmula: 15 + 21 − 9 = 27, descontando os homens imunizados contados duas vezes.)\n\n**3. Probabilidade:** 27 ÷ 30 = **9/10**. Resposta **E**.",
        {"A": "1/20 não corresponde a nenhuma contagem do problema.",
         "B": "3/10 (9/30) é a probabilidade de ser homem **e** imunizado, não \"ou\".",
         "C": "7/20 não corresponde à contagem dos casos favoráveis.",
         "D": "8/10 corresponde a 24 pessoas; a contagem correta dá 27 (15 homens + 12 mulheres imunizadas)."},
        "\"Ou\" em probabilidade: **some** os casos e **desconte** quem foi contado duas vezes (P(A ou B) = P(A) + P(B) − P(A e B)).",
        [rec("prob", "correta"), rec("conjunto", "dica"), rec("mem169", "analise", "Memorize Vestibular")],
        [cl(MAT, EST, "noções de probabilidade", "Probabilidade da união de eventos (homem ou imunizado)"),
         cl(MAT, NUM, "porcentagem e juros", "Porcentagens de grupos")],
        "**Objetivo:** calcular a probabilidade da união de dois eventos com interseção.\n\n**O que facilita:** os números são pequenos e dá para contar pessoa por pessoa.\n\n**O que dificulta:** não contar duas vezes os homens imunizados e não confundir \"ou\" com \"e\" (B).\n\n**Dados do INEP:** habilidade H28; difícil.",
        "Monte uma tabela de dupla entrada (homem/mulher × imunizado/não imunizado) e peça que os alunos pintem as células que satisfazem \"homem ou imunizado\". A tabela evita a dupla contagem.",
        "Testes clínicos de vacinas analisam a eficácia separando grupos (sexo, idade, doenças prévias); números como os da questão aparecem em relatórios de agências de saúde.",
        recp("prob", "conjunto")),
    "170": mc(
        "Quatro caixas começam com a **mesma quantidade** de objetos. Em cada rodada: 2 objetos vão da Caixa 1 para a 2, 2 da 2 para a 3 e 2 da 3 para a 4. Depois de **3 rodadas**, a Caixa 4 tem **30 objetos**.\n\nA pergunta: quantos objetos há na Caixa 1 depois das 3 rodadas?",
        "Em cada rodada:\n- Caixa 1: **perde 2**;\n- Caixas 2 e 3: recebem 2 e passam 2 → **não mudam**;\n- Caixa 4: **ganha 2**.\n\n**1. Quantidade inicial:** após 3 rodadas, a Caixa 4 ganhou 6 objetos. Então começou com 30 − 6 = **24**.\n\n**2. Caixa 1:** começou com 24 e perdeu 3 × 2 = 6 → **18 objetos**. Resposta **B**.",
        {"A": "12 = 24 − 12 desconta o dobro do que a Caixa 1 realmente perde.",
         "C": "22 desconta só uma rodada (24 − 2).",
         "D": "24 é a quantidade **inicial** de cada caixa, antes das rodadas.",
         "E": "36 soma em vez de subtrair (30 + 6)."},
        "Acompanhe o **saldo** de cada caixa por rodada: o que entra menos o que sai. Caixas \"do meio\" ficam iguais.",
        [rec("mem170", "analise", "Memorize Vestibular")],
        [cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Saldo de transferências entre caixas em rodadas"),
         cl(MAT, NUM, "sequências e progressões", "Variação constante por rodada")],
        "**Objetivo:** modelar transferências sucessivas e encontrar quantidades por raciocínio de saldo.\n\n**O que facilita:** os números são pequenos; dá para simular.\n\n**O que dificulta:** perceber que as caixas do meio não mudam e que é preciso primeiro descobrir a quantidade inicial a partir da Caixa 4.\n\n**Dados do INEP:** habilidade H3; dificuldade mediana.",
        "Simule com quatro copos e tampinhas: comece com 24 em cada e faça as três rodadas. Depois peça que os alunos generalizem: depois de n rodadas, quantas tampinhas há em cada copo?",
        "Raciocínios de \"saldo\" (entra menos sai) são usados em controle de estoque, fluxo de caixa e até no balanço hídrico de reservatórios.",
        recp("mem170")),
}

salvar(PROVA, F)
