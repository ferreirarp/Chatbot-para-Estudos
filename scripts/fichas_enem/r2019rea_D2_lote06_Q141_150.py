#!/usr/bin/env python3
"""ENEM 2019, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 141 a 150.

As fichas foram resolvidas por dois caminhos (regra 8), com contas refeitas em Python. Numa sessão
posterior, a resolução publicada de cada questão (Plataforma Assaad; Q149 no Estratégia Vestibulares)
apareceu em busca e foi acrescentada aos recursos; o gabarito delas coincide com o oficial.
"""
from base import cl, mc, novo, rec, recp, salvar
from r2019rea_D2_comum import inep

PROVA = "2019_reaplicacao_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

# páginas-índice do Projeto Agatha com as questões de Matemática do ENEM PPL 2019 (apareceram nas buscas)
novo("ag_mat_razao19ppl", "Razão, proporção e porcentagem: ENEM PPL 2019 (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/matematica/razao-proporcao-e-porcentagem-2019-ppl.php", "apostila")
novo("ag_mat_geo19ppl", "Geometria: questões do ENEM PPL 2019 (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/matematica/geometria-2019-ppl.php", "apostila")


# resoluções comentadas da Plataforma Assaad: cada URL apareceu num resultado de busca com título
# "Questão N ... ENEM 2019 PPL" e resumo batendo com o enunciado e o gabarito desta questão
ASS = {
    141: "https://plataformaassaad.com.br/questao-141-caderno-azul-enem-2019-ppl/",
    142: "https://plataformaassaad.com.br/questao-142-caderno-azul-enem-2019-ppl/",
    143: "https://plataformaassaad.com.br/questao-143-caderno-azul-enem-2019-ppl/",
    144: "https://plataformaassaad.com.br/questao-144-caderno-azul-enem-2019-ppl/",
    145: "https://plataformaassaad.com.br/questao-145-caderno-azul-enem-2019-ppl/",
    146: "https://plataformaassaad.com.br/questao-146-caderno-azul-enem-2019-ppl/",
    147: "https://plataformaassaad.com.br/questao-147-caderno-azul-enem-2019-ppl/",
    148: "https://plataformaassaad.com.br/questao-148-caderno-azul-enem-2019-ppl/",
    150: "https://plataformaassaad.com.br/questao-150-caderno-azul-enem-2019-ppl/",
}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2019 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")
# resolução da Q149 no Estratégia Vestibulares (título da página = início do enunciado: "um fiscal de certa empresa")
novo("est149", "Questão 149 do ENEM 2019 PPL: resolução (Estratégia Vestibulares)",
     "https://vestibulares.estrategia.com/public/questoes/fiscal-certa-empresa65270e7256/", "comentario")

# frase da análise quando há resolução publicada (substitui a antiga frase de "sem resolução")
RES = ("\n\n**Resolução publicada:** a resolução comentada desta questão (link nos recursos) apareceu numa busca, "
       "e o gabarito que ela indica coincide com o oficial; mesmo assim resolvi por dois caminhos diferentes, "
       "descritos acima, e refiz as contas em Python.")

F = {
    "141": mc(
        "A transposição do Rio São Francisco prevê retirar **26,4 m³/s** de água. Quer-se expressar essa vazão em **litro por minuto**.\n\nA pergunta: que expressão dá esse valor?",
        "Duas conversões:\n- **Volume:** 1 m³ = **1 000 L** → multiplica por 1 000.\n- **Tempo:** em 1 minuto há **60 s**; se saem 26,4 m³ a cada segundo, num minuto saem 60 vezes mais → multiplica por 60.\n\n26,4 m³/s = 26,4 × 1 000 × 60 L/min (= 1 584 000 L/min). Resposta **E**.\n\nConferência por outro caminho (análise de unidades): 26,4 m³/s × (1 000 L / 1 m³) × (60 s / 1 min): o m³ e o s se cancelam e sobra L/min.",
        {"A": "Dividir por 1 000 seria converter **litro em m³**, o caminho inverso.",
         "B": "1 m³ não vale 10 L; dividir por 10 não tem base em nenhuma conversão.",
         "C": "Multiplicar por 1 trata 1 m³ como 1 L: ignora a conversão de volume.",
         "D": "1 m³ = 1 000 L, e não 10 L (confusão com 1 dm = 10 cm)."},
        "Quantos litros cabem em 1 m³? E quantos segundos há em 1 minuto?",
        [rec("ass141", "correta", "Plataforma Assaad"), rec("ag_mat_razao19ppl", "dica", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão de vazão: m³/s para L/min"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Análise dimensional de taxas")],
        "**Objetivo:** converter unidades compostas (volume por tempo).\n\n**O que facilita:** as alternativas mostram as expressões, sem conta final.\n\n**O que dificulta:** lembrar que 1 m³ = 1 000 L e que passar de \"por segundo\" para \"por minuto\" **multiplica** por 60." + RES + "\n\n" + inep(141),
        "Encha uma garrafa de 2 L numa torneira cronometrando o tempo; calcule a vazão em L/min e converta para m³/s.",
        "A transposição do São Francisco leva água a estados do Nordeste setentrional; seu funcionamento e manutenção seguem em debate público.",
        [],
        ("https://plataformaassaad.com.br/questao-141-caderno-azul-enem-2019-ppl/",)),
    "142": mc(
        "O gráfico mostra a força F (N) aplicada a uma agulha de anestesia peridural em função do deslocamento x (mm): sobe de A (0 N) até **B (12 N)**, cai até C (6 N), sobe até D (≈ 9 N), cai um pouco até E (8 N), fica constante até **F** (8 N), sobe até **G (12 N)**, fica **constante em 12 N até H** e depois cai até I (≈ 4 N). A velocidade da agulha é constante e a força aplicada é proporcional à resistência.\n\nA pergunta: em que segmento a resistência é maior?",
        "Se a força é **proporcional à resistência**, a maior resistência está onde a força é **maior**.\n\nO maior valor de F no gráfico é **12 N**. Ele é atingido só **num ponto** em B, mas se mantém **em todo o segmento GH** (trecho horizontal em 12 N). Logo, a maior resistência ao longo de um segmento é em **GH**. Resposta **D**.\n\nConferência por eliminação: em AB e FG a força **cresce** até 12 N (só no final chega ao máximo); em EF fica em 8 N; em HI cai de 12 N para cerca de 3 N.",
        {"A": "Em AB a força sobe de 0 a 12 N: só atinge o máximo no ponto B; ao longo do segmento ela é, em média, bem menor.",
         "B": "Em FG a força sobe de 8 para 12 N: só no ponto G chega ao máximo.",
         "C": "Em EF a força é constante, mas vale só 8 N.",
         "E": "Em HI a força **cai** de 12 N para cerca de 3 N: é onde a resistência diminui (a agulha atinge o espaço epidural)."},
        "Força proporcional à resistência: procure o trecho em que o gráfico fica **mais alto durante todo o segmento**.",
        [rec("ass142", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Leitura de gráfico de força por deslocamento"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Ferramentas básicas: gráficos e vetores", "Interpretação física de trechos de um gráfico")],
        "**Objetivo:** interpretar um gráfico e relacionar proporcionalidade direta ao valor máximo.\n\n**O que facilita:** o trecho GH é horizontal no topo do gráfico.\n\n**O que dificulta:** distinguir um **ponto** de máximo (B, G) de um **segmento** inteiro no máximo (GH). A queda brusca em HI corresponde, na prática médica, à chegada ao espaço epidural (o anestesista sente a \"perda de resistência\")." + RES + "\n\n" + inep(142),
        "Peça que a turma descreva, trecho a trecho, o que acontece com a força e invente uma \"história\" para cada camada de tecido atravessada.",
        "A técnica de \"perda de resistência\" usada pelos anestesistas na peridural se baseia exatamente na queda brusca de força mostrada no fim do gráfico.",
        [],
        ("https://plataformaassaad.com.br/questao-142-caderno-azul-enem-2019-ppl/",)),
    "143": mc(
        "A quantidade Q (mg) de uma substância no sangue é uma **função quadrática** do tempo t (h). Dados: **t = 0 → Q = 1**; **t = 1 → Q = 4**; **t = 2 → Q = 6**.\n\nA pergunta: qual será Q uma hora depois do último dado (t = 3 h)?",
        "**Caminho 1 (sistema):** Q = a·t² + b·t + c.\n- t = 0: c = 1.\n- t = 1: a + b + 1 = 4 → a + b = 3.\n- t = 2: 4a + 2b + 1 = 6 → 4a + 2b = 5.\nSubtraindo 2·(a + b) = 6: 2a = −1 → **a = −0,5**, b = 3,5.\nQ(3) = −0,5·9 + 3,5·3 + 1 = −4,5 + 10,5 + 1 = **7 mg**.\n\n**Caminho 2 (diferenças):** numa quadrática, as diferenças sucessivas variam de forma constante. De 1 → 4 a diferença é 3; de 4 → 6 é 2 (caiu 1). A próxima diferença é 1: Q(3) = 6 + 1 = **7**.\n\nResposta **B**.",
        {"A": "4 mg é o valor já medido em t = 1 h; não é uma previsão para t = 3 h. Pela função, Q nunca volta a 4 mg antes de t ≈ 6 h.",
         "C": "8 mg = 6 + 2: supõe crescimento **linear** com o último aumento (2 mg/h), ignorando que a função é quadrática (conferido).",
         "D": "9 mg = 6 + 3: repete o **primeiro** aumento (3 mg/h) (conferido).",
         "E": "10 mg = 4 + 6: soma os dois últimos valores, sem relação com o modelo; também não reproduzi outro erro que dê 10."},
        "Monte Q = at² + bt + c com os três pontos, ou observe como as **diferenças** entre valores consecutivos mudam.",
        [rec("ass143", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Determinação de uma função quadrática por três pontos"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Sistema linear para os coeficientes a, b e c")],
        "**Objetivo:** obter uma função quadrática a partir de dados e extrapolar.\n\n**O que facilita:** c = 1 sai direto de t = 0.\n\n**O que dificulta:** resistir à extrapolação linear (C e D). Resolvi pelo sistema e pelas diferenças finitas; os dois dão 7." + RES + "\n\n" + inep(143),
        "Dê três pontos de uma parábola e peça que grupos encontrem a função; depois comparem com uma calculadora gráfica (GeoGebra).",
        "Estudos de farmacocinética modelam a concentração de remédios no sangue ao longo do tempo para definir doses seguras.",
        [],
        ("https://plataformaassaad.com.br/questao-143-caderno-azul-enem-2019-ppl/",)),
    "144": mc(
        "A altura de uma planta é **h = 5·log₂(t + 1)** (h em cm, t em dias), do brotamento até a altura máxima de **40 cm**. Ela é vendida ao atingir **30 cm**.\n\nA pergunta: a partir do momento da venda, em quantos dias ela atinge a altura máxima?",
        "**1. Tempo para 30 cm:** 5·log₂(t + 1) = 30 → log₂(t + 1) = 6 → t + 1 = 2⁶ = 64 → **t = 63 dias**.\n\n**2. Tempo para 40 cm:** log₂(t + 1) = 8 → t + 1 = 256 → **t = 255 dias**.\n\n**3. Diferença:** 255 − 63 = **192 dias**. Resposta **D**.\n\nConferência: h(63) = 5·log₂ 64 = 30 e h(255) = 5·log₂ 256 = 40.",
        {"A": "63 dias é o tempo do **brotamento até a venda** (30 cm), não da venda até 40 cm (conferido).",
         "B": "96 dias sai de ler log₂(t + 1) como log₂ t + 1: 5·(log₂ t + 1) = 30 dá t = 2⁵ = 32 dias; = 40 dá t = 2⁷ = 128 dias; 128 − 32 = 96 (conferido). Pela fórmula certa, em 63 + 96 = 159 dias a planta teria só 5·log₂ 160 ≈ 36,6 cm.",
         "C": "128 dias sai do mesmo erro de leitura (log₂ t + 1 no lugar de log₂(t + 1)): 5·(log₂ t + 1) = 40 dá t = 2⁷ = 128, que ainda é o tempo **total** desde o brotamento, sem descontar a venda (conferido). Pela fórmula certa, em 63 + 128 = 191 dias a planta teria 5·log₂ 192 ≈ 37,9 cm.",
         "E": "255 dias é o tempo total **desde o brotamento** até 40 cm; faltou descontar os 63 dias até a venda (conferido)."},
        "Ache os dois instantes (h = 30 e h = 40) transformando o logaritmo em potência de 2; depois subtraia.",
        [rec("ass144", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Equação logarítmica de base 2 (modelo de crescimento)"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Potências de 2 e intervalo de tempo")],
        "**Objetivo:** resolver equações logarítmicas e interpretar o intervalo pedido.\n\n**O que facilita:** os valores dão potências exatas de 2.\n\n**O que dificulta:** responder o intervalo **a partir da venda** (D), e não o tempo total (E) ou o tempo até a venda (A). Resolvi pela definição de logaritmo e conferi substituindo os tempos na fórmula." + RES + "\n\n" + inep(144),
        "Construa com a turma uma tabela de h para t = 0, 1, 3, 7, 15, 31, 63... e observe que a altura sobe 5 cm a cada vez que t + 1 dobra.",
        "Modelos logarítmicos aparecem no crescimento de plantas e em escalas como a de magnitude de terremotos e a de pH.",
        [],
        ("https://plataformaassaad.com.br/questao-144-caderno-azul-enem-2019-ppl/",)),
    "145": mc(
        "Um asteroide passou a cerca de **6,7 × 10⁶ km** da Terra.\n\nA pergunta: qual o valor posicional do algarismo **7** nessa distância?",
        "Escrevendo por extenso: 6,7 × 10⁶ = 6 700 000 km.\n\nNas ordens: 6 está na **unidade de milhão**, 7 está na **centena de milhar**, e os demais são zeros. Logo, o 7 vale **7 centenas de milhar de quilômetros** (700 000 km). Resposta **D**.\n\nOutro caminho: 0,7 × 10⁶ = 7 × 10⁵ = 7 × 100 000, ou seja, 7 centenas de milhar.",
        {"A": "\"7 décimos\" lê o 7 como na notação 6,7 sem considerar a potência 10⁶ que multiplica o número.",
         "B": "7 centenas = 700 km; mil vezes menor que o valor real do 7.",
         "C": "7 dezenas de milhar = 70 000 km; dez vezes menor que o valor real.",
         "E": "Unidade de milhão é a ordem do **6**, não do 7."},
        "Escreva 6,7 × 10⁶ por extenso e veja em que casa o 7 fica.",
        [rec("ass145", "correta", "Plataforma Assaad"), rec("ag_mat_razao19ppl", "dica", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Notação científica e valor posicional"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Notação Científica", "Distâncias astronômicas em notação científica")],
        "**Objetivo:** relacionar notação científica ao sistema de numeração decimal.\n\n**O que facilita:** basta escrever o número por extenso.\n\n**O que dificulta:** quem olha só o \"6,7\" pensa em décimos (A). Resolvi escrevendo por extenso e pela decomposição 0,7 × 10⁶ = 7 × 10⁵." + RES + "\n\n" + inep(145),
        "Peça que os alunos escrevam por extenso distâncias astronômicas (Terra–Lua, Terra–Sol) e identifiquem o valor posicional de cada algarismo.",
        "Agências espaciais monitoram asteroides próximos da Terra; a missão DART, da NASA, testou em 2022 o desvio de um asteroide por impacto.",
        [],
        ("https://plataformaassaad.com.br/questao-145-caderno-azul-enem-2019-ppl/",)),
    "146": mc(
        "Uma pessoa saudável não deve passar de **6 g de sal** por dia (ou 2,4 g de sódio; o sal tem 40% de sódio e 60% de cloro). Uma pessoa consumiu **450 g de sal em 30 dias**.\n\nA pergunta: em quanto seu consumo médio diário **excede** o máximo recomendado?",
        "**1. Média diária:** 450 ÷ 30 = **15 g** de sal por dia.\n\n**2. Excesso:** 15 − 6 = **9 g** acima do limite.\n\n**3. Em porcentagem do limite:** 9 ÷ 6 = 1,5 = **150%**. Resposta **A**.\n\nConferência pelo sódio: 15 g de sal têm 6 g de sódio; (6 − 2,4) ÷ 2,4 = 1,5 = 150%. Mesmo resultado.",
        {"B": "250% = 15 ÷ 6: é quanto o consumo **representa** do limite, e não quanto ele **excede** (conferido).",
         "C": "275% = (9 − 2,4) ÷ 2,4: compara a massa de **cloro** (60% de 15 g = 9 g) com o limite de **sódio** (conferido).",
         "D": "525% = (15 − 2,4) ÷ 2,4: compara a massa de **sal** com o limite de **sódio** (conferido).",
         "E": "625% = 15 ÷ 2,4: compara sal com sódio e ainda não desconta o limite (conferido)."},
        "Calcule a média diária e compare com 6 g. \"Excede em\" pede só a **parte que passou** do limite.",
        [rec("ass146", "correta", "Plataforma Assaad"), rec("ag_mat_razao19ppl", "dica", "Projeto Agatha"), rec("hipertensao", "analise")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Excesso percentual em relação a um limite"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Consumo médio diário")],
        "**Objetivo:** calcular média e excesso percentual.\n\n**O que facilita:** números redondos (15 g/dia).\n\n**O que dificulta:** diferenciar \"representa 250%\" de \"excede em 150%\" e não misturar sal com sódio. Resolvi pelo sal e pelo sódio (ambos dão 150%) e conferi a origem de todos os distratores em Python." + RES + "\n\n" + inep(146),
        "Peça que a turma leia a quantidade de sódio em rótulos de salgadinhos e macarrão instantâneo e some o consumo de um dia típico.",
        "A rotulagem frontal da Anvisa (a \"lupa\") alerta para alto teor de sódio; o consumo de sal no Brasil está bem acima do recomendado pela OMS.",
        recp("hipertensao", "anvisa_rotulagem"),
        ("https://plataformaassaad.com.br/questao-146-caderno-azul-enem-2019-ppl/",)),
    "147": mc(
        "Um transmissor sem fio tem **quatro chaves**, cada uma na posição **0 ou 1**. Cada combinação de posições corresponde a uma frequência diferente.\n\nA pergunta: quantas frequências diferentes ele pode transmitir?",
        "**Princípio multiplicativo:** cada chave tem 2 opções, independentes das outras: 2 × 2 × 2 × 2 = **2⁴ = 16** combinações. Resposta **D**.\n\nConferência por listagem: são os números binários de 0000 a 1111, ou seja, de 0 a 15 em decimal: 16 números.",
        {"A": "6 = C(4,2): conta só as combinações com exatamente duas chaves em 1 (conferido).",
         "B": "8 = 2 × 4: multiplica as 2 posições pelo número de chaves, em vez de usar a potência (conferido). (2³ = 8 também seria o caso de só três chaves.)",
         "C": "12 = 4 × 3: usa arranjo de 4 elementos 2 a 2, que não se aplica (conferido).",
         "E": "24 = 4!: conta as **ordens** das quatro chaves, mas a ordem das chaves é fixa; o que varia é a posição de cada uma (conferido)."},
        "Cada chave tem 2 posições. Para 4 chaves independentes, multiplique as possibilidades.",
        [rec("ass147", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Princípio multiplicativo: 2⁴ combinações binárias")],
        "**Objetivo:** aplicar o princípio fundamental da contagem.\n\n**O que facilita:** a situação é pequena e pode ser listada.\n\n**O que dificulta:** quem mistura com combinações ou permutações cai em A, C ou E. Resolvi pelo princípio multiplicativo e pela listagem binária." + RES + "\n\n" + inep(147),
        "Peça que a turma liste todas as combinações de 3 interruptores e depois generalize para 4 e 8 (um byte).",
        "Chaves DIP (como as da questão) ainda são usadas para configurar portões eletrônicos e controles; com 8 chaves há 256 códigos.",
        [],
        ("https://plataformaassaad.com.br/questao-147-caderno-azul-enem-2019-ppl/",)),
    "148": mc(
        "Receitas anuais (bilhões de reais): **ano I: 2,2**; **ano II: 4,2**; **ano III: 7,4**. Regra para o ano IV: a variação de III para IV = variação de II para III **+** a média aritmética entre essa variação e a variação de I para II.\n\nA pergunta: qual a receita mínima esperada no ano IV?",
        "**1. Variações:** I → II: 4,2 − 2,2 = **2,0**; II → III: 7,4 − 4,2 = **3,2**.\n\n**2. Média das variações:** (3,2 + 2,0) ÷ 2 = **2,6**.\n\n**3. Variação III → IV:** 3,2 + 2,6 = **5,8**.\n\n**4. Receita IV:** 7,4 + 5,8 = **13,2** bilhões. Resposta **C**.\n\nConferência: refazendo como fórmula, R_IV = R_III + (R_III − R_II) + [(R_III − R_II) + (R_II − R_I)]/2 = 7,4 + 3,2 + 2,6 = 13,2.",
        {"A": "10,0 = 7,4 + 2,6: soma só a **média** das variações, esquecendo de somar também a variação de II para III (conferido).",
         "B": "12,0 = 7,4 + 2,0 + 2,6: usa a variação de **I para II** no lugar da de II para III (conferido).",
         "D": "16,8 não reproduzi por um erro comum de leitura da regra; daria uma variação de 9,4 bilhões, quase três vezes a maior variação observada.",
         "E": "20,6 = 7,4 + 13,2: soma ao ano III o **próprio resultado** (a receita do ano IV) em vez da variação (conferido)."},
        "Calcule as duas variações, depois a média delas, e siga a regra passo a passo.",
        [rec("ass148", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média aritmética de variações"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Projeção de receita por regra dada")],
        "**Objetivo:** interpretar uma regra verbal e calcular variações e médias.\n\n**O que facilita:** as contas são simples.\n\n**O que dificulta:** traduzir o texto da regra sem pular etapas. Resolvi passo a passo e pela fórmula fechada; conferi A, B e E em Python." + RES + "\n\n" + inep(148),
        "Dê à turma uma regra de projeção escrita em palavras e peça que a traduzam em fórmula antes de calcular.",
        "Empresas e governos fazem projeções de receita com base em séries anteriores; o resultado depende muito do modelo escolhido.",
        [],
        ("https://plataformaassaad.com.br/questao-148-caderno-azul-enem-2019-ppl/",)),
    "149": mc(
        "Tempos (min) de sete percursos de um motorista: **48, 54, 50, 46, 44, 52, 49**. Classificação pelo desvio padrão σ: extremamente baixa (0 < σ ≤ 2); **baixa (2 < σ ≤ 4)**; moderada (4 < σ ≤ 6); alta (6 < σ ≤ 8); extremamente alta (σ > 8).\n\nA pergunta: qual é a variabilidade do tempo?",
        "**1. Média:** (48 + 54 + 50 + 46 + 44 + 52 + 49) ÷ 7 = 343 ÷ 7 = **49 min**.\n\n**2. Desvios ao quadrado:** (−1)² + 5² + 1² + (−3)² + (−5)² + 3² + 0² = 1 + 25 + 1 + 9 + 25 + 9 + 0 = **70**.\n\n**3. Variância:** 70 ÷ 7 = **10**. **Desvio padrão:** σ = √10 ≈ **3,16 min**.\n\n2 < 3,16 ≤ 4: variabilidade **baixa**. Resposta **B**.\n\nConferência: mesmo usando o desvio padrão amostral (dividindo por 6), σ = √(70/6) ≈ 3,42, também na faixa baixa.",
        {"A": "Extremamente baixa exigiria σ ≤ 2; os tempos variam de 44 a 54 min, dispersão grande demais para isso.",
         "C": "Moderada exigiria σ entre 4 e 6; o cálculo dá cerca de 3,2.",
         "D": "Alta exigiria σ entre 6 e 8; não corresponde ao cálculo.",
         "E": "Extremamente alta (σ > 8) sai de usar a **variância** (10) como se fosse o desvio padrão, esquecendo a raiz quadrada (conferido)."},
        "Calcule a média, os desvios ao quadrado, a variância e **tire a raiz**.",
        [rec("est149", "correta", "Estratégia Vestibulares")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "desvios e variância", "Desvio padrão de sete medidas de tempo"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média aritmética")],
        "**Objetivo:** calcular o desvio padrão e classificá-lo numa tabela.\n\n**O que facilita:** a média é inteira (49).\n\n**O que dificulta:** lembrar de extrair a raiz da variância (E é a armadilha). Calculei o desvio populacional e o amostral em Python; os dois ficam na faixa \"baixa\"." + RES + "\n\n" + inep(149),
        "Cronometre com a turma o tempo de uma tarefa repetida (por exemplo, encher um copo) sete vezes e calcule o desvio padrão.",
        "Empresas de transporte usam indicadores de regularidade (como o desvio do tempo de viagem) para avaliar motoristas e linhas.",
        [],
        ("https://vestibulares.estrategia.com/public/questoes/fiscal-certa-empresa65270e7256/",)),
    "150": mc(
        "Recursos para educação conforme a **idade média M da população analfabeta**: I (M ≤ 22); II (22 < M ≤ 27); **III (27 < M ≤ 32)**; IV (32 < M ≤ 37); V (M > 37). Numa cidade, **60%** dos analfabetos são **mulheres** (idade média **30 anos**) e 40% são homens (idade média **35 anos**).\n\nA pergunta: que recurso a cidade receberá?",
        "A média da população toda é a **média ponderada** pelas proporções:\n\nM = 0,6 × 30 + 0,4 × 35 = 18 + 14 = **32 anos**.\n\nComo 27 < 32 ≤ 32, a cidade fica na faixa **III**. Resposta **C**.\n\nConferência com números: imagine 100 analfabetos, 60 mulheres e 40 homens. Soma das idades = 60·30 + 40·35 = 1 800 + 1 400 = 3 200; média = 3 200 ÷ 100 = 32.",
        {"A": "Recurso I (M ≤ 22) não tem relação com médias de 30 e 35 anos.",
         "B": "Recurso II (até 27 anos) exigiria média menor que a das mulheres (30), impossível.",
         "D": "IV sai de usar a **média simples** (30 + 35) ÷ 2 = 32,5, ignorando que há mais mulheres; ou de inverter os pesos (0,4·30 + 0,6·35 = 33) (conferido).",
         "E": "Recurso V (M > 37) exigiria média maior que a dos homens (35), impossível."},
        "Há mais mulheres que homens: a média geral fica mais perto de 30 ou de 35? Use a média **ponderada**.",
        [rec("ass150", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média ponderada de dois grupos"),
         cl(MAT, "Conhecimentos numéricos", "desigualdades", "Classificação em intervalos com extremo fechado (M = 32)")],
        "**Objetivo:** calcular média ponderada e enquadrá-la num intervalo.\n\n**O que facilita:** os pesos são simples (60% e 40%).\n\n**O que dificulta:** o resultado cai exatamente no limite (32), e a faixa III inclui 32 (≤); quem faz a média simples chega a 32,5 e marca IV. Resolvi pela média ponderada e com uma população hipotética de 100 pessoas." + RES + "\n\n" + inep(150),
        "Calcule com a turma a média de idade da sala por média simples dos grupos e por média ponderada, e mostre a diferença quando os grupos têm tamanhos diferentes.",
        "O IBGE mostra que o analfabetismo no Brasil se concentra nas pessoas mais velhas e no Nordeste, o que orienta políticas como a educação de jovens e adultos (EJA).",
        [],
        ("https://plataformaassaad.com.br/questao-150-caderno-azul-enem-2019-ppl/",)),
}

salvar(PROVA, F)
