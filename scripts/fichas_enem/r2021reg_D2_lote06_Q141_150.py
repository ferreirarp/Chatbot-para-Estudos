#!/usr/bin/env python3
"""ENEM 2021, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 141 a 150."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_regular_D2_CD7"
MAT = "Matemática"
NUM, GEO, EST, ALG = ("Conhecimentos numéricos", "Conhecimentos geométricos",
                      "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos")
MED = "medidas de tendência central (médias, moda e mediana)"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2021/segundo-dia/{s}/"

# Endereços que apareceram nas buscas desta sessão
SLUG = {
    141: "nessa-situacao-o-preco-ser-pago-ao-aplicativo-para-uma-hospedagem-de-n-diarias-pode-ser-obtido-pe",
    142: "com-base-nos-valores-considerados-pelo-organizador-da-competicao-quantidade-minima-de-dardos-que",
    143: "nessa-data-o-reservatorio-com-o-maior-volume-de-agua-era-o",
    144: "qual-e-media-das-idades-em-ano-desses-alunos",
    145: "os-valores-de-x-e-y-quadro-sao-respectivamente-iguais",
    146: "substituicao-da-racao-ocorrera-se-media-da-distribuicao-das-massas-dos-coelhos-da-amostra-em-qu",
    147: "apos-codificar-esse-texto-com-regra-exemplo-fornecido-faz-se-nova-analise-de-frequencia-no-tex",
    148: "um-pesquisador-acredita-que-mediana-representa-bem-o-numero-anual-tipico-de-terremotos-em-um-perio",
    149: "previsao-para-os-proximos-meses-e-que-o-lucro-mensal-nao-seja-inferior-ao-maior-lucro-obtido-ate-o",
    150: "no-periodo-de-2005-2009-o-aumento-percentual-no-volume-de-vendas-foi-de",
}
ASS = (146, 148, 149, 150)
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} da prova azul do 2º dia do ENEM 2021 (Descomplica)", DESC.format(s=s), "comentario")
for n in ASS:
    novo(f"ass{n}", f"Questão {n}, caderno azul do ENEM 2021, dia 2 (Plataforma Assaad)",
         f"https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2021-dia-2/", "comentario")
novo("agatha_prob", "Probabilidade I: questões do ENEM resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/simulados/probabilidade-1.php", "comentario")
novo("desc_prob", "Exercício resolvido de probabilidade (blog Descomplica)", "https://descomplica.com.br/blog/exercicio-resolvido-probabilidade/", "artigo")
novo("tm_media", "Lista de exercícios de média, moda e mediana do ENEM (Toda Matéria)",
     "https://www.todamateria.com.br/lista-de-exercicios-de-media-moda-e-mediana-de-enem/", "artigo")
novo("ufg_cv", "Classificação de coeficientes de variação na experimentação com coelhos no Brasil (Ciência Animal Brasileira, UFG)",
     "https://revistas.ufg.br/vet/article/view/24460", "artigo")
novo("agatha_ineq", "Inequação: questões do ENEM resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/basica/inequacao.php", "comentario")
novo("qc150", "Questão do ENEM 2021 sobre aumento percentual de vendas (QConcursos)",
     "https://www.qconcursos.com/questoes-do-enem/questoes/3248ef10-57", "comentario")
novo("pmc_antidep", "Trends in Brazilian market of antidepressants: a five-year dataset analysis (PMC, em inglês)",
     "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9577407/", "artigo")


def fontes(n, *extra):
    f = [DESC.format(s=SLUG[n])]
    if n in ASS:
        f.append(f"https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2021-dia-2/")
    return tuple(f) + extra


F = {
    "141": mc(
        "Num aplicativo de hospedagem, o preço P é calculado com: um preço por **diária d**, uma **taxa fixa de limpeza L** e uma **taxa de serviço**, que é um **percentual s** sobre o valor total das diárias.\n\nA pergunta: qual expressão dá o preço de uma hospedagem de **n diárias**?",
        "Monte por partes:\n- Total das diárias: **d·n**.\n- Taxa de limpeza (fixa): **L**.\n- Taxa de serviço: s **sobre o total das diárias**: **s·(d·n) = d·n·s**.\n\nP = d·n + L + d·n·s. Resposta **A**.",
        {"B": "P = d·n + L + d·s aplica a taxa sobre **uma** diária, e não sobre o total das n diárias.",
         "C": "P = d + L + s ignora o número de diárias e trata o percentual s como se fosse um valor em reais.",
         "D": "P = d·n·s + L cobra só a taxa de serviço e a limpeza, **esquecendo o valor das diárias**.",
         "E": "P = d·n + L + s soma o percentual s como se fosse uma taxa fixa em reais; percentual precisa multiplicar a base."},
        "Percentual \"sobre\" alguma coisa = **multiplica** essa coisa. Taxa fixa = **soma**.",
        [rec("desc141", "correta", "Descomplica")],
        [cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Modelagem de preço com parte fixa, variável e percentual"),
         cl(MAT, NUM, "porcentagem e juros", "Taxa percentual sobre o total das diárias")],
        "**Objetivo:** traduzir uma regra de cobrança em expressão algébrica.\n\n**O que facilita:** o texto descreve cada parcela com clareza.\n\n**O que dificulta:** distinguir taxa fixa (soma) de taxa percentual (multiplica) e perceber que o percentual incide sobre o total, não sobre uma diária (B).\n\n**Dados do INEP:** H19 (identificar representações algébricas que expressem a relação entre grandezas); mediana.",
        "Peça que os alunos simulem uma reserva real (valores inventados): 4 diárias de R$ 200, limpeza de R$ 80, taxa de 12%. Calculem o total e depois escrevam a fórmula geral.",
        "Plataformas de hospedagem por aplicativo passaram a ser obrigadas, em vários países, a mostrar o preço total (com taxas) logo na busca, para não induzir o consumidor ao erro.",
        recp("desc141"),
        fontes(141)),
    "142": mc(
        "Numa competição, o jogador lança **3 dardos** e pontua se acertar **pelo menos um**. Cada lançamento tem probabilidade **1/2** de acerto. O organizador quer que a probabilidade de pontuar seja **pelo menos 9/10** e vai aumentar o número de dardos.\n\nA pergunta: qual é o número mínimo de dardos?",
        "Use o **complementar**: \"pelo menos um acerto\" é o contrário de \"errar todos\".\n\nP(errar todos os n) = (1/2)ⁿ, então P(pontuar) = 1 − (1/2)ⁿ.\n\nQueremos 1 − (1/2)ⁿ ≥ 9/10 → (1/2)ⁿ ≤ 1/10 → 2ⁿ ≥ 10.\n- n = 3: 2³ = 8 (não basta; P = 7/8 = 0,875).\n- n = 4: 2⁴ = 16 ≥ 10 (P = 15/16 ≈ 0,94).\n\nMínimo: **4 dardos**. Resposta **B**.",
        {"A": "2 dardos sai de somar as probabilidades como se fossem exclusivas (n · 1/2 ≥ 9/10 → n ≥ 1,8). Com 2 dardos a chance real é só 3/4, menor até que a regra atual (3 dardos).",
         "C": "Com 6 dardos a meta é atingida (P ≈ 0,98), mas 6 não é o **mínimo**. Não encontramos um erro comum que leve exatamente a 6.",
         "D": "9 vem de usar o numerador da fração 9/10 como número de dardos, sem fazer a conta.",
         "E": "10 vem de usar o denominador de 1/10 (ou 9/10) como número de dardos: 2ⁿ ≥ 10 foi confundido com n ≥ 10."},
        "\"Pelo menos um\" → calcule **1 − P(nenhum)**.",
        [rec("desc142", "correta", "Descomplica"), rec("agatha_prob", "analise", "Projeto Agatha"), rec("desc_prob", "dica", "Descomplica")],
        [cl(MAT, EST, "noções de probabilidade", "Evento complementar: probabilidade de pelo menos um acerto"),
         cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Inequação exponencial 2ⁿ ≥ 10")],
        "**Objetivo:** usar o evento complementar e resolver uma inequação exponencial simples.\n\n**O que facilita:** testar n = 4 resolve rapidamente.\n\n**O que dificulta:** quem não usa o complementar tenta somar casos e se perde; somar probabilidades leva a 2 (A, conferido). Pelos dados do INEP, uma das questões mais difíceis de Matemática desta prova.\n\n**Dados do INEP:** H30 (avaliar propostas de intervenção na realidade utilizando conhecimentos de estatística e probabilidade); difícil (nota 874).",
        "Simule com moedas: cada aluno joga 3 moedas e anota se saiu pelo menos uma cara; depois com 4 moedas. A turma estima as probabilidades e compara com 7/8 e 15/16.",
        "O mesmo cálculo (1 − (1 − p)ⁿ) é usado para estimar a chance de pelo menos uma falha em sistemas com muitas peças, ou de pelo menos um acerto em várias tentativas, de testes médicos a senhas.",
        recp("desc142", "agatha_prob"),
        fontes(142)),
    "143": mc(
        "O gráfico mostra o **nível de ocupação (%)** de cinco reservatórios de uma cidade em 2/2/2015, e acima de cada um a **capacidade** em bilhões de litros:\n- I: 105, ocupação 20%\n- II: 100, ocupação 30%\n- III: 20, ocupação 50%\n- IV: 80, ocupação 40%\n- V: 40, ocupação 60%\n\nA pergunta: qual reservatório tinha o **maior volume** de água?",
        "Volume = capacidade × porcentagem de ocupação:\n- I: 105 × 0,20 = 21\n- II: 100 × 0,30 = 30\n- III: 20 × 0,50 = 10\n- IV: 80 × 0,40 = **32**\n- V: 40 × 0,60 = 24\n\nMaior volume: **IV** (32 bilhões de litros). Resposta **D**.",
        {"A": "O I tem a **maior capacidade** (105), mas só 20% ocupados: 21 bilhões de litros.",
         "B": "O II tem 30 bilhões de litros, perto do IV, mas menos.",
         "C": "O III tem nível de 50%, mas capacidade pequena: só 10 bilhões de litros.",
         "E": "O V tem o **maior nível percentual** (60%), mas capacidade de 40: 24 bilhões de litros."},
        "Porcentagem sozinha não diz quantidade: multiplique pela **capacidade** (o \"todo\").",
        [rec("desc143", "correta", "Descomplica")],
        [cl(MAT, NUM, "porcentagem e juros", "Porcentagem de capacidade para volume absoluto"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de gráfico de barras com dados complementares")],
        "**Objetivo:** converter percentuais em valores absolutos para comparar.\n\n**O que facilita:** contas simples.\n\n**O que dificulta:** a barra mais alta (V) e a maior capacidade (I) são armadilhas visuais.\n\n**Dados do INEP:** H26 (analisar informações expressas em gráficos ou tabelas como recurso para a construção de argumentos); fácil.",
        "Use dados reais do Sistema Cantareira (ou de reservatórios da sua região) disponíveis em boletins da ANA e peça que os alunos convertam porcentagens em volumes para comparar com o consumo da cidade.",
        "A data do gráfico (fevereiro de 2015) é do auge da crise hídrica em São Paulo, quando os reservatórios chegaram aos menores níveis da história e se usou o \"volume morto\".",
        recp("desc143"),
        fontes(143)),
    "144": mc(
        "Um gráfico de barras mostra as idades de alunos entrevistados: **6 alunos com 9 anos**, **12 alunos com 18 anos** e **9 alunos com 27 anos**.\n\nA pergunta: qual é a média das idades?",
        "Média ponderada pelas frequências:\n\nsoma das idades = 9·6 + 18·12 + 27·9 = 54 + 216 + 243 = **513**\ntotal de alunos = 6 + 12 + 9 = **27**\n\nmédia = 513 ÷ 27 = **19 anos**. Resposta **D**.",
        {"A": "9 é a média das **frequências** (6 + 12 + 9) ÷ 3 = 9, não das idades. Também é a menor idade.",
         "B": "12 é a **maior frequência** (número de alunos de 18 anos), não uma idade média.",
         "C": "18 é a **moda** (idade mais frequente) e também a média simples das três idades (9 + 18 + 27) ÷ 3, que ignora quantos alunos há em cada idade.",
         "E": "27 é a maior idade e também o **número total de alunos**; não é a média."},
        "Em gráfico de frequências, a média é **ponderada**: some idade × frequência e divida pelo total de pessoas.",
        [rec("desc144", "correta", "Descomplica"), rec("tm_media", "dica", "Toda Matéria")],
        [cl(MAT, EST, MED, "Média ponderada a partir de gráfico de frequências")],
        "**Objetivo:** calcular média a partir de distribuição de frequências.\n\n**O que facilita:** números redondos (513/27 = 19).\n\n**O que dificulta:** confundir eixo de idade com eixo de frequência; a média simples (18) coincide com a moda e é a armadilha principal (C, conferida).\n\n**Dados do INEP:** H27 (calcular medidas de tendência central); fácil.",
        "Faça a turma construir o gráfico das próprias idades (ou do número de irmãos) e calcular média, moda e mediana. Discuta por que a média simples dos valores distintos dá errado.",
        "Pesquisas do IBGE divulgam médias ponderadas o tempo todo (idade média, renda média); entender pesos ajuda a ler essas notícias com senso crítico.",
        recp("desc144", "tm_media"),
        fontes(144)),
    "145": mc(
        "Um estudo do IBGE mostrou que a leitura ocupa, em média, **6 minutos por dia**. Por faixa: **10 a 24 anos, 3 minutos**; **24 a 60 anos, 5 minutos**; **60 anos ou mais, 12 minutos**. As porcentagens de entrevistados foram: 10–24 anos: **x**; 24–60 anos: **y**; 60 ou mais: **x**.\n\nA pergunta: quanto valem x e y?",
        "Duas equações:\n\n**1. Porcentagens somam 100:** x + y + x = 100 → **2x + y = 100**.\n\n**2. Média ponderada = 6:** (3x + 5y + 12x) ÷ 100 = 6 → 15x + 5y = 600 → **3x + y = 120**.\n\nSubtraindo a primeira da segunda: **x = 20**; então y = 100 − 40 = **60**. Resposta **C** (20 e 60).\n\nConferência: (3·20 + 5·60 + 12·20) ÷ 100 = (60 + 300 + 240) ÷ 100 = 6 ✓.",
        {"A": "10 e 80 somam 100 com x duas vezes, mas a média daria (30 + 400 + 120) ÷ 100 = 5,5 minutos, não 6.",
         "B": "10 e 90 saem de esquecer que x aparece **duas vezes** no quadro: usando x + y = 100 com a média, chega-se a x = 10 e y = 90.",
         "D": "20 e 80: o x está certo, mas y = 80 vem de x + y = 100 (esquecendo de novo o segundo x); as porcentagens somariam 120%.",
         "E": "25 e 50 somam 100 (25 + 50 + 25), mas a média daria (75 + 250 + 300) ÷ 100 = 6,25 minutos."},
        "Monte uma equação para \"somam 100%\" e outra para a **média ponderada**. Repare que x aparece **duas vezes** no quadro.",
        [rec("desc145", "correta", "Descomplica")],
        [cl(MAT, EST, MED, "Média ponderada com pesos desconhecidos"),
         cl(MAT, "Conhecimentos algébricos/geométricos", "paralelismo e perpendicularidade, sistemas de equações", "Sistema linear 2×2 a partir de porcentagens")],
        "**Objetivo:** montar e resolver um sistema a partir de média ponderada.\n\n**O que facilita:** testar as alternativas nas duas condições também resolve.\n\n**O que dificulta:** perceber que x aparece duas vezes; esquecer isso leva a B (conta conferida). Pelos dados do INEP, uma das questões mais difíceis de Matemática da prova.\n\n**Dados do INEP:** H28 (resolver problema com dados apresentados em tabelas ou gráficos); difícil (nota 821).\n\n(Sem resolução completa publicada nos trechos consultados além do gabarito; resolvido por dois caminhos: sistema e teste das alternativas.)",
        "Use a própria turma: pergunte quantos minutos por dia cada um lê e calcule a média por grupo (por exemplo, meninos e meninas). Depois esconda as porcentagens e peça para descobri-las pela média geral.",
        "Pesquisas como a Retratos da Leitura no Brasil mostram que o tempo dedicado à leitura de livros é baixo no país e varia muito por idade e escolaridade.",
        recp("desc145"),
        fontes(145)),
    "146": mc(
        "Com a ração atual, os coelhos atingem **média 10 kg** e **desvio padrão 1 kg**. Com a ração nova, a amostra teve **desvio padrão 1,5 kg**. O zootecnista trocará de ração se o **coeficiente de variação** (CV = s / x̄, desvio padrão dividido pela média) da ração nova for **menor** que o da atual.\n\nA pergunta: a média da amostra nova precisa ser maior que quanto?",
        "**CV atual:** 1 ÷ 10 = **0,1**.\n\n**Condição para trocar:** CV novo < 0,1 → 1,5 ÷ x̄ < 0,1 → x̄ > 1,5 ÷ 0,1 → **x̄ > 15 kg**.\n\nResposta **E**.",
        {"A": "5,0 kg tornaria o CV da ração nova 1,5 ÷ 5 = 0,3, três vezes **maior** que o atual. Não encontramos um erro comum que leve exatamente a 5.",
         "B": "9,5 kg sai de subtrair a diferença dos desvios (10 − 0,5); o CV seria 1,5 ÷ 9,5 ≈ 0,16, maior que 0,1.",
         "C": "10 kg é a média atual; com ela, o CV da nova seria 0,15, pior que 0,1.",
         "D": "10,5 kg sai de somar a diferença dos desvios à média (10 + 0,5), como se a relação fosse aditiva; o CV seria 1,5 ÷ 10,5 ≈ 0,14."},
        "CV é uma **razão**: para manter (ou baixar) o CV com desvio 1,5 vez maior, a média precisa ser **mais que 1,5 vez maior**.",
        [rec("desc146", "correta", "Descomplica"), rec("ass146", "analise", "Plataforma Assaad"), rec("ufg_cv", "dica", "Ciência Animal Brasileira")],
        [cl(MAT, EST, "desvios e variância", "Coeficiente de variação para comparar dispersões"),
         cl(MAT, ALG, "equações e inequações", "Inequação com a média como incógnita")],
        "**Objetivo:** usar o coeficiente de variação como critério de decisão.\n\n**O que facilita:** a fórmula do CV é dada.\n\n**O que dificulta:** montar a inequação com a média como incógnita; quem pensa em diferenças (aditivas) em vez de razões cai em B ou D (contas conferidas).\n\n**Dados do INEP:** H28 (resolver problema com dados apresentados em tabelas ou gráficos); mediana.",
        "Compare duas turmas com médias e desvios diferentes (ex.: notas 5 ± 1 e 8 ± 1,2) e peça que os alunos digam qual é \"mais homogênea\". Mostre que o desvio sozinho engana e o CV corrige.",
        "Em experimentos com animais e plantas, o coeficiente de variação é usado para avaliar a precisão dos ensaios; o artigo da UFG propõe faixas de CV típicas para pesquisas com coelhos.",
        recp("desc146", "ass146", "ufg_cv"),
        fontes(146)),
    "147": mc(
        "Na **Cifra de César** do exemplo, cada letra é trocada pela que vem **três posições à frente** (A→D, B→E, … X→A, Y→B, Z→C). Um gráfico mostra a frequência das letras no romance *O guarani*: as mais frequentes são, em ordem, **A** (≈ 70 mil), **E** (≈ 64 mil), **O** (≈ 52 mil) e **S** (≈ 39 mil).\n\nA pergunta: depois de codificar o texto, quais serão as quatro letras mais frequentes, em ordem decrescente?",
        "A codificação só **troca o nome** das letras; as frequências acompanham a troca. As mais frequentes do original eram A, E, O, S. Avançando 3 posições:\n- A → **D**\n- E → **H**\n- O → **R**\n- S → **V**\n\nResposta **C**: D, H, R e V.",
        {"A": "A, E, O e S são as mais frequentes do texto **original**, antes da codificação.",
         "B": "D, E, F e G parecem vir de aplicar o deslocamento à sequência A, B, C, D (as primeiras letras do alfabeto), e não às mais frequentes.",
         "D": "R, L, B e X misturam deslocamentos para a frente e para trás nas letras originais; não seguem a regra de +3.",
         "E": "X, B, L e P saem de deslocar as letras A, E, O, S **três posições para trás** (A→X, E→B, O→L, S→P), o sentido contrário ao do exemplo."},
        "Na cifra de substituição, a letra muda mas a **frequência viaja junto**: codifique as mais frequentes do original.",
        [rec("desc147", "correta", "Descomplica")],
        [cl(MAT, EST, "representação e análise de dados", "Análise de frequências em gráfico de barras"),
         cl(MAT, NUM, "relações de dependência entre grandezas", "Cifra de César: deslocamento cíclico das letras")],
        "**Objetivo:** ler um gráfico de frequências e aplicar uma transformação.\n\n**O que facilita:** a tabela de codificação está pronta.\n\n**O que dificulta:** ler corretamente as letras no gráfico (o eixo tem 26 barras) e lembrar de codificar; A pega quem para no original.\n\n**Dados do INEP:** H25 (resolver problema com dados de gráficos ou tabelas); fácil.",
        "Proponha que grupos codifiquem uma frase com deslocamentos secretos e troquem entre si; os outros grupos decifram contando as letras mais frequentes. É uma introdução lúdica à criptografia.",
        "A criptografia moderna (bancos, mensagens) não usa substituição simples justamente porque a análise de frequências a quebra em minutos; algoritmos atuais embaralham padrões estatísticos.",
        recp("desc147"),
        fontes(147)),
    "148": mc(
        "Um quadro dá o número de terremotos de magnitude ≥ 7 por ano, de 2000 a 2011: 15, 16, 13, 15, 16, 11, 11, 18, 12, 17, 24, 20. Um pesquisador considera a **mediana** o número anual típico.\n\nA pergunta: qual é esse número típico?",
        "**1. Ordene** os 12 valores: 11, 11, 12, 13, 15, **15, 16**, 16, 17, 18, 20, 24.\n\n**2.** Com 12 valores (par), a mediana é a média dos dois centrais (6º e 7º): (15 + 16) ÷ 2 = **15,5**. Resposta **C**.",
        {"A": "11 sai de pegar os dois valores centrais **sem ordenar** a lista (6º e 7º da tabela: 11 e 11). Também é o menor valor.",
         "B": "15 é só o 6º valor ordenado; com quantidade par de dados, é preciso fazer a média dos **dois** centrais.",
         "D": "15,7 é a **média aritmética** (188 ÷ 12 ≈ 15,67), não a mediana.",
         "E": "17,5 é o ponto médio entre o menor e o maior valor ((11 + 24) ÷ 2), não a mediana."},
        "Mediana: **ordene primeiro**. Se a quantidade for par, faça a média dos dois do meio.",
        [rec("desc148", "correta", "Descomplica"), rec("ass148", "analise", "Plataforma Assaad"), rec("tm_media", "dica", "Toda Matéria")],
        [cl(MAT, EST, MED, "Mediana de quantidade par de dados")],
        "**Objetivo:** calcular a mediana corretamente.\n\n**O que facilita:** poucos dados.\n\n**O que dificulta:** esquecer de ordenar (A) ou de fazer a média dos dois centrais (B); a média (D) atrai quem confunde as medidas (todas as contas conferidas).\n\n**Dados do INEP:** H27 (calcular medidas de tendência central); fácil.",
        "Peça que os alunos calculem média e mediana do número de terremotos e discutam qual representa melhor um \"ano típico\" se 2010 tivesse tido 60 terremotos. Mostre como a média é puxada por valores extremos.",
        "O Serviço Geológico dos EUA (USGS) registra em média cerca de 15 terremotos de magnitude 7 ou mais por ano no mundo, valor próximo à mediana da questão.",
        recp("desc148", "ass148", "tm_media"),
        fontes(148)),
    "149": mc(
        "Um gráfico mostra receita e despesa (em milhões) de uma empresa de janeiro a maio. Receitas: jan 10, fev 20, mar 15, abr 20, mai 28. Despesas: jan 5, fev 10, mar 10, abr 15, mai 25. O **lucro** é receita − despesa. A previsão é que o lucro dos próximos meses não seja inferior ao **maior lucro** até maio.\n\nA pergunta: o lucro futuro deve ser maior ou igual ao de qual mês?",
        "Lucro de cada mês:\n- jan: 10 − 5 = 5\n- **fev: 20 − 10 = 10**\n- mar: 15 − 10 = 5\n- abr: 20 − 15 = 5\n- mai: 28 − 25 = 3\n\nO maior lucro foi o de **fevereiro**. Resposta **B**.",
        {"A": "Janeiro teve lucro 5, metade do de fevereiro.",
         "C": "Março teve lucro 5: a receita caiu em relação a fevereiro.",
         "D": "Abril teve receita igual à de fevereiro (20), mas despesa maior (15): lucro 5.",
         "E": "Maio tem a **maior receita** (28), mas também a maior despesa (25): o lucro foi o menor do período (3)."},
        "Lucro é a **distância entre as duas linhas** do gráfico, não a altura da receita.",
        [rec("desc149", "correta", "Descomplica"), rec("ass149", "analise", "Plataforma Assaad")],
        [cl(MAT, EST, "representação e análise de dados", "Diferença entre duas séries em gráfico de linhas"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Lucro = receita − despesa")],
        "**Objetivo:** extrair e comparar diferenças entre duas curvas.\n\n**O que facilita:** os pontos caem em valores inteiros da malha.\n\n**O que dificulta:** maio, com a maior receita, é a armadilha visual.\n\n**Dados do INEP:** H24 (utilizar informações de gráficos para fazer inferências); fácil.",
        "Dê um gráfico de receitas e despesas de uma cantina escolar (inventado ou real) e peça que os alunos pintem a área entre as linhas e identifiquem o melhor mês. Discuta faturamento × lucro.",
        "Notícias sobre empresas costumam destacar o faturamento recorde, mas o que importa para a saúde do negócio é o lucro; muitas empresas faturam mais e lucram menos.",
        recp("desc149", "ass149"),
        fontes(149)),
    "150": mc(
        "Um gráfico mostra o volume de vendas de antidepressivos (em milhões): 2005: **236**; 2006: 294; 2007: 370; 2008: 465; 2009: **519,2**.\n\nA pergunta: qual foi o aumento **percentual** de 2005 a 2009?",
        "Aumento percentual = (final − inicial) ÷ inicial × 100:\n\n(519,2 − 236) ÷ 236 = 283,2 ÷ 236 = **1,2** → **120%**. Resposta **C**.",
        {"A": "45,4 sai de dividir 236 por 519,2 (≈ 0,454): a razão invertida, sem significado de aumento.",
         "B": "54,5 sai de dividir o aumento pelo valor **final** em vez do inicial: 283,2 ÷ 519,2 ≈ 0,545.",
         "D": "220 é a razão 519,2 ÷ 236 = 2,2 lida como porcentagem: o valor final é 220% do inicial, mas o **aumento** é de 120%.",
         "E": "283,2 é o aumento **absoluto** (em milhões), não o percentual."},
        "Aumento percentual = **variação ÷ valor inicial**. O valor final ser 220% do inicial significa aumento de 120%.",
        [rec("desc150", "correta", "Descomplica"), rec("ass150", "analise", "Plataforma Assaad"), rec("qc150", "D", "QConcursos")],
        [cl(MAT, NUM, "porcentagem e juros", "Variação percentual entre dois valores"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de gráfico de linhas com rótulos")],
        "**Objetivo:** calcular variação percentual.\n\n**O que facilita:** os valores estão escritos no gráfico.\n\n**O que dificulta:** confundir \"é 220% de\" com \"aumentou 220%\" (D) e usar a base errada (B); todas as contas dos distratores foram conferidas.\n\n**Dados do INEP:** H25 (resolver problema com dados de gráficos ou tabelas); mediana.",
        "Treine a diferença entre \"passou a ser x% de\" e \"aumentou x%\" com preços do supermercado: um produto de R$ 10 que passou a custar R$ 22 aumentou quanto?",
        "O consumo de antidepressivos no Brasil seguiu crescendo nos anos seguintes, como mostram estudos do mercado farmacêutico brasileiro; o tema envolve saúde mental, acesso a tratamento e uso racional de medicamentos.",
        recp("desc150", "ass150", "pmc_antidep"),
        fontes(150)),
}

salvar(PROVA, F)
