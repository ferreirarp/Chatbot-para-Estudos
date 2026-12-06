#!/usr/bin/env python3
"""ENEM 2026, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 171 a 180."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2026_regular_D2_CD7"
MAT = "Matemática"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2026/dia-2-questao-{n}"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2026-dia-2/"
ASSP = "https://plataformaassaad.com.br/?p={p}"
MTX = "https://matrix.chapeudomago.com.br/enem/2026/regular/matematica/questao-{n}"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2026/enem-dia-2-15-11-2026-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2026"
DES = "https://descomplica.com.br/gabarito-enem/questoes/2026/segundo-dia/"
TMM = "https://www.todamateria.com.br/gabarito-extraoficial-enem-2026-prova-de-matematica-questoes-comentadas/"
WP = "https://pt.wikipedia.org/wiki/"

novo("tm_mt", "Gabarito comentado de Matemática do ENEM 2026 (Toda Matéria)", TMM, "comentario")
for n in (172, 173, 174, 175, 176, 177, 180):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (caderno azul)", MEM.format(n=n), "comentario")
for n in (171, 173, 175, 176, 177):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (caderno azul)", ASS.format(n=n), "comentario")
for n, p in ((178, 86410), (179, 86411)):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (caderno azul)", ASSP.format(p=p), "comentario")
for n in (172, 173, 174, 176, 177, 180):
    novo(f"mtx{n}", f"Resolução comentada da questão {n} (MaTRIx)", MTX.format(n=n), "comentario")
for n in (173, 180):
    novo(f"pol{n}", f"Resolução da questão {n} (caderno azul, Poliedro)", POL.format(n=n), "comentario")
novo("des178", "Questão 178 do caderno azul (Descomplica)", DES + "a-medida-do-comprimento-do-quarto-em-metro-e/", "comentario")
novo("des179", "Questão 179 do caderno azul (Descomplica)", DES + "em-quantas-unidades-a-media-de-vendas-estimada-para-o-ultimo/", "comentario")
novo("data", "Data (formatos de escrita)", WP + "Data", "wikipedia")
novo("proj_ort", "Projeção ortogonal", WP + "Proje%C3%A7%C3%A3o_ortogonal", "wikipedia")
novo("vistas", "Projeções em múltiplas vistas", WP + "Proje%C3%A7%C3%B5es_em_m%C3%BAltiplas_vistas", "wikipedia")
novo("media", "Média aritmética", WP + "M%C3%A9dia_aritm%C3%A9tica", "wikipedia")
novo("pfc", "Princípio fundamental da contagem", WP + "Princ%C3%ADpio_fundamental_da_contagem", "wikipedia")
novo("reuleaux", "Triângulo de Reuleaux", WP + "Tri%C3%A2ngulo_de_Reuleaux", "wikipedia")
novo("largura_const", "Curva de largura constante", WP + "Curva_de_largura_constante", "wikipedia")
novo("volume_morto", "Volume morto (reserva técnica)", WP + "Volume_morto", "wikipedia")
novo("crise_hidrica", "Crise hídrica no estado de São Paulo (2014–2016)", WP + "Crise_h%C3%ADdrica_no_estado_de_S%C3%A3o_Paulo_em_2014%E2%80%932016", "wikipedia")
novo("prisma", "Prisma (área da superfície)", WP + "Prisma", "wikipedia")
novo("log_comum", "Logaritmo comum (base 10)", WP + "Logaritmo_comum", "wikipedia")
novo("logaritmo", "Logaritmo", WP + "Logaritmos", "wikipedia")
novo("secante", "Secante (trigonometria)", WP + "Secante_(trigonometria)", "wikipedia")
novo("tangentes", "Retas tangentes a circunferências", WP + "Retas_tangentes_a_circunfer%C3%AAncias", "wikipedia")

F = {
    "171": mc(
        "No Brasil, datas são escritas como **DD/MM** (dia/mês); em alguns países, como **MM/DD** (mês/dia). Um aplicativo sorteia uma data qualquer de um ano **não bissexto** (365 dias).\n\nA pergunta: qual a probabilidade de a data ser escrita **igual** nos dois formatos?",
        "Para DD/MM ser igual a MM/DD, os dois números precisam ser **iguais**: dia = mês.\n\nIsso só acontece em **01/01, 02/02, 03/03, …, 12/12**: são **12 datas** (uma por mês; não existe mês 13).\n\nProbabilidade = casos favoráveis ÷ casos possíveis = **12/365**. Resposta **A**.",
        {"B": "30/365 conta 30 datas, como se todos os dias de 1 a 30 servissem; mas só há 12 meses.",
         "C": "144/365 = 12 × 12/365: conta pares (dia, mês) com os dois números até 12, que são as datas **ambíguas**, não as que ficam **iguais**.",
         "D": "1/12 é a chance de sortear um mês específico; não usa os 365 dias.",
         "E": "12/30 usa 30 como total de casos, como se fosse um único mês."},
        "Probabilidade = **favoráveis ÷ possíveis**. Liste os favoráveis antes de contar (aqui: 01/01 até 12/12).",
        [rec("data", "enunciado"), rec("ass171", "analise", "Plataforma Assaad"), rec("tm_mt", "C", "Toda Matéria")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade com casos favoráveis listados (datas DD/MM = MM/DD)")],
        "**Objetivo:** contar casos favoráveis e possíveis num problema de probabilidade simples.\n\n**O que facilita:** a lista de favoráveis é curta.\n\n**O que dificulta:** confundir datas **iguais** nos dois formatos (12) com datas **ambíguas** (144, alternativa C).",
        "Peça que os alunos calculem também a probabilidade de uma data ser **ambígua** (ler errado num formato estrangeiro). Discuta por que padrões como AAAA-MM-DD (ISO 8601) evitam confusões.",
        "Formulários de viagem, compras internacionais e softwares costumam trocar dia e mês; padrões internacionais de data existem justamente para evitar esse erro.",
        recp("data"),
        (ASS.format(n=171),)),
    "172": mc(
        "Blocos retangulares iguais estão empilhados num jogo. O plano **α** (vertical, ao fundo) é perpendicular ao plano **β** (o chão), e cada bloco tem uma face paralela a α. Faces verticais da mesma cor estão no mesmo plano.\n\nA pergunta: qual figura mostra a **projeção ortogonal** do empilhamento sobre o plano **α**?",
        "A projeção ortogonal sobre α é a \"sombra\" que a pilha faria em α com luz chegando **perpendicularmente** a esse plano. Na prática: olhe a pilha **de frente para α**, ignorando a profundidade.\n\nComo fazer:\n1. vá camada por camada, de baixo para cima;\n2. em cada camada, veja que trecho **horizontal** (paralelo a α e ao chão) os blocos ocupam;\n3. empilhe esses trechos: onde há bloco, a projeção é cheia; onde não há, fica um recorte.\n\nAs cores ajudam: faces de mesma cor estão no mesmo plano, então indicam blocos alinhados na direção paralela a α. Seguindo esse procedimento, a silhueta correta é a da alternativa **E**.",
        {"A": "Mostra uma silhueta incompatível com a ocupação das camadas vista de frente para α.",
         "B": "Também não corresponde à vista de frente para α; pode vir de olhar a pilha por outro lado.",
         "C": "Tem recortes em posições que não batem com as camadas da pilha.",
         "D": "Tem um bloco saliente no alto, à direita, que não aparece na vista de frente para α."},
        "Projeção ortogonal = **vista sem profundidade**. Escolha a direção certa (perpendicular ao plano pedido) e reconstrua camada por camada.",
        [rec("proj_ort", "correta"), rec("vistas", "dica"), rec("mem172", "analise", "Memorize Vestibular"), rec("mtx172", "A", "MaTRIx")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Projeção ortogonal de uma pilha de blocos sobre um plano vertical")],
        "**Objetivo:** visualizar a projeção ortogonal de um sólido composto.\n\n**O que facilita:** as cores indicam faces coplanares.\n\n**O que dificulta:** é uma questão de visualização espacial, sem conta; é fácil confundir a vista sobre α com a vista lateral ou superior.\n\n**Observação:** as descrições dos distratores nesta ficha são gerais; para conferir cada silhueta, use as resoluções indicadas e, se possível, monte a pilha com blocos reais.",
        "Monte a pilha com blocos de madeira, caixas de fósforo ou peças de montar e projete com uma lanterna sobre uma parede (luz bem distante). Os alunos desenham a sombra e comparam com as alternativas.",
        "Projeções ortogonais (vistas frontal, lateral e superior) são a base do desenho técnico usado em engenharia, arquitetura e fabricação de peças.",
        recp("proj_ort", "vistas"),
        (MEM.format(n=172), MTX.format(n=172))),
    "173": mc(
        "Um teste de 5 questões (5 alternativas cada) classificou candidatos em grupos pela nota: N0 (nota 0) até N5 (nota 5).\n- **Gráfico 1:** porcentagem de cada grupo que marcou cada alternativa na **questão 1** (faltam os valores de N4 e N5 na alternativa D);\n- **Gráfico 2:** distribuição dos candidatos: N0 20%, N1 15%, N2 15%, N3 30%, N4 10%, N5 10%.\n\nA pergunta: que percentual de candidatos **acertou** a questão 1?",
        "**1. Qual é a alternativa correta?** Quem tirou **5** acertou **tudo**. No gráfico, o grupo N5 tem 0% em A, B, C e E. Então **100% do N5 marcou D**: a resposta certa é **D**.\n\n**2. Percentual de cada grupo que marcou D:**\n- N0: 0%; N1: 10%; N2: 20%; N3: 25% (lidos no gráfico);\n- N4: 100% − (0 + 5 + 20 + 15)% = **60%** (A 0%, B 5%, C 20%, E 15%);\n- N5: **100%**.\n\n**3. Média ponderada pelo tamanho dos grupos:**\n0,20·0 + 0,15·0,10 + 0,15·0,20 + 0,30·0,25 + 0,10·0,60 + 0,10·1 = 0 + 0,015 + 0,03 + 0,075 + 0,06 + 0,10 = **0,28 = 28%**. Resposta **E**.",
        {"A": "10% é só a contribuição do grupo N5 (10% de candidatos, todos acertando).",
         "B": "12% não inclui todos os grupos; esquece contribuições de N1 a N4 em parte.",
         "C": "16% soma apenas N4 e N5 (6% + 10%), esquecendo os outros grupos que também marcaram D.",
         "D": "25% é o percentual do grupo N3, não o total ponderado."},
        "Primeiro descubra a **resposta certa** pelo grupo que acertou tudo (N5). Depois faça a **média ponderada**: percentual de cada grupo × peso do grupo.",
        [rec("media", "dica"), rec("mem173", "analise", "Memorize Vestibular"), rec("ass173", "C", "Plataforma Assaad"), rec("pol173", "correta", "Poliedro")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de gráfico de linhas por grupo e gráfico de setores"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média ponderada de percentuais"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Porcentagem de porcentagem")],
        "**Objetivo:** combinar informações de dois gráficos e calcular uma média ponderada.\n\n**O que facilita:** os valores são lidos em linhas de grade.\n\n**O que dificulta:** muito: deduzir que a alternativa correta é D pelo grupo N5, completar o dado que falta de N4 (60%) e ponderar pelos tamanhos dos grupos. As justificativas de A a D são reconstruções prováveis.\n\n**Contexto:** gráficos desse tipo (escolha por faixa de nota) são usados na análise de itens de provas, inclusive pela teoria de resposta ao item.",
        "Mostre como professores podem usar esse gráfico para descobrir qual alternativa \"enganou\" mais os alunos medianos. Peça que a turma identifique o distrator mais atraente para o grupo N3 (C, com 30%).",
        "Análises de itens como esta ajudam a avaliar se uma questão discrimina bem quem sabe e quem não sabe; é parte da construção de provas de larga escala.",
        recp("media"),
        (MEM.format(n=173), ASS.format(n=173), MTX.format(n=173), POL.format(n=173))),
    "174": mc(
        "O esquema mostra as estradas entre **P e Q** (3 estradas) e entre **S e T** (2 estradas). As estradas de **Q a R** e de **R a S** foram omitidas, mas sabe-se que há **mais estradas de Q a R** do que de R a S. Uma viagem P → Q → R → S → T tem **30 rotas** possíveis.\n\nA pergunta: qual expressão dá o número de estradas de Q a R?",
        "Pelo princípio multiplicativo, o número de rotas é o **produto** das opções em cada trecho:\n\n3 × (Q→R) × (R→S) × 2 = 30 → (Q→R) × (R→S) = 30 ÷ (3 × 2) = **5**.\n\nComo 5 só se escreve como 5 × 1 (com números inteiros) e Q→R tem **mais** estradas, Q→R = **5** e R→S = 1.\n\nLogo, Q→R = **30/(3×2)**. Resposta **A**.",
        {"B": "30/(3+2) soma as estradas dos trechos conhecidos; rotas em sequência se **multiplicam**.",
         "C": "30/2 esquece o trecho P→Q (3 estradas).",
         "D": "30 − (3×2) subtrai, como se as rotas se somassem trecho a trecho.",
         "E": "30 − (3+2) mistura soma e subtração, sem base no princípio multiplicativo."},
        "Escolhas **em sequência** (um trecho **e** depois outro) se **multiplicam**. Para achar um fator desconhecido, **divida** o total pelos fatores conhecidos.",
        [rec("pfc", "correta"), rec("mem174", "analise", "Memorize Vestibular"), rec("mtx174", "B", "MaTRIx")],
        [cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Princípio multiplicativo com fator desconhecido")],
        "**Objetivo:** aplicar o princípio multiplicativo de forma inversa (descobrir um fator).\n\n**O que facilita:** as alternativas estão em forma de expressão, sem exigir o valor final.\n\n**O que dificulta:** usar a informação \"mais estradas de Q a R\" para decidir que R→S = 1 e Q→R = 5.",
        "Desenhe um mapa com cidades e estradas e peça que os alunos contem rotas em voz alta, depois verifiquem com o produto. Em seguida, apague um trecho e peça que descubram quantas estradas ele tinha.",
        "Aplicativos de rota avaliam muitas combinações de caminhos; a contagem de rotas cresce multiplicativamente, por isso usam algoritmos para não testar todas.",
        recp("pfc"),
        (MEM.format(n=174), MTX.format(n=174))),
    "175": mc(
        "Um quadro do Inmetro recomenda a **densidade do colchão** (D-20 a D-36) conforme a **massa** (linhas) e a **altura** (colunas) da pessoa. Quando há duas opções, a **em negrito** é a mais adequada.\n\nA pergunta: qual a densidade mais adequada para uma pessoa de **71 kg** e **1,71 m**?",
        "**1. Linha:** 71 kg está na faixa **71 a 80**.\n\n**2. Coluna:** 1,71 m está na faixa **1,71 a 1,80**.\n\n**3. Cruzamento:** a célula mostra **D-30** (em negrito) ou D-33. A mais adequada é a em negrito: **D-30**. Resposta **C**.",
        {"A": "D-26 é recomendada para pessoas mais leves e mais baixas (por exemplo, 61–70 kg e até 1,70 m).",
         "B": "D-28 aparece na linha 61–70 kg ou na coluna 1,61–1,70 m; quem marca B errou uma das faixas (por exemplo, colocou 1,71 m na faixa até 1,70).",
         "D": "D-33 está na célula certa, mas **não** é a opção em negrito.",
         "E": "D-36 é para pessoas acima de 1,90 m e com 81 kg ou mais."},
        "Em tabelas de dupla entrada, ache a **linha** e a **coluna** com cuidado nos limites das faixas (1,71 já está em \"1,71 a 1,80\").",
        [rec("mem175", "analise", "Memorize Vestibular"), rec("ass175", "B", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de tabela de dupla entrada com faixas")],
        "**Objetivo:** localizar informação numa tabela de dupla entrada com intervalos.\n\n**O que facilita:** não há contas.\n\n**O que dificulta:** os valores estão exatamente no início das faixas (71 kg e 1,71 m), e a célula tem duas opções; é preciso usar o critério do negrito.",
        "Peça que cada aluno encontre a densidade recomendada para alguém da família (com consentimento) e discuta por que a tabela usa massa e altura juntas.",
        "Tabelas de densidade de colchões foram divulgadas pelo Inmetro para orientar consumidores; certificação de produtos é um tema de direito do consumidor.",
        [],
        (MEM.format(n=175), ASS.format(n=175))),
    "176": mc(
        "O tampo de uma mesa é a região comum a três círculos de **raio 1,20 m**, cada um centrado num vértice do triângulo equilátero ABC (lado 1,20 m). Essa figura é um **triângulo de Reuleaux**. Quer-se a toalha de **menor área** que cubra o tampo e **sobre pelo menos 20 cm** em todo o contorno. Opções: círculos de diâmetro 1,60 m ou 1,76 m; quadrados de lado 1,60 m ou 1,76 m; triângulo equilátero de lado 1,60 m. Use √3 ≈ 1,7.",
        "**1. Círculo necessário:** o centro da mesa é o centro do triângulo ABC. A distância do centro a um vértice é 2/3 da altura: altura = 1,20 × √3/2 ≈ 0,6 × 1,7 = 1,02 m; 2/3 de 1,02 = **0,68 m**. Os vértices são os pontos mais distantes do centro. Com a sobra de 0,20 m, a toalha redonda precisa de raio 0,68 + 0,20 = **0,88 m** → diâmetro **1,76 m** (modelo II). O de 1,60 m (raio 0,80) é pequeno.\n\n**2. Quadrado:** o tampo tem **largura constante** 1,20 m em qualquer direção; com 0,20 m de cada lado, cabe num quadrado de **1,60 m** (modelo III). Mas a área do quadrado é 1,60² = **2,56 m²**.\n\n**3. Comparar áreas:** círculo II: 3 × 0,88² ≈ **2,32 m²** (com π = 3; mesmo com π = 3,14 dá ≈ 2,43 m²), menor que 2,56 m². O triângulo de 1,60 m não cobre a figura com a sobra pedida.\n\nA menor toalha adequada é o **modelo II**. Resposta **B**.",
        {"A": "Diâmetro 1,60 m dá raio 0,80 m, menor que os 0,88 m necessários para cobrir os vértices com a sobra de 20 cm.",
         "C": "O quadrado de 1,60 m cobre o tampo com a sobra, mas tem área maior (2,56 m²) que o círculo de 1,76 m.",
         "D": "O quadrado de 1,76 m também cobre, mas tem área ainda maior.",
         "E": "Um triângulo equilátero de 1,60 m de lado é pequeno: não cobre os arcos do tampo com 20 cm de sobra."},
        "Para cobrir uma figura com um círculo, ache o **ponto mais distante do centro**. Depois compare as **áreas** das opções que funcionam.",
        [rec("reuleaux", "enunciado"), rec("largura_const", "dica"), rec("mem176", "analise", "Memorize Vestibular"), rec("mtx176", "C", "MaTRIx")],
        [cl(MAT, "Conhecimentos geométricos", "circunferências", "Círculo que cobre um triângulo de Reuleaux com margem"),
         cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Comparação de áreas de círculo e quadrado"),
         cl(MAT, "Conhecimentos geométricos", "relações métricas nos triângulos", "Altura e centro do triângulo equilátero")],
        "**Objetivo:** decidir entre formas geométricas pela cobertura e pela área.\n\n**O que facilita:** as opções são poucas.\n\n**O que dificulta:** muito: reconhecer o centro da figura, calcular a distância aos vértices com √3 ≈ 1,7 e comparar dois modelos que funcionam (círculo II e quadrado III).\n\n**Observação para o professor:** o resultado depende da aproximação usada. Com √3 ≈ 1,7 na altura, o raio exigido fica em 0,88 m (exatamente o do modelo II); um cálculo com √3 mais preciso dá cerca de 0,89 m. A questão foi construída para a aproximação dada no enunciado.",
        "Construa um triângulo de Reuleaux com compasso e mostre que ele \"rola\" entre duas réguas paralelas como um círculo (largura constante). Depois peça que os alunos testem toalhas de papel em escala.",
        "O triângulo de Reuleaux aparece em tampas de bueiro, em brocas que fazem furos quase quadrados e no rotor do motor Wankel.",
        recp("reuleaux", "largura_const"),
        (MEM.format(n=176), ASS.format(n=176), MTX.format(n=176))),
    "177": mc(
        "Um reservatório tem **480 milhões de m³** de volume útil e **30 milhões de m³** de reserva técnica. No consumo atual, **toda** essa água (510 milhões) acabaria em **30 dias**. Quer-se reduzir o consumo diário para que, ao fim dos 30 dias, ainda restem **25% do volume útil** mais a reserva técnica.\n\nA pergunta: de quanto deve ser a redução diária, em milhões de m³?",
        "**1. Consumo atual:** 510 ÷ 30 = **17** milhões de m³ por dia.\n\n**2. Água que pode ser usada:** 75% do volume útil (para sobrar 25%): 0,75 × 480 = **360** milhões; a reserva técnica não é usada.\n\n**3. Novo consumo:** 360 ÷ 30 = **12** milhões de m³ por dia.\n\n**4. Redução:** 17 − 12 = **5,00** milhões de m³ por dia. Resposta **B**.",
        {"A": "5,25 aparece se o consumo atual for calculado só com o volume útil e a reserva entrar em outra etapa de forma errada.",
         "C": "4,25 = 17 × 25%: aplica os 25% ao consumo diário, não ao volume útil.",
         "D": "4,00 = 16 − 12: calcula o consumo atual só com o volume útil (480 ÷ 30 = 16), esquecendo que a reserva técnica também seria consumida.",
         "E": "3,00 não corresponde a um cálculo coerente com os dados."},
        "Separe bem as partes: **o que existe hoje** (útil + reserva), **o que pode ser usado** (75% do útil) e **em quanto tempo** (30 dias).",
        [rec("volume_morto", "enunciado"), rec("crise_hidrica", "dica"), rec("mem177", "analise", "Memorize Vestibular"), rec("ass177", "D", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Porcentagem do volume útil de um reservatório"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Consumo médio diário")],
        "**Objetivo:** interpretar um problema com porcentagem e taxa média diária.\n\n**O que facilita:** os números dão divisões exatas.\n\n**O que dificulta:** lembrar que o consumo **atual** inclui a reserva técnica (510 ÷ 30), mas o novo consumo usa só 75% do volume útil. A alternativa D é o erro de quem calcula o consumo atual só com o volume útil. As justificativas de A e E são reconstruções prováveis.",
        "Use dados reais do nível dos reservatórios da sua região (publicados pelas companhias de saneamento) e peça que os alunos calculem por quantos dias a água duraria no consumo atual.",
        "Na crise hídrica de São Paulo (2014–2016), o Sistema Cantareira chegou a usar o volume morto (reserva técnica); a redução do consumo foi uma das medidas adotadas.",
        recp("volume_morto", "crise_hidrica"),
        (MEM.format(n=177), ASS.format(n=177), MTX.format(n=177))),
    "178": mc(
        "Um quarto em forma de paralelepípedo tem **altura 2,8 m**, **largura 3 m** e **comprimento desconhecido (c)**. Serão pintados as **quatro paredes e o teto**, exceto **uma porta** (1 m × 2,20 m) e **duas janelas** (1,5 m × 1 m cada). A área pintada é **41,7 m²**.\n\nA pergunta: qual é o comprimento do quarto?",
        "**Paredes:** duas de 3 × 2,8 = 8,4 m² cada → **16,8 m²**; duas de c × 2,8 → **5,6c**.\n\n**Teto:** 3 × c = **3c**.\n\n**Aberturas:** porta 2,2 m² + janelas 2 × 1,5 = 3 m² → **5,2 m²**.\n\n**Equação:** 16,8 + 5,6c + 3c − 5,2 = 41,7 → 11,6 + 8,6c = 41,7 → 8,6c = 30,1 → **c = 3,5 m**. Resposta **B**.",
        {"A": "2,8 m é a altura do quarto, não o comprimento.",
         "C": "4,4 m aparece se o teto e as aberturas forem esquecidos na conta.",
         "D": "5,1 m não corresponde a uma montagem coerente da equação.",
         "E": "5,3 m aparece se o teto for esquecido (só paredes menos aberturas)."},
        "Liste **todas** as superfícies pintadas (4 paredes + teto, **sem** o piso) e **desconte** porta e janelas antes de montar a equação.",
        [rec("prisma", "dica"), rec("ass178", "analise", "Plataforma Assaad"), rec("des178", "E", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Área lateral e do teto de um paralelepípedo com aberturas"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Equação do 1º grau para a medida desconhecida")],
        "**Objetivo:** modelar a área a pintar de um cômodo e resolver uma equação do 1º grau.\n\n**O que facilita:** o resultado é exato (3,5).\n\n**O que dificulta:** organizar todas as parcelas (duas paredes com c, teto com c, aberturas). Segundo resolução divulgada pela Plataforma Assaad, esquecer o teto leva a cerca de 5,3 m e esquecer também as aberturas, a cerca de 4,4 m. A justificativa de D é uma reconstrução provável.",
        "Meça a sala de aula e calcule quantos litros de tinta seriam necessários para pintá-la (rendimento informado na lata). Os alunos percebem por que portas e janelas são descontadas.",
        "Pintores e lojas de material de construção calculam a área a pintar exatamente assim para orçar tinta e mão de obra.",
        recp("prisma"),
        (ASSP.format(p=86410), DES + "a-medida-do-comprimento-do-quarto-em-metro-e/")),
    "179": mc(
        "Um gráfico em malha quadriculada mostra as vendas de imóveis em **janeiro** e **fevereiro** (cada linha da malha vale 500 unidades, com 3.500 marcado no eixo). Para o segundo semestre, a estimativa é **E(n) = 1.500 + 2.000 · log₁₀(1 + n)**, com n = número do mês. Dados: log 12 = 1,079 e log 13 = 1,114.\n\nA pergunta: em quantas unidades a média estimada do **último bimestre** (novembro e dezembro) supera a média do **primeiro bimestre**?",
        "**1. Primeiro bimestre (gráfico):** janeiro = **2.000** (4 linhas de 500) e fevereiro = **3.000** (6 linhas). Média = **2.500**.\n\n**2. Último bimestre (função):**\n- novembro (n = 11): E = 1.500 + 2.000 × log 12 = 1.500 + 2.158 = **3.658**;\n- dezembro (n = 12): E = 1.500 + 2.000 × log 13 = 1.500 + 2.228 = **3.728**;\n- média = (3.658 + 3.728) ÷ 2 = **3.693**.\n\n**3. Diferença:** 3.693 − 2.500 = **1.193**. Resposta **B**.",
        {"A": "1.079 é o valor de log 12 multiplicado por 1.000, sem aplicar a função completa.",
         "C": "3.688 não é a diferença; aproxima-se da média estimada do último bimestre (3.693) com algum erro de conta.",
         "D": "10.000 não corresponde a nenhuma média dos dados.",
         "E": "20.000 também não corresponde aos dados; pode vir de esquecer de dividir somas ou usar escala errada no gráfico."},
        "Atenção ao índice: novembro é n = 11, então usa-se log(1 + 11) = **log 12**. O enunciado dá exatamente os logs que você precisa.",
        [rec("log_comum", "correta"), rec("logaritmo", "dica"), rec("ass179", "analise", "Plataforma Assaad"), rec("des179", "C", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função logarítmica de estimativa de vendas"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Comparação de médias bimestrais"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de gráfico em malha quadriculada")],
        "**Objetivo:** combinar leitura de gráfico, cálculo com função logarítmica e médias.\n\n**O que facilita:** os logaritmos necessários são dados.\n\n**O que dificulta:** descobrir a escala da malha (500 por linha, a partir do 3.500) e usar n + 1 dentro do logaritmo. As justificativas dos distratores são reconstruções prováveis.",
        "Peça que os alunos calculem E(6) e E(9) e confiram com o gráfico (E(9) = 1.500 + 2.000 × log 10 = 3.500, o ponto marcado). Discuta por que o crescimento logarítmico vai \"desacelerando\".",
        "Modelos logarítmicos aparecem quando algo cresce rápido no início e depois se estabiliza, como a adoção de produtos e algumas curvas de aprendizado.",
        recp("log_comum", "logaritmo"),
        (ASSP.format(p=86411), DES + "em-quantas-unidades-a-media-de-vendas-estimada-para-o-ultimo/")),
    "180": mc(
        "Uma câmera P anda sobre um trilho em **quarto de circunferência** (raio 2 m, centro O), de M até N, em **30 segundos**, com velocidade angular constante. Ela capta o segmento **OT** sobre a semirreta s (que sai de O, perpendicular a OM). Pelas figuras, T é onde a reta que passa por P, **perpendicular a OP**, corta s.\n\nA pergunta: qual gráfico mostra o comprimento c = OT ao longo do tempo?",
        "**1. Ângulo:** em 30 s a câmera percorre 90°: o ângulo θ entre OM e OP é **θ = 3t** (graus).\n\n**2. Triângulo OPT:** é retângulo em P, com OP = 2 (raio). O ângulo entre OP e a semirreta s é 90° − θ. Então cos(90° − θ) = OP/OT → **OT = 2 / sen θ = 2 / sen(3t)**.\n\n**3. Comportamento:**\n- logo no início (θ perto de 0), sen θ é quase 0 → OT é **enorme** (a reta quase não encontra s);\n- conforme t aumenta, OT **diminui** cada vez mais devagar;\n- em t = 30 s (θ = 90°), OT = 2/1 = **2 m** (T coincide com N).\n\nO gráfico é uma **curva decrescente**, que começa muito alta e se aproxima de **2** em t = 30. Resposta **E**.",
        {"A": "Mostra só um traço vertical em t = 30, sem descrever como OT varia ao longo dos 30 segundos.",
         "B": "Reta decrescente até **zero**: OT nunca chega a 0 (o menor valor é 2 m) e não diminui em linha reta.",
         "C": "Reta decrescente até 2: o ponto final está certo, mas a variação não é linear (depende de 1/sen θ).",
         "D": "Curva com o formato certo, mas terminando em **0**; no fim, OT vale o raio, 2 m."},
        "Em problemas com ângulo que varia, escreva o comprimento com **seno, cosseno ou tangente** e analise os extremos (início e fim) antes de escolher o gráfico.",
        [rec("tangentes", "enunciado"), rec("secante", "correta"), rec("mem180", "analise", "Memorize Vestibular"), rec("mtx180", "C", "MaTRIx"), rec("pol180", "D", "Poliedro")],
        [cl(MAT, "Conhecimentos algébricos", "relações no ciclo trigonométrico e funções trigonométricas", "Comprimento OT = 2/sen θ e seu gráfico"),
         cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Escolha de gráfico pelo comportamento nos extremos"),
         cl(MAT, "Conhecimentos geométricos", "trigonometria do ângulo agudo", "Triângulo retângulo formado por raio e tangente")],
        "**Objetivo:** modelar uma grandeza geométrica que varia com um ângulo e reconhecer o gráfico.\n\n**O que facilita:** as figuras em 0, 10 e 15 s mostram T se aproximando de N.\n\n**O que dificulta:** muito: montar o triângulo retângulo (raio perpendicular à reta em P), escrever OT em função do ângulo e analisar os extremos. As alternativas C e D separam quem acerta só o valor final de quem acerta só a forma da curva.\n\n**Observação:** as descrições dos gráficos A a E foram feitas a partir das figuras das alternativas.",
        "Use um software de geometria dinâmica: arraste P sobre o arco e registre OT numa tabela. Os alunos plotam os pontos e veem a curva \"despencar\" e se estabilizar em 2.",
        "Câmeras de vigilância e radares que giram em trilhos ou eixos precisam desse tipo de cálculo para saber que trecho do terreno estão cobrindo em cada instante.",
        recp("tangentes", "secante"),
        (MEM.format(n=180), MTX.format(n=180), POL.format(n=180))),
}

salvar(PROVA, F)
