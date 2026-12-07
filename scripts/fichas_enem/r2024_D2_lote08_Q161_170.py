#!/usr/bin/env python3
"""ENEM 2024, reaplicação (PPL), 2º dia (caderno 7, azul): fichas das questões 161 a 170."""
import base
from base import cl, mc, novo, rec, recp, salvar

base.DATA = "2026-12-07"
PROVA = "2024_reaplicacao_D2_CD7"
MAT = "Matemática"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024-ppl-dia-2/"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2024-ppl/dia-2-questao-{n}"
WP = "https://pt.wikipedia.org/wiki/"
PSHORT = {161: 17938, 167: 17942, 168: 17943, 169: 17944}

for n in (162, 165, 166, 170):
    novo(f"ass{n}", f"Resolução comentada da questão {n} (Plataforma Assaad)", ASS.format(n=n), "comentario")
for n, p in PSHORT.items():
    novo(f"ass{n}", f"Resolução comentada da questão {n} (Plataforma Assaad)", f"https://plataformaassaad.com.br/?p={p}", "comentario")
for n in (163, 164, 166, 170):
    novo(f"mem{n}", f"Questão {n} resolvida passo a passo (Memorize Vestibular)", MEM.format(n=n), "comentario")
novo("breno166", "Questão 166: energia potencial máxima no gráfico (Salinha do Breno)", "https://salinhadobreno.com.br/questoes-enem-fisica/2024-ppl/questao-166-potencial-maxima-grafico/", "comentario")
novo("lei_15042", "Lei nº 15.042/2024 (mercado brasileiro de carbono, Planalto)", "https://www.planalto.gov.br/ccivil_03/_Ato2023-2026/2024/Lei/L15042.htm", "artigo")
novo("media", "Média aritmética", WP + "M%C3%A9dia_aritm%C3%A9tica", "wikipedia")
novo("energia_mecanica", "Energia mecânica", WP + "Energia_mec%C3%A2nica", "wikipedia")
novo("crescimento_exp", "Crescimento exponencial", WP + "Crescimento_exponencial", "wikipedia")
novo("funcao_exp", "Função exponencial", WP + "Fun%C3%A7%C3%A3o_exponencial", "wikipedia")
novo("pa", "Progressão aritmética", WP + "Progress%C3%A3o_aritm%C3%A9tica", "wikipedia")

F = {
    "161": mc(
        "Uma pessoa vai fazer um intercâmbio de **dois meses consecutivos** entre abril e julho. A tabela dá as temperaturas máximas mensais de cinco cidades:\n- X: 17, 27, 20, 25\n- Y: 24, 22, 21, 25\n- Z: 20, 20, 28, 20\n- W: 23, 24, 20, 19\n- K: 19, 25, 26, 19\n\nO médico recomendou a cidade com a **maior média em dois meses consecutivos**. A pergunta: qual cidade escolher?",
        "Calcule a média de cada par de meses seguidos (abr-mai, mai-jun, jun-jul):\n- X: 22,0; 23,5; 22,5\n- Y: 23,0; 21,5; 23,0\n- Z: 20,0; 24,0; 24,0\n- W: 23,5; 22,0; 19,5\n- **K: 22,0; 25,5; 22,5**\n\nA maior média é a de **K** em maio-junho (25 e 26 → **25,5 °C**). Resposta **E**.",
        {"A": "X tem um mês muito quente (27 °C em maio), mas os meses vizinhos são mais frios: a melhor média de dois meses é 23,5 °C.",
         "B": "Y tem a maior média **dos quatro meses** (23 °C), mas o critério é a melhor média de **dois meses seguidos**: no máximo 23,0 °C.",
         "C": "Z tem o mês mais quente da tabela (28 °C em junho), mas os vizinhos são de 20 °C: a melhor média é 24,0 °C.",
         "D": "W tem o abril mais quente, mas sua melhor média de dois meses é 23,5 °C."},
        "Leia o critério com atenção (\"dois meses **consecutivos**\") e calcule exatamente o que ele pede. O maior valor isolado ou a média geral não servem.",
        [rec("media", "correta"), rec("ass161", "analise", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Médias de pares de meses consecutivos"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de tabela de dupla entrada")],
        "**Objetivo:** aplicar um critério de média sobre janelas de dois meses.\n\n**O que facilita:** as contas são somas pequenas divididas por 2.\n\n**O que dificulta:** são 15 médias; os distratores premiam o maior valor isolado (C) e a maior média geral (B).\n\n**Dados do INEP:** habilidade H30; dificuldade mediana.",
        "Use dados reais de temperatura da cidade (no site do Inmet) e peça que os alunos achem o bimestre mais quente e o mais frio. Introduza a ideia de média móvel.",
        "Médias móveis são muito usadas em notícias (por exemplo, média móvel de casos de uma doença) para suavizar variações de um período para outro.",
        recp("media"),
        ("https://plataformaassaad.com.br/?p=17938",)),
    "162": mc(
        "Cinco pacotes de papel higiênico (mesma largura de rolo):\n- I: 4 rolos de 60 m, R$ 4,90\n- II: 12 rolos de 20 m, R$ 4,50\n- III: 16 rolos de 30 m, R$ 8,60\n- IV: 20 rolos de 30 m, R$ 11,00\n- V: 24 rolos de 20 m, R$ 8,70\n\nA pergunta: qual pacote tem o **menor preço por metro**?",
        "**1. Metros por pacote:** I = 240 m; II = 240 m; III = 480 m; IV = 600 m; V = 480 m.\n\n**2. Preço por metro:**\n- I: 4,90/240 ≈ R$ 0,0204\n- II: 4,50/240 ≈ R$ 0,0188\n- **III: 8,60/480 ≈ R$ 0,0179**\n- IV: 11,00/600 ≈ R$ 0,0183\n- V: 8,70/480 ≈ R$ 0,0181\n\nO mais barato por metro é o **III**. Resposta **C**.\n\n(Atalho: III e V têm 480 m; III custa menos. Depois compare III com os outros.)",
        {"A": "O pacote I tem os rolos mais compridos, mas é o **mais caro** por metro (≈ R$ 0,0204).",
         "B": "O II tem o menor preço **total** e o menor preço **por rolo** (R$ 0,375), mas os rolos são curtos (20 m): ≈ R$ 0,0188 por metro.",
         "D": "O IV tem a maior metragem total (600 m), mas sai a ≈ R$ 0,0183 por metro, um pouco acima do III.",
         "E": "O V tem a mesma metragem do III (480 m), mas custa R$ 0,10 a mais."},
        "Para comparar ofertas, calcule o preço da **mesma unidade** (aqui, o metro). Preço por pacote ou por rolo engana quando os tamanhos mudam.",
        [rec("ass162", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Preço por metro: comparação de ofertas")],
        "**Objetivo:** comparar ofertas pelo preço unitário.\n\n**O que facilita:** as metragens totais são números redondos.\n\n**O que dificulta:** os valores por metro são muito próximos (III, V e IV diferem na quarta casa decimal); exige cuidado nas divisões.\n\n**Dados do INEP:** habilidade H13; dificuldade mediana.",
        "Leve embalagens reais (papel higiênico, sabão em pó, refrigerante) e peça que os alunos calculem o preço por unidade de medida. Mostre que muitos supermercados já informam esse valor na etiqueta.",
        "No Brasil, a informação do preço por unidade de medida (por litro, quilo ou metro) é obrigatória nas etiquetas de vários produtos, justamente para facilitar esse tipo de comparação.",
        recp("ass162"),
        (ASS.format(n=162),)),
    "163": mc(
        "Uma escola precisa de uma copiadora para **12.000 cópias por mês**. O custo mensal de cada empresa é:\n- I: C = 500 + 0,40x\n- II: C = 800 + 0,50x\n- III: C = 2.000 + 0,20x\n- IV: C = 1.100 + 0,25x\n- V: C = 600 + 0,30x\n\nA pergunta: qual empresa dá o menor custo?",
        "Substitua x = 12.000 em cada expressão:\n- I: 500 + 4.800 = R$ 5.300\n- II: 800 + 6.000 = R$ 6.800\n- III: 2.000 + 2.400 = R$ 4.400\n- **IV: 1.100 + 3.000 = R$ 4.100**\n- V: 600 + 3.600 = R$ 4.200\n\nA mais barata é a **IV**. Resposta **D**.",
        {"A": "A I tem o menor valor **fixo** (R$ 500), mas o preço por cópia é alto: R$ 5.300 no total.",
         "B": "A II tem o maior preço por cópia e dá o maior custo: R$ 6.800.",
         "C": "A III tem o menor preço **por cópia** (R$ 0,20), mas o valor fixo alto (R$ 2.000) faz o total ser R$ 4.400.",
         "E": "A V fica perto (R$ 4.200), mas R$ 100 acima da IV."},
        "Com custo fixo + variável, **calcule para a quantidade real** de uso. A melhor opção depende de quanto se usa.",
        [rec("mem163", "correta", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Comparação de funções afins de custo")],
        "**Objetivo:** avaliar funções afins num valor dado e comparar resultados.\n\n**O que facilita:** basta substituir x.\n\n**O que dificulta:** a tentação de escolher pelo menor valor fixo (A) ou menor preço por cópia (C) sem calcular.\n\n**Dados do INEP:** habilidade H22; dificuldade mediana.",
        "Peça que os alunos desenhem as retas das cinco empresas num mesmo gráfico e descubram, para cada faixa de número de cópias, qual empresa é a melhor (pontos de cruzamento).",
        "Contratos de telefonia, internet e aluguel de equipamentos costumam ter uma parte fixa e uma parte variável; a melhor escolha depende do perfil de uso.",
        recp("mem163"),
        (MEM.format(n=163),)),
    "164": mc(
        "Um caminhão consome **60 L** de combustível para levar **10.000 kg** por **90 km**. Com uma carga **300 kg acima** do limite (10.300 kg), o consumo é **2% maior**. Para a mesma carga, o consumo é proporcional à distância.\n\nA pergunta: quantos litros o caminhão gasta para levar **10.300 kg** por **75 km**?",
        "**1. Distância (10.000 kg):** 60 L em 90 km → em 75 km: 60 × 75/90 = **50 L**.\n\n**2. Excesso de carga:** com 10.300 kg, o consumo é 2% maior: 50 × 1,02 = **51,0 L**. Resposta **C**.",
        {"A": "49,0 L sai de **diminuir** 2% (50 × 0,98). O excesso de carga aumenta o consumo.",
         "B": "50,0 L é o consumo para 75 km **sem** o excesso de carga: faltou acrescentar os 2%.",
         "D": "58,8 L sai de 60 × 0,98: não ajustou a distância (usou os 60 L de 90 km) e ainda diminuiu em vez de aumentar.",
         "E": "61,2 L sai de 60 × 1,02: aplicou os 2% corretamente, mas esqueceu de ajustar para **75 km**."},
        "Faça um ajuste de cada vez: primeiro a proporção da **distância**, depois o **percentual** da carga.",
        [rec("mem164", "correta", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Consumo proporcional à distância"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Acréscimo de 2% no consumo")],
        "**Objetivo:** combinar uma proporção direta com um acréscimo percentual.\n\n**O que facilita:** os números são redondos (75/90 = 5/6).\n\n**O que dificulta:** fazer as duas etapas; cada alternativa errada corresponde a pular ou inverter uma delas (conferido nas contas).\n\n**Dados do INEP:** habilidade H16; dificuldade mediana.",
        "Peça que os alunos calculem o consumo de um ônibus escolar ou carro da família em trajetos diferentes, com e sem carga extra, usando o mesmo raciocínio.",
        "O excesso de peso em caminhões aumenta o consumo e o desgaste das rodovias; por isso existem balanças de fiscalização nas estradas brasileiras.",
        recp("mem164"),
        (MEM.format(n=164),)),
    "165": mc(
        "Uma parede de **8 m × 3 m** terá uma janela retangular. Cada tijolo mostra uma face de **0,2 m × 0,05 m**. A janela:\n- não pode ser tão pequena que sua área equivalha à de **100 tijolos**;\n- nem tão grande que ocupe **1/6 ou mais** da área da parede (sem janela).\n\nA pergunta: quais são as quantidades mínima e máxima de tijolos na parede?",
        "**1. Área da face do tijolo:** 0,2 × 0,05 = **0,01 m²**.\n\n**2. Parede inteira:** 8 × 3 = 24 m² → 24 ÷ 0,01 = **2.400 tijolos**.\n\n**3. Limites da janela:** 100 tijolos = 1 m²; 1/6 de 24 m² = 4 m² = 400 tijolos.\n\n**4. Tijolos na parede = 2.400 − (tijolos da janela):**\n- máximo (janela menor, 1 m²): 2.400 − 100 = **2.300**;\n- mínimo (janela maior, 4 m²): 2.400 − 400 = **2.000**.\n\nResposta **C**: 2.000 e 2.300.",
        {"A": "100 e 400 são os limites da **janela** em tijolos, não da parede.",
         "B": "Mistura o limite inferior da janela (100) com o total da parede sem janela (2.400).",
         "D": "2.396 sai de subtrair a área da janela em **m²** (4) como se fosse número de tijolos (2.400 − 4). Não encontramos a origem de 733.",
         "E": "2.500 e 2.800 sai de **somar** os tijolos da janela à parede (2.400 + 100 e 2.400 + 400), em vez de subtrair."},
        "Converta tudo para a **mesma unidade de área** (aqui, \"área de um tijolo\") e lembre: janela maior → **menos** tijolos.",
        [rec("ass165", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Quantidade de tijolos pela área da face aparente"),
         cl(MAT, "Conhecimentos numéricos", "desigualdades", "Limites mínimo e máximo de área da janela")],
        "**Objetivo:** calcular quantidades a partir de áreas e interpretar limites.\n\n**O que facilita:** a face do tijolo tem área exata de 0,01 m².\n\n**O que dificulta:** perceber que o mínimo de tijolos corresponde à janela máxima e vice-versa.\n\n**Observação:** o enunciado usa desigualdades estritas (\"não poderá ser tão pequena...\", \"nem... maior ou igual a 1/6\"); a resposta oficial trata 2.000 e 2.300 como os valores-limite, desprezando essa sutileza.\n\n**Dados do INEP:** habilidade H12; dificuldade classificada como difícil.",
        "Peça que os alunos meçam um tijolo real, calculem quantos são necessários para uma parede da escola e comparem com o orçamento de uma loja de material de construção (que costuma acrescentar uma margem de perda).",
        "Calculadoras on-line de construção estimam tijolos por m² com o mesmo raciocínio, considerando também a espessura da argamassa, que a questão manda desprezar.",
        recp("ass165"),
        (ASS.format(n=165),)),
    "166": mc(
        "Num sistema conservativo, a **energia mecânica** (cinética + potencial) é constante e vale **12 kJ**. O gráfico mostra a energia cinética Ec de 0 a 8 h: começa em 7 kJ, cai até **3 kJ** (em 2 h), sobe até **11 kJ** (em 4 h) e termina em 7 kJ.\n\nA pergunta: qual o maior valor da energia potencial nesse período?",
        "Como Ec + Ep = 12 kJ, a potencial é **Ep = 12 − Ec**. Ela é **máxima quando Ec é mínima**. O menor valor de Ec no gráfico é **3 kJ** (em t = 2 h). Logo, Ep máxima = 12 − 3 = **9 kJ**. Resposta **B**.",
        {"A": "12 kJ é a energia **mecânica total**. Ep só valeria 12 se a cinética fosse zero, o que não acontece no gráfico.",
         "C": "5 kJ é 12 − 7: usa a cinética do início (ou do fim), não a mínima.",
         "D": "3 kJ é o valor mínimo da **cinética**, não a potencial.",
         "E": "1 kJ é 12 − 11: é o **menor** valor da potencial (quando a cinética é máxima)."},
        "Se a soma é constante, uma parcela é **máxima** quando a outra é **mínima**.",
        [rec("energia_mecanica", "correta"), rec("breno166", "analise", "Salinha do Breno"), rec("ass166", "E", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Máximo de função a partir do mínimo de outra (soma constante)"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de valores extremos num gráfico")],
        "**Objetivo:** usar a relação Ec + Ep = constante para achar um máximo a partir de um gráfico.\n\n**O que facilita:** o gráfico tem valores marcados na grade.\n\n**O que dificulta:** perceber que o máximo de Ep corresponde ao **mínimo** de Ec; quem procura o máximo do gráfico chega a 1 kJ (E).\n\n**Dados do INEP:** habilidade H25; dificuldade mediana.",
        "Peça que os alunos desenhem, sobre o mesmo eixo, o gráfico de Ep = 12 − Ec (o \"espelho\" de Ec). Ligue com uma montanha-russa: onde o carrinho está mais alto, está mais devagar.",
        "Usinas hidrelétricas reversíveis armazenam energia bombeando água para um reservatório alto (energia potencial) e liberando-a quando a demanda aumenta.",
        recp("energia_mecanica", "breno166"),
        (ASS.format(n=166), MEM.format(n=166), "https://salinhadobreno.com.br/questoes-enem-fisica/2024-ppl/questao-166-potencial-maxima-grafico/")),
    "167": mc(
        "Uma empresa vai reflorestar uma área: **500 hectares** no primeiro ano e, a partir daí, a **área total reflorestada aumenta 50%** a cada ano em relação ao ano anterior.\n\nA pergunta: qual expressão dá a área total Aₙ ao final de n anos?",
        "Aumentar 50% é **multiplicar por 1,5**. Então:\n- A₁ = 500\n- A₂ = 500 × 1,5\n- A₃ = 500 × 1,5²\n- …\n- **Aₙ = 500 · 1,5ⁿ⁻¹**\n\nÉ uma **progressão geométrica** de razão 1,5. Resposta **B**.",
        {"A": "Multiplicar por 0,5 a cada ano faria a área **cair pela metade**, e não aumentar 50%.",
         "C": "500 + 250n é crescimento **linear** (sempre +250 ha, que é 50% só do primeiro ano). Além disso, daria 750 já no ano 1.",
         "D": "500 · (1 + 0,5ⁿ⁻¹) não representa aumentos sucessivos de 50%: daria 1.000 no ano 1 e diminuiria com o tempo.",
         "E": "500 + (n − 1) · 250 é uma **PA**: soma sempre 250 ha (50% de 500). O aumento de 50% é sobre o ano **anterior**, que vai crescendo."},
        "Aumento **percentual** sobre o valor anterior → **multiplica** (PG, exponencial). Aumento de valor **fixo** → **soma** (PA, linear).",
        [rec("crescimento_exp", "correta"), rec("pa", "E"), rec("ass167", "analise", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Progressão geométrica de razão 1,5"),
         cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Modelo exponencial de crescimento percentual")],
        "**Objetivo:** modelar crescimento percentual por uma PG/função exponencial.\n\n**O que facilita:** as alternativas mostram claramente modelos lineares e exponenciais.\n\n**O que dificulta:** confundir \"aumentar 50% do anterior\" com \"somar 50% do inicial\" (E) e o expoente n − 1.\n\n**Dados do INEP:** habilidade H19; dificuldade classificada como difícil.",
        "Monte uma tabela ano a ano com os dois modelos (somar 250 × multiplicar por 1,5) e compare no 10º ano. Os alunos visualizam como o exponencial ultrapassa o linear.",
        "A Lei 15.042/2024 criou o mercado regulado de carbono no Brasil. Projetos de reflorestamento podem gerar créditos de carbono que empresas compram para compensar emissões.",
        recp("crescimento_exp", "pa", "lei_15042"),
        ("https://plataformaassaad.com.br/?p=17942",)),
    "168": mc(
        "Um carro novo custou **R$ 30.000**. Depois de 1 ano valia R$ 27.000; de 2 anos, R$ 24.300; de 3 anos, R$ 21.870. O modelo é exponencial: **V(n) = V₀ · qⁿ**.\n\nA pergunta: qual o valor aproximado (em milhares de reais) depois de **6 anos**?",
        "**1. Fator q:** 27.000/30.000 = **0,9** (confira: 24.300/27.000 = 0,9). O carro perde 10% por ano.\n\n**2. Valor em 6 anos:** V(6) = 30.000 × 0,9⁶. Como 0,9⁶ = 0,531441, V(6) ≈ **R$ 15.943** ≈ **15,9 mil**. Resposta **D**.\n\n(Atalho: a partir de 3 anos, 21.870 × 0,9³ = 21.870 × 0,729 ≈ 15.943.)",
        {"A": "13,7 mil fica abaixo até do valor em 7 anos (≈ 14,3 mil). Não encontramos uma conta natural que leve a esse número.",
         "B": "≈ 14,3 mil é o valor ao final de **7 anos** (30.000 × 0,9⁷): um ano a mais.",
         "C": "≈ 14,6 mil sai de continuar descontando **sempre R$ 2.430** (a última queda) por ano, como se a perda fosse fixa (21.870 − 3 × 2.430). No modelo exponencial, a perda diminui a cada ano.",
         "E": "≈ 17,7 mil é o valor ao final de **5 anos** (30.000 × 0,9⁵): um ano a menos."},
        "Modelo exponencial: ache o **fator** (valor de um ano ÷ valor do ano anterior) e multiplique por ele **uma vez por ano**.",
        [rec("funcao_exp", "correta"), rec("ass168", "analise", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Depreciação exponencial V = V₀·qⁿ"),
         cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "PG decrescente de razão 0,9")],
        "**Objetivo:** identificar o fator de um modelo exponencial e calcular um valor futuro.\n\n**O que facilita:** o fator é exato (0,9).\n\n**O que dificulta:** calcular 0,9⁶ sem calculadora e não errar o número de anos (B e E).\n\n**Dados do INEP:** habilidade H21; dificuldade classificada como difícil.",
        "Use a tabela Fipe de um modelo de carro popular para verificar se a desvalorização real se parece com um modelo exponencial. Calcule o fator ano a ano.",
        "A tabela Fipe é a referência mais usada no Brasil para preço de carros usados; carros costumam perder a maior parte do valor nos primeiros anos.",
        recp("funcao_exp"),
        ("https://plataformaassaad.com.br/?p=17943",)),
    "169": mc(
        "Uma pessoa precisa repor **100% por dia** das vitaminas X e Y, usando dois alimentos:\n- **Z**: R$ 3,00/kg; cada 100 g dá **25% de X** e **0% de Y**;\n- **W**: R$ 8,00/kg; cada 100 g dá **8% de X** e **16% de Y**.\n\nA pergunta: qual o gasto mínimo diário?",
        "**1. Vitamina Y:** só W fornece Y. São necessários 100% ÷ 16% = **6,25 porções de 100 g** (625 g de W). Custo: 0,625 kg × R$ 8 = **R$ 5,00**.\n\n**2. Vitamina X:** essas 6,25 porções de W já dão 6,25 × 8% = **50%** de X. Faltam 50%, que vêm de Z: 50% ÷ 25% = **2 porções** (200 g). Custo: 0,2 kg × R$ 3 = **R$ 0,60**.\n\n**3. Total:** 5,00 + 0,60 = **R$ 5,60**. Resposta **B**.\n\n(Usar mais W no lugar de Z para completar o X sairia mais caro: R$ 0,80 por 100 g de W contra R$ 0,30 de Z.)",
        {"A": "R$ 5,00 cobre a vitamina Y (e metade da X), mas esquece os **50% de X** que faltam.",
         "C": "Não encontramos uma conta natural que leve a R$ 6,10; o valor fica acima do mínimo de R$ 5,60.",
         "D": "R$ 6,20 sai de comprar Z para cobrir **100%** de X (4 porções = R$ 1,20), ignorando os 50% de X que o alimento W já fornece.",
         "E": "R$ 10,00 é usar **só W** para cobrir também toda a vitamina X (12,5 porções). Funciona, mas não é o mínimo."},
        "Comece pela restrição que só **um** item resolve (aqui, Y só vem de W). Depois veja quanto ele já cobre das outras e complete com o mais barato.",
        [rec("ass169", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Sistema de inequações para custo mínimo de dieta"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Porcentagem de nutrientes por porção")],
        "**Objetivo:** resolver um problema de otimização com duas restrições (ideia de programação linear).\n\n**O que facilita:** a vitamina Y só vem de W, o que fixa a quantidade de W.\n\n**O que dificulta:** aproveitar a vitamina X que W já fornece; quem ignora isso chega a R$ 6,20 (D). Nota de dificuldade alta.\n\n**Dados do INEP:** habilidade H25; dificuldade classificada como difícil.\n\n**Fontes:** só encontramos a resolução da Plataforma Assaad; o valor foi conferido por dois caminhos (cálculo direto e comparação de custos por porção), de acordo com o gabarito oficial.",
        "Apresente o \"problema da dieta\", clássico da programação linear: os alunos montam as inequações (25z + 8w ≥ 100; 16w ≥ 100) e testam combinações numa tabela ou num aplicativo de gráficos.",
        "O problema de montar a dieta mais barata que atenda às necessidades nutricionais foi um dos primeiros estudados na programação linear e é usado no planejamento de merenda escolar e ração animal.",
        recp("ass169"),
        ("https://plataformaassaad.com.br/?p=17944",)),
    "170": mc(
        "Dois objetos começam a 10 °C e são aquecidos. Suas temperaturas y₁ e y₂ são retas que saem de **A(0; 10)**: y₁ passa por **B(20; 50)** e y₂ por **C(40; 30)**. Num certo intervalo, **y₁ aumentou 20 °C**.\n\nA pergunta: quanto y₂ aumentou nesse mesmo intervalo?",
        "**1. Taxas de aquecimento (inclinações):**\n- y₁: (50 − 10)/(20 − 0) = **2 °C/s**;\n- y₂: (30 − 10)/(40 − 0) = **0,5 °C/s**.\n\n**2. Tempo para y₁ subir 20 °C:** 20 ÷ 2 = **10 s**.\n\n**3. Aumento de y₂ em 10 s:** 0,5 × 10 = **5 °C**. Resposta **A**.\n\n(Atalho: y₂ aquece 4 vezes mais devagar que y₁; 20 ÷ 4 = 5.)",
        {"B": "10 é a **duração** do intervalo (em segundos), não o aumento de temperatura.",
         "C": "15 é a **diferença** entre os aumentos (20 − 5), não o aumento de y₂.",
         "D": "20 °C seria verdade se as duas retas tivessem a mesma inclinação. y₂ aquece mais devagar.",
         "E": "50 é a temperatura de y₁ no ponto B, não um aumento de y₂."},
        "Em retas, **variação de y = inclinação × variação de x**. Ache o intervalo de tempo pela reta que você conhece e aplique na outra.",
        [rec("ass170", "correta", "Plataforma Assaad"), rec("mem170", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Taxa de variação de funções afins"),
         cl(MAT, "Conhecimentos algébricos/geométricos", "retas", "Coeficiente angular a partir de dois pontos")],
        "**Objetivo:** usar a taxa de variação (coeficiente angular) de duas retas.\n\n**O que facilita:** os pontos dão inclinações inteiras ou simples.\n\n**O que dificulta:** relacionar as duas retas pelo **mesmo intervalo de tempo**.\n\n**Dados do INEP:** habilidade H20; dificuldade mediana.",
        "Aqueça dois volumes diferentes de água no mesmo fogão (ou use dados prontos), registre a temperatura a cada 30 s e faça o gráfico. Compare as inclinações.",
        "Gráficos de aquecimento são usados para comparar materiais: os que esquentam devagar (maior capacidade térmica) são escolhidos, por exemplo, para cabos de panelas e isolamento.",
        recp("ass170", "mem170"),
        (ASS.format(n=170), MEM.format(n=170))),
}

salvar(PROVA, F)
