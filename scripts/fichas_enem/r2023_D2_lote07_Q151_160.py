#!/usr/bin/env python3
"""ENEM 2023, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 151 a 160."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_regular_D2_CD7"
MAT = "Matemática"
NUM, GEO, EST, ALG = ("Conhecimentos numéricos", "Conhecimentos geométricos",
                      "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos")
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2023/segundo-dia/{s}/"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2023-dia-2/"

SLUG = {
    151: "em-quantos-desses-instantes-criptomoeda-estava-mais-valorizada-que-criptomoeda-b",
    152: "o-funcionario-que-operara-nova-maquina-devera-adotar-medida-preventiva",
    153: "para-alcancar-seu-objetivo-o-cliente-devera-escolher-o-caixa",
    154: "nesse-quadro-parte-da-lua-escondida-atras-da-torre-mais-alta-castelo-pode-ser-representada-por",
    155: "qual-e-medida-da-area-em-metro-quadrado-ocupada-pela-calcada",
    156: "por-quantos-minutos-durante-essa-caminhada-o-celular-dessa-pessoa-ficou-sem-receber-sinal-de-inter",
    157: "qual-e-o-percentual-de-estudantes-dessa-amostra-com-massa-corporal-abaixo-da-media-e-altura-acima-da",
    158: "quantidade-minima-de-ajudantes-que-esse-pescador-precisa-contratar-para-conseguir-o-lucro-diario-p",
    159: "quantos-dias-apos-iniciado-esse-metodo-o-agricultor-devera-aplicar-o-produto-x",
    160: "nessas-condicoes-o-tipo-de-senha-que-apresenta-menor-probabilidade-de-ser-descoberta-ao-acaso-na",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} comentada (Descomplica)", DESC.format(s=s), "comentario")
    novo(f"ass{n}", f"Questão {n} do ENEM 2023: resolução comentada (Plataforma Assaad)", ASS.format(n=n), "comentario")
# leitura de apoio
novo("graf_disp", "Gráfico de dispersão", "https://pt.wikipedia.org/wiki/Gr%C3%A1fico_de_dispers%C3%A3o", "wikipedia")
novo("intens_acustica", "Intensidade (acústica)", "https://pt.wikipedia.org/wiki/Intensidade_(ac%C3%BAstica)", "wikipedia")
novo("logaritmo", "Logaritmo", "https://pt.wikipedia.org/wiki/Logar%C3%ADtmos", "wikipedia")
novo("perda_auditiva", "Perda auditiva ocupacional", "https://pt.wikipedia.org/wiki/Perda_auditiva_ocupacional", "wikipedia")
novo("circunferencia", "Circunferência (setor e segmento circular)", "https://pt.wikipedia.org/wiki/Circunfer%C3%AAncia", "wikipedia")
novo("quadrado", "Quadrado", "https://pt.wikipedia.org/wiki/Quadrado_(geometria)", "wikipedia")
novo("area", "Área", "https://pt.wikipedia.org/wiki/%C3%81rea", "wikipedia")
novo("media", "Média", "https://pt.wikipedia.org/wiki/M%C3%A9dia", "wikipedia")
novo("custo_fixo", "Custo fixo", "https://pt.wikipedia.org/wiki/Custo_fixo", "wikipedia")
novo("ponto_equilibrio", "Ponto de equilíbrio (lucro, receita e custos)", "https://pt.wikipedia.org/wiki/Ponto_de_equil%C3%ADbrio", "wikipedia")
novo("din_pop", "Dinâmica populacional (crescimento exponencial)", "https://pt.wikipedia.org/wiki/Din%C3%A2mica_populacional", "wikipedia")
novo("exponenciacao", "Exponenciação", "https://pt.wikipedia.org/wiki/Exponencial", "wikipedia")
novo("pfc", "Princípio fundamental da contagem", "https://pt.wikipedia.org/wiki/Princ%C3%ADpio_fundamental_da_contagem", "wikipedia")
novo("combinatoria", "Combinatória (arranjos)", "https://pt.wikipedia.org/wiki/Combinat%C3%B3ria", "wikipedia")


def fontes(n, *extra):
    return (ASS.format(n=n), DESC.format(s=SLUG[n])) + extra


F = {
    "151": mc(
        "Um gráfico mostra a evolução de duas criptomoedas ao mesmo tempo: o eixo **horizontal** é o valor de **A** e o **vertical** é o valor de **B** (em milhares de reais). Cada ponto da curva é um instante, de 9h a 17h.\n\nA pergunta: em quantos dos nove instantes A valia **mais** que B?",
        "Em cada ponto, compare a coordenada horizontal (A) com a vertical (B):\n- 9h: A = 3, B = 0,5 → **A > B**\n- 10h: A = 2, B = 2 → empate\n- 11h: A = 4, B = 4 → empate\n- 12h: A = 5,5, B = 3 → **A > B**\n- 13h: A = 6, B = 1,5 → **A > B**\n- 14h: A = 3,5, B = 2 → **A > B**\n- 15h: A = 2,5, B = 4 → B maior\n- 16h: A = 1, B = 5 → B maior\n- 17h: A = 0,5, B = 3,5 → B maior\n\nSão **4** instantes. Resposta **B**.\n\n(Atalho: trace a reta B = A; os pontos **abaixo** dela são os instantes em que A > B.)",
        {"A": "3 é o número de instantes em que **B** valia mais que A (15h, 16h e 17h): inverte a comparação.",
         "C": "6 sai de contar também os dois empates (10h e 11h) como se A estivesse \"mais valorizada\".",
         "D": "Não identificamos uma leitura que leve a 7; pela contagem ponto a ponto há 4 instantes com A > B, 2 empates e 3 com B > A.",
         "E": "9 é o total de instantes observados, não os que satisfazem a condição."},
        "Em gráfico de uma variável contra outra, trace a **reta y = x**: abaixo dela, x > y; acima, y > x; em cima, empate.",
        [rec("graf_disp", "correta"), rec("ass151", "analise", "Plataforma Assaad"), rec("desc151", "dica", "Descomplica")],
        [cl(MAT, EST, "representação e análise de dados", "Gráfico de uma variável contra outra: comparar coordenadas com a reta y = x"),
         cl(MAT, "Conhecimentos algébricos/geométricos", "plano cartesiano", "Leitura de coordenadas de pontos")],
        "**Objetivo:** ler pares ordenados num gráfico em que o tempo não está nos eixos.\n\n**O que facilita:** os pontos estão em coordenadas fáceis de ler.\n\n**O que dificulta:** o gráfico não é \"valor × tempo\"; muitos alunos estranham. Os empates (10h e 11h) também atrapalham (C).\n\n**Dados do INEP:** H20 (interpretar gráfico cartesiano que represente relações entre grandezas); fácil.",
        "Peça que os alunos montem uma tabela com hora, valor de A e valor de B lendo o gráfico, e depois desenhem o gráfico \"normal\" (valor × hora) das duas moedas. Comparar as duas representações ajuda a entender cada uma.",
        "Criptomoedas são conhecidas pela volatilidade; gráficos de uma moeda contra outra são usados para comparar desempenhos relativos.",
        recp("graf_disp"),
        fontes(151)),
    "152": mc(
        "Numa indústria, o nível sonoro N (em dB) é N = 10·log(I/I₀), com I₀ = 10⁻¹² W/m². Medidas preventivas: **I** até 48 dB; **II** entre 48 e 55 dB; **III** entre 55 e 80; **IV** entre 80 e 115; **V** acima de 115. Uma máquina nova tem **I = 8 × 10⁻⁸ W/m²**. Use log 2 = 0,3.\n\nA pergunta: que medida o operador deve adotar?",
        "**1. Razão das intensidades:** I/I₀ = 8 × 10⁻⁸ ÷ 10⁻¹² = **8 × 10⁴**.\n\n**2. Logaritmo:** log(8 × 10⁴) = log 8 + log 10⁴ = 3·log 2 + 4 = 0,9 + 4 = **4,9**.\n\n**3. Nível:** N = 10 × 4,9 = **49 dB**.\n\n49 dB está entre 48 e 55 → **medida II**. Resposta **B**.",
        {"A": "A medida I vale até 48 dB. Chega-se a ela tomando log 8 como se fosse log 2 (0,3 + 4 = 4,3 → 43 dB), ou esquecendo o fator 10 (4,9 \"dB\").",
         "C": "A medida III exigiria entre 55 e 80 dB, ou seja, I pelo menos cerca de 3 × 10⁻⁷ W/m². Não identificamos um erro comum que leve a esse intervalo.",
         "D": "A medida IV exigiria mais de 80 dB (I > 10⁻⁴ W/m²), uma intensidade mais de mil vezes maior que a da máquina.",
         "E": "Acima de 115 dB seria uma intensidade enorme (I > 0,3 W/m²); a máquina está muito longe disso."},
        "Use as propriedades: log(a·b) = log a + log b; log aⁿ = n·log a. E 8 = 2³, então log 8 = 3·log 2.",
        [rec("intens_acustica", "correta"), rec("logaritmo", "dica"), rec("perda_auditiva", "analise"), rec("ass152", "analise", "Plataforma Assaad")],
        [cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Logaritmo decimal: nível sonoro em decibéis"),
         cl(MAT, NUM, "desigualdades", "Classificação em intervalos de nível sonoro")],
        "**Objetivo:** aplicar propriedades de logaritmos para classificar um nível sonoro.\n\n**O que facilita:** o enunciado dá a fórmula e log 2.\n\n**O que dificulta:** dividir potências de 10 com expoentes negativos e decompor log 8. O resultado (49 dB) fica muito perto do limite de 48 dB, o que pune quem erra por pouco (A, conferido).\n\n**Observação:** o banco transcreve a fórmula como \"N = log₁₀I¹⁰ − log₁₀I¹⁰₀\", que equivale a 10·log I − 10·log I₀ = 10·log(I/I₀).\n\n**Dados do INEP:** H22 (utilizar conhecimentos algébricos/geométricos como recurso para a construção de argumentação); classificada como \"dificílima\".",
        "Use um app de decibelímetro no celular para medir a sala, o corredor e o pátio. Depois mostre que +10 dB significa intensidade 10 vezes maior, e discuta proteção auditiva no trabalho.",
        "A perda auditiva induzida por ruído é uma doença ocupacional reconhecida; normas trabalhistas limitam o tempo de exposição de acordo com o nível sonoro.",
        recp("intens_acustica", "logaritmo", "perda_auditiva"),
        fontes(152)),
    "153": mc(
        "Num supermercado, cada caixa mostra o **tempo médio por cliente** e **quantas pessoas há na fila**. Todos começam um atendimento agora. Caixas: I – 12 min, 5 pessoas; II – 6 min, 9 pessoas; III – 5 min, 6 pessoas; IV – 15 min, 2 pessoas; V – 9 min, 3 pessoas.\n\nA pergunta: em que caixa o cliente espera menos?",
        "O tempo de espera é (pessoas na frente) × (tempo por pessoa):\n- I: 5 × 12 = 60 min\n- II: 9 × 6 = 54 min\n- III: 6 × 5 = 30 min\n- IV: 2 × 15 = 30 min\n- V: 3 × 9 = **27 min**\n\nO menor é o do caixa **V**. Resposta **E**.",
        {"A": "Caixa I: 60 min de espera, o maior de todos.",
         "B": "Caixa II: 54 min; o atendimento é rápido, mas a fila é a maior.",
         "C": "Caixa III tem o atendimento mais rápido (5 min), mas a espera total é 30 min, maior que no caixa V.",
         "D": "Caixa IV tem a menor fila (2 pessoas), mas cada atendimento leva 15 min: 30 min no total."},
        "Não olhe só a fila nem só a velocidade: **multiplique** os dois.",
        [rec("ass153", "correta", "Plataforma Assaad"), rec("desc153", "analise", "Descomplica")],
        [cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Tempo de espera = número de pessoas × tempo por atendimento"),
         cl(MAT, NUM, "relações de dependência entre grandezas", "Comparação de produtos de duas grandezas")],
        "**Objetivo:** combinar duas informações (fila e tempo) para tomar uma decisão.\n\n**O que facilita:** contas simples de multiplicação.\n\n**O que dificulta:** quase nada; C e D atraem quem olha só um critério.\n\n**Dados do INEP:** H17 (analisar informações envolvendo variação de grandezas para construir argumentação); classificada como \"facílima\".",
        "Proponha a versão real: se o cliente pudesse ver também a quantidade de itens nos carrinhos, como mudaria a estimativa? Discuta modelos simples × realidade.",
        "Telas com tempo de espera em filas são usadas em bancos, supermercados e serviços públicos; a teoria das filas é a área da matemática que estuda esse problema.",
        recp("ass153"),
        fontes(153)),
    "154": mc(
        "Num quadro, a **lua** é um **círculo** e o telhado da torre mais alta é um **triângulo equilátero** que cobre parte da lua. O **centro da lua** coincide com um **vértice** do telhado.\n\nA pergunta: a parte da lua escondida atrás da torre é que figura?",
        "O vértice do triângulo está no **centro** do círculo. Os dois lados do triângulo que saem desse vértice são **raios** (dentro da lua), e a borda da lua entre eles é um **arco**. Figura limitada por **dois raios e um arco** = **setor circular** (aqui, de 60°, pois o triângulo é equilátero). Resposta **B**.",
        {"A": "Cone é um sólido (três dimensões); o quadro é plano.",
         "C": "Segmento circular é a região entre uma **corda** e um arco. Aqui os lados retos são dois raios que se encontram no centro, não uma corda.",
         "D": "A região tem um lado **curvo** (o arco da lua), então não é um triângulo.",
         "E": "Arco é só a linha curva, não uma região."},
        "Setor = \"fatia de pizza\" (dois raios + arco). Segmento = \"tampa\" (corda + arco).",
        [rec("circunferencia", "correta"), rec("ass154", "D", "Plataforma Assaad"), rec("desc154", "analise", "Descomplica")],
        [cl(MAT, GEO, "circunferências", "Setor circular de 60° determinado por triângulo equilátero com vértice no centro"),
         cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Distinção entre setor, segmento e arco")],
        "**Objetivo:** identificar uma figura plana pela sua fronteira.\n\n**O que facilita:** a informação de que o vértice está no centro.\n\n**O que dificulta:** confundir setor com segmento circular (C).\n\n**Dados do INEP:** H7 (identificar características de figuras planas ou espaciais); dificuldade mediana.",
        "Recorte um círculo de papel e mostre o setor (corte do centro até a borda duas vezes) e o segmento (um corte reto). Depois peça a área do setor da questão em função do raio (1/6 da área do círculo).",
        "Gráficos de pizza usam setores circulares; a área de cada setor é proporcional ao ângulo e, portanto, à porcentagem representada.",
        recp("circunferencia"),
        fontes(154)),
    "155": mc(
        "Uma piscina **quadrada** tem **400 m²**. Em volta dela será feita uma **calçada de 5 m de largura** constante.\n\nA pergunta: qual a área da calçada?",
        "**1. Lado da piscina:** √400 = **20 m**.\n\n**2. Lado do quadrado total (piscina + calçada):** 20 + 5 + 5 = **30 m** (a calçada está dos dois lados).\n\n**3. Área total:** 30² = **900 m²**.\n\n**4. Calçada:** 900 − 400 = **500 m²**. Resposta **D**.",
        {"A": "Não identificamos um erro comum que leve a 1.000 m²; o valor é maior até que a área total do conjunto (900 m²).",
         "B": "900 m² é a área do quadrado **total** (piscina + calçada); faltou tirar a piscina.",
         "C": "600 m² sai de multiplicar o perímetro **externo** (4 × 30 = 120 m) pela largura (5 m), contando os cantos duas vezes.",
         "E": "400 m² é a área da piscina; é também o que dá somar só os quatro retângulos 20 × 5, esquecendo os quatro cantos de 5 × 5."},
        "Calçada em volta = **quadrado grande − quadrado pequeno**. E a largura entra **duas vezes** no lado.",
        [rec("quadrado", "correta"), rec("area", "dica"), rec("ass155", "analise", "Plataforma Assaad"), rec("desc155", "analise", "Descomplica")],
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Área de calçada em volta de piscina quadrada (diferença de áreas)"),
         cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Quadrado: lado a partir da área")],
        "**Objetivo:** calcular área de uma faixa em volta de um quadrado.\n\n**O que facilita:** números redondos.\n\n**O que dificulta:** somar a largura só de um lado (o que daria 25² − 400 = 225, que não está nas alternativas) ou esquecer os cantos (E). B, C e E foram conferidos.\n\n**Dados do INEP:** H12 (resolver situação-problema que envolva medidas de grandezas); dificuldade mediana.",
        "Desenhe em papel quadriculado a piscina e a calçada e peça que os alunos calculem a área de três jeitos: diferença de quadrados; quatro retângulos + quatro cantos; dois retângulos compridos + dois curtos.",
        "Cálculos de área de calçadas e pisos são usados para orçar material de construção; normalmente se compra uma margem a mais por causa de cortes e perdas.",
        recp("quadrado", "area"),
        fontes(155)),
    "156": mc(
        "Um aplicativo registrou a intensidade do sinal de internet durante 30 minutos de caminhada. O gráfico mostra a intensidade em zero de **10 a 12 min** e de **16 a 20 min**; nos demais momentos ela é positiva (há um pico aos 14 min).\n\nA pergunta: por quantos minutos o celular ficou sem sinal?",
        "Sem sinal = intensidade **zero** = gráfico encostado no eixo do tempo.\n- De 10 a 12 min: **2 min**\n- De 16 a 20 min: **4 min**\n\nTotal: **6 min**. Resposta **A**.",
        {"B": "Não identificamos uma leitura que leve a 8 min; os únicos trechos com sinal zero somam 2 + 4.",
         "C": "10 min sai de considerar o intervalo inteiro de 10 a 20 min, ignorando que o sinal voltou entre 12 e 16 min (pico aos 14 min).",
         "D": "Não identificamos a origem de 14 min; é mais que o dobro do tempo sem sinal.",
         "E": "24 min não corresponde a trechos com sinal zero; o gráfico mostra sinal positivo na maior parte da caminhada."},
        "Procure os trechos em que o gráfico fica **em cima do eixo horizontal** e meça só a duração deles.",
        [rec("ass156", "C", "Plataforma Assaad"), rec("desc156", "correta", "Descomplica")],
        [cl(MAT, EST, "representação e análise de dados", "Leitura de gráfico de linha: intervalos com valor zero"),
         cl(MAT, ALG, "gráficos e funções", "Intervalos em que uma função se anula")],
        "**Objetivo:** ler intervalos num gráfico de linha.\n\n**O que facilita:** o gráfico é limpo e a malha é de 2 em 2 minutos.\n\n**O que dificulta:** quase nada; C atrai quem não percebe o pico aos 14 min.\n\n**Dados do INEP:** H20 (interpretar gráfico cartesiano que represente relações entre grandezas); classificada como \"facílima\".",
        "Peça que os alunos descrevam o trajeto da caminhada a partir do gráfico (\"entrou num túnel\", \"passou perto de uma antena\"). Interpretar o contexto ajuda a ler o gráfico.",
        "Áreas sem cobertura de internet móvel ainda existem em estradas e zonas rurais do Brasil; a Anatel publica mapas de cobertura por operadora.",
        recp("desc156"),
        fontes(156)),
    "157": mc(
        "Um professor mediu massa e altura de **10 estudantes**. O gráfico de dispersão mostra os pontos (massa, altura). As médias são **80 kg** e **1,65 m**.\n\nA pergunta: que porcentagem dos estudantes tem massa **abaixo** da média **e** altura **acima** da média?",
        "Procure os pontos com massa < 80 kg **e** altura > 1,65 m (os dois ao mesmo tempo).\n\nPontos com massa abaixo de 80: (50; 1,60), (55; 1,65), (60; 1,65), (65; ≈1,68), (68; 1,70). Desses, têm altura **acima** de 1,65 m só os de **≈1,68 m** e **1,70 m** (os de 1,65 m estão **na** média, não acima).\n\n2 de 10 = **20%**. Resposta **B**.",
        {"A": "10% corresponderia a um único estudante; há dois que cumprem as duas condições.",
         "C": "Não identificamos uma contagem que leve a 30%; nem incluindo os que estão exatamente na média de altura o resultado seria 30% (daria 40%).",
         "D": "50% é a porcentagem de estudantes com massa abaixo da média; ignora a condição da altura.",
         "E": "Não identificamos a origem de 70%; é bem mais que o total de estudantes com massa abaixo da média (50%)."},
        "\"E\" = as duas condições **ao mesmo tempo**. Desenhe uma linha vertical em 80 kg e uma horizontal em 1,65 m e conte os pontos no quadrante certo.",
        [rec("graf_disp", "correta"), rec("media", "dica"), rec("ass157", "analise", "Plataforma Assaad"), rec("desc157", "analise", "Descomplica")],
        [cl(MAT, EST, "representação e análise de dados", "Gráfico de dispersão: contagem de pontos em um quadrante definido pelas médias"),
         cl(MAT, NUM, "porcentagem e juros", "Porcentagem de uma amostra")],
        "**Objetivo:** usar as médias como referência e contar pontos que satisfazem duas condições.\n\n**O que facilita:** amostra pequena (10 pontos).\n\n**O que dificulta:** os pontos exatamente em 1,65 m (não contam como \"acima\") e a leitura do ponto de ≈1,68 m. D (só a condição da massa) foi conferido.\n\n**Dados do INEP:** H25 (resolver problema com dados apresentados em tabelas ou gráficos); dificuldade mediana.",
        "Faça a turma medir massa e altura (ou usar dados fictícios), montar o gráfico de dispersão e dividir em quatro quadrantes pelas médias. Peça interpretações de cada quadrante.",
        "Gráficos de dispersão de massa e altura são a base de indicadores como o IMC; nutricionistas e pediatras usam curvas de referência semelhantes.",
        recp("graf_disp", "media"),
        fontes(157)),
    "158": mc(
        "Um pescador tem **custo fixo de R$ 900/dia** e vende o peixe a **R$ 5/kg**. Quer **lucro de pelo menos R$ 800/dia**. Cada ajudante custa **R$ 250/dia**, e **4% da receita** é dividida entre os ajudantes. Com 1 ajudante pesca-se **300 kg**; a partir do 2º, cada ajudante a mais acrescenta **100 kg**. Máximo de 5 ajudantes.\n\nA pergunta: qual o número mínimo de ajudantes para atingir o lucro?",
        "Lucro = receita − custo fixo − salários − 4% da receita.\n\n| Ajudantes | Pesca | Receita | Custos (900 + 250n + 4%) | Lucro |\n|---|---|---|---|---|\n| 1 | 300 kg | 1.500 | 900 + 250 + 60 = 1.210 | 290 |\n| 2 | 400 kg | 2.000 | 900 + 500 + 80 = 1.480 | 520 |\n| 3 | 500 kg | 2.500 | 900 + 750 + 100 = 1.750 | **750** |\n| 4 | 600 kg | 3.000 | 900 + 1.000 + 120 = 2.020 | **980** |\n\nO primeiro valor que passa de R$ 800 é com **4 ajudantes**. Resposta **D**.",
        {"A": "Com 1 ajudante o lucro é só R$ 290.",
         "B": "Com 2 ajudantes o lucro é R$ 520; não identificamos um erro comum que faça 2 ajudantes atingir a meta.",
         "C": "3 ajudantes dão R$ 750 de lucro, abaixo de R$ 800. Quem **esquece os 4%** da receita chega a 2.500 − 900 − 750 = R$ 850 e marca C.",
         "E": "5 ajudantes também atingem a meta (R$ 1.210), mas a pergunta pede o **mínimo**."},
        "Monte uma **tabela** testando 1, 2, 3... ajudantes. E não esqueça nenhum custo: fixo, salários e a porcentagem da receita.",
        [rec("ponto_equilibrio", "correta"), rec("custo_fixo", "dica"), rec("ass158", "analise", "Plataforma Assaad"), rec("desc158", "analise", "Descomplica")],
        [cl(MAT, NUM, "porcentagem e juros", "Lucro com custo fixo, salários e participação de 4% da receita"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Teste de casos para achar o número mínimo de ajudantes")],
        "**Objetivo:** modelar lucro com custos fixos e variáveis e testar casos.\n\n**O que facilita:** apenas cinco casos possíveis.\n\n**O que dificulta:** muitos dados e a interpretação da pesca. A armadilha mais forte é esquecer os 4%: aí 3 ajudantes parecem suficientes (C, conferido: R$ 850).\n\n**Dados do INEP:** H5 (avaliar propostas de intervenção na realidade usando conhecimentos numéricos); difícil.",
        "Monte a tabela numa planilha eletrônica com fórmulas e peça que os alunos alterem o preço do peixe ou o salário dos ajudantes para ver como muda o número mínimo.",
        "A pesca artesanal sustenta muitas comunidades no litoral e nos rios brasileiros; custos com combustível e manutenção pesam muito na renda dos pescadores.",
        recp("ponto_equilibrio", "custo_fixo"),
        fontes(158)),
    "159": mc(
        "Um agricultor põe **100 larvas** na lavoura. A população **multiplica-se por 10 a cada 3 dias**. Ele tem **5 litros** do produto X, que deve ser aplicado **todo de uma vez**, na dose de **1 litro para cada 200.000 larvas**.\n\nA pergunta: quantos dias depois do início deve aplicar o produto?",
        "**1. População certa para os 5 litros:** 5 × 200.000 = **1.000.000** larvas.\n\n**2. Quantas multiplicações por 10:** 100 → 1.000 → 10.000 → 100.000 → 1.000.000: **4** multiplicações (10⁶ ÷ 10² = 10⁴).\n\n**3. Tempo:** 4 × 3 dias = **12 dias**. Resposta **D**.",
        {"A": "Não identificamos um erro comum que leve a 2 dias; em 2 dias a população nem completou o primeiro ciclo de 3 dias.",
         "B": "4 é o número de **ciclos** de multiplicação, não o número de dias; faltou multiplicar por 3.",
         "C": "Não identificamos a origem de 6 dias; seriam 2 ciclos, com 10.000 larvas, muito menos que o necessário.",
         "E": "18 dias são 6 ciclos: é o que dá quem começa a conta em 1 larva (10⁶ = 1.000.000) em vez de 100."},
        "Crescimento \"multiplica por 10 a cada 3 dias\": conte quantas vezes multiplicar e só depois converta em dias.",
        [rec("din_pop", "correta"), rec("exponenciacao", "dica"), rec("ass159", "analise", "Plataforma Assaad"), rec("desc159", "analise", "Descomplica")],
        [cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Crescimento exponencial: P = 100·10^(t/3)"),
         cl(MAT, NUM, "razões e proporções", "Dose de produto proporcional à população")],
        "**Objetivo:** usar um modelo de crescimento exponencial para achar um tempo.\n\n**O que facilita:** potências de 10.\n\n**O que dificulta:** separar ciclos de dias (B) e não esquecer a população inicial (E). Os dois foram conferidos.\n\n**Dados do INEP:** H23 (avaliar propostas de intervenção na realidade usando conhecimentos algébricos); dificuldade mediana.",
        "Escreva com a turma a função P(t) = 100·10^(t/3) e faça uma tabela para t = 0, 3, 6, 9, 12. Depois pergunte: e se o agricultor tivesse 10 litros? (A resposta não é o dobro dos dias, o que é ótimo para discutir crescimento exponencial.)",
        "O controle biológico de pragas com insetos e larvas é usado na agricultura brasileira, por exemplo com vespas que parasitam ovos de pragas da cana e da soja.",
        recp("din_pop", "exponenciacao"),
        fontes(159)),
    "160": mc(
        "Uma senha pode usar **10 algarismos**, **26 letras minúsculas**, **26 maiúsculas** e **6 caracteres especiais** (68 caracteres). Tipos: **I** – 4 caracteres distintos quaisquer; **II** – 5 distintos: 3 letras, 1 algarismo, 1 especial; **III** – 6 distintos: 2 letras, 2 algarismos, 2 especiais.\n\nA pergunta: qual tipo tem **menor** probabilidade de ser descoberto na primeira tentativa?",
        "A probabilidade de acertar na primeira tentativa é **1 ÷ (número de senhas possíveis)**. Mais senhas → menor probabilidade.\n\nPelo princípio multiplicativo (caracteres distintos):\n- **I:** 68 × 67 × 66 × 65 = **19.545.240**\n- **II:** 52 × 51 × 50 × 10 × 6 = **7.956.000**\n- **III:** 52 × 51 × 10 × 9 × 6 × 5 = **7.160.400**\n\nO tipo I tem mais senhas possíveis, logo p₁ < p₂ < p₃. Resposta **A**.",
        {"B": "Acerta o tipo, mas a justificativa está errada: ter **menos** caracteres não diminui a chance de acerto; o que importa é o número de combinações.",
         "C": "Ter mais letras não basta: o tipo II tem menos senhas possíveis que o I, por restringir cada posição.",
         "D": "Inverte a ordem: p₃ é a **maior** das três probabilidades, porque o tipo III tem o menor número de senhas.",
         "E": "Mais caracteres não garante mais segurança quando cada posição tem poucas opções (só 10 algarismos e 6 especiais)."},
        "Probabilidade de acertar senha = 1 ÷ total de senhas. Conte as senhas com o **princípio multiplicativo**, posição por posição.",
        [rec("pfc", "correta"), rec("combinatoria", "dica"), rec("ass160", "E", "Plataforma Assaad"), rec("desc160", "analise", "Descomplica")],
        [cl(MAT, NUM, "princípios de contagem", "Princípio multiplicativo: número de senhas de cada tipo"),
         cl(MAT, EST, "noções de probabilidade", "Probabilidade de acerto ao acaso como inverso do número de senhas")],
        "**Objetivo:** usar contagem para comparar probabilidades.\n\n**O que facilita:** não é preciso fazer as contas exatas se se compara fator a fator (68 × 67 × 66 × 65 é claramente maior).\n\n**O que dificulta:** a intuição de que senha mais longa é sempre mais segura (E). Conferimos os três totais em Python.\n\n**Dados do INEP:** H29 (utilizar conhecimentos de estatística e probabilidade na construção de argumentação); difícil.",
        "Peça que os alunos calculem quantas senhas de 4 dígitos numéricos existem (10.000) e comparem com uma senha de 8 caracteres quaisquer. Bom gancho para educação digital: o que torna uma senha segura?",
        "Recomendações de segurança digital incentivam senhas longas e com variedade de caracteres; o número de combinações possíveis é o que dificulta ataques de força bruta.",
        recp("pfc", "combinatoria"),
        fontes(160)),
}

salvar(PROVA, F)
