#!/usr/bin/env python3
"""ENEM 2022, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 161 a 170.

A cota de buscas desta sessão acabou antes deste lote; só as URLs já vistas em buscas anteriores
foram usadas. Questões sem resolução específica encontrada foram resolvidas duas vezes (regra 8),
e as contas dos distratores foram refeitas em Python.
"""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_regular_D2_CD7"
MAT = "Matemática"
NUM, GEO, EST, ALG = ("Conhecimentos numéricos", "Conhecimentos geométricos",
                      "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos")
OBJ = "https://curso-objetivo.br/vestibular/resolucao_comentada/enem/2022/2dia/enem2022_2dia.pdf"
ELITE = "https://elitecampinas.com.br/wp-content/uploads/2023/11/enem_2022_dia_2.pdf"
DESCIDX = "https://descomplica.com.br/gabarito-enem/questoes/2022/segundo-dia"
DESC166 = "https://descomplica.com.br/gabarito-enem/questoes/2022/segundo-dia/qual-o-numero-de-ultrapassagens-apos-o-inicio-da-competicao-efetuadas-pelo-veiculo-que-chegou-em-u/"
PE164 = "https://www.preparaenem.com/amp/enem/enem-2022-questao-164-prova-azul.htm"

novo("obj22", "Resolução comentada do 2º dia do ENEM 2022 (Curso Objetivo, PDF; confira a numeração do caderno)", OBJ, "comentario")
novo("elite22", "Resolução do 2º dia do ENEM 2022 (Elite Pré-Vestibular, PDF)", ELITE, "comentario")
novo("desc_idx", "Prova do ENEM 2022, 2º dia: questões comentadas (Descomplica)", DESCIDX, "comentario")
novo("desc166", "Questão 166 comentada (Descomplica)", DESC166, "comentario")
novo("pe164", "Questão 164 do ENEM 2022, prova azul: resolução (Prepara Enem / Sistema Poliedro)", PE164, "comentario")
novo("mesalva_cinem", "Material de cinemática (Me Salva!, PDF)", "https://cdn.mesalva.com/uploads/medium/attachment/bWF0ZXJpYWwtY2luZW1hdGljYS1pdi0yNTAzMjIwMzIwMjRUMTgyMA%3D%3D.pdf", "apostila")

FT = (OBJ, ELITE, DESCIDX)
DUAS = ("\n\n**Observação:** não encontramos nesta pesquisa uma resolução publicada específica desta questão "
        "(só os cadernos de resolução em PDF, sem conferência da numeração); ela foi resolvida duas vezes, "
        "por caminhos diferentes, com o mesmo resultado.")
RECS = [rec("elite22", "correta", "Elite"), rec("obj22", "analise", "Curso Objetivo"), rec("desc_idx", "dica", "Descomplica")]

F = {
    "161": mc(
        "A planta de uma casa, em **escala 1 : 50**, tem uma varanda em forma de **L**. Medidas no desenho: largura total **16 cm**, faixa de cima com **5 cm** de altura; faixa da esquerda com **4 cm** de largura; altura total **18,4 cm**.\n\nA pergunta: qual é a área real da varanda, em m²?",
        "**1. Área no desenho** (dividindo o L em dois retângulos):\n- faixa de cima: 16 × 5 = 80 cm²;\n- faixa da esquerda, abaixo dela: 4 × (18,4 − 5) = 4 × 13,4 = 53,6 cm².\nTotal: **133,6 cm²**.\n\n**2. Escala:** 1 cm no desenho = 50 cm = **0,5 m** real. Em área, 1 cm² do desenho = 0,5 × 0,5 = **0,25 m²**.\n\n**3. Área real:** 133,6 × 0,25 = **33,4 m²**. Resposta **A**.\n\n(Outro caminho: medidas reais 8 m × 2,5 m = 20 m² e 2 m × 6,7 m = 13,4 m²; soma 33,4 m².)",
        {"B": "66,80 = 133,6 × 0,5: aplica a escala **linear** (0,5 m por cm) à área, sem elevar ao quadrado.",
         "C": "89,24 não corresponde a nenhuma conta que identificamos com as medidas do desenho.",
         "D": "133,60 é a área **do desenho** (em cm²) lida como se fosse em m², sem aplicar a escala.",
         "E": "534,40 = 133,6 × 4: **divide** por 0,25 em vez de multiplicar (inverte a escala da área)."},
        "Escala de comprimento 1 : k → escala de área 1 : k². Ou converta cada medida para metros **antes** de multiplicar.",
        RECS,
        [cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Escala 1:50 aplicada à área (fator 0,25 m² por cm²)"),
         cl(MAT, GEO, "comprimentos, áreas e volumes", "Área de figura em L por decomposição em retângulos")],
        "**Objetivo:** calcular uma área real a partir de uma planta em escala.\n\n**O que facilita:** o L se divide em dois retângulos.\n\n**O que dificulta:** lembrar que a escala de área é o quadrado da escala linear (B, conferida) e não contar duas vezes o canto do L." + DUAS + "\n\n**Dados do INEP:** H11 (utilizar a noção de escalas na leitura de representação de situação do cotidiano); difícil.",
        "Peça que os alunos convertam primeiro cada medida para metros e só depois calculem a área. Compare com o caminho \"área do desenho × 0,25\". Depois deixe que meçam um cômodo da escola e façam a planta em escala.",
        "Plantas baixas em escala são exigidas para aprovação de reformas nas prefeituras; arquitetos e engenheiros usam escalas como 1:50 e 1:100.",
        recp("elite22", "obj22"),
        FT),
    "162": mc(
        "Uma loja tem meta de **R$ 77 000** num mês de 30 dias. Vendas por período de 10 dias (gráfico):\n- **adulto:** 18 000 (dias 1–10) e 15 000 (dias 11–20);\n- **infantil:** 8 000 (dias 1–10) e 7 000 (dias 11–20).\n\nA queda segue **linear** e se mantém nos últimos 10 dias.\n\nA pergunta: quanto faltará para a meta no fim do mês?",
        "**1. Tendência linear:** o adulto cai 3 000 a cada 10 dias → dias 21–30: **12 000**; o infantil cai 1 000 → **6 000**.\n\n**2. Total do mês:** (18 000 + 8 000) + (15 000 + 7 000) + (12 000 + 6 000) = 26 000 + 22 000 + 18 000 = **66 000**.\n\n**3. Falta:** 77 000 − 66 000 = **11 000**. Resposta **C**.\n\n(Outro caminho: o total por período cai 4 000 a cada 10 dias: 26, 22, 18 mil; soma 66 mil.)",
        {"A": "5 000 não corresponde a uma conta que identificamos com os dados do gráfico.",
         "B": "7 000 sai de supor que os últimos 10 dias repetem os do meio (22 000), sem continuar a queda: 77 000 − 70 000.",
         "D": "18 000 é o valor vendido nos **últimos 10 dias**, não o que falta para a meta.",
         "E": "29 000 é o que falta considerando só os **20 primeiros dias** (77 000 − 48 000)."},
        "\"Tendência linear\": a variação a cada período é **constante**. Projete o próximo valor somando essa mesma variação.",
        RECS,
        [cl(MAT, ALG, "gráficos e funções", "Extrapolação linear de vendas por setor"),
         cl(MAT, NUM, "sequências e progressões", "Valores em progressão aritmética (queda constante)")],
        "**Objetivo:** ler um gráfico, extrapolar uma tendência linear e comparar com uma meta.\n\n**O que facilita:** os valores são redondos e a queda é constante.\n\n**O que dificulta:** lembrar de somar os três períodos e não parar no valor do último (D) ou nos 20 primeiros dias (E)." + DUAS + "\n\n**Dados do INEP:** H24 (utilizar informações expressas em gráficos ou tabelas para fazer inferências); fácil.",
        "Peça aos alunos que desenhem o gráfico completo até o dia 30 e calculem o total por setor. Discuta se a hipótese \"linear\" é realista para vendas no comércio.",
        "Comércio varejista acompanha metas mensais com painéis de vendas e projeções; datas como Dia das Crianças e Natal quebram tendências lineares.",
        recp("elite22", "obj22"),
        FT),
    "163": mc(
        "Uma universidade tem **60 mestres** (R$ 8 000) e **40 doutores** (R$ 12 000). Os mestres terão **25% de aumento**. O salário **médio** de todos não pode passar de **R$ 12 240**.\n\nA pergunta: qual é o aumento máximo, em %, para os doutores?",
        "**1. Folha máxima:** 100 professores × 12 240 = **R$ 1 224 000**.\n\n**2. Folha dos mestres com aumento:** 60 × 8 000 × 1,25 = **R$ 600 000**.\n\n**3. Sobra para os doutores:** 1 224 000 − 600 000 = **R$ 624 000** → 624 000 ÷ 40 = **R$ 15 600** por doutor.\n\n**4. Aumento:** 15 600 ÷ 12 000 = 1,30 → **30%**. Resposta **D**.\n\n(Conferindo pela média ponderada: (60 × 10 000 + 40 × 15 600) ÷ 100 = 12 240.)",
        {"A": "14,4% sai de **trocar as quantidades** (40 mestres e 60 doutores): 40 × 10 000 = 400 000; sobram 1 224 000 − 400 000 = 824 000 para 60 doutores, ou cerca de R$ 13 733 cada, um aumento de cerca de 14,4% sobre 12 000.",
         "B": "20,7% sai de fazer a **média simples** dos dois salários, como se houvesse tantos mestres quanto doutores: (10 000 + 12 000 × (1 + x)) ÷ 2 = 12 240 → x ≈ 20,7%.",
         "C": "22,0% não corresponde a uma conta que identificamos; o valor mais próximo que achamos é 22,4% (12 240 ÷ 10 000), que não tem relação com o reajuste dos doutores.",
         "E": "37,5% = 25% × 1,5: \"escala\" o aumento dos mestres pela razão entre os salários; não respeita o limite da média."},
        "Média ponderada: (soma de todos os salários) ÷ (número de pessoas). Use o limite da média para achar o **total** disponível.",
        RECS,
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Média ponderada de salários com limite máximo"),
         cl(MAT, NUM, "porcentagem e juros", "Reajuste percentual máximo dos doutores")],
        "**Objetivo:** usar média ponderada e porcentagem para achar um reajuste máximo.\n\n**O que facilita:** os números são redondos.\n\n**O que dificulta:** usar média ponderada (não simples, que leva a B, conferida) e montar a conta \"de trás para frente\"." + DUAS + "\n\n**Dados do INEP:** H30 (avaliar propostas de intervenção na realidade utilizando conhecimentos de estatística e probabilidade); difícil.",
        "Monte com a turma uma planilha: número de professores, salário, aumento, nova folha. Mude o percentual dos doutores até a média chegar a 12 240.",
        "Planos de carreira de universidades e redes de ensino definem salários por titulação; reajustes dependem do orçamento disponível, como nesta questão.",
        recp("elite22", "obj22"),
        FT),
    "164": mc(
        "Um borrifador automático libera sempre a mesma quantidade de inseticida. O frasco tem **360 mL** e dura **60 dias** com o aparelho ligado direto, disparando **a cada 48 minutos**.\n\nA pergunta: quantos mL saem em cada disparo?",
        "**1. Minutos em 60 dias:** 60 × 24 × 60 = **86 400 min**.\n\n**2. Número de disparos:** 86 400 ÷ 48 = **1 800**.\n\n**3. Por disparo:** 360 ÷ 1 800 = **0,2 mL**. Resposta **B**.\n\n(Outro caminho: por dia são 1 440 ÷ 48 = 30 disparos e 360 ÷ 60 = 6 mL por dia; 6 ÷ 30 = 0,2 mL.)",
        {"A": "0,125 = 360 ÷ (60 × 48): multiplica dias por 48 como se houvesse 48 disparos por dia.",
         "C": "4,8 mL (24 vezes o valor correto) sai de **esquecer de converter dias em horas**, tratando os 60 dias como 60 horas: 48 min = 0,8 h, então 60 ÷ 0,8 = 75 disparos e 360 ÷ 75 = 4,8 mL.",
         "D": "6,000 mL é o consumo **por dia** (360 ÷ 60), não por disparo.",
         "E": "12,000 = 360 ÷ 30: divide o frasco pelo número de disparos de **um** dia, esquecendo que o frasco dura 60 dias."},
        "Converta tudo para a **mesma unidade** (minutos) antes de dividir: total de tempo ÷ intervalo = número de disparos.",
        [rec("pe164", "correta", "Prepara Enem / Sistema Poliedro"), rec("elite22", "analise", "Elite")],
        [cl(MAT, NUM, "razões e proporções", "Quantidade por disparo: total ÷ número de acionamentos"),
         cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Conversão de dias em minutos")],
        "**Objetivo:** converter unidades de tempo e dividir uma quantidade por um número de eventos.\n\n**O que facilita:** as contas são exatas.\n\n**O que dificulta:** a conversão dias → minutos; parar no consumo diário leva a D (conferido).\n\n**Dados do INEP:** H12 (resolver situação-problema que envolva medidas de grandezas); mediana.",
        "Leve a embalagem de um difusor automático e peça aos alunos que confiram, com as informações do rótulo, a quantidade liberada por disparo.",
        "Fabricantes informam a duração dos refis de difusores automáticos com base no intervalo entre disparos, exatamente como nesta questão.",
        recp("pe164", "elite22"),
        (PE164,) + FT),
    "165": mc(
        "No planeta Z, **1 dia** dura **73 dias terrestres** e **2 anos de Z** equivalem a **1 ano terrestre** (365 dias terrestres).\n\nA pergunta: quantos dias de Z tem um ano de Z?",
        "**1. Ano de Z em dias terrestres:** metade de 365 = **182,5 dias terrestres**.\n\n**2. Em dias de Z:** 182,5 ÷ 73 = **2,5 dias de Z**. Resposta **A**.\n\n(Outro caminho: 1 ano terrestre = 365 ÷ 73 = 5 dias de Z; como cabem 2 anos de Z num ano terrestre, cada ano de Z tem 5 ÷ 2 = 2,5 dias de Z.)",
        {"B": "10,0 = 730 ÷ 73: usa **dois anos terrestres** (730 dias) em vez de meio ano terrestre.",
         "C": "730,0 = 2 × 365: dobra o ano terrestre e não converte para dias de Z.",
         "D": "13 322,5 = 182,5 × 73: **multiplica** pela duração do dia de Z em vez de dividir.",
         "E": "53 290,0 = 730 × 73: dobra o ano em vez de dividir e ainda multiplica por 73."},
        "Converta tudo para uma unidade comum (dias terrestres) e depois divida pela duração do dia de Z.",
        RECS,
        [cl(MAT, NUM, "razões e proporções", "Conversão entre unidades de tempo de dois planetas"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Divisão com resultado decimal")],
        "**Objetivo:** fazer conversões de unidades encadeadas.\n\n**O que facilita:** 365 ÷ 73 = 5, número exato.\n\n**O que dificulta:** \"2 anos de Z = 1 ano terrestre\" leva muitos a dobrar em vez de dividir (B, C, E conferidas)." + DUAS + "\n\n**Dados do INEP:** H10 (identificar relações entre grandezas e unidades de medida); difícil.",
        "Use Vênus como exemplo real: o dia de Vênus (cerca de 243 dias terrestres) é mais longo que o seu ano (cerca de 225 dias terrestres). Peça aos alunos que calculem quantos dias venusianos tem um ano venusiano.",
        "Missões a Marte usam o \"sol\" (dia marciano, cerca de 24 h 40 min) para planejar as atividades dos robôs na superfície.",
        recp("elite22", "obj22"),
        FT),
    "166": mc(
        "Cinco carros largam juntos numa pista de 100 m. O gráfico mostra a distância de cada um em função do tempo. **Ultrapassagem** é quando um carro que está **atrás** passa **à frente** de outro.\n\nA pergunta: quantas ultrapassagens fez o carro que **chegou em último**?",
        "O último a chegar aos 100 m é o da **reta** (velocidade constante, chega aos 15 s).\n\nOlhe a reta desde a largada: ela começa **abaixo** das duas curvas que sobem rápido no início (o carro está atrás delas o tempo todo) e **acima** das duas curvas que começam devagar (está à frente delas). Depois, essas duas curvas **cruzam a reta por baixo**: são elas que **ultrapassam** o carro da reta, não o contrário.\n\nO carro da reta nunca passa à frente de ninguém que estava à sua frente. Ultrapassagens feitas por ele: **0**. Resposta **A**.",
        {"B": "1 não corresponde a nenhuma leitura que identificamos: a reta não cruza por cima nenhuma curva que estivesse à frente dela.",
         "C": "2 é o número de vezes em que o carro da reta **foi ultrapassado** (pelas duas curvas que começam devagar). A pergunta é sobre as ultrapassagens que ele **fez**.",
         "D": "3 não corresponde a nenhuma contagem que identificamos no gráfico para esse carro.",
         "E": "4 é o número de **outros carros**; o carro da reta não passou nenhum deles."},
        "Em gráfico posição × tempo, quem está **mais alto** está **à frente**. Um cruzamento é ultrapassagem **de quem vinha por baixo**.",
        [rec("desc166", "correta", "Descomplica"), rec("elite22", "analise", "Elite"), rec("mesalva_cinem", "dica")],
        [cl(MAT, ALG, "gráficos e funções", "Gráficos posição × tempo: cruzamentos como ultrapassagens"),
         cl(MAT, EST, "representação e análise de dados", "Leitura comparativa de várias curvas")],
        "**Objetivo:** interpretar cruzamentos de curvas num gráfico posição × tempo.\n\n**O que facilita:** identificar o último carro (a reta que chega aos 15 s).\n\n**O que dificulta:** distinguir \"ultrapassar\" de \"ser ultrapassado\" (C); ver qual curva vem de baixo em cada cruzamento.\n\n**Dados do INEP:** H20 (interpretar gráfico cartesiano que represente relações entre grandezas); mediana.",
        "Projete o gráfico e peça a cinco alunos que \"corram\" (andando) seguindo cada curva, parando a cada segundo. A turma conta as ultrapassagens de cada um.",
        "Sistemas de cronometragem da Fórmula 1 registram as ultrapassagens comparando as posições dos carros ao longo do tempo, a mesma ideia do gráfico.",
        recp("desc166", "mesalva_cinem"),
        (DESC166,) + FT),
    "167": mc(
        "Geladeira: **R$ 1 000** na promoção (só em dinheiro). O preço normal é **10% maior**. No cartão da loja, há **2% de desconto sobre o preço normal**. A cliente calculou que pagaria o preço promocional **mais 8%** (pensando: +10% − 2% = +8%).\n\nA pergunta: comparado ao cálculo da cliente, o valor da loja foi quanto?",
        "**Loja:** preço normal = 1 000 × 1,10 = 1 100; com 2% de desconto: 1 100 × 0,98 = **R$ 1 078**.\n\n**Cliente:** 1 000 × 1,08 = **R$ 1 080**.\n\nDiferença: 1 080 − 1 078 = **R$ 2** a menos na loja. Resposta **A**.\n\nO erro da cliente: os 2% incidem sobre **1 100**, não sobre 1 000. Por isso o desconto foi de R$ 22, não de R$ 20.",
        {"B": "R$ 100 é a diferença entre o preço normal (1 100) e o promocional (1 000), não entre os dois cálculos.",
         "C": "R$ 200 não corresponde a uma conta que identificamos com esses dados.",
         "D": "R$ 42 não corresponde a uma conta que identificamos; além disso, o valor da loja é **menor**, não maior.",
         "E": "R$ 80 é a diferença entre o cálculo da cliente (1 080) e o preço promocional (1 000), e o sentido está invertido: a loja cobrou menos que o cálculo dela."},
        "Porcentagens sucessivas se **multiplicam** (1,10 × 0,98 = 1,078), não se somam (+10% − 2% ≠ +8%).",
        RECS,
        [cl(MAT, NUM, "porcentagem e juros", "Aumento e desconto sucessivos: fator 1,10 × 0,98"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação entre dois valores calculados")],
        "**Objetivo:** perceber que variações percentuais sucessivas se multiplicam.\n\n**O que facilita:** os números são simples.\n\n**O que dificulta:** a diferença é pequena (R$ 2), e o raciocínio da cliente (somar porcentagens) parece correto." + DUAS + "\n\n**Dados do INEP:** H4 (avaliar a razoabilidade de um resultado numérico na construção de argumentos sobre afirmações quantitativas); mediana.",
        "Pergunte: um produto sobe 50% e depois cai 50%. Voltou ao preço inicial? Depois de calcular (cai para 75%), aplique à geladeira.",
        "Promoções com \"preço normal\", \"preço à vista\" e \"desconto no cartão da loja\" são comuns no varejo; o Código de Defesa do Consumidor exige informação clara do preço final.",
        recp("elite22", "obj22"),
        FT),
    "168": mc(
        "Um carro vai de **P a Q** numa malha de ruas (figura). O caminho destacado deve ser descrito cruzamento a cruzamento com **E** (vire à esquerda), **F** (siga em frente) e **D** (vire à direita), **em relação ao sentido em que o carro anda**. O carro sai de P **para cima**.\n\nA pergunta: qual sequência descreve o caminho?",
        "Siga o caminho, sempre do ponto de vista do motorista:\n1. Indo para cima, vira para a direita (leste): **D**.\n2. Passa um cruzamento seguindo para o leste: **F**.\n3. Vira para cima (norte): **E**.\n4. Passa um cruzamento seguindo para cima: **F**.\n5. Vira para o leste: **D**.\n6. Vira para baixo (sul): **D**.\n7. Indo para baixo, vira para o leste: **E**.\n8. Indo para o leste, vira para cima: **E**.\n9. e 10. Passa dois cruzamentos seguindo para cima: **F F**.\n11. Vira para o leste, rumo a Q: **D**.\n\nSequência: **D F E F D D E E F F D**. Resposta **C**.",
        {"A": "D D E F D D E E F F D troca o 2º movimento: no primeiro cruzamento depois da curva o carro **segue em frente** (F), não vira à direita.",
         "B": "D F E F D D D E F F D troca o 7º movimento: indo para baixo (sul), virar para o leste é virar à **esquerda** do motorista, não à direita.",
         "D": "E F D F E E D D F F E é a sequência **espelhada** (troca todas as esquerdas por direitas): é o que acontece ao olhar o mapa sem se colocar no lugar do motorista.",
         "E": "E F D F E E E D F F E também troca esquerda e direita em quase todo o caminho, e ainda erra o 7º movimento."},
        "Direita e esquerda dependem de **para onde o carro está indo**. Indo para baixo no mapa, a direita do motorista é a esquerda do mapa. Gire o papel se ajudar.",
        RECS,
        [cl(MAT, GEO, "posições de retas", "Orientação relativa (esquerda, direita, em frente) num mapa de ruas"),
         cl(MAT, "Conhecimentos algébricos/geométricos", "plano cartesiano", "Trajeto em malha quadriculada")],
        "**Objetivo:** descrever um caminho usando referências relativas ao movimento.\n\n**O que facilita:** o caminho está destacado.\n\n**O que dificulta:** os trechos em que o carro anda para baixo, quando esquerda e direita do motorista se invertem em relação ao mapa (B)." + DUAS + "\n\n**Dados do INEP:** H6 (interpretar a localização e a movimentação de pessoas/objetos no espaço tridimensional e sua representação no espaço bidimensional); fácil.",
        "Faça os alunos \"dirigirem\" o caminho com um carrinho ou com o dedo sobre a folha, girando o papel para ficar sempre de frente para o movimento. Depois troquem: um descreve com letras, o outro desenha.",
        "Aplicativos de navegação dão instruções como \"vire à direita\" sempre em relação ao sentido do carro, convertendo a rota do mapa para o ponto de vista do motorista.",
        recp("elite22", "obj22"),
        FT),
    "169": mc(
        "Cinco modelos de caixa-d'água cilíndrica. O modelo I tem profundidade **P** e área da base **A_b**. Os outros:\n- **II:** dobro da profundidade e metade da **área** da base;\n- **III:** dobro da profundidade e metade do **raio**;\n- **IV:** metade da profundidade e dobro da **área** da base;\n- **V:** metade da profundidade e dobro do **raio**.\n\nA pergunta: qual tem o maior volume?",
        "Volume do cilindro = área da base × profundidade. Lembre: área da base = π·r², então mudar o **raio** muda a área ao **quadrado**.\n- I: A_b · P = **V**.\n- II: (A_b/2) · 2P = **V**.\n- III: raio pela metade → área A_b/4; (A_b/4) · 2P = **V/2**.\n- IV: 2A_b · (P/2) = **V**.\n- V: raio dobrado → área 4A_b; 4A_b · (P/2) = **2V**.\n\nO maior é o **V**. Resposta **E**.",
        {"A": "O modelo I tem volume V; o V tem o dobro.",
         "B": "O modelo II tem volume igual ao I: dobrar a profundidade compensa exatamente a metade da área.",
         "C": "O modelo III tem só **metade** do volume do I: a metade do raio reduz a área a um quarto.",
         "D": "O modelo IV também tem volume igual ao I. Ele atrai quem trata \"dobro do raio\" e \"dobro da área\" como a mesma coisa."},
        "Dobrar o **raio** quadruplica a área da base; dobrar a **área** só dobra. Leia com atenção qual medida muda.",
        RECS,
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Volume do cilindro: efeito de mudar raio, área da base e altura"),
         cl(MAT, NUM, "relações de dependência entre grandezas", "Área proporcional ao quadrado do raio")],
        "**Objetivo:** comparar volumes de cilindros a partir de variações nas dimensões.\n\n**O que facilita:** não é preciso usar números.\n\n**O que dificulta:** distinguir variação do **raio** (efeito ao quadrado) de variação da **área**; II e IV dão o mesmo volume do I." + DUAS + "\n\n**Dados do INEP:** H9 (utilizar conhecimentos geométricos de espaço e forma na seleção de argumentos propostos como solução de problemas do cotidiano); mediana.",
        "Use copos cilíndricos de diâmetros diferentes e uma jarra com água: os alunos preveem e depois medem quantas vezes cabe o conteúdo de um no outro. Ligue à escolha de caixas-d'água pela capacidade em litros.",
        "Caixas-d'água residenciais são vendidas pela capacidade (500 L, 1 000 L); em regiões com falta d'água, programas como o das cisternas no semiárido dimensionam reservatórios pelo volume necessário.",
        recp("elite22", "obj22"),
        FT),
    "170": mc(
        "Dois gráficos mostram, para o mesmo imóvel, o **aluguel mensal** e o **valor de mercado** em vários anos:\n\n| ano | 2005 | 2007 | 2009 | 2011 | 2013 |\n|---|---|---|---|---|---|\n| aluguel (R$) | 630 | 960 | 1 350 | 1 800 | 3 240 |\n| valor (mil R$) | 90 | 120 | 270 | 450 | 540 |\n\n**Rentabilidade** = aluguel mensal ÷ valor do imóvel.\n\nA pergunta: em que ano a rentabilidade foi maior?",
        "Calcule a razão em cada ano:\n- 2005: 630 ÷ 90 000 = **0,7%**\n- 2007: 960 ÷ 120 000 = **0,8%**\n- 2009: 1 350 ÷ 270 000 = **0,5%**\n- 2011: 1 800 ÷ 450 000 = **0,4%**\n- 2013: 3 240 ÷ 540 000 = **0,6%**\n\nA maior é a de **2007**. Resposta **B**.",
        {"A": "Em 2005, 0,7%: alta, mas menor que a de 2007. Atrai quem acha que o imóvel mais barato rende mais.",
         "C": "Em 2009, 0,5%: o valor do imóvel mais que dobrou, e o aluguel não acompanhou.",
         "D": "Em 2011, 0,4%: a menor rentabilidade do período.",
         "E": "Em 2013 o **aluguel** é o maior, mas o imóvel também vale muito mais: 0,6%. É a escolha de quem olha só o gráfico do aluguel."},
        "Rentabilidade é uma **razão**: o maior aluguel não garante a maior rentabilidade. Calcule a divisão ano a ano.",
        RECS,
        [cl(MAT, NUM, "razões e proporções", "Rentabilidade do aluguel: razão entre aluguel e valor do imóvel"),
         cl(MAT, EST, "representação e análise de dados", "Comparação de dados de dois gráficos de barras")],
        "**Objetivo:** comparar razões calculadas a partir de dois gráficos.\n\n**O que facilita:** as divisões são exatas.\n\n**O que dificulta:** lembrar que o valor do imóvel está em **milhares** de reais e resistir a escolher o maior aluguel (E)." + DUAS + "\n\n**Dados do INEP:** H26 (analisar informações expressas em gráficos ou tabelas como recurso para a construção de argumentos); fácil.",
        "Peça aos alunos que pesquisem o aluguel e o preço de venda de um imóvel na sua cidade e calculem a rentabilidade mensal. Compare com a rentabilidade da poupança.",
        "Índices como o FipeZap acompanham preços de venda e de aluguel de imóveis nas capitais e calculam a rentabilidade do aluguel, usada para comparar com outros investimentos.",
        recp("elite22", "obj22"),
        FT),
}

salvar(PROVA, F)
