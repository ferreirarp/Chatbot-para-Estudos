#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 156 a 165 (Matemática).

Todas as contas (resposta e valores dos distratores) foram conferidas em Python antes de gravar.
"""
from base import cl, mc, salvar
from r2016reg_D2_comum import MAT, PROVA, fontes, inep, nota, recs, recsp

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
FUNC = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"

F = {
    "156": mc(
        "Um evento começa às **16 h**. É preciso **1 policial para cada 2 000 pessoas**, e a densidade é de **4 pessoas/m²**. Às **10 h**, a área ocupada é um quadrado de **500 m** de lado. Até o início, o público cresce **120 000 pessoas por hora**, e depois a entrada é fechada.\n\nA pergunta: quantos policiais serão necessários no início do evento?",
        "1. Às 10 h: área = 500² = 250 000 m²; pessoas = 250 000 · 4 = **1 000 000**.\n2. De 10 h às 16 h são 6 horas: 6 · 120 000 = **720 000** pessoas a mais.\n3. Total: 1 720 000 pessoas.\n4. Policiais: 1 720 000 ÷ 2 000 = **860**.\n\nResposta **E**.",
        {"A": "360 = 720 000 ÷ 2 000: conta só quem chega depois das 10 h.",
         "B": "485 = (250 000 + 720 000) ÷ 2 000: usa a área (m²) como se fosse o número de pessoas, esquecendo a densidade 4.",
         "C": "560 = (1 000 000 + 120 000) ÷ 2 000: soma só uma hora de chegada.",
         "D": "740 = (1 000 000 + 480 000) ÷ 2 000: considera só 4 horas de chegada, e não 6."},
        "Calcule quantas pessoas já estão às 10 h (área × densidade) e some as que chegam em 6 horas.",
        recs(156),
        [cl(MAT, NUM, "relações de dependência entre grandezas", "Densidade de pessoas e taxa de chegada"),
         cl(MAT, GEO, "comprimentos, áreas e volumes", "Área do quadrado")],
        "**Objetivo:** encadear área, densidade, taxa e proporção.\n\n**O que facilita:** números redondos.\n\n**O que dificulta:** são muitas etapas; cada esquecimento gera uma alternativa (densidade, horas, público inicial)."
        + nota(156) + inep(156),
        "Meça a área do pátio e estime quantas pessoas cabem com 4 pessoas/m², como fazem organizadores de eventos.",
        "Estimativas de público em manifestações e shows usam justamente área ocupada × densidade.",
        recsp(156),
        fontes(156)),
    "157": mc(
        "Um gerente permanece no cargo se a **média do lucro mensal do semestre** for de **pelo menos 30 mil reais**. Lucros (em milhares de reais): janeiro 21, fevereiro 35, março 21, abril 30, maio 38.\n\nA pergunta: qual o lucro mínimo em junho?",
        "Média de 6 meses ≥ 30 → soma ≥ 6 · 30 = **180**.\nSoma de janeiro a maio: 21 + 35 + 21 + 30 + 38 = **145**.\nJunho: 180 − 145 = **35** mil reais.\n\nResposta **E**.",
        {"A": "Não achamos conta natural que leve a 26; com junho = 26, a média seria 171 ÷ 6 = 28,5, abaixo de 30.",
         "B": "29 é a média dos 5 primeiros meses (145 ÷ 5); com junho = 29, a média fica em 29,0.",
         "C": "30 é a meta da média; mas como os 5 meses estão abaixo dela, junho precisa compensar.",
         "D": "Com junho = 31, a soma é 176 e a média ≈ 29,3, ainda abaixo de 30."},
        "Média mínima de 30 em 6 meses significa soma mínima de 180.",
        recs(157),
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Valor que falta para atingir uma média"),
         cl(MAT, ALG, "equações e inequações", "Inequação com a média")],
        "**Objetivo:** usar a média para achar um valor desconhecido.\n\n**O que facilita:** números pequenos.\n\n**O que dificulta:** quem escolhe a própria meta (C) ou a média atual (B) não percebe que junho precisa compensar."
        + nota(157) + inep(157),
        "Pergunte à turma que nota precisa tirar na última prova para fechar o bimestre com média 6.",
        "Metas de desempenho por média são comuns em empresas e também no cálculo de médias escolares.",
        recsp(157),
        fontes(157)),
    "158": mc(
        "O gráfico mostra o nível de um reservatório (percentual da capacidade) caindo em linha reta: **30% no mês 1**, 26% no mês 2, 22% no mês 3, 18% no mês 4, 14% no mês 5 e **10% no mês 6**. A tendência continua.\n\nA pergunta: qual o tempo mínimo, depois do 6º mês, para o nível chegar a zero?",
        "1. Queda por mês: (30 − 10) ÷ 5 = **4 pontos percentuais por mês**.\n2. Faltam 10 pontos: 10 ÷ 4 = **2,5 meses** (2 meses e meio).\n\nConferência pela reta: nível = 34 − 4·mês; nível = 0 quando mês = 8,5, isto é, 2,5 meses depois do mês 6. Resposta **A**.",
        {"B": "3 meses e meio daria uma queda de só ≈ 2,9 pontos por mês, que não é a do gráfico.",
         "C": "1 mês e meio levaria o nível a 4%, não a zero.",
         "D": "4 é a queda mensal (4%), não o número de meses.",
         "E": "Em 1 mês o nível cai só para 6%."},
        "Calcule quanto o nível cai por mês e quanto falta cair a partir de 10%.",
        recs(158),
        [cl(MAT, ALG, FUNC, "Função afim decrescente: extrapolação"),
         cl(MAT, ALG, "gráficos e funções", "Taxa de variação constante")],
        "**Objetivo:** extrapolar uma tendência linear.\n\n**O que facilita:** queda constante e fácil de ler.\n\n**O que dificulta:** confundir a taxa (4%) com o tempo (D)."
        + nota(158) + inep(158),
        "Use dados reais do nível de um reservatório da região e peça que a turma projete quando ele chegaria a zero.",
        "A crise hídrica de 2014-2015 em São Paulo levou ao uso do \"volume morto\" do Sistema Cantareira.",
        recsp(158),
        fontes(158)),
    "159": mc(
        "Um posto aplicou vacinas contra febre amarela: 21, 22, 25, 31 e 21 em cinco meses. Começou com **228** vacinas. No início do 6º mês, deve comprar o suficiente para que o estoque fique igual a **12 vezes a média mensal** dos cinco meses.\n\nA pergunta: quantas vacinas devem ser compradas?",
        "1. Média: (21 + 22 + 25 + 31 + 21) ÷ 5 = 120 ÷ 5 = **24**.\n2. Estoque desejado: 12 · 24 = **288**.\n3. Estoque atual: 228 − 120 = **108**.\n4. Compra: 288 − 108 = **180**.\n\nResposta **B**.",
        {"A": "156 = 12 · 22 − 108: usa a **mediana** (22, com os dados ordenados: 21, 21, 22, 25, 31) no lugar da média.",
         "C": "192 = 12 · 25 − 108: toma como \"mediana\" o valor do meio da lista **sem ordenar** (25, do 3º mês) no lugar da média.",
         "D": "264 = 12 · 22: usa a mediana (22) no lugar da média e ainda esquece de descontar as 108 vacinas que restam.",
         "E": "288 é o estoque desejado; esquece as 108 vacinas que ainda restam."},
        "Calcule o estoque que sobrou (228 menos o que foi usado) e quanto falta para chegar a 12 × média.",
        recs(159),
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Média para planejamento de estoque"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Estoque inicial, consumo e reposição")],
        "**Objetivo:** usar a média para tomar uma decisão.\n\n**O que facilita:** média inteira.\n\n**O que dificulta:** lembrar de descontar o estoque restante (E é a armadilha)."
        + nota(159) + inep(159),
        "Simule com a turma a gestão do estoque de material escolar a partir do consumo médio mensal.",
        "O Brasil teve surtos de febre amarela entre 2016 e 2018, que levaram à ampliação da vacinação.",
        recsp(159),
        fontes(159)),
    "160": mc(
        "Uma liga metálica sai do forno a **3 000 °C** e perde **1% da temperatura a cada 30 min**. Use log 3 = 0,477 e log 11 = 1,041.\n\nA pergunta: em quantas horas, aproximadamente, a liga chega a **30 °C**?",
        "A cada 30 min a temperatura é multiplicada por 0,99. Depois de n intervalos: T = 3 000 · 0,99ⁿ.\n1. 30 = 3 000 · 0,99ⁿ → 0,99ⁿ = 0,01 = 10⁻².\n2. log 0,99 = log 99 − 2 = (log 9 + log 11) − 2 = (2 · 0,477 + 1,041) − 2 = 1,995 − 2 = **−0,005**.\n3. n · (−0,005) = −2 → n = **400 intervalos** de 30 min.\n4. Em horas: 400 ÷ 2 = **200 h**.\n\nResposta **D**.\n\nObservação: com logaritmos mais precisos o tempo seria ≈ 229 h; com as aproximações dadas pela prova, 200 h, e a alternativa mais próxima é D de qualquer modo.",
        {"A": "22 h vem de usar 0,9 (queda de 10%) em vez de 0,99: log 0,9 = 2 · 0,477 − 1 = −0,046; n = 2 ÷ 0,046 ≈ 43,5 intervalos ≈ 21,7 h.",
         "B": "50 h vem de pensar numa queda **fixa** de 30 °C a cada 30 min (1% de 3 000): (3 000 − 30) ÷ 30 = 99 intervalos ≈ 50 h. Mas o 1% é da temperatura atual, que diminui.",
         "C": "100 vem do mesmo raciocínio da queda fixa, sem converter os 99 intervalos em horas.",
         "E": "400 é o número de **intervalos de 30 min**; faltou dividir por 2."},
        "Perder 1% é multiplicar por 0,99 a cada intervalo. Monte 3 000 · 0,99ⁿ = 30 e use log 99 = log 9 + log 11.",
        recs(160),
        [cl(MAT, ALG, FUNC, "Função exponencial decrescente e logaritmos"),
         cl(MAT, ALG, "equações e inequações", "Equação exponencial resolvida com log")],
        "**Objetivo:** modelar decrescimento exponencial e resolver com logaritmos.\n\n**O que facilita:** os logaritmos necessários são dados.\n\n**O que dificulta:** é uma das questões mais difíceis da prova (\"dificílima\" para o INEP): é preciso perceber que log 0,99 = log 99 − 2 e converter intervalos em horas."
        + nota(160) + inep(160),
        "Compare em planilha uma queda de 1% ao período com uma queda fixa de 30 °C e mostre as duas curvas.",
        "Processos de resfriamento controlado são usados na siderurgia para dar resistência ao aço.",
        recsp(160),
        fontes(160)),
    "161": mc(
        "O reservatório de um petroleiro é um paralelepípedo de **60 m × 10 m** de base e **10 m** de altura, dividido em três compartimentos iguais (**A, B, C**, cada um com 20 m de comprimento) por duas placas de **7 m de altura**, que deixam os compartimentos ligados por cima. Com carga máxima, há um furo no **fundo de C**.\n\nA pergunta: que volume vaza?",
        "O petróleo vaza até o nível ficar abaixo de tudo o que se comunica com o furo:\n1. **Acima das placas** (de 7 m a 10 m), o óleo dos três compartimentos está ligado e escorre para C: 60 · 10 · 3 = **1 800 m³**.\n2. **Abaixo das placas**, só o óleo de C vaza: 20 · 10 · 7 = **1 400 m³**.\n3. Total: 1 800 + 1 400 = **3 200 m³ = 3,2 × 10³ m³**.\n\nO óleo de A e B abaixo de 7 m fica retido. Resposta **D**.",
        {"A": "1,4 × 10³ m³ é só a parte de C abaixo das placas; esquece a camada de cima, que escorre dos três compartimentos.",
         "B": "1,8 × 10³ m³ é só a camada acima das placas.",
         "C": "2,0 × 10³ m³ é o volume inteiro de C (20 · 10 · 10), sem considerar o óleo que vem de A e B por cima.",
         "E": "6,0 × 10³ m³ é a carga toda; as placas retêm o óleo de A e B abaixo de 7 m."},
        "Separe o tanque em duas camadas: acima de 7 m (tudo ligado) e abaixo de 7 m (compartimentos separados).",
        recs(161),
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Volume de paralelepípedo em compartimentos"),
         cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Leitura de figura espacial")],
        "**Objetivo:** calcular volumes em sólidos compostos.\n\n**O que facilita:** dimensões inteiras.\n\n**O que dificulta:** perceber que as placas não vão até o topo; quem ignora isso marca C."
        + nota(161) + inep(161),
        "Monte uma caixa transparente com divisórias baixas, encha de água e faça um furo num compartimento para conferir.",
        "Petroleiros modernos têm casco duplo e tanques segregados por exigência de convenções internacionais contra a poluição marinha.",
        recsp(161),
        fontes(161)),
    "162": mc(
        "Uma flor rara só pode ser plantada se, do mês do plantio para o mês seguinte: a **chuva varia no máximo 50 mm**; a **temperatura mínima** fica **acima de 15 °C** nos dois meses; e há um **leve aumento** (até 5 °C) na **temperatura máxima**. Um gráfico mostra, mês a mês (maio/2012 a maio/2013), a chuva (barras) e as temperaturas máxima e mínima (linhas).\n\nA pergunta: em que mês o floricultor plantou?",
        "Leitura aproximada do gráfico para os pares de meses das alternativas:\n- **Janeiro → fevereiro:** chuva ≈ 143 → 130 mm (varia ≈ 13 mm ✓); mínimas ≈ 20,5 e 21 °C (✓); máxima ≈ 27,3 → 28,7 °C (sobe ≈ 1,4 °C ✓). **Atende tudo.**\n- Fevereiro → março: a máxima **cai**.\n- Agosto → setembro: a chuva sobe ≈ 110 mm.\n- Novembro → dezembro: a máxima **cai**.\n- Dezembro → janeiro: a chuva cai ≈ 70 mm.\n\nResposta **A**.",
        {"B": "De fevereiro para março a temperatura máxima diminui; a condição pede aumento.",
         "C": "De agosto para setembro a chuva varia mais de 100 mm (e a mínima de agosto fica perto de 15 °C).",
         "D": "De novembro para dezembro a temperatura máxima diminui.",
         "E": "De dezembro para janeiro a chuva cai cerca de 70 mm, mais que os 50 mm permitidos."},
        "Para cada alternativa, olhe o mês e o seguinte e teste as três condições, uma de cada vez.",
        recs(162),
        [cl(MAT, EST, "representação e análise de dados", "Gráfico combinado de chuva e temperatura"),
         cl(MAT, ALG, "gráficos e funções", "Leitura de dois eixos verticais")],
        "**Objetivo:** analisar um gráfico com várias condições ao mesmo tempo.\n\n**O que facilita:** dá para testar só os cinco meses das alternativas.\n\n**O que dificulta:** o gráfico tem dois eixos (chuva à esquerda, temperatura à direita) e três séries."
        + nota(162) + inep(162),
        "Use o climograma da sua cidade (INMET) e invente condições de plantio para a turma testar.",
        "O zoneamento agrícola de risco climático do Ministério da Agricultura indica as melhores épocas de plantio por município.",
        recsp(162),
        fontes(162)),
    "163": mc(
        "Densidade = massa ÷ volume. Três corpos: a massa de A é **1,5 vez** a de B; a massa de B é **3/4** da de C. O volume de A é **igual** ao de B e **20% maior** que o de C.\n\nA pergunta: qual a ordem correta das densidades?",
        "Escolha valores convenientes: massa de C = 4 → massa de B = 3 → massa de A = 4,5. Volume de C = 1 → volumes de A e B = 1,2.\n- dA = 4,5 ÷ 1,2 = **3,75**\n- dB = 3 ÷ 1,2 = **2,5**\n- dC = 4 ÷ 1 = **4**\n\nOrdem: **dB < dA < dC**. Resposta **A**.\n\nConferência sem números: dA = 1,5 · dB (mesmo volume); dC = mC/VC = (mB/0,75)/(VB/1,2) = 1,6 · dB. Então dB < 1,5 dB < 1,6 dB.",
        {"B": "dA não é igual a dB: têm o mesmo volume, mas A tem 1,5 vez a massa.",
         "C": "C é o **mais** denso (1,6 · dB), não o menos.",
         "D": "dC (1,6 · dB) é maior que dA (1,5 · dB), não menor.",
         "E": "Inverte a posição de C: ele é o mais denso."},
        "Atribua números: massa de C = 4 e volume de C = 1 facilitam as contas.",
        recs(163),
        [cl(MAT, NUM, "razões e proporções", "Comparação de densidades por razões"),
         cl(MAT, NUM, "porcentagem e juros", "Volume 20% maior")],
        "**Objetivo:** comparar razões encadeadas.\n\n**O que facilita:** escolher valores numéricos simplifica tudo.\n\n**O que dificulta:** dA e dC ficam próximas (1,5 e 1,6 vez dB), o que pede atenção."
        + nota(163) + inep(163),
        "Meça massa e volume de objetos da sala (com balança de cozinha e água numa proveta) e ordene as densidades.",
        "A densidade é usada para identificar adulteração de combustíveis nos postos (o densímetro na bomba de etanol).",
        recsp(163),
        fontes(163)),
    "164": mc(
        "Um carro tem tanque de **50 L** e faz **15 km/L**. Vai viajar **600 km**. O marcador de combustível está **exatamente sobre uma das marcas**: entre 1/2 e 1/1 há marcas que dividem o trecho em quatro partes, e o ponteiro está na **marca do meio** (3/4 do tanque). Há postos a 150, 187, 450, 500 e 570 km.\n\nA pergunta: qual a distância máxima que pode percorrer até reabastecer, sem ficar sem combustível?",
        "1. Combustível: 3/4 · 50 = **37,5 L**.\n2. Autonomia: 37,5 · 15 = **562,5 km**.\n3. O posto mais distante que dá para alcançar é o de **500 km** (o de 570 km fica além de 562,5 km).\n\nResposta **B**.",
        {"A": "570 km passa da autonomia de 562,5 km: o carro pararia antes.",
         "C": "450 km é alcançável, mas não é a distância **máxima**; seria a resposta de quem lesse o marcador em 5/8 (31,25 L · 15 = 468,75 km).",
         "D": "187 km é o posto mais distante para quem lê o marcador em 1/2 (25 L · 15 = 375 km) ou em 1/4 (12,5 L · 15 = 187,5 km).",
         "E": "150 km é só o primeiro posto."},
        "Leia o marcador (3/4), calcule os litros e a autonomia; depois escolha o posto mais longe que ainda dá para alcançar.",
        recs(164),
        [cl(MAT, NUM, "razões e proporções", "Autonomia de combustível: litros × km/L"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Frações na leitura de um mostrador")],
        "**Objetivo:** avaliar a razoabilidade de um resultado numérico.\n\n**O que facilita:** contas simples depois de ler o marcador.\n\n**O que dificulta:** ler a fração no mostrador (há marcas entre 1/2 e 1/1) e não escolher 570 km, que passa da autonomia."
        + nota(164) + inep(164),
        "Planeje com a turma uma viagem real, com consumo do carro e postos no caminho, usando um mapa on-line.",
        "Carros elétricos trouxeram de volta a \"ansiedade de autonomia\", com o mesmo tipo de cálculo para pontos de recarga.",
        recsp(164),
        fontes(164)),
    "165": mc(
        "João fez reparos nos andares 1, 3, 5, 7... (de 2 em 2) e Pedro nos andares 1, 4, 7, 10... (de 3 em 3). Os dois terminaram **no último andar**. Em **exatamente 20 andares** os dois trabalharam.\n\nA pergunta: quantos andares tem o edifício?",
        "1. Andares comuns: os que estão nas duas sequências: 1, 7, 13, 19... (de 6 em 6, porque mmc(2, 3) = 6).\n2. É uma progressão aritmética com a₁ = 1 e r = 6. O 20º termo: a₂₀ = 1 + 19 · 6 = **115**.\n3. Como os dois terminaram no último andar, ele é comum aos dois, e é o 20º andar comum: **115**.\n\nConferência: 115 é ímpar (está na sequência de João) e 115 = 1 + 3 · 38 (está na de Pedro). Resposta **D**.",
        {"A": "40 = 20 · 2: não está na sequência de João (é par).",
         "B": "60 = 20 · 3: é par e não está na sequência de Pedro (60 − 1 = 59 não é múltiplo de 3).",
         "C": "100 é par; João não trabalhou nesse andar.",
         "E": "120 = 20 · 6: esquece que a sequência comum começa em 1 (o certo é 1 + 19 · 6)."},
        "Liste os primeiros andares comuns aos dois e descubra o padrão. Depois ache o 20º termo.",
        recs(165),
        [cl(MAT, NUM, "sequências e progressões", "Progressão aritmética: termos comuns a duas PAs"),
         cl(MAT, NUM, "divisibilidade", "Mínimo múltiplo comum como razão da PA comum")],
        "**Objetivo:** encontrar a interseção de duas progressões aritméticas.\n\n**O que facilita:** dá para listar alguns termos e ver o padrão.\n\n**O que dificulta:** usar a fórmula do termo geral corretamente (a₁ + (n − 1)·r); E sai de fazer 20 · 6."
        + nota(165) + inep(165),
        "Peça que dois alunos batam palmas em ritmos diferentes (a cada 2 e a cada 3 tempos) e descubram quando coincidem.",
        "Escalas de plantão e rodízios de veículos usam o mesmo raciocínio de coincidência de ciclos.",
        recsp(165),
        fontes(165)),
}

salvar(PROVA, F)
