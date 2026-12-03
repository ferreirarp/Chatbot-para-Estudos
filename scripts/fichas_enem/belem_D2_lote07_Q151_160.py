#!/usr/bin/env python3
"""ENEM 2025, aplicação especial de Belém (COP 30), 2º dia (caderno 7, azul): fichas das questões 151 a 160."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_belem_D2_CD7"
MAT = "Matemática"
NUM, GEO, EST, ALG = "Conhecimentos numéricos", "Conhecimentos geométricos", "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2025-belem/dia-2-questao-{n}"

for n in range(151, 161):
    novo(f"mem{n}", f"Resolução da questão {n} do ENEM 2025 Belém (caderno azul)", MEM.format(n=n), "comentario")
W = "https://pt.wikipedia.org/wiki/"
novo("semelhanca", "Semelhança (geometria)", W + "Semelhan%C3%A7a_(geometria)", "wikipedia")
novo("optica_geom", "Óptica geométrica", W + "%C3%93ptica_geom%C3%A9trica", "wikipedia")
novo("funcao_afim", "Função afim", W + "Fun%C3%A7%C3%A3o_afim", "wikipedia")
novo("conducao", "Condução térmica", W + "Condu%C3%A7%C3%A3o_t%C3%A9rmica", "wikipedia")
novo("corrente_termica", "Corrente térmica", W + "Corrente_t%C3%A9rmica", "wikipedia")
novo("prop_inversa", "Proporção inversa", W + "Propor%C3%A7%C3%A3o_inversa", "wikipedia")
novo("regra3", "Regra de três", W + "Regra_de_tr%C3%AAs", "wikipedia")
novo("markup", "Markup", W + "Mark-up", "wikipedia")
novo("margem_contrib", "Margem de contribuição", W + "Margem_de_contribui%C3%A7%C3%A3o", "wikipedia")
novo("grafico_est", "Gráfico (estatística)", W + "Gr%C3%A1fico_(estat%C3%ADstica)", "wikipedia")
novo("notacao_cient", "Notação científica", W + "Nota%C3%A7%C3%A3o_cient%C3%ADfica", "wikipedia")
novo("escalas_curta_longa", "Escalas curta e longa (milhão, bilhão...)", W + "Escalas_curta_e_longa", "wikipedia")
novo("concentracao", "Concentração", W + "Concentra%C3%A7%C3%A3o", "wikipedia")
novo("pg", "Progressão geométrica", W + "Progress%C3%A3o_geom%C3%A9trica", "wikipedia")
novo("prestacao", "Prestação", W + "Presta%C3%A7%C3%A3o", "wikipedia")

F = {
    "151": mc(
        "Uma **haste de 20 cm**, paralela à parede, fica entre a parede e uma vela. A chama está a **140 cm** da parede e a **X** da haste. A sombra da haste na parede mede **H**. O esquema mostra os raios de luz saindo da chama, passando pelas pontas da haste e chegando à parede.\n\nA pergunta: qual é a relação entre H e X?",
        "Como a luz anda em linha reta, a chama, a haste e a sombra formam **dois triângulos semelhantes** com vértice na chama:\n- triângulo pequeno: \"altura\" X (distância chama–haste) e base 20 cm (haste);\n- triângulo grande: \"altura\" 140 cm (distância chama–parede) e base H (sombra).\n\nProporção: H / 20 = 140 / X → **H · X = 20 · 140 = 2.800**. Resposta **E**.",
        {"A": "H/X = 1/7 sai de uma proporção montada com as medidas trocadas; H e X são **inversamente** relacionados (quanto mais perto a haste da vela, maior a sombra).",
         "B": "H/X = 7 também supõe proporcionalidade direta, o que não ocorre.",
         "C": "700 é um quarto do valor correto; não corresponde à semelhança entre os triângulos.",
         "D": "1.400 aparece quando se usa metade da haste (10 cm) com a sombra inteira H. Como o desenho divide a sombra em H/2, use metades dos dois lados (H/2 e 10 cm) ou inteiros dos dois lados (H e 20 cm)."},
        "Sombras e câmara escura: **triângulos semelhantes com vértice na fonte de luz**. Monte a razão \"base / distância\" para os dois triângulos.",
        [rec("semelhanca", "correta"), rec("optica_geom", "enunciado"), rec("mem151", "analise", "Memorize Vestibular")],
        [cl(MAT, GEO, "congruência e semelhança de triângulos", "Semelhança de triângulos na projeção de sombra"),
         cl(MAT, NUM, "relações de dependência entre grandezas", "Grandezas inversamente proporcionais: H · X constante")],
        "**Objetivo:** usar semelhança de triângulos para relacionar o tamanho da sombra à distância entre objeto e fonte.\n\n**O que facilita:** o esquema mostra os triângulos.\n\n**O que dificulta:** o desenho marca H/2 de cada lado, o que pode levar a misturar metades e inteiros (D). E a resposta é um produto constante, não uma razão, o que surpreende quem espera proporção direta (A, B).\n\n**Dados do INEP:** habilidade H19; dificuldade mediana.",
        "Faça o experimento com uma lanterna e um lápis diante da parede: aproxime e afaste o lápis e meça a sombra. Monte uma tabela X × H e mostre que o produto fica aproximadamente constante.",
        "O mesmo princípio de triângulos semelhantes foi usado na Antiguidade para medir a altura de pirâmides e é usado hoje em projetores.",
        recp("semelhanca", "optica_geom")),
    "152": mc(
        "Segundo o IBGE, de 2000 a 2014 a **área agrícola** aumentou de cerca de **39,9 milhões** para **55,9 milhões de ha**, e a **área florestal** diminuiu de **351,4** para **317,6 milhões de ha**. A questão manda considerar **constante** a taxa de variação entre as duas áreas.\n\nA pergunta: qual gráfico (área agrícola no eixo horizontal, florestal no vertical) representa a relação?",
        "Duas informações decidem:\n- **taxa de variação constante** → a relação é de **função afim** → o gráfico é um **segmento de reta** (elimina C, D e E, que são curvas);\n- quando a área agrícola **aumenta**, a florestal **diminui** → reta **decrescente**, começando em 2000 no ponto (39,9; 351,4) e terminando em 2014 no ponto (55,9; 317,6).\n\nIsso é o gráfico **A**.",
        {"B": "É uma reta, mas **crescente**: põe 2000 embaixo e 2014 em cima, como se a área florestal tivesse aumentado.",
         "C": "É uma curva; com taxa de variação constante a relação seria uma reta.",
         "D": "Também é curva, embora decrescente.",
         "E": "Curva e crescente: falha nos dois critérios."},
        "**Taxa de variação constante = reta.** Depois confira o **sentido** (sobe ou desce) e os **pontos inicial e final**.",
        [rec("funcao_afim", "correta"), rec("mem152", "analise", "Memorize Vestibular")],
        [cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Taxa de variação constante: função afim decrescente"),
         cl(MAT, ALG, "gráficos e funções", "Reconhecimento do gráfico pela variação de duas grandezas")],
        "**Objetivo:** reconhecer que taxa de variação constante gera gráfico retilíneo e identificar se a relação é crescente ou decrescente.\n\n**O que facilita:** os gráficos são bem distintos.\n\n**O que dificulta:** perceber que os eixos são as duas áreas (e não o tempo) e que \"taxa de variação entre as áreas\" significa a inclinação da reta.\n\n**Dados do INEP:** habilidade H15; dificuldade mediana.",
        "Calcule com a turma a taxa: (317,6 − 351,4) ÷ (55,9 − 39,9) ≈ −2,1. Interprete: a cada hectare a mais de área agrícola, cerca de 2 hectares a menos de floresta (na hipótese de taxa constante). Discuta se essa relação significa causa direta.",
        "A expansão agrícola é uma das principais causas do desmatamento no Brasil, tema central das negociações da COP 30 em Belém.",
        recp("funcao_afim")),
    "153": mc(
        "O fluxo de calor por uma parede é **q = k · A · ΔT / ℓ** (condutividade × área × diferença de temperatura ÷ espessura). Dados: **q = 400 kcal/h**, **A = 10 m²**, **ℓ = 0,2 m**, **ΔT = 10 °C**. O quadro dá o k de cinco materiais: I = 0,25; II = 0,80; III = 1,25; IV = 2,00; V = 4,00.\n\nA pergunta: qual é o material?",
        "Substituindo:\n400 = k · 10 · 10 / 0,2\n400 = k · 500\n**k = 0,8** kcal/(h·m·°C).\n\nNo quadro, k = 0,80 é o material **II**. Resposta **B**.",
        {"A": "k = 0,25 não satisfaz a equação: daria q = 125 kcal/h.",
         "C": "k = 1,25 aparece quando se inverte a relação (500 ÷ 400); daria q = 625 kcal/h.",
         "D": "k = 2,00 aparece quando se multiplica pela espessura em vez de dividir; daria q = 1.000 kcal/h.",
         "E": "k = 4,00 daria q = 2.000 kcal/h."},
        "Transforme o texto (\"produto de... e o inverso de...\") em fórmula **antes** de substituir. \"Inverso de ℓ\" = 1/ℓ.",
        [rec("corrente_termica", "correta"), rec("conducao", "dica"), rec("mem153", "analise", "Memorize Vestibular")],
        [cl(MAT, ALG, "equações e inequações", "Isolar uma variável numa fórmula dada em palavras"),
         cl("Física", "O calor e os fenômenos térmicos", "Condução do calor", "Lei de Fourier: fluxo de calor por uma parede")],
        "**Objetivo:** montar uma fórmula a partir de uma descrição verbal e isolar uma variável.\n\n**O que facilita:** a conta é simples depois de montada.\n\n**O que dificulta:** traduzir \"o inverso do comprimento\" corretamente; quem multiplica por ℓ encontra outro valor.\n\n**Dados do INEP:** habilidade H22; dificuldade mediana.",
        "Mostre a analogia com a lei de Ohm (corrente = tensão ÷ resistência) e discuta por que paredes mais grossas e de materiais com k pequeno isolam melhor. Compare isopor, tijolo e concreto.",
        "O isolamento térmico de construções reduz o gasto com ar-condicionado, uma estratégia de adaptação ao calor em cidades quentes.",
        recp("corrente_termica", "conducao")),
    "154": mc(
        "Uma máquina produz **12.000 mL** de café por dia. Hoje, ela atende **40 funcionários**, cada um usando **5 vezes** por dia, sem sobrar café. A ideia é reprogramá-la para atender **50 funcionários**, cada um usando **3 vezes**.\n\nA pergunta: quantos mL a máquina deve liberar em cada uso?",
        "**1. Número de usos na nova situação:** 50 × 3 = **150 usos** por dia.\n\n**2. Café por uso:** 12.000 ÷ 150 = **80 mL**. Resposta **B**.\n\n(Hoje são 40 × 5 = 200 usos de 60 mL cada; com menos usos no total, cada dose fica maior.)",
        {"A": "48 mL = 12.000 ÷ 250 (50 × 5): usa os 50 funcionários, mas mantém 5 usos.",
         "C": "100 mL = 12.000 ÷ 120 (40 × 3): mantém os 40 funcionários com 3 usos.",
         "D": "150 é o **número de usos**, não a quantidade de café por uso.",
         "E": "240 mL = 12.000 ÷ 50: divide pelo número de funcionários, esquecendo os 3 usos de cada um."},
        "Ache a **quantidade total de usos** e divida o total disponível por ela. O dado da situação antiga (40 × 5) não é necessário para a resposta.",
        [rec("prop_inversa", "correta"), rec("regra3", "dica"), rec("mem154", "analise", "Memorize Vestibular")],
        [cl(MAT, NUM, "razões e proporções", "Divisão de um total fixo por número de usos"),
         cl(MAT, NUM, "relações de dependência entre grandezas", "Grandezas inversamente proporcionais (usos × dose)")],
        "**Objetivo:** dividir uma quantidade fixa pelo número total de usos.\n\n**O que facilita:** contas exatas.\n\n**O que dificulta:** o enunciado dá informações da situação antiga que não precisam ser usadas, e cada distrator corresponde a esquecer um dos fatores.\n\n**Dados do INEP:** habilidade H5; fácil.",
        "Proponha variações: e se a máquina passasse a produzir 15.000 mL? E se fossem 60 funcionários com 2 usos? Peça que os alunos expliquem por que dose e número de usos são inversamente proporcionais.",
        "Máquinas de café programáveis e dispensadores de água em escritórios são exemplos cotidianos de controle de doses.",
        recp("prop_inversa", "regra3")),
    "155": mc(
        "Uma empresa gastava **R$ 40** de matéria-prima e **R$ 40** de custos diversos por unidade e vendia por **R$ 120**. Os custos diversos **subiram 50%**. A empresa vai reajustar o preço de forma que, **mesmo dando 20% de desconto**, o **lucro por unidade continue o mesmo**.\n\nA pergunta: de quanto será o reajuste no preço?",
        "**1. Lucro antigo:** 120 − (40 + 40) = **R$ 40**.\n\n**2. Novo custo:** custos diversos: 40 × 1,5 = 60 → custo total = 40 + 60 = **R$ 100**.\n\n**3. Preço após o desconto:** para manter o lucro de R$ 40, a venda (já com desconto) deve ser 100 + 40 = **R$ 140**.\n\n**4. Novo preço (antes do desconto):** 0,8 · P = 140 → **P = R$ 175**.\n\n**5. Reajuste:** 175 − 120 = **R$ 55**. Resposta **E**.",
        {"A": "16 não corresponde a nenhuma etapa do raciocínio correto.",
         "B": "R$ 20 é só o aumento do custo (de 80 para 100), ignorando o desconto de 20%.",
         "C": "R$ 25 não leva em conta corretamente o desconto sobre o novo preço.",
         "D": "R$ 50 fica perto, mas o preço de R$ 170 com 20% de desconto daria R$ 136, abaixo dos R$ 140 necessários para manter o lucro."},
        "Comece pelo que **não muda** (o lucro) e trabalhe de trás para frente: preço com desconto → preço cheio. Desconto de 20% = multiplicar por 0,8.",
        [rec("margem_contrib", "dica"), rec("markup", "correta"), rec("mem155", "analise", "Memorize Vestibular")],
        [cl(MAT, NUM, "porcentagem e juros", "Aumento de custo, desconto e preço que mantém o lucro"),
         cl(MAT, ALG, "equações e inequações", "Equação do 1º grau para o preço reajustado")],
        "**Objetivo:** combinar aumento percentual de custo e desconto percentual para manter o lucro.\n\n**O que facilita:** os valores são redondos.\n\n**O que dificulta:** o desconto incide sobre o **novo** preço, o que exige dividir por 0,8; muita gente apenas soma o aumento do custo (B) ou aplica o desconto ao preço antigo.\n\n**Dados do INEP:** habilidade H18; dificuldade mediana.",
        "Simule com a turma uma \"loja\": defina custos, preço e lucro, depois aplique um aumento de custo e uma promoção. Mostre que vender com 20% de desconto exige um preço cheio 25% maior que o valor desejado (1/0,8 = 1,25).",
        "Promoções com \"desconto\" muitas vezes partem de um preço reajustado antes; órgãos de defesa do consumidor alertam para a prática de aumentar o preço antes de datas como a Black Friday.",
        recp("markup", "margem_contrib")),
    "156": mc(
        "A máquina deve ficar abaixo do **limite de segurança**, que é **80% da temperatura de referência (50 °C)**. Sempre que a temperatura **atingir ou ultrapassar** o limite, aciona-se o resfriamento. O gráfico mostra dez medições: 20, 30, 45, 43, 20, 42, 35, 40, 30 e 36 °C.\n\nA pergunta: quantas vezes o resfriamento foi acionado?",
        "**1. Limite:** 80% de 50 °C = **40 °C**.\n\n**2. Medições com 40 °C ou mais:** 45 (instante 3), 43 (instante 4), 42 (instante 6) e **40 (instante 8)**, que atinge exatamente o limite.\n\nTotal: **4** acionamentos. Resposta **D**.",
        {"A": "Zero aconteceria comparando com os 50 °C da referência, e não com o limite de 40 °C.",
         "B": "1 não corresponde a nenhuma comparação correta.",
         "C": "3 esquece o instante 8, em que a temperatura **atingiu** exatamente 40 °C, o que também aciona o resfriamento.",
         "E": "5 inclui alguma medição abaixo de 40 °C (como 36 °C)."},
        "Atenção às palavras \"atingir **ou** ultrapassar\": o valor igual ao limite também conta.",
        [rec("grafico_est", "correta"), rec("mem156", "analise", "Memorize Vestibular")],
        [cl(MAT, EST, "representação e análise de dados", "Leitura de gráfico de pontos e comparação com um limite"),
         cl(MAT, NUM, "porcentagem e juros", "80% de um valor de referência")],
        "**Objetivo:** calcular uma porcentagem e contar no gráfico os valores maiores ou iguais ao limite.\n\n**O que facilita:** o gráfico tem grade e os pontos são fáceis de ler.\n\n**O que dificulta:** a linha tracejada mostra a temperatura de referência (50 °C), e não o limite (40 °C); e o ponto exatamente em 40 °C precisa ser contado.\n\n**Dados do INEP:** habilidade H25; fácil.",
        "Peça que os alunos tracem a linha do limite (40 °C) no gráfico com régua e contem os pontos sobre ou acima dela. Discuta outras situações com \"igual ou maior\" (nota mínima, idade mínima).",
        "Sistemas de controle de temperatura estão em carros, computadores e data centers; o superaquecimento de baterias e servidores é uma preocupação crescente.",
        recp("grafico_est")),
    "157": mc(
        "A arrecadação de impostos de um país foi de **1.138,32 milhões de dólares**.\n\nA pergunta: como escrever esse valor, em dólares, em notação científica?",
        "**1. Escreva o número inteiro:** 1.138,32 milhões = 1.138,32 × 10⁶ = **1.138.320.000** dólares.\n\n**2. Notação científica** (um algarismo diferente de zero antes da vírgula): 1.138.320.000 = **1,13832 × 10⁹** (a vírgula andou 9 casas).\n\nOutra forma: 1.138,32 = 1,13832 × 10³; vezes 10⁶ (milhão) → 10³⁺⁶ = **10⁹**. Resposta **D**.",
        {"A": "10³ só representa o \"1.138,32\"; esquece o \"milhões\".",
         "B": "10⁶ só representa o \"milhões\"; esquece que 1.138,32 já é da ordem de mil.",
         "C": "10⁸ conta uma casa a menos.",
         "E": "10¹⁰ conta uma casa a mais."},
        "Separe o número em duas partes: o valor escrito (1.138,32 = 1,13832 × 10³) e a palavra (milhão = 10⁶). Depois **some os expoentes**.",
        [rec("notacao_cient", "correta"), rec("escalas_curta_longa", "dica"), rec("mem157", "analise", "Memorize Vestibular")],
        [cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Notação científica de valor escrito com \"milhões\"")],
        "**Objetivo:** converter um valor escrito com palavra (\"milhões\") para notação científica.\n\n**O que facilita:** o conteúdo é de ensino fundamental.\n\n**O que dificulta:** a combinação da vírgula decimal com o \"milhões\" confunde; muitos somam ou subtraem expoentes errado (A, B).\n\n**Dados do INEP:** habilidade H1; difícil.",
        "Dê manchetes com valores como \"R$ 3,2 bilhões\" e \"1.500 milhões\" e peça que os alunos escrevam cada um em notação científica. Mostre que 1.138,32 milhões é o mesmo que cerca de 1,14 bilhão.",
        "Orçamentos públicos e dados de arrecadação aparecem em bilhões e trilhões; a notação científica ajuda a comparar esses valores sem errar casas.",
        recp("notacao_cient", "escalas_curta_longa")),
    "158": mc(
        "Há **10 L** de refrigerante com **15% de xarope**. Adiciona-se uma quantidade **x** de xarope puro, e a nova bebida passa a ter **25% de xarope**.\n\nA pergunta: quanto xarope foi adicionado?",
        "**1. Xarope inicial:** 15% de 10 L = **1,5 L**.\n\n**2. Depois de adicionar x:** xarope = 1,5 + x; volume total = 10 + x.\n\n**3. Equação:** (1,5 + x) / (10 + x) = 0,25\n1,5 + x = 2,5 + 0,25x\n0,75x = 1\n**x = 4/3 L** (cerca de 1,33 L).\n\nResposta **B**.",
        {"A": "1 L sai de calcular 10% de 10 L (25% − 15%), esquecendo que o volume total também aumenta quando se adiciona xarope.",
         "C": "2 L dariam (1,5 + 2)/12 ≈ 29%, acima de 25%.",
         "D": "5/2 L dariam 4/12,5 = 32%.",
         "E": "4 L dariam 5,5/14 ≈ 39%."},
        "Em misturas, ao adicionar um componente, **o total também muda**: escreva a fração nova como (parte + x) / (total + x).",
        [rec("concentracao", "correta"), rec("mem158", "analise", "Memorize Vestibular")],
        [cl(MAT, NUM, "razões e proporções", "Porcentagem de um componente em mistura após adição"),
         cl(MAT, ALG, "equações e inequações", "Equação do 1º grau com a incógnita no numerador e no denominador")],
        "**Objetivo:** montar e resolver uma equação de mistura.\n\n**O que facilita:** o enunciado é curto.\n\n**O que dificulta:** é preciso perceber que o volume total aumenta; a resposta \"intuitiva\" (10% de 10 L = 1 L) está entre as alternativas.\n\n**Dados do INEP:** habilidade H21; difícil.",
        "Faça o problema com suco concentrado e água (em copos medidores) e mostre que \"somar a diferença de porcentagem\" não funciona. Depois proponha o problema inverso: quanto de água adicionar para diluir.",
        "Rótulos de bebidas e produtos de limpeza indicam concentrações em porcentagem; diluir ou concentrar corretamente é importante na cozinha, na farmácia e na indústria.",
        recp("concentracao")),
    "159": mc(
        "Cinco dispositivos têm **32, 64, 128, 256 e 512 GB**, e o preço é **R$ 10 por GB**.\n\nA pergunta: qual é o termo geral da sequência de preços P₁, ..., P₅?",
        "**1. Capacidades:** 32 = 2⁵, 64 = 2⁶, ..., 512 = 2⁹. Para n = 1, 2, ..., 5, a capacidade é **2ⁿ⁺⁴** (n = 1 → 2⁵ = 32).\n\n**2. Preço:** 10 reais por GB → **Pₙ = 10 · 2ⁿ⁺⁴**.\n\nConferindo: P₁ = 10 · 32 = 320; P₅ = 10 · 512 = 5.120. Resposta **C**.",
        {"A": "2ⁿ⁺⁴ é a capacidade em GB, não o preço; faltou multiplicar por 10.",
         "B": "5 · 2ⁿ⁺⁶ dá 5 · 128 = 640 para n = 1, o dobro do preço correto.",
         "D": "10 · (2ⁿ + 4) dá 10 · 6 = 60 para n = 1; somar 4 não é o mesmo que multiplicar por 2⁴.",
         "E": "10 · (2ⁿ⁻¹ + 32) dá 330 para n = 1 e 340 para n = 2: cresce somando, mas os preços dobram a cada termo."},
        "Sequência que **dobra** a cada termo é uma PG de razão 2. Teste a fórmula com n = 1 e n = 2 antes de marcar.",
        [rec("pg", "correta"), rec("mem159", "analise", "Memorize Vestibular")],
        [cl(MAT, NUM, "sequências e progressões", "Termo geral de PG de razão 2 (capacidades em potências de 2)"),
         cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Expressão exponencial do preço")],
        "**Objetivo:** escrever o termo geral de uma sequência geométrica.\n\n**O que facilita:** as capacidades são potências de 2 conhecidas da informática.\n\n**O que dificulta:** ajustar o expoente ao índice n (n + 4) e não esquecer o fator 10; testar as alternativas com n = 1 resolve rapidamente.\n\n**Dados do INEP:** habilidade H2; difícil.",
        "Peça que os alunos listem capacidades de pen drives, cartões de memória e celulares e identifiquem as potências de 2. Discuta por que a informática usa potências de 2 (sistema binário).",
        "As capacidades de armazenamento seguem potências de 2 por causa do sistema binário usado nos computadores.",
        recp("pg")),
    "160": mc(
        "Um computador custa R$ 2.000 à vista ou com **entrada + 15 parcelas**. Com **R$ 500 de entrada**, as parcelas seriam de **R$ 150**. O vendedor explica: **cada R$ 1 a menos na parcela exige R$ 10 a mais de entrada**. O cliente quer parcelas de **R$ 120**.\n\nA pergunta: quanto ele deve acrescentar à entrada de R$ 500?",
        "**1. Redução da parcela:** 150 − 120 = **R$ 30**.\n\n**2. Acréscimo na entrada:** cada R$ 1 de redução custa R$ 10 → 30 × 10 = **R$ 300**.\n\nA entrada passa a ser R$ 800. Resposta **C**.",
        {"A": "R$ 100 não corresponde à regra de R$ 10 por real de redução.",
         "B": "R$ 200 corresponderia a uma redução de só R$ 20 na parcela.",
         "D": "R$ 600 é o dobro do acréscimo correto.",
         "E": "R$ 800 é o **valor total** da nova entrada (500 + 300), não o acréscimo pedido."},
        "Leia com atenção **o que se pede**: o acréscimo ou o valor final? Aqui é o acréscimo.",
        [rec("prestacao", "dica"), rec("mem160", "analise", "Memorize Vestibular")],
        [cl(MAT, NUM, "relações de dependência entre grandezas", "Relação linear entre redução da parcela e aumento da entrada"),
         cl(MAT, NUM, "porcentagem e juros", "Financiamento com entrada e parcelas")],
        "**Objetivo:** aplicar uma relação linear dada no enunciado.\n\n**O que facilita:** a conta é direta (30 × 10).\n\n**O que dificulta:** o enunciado tem muitos dados que não são necessários (preço à vista, número de parcelas, juros), e a alternativa E traz o valor final da entrada.\n\n**Dados do INEP:** habilidade H18; dificuldade mediana.",
        "Aproveite os dados para discutir o custo do financiamento: com entrada de R$ 800 e 15 parcelas de R$ 120, o total pago é R$ 2.600, ou seja, R$ 600 a mais que o preço à vista. Compare com a primeira proposta (500 + 15 × 150 = R$ 2.750).",
        "Comparar o valor total pago num parcelamento com o preço à vista é uma das principais orientações de educação financeira para evitar endividamento.",
        recp("prestacao")),
}

salvar(PROVA, F)
