#!/usr/bin/env python3
"""ENEM 2012, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 161 a 170 (Matemática)."""
from base import cl, mc, salvar
from r2012reg_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 26/12/2026 (endereços da lista docs/status/listas/descomplica_2012_D2.txt).
# Em 9 das 10, a frase "A resposta correta da questão N do segundo dia do Enem 2012 ... é a alternativa X"
# traz o número certo da questão e a letra do gabarito oficial.
# Q165: a página diz "alternativa E", mas o gabarito oficial do banco é C, e o comentário da própria página
# (A até o centro da base, depois até M, ponto médio de BC, depois até C) descreve a figura da alternativa C.
# A conta refeita aqui também dá C; vale o gabarito oficial.
registrar("161", "joao-decidiu-contratar-os-servicos-de-uma-empresa-por-telefone-atraves-sac/")
registrar("162", "o-grafico-fornece-os-valores-das-acoes-da-empresa-xpn-no-periodo-das-10-17-horas-num-dia-em-que/")
registrar("163", "figura-seguir-apresenta-dois-graficos-com-informacoes-sobre-reclamacoes-diarias-recebidas/")
registrar("164", "uma-mae-recorreu-bula-para-verificar-dosagem-de-um-remedio-que-precisava-dar-seu-filho/")
registrar("165", "joao-propos-um-desafio-bruno-seu-colega-de-classe-ele-iria-descrever-um-deslocamento/")
registrar("166", "curvas-de-oferta-e-de-demanda-de-um-produto-representam-respectivamente-quantidades/")
registrar("167", "nos-shopping-centers-costumam-existir-parques-com-varios-brinquedos-e-jogos-os-usuarios-colocam/")
registrar("168", "dentre-outros-objetos-de-pesquisa-alometria-estuda-relacao-entre-medidas-de-diferentes-partes/")
registrar("169", "um-aluno-registrou-notas-bimestrais-de-algumas-de-suas-disciplinas-numa-tabela/")
registrar("170", "existem-no-mercado-chuveiros-eletricos-de-diferentes-potencias-que-representam-consumos-e-custos/")

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
FIG = "características das figuras geométricas planas e espaciais"
RAZ = "razões e proporções"
DEP = "relações de dependência entre grandezas"
DADOS = "representação e análise de dados"
OPER = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
FUNC = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"
EQ = "equações e inequações"
GRAF = "gráficos e funções"
MEDIA = "medidas de tendência central (médias, moda e mediana)"

F = {
    "161": mc(
        "João ligou para o SAC (Serviço de Atendimento ao Consumidor) de uma empresa e anotou o número de protocolo, mas não entendeu um dos algarismos. Ele anotou **1 3 _ 9 8 2 0 7**; o espaço vazio é o algarismo que faltou.\n\nA pergunta: qual é a posição do algarismo que falta?\n\nA) centena\nB) dezena de milhar\nC) centena de milhar\nD) milhão\nE) centena de milhão",
        "Conte as posições **da direita para a esquerda**:\n\n- 7: unidade\n- 0: dezena\n- 2: centena\n- 8: unidade de milhar\n- 9: dezena de milhar\n- **_ : centena de milhar**\n- 3: unidade de milhão\n- 1: dezena de milhão\n\nResposta **C**.",
        {"A": "A centena é a 3ª posição da direita, ocupada pelo 2.",
         "B": "A dezena de milhar é a posição do 9, logo à direita do espaço vazio.",
         "D": "A unidade de milhão é a posição do 3, logo à esquerda do espaço vazio.",
         "E": "O número tem 8 algarismos; a centena de milhão seria a 9ª posição, que não existe aqui."},
        "Comece pela direita: unidade, dezena, centena, unidade de milhar... Em que posição cai o espaço vazio?",
        recs("161"),
        [cl(MAT, NUM, OPER, "Valor posicional no sistema decimal"),
         cl(MAT, NUM, OPER, "Ordens e classes dos números naturais")],
        prof("161",
             "identificar a ordem de um algarismo num número de 8 algarismos.",
             "a contagem das ordens é direta.",
             "o aluno que conta da esquerda para a direita erra a posição.",
             "A H1 pede reconhecer, no contexto social, diferentes significados e representações dos números e operações; aqui o passo decisivo é ler o protocolo como um número com ordens e classes."),
        "Escreva números grandes no quadro e peça que os alunos digam a ordem de cada algarismo, separando as classes com pontos.",
        "O Código de Defesa do Consumidor e a regulamentação dos SACs garantem ao consumidor o direito a um número de protocolo do atendimento.",
        recsp("161"),
        fontes("161")),
    "162": mc(
        "O gráfico mostra o valor das ações da empresa XPN das 10 às 17 horas de um dia. Valores lidos no gráfico (em reais): **10h: 150**; 11h: 280; 12h: 200; **13h: 380**; 14h: 330; **15h: 460**; **16h: 100**; **17h: 200**.\n\nCinco investidores compraram e venderam o mesmo volume de ações, em horários diferentes:\n\n| Investidor | Compra | Venda |\n|---|---|---|\n| 1 | 10h | 15h |\n| 2 | 10h | 17h |\n| 3 | 13h | 15h |\n| 4 | 15h | 16h |\n| 5 | 16h | 17h |\n\nA pergunta: qual investidor fez o melhor negócio?\n\nA) 1\nB) 2\nC) 3\nD) 4\nE) 5",
        "O ganho é **preço de venda − preço de compra**:\n\n- 1: 460 − 150 = **310**\n- 2: 200 − 150 = 50\n- 3: 460 − 380 = 80\n- 4: 100 − 460 = −360 (prejuízo)\n- 5: 200 − 100 = 100\n\nO maior ganho é o do investidor **1**. Resposta **A**.",
        {"B": "Ganhou só R$ 50 por ação: vendeu às 17h, depois da queda.",
         "C": "Vendeu no pico, mas comprou caro (380): ganhou R$ 80.",
         "D": "Comprou no pico e vendeu no fundo: teve prejuízo de R$ 360.",
         "E": "Comprou no ponto mais baixo, mas vendeu a 200: ganhou R$ 100."},
        "Leia no gráfico o valor da ação na hora da compra e na hora da venda de cada investidor. Quem tem a maior diferença?",
        recs("162"),
        [cl(MAT, EST, DADOS, "Leitura de gráfico e tabela combinados"),
         cl(MAT, NUM, OPER, "Diferença entre valores")],
        prof("162",
             "calcular o ganho de cada investidor com valores lidos no gráfico.",
             "os pontos do gráfico estão marcados com linhas tracejadas até os eixos.",
             "o aluno precisa cruzar duas informações (tabela e gráfico) para cada investidor.",
             "A H25 pede resolver problema com dados apresentados em tabelas ou gráficos; aqui o passo decisivo é transformar cada linha da tabela em uma diferença de valores do gráfico."),
        "Simule uma bolsa de valores em sala com um gráfico inventado e peça que cada aluno escolha a hora de comprar e de vender.",
        "No Brasil, as ações são negociadas na B3, a bolsa de valores de São Paulo.",
        recsp("162"),
        fontes("162")),
    "163": mc(
        "O gráfico mostra, numa semana, as reclamações que o SAC de uma empresa **recebeu** (linha tracejada) e **resolveu** (linha contínua) em cada dia. Valores aproximados lidos no gráfico:\n\n| Dia | Recebidas | Resolvidas |\n|---|---|---|\n| Qui | 17 | 16 |\n| Sex | 15 | 11 |\n| Sáb | 0 | 0 |\n| Dom | 0 | 0 |\n| Seg | 14 | 2 |\n| Ter | 20 | 26 |\n| Qua | 5 | 9 |\n\nA eficiência é \"muito boa\" nos dias em que as reclamações **resolvidas excedem** as recebidas.\n\nA pergunta: em que dias a eficiência foi muito boa?\n\nA) segunda e terça\nB) terça e quarta\nC) terça e quinta\nD) quinta, sábado e domingo\nE) segunda, quinta e sexta",
        "Procure os dias em que a linha **contínua** (resolvidas) fica **acima** da tracejada (recebidas):\n\n- **Terça**: 26 resolvidas, 20 recebidas.\n- **Quarta**: 9 resolvidas, 5 recebidas.\n\nNos outros dias, a linha contínua fica abaixo ou igual. Resposta **B**.",
        {"A": "Na segunda, as resolvidas (2) ficaram bem abaixo das recebidas (14).",
         "C": "Na quinta, as resolvidas (16) ficaram um pouco abaixo das recebidas (17).",
         "D": "No sábado e no domingo, os valores são iguais (zero); \"exceder\" exige mais resolvidas.",
         "E": "Segunda, quinta e sexta são justamente dias em que as recebidas superaram as resolvidas."},
        "Qual linha representa as reclamações resolvidas? Em que dias ela fica acima da outra?",
        recs("163"),
        [cl(MAT, EST, DADOS, "Comparação de duas séries num gráfico de linhas"),
         cl(MAT, ALG, GRAF, "Leitura de pontos em gráfico")],
        prof("163",
             "comparar duas séries num gráfico de linhas e aplicar o critério do texto.",
             "as duas linhas se distinguem pelo traço (tracejada e contínua).",
             "o aluno pode confundir qual linha é qual e marcar os dias opostos (E), ou incluir dias de empate (D).",
             "A H26 pede analisar informações expressas em gráficos ou tabelas como recurso para a construção de argumentos; aqui o passo decisivo é aplicar o critério \"resolvidas excedem recebidas\" ponto a ponto."),
        "Peça que os alunos registrem por uma semana as tarefas recebidas e entregues e façam o mesmo tipo de gráfico.",
        "Empresas acompanham indicadores de atendimento como o tempo de resposta e a taxa de resolução das reclamações.",
        recsp("163"),
        fontes("163")),
    "164": mc(
        "A bula de um remédio recomenda **5 gotas para cada 2 kg** de massa corporal, a cada 8 horas. Uma mãe deu corretamente **30 gotas** ao filho a cada 8 horas.\n\nA pergunta: qual é a massa corporal do filho?\n\nA) 12 kg\nB) 16 kg\nC) 24 kg\nD) 36 kg\nE) 75 kg",
        "As grandezas são **diretamente proporcionais**:\n\n- 30 gotas ÷ 5 gotas = **6** porções de 5 gotas.\n- Cada porção corresponde a 2 kg: 6 × 2 = **12 kg**.\n\nResposta **A**.",
        {"B": "Não sai da proporção 5 gotas : 2 kg; a massa certa é 12 kg.",
         "C": "É o dobro da resposta: não corresponde à proporção 5 : 2.",
         "D": "Não sai da proporção 5 gotas : 2 kg.",
         "E": "Inverte a proporção: 30 × 5 ÷ 2 = 75, como se fossem 2 gotas para cada 5 kg."},
        "Quantas vezes 5 gotas cabem em 30 gotas? Cada uma dessas vezes vale quantos quilos?",
        recs("164"),
        [cl(MAT, NUM, RAZ, "Regra de três simples direta"),
         cl(MAT, NUM, DEP, "Dose proporcional à massa")],
        prof("164",
             "resolver uma proporção direta entre gotas e massa corporal.",
             "os números são pequenos e a divisão é exata.",
             "E atrai quem monta a regra de três invertida.",
             "A H16 pede resolver situação-problema envolvendo a variação de grandezas direta ou inversamente proporcionais; aqui o passo decisivo é montar a proporção na ordem certa."),
        "Leve bulas de remédios infantis e peça que os alunos calculem a dose para crianças de massas diferentes.",
        "Doses de remédios infantis costumam ser calculadas pela massa da criança, e a bula traz essa orientação.",
        recsp("164"),
        fontes("164")),
    "165": mc(
        "João descreve um caminho numa pirâmide de base quadrada **ABCD** e vértice **E** (no alto, acima do centro da base). **M** é o ponto médio da aresta **BC**. O caminho, sempre em linha reta, vai de **A até E**, depois de **E até M**, e depois de **M até C**. Bruno deve desenhar a projeção desse caminho no plano da base.\n\nAs alternativas mostram o quadrado da base, com D no alto à esquerda, C no alto à direita, A embaixo à esquerda e B embaixo à direita (BC é o lado direito):\n\nA) de A pela metade de AB, depois sobe ao meio do quadrado, vai à direita até BC e sobe até C (\"escada\");\nB) de A em linha reta até o meio de BC e depois sobe até C;\nC) de A em diagonal até o centro do quadrado, depois em linha reta até o meio de BC, e depois sobe até C;\nD) de A em linha reta até C (a diagonal);\nE) de A em diagonal até o centro, sobe até o lado DC e segue por ele até C.",
        "Projetar é \"descer\" cada ponto em linha reta até a base:\n\n- **A**, **M** e **C** já estão na base: ficam onde estão.\n- **E** fica acima do **centro do quadrado**: sua projeção é o centro.\n\nO desenho é: A → centro (meia diagonal), centro → M (meio do lado BC), M → C (subindo pelo lado BC). Resposta **C**.",
        {"A": "Não passa pelo centro, que é a projeção de E.",
         "B": "Vai direto de A a M, sem passar pelo centro da base.",
         "D": "Liga A a C direto, sem passar por M.",
         "E": "Passa pelo centro, mas depois vai até o lado DC; M fica no lado BC."},
        "Onde cai a sombra do vértice E na base? E o ponto M, em qual lado do quadrado ele está?",
        recs("165"),
        [cl(MAT, GEO, FIG, "Projeção ortogonal de um caminho na pirâmide"),
         cl(MAT, GEO, FIG, "Elementos da pirâmide de base quadrada")],
        prof("165",
             "projetar no plano da base um caminho formado por segmentos na pirâmide.",
             "só um ponto (E) não está na base, e sua projeção é o centro.",
             "o aluno precisa localizar M no lado certo do quadrado e lembrar que o caminho passa pelo centro (E).",
             "A H6 pede interpretar a localização e a movimentação de pessoas ou objetos no espaço tridimensional e sua representação no espaço bidimensional; aqui o passo decisivo é achar a projeção do vértice da pirâmide."),
        "Monte uma pirâmide de papel, marque o caminho com barbante e ilumine de cima com uma lanterna para ver a sombra na mesa.",
        "Plantas de arquitetura são projeções ortogonais: mostram o edifício visto de cima.",
        recsp("165"),
        fontes("165")),
    "166": mc(
        "As quantidades de **oferta** (Q_O) e de **demanda** (Q_D) de um produto dependem do preço P:\n\nQ_O = −20 + 4P\nQ_D = 46 − 2P\n\nO **preço de equilíbrio** é aquele em que a oferta e a demanda se igualam.\n\nA pergunta: qual é o preço de equilíbrio?\n\nA) 5\nB) 11\nC) 13\nD) 23\nE) 33",
        "Iguale as duas expressões:\n\n−20 + 4P = 46 − 2P\n4P + 2P = 46 + 20\n6P = 66\n**P = 11**\n\nConferindo: Q_O = −20 + 44 = 24 e Q_D = 46 − 22 = 24. Resposta **B**.",
        {"A": "É o preço em que a oferta é zero (−20 + 4P = 0), não o de equilíbrio.",
         "C": "Sai de errar o sinal ao passar o −20 (46 − 20 = 26) e dividir por 2.",
         "D": "É o preço em que a demanda é zero (46 − 2P = 0).",
         "E": "Sai de dividir 66 por 2 em vez de por 6 (esquecendo de juntar 4P e 2P)."},
        "Escreva Q_O = Q_D e resolva a equação. Junte os termos com P de um lado e os números do outro.",
        recs("166"),
        [cl(MAT, ALG, EQ, "Equação do 1º grau"),
         cl(MAT, ALG, FUNC, "Intersecção de duas funções do 1º grau")],
        prof("166",
             "igualar duas funções do 1º grau e resolver a equação.",
             "o texto explica o que é o preço de equilíbrio.",
             "o aluno precisa trocar os termos de lado com os sinais certos.",
             "A H21 pede resolver situação-problema cuja modelagem envolva conhecimentos algébricos; aqui o passo decisivo é transformar \"oferta igual à demanda\" em equação."),
        "Desenhe as duas retas num papel quadriculado e mostre que elas se cruzam no ponto (11, 24).",
        "Quando a oferta de um produto cai (por exemplo, numa safra ruim), o preço tende a subir, e a demanda tende a diminuir.",
        recsp("166"),
        fontes("166")),
    "167": mc(
        "Num parque de shopping, cada período de uso de um brinquedo custa **R$ 3,00**. A criança ganha **20 tíquetes** por período e quer trocá-los por uma bicicleta que custa **9 200 tíquetes**.\n\nA pergunta: quanto ela gasta, em reais, para juntar os tíquetes da bicicleta?\n\nA) 153\nB) 460\nC) 1 218\nD) 1 380\nE) 3 066",
        "- Períodos necessários: 9 200 ÷ 20 = **460**.\n- Custo: 460 × R$ 3,00 = **R$ 1 380,00**.\n\nResposta **D**.",
        {"A": "Sai de dividir 460 por 3 em vez de multiplicar.",
         "B": "É o número de períodos, não o valor gasto.",
         "C": "Não sai de 9 200 ÷ 20 × 3; o gasto certo é R$ 1 380.",
         "E": "Sai de dividir 9 200 por 3, ignorando os 20 tíquetes por período."},
        "Quantos períodos ela precisa jogar para juntar 9 200 tíquetes? Quanto custa cada período?",
        recs("167"),
        [cl(MAT, NUM, OPER, "Divisão e multiplicação em problema de duas etapas"),
         cl(MAT, NUM, RAZ, "Taxa de tíquetes por período")],
        prof("167",
             "encadear divisão e multiplicação para obter o gasto total.",
             "os números dão divisão exata.",
             "o aluno precisa escolher as operações certas em cada etapa; B atrai quem para na primeira.",
             "A H4 pede avaliar a razoabilidade de um resultado numérico na construção de argumentos sobre afirmações quantitativas; aqui o passo decisivo é perceber que a bicicleta \"sai\" por R$ 1 380 em créditos."),
        "Peça que os alunos comparem o gasto com o preço de uma bicicleta numa loja e discutam se a troca vale a pena.",
        "Muitos parques de jogos funcionam com cartões de créditos e tíquetes trocados por prêmios.",
        recsp("167"),
        fontes("167")),
    "168": mc(
        "A Alometria estuda a relação entre medidas de partes do corpo. Segundo ela, a área A da superfície do corpo se relaciona com a massa m pela fórmula **A = k · m^(2/3)**, em que k é uma constante positiva.\n\nA pergunta: se, da infância à maioridade, a massa de uma pessoa é multiplicada por 8, por quanto será multiplicada a área da superfície corporal?\n\nA) ∛16\nB) 4\nC) √24\nD) 8\nE) 64",
        "Troque m por 8m:\n\nA' = k · (8m)^(2/3) = 8^(2/3) · k · m^(2/3) = 8^(2/3) · A\n\nE 8^(2/3) = (∛8)² = 2² = **4**. A área é multiplicada por 4. Resposta **B**.",
        {"A": "∛16 ≈ 2,5; não corresponde a 8^(2/3).",
         "C": "√24 ≈ 4,9; não corresponde a 8^(2/3).",
         "D": "Supõe que a área cresce na mesma proporção que a massa, ignorando o expoente 2/3.",
         "E": "Calcula 8², esquecendo a raiz cúbica do expoente 2/3."},
        "Como se calcula 8 elevado a 2/3? Primeiro a raiz cúbica, depois o quadrado.",
        recs("168"),
        [cl(MAT, ALG, FUNC, "Função potência com expoente fracionário"),
         cl(MAT, NUM, OPER, "Potência de expoente racional")],
        prof("168",
             "aplicar a propriedade da potência de um produto com expoente fracionário.",
             "8 é um cubo perfeito, o que deixa a conta exata.",
             "o aluno precisa saber que m^(2/3) é a raiz cúbica de m ao quadrado; D e E atraem quem ignora parte do expoente.",
             "A H21 pede resolver situação-problema cuja modelagem envolva conhecimentos algébricos; aqui o passo decisivo é ver que o fator 8 sai da potência como 8^(2/3)."),
        "Compare um cubo de lado 1 com um de lado 2: o volume (massa) fica 8 vezes maior e a área, 4 vezes. Mostre que é a mesma relação da fórmula.",
        "A fórmula da área da superfície corporal é usada na medicina, por exemplo, para calcular doses de quimioterapia.",
        recsp("168"),
        fontes("168")),
    "169": mc(
        "Um aluno registrou suas notas bimestrais numa tabela. Os números formam uma **matriz 4 × 4** (4 linhas, 4 colunas):\n\n| | 1º bim. | 2º bim. | 3º bim. | 4º bim. |\n|---|---|---|---|---|\n| Matemática | 5,9 | 6,2 | 4,5 | 5,5 |\n| Português | 6,6 | 7,1 | 6,5 | 8,4 |\n| Geografia | 8,6 | 6,8 | 7,8 | 9,0 |\n| História | 6,2 | 5,6 | 5,9 | 7,7 |\n\nTodas as provas têm o mesmo peso. Ele calculou as médias anuais com um produto de matrizes.\n\nA pergunta: por qual matriz ele multiplicou a matriz da tabela?\n\nA) uma linha com quatro elementos 1/2\nB) uma linha com quatro elementos 1/4\nC) uma coluna com quatro elementos 1\nD) uma coluna com quatro elementos 1/2\nE) uma coluna com quatro elementos 1/4",
        "A média de cada disciplina é (n1 + n2 + n3 + n4) ÷ 4 = n1·¼ + n2·¼ + n3·¼ + n4·¼.\n\nNo produto de matrizes, cada **linha** da tabela é multiplicada pela **coluna** da outra matriz, elemento a elemento, e os resultados são somados. Para isso, a outra matriz precisa ser uma **coluna 4 × 1** com todos os elementos iguais a **1/4**. O resultado é uma coluna com as 4 médias. Resposta **E**.",
        {"A": "Uma matriz linha 1 × 4 não pode multiplicar a 4 × 4 por esse lado: o número de colunas da primeira (4) teria de ser igual ao de linhas da segunda (1).",
         "B": "Tem os valores certos, mas como linha 1 × 4 o produto 4 × 4 por 1 × 4 não existe.",
         "C": "Dá a soma das notas de cada disciplina, não a média.",
         "D": "Dá metade da soma, ou seja, o dobro da média."},
        "Escreva a média de Matemática como uma soma de produtos. Por qual número cada nota é multiplicada?",
        recs("169"),
        [cl(MAT, ALG, EQ, "Produto de matrizes"),
         cl(MAT, EST, MEDIA, "Média aritmética simples")],
        prof("169",
             "representar o cálculo das médias como produto de uma matriz 4 × 4 por uma coluna.",
             "a média aritmética é conhecida dos alunos.",
             "o aluno precisa lembrar a condição de existência do produto (colunas da 1ª = linhas da 2ª) para descartar A e B.",
             "A H21 pede resolver situação-problema cuja modelagem envolva conhecimentos algébricos; aqui o passo decisivo é traduzir a média em produto linha por coluna."),
        "Peça que os alunos montem a matriz com as próprias notas e calculem as médias pelo produto de matrizes.",
        "Planilhas eletrônicas calculam médias e outras operações com tabelas inteiras, como as matrizes.",
        recsp("169"),
        fontes("169")),
    "170": mc(
        "A potência P de um chuveiro elétrico é dada por **P = R · i²**, em que R é a resistência elétrica e i é a corrente. O consumo de energia E é **diretamente proporcional** à potência.\n\nA pergunta: qual gráfico representa a relação entre a energia consumida E e a corrente i?\n\nA) uma reta que sai da origem e sobe;\nB) uma curva que começa alta e desce, encostando no eixo i;\nC) uma reta horizontal (E constante);\nD) uma curva que sai da origem e sobe cada vez mais rápido (parte de uma parábola);\nE) uma reta que começa alta e desce até o eixo i.",
        "- E é proporcional a P: E = c · P, com c constante.\n- P = R · i², então **E = c · R · i²**.\n\nCom c e R constantes, E é uma função do **2º grau** de i, sem termo de 1º grau nem constante: o gráfico é uma **parábola que passa pela origem** e, para i positivo, sobe cada vez mais rápido. Resposta **D**.",
        {"A": "Uma reta valeria se E fosse proporcional a i; mas a corrente aparece ao quadrado.",
         "B": "Uma curva que desce indica que E diminui quando i aumenta; a fórmula mostra o contrário.",
         "C": "E constante significaria que a corrente não influi no consumo.",
         "E": "A reta que desce indica E diminuindo com i, o que a fórmula não permite."},
        "Substitua P = R · i² em E proporcional a P. Que tipo de função de i aparece?",
        recs("170"),
        [cl(MAT, ALG, FUNC, "Função do 2º grau e seu gráfico"),
         cl(MAT, NUM, DEP, "Energia em função da corrente elétrica")],
        prof("170",
             "reconhecer que E depende do quadrado da corrente e escolher o gráfico de parábola.",
             "o texto dá as duas relações necessárias.",
             "o aluno precisa combinar as duas relações; A atrai quem enxerga só \"proporcional\".",
             "A H15 pede identificar a relação de dependência entre grandezas; aqui o passo decisivo é perceber o expoente 2 na corrente."),
        "Monte com os alunos uma tabela de E para i = 0, 1, 2, 3 (com c · R = 1) e marque os pontos para ver a parábola.",
        "O chuveiro elétrico costuma estar entre os aparelhos que mais consomem energia numa casa brasileira.",
        recsp("170"),
        fontes("170")),
}

salvar(PROVA, F)
