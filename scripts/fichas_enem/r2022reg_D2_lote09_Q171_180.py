#!/usr/bin/env python3
"""ENEM 2022, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 171 a 180.

A cota de buscas desta sessão acabou antes deste lote; só as URLs já vistas em buscas anteriores
foram usadas. Questões sem resolução específica encontrada foram resolvidas duas vezes (regra 8),
e as contas dos distratores foram refeitas em Python.
"""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_regular_D2_CD7"
MAT = "Matemática"
NUM, GEO, EST, ALG = ("Conhecimentos numéricos", "Conhecimentos geométricos",
                      "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos")
AG = "Conhecimentos algébricos/geométricos"
OBJ = "https://curso-objetivo.br/vestibular/resolucao_comentada/enem/2022/2dia/enem2022_2dia.pdf"
ELITE = "https://elitecampinas.com.br/wp-content/uploads/2023/11/enem_2022_dia_2.pdf"
DESCIDX = "https://descomplica.com.br/gabarito-enem/questoes/2022/segundo-dia"
PE175 = "https://www.preparaenem.com/amp/enem/enem-2022-questao-175-prova-azul.htm"
IBGE = "https://educa.ibge.gov.br/images/educa/jovens/materiais-estudo/2023_07_20_questoes-ibge-enem-2009-2022_pdfa.pdf"

novo("obj22", "Resolução comentada do 2º dia do ENEM 2022 (Curso Objetivo, PDF; confira a numeração do caderno)", OBJ, "comentario")
novo("elite22", "Resolução do 2º dia do ENEM 2022 (Elite Pré-Vestibular, PDF)", ELITE, "comentario")
novo("desc_idx", "Prova do ENEM 2022, 2º dia: questões comentadas (Descomplica)", DESCIDX, "comentario")
novo("pe175", "Questão 175 do ENEM 2022, prova azul: resolução (Prepara Enem / Sistema Poliedro)", PE175, "comentario")
novo("ibge_enem", "Questões do ENEM com dados do IBGE, 2009 a 2022 (IBGE Educa, PDF)", IBGE, "dados")

FT = (OBJ, ELITE, DESCIDX)
DUAS = ("\n\n**Observação:** não encontramos nesta pesquisa uma resolução publicada específica desta questão "
        "(só os cadernos de resolução em PDF, sem conferência da numeração); ela foi resolvida duas vezes, "
        "por caminhos diferentes, com o mesmo resultado.")
RECS = [rec("elite22", "correta", "Elite"), rec("obj22", "analise", "Curso Objetivo"), rec("desc_idx", "dica", "Descomplica")]

F = {
    "171": mc(
        "O melhor jogador da temporada passada fez média de **18 pontos** em 5 jogos. Cinco jogadores atuais têm os pontos dos 4 primeiros jogos:\n\n| | J1 | J2 | J3 | J4 |\n|---|---|---|---|---|\n| I | 12 | 25 | 20 | 20 |\n| II | 12 | 12 | 27 | 20 |\n| III | 14 | 14 | 17 | 26 |\n| IV | 15 | 18 | 21 | 21 |\n| V | 22 | 15 | 23 | 15 |\n\nA pergunta: quem precisa fazer **menos pontos** no 5º jogo para igualar a média de 18?",
        "Média 18 em 5 jogos = **90 pontos** no total. Falta para cada um:\n- I: 90 − 77 = **13**\n- II: 90 − 71 = 19\n- III: 90 − 71 = 19\n- IV: 90 − 75 = 15\n- V: 90 − 75 = 15\n\nQuem precisa de menos é o **I**. Resposta **A**.\n\n(Outro caminho: quem já tem a maior soma nos 4 jogos precisa de menos no 5º; a maior soma é a do I, 77.)",
        {"B": "O II somou 71 e precisa de 19 pontos.",
         "C": "O III também somou 71 e precisa de 19. Seu último jogo (26) foi alto, o que pode atrair quem olha só a tendência recente.",
         "D": "O IV somou 75 e precisa de 15; ele tem as pontuações mais regulares, mas não a maior soma.",
         "E": "O V também somou 75 e precisa de 15; tem o maior primeiro jogo (22), mas não a maior soma."},
        "Média fixa × número de jogos = **total necessário**. Quem já somou mais precisa de menos no fim.",
        RECS,
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Valor que falta para atingir uma média"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de tabela de pontuações")],
        "**Objetivo:** usar a média para achar o total necessário e o valor que falta.\n\n**O que facilita:** contas de soma simples.\n\n**O que dificulta:** pouco; é preciso somar com cuidado as 20 pontuações." + DUAS + "\n\n**Dados do INEP:** H29 (utilizar informações expressas em gráficos ou tabelas para fazer inferências); fácil.",
        "Peça aos alunos que calculem quantos pontos precisam no próximo jogo ou prova para atingir uma média desejada. Ligue ao cálculo de notas bimestrais.",
        "Estatísticas de pontos por jogo definem prêmios individuais nas ligas de basquete, como o NBB no Brasil.",
        recp("elite22", "obj22"),
        FT),
    "172": mc(
        "Uma piscina em forma de paralelepípedo terá **90 000 L** (90 m³). Paredes e fundo serão revestidos com cerâmica, e o casal quer a **menor área de revestimento**. Projetos (profundidade × largura × comprimento, em m):\nI: 1,8 × 2 × 25; II: 2 × 5 × 9; III: 1 × 6 × 15; IV: 1,5 × 15 × 4; V: 2,5 × 3 × 12.\n\nA pergunta: qual projeto escolher?",
        "Área a revestir = **fundo** + **4 paredes** (não há tampa):\nA = L·C + 2·P·L + 2·P·C.\n- I: 50 + 7,2 + 90 = **147,2 m²**\n- II: 45 + 20 + 36 = **101 m²**\n- III: 90 + 12 + 30 = **132 m²**\n- IV: 60 + 45 + 12 = **117 m²**\n- V: 36 + 15 + 60 = **111 m²**\n\nA menor é a do **projeto II**. Resposta **B**.\n\n(Conferido também: todos os projetos têm volume 90 m³, então a comparação é justa.)",
        {"A": "O projeto I é o mais comprido e estreito: tem 147,2 m², a maior área.",
         "C": "O projeto III tem o fundo maior (90 m²) por ser o mais raso: total de 132 m².",
         "D": "O projeto IV tem 117 m²; as paredes laterais de 15 m pesam na conta.",
         "E": "O projeto V tem 111 m², a segunda menor área; perde para o II."},
        "Para o mesmo volume, formas mais \"equilibradas\" (perto de um cubo) gastam menos área. Mas confira sempre com a conta: fundo + 4 paredes, **sem tampa**.",
        RECS,
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Área de revestimento de piscina (fundo e quatro paredes)"),
         cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Paralelepípedos de mesmo volume e áreas diferentes")],
        "**Objetivo:** calcular e comparar áreas de superfície de paralelepípedos sem tampa.\n\n**O que facilita:** as dimensões são dadas.\n\n**O que dificulta:** lembrar que não há tampa e contar as paredes duas a duas; são cinco cálculos com decimais." + DUAS + "\n\n**Dados do INEP:** H13 (avaliar o resultado de uma medição na construção de um argumento consistente); difícil.",
        "Divida a turma em cinco grupos, um por projeto: cada grupo calcula a área e monta uma maquete em escala com papel quadriculado. Compare as maquetes e discuta por que a mais \"cúbica\" gasta menos.",
        "Na construção civil, a quantidade de revestimento é calculada pela área a cobrir mais uma margem de perda; projetos que reduzem a área diminuem o custo da obra.",
        recp("elite22", "obj22"),
        FT),
    "173": mc(
        "Uma faculdade divulgou vagas e **candidatos por vaga** de seis cursos:\n\n| curso | vagas | candidatos/vaga |\n|---|---|---|\n| Administração | 30 | 6 |\n| Ciências Contábeis | 40 | 6 |\n| Engenharia Elétrica | 50 | 7 |\n| História | 30 | 8 |\n| Letras | 25 | 4 |\n| Pedagogia | 25 | 5 |\n\nA pergunta: quantos candidatos se inscreveram no total?",
        "Candidatos de cada curso = vagas × candidatos por vaga:\n180 + 240 + 350 + 240 + 100 + 125 = **1 235**. Resposta **D**.\n\n(Conferindo de outro jeito: os quatro cursos com 6 ou mais candidatos/vaga somam 180 + 240 + 350 + 240 = 1 010; Letras e Pedagogia, 225; 1 010 + 225 = 1 235.)",
        {"A": "200 é o total de **vagas**, não de candidatos.",
         "B": "400 não corresponde a uma conta que identificamos com os dados do quadro.",
         "C": "1 200 = 200 vagas × 6, usando a **média simples** das relações candidato/vaga (36 ÷ 6 = 6) em vez de calcular curso a curso.",
         "E": "7 200 = 200 × 36: multiplica o total de vagas pela **soma** das relações candidato/vaga."},
        "Candidatos/vaga é uma razão: candidatos = vagas × razão, **curso por curso**. Depois some.",
        RECS,
        [cl(MAT, NUM, "razões e proporções", "Relação candidato/vaga e total de inscritos"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de quadro com duas colunas numéricas")],
        "**Objetivo:** usar uma razão para obter quantidades e somá-las.\n\n**O que facilita:** multiplicações simples.\n\n**O que dificulta:** a tentação de usar média das razões (C) ou somar as razões (E), ambas conferidas." + DUAS + "\n\n**Dados do INEP:** H25 (resolver problema com dados apresentados em tabelas ou gráficos); fácil.",
        "Use a relação candidato/vaga do vestibular da universidade da região e peça aos alunos que calculem o total de inscritos em alguns cursos. Discuta por que a média das razões engana.",
        "As universidades divulgam a relação candidato/vaga de cada curso; no SISU, as notas de corte mudam ao longo das inscrições conforme a procura.",
        recp("elite22", "obj22"),
        FT),
    "174": mc(
        "Uma peça cilíndrica maciça (raio **4 cm**, altura **50 cm**) será derretida para fazer **esferas maciças de 1 cm de diâmetro** (raio 0,5 cm), sem perda de material.\n\nA pergunta: quantas esferas saem de cada peça?",
        "**1. Volume do cilindro:** π·r²·h = π · 16 · 50 = **800π cm³**.\n\n**2. Volume de cada esfera:** (4/3)·π·r³ = (4/3)·π·(0,5)³ = (4/3)·π·(1/8) = **π/6 cm³**.\n\n**3. Número de esferas:** 800π ÷ (π/6) = 800 × 6 = **4 800**. Resposta **D**.\n\n(Conferindo: 4 800 esferas × π/6 = 800π.)",
        {"A": "800 corresponderia a esferas de volume π cm³ cada (seis vezes maiores que as reais). Não identificamos o erro exato que leva a esse valor.",
         "B": "1 200 sai de usar r em vez de r³ na fórmula da esfera: (4/3)·π·0,5 = (2/3)π, e 800π ÷ (2/3)π = 1 200.",
         "C": "2 400 sai de usar r² em vez de r³: (4/3)·π·0,25 = π/3, e 800π ÷ (π/3) = 2 400.",
         "E": "6 400 sai de esquecer o fator 4/3: volume da esfera tomado como π·(0,5)³ = π/8, e 800π ÷ (π/8) = 6 400."},
        "Volume da esfera: **(4/3)·π·r³**, com o **raio** (metade do diâmetro). Com r = 0,5, r³ = 1/8.",
        RECS,
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Volume do cilindro e da esfera: quantas esferas cabem no metal"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Divisão de volumes com π que se cancela")],
        "**Objetivo:** igualar volumes de sólidos diferentes.\n\n**O que facilita:** o π se cancela.\n\n**O que dificulta:** a fórmula da esfera com raio fracionário; cada erro de expoente ou de fator tem sua alternativa (B, C e E conferidas)." + DUAS + "\n\n**Dados do INEP:** H8 (resolver situação-problema que envolva conhecimentos geométricos de espaço e forma); difícil.",
        "Com massinha, faça um cilindro e divida-o em bolinhas iguais; compare o número obtido com o calculado. Discuta a reciclagem de metais da indústria aeronáutica.",
        "A reciclagem de aeronaves é um setor em crescimento: alumínio e outros metais de aviões aposentados são derretidos e reaproveitados.",
        recp("elite22", "obj22"),
        FT),
    "175": mc(
        "Um filme arrecadou **R$ 1,35 bilhão** no primeiro mês. Um estudante escreveu esse número com todos os algarismos.\n\nA pergunta: que número ele escreveu?",
        "**1 bilhão = 1 000 000 000** (nove zeros).\n\n1,35 bilhão = 1,35 × 1 000 000 000 = **1 350 000 000**. Com os centavos: **1 350 000 000,00**. Resposta **E**.\n\n(Conferindo: 1 bilhão e 350 milhões.)",
        {"A": "135 000,00 são 135 mil reais.",
         "B": "1 350 000,00 é 1,35 **milhão**: confunde milhão com bilhão.",
         "C": "13 500 000,00 são 13,5 milhões.",
         "D": "135 000 000,00 são 135 milhões: a vírgula foi deslocada uma casa."},
        "Mil = 3 zeros; milhão = 6; bilhão = 9. Multiplique o número decimal pela potência certa de 10.",
        [rec("pe175", "correta", "Prepara Enem / Sistema Poliedro"), rec("elite22", "analise", "Elite")],
        [cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Escrita de 1,35 bilhão com todos os algarismos"),
         cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Ordens de grandeza: mil, milhão, bilhão")],
        "**Objetivo:** converter um número escrito com palavra (bilhão) para algarismos.\n\n**O que facilita:** é conteúdo do ensino fundamental.\n\n**O que dificulta:** quase nada; foi a questão mais fácil da prova, mas confundir milhão com bilhão (B) ainda acontece.\n\n**Dados do INEP:** H1 (reconhecer, no contexto social, diferentes significados e representações dos números e operações); facílima.",
        "Leve manchetes com valores em \"bi\" e \"mi\" (orçamento público, bilheterias, valor de empresas) e peça aos alunos que escrevam os números por extenso e com algarismos.",
        "Bilheterias de filmes, orçamentos de governo e lucros de grandes empresas são noticiados em bilhões; entender essas grandezas ajuda a ler notícias econômicas.",
        recp("pe175", "elite22"),
        (PE175,) + FT),
    "176": mc(
        "Duas cidades, **A (20, 40)** e **B (50, 20)** (em km), serão ligadas à Rodovia 003 (o eixo x) por duas estradas retas que se encontram **num mesmo ponto** do eixo x. Pontos sugeridos: I (x = 20), II (30), III (35), IV (40) e V (50). Quer-se a **menor distância total** de A até B passando pelo ponto de conexão.\n\nA pergunta: qual ponto escolher?",
        "**Truque da reflexão:** reflita B no eixo x: B' = (50, −20). Para qualquer ponto P do eixo, PB = PB'. Então AP + PB = AP + PB', que é mínima quando A, P e B' estão **alinhados**.\n\nReta de A (20, 40) a B' (50, −20): inclinação = −60 ÷ 30 = −2. Ela corta y = 0 quando 40 − 2(x − 20) = 0 → **x = 40**. Ponto **IV**. Resposta **D**.\n\n(Conferindo pelas distâncias: I ≈ 76,1 km; II ≈ 69,5 km; III ≈ 67,7 km; **IV ≈ 67,1 km**; V = 70 km.)",
        {"A": "No ponto I (logo abaixo de A), a estrada 001 é a mais curta possível (40 km), mas a 002 fica longa: total ≈ 76,1 km.",
         "B": "No ponto II, o total é ≈ 69,5 km, maior que no IV.",
         "C": "O ponto III (x = 35) é o **meio** entre as abscissas das cidades (20 e 50). Atrai quem pensa em simetria, mas as cidades estão a alturas diferentes: total ≈ 67,7 km.",
         "E": "No ponto V (logo abaixo de B), a estrada 002 é a mais curta (20 km), mas a 001 fica longa: total = 70 km."},
        "Menor caminho com um ponto numa reta: **reflita** uma das cidades na reta e ligue em linha reta.",
        RECS,
        [cl(MAT, AG, "retas", "Ponto de conexão que minimiza a soma de distâncias (reflexão)"),
         cl(MAT, AG, "plano cartesiano", "Distância entre pontos no plano")],
        "**Objetivo:** minimizar a soma de duas distâncias a um ponto sobre uma reta.\n\n**O que facilita:** os pontos sugeridos permitem testar cada um com o teorema de Pitágoras.\n\n**O que dificulta:** a ideia da reflexão não é ensinada no ensino médio, e as diferenças entre III e IV são pequenas (67,7 contra 67,1 km), o que exige contas precisas. O INEP classificou a questão como \"impossível\" na escala de dificuldade, com parâmetro de dificuldade muito alto (b = 6,3)." + DUAS + "\n\n**Dados do INEP:** H9 (utilizar conhecimentos geométricos de espaço e forma na seleção de argumentos propostos como solução de problemas do cotidiano).",
        "Faça a experiência com um espelho: a luz que vai de A ao espelho e depois a B segue o caminho mais curto, com ângulos iguais. Depois peça aos alunos que calculem as cinco distâncias com Pitágoras e confirmem o ponto IV.",
        "O mesmo princípio (caminho mínimo por reflexão) é usado em projetos de estradas, cabos e dutos, e explica a lei da reflexão da luz.",
        recp("elite22", "obj22"),
        FT),
    "177": mc(
        "Cinco operários responderam a um anúncio:\n\n| | R$/hora | transporte (R$) | horas |\n|---|---|---|---|\n| I | 120 | 0 | 8 |\n| II | 180 | 0 | 6 |\n| III | 170 | 20 | 6 |\n| IV | 110 | 10 | 9 |\n| V | 110 | 0 | 10 |\n\nA pergunta: qual contratar para gastar o mínimo?",
        "Custo = preço por hora × horas + transporte:\n- I: 120 × 8 = **R$ 960**\n- II: 180 × 6 = R$ 1 080\n- III: 170 × 6 + 20 = R$ 1 040\n- IV: 110 × 9 + 10 = R$ 1 000\n- V: 110 × 10 = R$ 1 100\n\nO mais barato é o **I**. Resposta **A**.\n\n(Mesmo que o transporte fosse cobrado por dia de trabalho, o I continuaria o mais barato, porque não cobra transporte.)",
        {"B": "O II é dos mais rápidos (6 h), mas cobra caro por hora: R$ 1 080.",
         "C": "O III também termina em 6 h, mas custa R$ 1 040.",
         "D": "O IV tem o menor preço por hora (R$ 110), mas leva 9 h e cobra transporte: R$ 1 000.",
         "E": "O V também cobra R$ 110 por hora, mas leva 10 h: R$ 1 100. É a escolha de quem olha só o preço da hora."},
        "Compare o **custo total**, não o preço por hora nem o tempo isoladamente.",
        RECS,
        [cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Custo total = preço por hora × horas + transporte"),
         cl(MAT, EST, "representação e análise de dados", "Comparação de propostas em quadro")],
        "**Objetivo:** comparar orçamentos calculando o custo total.\n\n**O que facilita:** contas simples.\n\n**O que dificulta:** a tentação de escolher o menor preço por hora (D e E) ou o menor tempo (B e C)." + DUAS + "\n\n**Dados do INEP:** H26 (analisar informações expressas em gráficos ou tabelas como recurso para a construção de argumentos); fácil.",
        "Peça aos alunos que pesquisem três orçamentos reais para um pequeno serviço (pintura, conserto) e comparem o custo total. Discuta outros critérios além do preço (qualidade, prazo).",
        "Plataformas on-line de contratação de serviços mostram preço por hora e avaliações; comparar o custo total evita escolhas enganosas.",
        recp("elite22", "obj22"),
        FT),
    "178": mc(
        "Com uma porção de massa, uma cozinheira faz **50 docinhos esféricos de 2 cm de diâmetro**. Um cliente quer **150 docinhos de 4 cm de diâmetro**.\n\nA pergunta: quantas porções ela precisa preparar?",
        "O volume da esfera é proporcional ao **cubo** do diâmetro. Dobrando o diâmetro (2 → 4 cm), o volume fica **2³ = 8 vezes** maior.\n\n**1. Em \"docinhos pequenos\":** 150 docinhos grandes = 150 × 8 = **1 200** pequenos.\n\n**2. Porções:** 1 200 ÷ 50 = **24 porções**. Resposta **E**.\n\n(Outro caminho: com volumes, cada porção tem 50 × (4/3)π·1³; a encomenda tem 150 × (4/3)π·2³; a razão é 150 × 8 ÷ 50 = 24.)",
        {"A": "2 porções não corresponde a uma conta que identificamos; nem a quantidade de docinhos (150 = 3 × 50) cabe nisso.",
         "B": "3 = 150 ÷ 50: considera só a **quantidade** de docinhos e esquece que eles ficaram maiores.",
         "C": "6 = 3 × 2: acha que dobrar o diâmetro dobra o volume (relação **linear**).",
         "D": "12 = 3 × 4: acha que o volume cresce com o **quadrado** do diâmetro (como uma área)."},
        "Mudou o tamanho de um sólido por um fator k? Comprimentos × k, áreas × k², **volumes × k³**.",
        RECS,
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Volume da esfera proporcional ao cubo do diâmetro"),
         cl(MAT, NUM, "razões e proporções", "Porções de massa para docinhos maiores")],
        "**Objetivo:** aplicar a razão de semelhança ao cubo para volumes.\n\n**O que facilita:** o fator é 2 (2³ = 8).\n\n**O que dificulta:** reconhecer que o volume cresce com o cubo; C (linear) e D (quadrado) são erros clássicos (conferidos)." + DUAS + "\n\n**Dados do INEP:** H12 (resolver situação-problema que envolva medidas de grandezas); difícil.",
        "Com massinha, faça bolinhas de 2 cm e tente montar uma de 4 cm: os alunos descobrem que são necessárias 8. Depois discuta por que uma pizza grande pode compensar mais que duas pequenas (área ao quadrado).",
        "Confeitarias e indústrias de alimentos usam a relação entre tamanho e volume para calcular custos e preços de produtos em tamanhos diferentes.",
        recp("elite22", "obj22"),
        FT),
    "179": mc(
        "Um gráfico do IBGE mostra a **esperança de vida ao nascer** no Brasil: 2008: 72,78; 2009: 73,09; 2010: 73,4; 2011: 73,67; **2012: 73,95**; **2013: 74,23**. O valor de 2012 é exatamente a média de 2011 e 2013. Suponha que o de 2013 também seja a média de 2012 e 2014.\n\nA pergunta: qual seria a esperança de vida em 2014?",
        "Se 2013 é a média de 2012 e 2014:\n\n(73,95 + x) ÷ 2 = 74,23 → 73,95 + x = 148,46 → x = **74,51**. Resposta **B**.\n\n(Outro caminho: ser a média dos vizinhos significa crescer sempre a mesma quantidade. De 2012 para 2013 subiu 0,28; de 2013 para 2014 sobe mais 0,28: 74,23 + 0,28 = 74,51.)",
        {"A": "74,23 é o valor de **2013**, repetido como se não houvesse aumento.",
         "C": "75,07 não corresponde a uma conta que identificamos; seria um aumento de 0,84 em um ano, três vezes o ritmo do gráfico.",
         "D": "75,23 equivale a somar 1 ano inteiro ao valor de 2013. Não identificamos uma conta comum que leve a esse valor.",
         "E": "78,49 é um salto de mais de 4 anos em um ano, incompatível com o ritmo do gráfico (cerca de 0,3 por ano). Não identificamos a conta que leva a esse valor."},
        "\"x é a média de a e b\" → a + b = 2x. Isso equivale a dizer que a sequência cresce de forma **constante** (progressão aritmética).",
        RECS + [rec("ibge_enem", "enunciado")],
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Valor desconhecido a partir de uma média"),
         cl(MAT, NUM, "sequências e progressões", "Termo médio de progressão aritmética")],
        "**Objetivo:** usar a definição de média para achar um valor desconhecido.\n\n**O que facilita:** a conta é curta e o gráfico confirma o ritmo de crescimento.\n\n**O que dificulta:** muito pouco; foi uma das questões mais fáceis da prova." + DUAS + "\n\n**Dados do INEP:** H24 (utilizar informações expressas em gráficos ou tabelas para fazer inferências); facílima.",
        "Mostre a série histórica atual do IBGE e peça aos alunos que verifiquem se o crescimento continuou constante depois de 2014. Discuta o efeito da pandemia de covid-19, que derrubou a esperança de vida em 2020 e 2021.",
        "O IBGE divulga todo ano as Tábuas de Mortalidade; a esperança de vida no Brasil caiu durante a pandemia de covid-19 e depois voltou a subir.",
        recp("elite22", "ibge_enem"),
        FT + (IBGE,)),
    "180": mc(
        "Num globo terrestre, destacam-se duas trajetórias feitas por partes do **meridiano 1**, do **meridiano 2** e da **Linha do Equador**. Os dois meridianos estão em planos **perpendiculares**. Uma trajetória sai do polo Norte, desce por um meridiano até o Equador e volta pelo outro; a outra faz o mesmo a partir do polo Sul, no lado oposto. O plano α é paralelo ao plano do Equador.\n\nA pergunta: como fica a projeção ortogonal das trajetórias no plano α, vista de cima?",
        "Olhando de cima (projeção perpendicular ao Equador):\n- os **meridianos** ficam de \"perfil\": cada um vira um **segmento reto**, do centro (onde ficam os polos) até a borda;\n- a **Linha do Equador** aparece em **verdadeira grandeza**: um arco de circunferência na borda.\n\nCada trajetória (trecho de meridiano do polo ao Equador + quarto de Equador + outro trecho de meridiano) vira então **um quarto de círculo**: dois raios retos e um arco. Como uma trajetória está num quadrante e a outra no quadrante oposto, a figura são **dois setores de 90° opostos pelo centro**. Resposta **E**.",
        {"A": "Desenha a circunferência inteira e os meridianos **curvos**: o Equador só foi percorrido em dois quartos, e meridianos vistos de cima viram segmentos retos.",
         "B": "Tem os dois setores opostos, mas com os raios **curvos**: é como os meridianos aparecem em perspectiva, não na projeção vista de cima.",
         "C": "As figuras curvas em forma de gota também mostram os meridianos como curvas, o que não acontece na projeção perpendicular ao Equador.",
         "D": "Mostra a circunferência **inteira** e as duas retas completas, como se todo o Equador e os dois meridianos inteiros tivessem sido percorridos."},
        "Projeção ortogonal vista de cima: o que está num plano **vertical** (meridiano) vira **segmento**; o que está num plano **horizontal** (Equador) aparece com a forma verdadeira.",
        RECS,
        [cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Projeção ortogonal de trajetórias na esfera"),
         cl(MAT, GEO, "circunferências", "Meridianos e Equador vistos de cima: raios e arcos")],
        "**Objetivo:** visualizar a projeção ortogonal de curvas sobre uma esfera.\n\n**O que facilita:** as alternativas diferem em poucos detalhes (circunferência inteira ou não; raios retos ou curvos).\n\n**O que dificulta:** imaginar que um meridiano visto de cima vira um segmento reto; a perspectiva do desenho induz a curvas (B, C)." + DUAS + "\n\n**Dados do INEP:** H6 (interpretar a localização e a movimentação de pessoas/objetos no espaço tridimensional e sua representação no espaço bidimensional); mediana.",
        "Use uma bola de isopor com dois elásticos (meridianos) e um terceiro no Equador; ilumine de cima com uma lanterna bem acima e observe a sombra no chão. Os meridianos viram retas.",
        "Mapas polares (projeção azimutal), como o do símbolo da ONU, mostram a Terra vista de cima de um polo: meridianos aparecem como raios retos e paralelos como círculos.",
        recp("elite22", "obj22"),
        FT),
}

salvar(PROVA, F)
