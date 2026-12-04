#!/usr/bin/env python3
"""ENEM 2025, reaplicação, 2º dia (caderno 7): fichas das questões 171 a 180."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_reaplicacao_D2_CD7"
MAT = "Matemática"
SEM_RES = ("**Resoluções publicadas:** não foram encontradas resoluções publicadas desta questão da reaplicação "
           "nas buscas desta sessão; a resolução acima foi feita e conferida aqui.")

novo("regra3_simples", "Regra de três simples", "https://pt.wikipedia.org/wiki/Regra_de_tr%C3%AAs_simples", "wikipedia")
novo("area", "Área", "https://pt.wikipedia.org/wiki/%C3%81rea", "wikipedia")
novo("func_quadratica", "Função quadrática (vértice da parábola)", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_quadr%C3%A1tica", "wikipedia")
novo("analise_dim", "Análise dimensional", "https://pt.wikipedia.org/wiki/An%C3%A1lise_dimensional", "wikipedia")
novo("unidade_medida", "Unidade de medida", "https://pt.wikipedia.org/wiki/Unidade_de_medida", "wikipedia")
novo("escala_medidas", "Escala (medidas)", "https://pt.wikipedia.org/wiki/Escala_(medidas)", "wikipedia")
novo("maquete", "Maquete (modelos em escala)", "https://pt.wikipedia.org/wiki/Maquete", "wikipedia")
novo("vazao", "Vazão", "https://pt.wikipedia.org/wiki/Vaz%C3%A3o", "wikipedia")
novo("funcao_afim", "Função afim (taxa de variação)", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_afim", "wikipedia")
novo("ean13", "EAN-13 (código de barras)", "https://pt.wikipedia.org/wiki/EAN-13", "wikipedia")
novo("digito_verif", "Dígito verificador", "https://pt.wikipedia.org/wiki/D%C3%ADgitos_verificadores", "wikipedia")
novo("pfc", "Princípio fundamental da contagem", "https://pt.wikipedia.org/wiki/Princ%C3%ADpio_fundamental_da_contagem", "wikipedia")
novo("inequacao", "Inequação", "https://pt.wikipedia.org/wiki/Inequa%C3%A7%C3%A3o", "wikipedia")
novo("hdl", "Lipoproteína de alta densidade (HDL)", "https://pt.wikipedia.org/wiki/Lipoprote%C3%ADna_de_alta_densidade", "wikipedia")
novo("porcentagem", "Porcentagem", "https://pt.wikipedia.org/wiki/%25", "wikipedia")
novo("tamanho_papel", "Tamanho de papel", "https://pt.wikipedia.org/wiki/Tamanho_de_papel", "wikipedia")
novo("iso216", "ISO 216 (formatos A0, A1, A2...)", "https://pt.wikipedia.org/wiki/ISO_216", "wikipedia")
novo("raiz2", "Raiz quadrada de dois", "https://pt.wikipedia.org/wiki/Raiz_quadrada_de_dois", "wikipedia")

F = {
    "171": mc(
        "Uma parede de **320 m²** será pintada com uma demão; **1 L pinta 10 m²**. Só é possível comprar latas de **um mesmo tipo**:\n- I: 0,6 L por R$ 18,00\n- II: 0,8 L por R$ 23,00\n- III: 1,0 L por R$ 29,00\n- IV: 3,0 L por R$ 85,00\n- V: 5,0 L por R$ 150,00\n\nA pergunta: que tipo de lata dá o **menor gasto total**?",
        "**1. Tinta necessária:** 320 / 10 = **32 L**.\n\n**2. Latas e custo de cada tipo** (arredondando para cima, porque não se compra lata pela metade):\n- I: 32 / 0,6 ≈ 53,3 → 54 latas × 18 = **R$ 972,00**\n- II: 32 / 0,8 = **40 latas** × 23 = **R$ 920,00**\n- III: 32 latas × 29 = **R$ 928,00**\n- IV: 32 / 3 ≈ 10,7 → 11 latas × 85 = **R$ 935,00**\n- V: 32 / 5 = 6,4 → 7 latas × 150 = **R$ 1 050,00**\n\nO menor gasto é com o tipo **II**. Resposta **B**.",
        {"A": "O tipo I custa R$ 30,00 por litro e exige 54 latas (R$ 972,00).",
         "C": "O tipo III dá R$ 928,00: perto, mas R$ 8,00 acima do tipo II.",
         "D": "O tipo IV tem o **menor preço por litro** (≈ R$ 28,33), mas 32 L não é múltiplo de 3: é preciso comprar 11 latas (33 L) e o total fica R$ 935,00. Pega quem compara só o preço por litro.",
         "E": "O tipo V é o mais caro por litro (R$ 30,00) e ainda sobra tinta (35 L)."},
        "O menor **preço por litro** nem sempre dá o menor **gasto total**: quando a divisão não é exata, a sobra também é paga. Calcule o total de cada opção.",
        [rec("regra3_simples", "correta"), rec("area", "dica")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Rendimento da tinta e comparação de custo total entre embalagens"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Arredondamento para cima no número de latas")],
        "**Objetivo:** escolher a embalagem de menor custo total, considerando a quantidade inteira de latas.\n\n**O que facilita:** a quantidade de tinta (32 L) sai direto.\n\n**O que dificulta:** a armadilha do preço por litro (D) e a necessidade de arredondar para cima. As diferenças entre II, III e IV são pequenas, o que exige atenção nas contas.\n\n**Dados do INEP:** habilidade H17; difícil.\n\n" + SEM_RES,
        "Proponha que os alunos montem uma planilha com as cinco latas, calculando preço por litro, número de latas e custo total. Depois, mudem a área da parede (por exemplo, 300 m²) e vejam se a melhor opção muda.",
        "Lojas de material de construção vendem a mesma tinta em embalagens de tamanhos diferentes, e a mais econômica depende da área a pintar. Calcular antes de comprar evita desperdício de dinheiro e de tinta.",
        recp("regra3_simples", "area")),
    "172": mc(
        "Dois postes de **6 m** estão a **8 m** um do outro. O fio entre os topos A e B forma uma curva dada por **y = 0,02x² − 0,16x**, com A na origem e o eixo x passando pelos topos.\n\nA pergunta: qual é a **menor distância** do fio até o solo?",
        "**1. Ponto mais baixo do fio (vértice):** x = −b / (2a) = 0,16 / (2 × 0,02) = **4 m** (o meio do vão, como esperado).\n\n**2. Valor de y no vértice:** y = 0,02 × 16 − 0,16 × 4 = 0,32 − 0,64 = **−0,32 m**. O fio desce 0,32 m abaixo da linha dos topos.\n\n**3. Distância até o solo:** 6 − 0,32 = **5,68 m**. Resposta **B**.",
        {"A": "5,36 = 6 − 0,64: usou só o termo −0,16 × 4, esquecendo o 0,02 × 16.",
         "C": "5,84 = 6 − 0,16: usou o coeficiente b como se fosse a altura do vértice.",
         "D": "5,98 = 6 − 0,02: usou o coeficiente a como se fosse a altura do vértice.",
         "E": "5,99 não corresponde a nenhum cálculo com o vértice da parábola."},
        "O eixo x está **no topo dos postes**, não no chão. Ache o y do vértice (negativo) e **subtraia de 6**.",
        [rec("func_quadratica", "correta")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Vértice da parábola: ponto mais baixo do fio"),
         cl(MAT, "Conhecimentos algébricos/geométricos", "plano cartesiano", "Mudança de referencial: eixo nos topos dos postes")],
        "**Objetivo:** usar o vértice de uma função quadrática num contexto com mudança de referencial.\n\n**O que facilita:** a simetria (vértice no meio do vão, x = 4).\n\n**O que dificulta:** lembrar que o eixo x está a 6 m do chão e subtrair o y do vértice; as alternativas erradas correspondem a confundir coeficientes com a altura.\n\n**Dados do INEP:** H21; difícil.\n\n" + SEM_RES,
        "Pendure um barbante entre dois suportes e meça a \"flecha\" (o quanto ele desce no meio). Depois, peça que os alunos ajustem uma parábola aos pontos medidos. (Na física, a curva exata de um fio é a catenária, mas a parábola é uma boa aproximação para fios esticados.)",
        "Normas técnicas definem a altura mínima dos fios elétricos em relação às ruas, para a passagem segura de veículos. Por isso as concessionárias calculam o quanto o fio desce no meio do vão.",
        recp("func_quadratica")),
    "173": mc(
        "Uma tecelagem define o preço dos tecidos por uma grandeza **diretamente proporcional à massa** (kg) **e à área** (m²) do tecido.\n\nA pergunta: qual é a unidade dessa grandeza?",
        "Se uma grandeza é **diretamente proporcional** a duas outras ao mesmo tempo, ela é proporcional ao **produto** delas: G = k · massa · área.\n\nA unidade então é **kg · m²**. Resposta **E**.",
        {"A": "m · kg⁻¹ (metro por quilograma) dividiria por massa: seria inversamente proporcional a ela.",
         "B": "m² · kg⁻¹ também divide pela massa (inversamente proporcional a ela).",
         "C": "kg · m⁻² (quilograma por metro quadrado) é diretamente proporcional à massa, mas **inversamente** à área. É a unidade da gramatura, muito usada na prática para tecidos e papéis, mas não é o que o enunciado descreve.",
         "D": "kg · m usa metro (comprimento), não metro quadrado (área)."},
        "\"Diretamente proporcional\" → a grandeza **multiplica** (expoente positivo). \"Inversamente\" → **divide** (expoente negativo).",
        [rec("analise_dim", "correta"), rec("unidade_medida", "dica")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Unidade composta de grandeza diretamente proporcional a massa e área"),
         cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Proporcionalidade direta a duas grandezas")],
        "**Objetivo:** traduzir uma relação de proporcionalidade em unidade de medida.\n\n**O que facilita:** basta multiplicar as unidades.\n\n**O que dificulta:** quase nada pelo enunciado; pelos dados do INEP, uma das questões mais fáceis da prova.\n\n**Para o professor:** no comércio de tecidos, o usual é a gramatura (massa por área, g/m²), que corresponde à alternativa C. A questão, porém, diz \"diretamente proporcional à massa e à área\", o que leva ao produto. Vale comentar essa diferença com a turma.\n\n**Dados do INEP:** H10; faixa \"para não zerar\" (a mais fácil da escala).\n\n" + SEM_RES,
        "Leve etiquetas de papel (75 g/m² no pacote de folhas A4) e discuta a gramatura. Depois, peça que os alunos escrevam a unidade de grandezas descritas em palavras (\"proporcional à distância e inversamente ao tempo\" → m/s).",
        "A gramatura (g/m²) aparece em embalagens de papel, tecidos e toalhas e ajuda a comparar a qualidade e o peso de produtos de mesmo tamanho.",
        recp("analise_dim", "unidade_medida")),
    "174": mc(
        "Pedro fez uma maquete da escola na escala **1 : 100**. Artur achou grande demais e fez outra, **a partir da maquete de Pedro**, na escala **4 : 1** (a de Pedro é 4 vezes maior que a de Artur).\n\nA pergunta: em relação à escola real, qual é a escala da maquete de Artur?",
        "**1. Pedro:** cada 1 cm da maquete corresponde a 100 cm reais.\n\n**2. Artur:** a maquete de Artur é **4 vezes menor** que a de Pedro. Então 1 cm na maquete de Artur corresponde a 4 cm na de Pedro, que correspondem a 4 × 100 = **400 cm** reais.\n\n**3. Escala de Artur:** **1 : 400**. Resposta **E**.\n\n(Em frações: 1/100 × 1/4 = 1/400.)",
        {"A": "1 : 25 = 100 ÷ 4: deixaria a maquete de Artur **maior** que a de Pedro, o contrário do que se quer.",
         "B": "1 : 60 não corresponde à combinação das duas reduções.",
         "C": "1 : 140 não corresponde à combinação das escalas.",
         "D": "1 : 250 não corresponde à combinação das escalas; reduções sucessivas se **multiplicam**."},
        "Reduções em sequência **se multiplicam**: 1/100 × 1/4 = 1/400. Confira o sentido: a maquete menor tem o **número de baixo maior**.",
        [rec("escala_medidas", "correta"), rec("maquete", "dica")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Composição de escalas: 1:100 seguida de redução 4:1"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Produto de razões")],
        "**Objetivo:** compor duas escalas de redução.\n\n**O que facilita:** os números são simples.\n\n**O que dificulta:** a notação \"4 : 1\" para uma **redução** confunde (normalmente, escalas de redução são escritas como 1 : n); quem divide 100 por 4 cai em A. Pelos dados do INEP, uma das mais difíceis da prova.\n\n**Dados do INEP:** H11; difícil.\n\n" + SEM_RES,
        "Peça que os alunos façam uma fotocópia reduzida de um desenho (ou reduzam no computador) duas vezes seguidas e meçam: duas reduções de 50% deixam o desenho com 25% do tamanho, não com 0%.",
        "Arquitetos e engenheiros trabalham com várias escalas no mesmo projeto (1 : 50 para detalhes, 1 : 500 para o terreno) e precisam converter medidas entre elas o tempo todo.",
        recp("escala_medidas", "maquete")),
    "175": mc(
        "Uma bomba abastece duas aeronaves ao mesmo tempo:\n- A₁ começa vazia: **V₁ = σ₁·t**;\n- A₂ já tem 100 L e recebe **2 L/s**: **V₂ = 2t + 100**.\n\nA vazão σ₁ deve ser ajustada para que as duas tenham o **mesmo volume V_T** depois de 10 minutos de abastecimento.\n\nA pergunta: como escrever σ₁ em função de V_T?",
        "**1. Use A₂ para achar o tempo:** V_T = 2t + 100 → **t = (V_T − 100) / 2**.\n\n**2. Use A₁:** V_T = σ₁·t → σ₁ = V_T / t = V_T / [(V_T − 100)/2] = **2V_T / (V_T − 100)**.\n\nResposta **C**.\n\n(Conferindo com os 10 minutos: t = 600 s → V_T = 2 × 600 + 100 = 1 300 L; σ₁ = 2 600 / 1 200 ≈ 2,17 L/s = 1 300 / 600. Bate.)",
        {"A": "σ₁ = (V_T/2)(V_T + 100) multiplica em vez de dividir e troca o sinal do 100.",
         "B": "σ₁ = (V_T/2)(V_T − 100) multiplica V_T pelo tempo, em vez de dividir por ele.",
         "D": "σ₁ = 2V_T / (V_T + 100) erra o sinal: o tempo é (V_T − **100**)/2, porque A₂ já começa com 100 L.",
         "E": "σ₁ = V_T / (V_T − 50) não corresponde à divisão de V_T pelo tempo (V_T − 100)/2."},
        "Quando duas expressões têm o **mesmo tempo**, isole t numa delas e substitua na outra. Vazão = **volume ÷ tempo**.",
        [rec("vazao", "correta"), rec("funcao_afim", "dica")],
        [cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Isolar t e substituir: vazão em função do volume comum"),
         cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Funções afins V₁ = σ₁t e V₂ = 2t + 100")],
        "**Objetivo:** manipular duas funções afins para expressar um parâmetro em função de outro.\n\n**O que facilita:** as duas funções estão dadas.\n\n**O que dificulta:** o texto é longo, com letras gregas e índices, e a resposta é algébrica, não numérica. O dado \"10 minutos\" não é necessário para chegar à expressão, mas serve para conferir. Pelos dados do INEP, uma das mais difíceis da prova.\n\n**Dados do INEP:** H23; difícil.\n\n" + SEM_RES,
        "Faça a turma resolver primeiro com números (t = 600 s → V_T = 1 300 L → σ₁) e só depois generalizar com letras. Testar cada alternativa com V_T = 1 300 também é uma estratégia válida de prova.",
        "Em aeroportos, o abastecimento segue vazões e procedimentos definidos pelos fabricantes e pelas normas de segurança, porque o combustível de aviação é altamente inflamável.",
        recp("vazao", "funcao_afim")),
    "176": mc(
        "Num país, cada produto tem um código de **13 dígitos**:\n- dígitos 1 a 3: sempre **7, 8, 9** (país);\n- dígitos 4 a 9 (seis dígitos): empresa, cada um podendo ser **4, 5, 6 ou 7**;\n- dígitos 10 a 12 (três dígitos): produto, cada um de **0 a 9**;\n- dígito 13: **verificador**, calculado a partir dos outros.\n\nA pergunta: quantos códigos diferentes são possíveis?",
        "Use o **princípio multiplicativo**, posição por posição:\n- dígitos 1 a 3: **1** jeito (fixos);\n- dígitos 4 a 9: 4 opções em cada um dos 6 → **4⁶**;\n- dígitos 10 a 12: 10 opções em cada um dos 3 → **10³**;\n- dígito 13: **1** jeito (determinado pelos outros).\n\nTotal: 1 × 4⁶ × 10³ × 1 = **4⁶ × 10³**. Resposta **B**.",
        {"A": "4⁶ × 9³ considera só 9 algarismos nas posições do produto; mas de 0 a 9 são **10**.",
         "C": "10⁶ × 10³ deixa os seis dígitos da empresa variarem de 0 a 9, mas eles só podem ser 4, 5, 6 ou 7.",
         "D": "3! permutaria os dígitos 7, 8, 9, mas eles aparecem sempre **nessa ordem**.",
         "E": "(6 × 4) × (10 × 3) **multiplica** número de posições por opções, em vez de elevar as opções ao número de posições."},
        "Cada posição com n opções multiplica o total por n. Repetiu k vezes? **n^k**. Posições fixas ou calculadas contam **1**.",
        [rec("pfc", "correta"), rec("ean13", "dica"), rec("digito_verif", "D")],
        [cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Princípio multiplicativo em códigos de barras"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Potências na contagem de sequências")],
        "**Objetivo:** contar sequências com restrições por posição.\n\n**O que facilita:** as regras estão bem separadas por posição.\n\n**O que dificulta:** lembrar que 0 a 9 são 10 algarismos (A), que o dígito verificador não aumenta a contagem e que os três primeiros têm ordem fixa (D).\n\n**Dados do INEP:** H2; difícil.\n\n" + SEM_RES,
        "Leve embalagens de produtos e peça que os alunos observem o começo do código de barras (no Brasil, muitos começam com 789). Depois, mostre como o dígito verificador é calculado no EAN-13 e verifique um código real.",
        "O código EAN-13 é usado no mundo inteiro, e o último dígito serve para detectar erros de leitura no caixa. O mesmo princípio de dígito verificador aparece no CPF e em números de conta bancária.",
        recp("pfc", "ean13", "digito_verif")),
    "177": mc(
        "Uma sala de **8 m × 4 m** vai receber porcelanato, comprado só em **caixas fechadas**:\n- tipo 1: peças de **40 × 40 cm**, caixa com 2 peças por **R$ 6,00**;\n- tipo 2: peças de **80 × 80 cm**, caixa com 5 peças por **R$ 70,00**.\n\nA pergunta: qual tipo sai mais barato, e por quê?",
        "**1. Área da sala:** 8 × 4 = **32 m²**.\n\n**2. Tipo 1:** peça de 0,4 × 0,4 = 0,16 m² → 32 / 0,16 = **200 peças** → 200 / 2 = **100 caixas** × R$ 6 = **R$ 600,00**.\n\n**3. Tipo 2:** peça de 0,8 × 0,8 = 0,64 m² → 32 / 0,64 = **50 peças** → 50 / 5 = **10 caixas** × R$ 70 = **R$ 700,00**.\n\nO tipo **1** é mais barato: R$ 600,00 contra R$ 700,00. Resposta **C**.",
        {"A": "O tipo 1 é a escolha certa, mas a justificativa está errada: o preço por peça não basta, porque as peças têm tamanhos diferentes. O que vale é o custo total.",
         "B": "Comprar menos caixas não significa gastar menos: as 10 caixas do tipo 2 custam R$ 700,00.",
         "D": "Menos peças não quer dizer menor custo; cada peça do tipo 2 é bem mais cara.",
         "E": "Peças e caixas maiores não garantem economia: o tipo 2 sai R$ 100,00 mais caro."},
        "Em comparações de compra, calcule o **custo total** de cada opção. Quantidade de caixas, de peças ou preço unitário são só etapas.",
        [rec("area", "correta")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Área do piso e número de peças de porcelanato"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão de cm para m nas dimensões das peças")],
        "**Objetivo:** comparar o custo total de duas opções de revestimento.\n\n**O que facilita:** as divisões são exatas.\n\n**O que dificulta:** converter centímetros em metros e não se deixar levar pelas justificativas \"atraentes\" das alternativas (menos caixas, menos peças).\n\n**Dados do INEP:** H9; dificuldade mediana.\n\n" + SEM_RES,
        "Use papel quadriculado para representar a sala e as peças em escala. Os alunos contam quantas peças cabem de cada tipo antes de fazer a conta, o que ajuda a entender por que uma peça de 80 cm equivale a quatro de 40 cm.",
        "Na prática, costuma-se comprar uma margem a mais de piso para cobrir cortes e quebras, um detalhe que pode mudar a escolha entre opções com preços próximos.",
        recp("area")),
    "178": mc(
        "A razão entre **triglicerídeos (T)** e **colesterol HDL (C)**, nessa ordem, indica risco de doença arterial coronariana quando é **superior a 4**.\n\nA pergunta: qual expressão representa essa condição de risco?",
        "A condição é **T/C > 4**. Nenhuma alternativa traz essa forma, então reescreva:\n\nComo T e C são positivos, inverter os dois lados de uma desigualdade **inverte o sinal**: T/C > 4 ⇔ **C/T < 1/4**.\n\n(Exemplo: T = 200 e C = 40 → T/C = 5 > 4 e C/T = 0,2 < 0,25.) Resposta **E**.",
        {"A": "T · C é um **produto**, não uma razão; o enunciado fala em razão.",
         "B": "T · C > 4 também usa produto em vez de razão.",
         "C": "T − C > 4 é uma **diferença**, não uma razão.",
         "D": "C/T > 1/4 inverte a fração mas **esquece de inverter o sinal** da desigualdade; descreve justamente quem **não** está em risco."},
        "Ao **inverter** os dois lados de uma desigualdade com números positivos, o sinal **também se inverte**: a > b ⇔ 1/a < 1/b.",
        [rec("inequacao", "correta"), rec("hdl", "dica")],
        [cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Inequação com razão: T/C > 4 ⇔ C/T < 1/4"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Razão entre duas grandezas e sua inversa")],
        "**Objetivo:** traduzir uma condição verbal em inequação e reescrevê-la invertendo a razão.\n\n**O que facilita:** o enunciado diz qual é a razão e a ordem.\n\n**O que dificulta:** a forma esperada (T/C > 4) não aparece; é preciso inverter a razão e lembrar de inverter o sinal (D é a armadilha).\n\n**Dados do INEP:** H19; difícil.\n\n" + SEM_RES,
        "Dê aos alunos alguns pares de valores fictícios de T e C e peça que classifiquem como risco ou não risco usando as duas formas (T/C > 4 e C/T < 1/4). Eles verificam que as duas dão sempre a mesma resposta.",
        "Exames de rotina medem colesterol HDL e triglicerídeos. HDL baixo e triglicerídeos altos estão entre os fatores de risco cardiovascular; a interpretação dos exames deve ser feita por profissionais de saúde.",
        recp("inequacao", "hdl")),
    "179": mc(
        "Uma locadora tem carros nas cinco regiões:\n- Nordeste: 18%; Centro-Oeste: 12%;\n- Sul + Norte: **3/8** da frota (37,5%);\n- Sudeste: o restante.\n\nA meta é deixar **40% da frota no Sudeste**, transferindo carros de **Sul e Norte**.\n\nA pergunta: que **percentual da frota de Sul e Norte** deve ser transferido?",
        "**1. Sudeste hoje:** 100% − 18% − 12% − 37,5% = **32,5%**.\n\n**2. Falta para 40%:** 40% − 32,5% = **7,5% da frota total**.\n\n**3. Em relação a Sul + Norte:** 7,5% / 37,5% = **0,2 = 20%**.\n\nResposta **D**.",
        {"A": "4% não corresponde à diferença entre a meta e a situação do Sudeste.",
         "B": "7,5% é o percentual da **frota total** a transferir. A pergunta pede o percentual em relação à frota de **Sul e Norte**.",
         "C": "14% não corresponde às contas com os dados dados.",
         "E": "23% não corresponde às contas; quem soma ou subtrai porcentagens de bases diferentes chega a valores assim."},
        "Porcentagem **de quê?** Ao final, divida pela **base certa**: aqui, a frota de Sul e Norte (37,5% do total).",
        [rec("porcentagem", "correta")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Mudança de base: 7,5% do total equivale a 20% de Sul + Norte"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Fração 3/8 em porcentagem")],
        "**Objetivo:** calcular um percentual em relação a uma parte do todo (mudança de base).\n\n**O que facilita:** as contas são simples.\n\n**O que dificulta:** parar em 7,5% (B), que é o percentual da frota total. Pelos dados do INEP, a questão mais difícil desta prova de Matemática.\n\n**Dados do INEP:** H5; dificílima (nota equivalente 927, a maior entre as questões 136 a 180).\n\n" + SEM_RES,
        "Use uma frota concreta (por exemplo, 800 carros) e peça que os alunos refaçam em números absolutos: Sul + Norte = 300 carros, transferir 60 carros, e 60 é 20% de 300. A conta com números inteiros ajuda a ver a diferença entre as bases.",
        "Erros de \"base\" em porcentagem são comuns em notícias: \"a inflação subiu 2%\" pode querer dizer 2 pontos percentuais ou 2% do valor anterior. Ler com atenção a base evita interpretações erradas.",
        recp("porcentagem")),
    "180": mc(
        "Os papéis A0, A1, A2, A3 e A4 são feitos assim: uma folha A0 equivale a **duas A1**, uma A1 a **duas A2**, e assim por diante. Em todas, **largura / altura = 1/√2**.\n\nA pergunta: qual é a razão k entre a **altura da A1** e a **altura da A4**?",
        "Ao cortar uma folha ao meio, a **altura da nova folha é a largura da anterior**. Como largura = altura / √2, cada passo divide a altura por **√2**.\n\nDe A1 para A4 são **3 passos** (A1 → A2 → A3 → A4):\n\nk = (√2)³ = √2 × √2 × √2 = 2√2.\n\nResposta **B**.\n\n(Conferindo com medidas reais: A1 tem 841 mm de altura e A4, 297 mm; 841 / 297 ≈ 2,83 ≈ 2√2.)",
        {"A": "3√2 **soma** os fatores (√2 três vezes) em vez de **multiplicar**.",
         "C": "3/√2 não corresponde à aplicação repetida do fator √2.",
         "D": "1/√2 é a razão de **um** passo só, e invertida (largura/altura).",
         "E": "1/(2√2) é o inverso da resposta: seria a altura da A4 dividida pela da A1."},
        "Cada corte ao meio reduz as medidas por **√2** (e a área por 2). **n** passos → fator **(√2)ⁿ**.",
        [rec("iso216", "correta"), rec("tamanho_papel", "dica"), rec("raiz2", "A")],
        [cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Progressão geométrica de razão 1/√2 nas alturas das folhas A"),
         cl(MAT, "Conhecimentos geométricos", "congruência e semelhança de triângulos", "Retângulos semelhantes: razão de semelhança √2")],
        "**Objetivo:** aplicar repetidamente uma razão de semelhança entre retângulos.\n\n**O que facilita:** a figura mostra as divisões.\n\n**O que dificulta:** perceber que a altura da folha menor é a largura da maior e contar os passos (3). Pelos dados do INEP, uma das mais difíceis da prova.\n\n**Dados do INEP:** H16; difícil.\n\n" + SEM_RES,
        "Leve uma folha A4 e uma A3 (ou dobre a A4 ao meio para obter a A5) e meça. Os alunos verificam que a razão altura/largura é sempre ≈ 1,41 e que a A3 tem medidas √2 vezes as da A4.",
        "O padrão ISO 216 é usado em quase todos os países (os EUA e o Canadá são exceções). A A0 tem exatamente 1 m² de área, e o formato √2 permite ampliar ou reduzir cópias sem cortar nada (por exemplo, 141% de A4 para A3).",
        recp("iso216", "tamanho_papel", "raiz2")),
}

salvar(PROVA, F)
