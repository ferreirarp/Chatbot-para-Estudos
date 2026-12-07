#!/usr/bin/env python3
"""ENEM 2022, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 141 a 150."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_reaplicacao_D2_CD7"
MAT = "Matemática"
NUM, GEO, EST, ALG, AG = ("Conhecimentos numéricos", "Conhecimentos geométricos",
                          "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos",
                          "Conhecimentos algébricos/geométricos")
ASS = "https://plataformaassaad.com.br/?p={p}"

# páginas da Plataforma Assaad que apareceram nas buscas desta sessão (questão -> id do post)
PID = {141: 20182, 142: 20185, 143: 20186, 144: 20187, 145: 20189, 146: 20190, 147: 20191, 148: 20192, 149: 20194, 150: 20193}
for n, p in PID.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2022 PPL, dia 2: resolução comentada (Plataforma Assaad)", ASS.format(p=p), "comentario")
novo("estr142", "ENEM PPL 2022: comissão de países, probabilidade (Estratégia Vestibulares)", "https://vestibulares.estrategia.com/public/questoes/Sete-paises-americanos79333eb159", "comentario")
novo("ag_cil", "Cilindros: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/espacial/cilindros.php", "comentario")
novo("ag_prismas", "Prismas: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/espacial/prismas.php", "comentario")
novo("ag_eq1", "Equação do primeiro grau: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/basica/equacao-do-primeiro-grau.php", "comentario")
novo("ag_prob1", "Probabilidade I: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/simulados/probabilidade-1.php", "comentario")
novo("ag_logica", "Lógica: questões do ENEM (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/matematica-3/matematica-financeira/logica.php", "comentario")
novo("tm_cil", "Exercícios sobre cilindros, com respostas explicadas (Toda Matéria)", "https://www.todamateria.com.br/exercicios-sobre-cilindros/", "artigo")
novo("tm_mu", "Exercícios sobre movimento uniforme, com respostas comentadas (Toda Matéria)", "https://www.todamateria.com.br/movimento-uniforme-exercicios/", "artigo")


def fontes(n, *extra):
    return (ASS.format(p=PID[n]),) + extra


F = {
    "141": mc(
        "Uma caixa-d'água **cilíndrica** terá **1 m de altura** e deve guardar **0,4 m³** de água.\n\nA pergunta: qual deve ser o raio da base, em metros?",
        "Volume do cilindro: V = π·r²·h.\n\n0,4 = π·r²·1 → r² = 0,4/π → **r = √(0,4/π)** (cerca de 0,36 m). Resposta **D**.",
        {"A": "0,2/π = 0,4/(2π): parece vir da fórmula do **comprimento** da circunferência (2πr) no lugar da área da base (πr²).",
         "B": "0,4/π é o valor de **r²**; faltou tirar a raiz quadrada.",
         "C": "√(0,2/π) usa metade do volume; não identificamos um erro comum que leve a dividir o volume por 2.",
         "E": "√(1,2/π) = √(3 × 0,4/π): é o raio que se obteria com a fórmula do **cone** (V = πr²h/3)."},
        "Cilindro: V = (área da base) × altura = πr²h. Depois de isolar r², **não esqueça a raiz**.",
        [rec("ass141", "correta", "Plataforma Assaad"), rec("ag_cil", "analise", "Projeto Agatha Edu"), rec("tm_cil", "dica")],
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Raio de um cilindro a partir do volume e da altura"),
         cl(MAT, ALG, "equações e inequações", "Isolar r em V = πr²h")],
        "**Objetivo:** aplicar a fórmula do volume do cilindro de trás para frente.\n\n**O que facilita:** a altura é 1 m, o que simplifica a conta.\n\n**O que dificulta:** lembrar da raiz (B) e não confundir com cone (E) ou circunferência (A).\n\n**Dados do INEP:** H12 (resolver situação-problema que envolva medidas de grandezas); dificuldade mediana.",
        "Peça que os alunos calculem o raio numérico (≈ 0,36 m) e comparem com caixas-d'água reais de 500 L. Depois perguntem como muda o raio se a altura dobrar.",
        "Caixas-d'água de polietileno vendidas no Brasil costumam ter formato de tronco de cone, não de cilindro, para poderem ser empilhadas no transporte.",
        recp("ag_cil", "tm_cil"),
        fontes(141)),
    "142": mc(
        "Há **7 países americanos** (incluindo o Brasil) e **7 europeus** (incluindo a França). Uma comissão terá **4 representantes das Américas** e **4 da Europa**, sorteados, um por país.\n\nA pergunta: qual a probabilidade de **Brasil e França** estarem na comissão?",
        "**Brasil:** são sorteados 4 dos 7 países americanos. Cada país tem a mesma chance: P(Brasil) = **4/7**.\n\n**França:** do mesmo modo, P(França) = **4/7**.\n\n**Os dois:** os sorteios das Américas e da Europa são **independentes**, então multiplicamos:\n\n4/7 × 4/7 = **16/49**. Resposta **E**.\n\n(Conferindo por contagem: C(6,3)/C(7,4) = 20/35 = 4/7 para cada continente.)",
        {"A": "1/182 = 1/(14 × 13): seria a chance de Brasil e França serem os dois **primeiros** sorteados entre os 14, ignorando que a comissão tem 8 vagas.",
         "B": "1/49 = (1/7)²: considera que só **um** país de cada continente seria escolhido.",
         "C": "1/4 = (4/8)²: divide as 4 vagas de cada continente pelo total de 8 membros, em vez de pelos 7 países do continente.",
         "D": "Não identificamos um erro comum que leve a 1/13."},
        "Separe o problema por continente: chance de um país específico entre 7 ocupar uma das 4 vagas = 4/7. Eventos independentes → **multiplica**.",
        [rec("ass142", "correta", "Plataforma Assaad"), rec("estr142", "analise", "Estratégia Vestibulares")],
        [cl(MAT, EST, "noções de probabilidade", "Probabilidade de eventos independentes: 4/7 × 4/7"),
         cl(MAT, NUM, "princípios de contagem", "Combinações C(6,3)/C(7,4)")],
        "**Objetivo:** calcular a probabilidade de dois eventos independentes.\n\n**O que facilita:** a simetria entre os continentes.\n\n**O que dificulta:** perceber que a chance de um país estar entre os 4 sorteados é simplesmente 4/7; muitos tentam contar todas as comissões possíveis e se perdem. Foi a questão de menor acerto da prova (nota de dificuldade 888). Conferimos o resultado por dois caminhos (razão direta e combinações).\n\n**Dados do INEP:** H28 (resolver situação-problema que envolva conhecimentos de estatística e probabilidade); difícil.",
        "Simule com papeizinhos: 7 nomes numa caixa, sorteie 4, repita 20 vezes e conte quantas vezes saiu o Brasil. A frequência fica perto de 4/7 ≈ 57%.",
        "Comissões internacionais costumam ter rodízio entre países justamente para garantir que todos participem; sorteio puro é raro em decisões diplomáticas.",
        recp("estr142", "ag_prob1"),
        fontes(142, "https://vestibulares.estrategia.com/public/questoes/Sete-paises-americanos79333eb159")),
    "143": mc(
        "Num cursinho, **54%** dos alunos estão na turma A (logo, 46% na B). No simulado, **25%** da turma A e **40%** da turma B foram aprovados. O bônus depende da probabilidade P de um aluno qualquer ser aprovado: I (P < 10%), II (10 a 20%), III (20 a 35%), IV (35 a 50%), V (50 a 100%).\n\nA pergunta: que bônus os professores recebem?",
        "Use a **probabilidade total** (média ponderada pelos tamanhos das turmas):\n\nP = 0,54 × 0,25 + 0,46 × 0,40 = 0,135 + 0,184 = **0,319 = 31,9%**.\n\n31,9% está entre 20% e 35% → bônus **III**. Resposta **C**.",
        {"A": "Bônus I exigiria P < 10%. Nenhum cálculo razoável com esses dados chega abaixo de 10% (nem o produto 0,25 × 0,40 = 10%).",
         "B": "Bônus II (10% a 20%) sai de considerar só a parte da turma A (0,54 × 0,25 = 13,5%) ou só a da turma B (18,4%), esquecendo de somar.",
         "D": "Bônus IV (35% a 50%) corresponde a usar só a aprovação da turma B (40%).",
         "E": "Bônus V sai de **somar** as porcentagens de aprovação (25% + 40% = 65%)."},
        "Probabilidade total: some as \"fatias\" de cada grupo: (proporção do grupo) × (chance dentro do grupo).",
        [rec("ass143", "correta", "Plataforma Assaad"), rec("ag_prob1", "analise", "Projeto Agatha Edu")],
        [cl(MAT, EST, "noções de probabilidade", "Probabilidade total ponderada por turmas"),
         cl(MAT, NUM, "porcentagem e juros", "Porcentagem de porcentagem")],
        "**Objetivo:** aplicar a probabilidade total a dois grupos de tamanhos diferentes.\n\n**O que facilita:** mesmo a média simples (32,5%) cairia na faixa III.\n\n**O que dificulta:** quem soma as porcentagens (E) ou usa só uma turma (B, D) erra. Contas conferidas em Python.\n\n**Dados do INEP:** H29 (utilizar conhecimentos de estatística e probabilidade como recurso para a construção de argumentação); dificuldade mediana.",
        "Desenhe uma árvore de probabilidades com 100 alunos fictícios: 54 na A (13,5 aprovados) e 46 na B (18,4 aprovados). A soma, 31,9 em 100, mostra a probabilidade total de forma concreta.",
        "Indicadores de aprovação de escolas e cursinhos são frequentemente divulgados sem ponderação, o que pode distorcer comparações; a média ponderada corrige isso.",
        recp("ag_prob1"),
        fontes(143)),
    "144": mc(
        "Uma banda comprou um gravador de CDs por **R$ 252,00** e vários CDs virgens; o gasto total foi **R$ 1.008,00**. O preço de cada CD depende da quantidade n: R$ 0,45 se n < 1.000; R$ 0,40 se 1.000 ≤ n < 2.500; R$ 0,35 se n ≥ 2.500.\n\nA pergunta: quantos CDs foram comprados?",
        "**1. Gasto só com CDs:** 1.008 − 252 = **R$ 756,00**.\n\n**2. Testando cada faixa:**\n- a R$ 0,45: 756 ÷ 0,45 = 1.680, mas essa faixa só vale para n < 1.000 → **não serve**;\n- a R$ 0,40: 756 ÷ 0,40 = **1.890**, e 1.000 ≤ 1.890 < 2.500 → **serve**;\n- a R$ 0,35: 756 ÷ 0,35 = 2.160, mas essa faixa exige n ≥ 2.500 → **não serve**.\n\nResposta: **1.890**, **B**.",
        {"A": "1.680 = 756 ÷ 0,45, mas com 1.680 CDs o preço seria R$ 0,40, não R$ 0,45: o valor não é coerente com a faixa.",
         "C": "2.160 = 756 ÷ 0,35, mas com 2.160 CDs o preço seria R$ 0,40: também incoerente com a faixa.",
         "D": "2.520 = 1.008 ÷ 0,40: esquece de descontar o equipamento.",
         "E": "2.880 = 1.008 ÷ 0,35: esquece o equipamento e usa a faixa mais barata."},
        "Em tabela de preços por faixa, depois de calcular **confira se o resultado cai na faixa usada**.",
        [rec("ass144", "correta", "Plataforma Assaad"), rec("ag_eq1", "analise", "Projeto Agatha Edu")],
        [cl(MAT, ALG, "gráficos e funções", "Função definida por partes (preço por faixa)"),
         cl(MAT, ALG, "equações e inequações", "Resolver e verificar a condição de cada faixa")],
        "**Objetivo:** resolver uma equação de 1º grau e verificar a condição de cada faixa.\n\n**O que facilita:** as contas são simples.\n\n**O que dificulta:** a verificação final; A e C são resultados de contas certas com faixas incoerentes, e D e E esquecem o equipamento (contas conferidas).\n\n**Dados do INEP:** H25 (resolver problema com dados apresentados em tabelas ou gráficos); fácil.",
        "Peça que os alunos montem o gráfico do custo total em função de n. Mostre os \"saltos\" nas mudanças de faixa e discuta se pode valer a pena comprar mais CDs para pagar menos no total.",
        "Mídias físicas como o CD voltaram a ser vendidas como item de colecionador, ao lado do vinil, embora o streaming domine o consumo de música.",
        recp("ag_eq1"),
        fontes(144)),
    "145": mc(
        "Uma sala de **36 m²** receberá porcelanato.\n- **Projeto A:** peças de 0,60 m × 0,60 m, em diagonal; comprar **25% a mais**; caixa com 10 peças a R$ 60,00.\n- **Projeto B:** peças de 0,40 m × 0,40 m; comprar **10% a mais**; caixa com 12 peças a R$ 40,00.\n\nA pergunta: qual é o custo do projeto mais barato?",
        "**Projeto A:** área da peça 0,6² = 0,36 m² → 36 ÷ 0,36 = 100 peças. Com 25% a mais: **125 peças**. Caixas de 10: 12,5 → **13 caixas** (não se compra meia caixa) → 13 × 60 = **R$ 780,00**.\n\n**Projeto B:** área da peça 0,4² = 0,16 m² → 36 ÷ 0,16 = 225 peças. Com 10% a mais: 247,5 → **248 peças**. Caixas de 12: 20,67 → **21 caixas** → 21 × 40 = **R$ 840,00**.\n\nO mais barato é o A: **R$ 780,00**. Resposta **D**.",
        {"A": "R$ 600,00 = 10 caixas do projeto A: são as 100 peças exatas, **sem** os 25% a mais.",
         "B": "R$ 660,00 = 11 caixas do projeto A: corresponde a 110 peças, como se o acréscimo fosse de 10% (o do projeto B).",
         "C": "R$ 720,00 = 12 caixas do projeto A: arredonda 12,5 caixas **para baixo**, o que deixaria faltar peças.",
         "E": "R$ 840,00 é o custo do projeto **B**, que é o mais caro."},
        "Quantidade de caixas sempre se arredonda **para cima**. E compare os dois projetos antes de responder.",
        [rec("ass145", "correta", "Plataforma Assaad")],
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Número de peças de revestimento pela área"),
         cl(MAT, NUM, "porcentagem e juros", "Acréscimo de 25% e 10% e arredondamento de caixas")],
        "**Objetivo:** calcular quantidades de material com acréscimo percentual e embalagens inteiras.\n\n**O que facilita:** as áreas das peças são exatas.\n\n**O que dificulta:** muitas etapas e o arredondamento das caixas (C); a disposição em diagonal não muda a área, mas pode confundir. Todas as alternativas foram conferidas. Teve um dos menores índices de acerto da prova.\n\n**Dados do INEP:** H13 (avaliar o resultado de uma medição na construção de um argumento consistente); difícil.",
        "Leve um folheto de loja de pisos e peça um orçamento real para a sala de aula: medir, calcular peças, acrescentar a perda e arredondar as caixas.",
        "Lojas e fabricantes recomendam comprar de 10% a 15% a mais de piso para cortes e reposição; em assentamento diagonal, a perda costuma ser maior.",
        recp("ass145"),
        fontes(145)),
    "146": mc(
        "Classificação dos vendedores pelo total vendido V: N1 (V > 20.000); N2 (10.000 < V ≤ 20.000); N3 (7.000 < V ≤ 10.000); N4 (4.000 < V ≤ 7.000); N5 (0 ≤ V ≤ 4.000). Valéria vendeu **R$ 10.000** e Bianca vendeu **35% a menos**.\n\nA pergunta: quais são as classificações de Valéria e Bianca?",
        "**Valéria:** 10.000. O intervalo N2 é ]10.000, 20.000]: o colchete virado para fora em 10.000 indica que **10.000 não entra**. Já N3 = ]7.000, 10.000] **inclui** 10.000. Valéria é **N3**.\n\n**Bianca:** 35% a menos → 10.000 × 0,65 = **6.500**, que está em ]4.000, 7.000] → **N4**.\n\nResposta: N3 e N4, **D**.",
        {"A": "Coloca Valéria em N2 (o 10.000 não pertence a N2) e Bianca em N3 (6.500 não passa de 7.000).",
         "B": "Bianca está certa (N4), mas Valéria não é N2: o intervalo de N2 é aberto em 10.000.",
         "C": "Valéria em N2 (erro do intervalo) e Bianca em N5, como se tivesse vendido 35% de 10.000 (3.500) em vez de 35% a menos.",
         "E": "Valéria certa (N3), mas Bianca calculada como 35% **de** 10.000 = 3.500 (N5), em vez de 35% **a menos** (6.500)."},
        "Colchete **para dentro** [ inclui o número; colchete **para fora** ] exclui. E \"35% a menos\" = multiplicar por **0,65**.",
        [rec("ass146", "correta", "Plataforma Assaad"), rec("ag_logica", "enunciado", "Projeto Agatha Edu")],
        [cl(MAT, NUM, "desigualdades", "Intervalos abertos e fechados na classificação"),
         cl(MAT, NUM, "porcentagem e juros", "Redução de 35%: fator 0,65")],
        "**Objetivo:** interpretar notação de intervalos e calcular uma redução percentual.\n\n**O que facilita:** a conta de 35% a menos é direta.\n\n**O que dificulta:** o valor de fronteira (10.000) e a notação ]a, b], pouco familiar a muitos alunos.\n\n**Dados do INEP:** H3 (resolver situação-problema envolvendo conhecimentos numéricos); dificuldade mediana.",
        "Desenhe a reta numérica com bolinhas abertas e fechadas para cada faixa e peça que os alunos posicionem vários valores de fronteira (4.000, 7.000, 10.000, 20.000).",
        "Metas de vendas com faixas de comissão são comuns no comércio; o detalhe de quem fica exatamente no limite costuma estar no contrato.",
        recp("ag_logica"),
        fontes(146)),
    "147": mc(
        "Numa rodovia do Canadá, a placa mostra **50 mi** e um valor ilegível em km. Use **1 milha ≈ 1.610 m**.\n\nA pergunta: que valor em km deveria estar na placa, sem casas decimais?",
        "50 mi × 1.610 m = 80.500 m = **80,5 km**. Desprezando as casas decimais: **80**. Resposta **C**.\n\n(Observação: o texto chama o sistema da milha de \"CGS\"; na verdade a milha pertence ao **sistema imperial**. Não muda a conta.)",
        {"A": "8 é 80 dividido por 10: erro de uma casa ao passar de metros para quilômetros.",
         "B": "31 ≈ 50 ÷ 1,61: **dividiu** em vez de multiplicar (como se convertesse km em milhas).",
         "D": "310 ≈ 50 ÷ 0,161: divisão invertida e ainda erro de casa decimal.",
         "E": "805 = 50 × 16,1: erro de uma casa decimal na conversão de metros para quilômetros."},
        "Milha é **maior** que o quilômetro, então o número em km tem de ser **maior** que o número em milhas.",
        [rec("ass147", "correta", "Plataforma Assaad")],
        [cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Conversão de milhas para quilômetros")],
        "**Objetivo:** converter unidades de comprimento.\n\n**O que facilita:** a conta é uma multiplicação.\n\n**O que dificulta:** só os erros de casa decimal (A, E) e de inversão (B, D); a estimativa \"milha > km\" elimina B e D.\n\n**Observação:** o enunciado afirma que a milha é do sistema CGS; o correto seria sistema imperial (o CGS usa centímetro, grama e segundo).\n\n**Dados do INEP:** H10 (identificar relações entre grandezas e unidades de medida); fácil.",
        "Mostre placas e velocímetros com milhas e km e peça que os alunos convertam limites de velocidade (por exemplo, 60 mph ≈ 97 km/h).",
        "Os Estados Unidos e o Reino Unido ainda usam milhas nas estradas; o Canadá adotou oficialmente o sistema métrico na década de 1970.",
        recp("ass147"),
        fontes(147)),
    "148": mc(
        "Três amigos dirigiram **um terço da distância cada um**, a **75, 90 e 100 km/h**. A viagem toda levou **31 horas**.\n\nA pergunta: qual foi a distância total?",
        "Chame de **x** o trecho de cada um (um terço do total). Tempo = distância ÷ velocidade:\n\nx/75 + x/90 + x/100 = 31.\n\nMMC de 75, 90 e 100 = 900: 12x/900 + 10x/900 + 9x/900 = 31 → 31x/900 = 31 → **x = 900 km**.\n\n(Conferindo: 12 h + 10 h + 9 h = 31 h.)\n\nDistância total = 3 × 900 = **2.700 km**. Resposta **B**.",
        {"A": "900 km é o trecho de **cada** motorista, não o total.",
         "C": "2.738 ≈ 31 × 88,33: usa a média **aritmética** das velocidades (75 + 90 + 100)/3. Com trechos iguais, a média correta é a harmônica.",
         "D": "2.790 = 31 × 90: usa a velocidade do meio como se fosse a média.",
         "E": "8.215 = 31 × 265: soma as três velocidades."},
        "Trechos iguais com velocidades diferentes: **some os tempos**, não tire a média das velocidades.",
        [rec("ass148", "correta", "Plataforma Assaad"), rec("tm_mu", "dica")],
        [cl(MAT, NUM, "razões e proporções", "Velocidade média em trechos iguais (média harmônica)"),
         cl(MAT, ALG, "equações e inequações", "Equação do 1º grau com frações: x/75 + x/90 + x/100 = 31")],
        "**Objetivo:** montar uma equação com tempos de trechos iguais.\n\n**O que facilita:** os números foram escolhidos para dar resultado exato (31x/900 = 31).\n\n**O que dificulta:** a armadilha da média aritmética das velocidades (C) e de parar no trecho de cada um (A). Contas conferidas em Python; resolvemos também testando 2.700 km diretamente (900 km por trecho dá 12 + 10 + 9 = 31 h).\n\n**Dados do INEP:** H16 (resolver situação-problema que envolva a variação de grandezas, direta ou inversamente proporcionais); difícil.",
        "Proponha: ir a 60 km/h e voltar a 40 km/h dá média de 50 km/h? Faça as contas com uma distância concreta (120 km) e mostre que a média é 48 km/h.",
        "Aplicativos de navegação calculam o tempo de viagem somando trechos com velocidades diferentes, exatamente como na questão.",
        recp("tm_mu"),
        fontes(148)),
    "149": mc(
        "A concessionária quer vender **pelo menos 104 carros** no mês. Vende, por dia: 3 carros sem desconto, 4 com desconto mínimo e 5 com desconto máximo. Nos 6 primeiros dias, sem desconto, vendeu **18**. Faltam **20 dias**.\n\nA pergunta: qual o **menor** número de dias com desconto máximo para ainda ser possível bater a meta?",
        "**Faltam:** 104 − 18 = **86 carros** em 20 dias.\n\nPara usar o **mínimo** de dias de desconto máximo, os outros dias devem ter o melhor resultado possível sem ele: **desconto mínimo** (4 carros).\n\nCom x dias de desconto máximo: 5x + 4(20 − x) ≥ 86 → 80 + x ≥ 86 → **x ≥ 6**.\n\n(Conferindo: 6 × 5 + 14 × 4 = 30 + 56 = 86.) Resposta **A**.",
        {"B": "Não identificamos um erro comum que leve a 10 dias.",
         "C": "Não identificamos um erro comum que leve a 11 dias.",
         "D": "13 sai de supor que os outros dias ficariam **sem desconto** (3 carros): 5x + 3(20 − x) ≥ 86 → x ≥ 13. Mas o desconto mínimo é permitido e reduz os dias de desconto máximo.",
         "E": "18 sai de achar que todos os 86 carros viriam só de dias de desconto máximo (86 ÷ 5 = 17,2 → 18), ignorando as vendas dos outros dias."},
        "Para **minimizar** uma opção, **maximize** todas as outras.",
        [rec("ass149", "correta", "Plataforma Assaad")],
        [cl(MAT, ALG, "equações e inequações", "Inequação do 1º grau para meta de vendas"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Contagem de dias e vendas")],
        "**Objetivo:** modelar uma meta com inequação e otimizar a escolha.\n\n**O que facilita:** os números são pequenos.\n\n**O que dificulta:** perceber que os dias restantes podem ter desconto mínimo (quem supõe \"sem desconto\" chega a 13, D). B e C não têm origem clara. Resolvemos por inequação e por teste direto (6 dias dão exatamente 86 carros; 5 dias dariam 85).\n\n**Dados do INEP:** H23 (avaliar propostas de intervenção na realidade utilizando conhecimentos algébricos); dificuldade mediana.",
        "Peça que os alunos montem uma tabela com 0, 2, 4, 6, 8 dias de desconto máximo (resto com desconto mínimo) e vejam quando a meta é atingida. Depois discutam o custo dos descontos para a loja.",
        "Concessionárias trabalham com metas mensais impostas pelas montadoras; o fim do mês costuma concentrar promoções para atingir a cota.",
        recp("ass149"),
        fontes(149)),
    "150": mc(
        "Duas canecas para bolo de micro-ondas, ambas com **10 cm de altura**:\n- **A:** prisma reto de base **hexagonal regular**, lado 4 cm;\n- **B:** cilindro de **diâmetro 6 cm**.\n\nUse π = 3,1 e √3 = 1,7. A pessoa escolhe a de **maior capacidade**.\n\nA pergunta: qual é essa capacidade, em cm³?",
        "**Caneca A:** o hexágono regular é formado por 6 triângulos equiláteros de lado 4:\n\nárea = 6 × (4²·√3/4) = 6 × (16 × 1,7/4) = 6 × 6,8 = **40,8 cm²** → V = 40,8 × 10 = **408 cm³**.\n\n**Caneca B:** raio 3 cm → área = 3,1 × 9 = 27,9 cm² → V = **279 cm³**.\n\nA maior é a A: **408 cm³**. Resposta **C**.",
        {"A": "186 = 3,1 × 6 × 10: usa π·d·h (área **lateral** do cilindro), não o volume.",
         "B": "279 cm³ é o volume da caneca B, que é a **menor**.",
         "D": "816 = 2 × 408: usa L²√3/2 para a área de cada triângulo (esquece de dividir por 4, divide por 2).",
         "E": "1.116 = 3,1 × 6² × 10: usa o **diâmetro** no lugar do raio no cilindro."},
        "Hexágono regular = **6 triângulos equiláteros** (área de cada um: L²√3/4). Cilindro: use o **raio** (metade do diâmetro).",
        [rec("ass150", "correta", "Plataforma Assaad"), rec("ag_prismas", "analise", "Projeto Agatha Edu")],
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Volume de prisma hexagonal e de cilindro"),
         cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Hexágono regular decomposto em triângulos equiláteros")],
        "**Objetivo:** calcular e comparar volumes de prisma hexagonal e cilindro.\n\n**O que facilita:** os valores aproximados de π e √3 são dados.\n\n**O que dificulta:** a área do hexágono e a troca diâmetro × raio (E). Todas as alternativas foram conferidas em Python.\n\n**Dados do INEP:** H8 (resolver situação-problema que envolva conhecimentos geométricos de espaço e forma); difícil.",
        "Peça que os alunos meçam canecas reais (diâmetro e altura), calculem o volume e confiram enchendo de água com um copo medidor.",
        "Receitas de bolo de caneca indicam encher só até a metade, porque a massa cresce; saber a capacidade ajuda a evitar que transborde no micro-ondas.",
        recp("ag_prismas"),
        fontes(150)),
}

salvar(PROVA, F)
