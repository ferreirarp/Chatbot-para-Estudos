#!/usr/bin/env python3
"""ENEM 2019, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 171 a 180.

As fichas foram resolvidas por dois caminhos (regra 8), com contas refeitas em Python. Numa sessão
posterior, a resolução publicada de cada questão (Plataforma Assaad; Q149 no Estratégia Vestibulares)
apareceu em busca e foi acrescentada aos recursos; o gabarito delas coincide com o oficial.
"""
from base import cl, mc, novo, rec, recp, salvar
from r2019rea_D2_comum import inep

PROVA = "2019_reaplicacao_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

novo("ag_mat_razao19ppl", "Razão, proporção e porcentagem: ENEM PPL 2019 (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/matematica/razao-proporcao-e-porcentagem-2019-ppl.php", "apostila")
novo("ag_mat_geo19ppl", "Geometria: questões do ENEM PPL 2019 (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/matematica/geometria-2019-ppl.php", "apostila")


# resoluções comentadas da Plataforma Assaad: cada URL apareceu num resultado de busca com título
# "Questão N ... ENEM 2019 PPL" e resumo batendo com o enunciado e o gabarito desta questão
ASS = {
    171: "https://plataformaassaad.com.br/questao-171-caderno-azul-do-enem-ppl-2019/",
    172: "https://plataformaassaad.com.br/questao-172-caderno-azul-do-enem-ppl-2019/",
    173: "https://plataformaassaad.com.br/questao-173-caderno-azul-do-enem-ppl-2019/",
    174: "https://plataformaassaad.com.br/questao-174-caderno-azul-do-enem-ppl-2019/",
    175: "https://plataformaassaad.com.br/questao-175-caderno-azul-do-enem-ppl-2019/",
    176: "https://plataformaassaad.com.br/questao-176-caderno-azul-do-enem-ppl-2019/",
    177: "https://plataformaassaad.com.br/questao-177-caderno-azul-do-enem-ppl-2019/",
    178: "https://plataformaassaad.com.br/questao-178-caderno-azul-do-enem-ppl-2019/",
    179: "https://plataformaassaad.com.br/questao-179-caderno-azul-do-enem-ppl-2019/",
    180: "https://plataformaassaad.com.br/questao-180-caderno-azul-do-enem-ppl-2019/",
}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2019 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")

# frase da análise quando há resolução publicada (substitui a antiga frase de "sem resolução")
RES = ("\n\n**Resolução publicada:** a resolução comentada desta questão (link nos recursos) apareceu numa busca, "
       "e o gabarito que ela indica coincide com o oficial; mesmo assim resolvi por dois caminhos diferentes, "
       "descritos acima, e refiz as contas em Python.")

F = {
    "171": mc(
        "Cinco lojas vendem o mesmo produto:\n- Loja 1: 20% de desconto, que **equivale a R$ 720**, + R$ 70 de frete;\n- Loja 2: 20% de desconto, que equivale a R$ 740, + R$ 50;\n- Loja 3: 20% de desconto, que equivale a R$ 760, + R$ 80;\n- Loja 4: 15% de desconto, que equivale a R$ 710, + R$ 10;\n- Loja 5: 15% de desconto, que equivale a R$ 690, sem frete.\n\nA pergunta: em que loja o preço total é menor?",
        "O valor em reais é o **desconto**, não o preço final. Então:\n- Loja 1: preço cheio 720 ÷ 0,20 = 3 600 → paga 3 600 − 720 + 70 = **R$ 2 950**;\n- Loja 2: 740 ÷ 0,20 = 3 700 → 2 960 + 50 = **R$ 3 010**;\n- Loja 3: 760 ÷ 0,20 = 3 800 → 3 040 + 80 = **R$ 3 120**;\n- Loja 4: 710 ÷ 0,15 ≈ 4 733 → ≈ 4 023 + 10 = **≈ R$ 4 033**;\n- Loja 5: 690 ÷ 0,15 = 4 600 → 3 910 + 0 = **R$ 3 910**.\n\nMenor total: **loja 1**. Resposta **A**.\n\nConferência pelo atalho: com 20% de desconto, paga-se 4 vezes o desconto (80% = 4 × 20%); com 15%, paga-se 85/15 ≈ 5,67 vezes o desconto. Loja 1: 4 × 720 + 70 = 2 950.",
        {"B": "Loja 2: R$ 3 010, R$ 60 a mais que a loja 1 (o frete menor não compensa o preço maior).",
         "C": "Loja 3: R$ 3 120.",
         "D": "Loja 4: cerca de R$ 4 033. Quem lê R$ 710 como preço final soma 720 e acha que ela é a segunda mais barata.",
         "E": "Loja 5 parece a mais barata se se ler R$ 690 como **preço final** (sem frete); mas R$ 690 é o desconto de 15%, e o preço pago é R$ 3 910 (conferido)."},
        "\"Desconto de 20% que equivale a R$ 720\": R$ 720 é o desconto. Qual é então o preço cheio? E o preço pago?",
        [rec("ass171", "correta", "Plataforma Assaad"), rec("ag_mat_razao19ppl", "dica", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Preço original a partir do valor do desconto"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação de preços totais com frete")],
        "**Objetivo:** interpretar \"desconto que equivale a\" e reconstruir o preço pago.\n\n**O que facilita:** as contas por 0,20 e 0,15 são simples.\n\n**O que dificulta:** a leitura: quem toma os valores como preço final escolhe a loja 5 (E). Resolvi reconstruindo o preço cheio e pelo atalho \"preço pago = desconto × (100 − p)/p\"." + RES + "\n\n" + inep(171),
        "Leve anúncios reais de promoções e peça que a turma calcule o preço original a partir do valor do desconto anunciado.",
        "O Código de Defesa do Consumidor exige que o preço à vista e as condições de promoção sejam informados de forma clara; anúncios ambíguos podem ser questionados no Procon.",
        recp("ag_mat_razao19ppl"),
        ("https://plataformaassaad.com.br/questao-171-caderno-azul-do-enem-ppl-2019/",)),
    "172": mc(
        "Repelentes eletrônicos (duração em dias; horas de uso por dia; preço):\n- I: 30 dias; 12 h; R$ 12\n- II: 32 dias; 9 h; R$ 9\n- III: 40 dias; 10 h; R$ 10\n- IV: 44 dias; 8 h; R$ 11\n- V: 48 dias; 8 h; R$ 12\n\nA pessoa vai usá-lo **8 horas por dia** e quer o **menor custo diário**.\n\nA pergunta: qual tipo comprar?",
        "A duração depende do total de **horas** de uso. Total de horas e dias de uso a 8 h/dia:\n- I: 30 × 12 = 360 h → 45 dias → 12 ÷ 45 ≈ **R$ 0,27/dia**\n- II: 32 × 9 = 288 h → 36 dias → 9 ÷ 36 = **R$ 0,25/dia**\n- III: 40 × 10 = 400 h → 50 dias → 10 ÷ 50 = **R$ 0,20/dia**\n- IV: 44 × 8 = 352 h → 44 dias → 11 ÷ 44 = **R$ 0,25/dia**\n- V: 48 × 8 = 384 h → 48 dias → 12 ÷ 48 = **R$ 0,25/dia**\n\nMenor custo: **tipo III**. Resposta **C**.\n\nConferência pelo preço por hora: III custa 10 ÷ 400 = R$ 0,025/h, o menor; os demais ficam entre 0,031 e 0,033.",
        {"A": "O tipo I tem a maior duração em horas por dia (12 h), mas a 8 h/dia custa ≈ R$ 0,27 por dia, o mais caro.",
         "B": "O tipo II tem o **menor preço** (R$ 9), mas dura só 288 h: R$ 0,25 por dia.",
         "D": "O tipo IV custa R$ 0,25 por dia; quem divide preço por dias de duração sem converter as horas acha um empate com III e V (0,25), mas III é mais barato de verdade.",
         "E": "O tipo V tem a **maior duração em dias** (48), mas custa R$ 0,25 por dia."},
        "Converta tudo para **horas totais** de funcionamento; depois veja quantos dias de 8 h cada um dura.",
        [rec("ass172", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Custo por dia a partir de duração em horas"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Comparação de opções numa tabela")],
        "**Objetivo:** usar grandezas proporcionais (horas totais) para comparar custo.\n\n**O que facilita:** os números dão divisões exatas.\n\n**O que dificulta:** perceber que \"duração em dias\" vale para o uso indicado no rótulo, e não para 8 h/dia. Quem divide preço por dias do rótulo encontra empate entre III, IV e V (0,25). Resolvi pelo custo por dia de 8 h e pelo custo por hora." + RES + "\n\n" + inep(172),
        "Peça que a turma compare duas marcas de pilha ou refil pelo custo por hora de uso, e não pelo preço da embalagem.",
        "Repelentes elétricos são aliados contra o Aedes aegypti dentro de casa; a Anvisa recomenda seguir o tempo de uso indicado no rótulo.",
        recp("aedes"),
        ("https://plataformaassaad.com.br/questao-172-caderno-azul-do-enem-ppl-2019/",)),
    "173": mc(
        "O gráfico mostra três respostas funcionais de predadores (f, g, h) em função da densidade de presas, com marcas A, B, C, D, E no eixo horizontal. f (linha contínua) sobe rápido e depois se achata; g (traço-ponto) cruza f perto de **B** e fica acima dela até E; h (tracejada) cruza f em **C** e fica acima dela até E (cruza g perto de D).\n\nA pergunta: qual o maior intervalo em que f(x) é **menor que g(x) e h(x) ao mesmo tempo**?",
        "- **f < g** a partir do cruzamento perto de B, até E.\n- **f < h** a partir do cruzamento em C, até E.\n\nAs duas condições ao mesmo tempo valem na interseção: **(C; E)**. Resposta **E**.\n\nConferência ponto a ponto: em x = D, f ≈ 0,78, g ≈ h ≈ 0,88, ambos acima de f ✔; em x entre B e C, h fica abaixo de f ✘.",
        {"A": "Em (0; B), f é a **maior** das três funções.",
         "B": "Em (B; C), f já é menor que g, mas ainda é **maior** que h.",
         "C": "(B; E) é o intervalo em que f < g, mas entre B e C a função h está abaixo de f.",
         "D": "(C; D) satisfaz as condições, mas **não é o maior** intervalo: elas continuam valendo até E."},
        "Ache onde f fica abaixo de g, depois onde fica abaixo de h, e pegue o trecho comum.",
        [rec("ass173", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Comparação de funções pelo gráfico (interseção de intervalos)"),
         cl(BIO, "Ecologia e ciências ambientais", "Dinâmica de populações", "Resposta funcional no modelo predador-presa")],
        "**Objetivo:** comparar três funções num gráfico e combinar condições.\n\n**O que facilita:** as marcas no eixo coincidem com os cruzamentos.\n\n**O que dificulta:** exigir as duas condições **ao mesmo tempo** e pegar o **maior** intervalo (D é parte da resposta). Resolvi pelos cruzamentos e conferi em pontos de teste." + RES + "\n\n" + inep(173),
        "Projete o gráfico e peça que a turma pinte com cores diferentes onde f < g e onde f < h; a região com as duas cores é a resposta.",
        "Modelos de resposta funcional ajudam a prever o efeito de introduzir predadores no controle biológico de pragas.",
        [],
        ("https://plataformaassaad.com.br/questao-173-caderno-azul-do-enem-ppl-2019/",)),
    "174": mc(
        "No teto de uma sala (plano cartesiano, em metros) há duas câmeras: **câmera 1 em (3, 1)** e **câmera 2 em (2, 4)**. A câmera 3 deve ficar **equidistante** das duas. Relações: R1: y = x; R2: y = −3x + 5; R3: y = −3x + 10; R4: y = x/3 + 5/3; R5: y = x/3 + 1/10.\n\nA pergunta: qual relação descreve os pontos possíveis da câmera 3?",
        "Os pontos equidistantes de dois pontos formam a **mediatriz** do segmento que os une.\n\n**1. Ponto médio:** ((3 + 2)/2; (1 + 4)/2) = **(2,5; 2,5)**.\n\n**2. Inclinação do segmento:** (4 − 1)/(2 − 3) = **−3**; a mediatriz é perpendicular: inclinação **1/3**.\n\n**3. Reta:** y − 2,5 = (1/3)(x − 2,5) → y = x/3 + 5/3. É a **R4**. Resposta **D**.\n\nConferência por distâncias: o ponto (1, 2) está em R4 (1/3 + 5/3 = 2); distância à câmera 1: √(4 + 1) = √5; à câmera 2: √(1 + 4) = √5. ✔",
        {"A": "y = x passa pelo ponto médio (2,5; 2,5), mas não é perpendicular ao segmento; o ponto (0, 0) está nela e fica a √10 da câmera 1 e a √20 da câmera 2.",
         "B": "y = −3x + 5 tem a inclinação do **próprio segmento** (−3), não a perpendicular, e nem passa pelas câmeras.",
         "C": "y = −3x + 10 é a reta que **passa pelas duas câmeras** (3, 1) e (2, 4), e não a mediatriz.",
         "E": "Inclinação 1/3 está certa, mas o coeficiente linear 1/10 faz a reta não passar pelo ponto médio."},
        "Equidistante de dois pontos = **mediatriz**: passa pelo ponto médio e é perpendicular ao segmento.",
        [rec("ass174", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos/geométricos", "retas", "Equação da mediatriz de um segmento"),
         cl(MAT, "Conhecimentos algébricos/geométricos", "paralelismo e perpendicularidade, sistemas de equações", "Inclinações de retas perpendiculares (m₁·m₂ = −1)")],
        "**Objetivo:** reconhecer a mediatriz como lugar geométrico e escrever sua equação.\n\n**O que facilita:** as coordenadas são inteiras.\n\n**O que dificulta:** lembrar que a mediatriz é **perpendicular** (inclinação oposta e inversa). Resolvi pela equação da mediatriz e conferi com um ponto da reta e o cálculo das duas distâncias." + RES + "\n\n" + inep(174),
        "Marque dois pontos no chão da sala e peça que os alunos se posicionem equidistantes deles; a fila formada é a mediatriz.",
        "Sistemas de vigilância e de antenas de celular usam regiões de equidistância (diagramas de Voronoi) para definir a área coberta por cada equipamento.",
        [],
        ("https://plataformaassaad.com.br/questao-174-caderno-azul-do-enem-ppl-2019/",)),
    "175": mc(
        "Num trapézio isósceles ABCD (BC em cima, AD embaixo), M é o ponto médio de BC e P, Q dividem AD em **três partes iguais**. Os segmentos BP, PM, MQ e QC formam **cinco triângulos**: ABP, BPM, PMQ, MQC e QCD.\n\nA pergunta: qual razão BC/AD faz os cinco triângulos terem a mesma área?",
        "Todos os triângulos têm a mesma **altura** h (a do trapézio). Então a área depende só da base:\n- ABP, PMQ e QCD têm base em AD: **AD/3** cada.\n- BPM e MQC têm base em BC: **BC/2** cada.\n\nÁreas iguais ⇔ bases iguais: BC/2 = AD/3 → **BC/AD = 2/3**. Resposta **B**.\n\nConferência com números: AD = 9 e BC = 6 → bases 3, 3, 3 (em AD) e 3, 3 (em BC): cinco triângulos de área 3h/2.",
        {"A": "1/3 faria BC/2 = AD/6, metade das bases em AD: os triângulos de cima teriam metade da área dos de baixo.",
         "C": "2/5 não tem origem reproduzida (talvez a ideia de 2 triângulos em cima entre 5 no total); com ela, BC/2 = 0,2·AD, menor que AD/3, e os triângulos de cima ficariam menores.",
         "D": "3/5 também não iguala as bases: BC/2 = 0,3·AD, diferente de AD/3 ≈ 0,333·AD.",
         "E": "5/6 daria BC/2 ≈ 0,42·AD, maior que AD/3: os triângulos de cima ficariam maiores."},
        "Os cinco triângulos têm a **mesma altura**. Então áreas iguais exigem bases iguais.",
        [rec("ass175", "correta", "Plataforma Assaad"), rec("ag_mat_geo19ppl", "dica", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Área de triângulos de mesma altura"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Razão entre as bases de um trapézio")],
        "**Objetivo:** perceber que triângulos de mesma altura têm áreas proporcionais às bases.\n\n**O que facilita:** não é preciso conhecer a altura.\n\n**O que dificulta:** identificar as bases de cada triângulo (três em AD, duas em BC). Resolvi pela igualdade das bases e conferi com valores numéricos (AD = 9, BC = 6)." + RES + "\n\n" + inep(175),
        "Recorte um trapézio de papel com BC/AD = 2/3, trace os segmentos e recorte os cinco triângulos para comparar as áreas por sobreposição.",
        "A ideia de \"mesma altura, áreas proporcionais às bases\" é usada para dividir terrenos de forma justa entre herdeiros ou vizinhos.",
        recp("ag_mat_geo19ppl"),
        ("https://plataformaassaad.com.br/questao-175-caderno-azul-do-enem-ppl-2019/",)),
    "176": mc(
        "Número de médicos num município: **1980: 137**; **1985: 162**; **1995: 212**; **2010: 287**. Pretende-se manter o mesmo **crescimento linear**.\n\nA pergunta: qual a previsão para **2040**?",
        "**1. Taxa:** de 1980 a 1985, +25 em 5 anos = **5 médicos por ano** (confere: 1985 → 1995, +50 em 10 anos; 1995 → 2010, +75 em 15 anos).\n\n**2. Previsão:** de 2010 a 2040 são 30 anos → 287 + 30 × 5 = **437**. Resposta **C**.\n\nConferência pela função: M(t) = 137 + 5·(t − 1980) → M(2040) = 137 + 5 × 60 = 437.",
        {"A": "387 = 287 + 20 × 5: conta só 20 anos depois de 2010 (seria a previsão para 2030) (conferido).",
         "B": "424 = 137 + 287: soma o primeiro e o último valores, conta sem relação com o crescimento (conferido o número).",
         "D": "574 = 2 × 287: supõe que o número **dobra** em 30 anos, um crescimento que não é o linear observado (conferido).",
         "E": "711 = 137 + 2 × 287: não reproduzi um raciocínio natural que leve a isso; é bem acima do crescimento de 5 por ano."},
        "Ache quantos médicos são acrescentados por ano (é sempre o mesmo) e projete até 2040.",
        [rec("ass176", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função afim: taxa de crescimento constante"),
         cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Extrapolação linear (progressão aritmética)")],
        "**Objetivo:** reconhecer crescimento linear numa tabela com intervalos desiguais e extrapolar.\n\n**O que facilita:** a taxa é inteira (5 por ano).\n\n**O que dificulta:** os intervalos entre os anos são diferentes (5, 10, 15 anos); é preciso conferir a taxa em cada trecho. Resolvi a partir de 2010 e pela função a partir de 1980; os dois caminhos dão 437." + RES + "\n\n" + inep(176),
        "Dê à turma dados reais de população da cidade em anos diferentes e peça que verifiquem se o crescimento é aproximadamente linear.",
        "O Brasil ainda tem distribuição desigual de médicos; programas federais tentam levar profissionais a municípios do interior.",
        [],
        ("https://plataformaassaad.com.br/questao-176-caderno-azul-do-enem-ppl-2019/",)),
    "177": mc(
        "Vendas (unidades) de cinco produtos no 1º e no 2º semestre, após ações de marketing:\n- I: 350 → 600\n- II: 1 000 → 1 100\n- III: 4 000 → 4 500\n- IV: 850 → 1 200\n- V: 2 000 → 2 600\n\nO sucesso é medido pelo **aumento percentual** das vendas.\n\nA pergunta: qual ação foi mais bem-sucedida?",
        "Aumento percentual = (2º − 1º) ÷ 1º:\n- I: 250 ÷ 350 ≈ **71,4%**\n- II: 100 ÷ 1 000 = 10%\n- III: 500 ÷ 4 000 = 12,5%\n- IV: 350 ÷ 850 ≈ 41,2%\n- V: 600 ÷ 2 000 = 30%\n\nMaior: **produto I**. Resposta **A**.\n\nConferência pela razão 2º/1º: I = 1,71; IV = 1,41; V = 1,30; III = 1,125; II = 1,10.",
        {"B": "II teve o menor aumento percentual (10%).",
         "C": "III tem o maior volume de vendas, mas cresceu só 12,5%.",
         "D": "IV teve o segundo maior aumento (41,2%), atrás do I.",
         "E": "V teve o maior aumento **absoluto** (600 unidades), mas o critério é o aumento **percentual** (30%)."},
        "Compare quanto cada produto cresceu **em relação ao que vendia antes**, não em unidades.",
        [rec("ass177", "correta", "Plataforma Assaad"), rec("ag_mat_razao19ppl", "dica", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Aumento percentual versus aumento absoluto"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Comparação de dados em tabela")],
        "**Objetivo:** calcular e comparar variações percentuais.\n\n**O que facilita:** as contas são diretas.\n\n**O que dificulta:** não se deixar levar pelo maior aumento absoluto (V). Resolvi pelo aumento percentual e pela razão entre semestres." + RES + "\n\n" + inep(177),
        "Peça que a turma compare o crescimento de seguidores de dois perfis (um pequeno e um grande) em números absolutos e percentuais.",
        "Relatórios de empresas e notícias econômicas usam variação percentual para comparar setores de tamanhos muito diferentes.",
        recp("ag_mat_razao19ppl"),
        ("https://plataformaassaad.com.br/questao-177-caderno-azul-do-enem-ppl-2019/",)),
    "178": mc(
        "Um aluno fez a planta do bairro na **escala 1 : 500**. A ponte, que não foi medida na planta, tem **73 m** na realidade.\n\nA pergunta: quanto ela deve medir na planta, em cm?",
        "Escala 1 : 500 → cada 1 cm na planta vale 500 cm = 5 m na realidade.\n\n73 m = 7 300 cm → 7 300 ÷ 500 = **14,6 cm**. Resposta **C**.\n\nConferência: 73 m ÷ 5 m por cm = 14,6 cm.",
        {"A": "1,46 cm = 7 300 ÷ 5 000: usa escala 1 : 5 000 (um zero a mais) (conferido).",
         "B": "6,8 traz os algarismos de 7 300 − 500 = 6 800: **subtrai** o 500 da escala em vez de dividir, e ainda desloca a vírgula (conferido o número). Com 6,8 cm na planta, a ponte real teria só 34 m.",
         "D": "68 = 73 − 5: **subtrai** os 5 m que cada centímetro representa, em vez de dividir 73 m por 5 m (o mesmo erro de B, sem mexer na vírgula) (conferido). Com 68 cm na planta, a ponte real teria 340 m.",
         "E": "146 cm = 7 300 ÷ 50: usa escala 1 : 50 (conferido)."},
        "Converta 73 m em cm e divida pela escala (500).",
        [rec("ass178", "correta", "Plataforma Assaad"), rec("ag_mat_geo19ppl", "dica", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Escala 1 : 500 numa planta"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Conversão de metro para centímetro")],
        "**Objetivo:** aplicar escala com conversão de unidades.\n\n**O que facilita:** a conta é única.\n\n**O que dificulta:** converter m para cm antes de dividir. As medidas da figura (quadras de 20 × 8 cm, ruas de 9 cm) não são necessárias. Resolvi em cm e em \"metros por cm\"." + RES + "\n\n" + inep(178),
        "Peça que a turma faça a planta da escola numa escala escolhida e confira medidas reais com trena.",
        "Aplicativos de mapas mostram uma barra de escala que muda com o zoom; é a mesma ideia de escala da planta.",
        recp("ag_mat_geo19ppl"),
        ("https://plataformaassaad.com.br/questao-178-caderno-azul-do-enem-ppl-2019/",)),
    "179": mc(
        "Pães vendidos na semana: domingo 250; segunda 208; terça 215; quarta 251; quinta 187; sexta 187; sábado 186. A produção da semana seguinte será igual ao número vendido no dia **mais próximo da média** semanal.\n\nA pergunta: qual dia será a referência?",
        "**Média:** (250 + 208 + 215 + 251 + 187 + 187 + 186) ÷ 7 = 1 484 ÷ 7 = **212**.\n\n**Distâncias:** terça 215 (3 acima); segunda 208 (4 abaixo); domingo 250 (38); quarta 251 (39); quinta/sexta 187 (25); sábado 186 (26).\n\nMais próximo: **terça-feira**. Resposta **C**.\n\nConferência: a soma 1 484 foi refeita em Python; 7 × 212 = 1 484.",
        {"A": "Domingo (250) fica 38 pães acima da média.",
         "B": "Segunda (208) fica a 4 da média, perto, mas a terça fica a 3. Além disso, 208 é a **mediana** dos dados ordenados, o que atrai quem confunde média e mediana (conferido).",
         "D": "Quarta (251) é o dia de **maior** venda, 39 acima da média.",
         "E": "Sábado (186) é o dia de **menor** venda, 26 abaixo da média."},
        "Calcule a média dos sete dias e veja qual valor fica mais perto dela.",
        [rec("ass179", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média aritmética e valor mais próximo")],
        "**Objetivo:** calcular a média e comparar distâncias.\n\n**O que facilita:** a média é inteira (212).\n\n**O que dificulta:** segunda e terça ficam muito perto da média (diferença de 1 pão entre as distâncias); confundir média com mediana leva a B. Resolvi pela média e conferi a soma multiplicando 212 × 7." + RES + "\n\n" + inep(179),
        "Registre com a turma as vendas da cantina numa semana e discuta se planejar a produção pela média é uma boa estratégia.",
        "Padarias usam o histórico de vendas para reduzir o desperdício de pão; o excedente costuma ser doado ou reaproveitado.",
        [],
        ("https://plataformaassaad.com.br/questao-179-caderno-azul-do-enem-ppl-2019/",)),
    "180": mc(
        "Numa pista circular, a circunferência interna tem **raio 0,3 km**. Nela estão os pontos P, Q e R; **RP é um diâmetro** e o ângulo **PR̂Q = π/5 rad** (com vértice em R, na própria circunferência). Uma pessoa vai de P a Q pela circunferência interna, no sentido anti-horário.\n\nA pergunta: que distância ela percorre, em km?",
        "O ângulo PR̂Q tem vértice **na circunferência**: é um **ângulo inscrito**. O ângulo central correspondente ao arco PQ é o **dobro**: 2 × π/5 = **2π/5**.\n\nComprimento do arco: s = r·θ = 0,3 × 2π/5 = **0,12π km**. Resposta **D**.\n\nConferência pela fração da volta: 2π/5 é 1/5 da volta; a circunferência mede 2π × 0,3 = 0,6π; 0,6π ÷ 5 = 0,12π.",
        {"A": "0,009π = 0,3² × π/10: usa o raio ao quadrado (conta de área) com metade do ângulo; não corresponde a um comprimento de arco (conferido o número).",
         "B": "0,03π = 0,3 × π/10: usa a **metade** do ângulo inscrito, em vez do dobro (conferido).",
         "C": "0,06π = 0,3 × π/5: usa o ângulo inscrito como se fosse o central, esquecendo de dobrar (conferido).",
         "E": "0,18π = 0,3 × 3π/5: é o arco de Q até R (o restante da semicircunferência), não de P até Q (conferido)."},
        "O ângulo em R é **inscrito**. Qual é o ângulo **central** que enxerga o mesmo arco PQ?",
        [rec("ass180", "correta", "Plataforma Assaad"), rec("ag_mat_geo19ppl", "dica", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos geométricos", "circunferências", "Ângulo inscrito e comprimento de arco"),
         cl(MAT, "Conhecimentos geométricos", "ângulos", "Medida de ângulos em radianos")],
        "**Objetivo:** usar a relação entre ângulo inscrito e central e calcular o comprimento de arco.\n\n**O que facilita:** o raio e o ângulo dão contas simples.\n\n**O que dificulta:** lembrar que o central é o **dobro** do inscrito (C é a armadilha principal). Resolvi por s = r·θ e pela fração da circunferência; conferi todos os distratores em Python." + RES + "\n\n" + inep(180),
        "Desenhe uma circunferência no pátio com barbante, marque um diâmetro e um ponto Q, e meça os ângulos inscrito e central com um transferidor grande.",
        "Pistas de atletismo e de caminhada usam arcos de circunferência; o comprimento de cada raia é calculado com a mesma fórmula s = r·θ.",
        recp("ag_mat_geo19ppl"),
        ("https://plataformaassaad.com.br/questao-180-caderno-azul-do-enem-ppl-2019/",)),
}

salvar(PROVA, F)
