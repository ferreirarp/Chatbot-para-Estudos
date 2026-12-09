#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 176 a 180 (Matemática).

Todas as contas (resposta e valores dos distratores) foram conferidas em Python antes de gravar.
"""
from base import cl, mc, salvar
from r2016reg_D2_comum import MAT, PROVA, fontes, inep, nota, recs, recsp

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
ALG = "Conhecimentos algébricos"
FUNC = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"

F = {
    "176": mc(
        "Dois gráficos mostram as vazões Q (L/min) em função do tempo t (min):\n- **Torneira** (entrada): 20 L/min de 0 a 10; cai para 5 de 10 a 15; fica em 5 de 15 a 20; cai a 0 de 20 a 25.\n- **Ralo** (saída): sobe de 0 a 5 L/min de 0 a 5; fica em 5 de 5 a 15; sobe para 20 de 15 a 20; fica em 20 de 20 a 25.\n\nA pergunta: em que intervalo o reservatório tem **vazão constante de enchimento**?",
        "A vazão líquida é **entrada − saída**. Ela só é constante quando as duas vazões são constantes ao mesmo tempo:\n- 0 a 5: o ralo varia → não.\n- **5 a 10: torneira 20 e ralo 5 → 20 − 5 = 15 L/min, constante e positiva (enche).** ✓\n- 10 a 15: a torneira varia → não.\n- 15 a 20: o ralo varia → não.\n- 20 a 25: a torneira varia, e a saída é maior que a entrada (esvazia).\n\nResposta **B**.",
        {"A": "De 0 a 10 a torneira é constante, mas o ralo varia de 0 a 5 min.",
         "C": "De 5 a 15 o ralo é constante, mas a torneira varia de 10 a 15 min.",
         "D": "De 15 a 25 a saída (até 20 L/min) supera a entrada: o reservatório esvazia, e as vazões variam.",
         "E": "O intervalo inteiro inclui trechos em que as vazões variam e trechos em que o reservatório esvazia."},
        "Procure o intervalo em que **os dois** gráficos são horizontais ao mesmo tempo, com a torneira acima do ralo.",
        recs(176),
        [cl(MAT, ALG, "gráficos e funções", "Comparação de dois gráficos: vazão líquida"),
         cl(MAT, NUM, "relações de dependência entre grandezas", "Vazão de entrada e de saída")],
        "**Objetivo:** combinar informações de dois gráficos.\n\n**O que facilita:** os gráficos são de segmentos retos.\n\n**O que dificulta:** olhar só um dos gráficos leva a A (só torneira) ou C (só ralo)."
        + nota(176) + inep(176),
        "Encha uma garrafa furada com uma torneira e varie a abertura para ver quando o nível sobe em ritmo constante.",
        "Reservatórios de abastecimento são operados comparando entrada (chuva, rios) e saída (consumo) a cada dia.",
        recsp(176),
        fontes(176)),
    "177": mc(
        "O **LIRAa** é o percentual de imóveis com focos do *Aedes aegypti* entre os imóveis avaliados num bairro. Dados: I = 14 em 400; II = 6 em 500; III = 13 em 520; IV = 9 em 360; V = 15 em 500. As ações começam pelo bairro de **maior LIRAa**.\n\nA pergunta: por qual bairro começam?",
        "Calcule o percentual de cada bairro:\n- **I:** 14/400 = **3,5%**\n- II: 6/500 = 1,2%\n- III: 13/520 = 2,5%\n- IV: 9/360 = 2,5%\n- V: 15/500 = 3,0%\n\nO maior é o do bairro **I**. Resposta **A**.",
        {"B": "1,2% é o menor índice.",
         "C": "2,5%; tem muitos imóveis avaliados, mas o índice é menor que o de I.",
         "D": "2,5%, igual ao de III.",
         "E": "Tem o maior número **absoluto** de focos (15), mas o índice (3,0%) é menor que o de I."},
        "Compare percentuais, não números de focos: divida focos por imóveis em cada bairro.",
        recs(177),
        [cl(MAT, NUM, "porcentagem e juros", "Índice percentual: LIRAa"),
         cl(MAT, NUM, "razões e proporções", "Comparação de razões com bases diferentes")],
        "**Objetivo:** comparar razões com totais diferentes.\n\n**O que facilita:** divisões simples.\n\n**O que dificulta:** E tem mais focos em número, o que atrai quem não calcula o percentual."
        + nota(177) + inep(177),
        "Peça que a turma faça um levantamento de possíveis criadouros na escola e calcule um \"LIRAa da escola\".",
        "O LIRAa é feito pelos municípios várias vezes ao ano e orienta as campanhas contra a dengue.",
        recsp(177),
        fontes(177)),
    "178": mc(
        "No globo terrestre, A e B estão no **mesmo paralelo** (abaixo da linha do Equador) e B e C no **mesmo meridiano** (C acima do Equador). O caminho vai de A a B pelo paralelo e de B a C pelo meridiano. O plano **α** é paralelo ao Equador (horizontal, abaixo do globo).\n\nA pergunta: qual é a **projeção ortogonal** do caminho no plano α?\n\nAs alternativas são desenhos: A) dois arcos; B) dois segmentos em ângulo reto; C) um segmento com B e C coincidentes; D) um arco com B e C coincidentes; E) um arco de A a B e um pequeno segmento de B a C.",
        "**Projeção ortogonal** num plano horizontal é a \"sombra\" do caminho vista de cima.\n- **AB** está num paralelo, que é uma circunferência num plano paralelo a α: sua projeção é um **arco de circunferência** com a mesma forma.\n- **BC** está num meridiano, que fica num plano vertical que passa pelo eixo da Terra: visto de cima, ele vira um **segmento** na direção do centro. Como B e C estão em latitudes diferentes e **não simétricas** em relação ao Equador (C está mais longe do Equador), as distâncias deles ao eixo são diferentes, e o segmento tem comprimento não nulo.\n\nO desenho é um arco (AB) seguido de um pequeno segmento (BC), o da alternativa E. Resposta **E**.",
        {"A": "O trecho BC não pode virar arco: o meridiano está num plano vertical, que se projeta como segmento.",
         "B": "AB não vira segmento: o paralelo é uma circunferência paralela a α e se projeta como arco.",
         "C": "Erra AB (que é arco) e supõe que B e C se projetam no mesmo ponto.",
         "D": "B e C só coincidiriam na projeção se estivessem à mesma distância do eixo (simétricos em relação ao Equador), o que não ocorre na figura."},
        "Imagine uma lanterna bem no alto, apontando para baixo. Que sombra faz um paralelo? E um meridiano?",
        recs(178),
        [cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Projeção ortogonal de caminhos na esfera"),
         cl(MAT, GEO, "circunferências", "Paralelos e meridianos como circunferências")],
        "**Objetivo:** visualizar projeções ortogonais de curvas na esfera.\n\n**O que facilita:** dá para eliminar B e C sabendo que o paralelo se projeta como arco.\n\n**O que dificulta:** decidir entre D e E, que exige comparar as distâncias de B e C ao eixo."
        + nota(178) + inep(178),
        "Use um globo e uma lanterna acima dele para observar a sombra de um paralelo e de um meridiano.",
        "Mapas polares (projeção azimutal) mostram paralelos como círculos e meridianos como retas que saem do polo, como na projeção da questão.",
        recsp(178),
        fontes(178)),
    "179": mc(
        "Cinco filtros foram testados; mediu-se a massa de contaminantes **não capturados** em certo número de dias: F1 = 18 mg em 6 dias; F2 = 15 mg em 3 dias; F3 = 18 mg em 4 dias; F4 = 6 mg em 3 dias; F5 = 3 mg em 2 dias. Descarta-se o filtro com a **maior razão** (mg por dia), o de pior desempenho.\n\nA pergunta: qual filtro é descartado?",
        "Razões (mg/dia):\n- F1: 18/6 = 3\n- **F2: 15/3 = 5**\n- F3: 18/4 = 4,5\n- F4: 6/3 = 2\n- F5: 3/2 = 1,5\n\nA maior é a de **F2**. Resposta **B**.",
        {"A": "F1 empata com F3 na maior massa (18 mg), mas em 6 dias: só 3 mg/dia.",
         "C": "F3 tem 4,5 mg/dia, a segunda maior razão.",
         "D": "F4 tem 2 mg/dia.",
         "E": "F5 tem a **menor** razão (1,5 mg/dia): é o melhor filtro."},
        "Compare razões (massa ÷ dias), não as massas sozinhas.",
        recs(179),
        [cl(MAT, NUM, "razões e proporções", "Taxa por dia: comparação de desempenho"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Divisão e comparação de decimais")],
        "**Objetivo:** comparar taxas.\n\n**O que facilita:** divisões simples.\n\n**O que dificulta:** A e C atraem quem olha só a massa (18 mg)."
        + nota(179) + inep(179),
        "Peça que a turma compare o consumo de água de duas casas com números de moradores diferentes (litros por pessoa).",
        "O uso do \"volume morto\" do Sistema Cantareira, em 2014 e 2015, levantou dúvidas sobre a qualidade da água distribuída.",
        recsp(179),
        fontes(179)),
    "180": mc(
        "A magnitude de um terremoto na escala Richter é **M = (2/3) · log(E/E₀)**, com E a energia liberada e E₀ constante. O terremoto do Japão (2011) teve **M = 9,0** e energia E₁; o de Sichuan, na China (2013), **M = 7,0** e energia E₂.\n\nA pergunta: qual a relação entre E₁ e E₂?\n\nAlternativas: A) E₁ = E₂ + 2; B) E₁ = 10² · E₂; C) E₁ = 10³ · E₂; D) E₁ = 10^(9/7) · E₂; E) E₁ = (9/7) · E₂.",
        "1. Subtraia as duas equações: 9 − 7 = (2/3)·[log(E₁/E₀) − log(E₂/E₀)] = (2/3)·log(E₁/E₂).\n2. 2 = (2/3)·log(E₁/E₂) → log(E₁/E₂) = **3**.\n3. E₁/E₂ = 10³ → **E₁ = 10³ · E₂**.\n\nOu seja, o terremoto do Japão liberou cerca de mil vezes mais energia. Resposta **C**.",
        {"A": "Trata a diferença de magnitudes (2) como diferença de energias; a escala é logarítmica, não linear.",
         "B": "Esquece o fator 2/3: faz log(E₁/E₂) = 2 em vez de 3.",
         "D": "Divide as magnitudes (9/7) e usa como expoente; logaritmos transformam **diferenças** em razões, não razões em expoentes.",
         "E": "Supõe que a energia é proporcional à magnitude (razão 9/7), ignorando o logaritmo."},
        "Escreva a fórmula para os dois terremotos e subtraia. Use log(a) − log(b) = log(a/b).",
        recs(180),
        [cl(MAT, ALG, FUNC, "Função logarítmica: escala Richter"),
         cl(MAT, ALG, "equações e inequações", "Equação logarítmica com propriedade do quociente")],
        "**Objetivo:** usar propriedades dos logaritmos num modelo real.\n\n**O que facilita:** a diferença de magnitudes é inteira (2).\n\n**O que dificulta:** lembrar do fator 2/3 (quem esquece marca B) e não tratar a escala como linear (A e E)."
        + nota(180) + inep(180),
        "Compare com a turma escalas logarítmicas do dia a dia: decibéis, pH e magnitude de terremotos.",
        "O terremoto de 2011 no Japão causou o acidente nuclear de Fukushima, cujas consequências ainda são monitoradas.",
        recsp(180),
        fontes(180)),
}

salvar(PROVA, F)
