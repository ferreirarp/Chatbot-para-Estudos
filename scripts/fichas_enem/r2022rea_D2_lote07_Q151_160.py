#!/usr/bin/env python3
"""ENEM 2022, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 151 a 160.

A cota de buscas da sessão acabou antes deste lote: só entram links que já tinham
aparecido em buscas anteriores (página de listagem da Plataforma Assaad, a página da
Q157 e páginas temáticas do Projeto Agatha). Cada questão foi resolvida duas vezes,
por caminhos diferentes, como pede a regra 8 de docs/comentarios_enem.md.
"""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_reaplicacao_D2_CD7"
MAT = "Matemática"
NUM, GEO, EST, ALG, AG = ("Conhecimentos numéricos", "Conhecimentos geométricos",
                          "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos",
                          "Conhecimentos algébricos/geométricos")
CAT = "https://plataformaassaad.com.br/category/questoes/enem-2022-ppl/"
A157 = "https://plataformaassaad.com.br/?p=20211"
SEM = ("\n\n**Fontes:** não localizamos nesta sessão uma resolução publicada desta questão específica; "
       "ela foi resolvida duas vezes, por caminhos diferentes, e as contas dos distratores foram conferidas em Python.")

novo("ass_cat", "Questões do ENEM 2022 PPL resolvidas, lista por questão (Plataforma Assaad)", CAT, "comentario")
novo("ass157", "Questão 157 do ENEM 2022 PPL, dia 2: resolução comentada (Plataforma Assaad)", A157, "comentario")
novo("ag_desconto", "Porcentagem e desconto: questões do ENEM (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/matematica-3/matematica-financeira/desconto.php", "comentario")
novo("ag_prismas", "Prismas: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/espacial/prismas.php", "comentario")
novo("ag_cil", "Cilindros: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/espacial/cilindros.php", "comentario")
novo("ag_espacial", "Geometria espacial: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/simulados/geometria-espacial.php", "comentario")
novo("tm_mu", "Exercícios sobre movimento uniforme, com respostas comentadas (Toda Matéria)", "https://www.todamateria.com.br/movimento-uniforme-exercicios/", "artigo")


F = {
    "151": mc(
        "Um investidor comprou ações a R$ 20 na semana de 3 de maio. Os preços semanais foram: 20, 25, 20, 35 e 45 (até 6 de junho). Ele vendeu em 7 de junho pela **média entre a primeira e a última semana** do quadro. Suponha que o preço da semana de 7 de junho tenha sido **30% maior que a média das cinco semanas**.\n\nA pergunta: quanto ele teria ganho a mais, por ação, se tivesse vendido pelo preço dessa semana?",
        "**1. Quanto ele recebeu:** (20 + 45) ÷ 2 = **R$ 32,50**.\n\n**2. Média das cinco semanas:** (20 + 25 + 20 + 35 + 45) ÷ 5 = 145 ÷ 5 = **R$ 29,00**.\n\n**3. Preço da semana de 7 de junho:** 29 × 1,30 = **R$ 37,70**.\n\n**4. Diferença:** 37,70 − 32,50 = **R$ 5,20**. Resposta **B**.",
        {"A": "Não identificamos um erro comum que leve a R$ 4,55.",
         "C": "9,75 = 30% de 32,50: aplica os 30% sobre o preço de venda em vez de sobre a média das cinco semanas.",
         "D": "16,25 é metade de 32,50; não identificamos um raciocínio comum que leve a esse valor.",
         "E": "26,00 = 1,3 × 20: aplica os 30% sobre o preço da primeira semana. O mesmo valor sai de aplicar os 30% sobre o preço da última semana e descontar o que recebeu: 1,3 × 45 − 32,50 = 26,00."},
        "Separe as **duas médias** da questão: a do preço de venda (primeira e última semanas) e a das cinco semanas (base dos 30%).",
        [rec("ass_cat", "analise", "Plataforma Assaad"), rec("ag_desconto", "dica", "Projeto Agatha Edu")],
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Média aritmética de preços semanais"),
         cl(MAT, NUM, "porcentagem e juros", "Acréscimo de 30% sobre uma média")],
        "**Objetivo:** calcular médias e aplicar um acréscimo percentual a partir de uma tabela.\n\n**O que facilita:** os números são pequenos.\n\n**O que dificulta:** o enunciado longo, com duas médias diferentes; C e E aplicam os 30% sobre a base errada (contas conferidas). A e D não têm origem clara." + SEM + " Caminho 2: 1,3 × 29 − 32,5 = 37,7 − 32,5 = 5,2.\n\n**Dados do INEP:** H24 (utilizar informações expressas em gráficos ou tabelas para fazer inferências); dificuldade mediana.",
        "Use cotações reais de uma ação durante algumas semanas e peça que os alunos calculem médias e variações percentuais. Discuta por que \"comprar na baixa e vender na alta\" é difícil na prática.",
        "Plataformas de investimento mostram médias móveis de preços justamente para suavizar as oscilações semanais, como nesta questão.",
        recp("ag_desconto"),
        (CAT,)),
    "152": mc(
        "Numa amostra de **400** aquecedores com defeito, a tabela mostra em quantos meses cada um quebrou: 1 mês (5), 3 meses (7), 5 meses (38), 6 meses (12), 9 meses (102), 12 meses (24), 15 meses (90), 18 meses (110), 20 meses (2), 24 meses (10). A empresa quer dar garantia, mas **não quer trocar mais de 3%** dos aparelhos.\n\nA pergunta: qual deve ser o tempo de garantia?",
        "**1. Limite de trocas:** 3% de 400 = **12 aparelhos**.\n\n**2. Quantos quebram dentro de cada garantia (acumulado):**\n- até 1 mês: 5;\n- até 3 meses: 5 + 7 = **12** (exatamente 3%);\n- até 5 meses: 12 + 38 = 50 (12,5%): passa do limite.\n\nA maior garantia entre as alternativas que respeita o limite é **3 meses**. Resposta **A**.",
        {"B": "6 meses aparece porque a linha \"06\" da tabela tem 12 defeitos (= 3%). Mas a garantia de 6 meses cobre **todos** os defeitos até 6 meses: 5 + 7 + 38 + 12 = 62 (15,5%).",
         "C": "Com 12 meses de garantia, seriam trocados 188 aparelhos (47%), muito acima de 3%.",
         "D": "20 meses parece vir da leitura de trás para frente: os defeitos **depois** de 18 meses são 2 + 10 = 12 (3%). Mas a garantia cobre os que quebram **antes** do prazo.",
         "E": "24 meses cobriria todos os 400 defeitos da amostra (100%)."},
        "Garantia de x meses = trocar **todos** os que quebram até x meses. Some a coluna de cima para baixo (frequência acumulada).",
        [rec("ass_cat", "analise", "Plataforma Assaad")],
        [cl(MAT, EST, "representação e análise de dados", "Frequência acumulada em tabela de durabilidade"),
         cl(MAT, NUM, "porcentagem e juros", "3% de uma amostra como limite")],
        "**Objetivo:** usar frequência acumulada para tomar uma decisão.\n\n**O que facilita:** os números da tabela são inteiros e o total é dado.\n\n**O que dificulta:** a armadilha de olhar uma linha isolada (B) em vez de acumular." + SEM + " Caminho 2: testando cada alternativa, só a de 3 meses fica com 12 ou menos trocas (12, 62, 188, 390 e 400 trocas, respectivamente).\n\n**Dados do INEP:** H26 (analisar informações expressas em gráficos ou tabelas como recurso para a construção de argumentos); dificuldade mediana.",
        "Peça que os alunos acrescentem uma coluna de frequência acumulada e outra de porcentagem acumulada. Depois perguntem qual garantia a empresa daria se aceitasse trocar até 15%.",
        "O Código de Defesa do Consumidor garante prazo legal de 90 dias para reclamar de defeitos em bens duráveis, além da garantia oferecida pelo fabricante.",
        recp("ass_cat"),
        (CAT,)),
    "153": mc(
        "O gráfico mostra distância (km) × tempo (min) de carros que pararam em três semáforos. Os trechos **horizontais** (distância parada) acontecem entre 2 e 4 min (a 4 km), entre 8 e 10 min (a 8 km) e entre 16 e 18 min (a 10 km).\n\nA pergunta: a que distância do ponto de partida estão os semáforos S₁, S₂ e S₃?",
        "Quando o carro está parado no semáforo, o **tempo passa e a distância não muda**: no gráfico, isso é um trecho **horizontal**. Basta ler a altura (distância) de cada trecho horizontal:\n- S₁: 4 km (de 2 a 4 min);\n- S₂: 8 km (de 8 a 10 min);\n- S₃: 10 km (de 16 a 18 min).\n\nResposta: 4, 8 e 10, **D**.",
        {"A": "Não identificamos uma leitura do gráfico que leve a 2, 6 e 8.",
         "B": "2, 8 e 16 são os **instantes (em minutos)** em que os carros chegam aos semáforos, lidos no eixo do tempo.",
         "C": "4, 4 e 2 são as distâncias **entre** semáforos consecutivos (4 − 0, 8 − 4, 10 − 8), não do ponto de partida.",
         "E": "4, 10 e 18 são os instantes (em minutos) em que os carros **saem** dos semáforos."},
        "Parado = **trecho horizontal** no gráfico distância × tempo. A resposta está no **eixo vertical**.",
        [rec("tm_mu", "dica"), rec("ass_cat", "analise", "Plataforma Assaad")],
        [cl(MAT, ALG, "gráficos e funções", "Leitura de gráfico distância × tempo com trechos constantes")],
        "**Objetivo:** interpretar trechos constantes num gráfico de função.\n\n**O que facilita:** a grade do gráfico deixa os valores claros.\n\n**O que dificulta:** confundir os eixos (B, E) ou calcular distâncias entre semáforos (C)." + SEM + " Caminho 2: os carros param quando a velocidade (inclinação) é zero; as inclinações nulas ocorrem em 4, 8 e 10 km.\n\n**Dados do INEP:** H20 (interpretar gráfico cartesiano que represente relações entre grandezas); fácil.",
        "Peça que os alunos calculem a velocidade (em km/min e km/h) em cada trecho inclinado e identifiquem o trecho mais rápido. Depois desenhem o gráfico de uma ida à escola com paradas.",
        "Sistemas de semáforos sincronizados (\"onda verde\") tentam reduzir esses trechos parados, diminuindo o tempo de viagem e o consumo de combustível.",
        recp("tm_mu"),
        (CAT,)),
    "154": mc(
        "Na bandeira **verde**, o kWh custa **R$ 0,42**. Na bandeira **vermelha patamar 2**, há acréscimo de **R$ 0,06** por kWh. Um consumidor quer que a próxima conta **não passe** do valor que pagava na bandeira verde.\n\nA pergunta: qual a redução mínima de consumo, em porcentagem?",
        "**1. Nova tarifa:** 0,42 + 0,06 = **R$ 0,48** por kWh.\n\n**2. Condição:** com consumo antigo C, pagava 0,42·C. Com o novo consumo C', quer 0,48·C' ≤ 0,42·C → C' ≤ (0,42/0,48)·C = **0,875·C**.\n\n**3. Redução:** 1 − 0,875 = 0,125 = **12,5%**. Resposta **B**.",
        {"A": "6,0% trata o acréscimo de R$ 0,06 como se fosse 6%; ele é um valor em reais, que precisa ser comparado com a tarifa.",
         "C": "14,3% ≈ 0,06 ÷ 0,42: é o **aumento** percentual da tarifa. Reduzir o consumo em 14,3% faria a conta ficar **abaixo** do necessário; a redução mínima se calcula sobre a nova tarifa.",
         "D": "16,6% ≈ 1/6; não identificamos um erro comum com os dados do enunciado que leve a esse valor.",
         "E": "87,5% é a fração do consumo que **pode ser mantida** (0,42/0,48), não a redução."},
        "Aumento de x% **não** se desfaz com redução de x%. Calcule a fração que pode ser mantida (antigo ÷ novo) e subtraia de 1.",
        [rec("ag_desconto", "dica", "Projeto Agatha Edu"), rec("ass_cat", "analise", "Plataforma Assaad")],
        [cl(MAT, NUM, "porcentagem e juros", "Redução percentual que compensa um aumento de tarifa"),
         cl(MAT, NUM, "relações de dependência entre grandezas", "Conta = tarifa × consumo")],
        "**Objetivo:** calcular a redução percentual que compensa um aumento de preço.\n\n**O que facilita:** a conta final é uma divisão.\n\n**O que dificulta:** a assimetria entre aumento (14,3%, C) e redução (12,5%); quem usa a mesma porcentagem erra. Teve baixo índice de acerto." + SEM + " Caminho 2: com consumo de 100 kWh, a conta verde é R$ 42; na vermelha, 42 ÷ 0,48 = 87,5 kWh, ou seja, 12,5 kWh a menos (12,5%).\n\n**Dados do INEP:** H18 (avaliar propostas de intervenção na realidade envolvendo variação de grandezas); difícil.",
        "Leve uma conta de luz e localize a bandeira tarifária do mês. Peça que os alunos calculem quanto a família teria de economizar para compensar a bandeira vermelha.",
        "As bandeiras tarifárias existem desde 2015; em períodos de seca, o acionamento de termelétricas encarece a energia e a ANEEL aciona as bandeiras amarela e vermelha.",
        recp("ag_desconto"),
        (CAT,)),
    "155": mc(
        "Bactérias se reproduzem por **bipartição**: cada uma vira duas a cada **20 minutos**. No instante 0 há **N₀** bactérias.\n\nA pergunta: qual é a sequência da quantidade de bactérias em 0, 20, 40, 60, 80 e 100 minutos?",
        "A cada 20 minutos, cada bactéria vira duas: a população **dobra**.\n- 0 min: N₀;\n- 20 min: 2N₀;\n- 40 min: 4N₀;\n- 60 min: 8N₀;\n- 80 min: 16N₀;\n- 100 min: 32N₀.\n\nÉ uma **progressão geométrica** de razão 2. Resposta **D**.",
        {"A": "N₀, N₀², N₀³...: eleva N₀ a potências, como se a população fosse multiplicada por ela mesma. A multiplicação é por 2, e não por N₀.",
         "B": "N₀, N₀², N₀⁴, N₀⁸...: os expoentes dobram, mas quem deve dobrar é a **quantidade** (2N₀, 4N₀...), não o expoente de N₀.",
         "C": "N₀, 2N₀, 3N₀...: soma N₀ a cada etapa (progressão aritmética), como se só uma nova bactéria-mãe se dividisse por vez.",
         "E": "N₀, 3N₀, 7N₀, 15N₀...: soma as gerações anteriores às novas, contando as \"mães\" duas vezes; na bipartição a mãe deixa de existir e vira as duas filhas."},
        "\"Cada uma vira duas\" = **multiplica por 2** a cada ciclo → N₀·2ⁿ.",
        [rec("ass_cat", "analise", "Plataforma Assaad")],
        [cl(MAT, NUM, "sequências e progressões", "Progressão geométrica de razão 2 no crescimento bacteriano"),
         cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Crescimento exponencial N₀·2ⁿ")],
        "**Objetivo:** reconhecer uma progressão geométrica num processo biológico.\n\n**O que facilita:** a bipartição é intuitiva (1 → 2).\n\n**O que dificulta:** E (2ⁿ⁺¹ − 1) atrai quem soma as gerações." + SEM + " Caminho 2: fórmula N(t) = N₀·2^(t/20); para t = 100, 2⁵ = 32.\n\n**Observação de dados:** no banco, o texto da alternativa B está embaralhado (\"2 4 8 16 32 N, N, N...\"); pela prova, ela é N₀, N₀², N₀⁴, N₀⁸, N₀¹⁶, N₀³².\n\n**Dados do INEP:** H2 (identificar padrões numéricos ou princípios de contagem); dificuldade mediana.",
        "Dobre uma folha de papel várias vezes e conte as camadas (1, 2, 4, 8...). Depois pergunte quantas bactérias haveria em 10 horas, partindo de uma só (2³⁰, mais de 1 bilhão).",
        "O crescimento exponencial de bactérias explica por que alimentos fora da geladeira estragam rápido e por que a infecção alimentar pode surgir em poucas horas.",
        recp("ass_cat"),
        (CAT,)),
    "156": mc(
        "O gráfico de preço de um ativo é formado por segmentos de reta. Regra do corretor: é bom vender logo depois de **dois períodos seguidos com inclinação positiva**, sendo que no **segundo** a inclinação é de **45° ou mais** (no gráfico, isso equivale a subir pelo menos R$ 1 por hora).\n\nA pergunta: em quantos momentos o gráfico indicou um bom momento de venda?",
        "Calcule a inclinação (variação do preço ÷ variação do tempo) de cada segmento:\n- 1→2 h: +1,27/1 ≈ **1,27** (sobe, ≥ 45°);\n- 2→3,5 h: desce;\n- 3,5→6 h: +2,09/2,5 ≈ 0,84 (sobe, < 45°);\n- 6→8 h: +0,51/2 ≈ 0,26 (sobe, < 45°);\n- 8→11 h: +3,48/3 ≈ **1,16** (sobe, ≥ 45°);\n- 11→12 h: desce;\n- 12→15 h: +0,99/3 = 0,33 (sobe, < 45°);\n- 15→17 h: +3,31/2 ≈ **1,66** (sobe, ≥ 45°);\n- 17→19 h: +0,67/2 ≈ 0,34 (sobe, < 45°).\n\nPares de subidas seguidas com a **segunda** ≥ 45°: (6→8, **8→11**) e (12→15, **15→17**). São **2** momentos. Resposta **D**.",
        {"A": "7 é o número de segmentos com inclinação positiva, sem aplicar a regra dos dois períodos.",
         "B": "4 é o número de pares de subidas consecutivas, sem exigir que a segunda tenha pelo menos 45°.",
         "C": "3 é o número de segmentos com inclinação de 45° ou mais, sem exigir que o período anterior também seja de subida (o de 1→2 h vem logo no início).",
         "E": "Não identificamos uma leitura que dê apenas 1; os dois pares (8→11 e 15→17) atendem à regra."},
        "Inclinação de 45° = **subir 1 unidade de preço para cada 1 unidade de tempo**. Faça uma tabela de segmentos e marque sinal e inclinação.",
        [rec("ass_cat", "analise", "Plataforma Assaad")],
        [cl(MAT, AG, "retas", "Inclinação de segmentos de reta e ângulo de 45°"),
         cl(MAT, ALG, "gráficos e funções", "Leitura de gráfico de preço por segmentos")],
        "**Objetivo:** calcular e comparar inclinações de segmentos num gráfico.\n\n**O que facilita:** os valores estão escritos nos pontos.\n\n**O que dificulta:** muitas contas e a regra com duas condições; A, B e C saem de aplicar só parte da regra (contagens conferidas). A ideia de 45° supõe que R$ 1 e 1 h tenham a mesma escala, como a resolução esperada assume." + SEM + " Caminho 2: olhando só os segmentos com inclinação ≥ 1 (1→2, 8→11 e 15→17) e verificando o anterior: 1→2 não tem anterior; 6→8 e 12→15 sobem → 2 casos.\n\n**Dados do INEP:** H20 (interpretar gráfico cartesiano que represente relações entre grandezas); dificuldade mediana.",
        "Mostre um gráfico real de cotação (de moeda ou ação) e peça que os alunos calculem inclinações de alguns trechos. Discuta por que regras simples como a do corretor não garantem lucro.",
        "A chamada \"análise técnica\" usa padrões de gráficos para decidir compras e vendas; estudos mostram que esses padrões têm poder de previsão limitado.",
        recp("ass_cat"),
        (CAT,)),
    "157": mc(
        "Um hotel gasta **10 mil litros** de água por dia e quer um reservatório para **pelo menos 6 dias**. O espaço disponível é um retângulo de **5 m × 6 m**. Opções: R₁ (6 × 6 × 2 m), R₂ (4 × 5 × 2,5 m), R₃ (5 × 6 × 2 m), R₄ (cilindro de raio 6 m e altura 6 m), R₅ (cilindro de raio 4 m e altura 5 m).\n\nA pergunta: qual reservatório atende à necessidade e cabe no espaço?",
        "**1. Volume necessário:** 6 × 10.000 L = 60.000 L = **60 m³** (1 m³ = 1.000 L).\n\n**2. Testando cada opção:**\n- R₁: 72 m³, mas tem 6 m de largura e **não cabe** nos 5 m;\n- R₂: 4 × 5 × 2,5 = 50 m³ → **pouco**;\n- R₃: 5 × 6 × 2 = **60 m³** e cabe exatamente → **serve**;\n- R₄: diâmetro de 12 m → não cabe;\n- R₅: diâmetro de 8 m → não cabe.\n\nResposta **R₃**, **C**.",
        {"A": "R₁ tem volume suficiente (72 m³), mas sua base de 6 m × 6 m não cabe na largura de 5 m.",
         "B": "R₂ cabe no espaço, mas guarda só 50 m³ (5 dias de consumo).",
         "D": "R₄ tem diâmetro de 12 m (o dobro do raio): não cabe no espaço.",
         "E": "R₅ tem diâmetro de 8 m: também não cabe; quem compara o **raio** (4 m) com a largura acha que cabe."},
        "Duas condições: **volume** (1 m³ = 1.000 L) e **caber** no espaço. Em cilindro, o que ocupa o chão é o **diâmetro**.",
        [rec("ass157", "correta", "Plataforma Assaad"), rec("ag_cil", "E", "Projeto Agatha Edu")],
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Volume de paralelepípedo e de cilindro; conversão m³ → L"),
         cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Restrição de dimensões da base")],
        "**Objetivo:** comparar volumes e dimensões de sólidos com duas restrições.\n\n**O que facilita:** R₃ tem exatamente as dimensões do espaço.\n\n**O que dificulta:** converter litros em m³ e usar o diâmetro, e não o raio, para os cilindros. Conferimos testando cada opção e também partindo do espaço (5 × 6 = 30 m² de base → altura mínima de 2 m para 60 m³).\n\n**Dados do INEP:** H9 (utilizar conhecimentos geométricos de espaço e forma na seleção de argumentos propostos como solução de problemas do cotidiano); fácil.",
        "Peça que os alunos calculem o volume da caixa-d'água da escola e estimem quantos dias ela abasteceria a escola, com base na conta de água.",
        "Em cidades com racionamento, hotéis, hospitais e escolas ampliam reservatórios; a captação de água de chuva também é usada para usos não potáveis.",
        recp("ag_cil", "ass157"),
        (A157,)),
    "158": mc(
        "Uma pista tem cinco setores que podem ser modificados (I a V); só **duas** modificações são permitidas, e a nova pista deve ter extensão **mais próxima** da original. Use π = 3. Os trechos são semicircunferências ou retas.\n\nA pergunta: quais setores modificar?",
        "Calcule quanto cada modificação **muda** o comprimento:\n- **I:** a pista dá uma volta com dois trechos de 50 m; o atalho elimina esses dois trechos: **−100 m**;\n- **II:** troca 300 m + 400 m = 700 m pela hipotenusa √(300² + 400²) = 500 m: **−200 m**;\n- **III:** troca a reta de 480 m por uma semicircunferência de diâmetro 480 m (3 × 240 = 720 m): **+240 m**;\n- **IV:** troca a semicircunferência de diâmetro 360 m (3 × 180 = 540 m) pela reta de 360 m: **−180 m**;\n- **V:** troca a reta de 200 m por dois lados de um triângulo equilátero (2 × 200 = 400 m): **+200 m**.\n\nA dupla cujas mudanças se **anulam**: II (−200) + V (+200) = **0**. Resposta **C**.",
        {"A": "I + V = −100 + 200 = +100 m: a pista ficaria 100 m mais longa.",
         "B": "II + III = −200 + 240 = +40 m.",
         "D": "III + IV = +240 − 180 = +60 m.",
         "E": "IV + V = −180 + 200 = +20 m: chega perto, mas não zera como II + V."},
        "Transforme cada setor num **saldo** (+ ou −) de comprimento e procure a dupla que soma mais perto de zero.",
        [rec("ass_cat", "analise", "Plataforma Assaad")],
        [cl(MAT, GEO, "circunferências", "Comprimento de semicircunferência com π = 3"),
         cl(MAT, GEO, "relações métricas nos triângulos", "Teorema de Pitágoras (300, 400, 500) e triângulo equilátero")],
        "**Objetivo:** combinar comprimentos de retas, semicircunferências e triângulos para comparar trajetos.\n\n**O que facilita:** números escolhidos para dar contas exatas (triângulo 3-4-5, π = 3).\n\n**O que dificulta:** interpretar cada setor na figura (sobretudo I e V) e organizar as cinco variações. Teve baixo índice de acerto." + SEM + " Caminho 2: testamos as cinco duplas das alternativas (saldos +100, +40, 0, +60 e +20 m).\n\n**Dados do INEP:** H14 (avaliar proposta de intervenção na realidade utilizando conhecimentos geométricos relacionados a grandezas e medidas); difícil.",
        "Peça que os alunos desenhem uma pista simples em papel quadriculado, proponham \"atalhos\" e calculem o saldo de cada um. Bom exercício para Pitágoras e circunferência juntos.",
        "Circuitos de Fórmula 1 passam por mudanças de traçado por segurança; a Federação Internacional de Automobilismo limita a extensão mínima e máxima das pistas homologadas.",
        recp("ass_cat"),
        (CAT,)),
    "159": mc(
        "A entrada de um túnel é um **triângulo equilátero de lado 6 m**. Um caminhão com **3 m de largura** (um paralelepípedo) passa pelo centro.\n\nA pergunta: qual altura faria o caminhão **encostar** (tangenciar) a entrada do túnel?",
        "Coloque o caminhão centralizado: cada lateral dele fica a **1,5 m** do eixo do túnel e, portanto, a **1,5 m** de cada \"pé\" do triângulo (que fica a 3 m do eixo).\n\nNo triângulo equilátero, os lados formam **60°** com o chão. Na lateral do caminhão, a altura do túnel é:\n\nh = 1,5 × tg 60° = 1,5 × √3 = **3√3/2 m** (≈ 2,6 m).\n\nResposta **E**.",
        {"A": "3 m é a **largura** do caminhão (ou metade do lado do túnel), não a altura de tangência.",
         "B": "3√2 usa √2, que aparece em ângulos de 45°; aqui o ângulo do triângulo equilátero é 60°.",
         "C": "3√3 é a **altura total** do triângulo (no centro); as laterais do caminhão encostam antes, mais baixo.",
         "D": "3√2/2 também usa 45° no lugar de 60°."},
        "O caminhão encosta pelos **cantos de cima**. Calcule a altura do túnel na posição da lateral do caminhão, não no centro.",
        [rec("ag_espacial", "dica", "Projeto Agatha Edu"), rec("ass_cat", "analise", "Plataforma Assaad")],
        [cl(MAT, GEO, "trigonometria do ângulo agudo", "Tangente de 60° na seção triangular de um túnel"),
         cl(MAT, GEO, "congruência e semelhança de triângulos", "Semelhança entre o triângulo do túnel e o triângulo acima do caminhão")],
        "**Objetivo:** usar trigonometria (ou semelhança) num triângulo equilátero.\n\n**O que facilita:** o desenho mental é simples.\n\n**O que dificulta:** perceber que o ponto de contato é na lateral do caminhão, não no centro (C)." + SEM + " Caminho 2, por semelhança: acima do caminhão sobra um triângulo equilátero de base 3 m (metade do lado), com altura 3√3/2; a altura do caminhão é 3√3 − 3√3/2 = 3√3/2.\n\n**Dados do INEP:** H9 (utilizar conhecimentos geométricos de espaço e forma na seleção de argumentos propostos como solução de problemas do cotidiano); dificuldade mediana.",
        "Recorte um triângulo equilátero de papelão e um retângulo de papel (o caminhão). Peça que os alunos encontrem a maior altura possível para larguras diferentes e montem uma tabela.",
        "Túneis, viadutos e pontes têm placas de altura máxima; caminhões que ignoram essa sinalização causam acidentes e interdições frequentes.",
        recp("ag_espacial"),
        (CAT,)),
    "160": mc(
        "A **densidade médica** é o número de médicos dividido pela população. A tabela traz: DF (10.800 médicos; 2.650 mil habitantes), MG (40.400; 19.900 mil), SP (110.450; 41.900 mil), SE (3.000; 2.120 mil), PI (3.300; 3.140 mil).\n\nA pergunta: qual tem a **maior** densidade médica?",
        "Divida médicos por população (em milhares):\n- DF: 10.800 ÷ 2.650 ≈ **4,08**;\n- MG: 40.400 ÷ 19.900 ≈ 2,03;\n- SP: 110.450 ÷ 41.900 ≈ 2,64;\n- SE: 3.000 ÷ 2.120 ≈ 1,42;\n- PI: 3.300 ÷ 3.140 ≈ 1,05.\n\n(médicos por mil habitantes). O maior é o **Distrito Federal**. Resposta **A**.",
        {"B": "Minas tem muitos médicos, mas também muita gente: cerca de 2 por mil habitantes.",
         "C": "São Paulo tem o **maior número** de médicos (110.450), mas a densidade (≈ 2,6 por mil) é menor que a do DF.",
         "D": "Sergipe tem cerca de 1,4 médico por mil habitantes.",
         "E": "Piauí tem a menor densidade da tabela, cerca de 1 médico por mil habitantes."},
        "Densidade é uma **razão**: compare médicos **por habitante**, não o número total de médicos.",
        [rec("ass_cat", "analise", "Plataforma Assaad")],
        [cl(MAT, NUM, "razões e proporções", "Densidade médica: médicos por mil habitantes"),
         cl(MAT, EST, "representação e análise de dados", "Comparação de razões a partir de tabela")],
        "**Objetivo:** calcular e comparar razões.\n\n**O que facilita:** o DF se destaca com folga.\n\n**O que dificulta:** a tentação de escolher SP pelo maior número absoluto (C)." + SEM + " Caminho 2, por estimativa: o DF tem cerca de 4 médicos por mil habitantes (10.800 ≈ 4 × 2.650); todos os outros ficam abaixo de 3.\n\n**Dados do INEP:** H25 (resolver problema com dados apresentados em tabelas ou gráficos); fácil.",
        "Peça que os alunos pesquisem a densidade médica do seu estado e comparem com a recomendação usada em debates de saúde pública. Discuta a concentração de médicos nas capitais.",
        "Estudos de demografia médica mostram que os médicos se concentram nas capitais e no Sudeste; programas federais tentam levar profissionais para o interior e para regiões com menos atendimento.",
        recp("ass_cat"),
        (CAT,)),
}

salvar(PROVA, F)
