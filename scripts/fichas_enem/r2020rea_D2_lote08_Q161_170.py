#!/usr/bin/env python3
"""ENEM 2020, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 161 a 170."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2020_reaplicacao_D2_CD7"
MAT = "Matemática"

# Na 1ª sessão a cota de buscas acabou antes deste lote; cada questão foi resolvida por dois
# caminhos (regra 8). Os links abaixo foram achados depois, na revisão.
# Resoluções publicadas que apareceram nos resultados do WebSearch (revisão de links)
ASS = {
    161: "https://plataformaassaad.com.br/?p=22383",
    162: "https://plataformaassaad.com.br/?p=22361",
    163: "https://plataformaassaad.com.br/?p=22360",
    164: "https://plataformaassaad.com.br/?p=22359",
    165: "https://plataformaassaad.com.br/?p=22358",
    166: "https://plataformaassaad.com.br/?p=22390",
    167: "https://plataformaassaad.com.br/?p=22391",
    168: "https://plataformaassaad.com.br/?p=22399",
    169: "https://plataformaassaad.com.br/?p=22398",
    170: "https://plataformaassaad.com.br/?p=22397",
}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2020 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")
AG = {
    161: "https://projetoagathaedu.com.br/resolucao-fisica-1/notacao-cientifica/10-enem-ppl-2020-usando-um-computador-construido-com-pecas-avulsas-o-japones-shigeru-kondo-calculou-o.php",
    169: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/programas-de-saude-1/10-enem-2020-ppl-um-laboratorio-realizou-um-teste-para-calcular-a-velocidade-de-reproducao-de-um-tipo-de-bacteria.php",
}
for n, u in AG.items():
    novo(f"ag{n}", f"ENEM PPL 2020, questão {n} (caderno azul): resolução (Projeto Agatha)", u, "comentario")


def fontes(n, *extra):
    return tuple(d[n] for d in (ASS, AG) if n in d) + extra

SEM = ("\n\n**Resolução publicada:** a resolução comentada da Plataforma Assaad está nos recursos; "
       "a resposta desta ficha foi conferida aqui por dois caminhos (descritos acima) e bate com o gabarito oficial.")


F = {
    "161": mc(
        "O japonês Shigeru Kondo calculou π com **5 trilhões de dígitos**, superando o recorde de 2 trilhões.\n\nA pergunta: quantos **zeros** seguem o algarismo 5 ao escrever esse número?",
        "Na escala usada no Brasil: mil = 10³, milhão = 10⁶, bilhão = 10⁹, **trilhão = 10¹²**.\n\n5 trilhões = 5 × 10¹² = 5 000 000 000 000 → **12 zeros**. Resposta **D**.",
        {"A": "3 zeros: 5 mil.",
         "B": "6 zeros: 5 milhões.",
         "C": "9 zeros: 5 bilhões.",
         "E": "15 zeros: 5 quatrilhões (10¹⁵), uma ordem acima."},
        "Cada \"degrau\" (mil, milhão, bilhão, trilhão) acrescenta **3 zeros**.",
        [rec("ass161", "correta", "Plataforma Assaad"), rec("ag161", "analise", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Leitura de números grandes: trilhão = 10¹²")],
        "**Objetivo:** relacionar o nome do número à potência de 10.\n\n**O que facilita:** contar de 3 em 3 zeros.\n\n**O que dificulta:** confundir os nomes das classes. Conferi por dois caminhos: escrevendo o número por extenso e pela notação 5 × 10¹².\n\n**Dados do INEP:** H1 (reconhecer, no contexto social, diferentes significados e representações dos números e operações); fácil (nota 626)." + SEM,
        "Peça que a turma escreva o PIB do Brasil ou a população mundial por extenso e em notação científica.",
        "Recordes de dígitos de π continuam sendo batidos com supercomputadores e servem para testar hardware e algoritmos.",
        recp("ass161", "ag161"),
        fontes(161)),
    "162": mc(
        "Vendas mensais de automóveis numa concessionária (jan. a dez.): 25, 20, 30, 35, 40, 50, 45, 35, 60, 55, 70, 65.\n\nA pergunta: qual é a **mediana**?",
        "**1. Ordene:** 20, 25, 30, 35, 35, **40, 45**, 50, 55, 60, 65, 70.\n\n**2. São 12 valores (par):** a mediana é a média dos dois centrais (6º e 7º): (40 + 45) ÷ 2 = **42,5**. Resposta **B**.",
        {"A": "40 é só o 6º valor ordenado; com quantidade par, faltou fazer a média com o 7º (conferido).",
         "C": "45 é o 7º valor ordenado (e também o ponto médio entre o menor e o maior, (20 + 70) ÷ 2) (conferido).",
         "D": "47,5 = (50 + 45) ÷ 2: média do 6º e 7º valores **sem ordenar** a tabela (junho e julho) (conferido).",
         "E": "50 é o 6º valor da tabela **sem ordenar** (junho) (conferido)."},
        "**Ordene** antes. Com 12 valores, a mediana é a média do 6º e do 7º.",
        [rec("ass162", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Mediana de conjunto com número par de dados")],
        "**Objetivo:** calcular a mediana com número par de dados.\n\n**O que facilita:** dados inteiros e poucos.\n\n**O que dificulta:** lembrar de ordenar (D e E) e de tirar a média dos dois centrais (A, C). Conferi por dois caminhos: ordenando e contando de fora para dentro (eliminando o menor e o maior até sobrarem 40 e 45).\n\n**Dados do INEP:** H27 (calcular medidas de tendência central ou de dispersão de um conjunto de dados); mediana (nota 750)." + SEM,
        "Peça que a turma meça a altura de todos e calcule a mediana com o grupo em pé, em fila ordenada.",
        "Mediana é usada em indicadores de renda e de preços de imóveis porque é menos afetada por valores extremos que a média.",
        recp("ass162"),
        fontes(162)),
    "163": mc(
        "Um reservatório recebe água de uma **torneira** e perde por um **ralo**. Gráficos de vazão (L/min) × tempo (min):\n- Torneira: 10 → 5 (0 a 5 min); 5 → 10 (5 a 10); 10 → 5 (10 a 15); 5 constante (15 a 20); 5 → 0 (20 a 25).\n- Ralo: 0 → 5 (0 a 5); 5 constante (5 a 15); 5 → 10 (15 a 20); 10 constante (20 a 25).\n\nA pergunta: nos primeiros 25 min, quando o volume **diminui**?",
        "O volume diminui quando **sai mais do que entra**: vazão do ralo > vazão da torneira.\n\n- 0–5: torneira (10 → 5) ≥ ralo (0 → 5) → sobe.\n- 5–10: torneira (5 → 10) ≥ ralo (5) → sobe.\n- 10–15: torneira (10 → 5) ≥ ralo (5) → sobe.\n- **15–20:** torneira 5 < ralo (5 → 10) → **desce**.\n- **20–25:** torneira (5 → 0) < ralo 10 → **desce**.\n\nResposta **B**: entre 15 e 25 minutos.",
        {"A": "Pega só 15–20; entre 20 e 25 o ralo (10) também supera a torneira (5 → 0).",
         "C": "Em 0–5 a torneira (10 → 5) supera o ralo (0 → 5): o volume sobe.",
         "D": "Em 5–15 a torneira está sempre acima ou igual ao ralo (5): o volume sobe.",
         "E": "Marca os intervalos em que a vazão da **torneira** diminui; diminuir a entrada não significa que o volume diminui, se ainda entra mais do que sai."},
        "Compare as duas vazões em cada intervalo: o volume cai só quando **ralo > torneira**.",
        [rec("ass163", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Comparação de duas funções por gráficos (entrada × saída)"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de gráficos de vazão")],
        "**Objetivo:** comparar dois gráficos e interpretar a variação do volume.\n\n**O que facilita:** os intervalos são de 5 em 5 min.\n\n**O que dificulta:** não confundir \"vazão da torneira diminuindo\" com \"volume diminuindo\" (E). Conferi por dois caminhos: comparando os gráficos ponto a ponto e calculando a vazão líquida (torneira − ralo) nos extremos de cada intervalo (negativa só a partir de 15 min).\n\n**Dados do INEP:** H20 (interpretar gráfico cartesiano que represente relações entre grandezas); mediana (nota 796)." + SEM,
        "Faça a turma desenhar o gráfico da vazão líquida (torneira − ralo) e marcar onde ele fica negativo.",
        "Reservatórios de abastecimento funcionam com esse balanço: entrada de chuva e rios contra saída para consumo e evaporação.",
        recp("ass163"),
        fontes(163)),
    "164": mc(
        "Dois atletas partem de P₁ (pista externa, raio R₁) e P₂ (pista interna, raio R₂) e correm a **mesma distância L** até a chegada. Cada percurso tem um arco de semicírculo de centro C e um trecho reto final de comprimento **l**. Comprimento de arco = raio × ângulo (rad).\n\nA pergunta: qual a razão **ângulo P₂ĈP₁ ÷ (L − l)**? (A R₂ − R₁; B 1/R₁ − 1/R₂; C 1/R₂ − 1/R₁; D 1/(R₂ − R₁); E 1/R₁ + 1/R₂)",
        "**1. Arcos:** cada atleta corre na curva L − l. Ângulos percorridos: α₁ = (L − l)/R₁ e α₂ = (L − l)/R₂.\n\n**2. Ângulo entre as largadas:** os dois terminam a curva na mesma direção; como R₂ < R₁, o atleta de dentro precisa de ângulo **maior** (α₂ > α₁), por isso P₂ fica mais \"à frente\". P₂ĈP₁ = α₂ − α₁ = (L − l)·(1/R₂ − 1/R₁).\n\n**3. Razão:** **1/R₂ − 1/R₁**. Resposta **C**.",
        {"A": "R₂ − R₁ trata o ângulo como diferença de raios: não usa a relação arco = raio × ângulo.",
         "B": "1/R₁ − 1/R₂ tem o sinal trocado: como R₂ < R₁, daria um valor **negativo** para um ângulo.",
         "D": "1/(R₂ − R₁) inverte a diferença em vez de fazer a diferença dos inversos.",
         "E": "Somar os ângulos não faz sentido: P₂ĈP₁ é a **diferença** entre os ângulos percorridos."},
        "Escreva o ângulo de cada atleta como **arco ÷ raio** e subtraia.",
        [rec("ass164", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "circunferências", "Comprimento de arco = raio × ângulo em radianos"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Manipulação algébrica com frações de raios")],
        "**Objetivo:** usar a relação entre arco, raio e ângulo para comparar largadas escalonadas.\n\n**O que facilita:** o enunciado dá a fórmula do arco.\n\n**O que dificulta:** interpretar a figura e o sinal (B dá negativo). Conferi por dois caminhos: algebricamente e com números (R₁ = 40, R₂ = 30, L − l = 60: ângulos 1,5 e 2 rad; diferença 0,5 = 60 × (1/30 − 1/40)). Uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H15 (identificar a relação de dependência entre grandezas); difícil (nota 901)." + SEM,
        "Mostre fotos de largadas de 400 m no atletismo, em que os corredores das raias externas largam mais à frente.",
        "No atletismo, a largada escalonada compensa a diferença de raio das raias nas curvas, como na questão.",
        recp("ass164"),
        fontes(164)),
    "165": mc(
        "Numa empresa, **1/4 dos homens** e **2/3 das mulheres** têm ensino médio completo. Entre os que têm ensino médio, **metade são homens**.\n\nA pergunta: que fração do total de funcionários são homens? (A 1/8; B 3/11; C 11/24; D 2/3; E 8/11)",
        "Sejam H homens e M mulheres.\n\n**1. Metade dos formados são homens:** formados homens = formadas mulheres → H/4 = 2M/3 → **H = 8M/3**.\n\n**2. Fração de homens:** H ÷ (H + M) = (8M/3) ÷ (8M/3 + 3M/3) = **8/11**. Resposta **E**.\n\n*Conferência:* com M = 3 e H = 8: formados = 2 homens e 2 mulheres (metade cada); homens = 8 de 11.",
        {"A": "1/8 = 1/4 × 1/2: multiplica as frações do enunciado sem montar a equação.",
         "B": "3/11 é a fração de **mulheres** (conta conferida).",
         "C": "11/24 é a média de 1/4 e 2/3; não representa nenhuma parte do grupo.",
         "D": "2/3 é a fração de mulheres com ensino médio, dado do enunciado."},
        "\"Metade dos formados são homens\" significa: **homens formados = mulheres formadas**.",
        [rec("ass165", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Frações de subgrupos e razão homens/total"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Equação com duas incógnitas proporcionais")],
        "**Objetivo:** traduzir frações de subgrupos em equação.\n\n**O que facilita:** a resposta pode ser testada com números.\n\n**O que dificulta:** montar H/4 = 2M/3. Conferi por dois caminhos: algebricamente e com o exemplo H = 8, M = 3.\n\n**Dados do INEP:** H3 (resolver situação-problema envolvendo conhecimentos numéricos); difícil (nota 810)." + SEM,
        "Use um diagrama de barras: uma barra para homens dividida em 4 partes e outra para mulheres em 3; ajuste os tamanhos até as partes \"formadas\" ficarem iguais.",
        "Pesquisas do IBGE mostram que, no Brasil, as mulheres têm em média mais anos de estudo que os homens, como sugere o contexto da questão.",
        recp("ass165"),
        fontes(165)),
    "166": mc(
        "Despesas por fim de semana de um curso, no ano passado (R$):\n- Cidade A: alimentação 1 400; hospedagem 1 800\n- Cidade B: alimentação 800; hospedagem 2 000\n- Cidade C: alimentação 1 500; hospedagem 3 500\n\nPara este ano: **+15%** na hospedagem de A; **+20%** na alimentação de B; **+5%** na alimentação de C.\n\nA pergunta: qual o aumento percentual do orçamento total?",
        "**1. Total do ano passado:** 3 200 + 2 800 + 5 000 = **R$ 11 000**.\n\n**2. Aumentos em reais:** 0,15 × 1 800 = 270; 0,20 × 800 = 160; 0,05 × 1 500 = 75. Soma: **R$ 505**.\n\n**3. Percentual:** 505 ÷ 11 000 ≈ **4,6%**. Resposta **A**.",
        {"B": "13,3% = (15 + 20 + 5) ÷ 3: faz a média simples dos percentuais, como se cada um valesse sobre o total (conta conferida).",
         "C": "Não reproduzi a origem de 21,8%. Mesmo que **todas** as despesas subissem 20% (o maior aumento citado), o total subiria só 20%; 21,8% é impossível.",
         "D": "Não reproduzi a origem de 23,9%; pelo mesmo motivo de C, é maior que o máximo possível (20%).",
         "E": "Não reproduzi a origem de 38,6%; também ultrapassa o máximo possível. Somar os percentuais (15 + 20 + 5 = 40%) dá algo próximo, mas percentuais de bases diferentes não se somam."},
        "Transforme cada aumento em **reais**, some e divida pelo **total** do ano anterior.",
        [rec("ass166", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Aumento percentual sobre um total com parcelas de bases diferentes")],
        "**Objetivo:** calcular variação percentual de um total a partir de aumentos em partes.\n\n**O que facilita:** contas simples.\n\n**O que dificulta:** percentuais de bases diferentes não se somam nem se tira média (B). Conferi por dois caminhos: somando os aumentos em reais (505) e recalculando o total novo (11 505 ÷ 11 000 = 1,0459). C, D e E são maiores que 20%, o teto possível.\n\n**Dados do INEP:** H25 (resolver problema com dados apresentados em tabelas ou gráficos); mediana (nota 738)." + SEM,
        "Use a conta de luz e de água de casa: se só uma subir 10%, quanto sobe o total?",
        "Índices de inflação como o IPCA fazem exatamente isso: ponderam o aumento de cada item pelo peso dele no orçamento.",
        recp("ass166"),
        fontes(166)),
    "167": mc(
        "Quer-se uma mesa para **6 pessoas**, com **pelo menos 60 cm de borda por pessoa** (perímetro ≥ 360 cm) e **menor área possível**. Opções:\n- I: hexágono regular de lado 60 cm\n- II: retângulo 130 × 60 cm\n- III: retângulo 120 × 60 cm\n- IV: quadrado de lado 60 cm\n- V: triângulo equilátero de lado 120 cm\n\nA pergunta: qual mesa atende?",
        "**1. Perímetros:** I 360; II 380; III 360; IV **240** (não serve); V 360.\n\n**2. Áreas (cm²) das que servem:**\n- I: 6 × (√3/4) × 60² ≈ 9 353\n- II: 130 × 60 = 7 800\n- III: 120 × 60 = 7 200\n- V: (√3/4) × 120² ≈ **6 235**\n\nMenor área com perímetro suficiente: **mesa V**. Resposta **E**.",
        {"A": "O hexágono tem perímetro 360 cm, mas a **maior** área (≈ 9 353 cm²).",
         "B": "Perímetro 380 cm (atende), mas área 7 800 cm².",
         "C": "Perímetro 360 cm e área 7 200 cm², maior que a do triângulo (≈ 6 235 cm²).",
         "D": "Tem a menor área (3 600 cm²), mas perímetro de só 240 cm: cabem 4 pessoas, não 6."},
        "Primeiro elimine quem tem **perímetro < 360 cm**; depois compare as **áreas**.",
        [rec("ass167", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Perímetro mínimo e menor área entre polígonos"),
         cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Área do triângulo equilátero e do hexágono regular")],
        "**Objetivo:** aplicar duas condições (perímetro mínimo e menor área) a figuras diferentes.\n\n**O que facilita:** os perímetros são fáceis.\n\n**O que dificulta:** calcular a área do triângulo e do hexágono e não escolher o quadrado (D), de menor área mas perímetro insuficiente. Conferi as áreas em Python e, por outro caminho, comparando I e V: o hexágono de lado 60 equivale a 6 triângulos de lado 60, e o triângulo de lado 120 a 4 deles.\n\n**Dados do INEP:** H9 (utilizar conhecimentos geométricos de espaço e forma na seleção de argumentos propostos como solução de problemas do cotidiano); difícil (nota 832)." + SEM,
        "Recorte em papel um triângulo de lado 12 cm e um hexágono de lado 6 cm e mostre, sobrepondo triângulos pequenos, que o hexágono tem 6 e o triângulo 4.",
        "Entre figuras de mesmo perímetro, o círculo tem a maior área e figuras \"pontudas\" têm menos; aqui o objetivo era o oposto.",
        recp("ass167"),
        fontes(167)),
    "168": mc(
        "Futebol: dois tempos de 45 min, intervalo de **15 min**. Na Europa, o 2º tempo começa com o cronômetro em **45 min**. Gol 1: **17 min 45 s** (1º tempo). Empate: **54 min 32 s** (2º tempo). O 1º tempo teve **2 min de acréscimo**.\n\nA pergunta: quanto tempo passou entre os dois gols?",
        "**1. Do 1º gol ao fim do 1º tempo:** o 1º tempo durou 45 + 2 = 47 min → 47:00 − 17:45 = **29 min 15 s**.\n\n**2. Intervalo:** **15 min**.\n\n**3. Do início do 2º tempo ao 2º gol:** 54:32 − 45:00 = **9 min 32 s**.\n\n**4. Total:** 29:15 + 15:00 + 9:32 = **53 min 47 s**. Resposta **B**.",
        {"A": "54 min 47 s tem 1 minuto a mais: sai de errar o \"empresta 1\" da base 60 em 47:00 − 17:45, achando 30 min 15 s em vez de 29 min 15 s (conta conferida: 30:15 + 15:00 + 9:32 = 54:47).",
         "C": "51 min 47 s = 36:47 + 15: soma o intervalo mas esquece os 2 min de acréscimo (conta conferida).",
         "D": "38 min 47 s = 36:47 + 2: soma o acréscimo mas esquece o intervalo (conferido).",
         "E": "36 min 47 s = 54:32 − 17:45: subtrai os tempos do cronômetro direto, sem acréscimo nem intervalo (conferido)."},
        "Some três pedaços: o que falta do 1º tempo (com acréscimo), o intervalo e o que passou do 2º tempo.",
        [rec("ass168", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Operações com minutos e segundos"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Soma e subtração de tempos em base 60")],
        "**Objetivo:** calcular intervalos de tempo com acréscimos e pausas.\n\n**O que facilita:** o contexto do futebol.\n\n**O que dificulta:** lembrar do acréscimo e do intervalo, e operar em base 60. Conferi por dois caminhos: somando os três pedaços e pela diferença do cronômetro (36:47) mais 15 min de intervalo e 2 min de acréscimo.\n\n**Dados do INEP:** H12 (resolver situação-problema que envolva medidas de grandezas); difícil (nota 835)." + SEM,
        "Use a súmula de um jogo real (com acréscimos) e peça que a turma calcule o tempo real entre dois gols.",
        "A Fifa tem orientado árbitros a dar acréscimos maiores para compensar o tempo parado, o que torna esse tipo de conta mais relevante.",
        recp("ass168"),
        fontes(168)),
    "169": mc(
        "Uma população de bactérias **dobra a cada 0,25 h**. Depois de **2 horas** havia **189 440** bactérias.\n\nA pergunta: qual era a quantidade inicial?",
        "**1. Número de duplicações:** 2 h ÷ 0,25 h = **8**.\n\n**2. Fator total:** 2⁸ = **256**.\n\n**3. Inicial:** 189 440 ÷ 256 = **740**. Resposta **B**.\n\n*Conferência:* 740 → 1 480 → 2 960 → 5 920 → 11 840 → 23 680 → 47 360 → 94 720 → 189 440 (8 dobras).",
        {"A": "370 = 189 440 ÷ 2⁹: uma duplicação a mais (conta conferida).",
         "C": "1 480 = 189 440 ÷ 2⁷: uma duplicação a menos (conferido).",
         "D": "11 840 = 189 440 ÷ 2⁴: 4 duplicações, como se dobrasse a cada 0,5 h (conferido).",
         "E": "23 680 = 189 440 ÷ 2³: 3 duplicações (conferido)."},
        "Quantas vezes 0,25 h cabe em 2 h? Esse é o número de vezes que a população **dobrou**.",
        [rec("ass169", "correta", "Plataforma Assaad"), rec("ag169", "analise", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Crescimento exponencial: população dobra a cada 15 min"),
         cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Progressão geométrica de razão 2")],
        "**Objetivo:** aplicar crescimento exponencial de base 2.\n\n**O que facilita:** a divisão dá exata.\n\n**O que dificulta:** contar o número de duplicações (8). Conferi por dois caminhos: dividindo por 256 e dobrando 740 oito vezes; todos os distratores correspondem a 9, 7, 4 e 3 duplicações.\n\n**Dados do INEP:** H21 (resolver situação-problema cuja modelagem envolva conhecimentos algébricos); mediana (nota 763)." + SEM,
        "Monte uma tabela tempo × população com a turma, dobrando a cada linha, e compare com o gráfico de uma reta.",
        "O crescimento exponencial de bactérias explica por que alimentos fora da geladeira estragam rápido e por que antibióticos precisam ser tomados no horário.",
        recp("ass169", "ag169"),
        fontes(169)),
    "170": mc(
        "Viagem de **100 km** em **1 h 30 min**: primeiros **30 km a 90 km/h**, depois **40 km a 80 km/h**.\n\nA pergunta: qual a velocidade média no **último trecho**?",
        "**1. Tempos dos dois primeiros trechos:** 30 ÷ 90 = 1/3 h (20 min); 40 ÷ 80 = 1/2 h (30 min). Juntos: 50 min.\n\n**2. Último trecho:** distância 100 − 30 − 40 = **30 km**; tempo 90 − 50 = **40 min = 2/3 h**.\n\n**3. Velocidade:** 30 ÷ (2/3) = **45 km/h**. Resposta **A**.",
        {"B": "≈ 67 km/h = 100 ÷ 1,5: é a velocidade média da viagem **inteira** (conta conferida).",
         "C": "≈ 77 km/h = 100 ÷ 1,3: média da viagem inteira, como em B, e ainda lendo 1 h 30 min como 1,3 h (o certo é 1,5 h) (conta conferida: 76,9). Com 77 km/h os 30 km finais levariam ≈ 23 min, e a viagem teria só ≈ 73 min.",
         "D": "85 km/h = (90 + 80) ÷ 2: média simples das duas velocidades, que não é o que se pede (conferido).",
         "E": "Não reproduzi a origem de 113 km/h; os 30 km finais levariam ≈ 16 min e a viagem duraria ≈ 66 min, não 90."},
        "Calcule o **tempo** gasto nos dois primeiros trechos e veja quanto **tempo e distância** sobram.",
        [rec("ass170", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Velocidade média: distância ÷ tempo em trechos"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão de minutos em horas")],
        "**Objetivo:** usar v = d/t em trechos de uma viagem.\n\n**O que facilita:** os tempos dos trechos dão frações simples.\n\n**O que dificulta:** não fazer média das velocidades (D). Conferi por dois caminhos: em horas (2/3 h) e em minutos (30 km em 40 min = 0,75 km/min = 45 km/h).\n\n**Dados do INEP:** H13 (avaliar o resultado de uma medição na construção de um argumento consistente); mediana (nota 700)." + SEM,
        "Use o histórico de uma viagem num aplicativo de mapas e calcule a velocidade média de cada trecho.",
        "Radares de velocidade média, que medem o tempo entre dois pontos de uma rodovia, usam exatamente esse cálculo.",
        recp("ass170"),
        fontes(170)),
}

salvar(PROVA, F)
