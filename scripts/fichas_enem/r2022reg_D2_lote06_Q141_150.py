#!/usr/bin/env python3
"""ENEM 2022, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 141 a 150."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_regular_D2_CD7"
MAT = "Matemática"
NUM, GEO, EST, ALG = ("Conhecimentos numéricos", "Conhecimentos geométricos",
                      "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos")
PE = "https://www.preparaenem.com/enem/enem-2022-questao-{n}-prova-azul.htm"
PEAMP = "https://www.preparaenem.com/amp/enem/enem-2022-questao-{n}-prova-azul.htm"
OBJ = "https://curso-objetivo.br/vestibular/resolucao_comentada/enem/2022/2dia/enem2022_2dia.pdf"
ELITE = "https://elitecampinas.com.br/wp-content/uploads/2023/11/enem_2022_dia_2.pdf"
DESC141 = "https://descomplica.com.br/gabarito-enem/questoes/2022/segundo-dia/probabilidade-de-pedro-ganhar-o-jogo-em-uma-das-duas-proximas-rodadas-e/"

URL = {141: PE.format(n=141), 142: PEAMP.format(n=142), 143: PE.format(n=143), 144: PEAMP.format(n=144),
       145: PE.format(n=145), 146: PE.format(n=146), 147: PE.format(n=147)}
for n, u in URL.items():
    novo(f"pe{n}", f"Questão {n} do ENEM 2022, prova azul: resolução (Prepara Enem / Sistema Poliedro)", u, "comentario")
novo("desc141", "Questão 141 comentada (Descomplica)", DESC141, "comentario")
novo("obj22", "Resolução comentada do 2º dia do ENEM 2022 (Curso Objetivo, PDF; confira a numeração do caderno)", OBJ, "comentario")
novo("elite22", "Resolução do 2º dia do ENEM 2022 (Elite Pré-Vestibular, PDF)", ELITE, "comentario")
novo("agatha_prob", "Probabilidade: questões do ENEM resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/simulados/probabilidade-1.php", "comentario")
novo("agatha_expr", "Expressões numéricas: questões do ENEM resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/basica/expressao-numerica.php", "comentario")


def fontes(n, *extra):
    f = [URL[n]] if n in URL else []
    if n == 141:
        f.append(DESC141)
    return tuple(f) + extra


SEM_FONTE = ("\n\n**Observação:** não encontramos nesta pesquisa uma resolução publicada específica desta questão "
             "(só os cadernos de resolução em PDF, sem conferência da numeração); por isso ela foi resolvida duas vezes, "
             "por caminhos diferentes, e os dois deram o mesmo resultado.")

F = {
    "141": mc(
        "Num bingo, cada cartela 4 × 4 tem números de 1 a 50, sem repetição. Ganha quem completar primeiro uma **linha, coluna ou diagonal**. Já saíram 03, 27, 07 e 48, todos na cartela de Pedro; os outros jogadores marcaram no máximo um desses números. Na cartela de Pedro:\n- **1ª linha:** 03, 48, 12, 27 → falta só o **12**;\n- **4ª coluna:** 27, 05, 45, 07 → faltam **05 e 45**;\n- **diagonal principal:** 03, 11, 19, 07 → faltam **11 e 19**.\n\nRestam 46 números. A pergunta: qual a probabilidade de Pedro ganhar numa das **duas próximas rodadas**?",
        "**Ganhar na 5ª rodada:** só se sair o **12**: **1/46**.\n\n**Ganhar na 6ª rodada** (sem ter ganho na 5ª): conte os pares ordenados (1º sorteio, 2º sorteio) entre 46 × 45 possíveis:\n- 1º sorteio qualquer número que não seja o 12 (45 opções) e 2º sorteio o 12: **45** pares;\n- completar a coluna: 05 e depois 45, ou 45 e depois 05: **2** pares;\n- completar a diagonal: 11 e depois 19, ou 19 e depois 11: **2** pares.\n\nTotal: 45 + 2 + 2 = **49** pares → 49/(46 × 45).\n\nComo os outros jogadores têm no máximo um número marcado, ninguém mais ganha em duas rodadas. Probabilidade: **1/46 + 49/(46 × 45)**. Resposta **E**.",
        {"A": "1/46 + 1/45 trata a 6ª rodada como se só importasse sair o 12 entre 45 números, sem considerar que o 12 pode já ter saído na 5ª, e esquece a coluna e a diagonal.",
         "B": "2/(46 × 45) conta só os pares da coluna e da diagonal sem ordem (05-45 e 11-19) e esquece o caso mais provável: sair o 12 na 6ª rodada.",
         "C": "8/(46 × 45) não corresponde a uma contagem que identificamos: os pares que completam coluna ou diagonal são 4 (ordenados), e ainda faltaria o caso do 12.",
         "D": "43/(46 × 45) também não corresponde a uma contagem que identificamos; a contagem correta tem 45 casos com o 12 na 6ª rodada mais 4 da coluna e da diagonal."},
        "Separe por rodada e por **jeito de ganhar** (linha, coluna, diagonal). Em sorteios sem reposição, conte **pares ordenados**.",
        [rec("desc141", "correta", "Descomplica"), rec("pe141", "analise", "Prepara Enem / Sistema Poliedro"), rec("agatha_prob", "dica", "Projeto Agatha")],
        [cl(MAT, EST, "noções de probabilidade", "Probabilidade em sorteio sem reposição (bingo) em duas rodadas"),
         cl(MAT, NUM, "princípios de contagem", "Contagem de pares ordenados de sorteios")],
        "**Objetivo:** calcular uma probabilidade em duas etapas sem reposição, com vários modos de vitória.\n\n**O que facilita:** as alternativas têm a mesma primeira parcela (1/46), o que orienta a separar por rodada.\n\n**O que dificulta:** perceber os três caminhos de vitória na cartela e contar corretamente os casos da 6ª rodada (45 + 4).\n\n**Dados do INEP:** H28 (resolver situação-problema que envolva conhecimentos de estatística e probabilidade).",
        "Imprima a cartela de Pedro e peça aos alunos que circulem as linhas, colunas e diagonais \"quase completas\". Depois liste com eles os pares de sorteios que fazem Pedro ganhar na 6ª rodada.",
        "Bingos, loterias e sorteios são aplicações diretas de probabilidade; as chances de cada jogo são calculadas da mesma forma, contando casos favoráveis entre os possíveis.",
        recp("desc141", "agatha_prob"),
        fontes(141)),
    "142": mc(
        "Uma montadora diz oferecer **mais de 1 000 configurações** de carro. Há **7 modelos**, **2 motores** (1.0 e 1.6) e **3 opcionais** (multimídia, rodas de liga, bancos de couro), podendo escolher nenhum, um, dois ou os três.\n\nA pergunta: qual é o **número mínimo de cores** para a propaganda ser verdadeira?",
        "**1. Opcionais:** cada um pode estar ou não no carro: 2 × 2 × 2 = **8** combinações (incluindo \"nenhum\").\n\n**2. Configurações sem contar a cor:** 7 × 2 × 8 = **112**.\n\n**3. Cores:** 112 × n > 1 000 → n > 8,93 → **n = 9** (9 × 112 = 1 008). Resposta **B**.",
        {"A": "8 cores dão 8 × 112 = 896 configurações, **menos** que 1 000. É o erro de arredondar 8,93 para baixo.",
         "C": "11 sai de contar os opcionais como 7 combinações (esquecendo a opção \"nenhum\"): 7 × 2 × 7 = 98 e 1 000 ÷ 98 ≈ 10,2 → 11.",
         "D": "18 sai de contar os opcionais como 4 escolhas (nenhum ou um só): 7 × 2 × 4 = 56 e 1 000 ÷ 56 ≈ 17,9 → 18.",
         "E": "24 sai de contar só 3 escolhas de opcional (um de cada vez): 7 × 2 × 3 = 42 e 1 000 ÷ 42 ≈ 23,8 → 24."},
        "Opcional que pode estar ou não estar = 2 escolhas por item. Com 3 itens: 2³ = 8 (incluindo nenhum e todos).",
        [rec("pe142", "correta", "Prepara Enem / Sistema Poliedro"), rec("elite22", "analise", "Elite")],
        [cl(MAT, NUM, "princípios de contagem", "Princípio multiplicativo com opcionais (2³ combinações)"),
         cl(MAT, NUM, "desigualdades", "Menor inteiro n com 112·n > 1 000")],
        "**Objetivo:** aplicar o princípio multiplicativo e resolver uma desigualdade simples.\n\n**O que facilita:** as contas são pequenas.\n\n**O que dificulta:** contar as combinações de opcionais (8, incluindo \"nenhum\" e \"todos\"); cada contagem errada leva a uma alternativa (C, D e E conferidas). Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H5 (avaliar propostas de intervenção na realidade utilizando conhecimentos numéricos); dificílima.",
        "Liste no quadro todas as combinações dos 3 opcionais (de \"nenhum\" a \"todos\") para os alunos verem que são 8. Depois peça que criem uma propaganda verdadeira para outra montadora.",
        "Montadoras e lojas on-line usam configuradores com milhares de combinações; anúncios com números exagerados podem ser questionados pelo Código de Defesa do Consumidor.",
        recp("pe142", "elite22"),
        fontes(142)),
    "143": mc(
        "A Figura 1 mostra uma planificação do cubo em forma de \"escada\" (seis quadrados em três degraus). Num cubo, foram pintados **três quadradinhos cinza**, cada um ocupando um quarto de uma face, em três faces que se encontram **num mesmo vértice**, e os três quadradinhos encostam nesse vértice.\n\nA pergunta: qual planificação corresponde a esse cubo?",
        "Nas cinco alternativas, os dois primeiros quadrados de cima já têm os quadradinhos pintados encostados no mesmo ponto (a ponta de cima da aresta que eles dividem). Esse ponto é o vértice comum V. Falta achar **onde fica o terceiro**.\n\nMontando o cubo (chame os quadrados, na ordem da escada, de 1 a 6): o quadrado 2 é a frente, o 1 dobra para a esquerda, o 3 vira a base, o 4 sobe como face direita, o 5 vira o fundo e o 6 fecha **o topo**. O vértice V (frente, alto, esquerda) pertence às faces 1, 2 e **6**. No quadrado 6, o canto que encosta em V é o **canto inferior direito** da planificação.\n\nÉ o desenho da alternativa **D**.",
        {"A": "O quadradinho está no quadrado 6 (o topo, que contém V), mas no **canto errado**: ao montar, ele fica no vértice da frente do lado direito, não em V.",
         "B": "O quadradinho está no quadrado 4, que vira a **face direita**. Essa face não passa pelo vértice V (que fica no lado esquerdo do cubo).",
         "C": "O quadradinho está no quadrado 5, que vira o **fundo** do cubo; o fundo não toca o vértice V, que está na frente.",
         "E": "Também está no quadrado 5 (o fundo), em outro canto; continua longe do vértice V."},
        "Marque na planificação o ponto que é o vértice comum e vá \"dobrando\" mentalmente: as três faces que se encontram nele precisam ter o quadradinho **no canto que vai para esse ponto**.",
        [rec("pe143", "correta", "Prepara Enem / Sistema Poliedro"), rec("elite22", "analise", "Elite")],
        [cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Planificação do cubo e posição de marcas num vértice"),
         cl(MAT, GEO, "simetrias de figuras planas ou espaciais", "Visualização espacial: dobrar a planificação")],
        "**Objetivo:** relacionar uma planificação ao sólido montado, acompanhando a posição de um vértice.\n\n**O que facilita:** as alternativas diferem só no terceiro quadradinho.\n\n**O que dificulta:** visualizar a dobra da \"escada\" até o último quadrado, que fecha o topo. A questão foi resolvida aqui dobrando a planificação passo a passo (face por face) e conferindo, para cada alternativa, em que vértice do cubo cai o terceiro quadradinho.\n\n**Dados do INEP:** H7 (identificar características de figuras planas ou espaciais); difícil.",
        "Imprima a planificação em papel-cartão, numere os quadrados, pinte os quadradinhos de cada alternativa e monte os cubos. Os alunos verificam qual tem os três quadradinhos no mesmo vértice.",
        "Embalagens de papelão são projetadas a partir de planificações; o mesmo raciocínio é usado no design de caixas e de dados de jogos.",
        recp("pe143", "elite22"),
        fontes(143, ELITE)),
    "144": mc(
        "O número de uma agência bancária tem quatro dígitos N₁N₂N₃N₄ e um **dígito verificador N₅**. Regra: S = 5·N₁ + 4·N₂ + 3·N₃ + 2·N₄; R = resto de S ÷ 11; N₅ = 11 − R.\n\nA pergunta: qual é N₅ para a agência **0100**?",
        "N₁ = 0, N₂ = 1, N₃ = 0, N₄ = 0.\n\nS = 5·0 + 4·1 + 3·0 + 2·0 = **4**.\n\nResto de 4 ÷ 11 = **4** (4 é menor que 11).\n\nN₅ = 11 − 4 = **7**. Resposta **C**.",
        {"A": "0 não sai da regra para essa agência. Não identificamos um erro comum que leve a esse valor.",
         "B": "6 = 11 − 5: multiplica o dígito 1 por 5, como se ele estivesse na posição N₁.",
         "D": "8 = 11 − 3: aplica os pesos na ordem inversa (2, 3, 4, 5), e o 1 (em N₂) fica com peso 3.",
         "E": "9 = 11 − 2: dá ao dígito 1 o peso 2, como se ele estivesse na posição N₄."},
        "Coloque cada dígito embaixo do seu peso (5, 4, 3, 2) antes de multiplicar. Atenção ao zero à esquerda: ele ocupa a posição N₁.",
        [rec("pe144", "correta", "Prepara Enem / Sistema Poliedro"), rec("elite22", "analise", "Elite")],
        [cl(MAT, NUM, "divisibilidade", "Resto da divisão por 11 no dígito verificador"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Soma ponderada dos dígitos")],
        "**Objetivo:** seguir um algoritmo com soma ponderada e resto de divisão.\n\n**O que facilita:** com tantos zeros, a conta é curta.\n\n**O que dificulta:** o zero à esquerda: quem lê \"0100\" como \"100\" pode deslocar o 1 de posição (B, D, E conferidas).\n\n**Dados do INEP:** H1 (reconhecer, no contexto social, diferentes significados e representações dos números e operações); mediana.",
        "Mostre que CPF, código de barras e ISBN também têm dígitos verificadores. Peça aos alunos que calculem o dígito de agências inventadas e troquem com o colega para conferir; depois mostre que uma troca de dois dígitos costuma mudar o verificador.",
        "Dígitos verificadores evitam erros de digitação em transferências bancárias e Pix: um número de conta digitado errado quase sempre é recusado pelo sistema.",
        recp("pe144", "elite22"),
        fontes(144)),
    "145": mc(
        "Um jogo vende o **pacote básico** (R$ 50) com **2 000 gemas e 100 000 moedas**. Vai criar um **pacote especial** (R$ 100) que, para estimular as vendas, terá **6 000 gemas a mais** do que o cliente teria comprando **dois pacotes básicos** com o mesmo dinheiro. As moedas devem manter a proporção gemas : moedas do pacote básico.\n\nA pergunta: quantas moedas a empresa deverá **inserir** no pacote especial?",
        "**1. Gemas do pacote especial:** dois básicos dão 4 000; com 6 000 a mais: **10 000 gemas**.\n\n**2. Proporção do básico:** 100 000 ÷ 2 000 = **50 moedas por gema**. Para 10 000 gemas: **500 000 moedas**.\n\n**3. O que inserir:** o pacote especial se diferencia do **básico** por ter quantidades maiores. Em relação ao básico (100 000 moedas), é preciso inserir 500 000 − 100 000 = **400 000 moedas**. Resposta **E**.\n\n(Conferindo pelas gemas: o especial tem 10 000 − 2 000 = 8 000 gemas a mais que o básico, e 8 000 × 50 = 400 000 moedas a mais.)",
        {"A": "50 000 é metade das moedas de um pacote básico. Não identificamos um raciocínio comum que leve a esse valor.",
         "B": "100 000 é a quantidade de moedas de **um** pacote básico, sem acréscimo nenhum.",
         "C": "200 000 são as moedas de **dois** pacotes básicos, sem considerar as gemas extras.",
         "D": "300 000 = 6 000 × 50: são só as moedas correspondentes às 6 000 gemas extras, isto é, o acréscimo em relação a **dois** pacotes básicos. O gabarito oficial mede o acréscimo em relação ao pacote **básico** (um só), com o qual o enunciado compara o especial."},
        "Encontre primeiro o **total** do pacote especial (gemas e moedas). Depois veja **em relação a quê** a pergunta quer o acréscimo.",
        [rec("pe145", "correta", "Prepara Enem / Sistema Poliedro"), rec("elite22", "analise", "Elite"), rec("agatha_expr", "dica", "Projeto Agatha")],
        [cl(MAT, NUM, "razões e proporções", "Manter a proporção gemas : moedas (1 : 50)"),
         cl(MAT, NUM, "relações de dependência entre grandezas", "Acréscimo de itens em relação ao pacote básico")],
        "**Objetivo:** aplicar uma proporção e interpretar o que \"inserir\" significa no contexto.\n\n**O que facilita:** a razão 1 : 50 é simples.\n\n**O que dificulta:** o enunciado admite leituras diferentes do que é \"inserir\"; D (300 000, acréscimo em relação a dois básicos) é a armadilha mais forte. O gabarito oficial (E) corresponde ao acréscimo em relação a **um** pacote básico, com o qual o texto compara o pacote especial (\"se diferenciará do pacote básico\"). Vale discutir essa ambiguidade com a turma.\n\n**Dados do INEP:** H18 (avaliar propostas de intervenção na realidade envolvendo variação de grandezas); difícil.",
        "Monte uma tabela com três colunas: 1 básico, 2 básicos, especial; linhas: preço, gemas, moedas. Preencha com a turma e peça que respondam \"quanto a mais\" em relação a cada coluna. A discussão mostra por que a referência importa.",
        "Jogos para celular usam pacotes de moedas virtuais com bônus para estimular compras maiores; órgãos de defesa do consumidor discutem a transparência desses preços, sobretudo para crianças.",
        recp("pe145", "agatha_expr"),
        fontes(145)),
    "146": mc(
        "Um corredor treina em dois circuitos. Primeiro faz **3 voltas no maior e 2 no menor = 1 800 m**; depois **2 no maior e 1 no menor = 1 100 m**. No dia seguinte quer correr exatamente **5 000 m**, com número inteiro de voltas em cada circuito, e o **maior número possível de voltas**.\n\nA pergunta: quantas voltas ele dará ao todo?",
        "**1. Tamanho dos circuitos** (a = maior, b = menor):\n3a + 2b = 1 800 e 2a + b = 1 100.\nDa segunda, b = 1 100 − 2a. Na primeira: 3a + 2 200 − 4a = 1 800 → **a = 400 m**, **b = 300 m**.\n\n**2. Combinações para 5 000 m:** 400x + 300y = 5 000 → 4x + 3y = 50. Soluções inteiras: (x, y) = (2, 14), (5, 10), (8, 6), (11, 2).\n\n**3. Mais voltas:** use o máximo do circuito **menor**: 2 + 14 = **16 voltas**. Resposta **E**.",
        {"A": "10 voltas não aparece em nenhuma solução de 4x + 3y = 50 (as somas possíveis são 13, 14, 15 e 16).",
         "B": "13 = 11 + 2: é a solução com **mais voltas no maior** circuito, a que dá o **menor** total de voltas.",
         "C": "14 = 8 + 6: é uma solução válida, mas não a de maior número de voltas.",
         "D": "15 = 5 + 10: também é válida, mas ainda dá para trocar voltas grandes por pequenas e chegar a 16."},
        "Para ter **mais voltas**, use o máximo possível do circuito **menor**, mantendo a distância exata.",
        [rec("pe146", "correta", "Prepara Enem / Sistema Poliedro"), rec("elite22", "analise", "Elite")],
        [cl(MAT, "Conhecimentos algébricos/geométricos", "paralelismo e perpendicularidade, sistemas de equações", "Sistema linear para o tamanho dos circuitos"),
         cl(MAT, ALG, "equações e inequações", "Soluções inteiras de 4x + 3y = 50")],
        "**Objetivo:** resolver um sistema linear e depois uma equação com soluções inteiras, otimizando a soma.\n\n**O que facilita:** o sistema tem números redondos.\n\n**O que dificulta:** a segunda parte (soluções inteiras) não é rotina no ensino médio; B, C e D são soluções válidas que não maximizam o total.\n\n**Dados do INEP:** H21 (resolver situação-problema cuja modelagem envolva conhecimentos algébricos); difícil.",
        "Depois de achar a = 400 e b = 300, peça aos alunos que montem uma tabela de x = 0 a 12 e vejam para quais valores y fica inteiro. Discuta como seria \"o menor número de voltas\".",
        "Problemas de combinações inteiras aparecem em troco com moedas, montagem de pacotes e cortes de material sem desperdício.",
        recp("pe146", "elite22"),
        fontes(146)),
    "147": mc(
        "Um anúncio foi publicado em duas redes:\n- **A:** R$ 100; 3 000 visualizações; 10% clicaram; 3% de quem clicou comprou.\n- **B:** R$ 200; 1 000 visualizações; 30% clicaram; 2% de quem clicou comprou.\n\nNovas visualizações são proporcionais ao investimento, e as taxas se mantêm. Investiram-se **mais R$ 300 em cada rede**. Critério para o aumento Q de compradores da **segunda divulgação** em relação à **primeira**: até 60% não satisfatório; até 100% regular; **até 150% bom**; até 190% muito bom; até 200% excelente.\n\nA pergunta: como foi classificado o aumento?",
        "**1. Primeira divulgação:**\n- A: 3 000 × 10% = 300 cliques; 300 × 3% = **9 compradores**.\n- B: 1 000 × 30% = 300 cliques; 300 × 2% = **6 compradores**.\n- Total: **15**.\n\n**2. Segunda divulgação (R$ 300 em cada):**\n- A: 3 vezes o investimento anterior → 3 × 9 = **27**.\n- B: 1,5 vez o investimento anterior → 1,5 × 6 = **9**.\n- Total: **36**.\n\n**3. Aumento da segunda em relação à primeira:** (36 − 15) ÷ 15 = 21 ÷ 15 = **140%**.\n\n140% está entre 100% e 150%: **bom**. Resposta **C**.",
        {"A": "\"Não satisfatório\" (até 60%) sai de olhar só a rede B: 9 contra 6 compradores = 50% de aumento.",
         "B": "\"Regular\" (100%) sai de supor que os compradores crescem na mesma proporção do investimento **total** (R$ 600 contra R$ 300), ignorando que cada rede rende diferente por real investido.",
         "D": "\"Muito bom\" (150% a 190%) sai de calcular o aumento das **visualizações** em vez do de compradores: na segunda divulgação, A tem 3 × 3 000 = 9 000 e B tem 1,5 × 1 000 = 1 500, total 10 500 contra 4 000; (10 500 − 4 000) ÷ 4 000 = 162,5%. Isso ignora que as redes convertem visualizações em compras com taxas diferentes; o aumento de compradores é 140%.",
         "E": "\"Excelente\" atrai quem calcula 36 ÷ 15 = 240% (a razão, não o aumento) ou olha só a rede A (27 contra 9 = 200%)."},
        "Aumento percentual = (novo − antigo) ÷ antigo. Calcule **rede por rede**, porque cada uma rende diferente por real investido.",
        [rec("pe147", "correta", "Prepara Enem / Sistema Poliedro"), rec("elite22", "analise", "Elite")],
        [cl(MAT, NUM, "porcentagem e juros", "Porcentagens encadeadas: visualizações → cliques → compras"),
         cl(MAT, NUM, "razões e proporções", "Resultado proporcional ao investimento em cada rede")],
        "**Objetivo:** encadear porcentagens e proporções e calcular um aumento percentual.\n\n**O que facilita:** os números de cliques são iguais nas duas redes (300).\n\n**O que dificulta:** o texto é longo e a expressão \"aumento em relação à primeira divulgação\" exige comparar 36 com 15 e calcular (36 − 15)/15; quem divide 36 por 15 (240%) não acha faixa e tende a marcar \"excelente\". Foi uma das questões mais difíceis da prova pela escala do INEP.\n\n**Dados do INEP:** H17 (analisar informações envolvendo a variação de grandezas como recurso para a construção de argumentação); classificada como \"impossível\" na escala de dificuldade.",
        "Desenhe o \"funil\" de cada rede (visualizações → cliques → compras) no quadro e peça aos alunos que calculem o custo por comprador em cada uma (R$ 11,11 na A e R$ 33,33 na B). Depois discuta onde vale mais a pena investir.",
        "Métricas como taxa de cliques (CTR) e taxa de conversão são usadas diariamente por equipes de marketing digital para decidir onde investir em anúncios.",
        recp("pe147", "elite22"),
        fontes(147)),
    "148": mc(
        "A **lei de Stefan-Boltzmann** diz que a luminosidade de uma estrela é **L = c · R² · T⁴** (R = raio, T = temperatura). A estrela E tem **metade do raio** e **o dobro da temperatura** da estrela F.\n\nA pergunta: qual é a relação entre L(E) e L(F)?",
        "Troque R por R/2 e T por 2T:\n\nL(E) = c · (R/2)² · (2T)⁴ = c · (R²/4) · (16 T⁴) = **4** · c · R² · T⁴ = **4 · L(F)**.\n\nResposta **D**.\n\n(Conferindo com números: R = 2 e T = 1 para F dá 4 × 1 = 4; R = 1 e T = 2 para E dá 1 × 16 = 16; 16 ÷ 4 = 4.)",
        {"A": "L(F)/2 sai de elevar o raio ao quadrado mas usar a temperatura **sem** a quarta potência: (1/4) × 2 = 1/2.",
         "B": "L(F)/4 considera só o raio pela metade (1/4) e **esquece a temperatura** dobrada.",
         "C": "L(E) = L(F) sai de ignorar os expoentes (1/2 × 2 = 1) ou de elevar os dois ao quadrado ((1/4) × 4 = 1).",
         "E": "8 · L(F) sai de usar T⁴ corretamente mas o raio **sem** o quadrado: (1/2) × 16 = 8."},
        "Substitua e **eleve cada fator à sua potência**: (1/2)² = 1/4 e 2⁴ = 16. Depois multiplique.",
        [rec("elite22", "correta", "Elite"), rec("obj22", "analise", "Curso Objetivo")],
        [cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Efeito de variações em grandezas com potências (L = cR²T⁴)"),
         cl(MAT, NUM, "relações de dependência entre grandezas", "Grandeza proporcional ao quadrado de uma e à quarta potência de outra")],
        "**Objetivo:** analisar como uma grandeza muda quando outras variam, numa relação com potências.\n\n**O que facilita:** a fórmula é dada.\n\n**O que dificulta:** aplicar cada expoente ao fator certo; cada erro de expoente tem sua alternativa (A, B, C e E conferidas)." + SEM_FONTE + "\n\n**Dados do INEP:** H15 (identificar a relação de dependência entre grandezas); difícil.",
        "Peça aos alunos que inventem estrelas (dobro do raio, metade da temperatura etc.) e calculem a luminosidade relativa. Discuta por que a temperatura pesa muito mais (quarta potência) que o raio.",
        "A mesma lei explica por que estrelas azuis, muito quentes, são tão mais luminosas que as vermelhas; astrônomos a usam para estimar o tamanho de estrelas distantes.",
        recp("elite22", "obj22"),
        (OBJ, ELITE)),
    "149": mc(
        "Para dimensionar pediatras numa Unidade Básica de Saúde, usa-se a **mediana** do número de crianças por família. Frequências:\n\n| crianças | 0 | 1 | 2 | 3 | 4 | 5 |\n|---|---|---|---|---|---|---|\n| famílias | 100 | 400 | 200 | 150 | 100 | 50 |\n\nA pergunta: qual é a mediana?",
        "**1. Total de famílias:** 100 + 400 + 200 + 150 + 100 + 50 = **1 000** (número par).\n\n**2. Posições do meio:** a 500ª e a 501ª família (em ordem crescente de crianças).\n\n**3. Frequências acumuladas:** 0 crianças vão até a 100ª; 1 criança, da 101ª à **500ª**; 2 crianças, da **501ª** à 700ª.\n\n**4. Mediana:** (1 + 2) ÷ 2 = **1,5**. Resposta **B**.",
        {"A": "1,0 é a **moda** (valor mais frequente) e também o valor da 500ª família; mas, com total par, a mediana é a média da 500ª e da 501ª.",
         "C": "1,9 é a **média**: (0·100 + 1·400 + 2·200 + 3·150 + 4·100 + 5·50) ÷ 1 000 = 1 900 ÷ 1 000.",
         "D": "2,1 (≈ 2,11) é a média calculando só as famílias **com** crianças: 1 900 ÷ 900.",
         "E": "2,5 é a mediana dos **valores** 0, 1, 2, 3, 4, 5 da tabela, ignorando as frequências."},
        "Mediana com tabela de frequências: some as frequências, ache a(s) posição(ões) do meio e use a **frequência acumulada** para ver que valor está lá.",
        [rec("elite22", "correta", "Elite"), rec("obj22", "analise", "Curso Objetivo")],
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Mediana em tabela de frequências (total par)"),
         cl(MAT, EST, "representação e análise de dados", "Frequência acumulada")],
        "**Objetivo:** calcular a mediana a partir de uma distribuição de frequências.\n\n**O que facilita:** os números são redondos.\n\n**O que dificulta:** a mediana cai exatamente na fronteira entre 1 e 2 crianças, o que pune quem pega só a 500ª posição (A); C, D e E correspondem a outros cálculos (conferidos)." + SEM_FONTE + "\n\n**Dados do INEP:** H27 (calcular medidas de tendência central ou de dispersão de um conjunto de dados); difícil.",
        "Faça a turma responder \"quantos irmãos você tem?\", monte a tabela de frequências e calcule média, moda e mediana. Mostre a fronteira quando o total é par.",
        "O planejamento de equipes da atenção básica do SUS usa dados demográficos das famílias de cada território, coletados pelos agentes comunitários de saúde.",
        recp("elite22", "obj22"),
        (OBJ, ELITE)),
    "150": mc(
        "Um saque de vôlei começa a **1,5 m do chão**. A trajetória é a parábola **y = −x²/6 − 7x/3 + 12**, em que y é a altura medida a partir de um eixo que está a 1,5 m do piso. Tetos dos ginásios: I 17 m, II 18 m, III 19 m, IV 21 m, V 40 m. O saque é anulado se a bola bater no teto.\n\nA pergunta: em quais ginásios o saque foi anulado?",
        "**1. Altura máxima em relação ao eixo** (vértice da parábola):\nx do vértice = −b ÷ (2a) = −(−7/3) ÷ (2 · (−1/6)) = (7/3) ÷ (−1/3) = **−7**.\ny do vértice = −49/6 + 49/3 + 12 = 49/6 + 12 = **121/6 ≈ 20,17 m**.\n\n(Conferindo pela outra fórmula: Δ = b² − 4ac = 49/9 + 8 = 121/9; y = −Δ ÷ (4a) = −(121/9) ÷ (−2/3) = 121/6.)\n\n**2. Altura em relação ao piso:** 20,17 + 1,5 ≈ **21,67 m**.\n\n**3. Tetos mais baixos que 21,67 m:** I (17), II (18), III (19) e **IV (21)**. Só o V (40 m) é alto o bastante. Resposta **D**.",
        {"A": "Só o ginásio I exigiria uma altura máxima entre 17 e 18 m. Não identificamos um erro comum que leve a esse intervalo.",
         "B": "Só I e II exigiria altura máxima entre 18 e 19 m. Não identificamos um erro comum que leve a esse intervalo.",
         "C": "I, II e III é o que sai de **esquecer o 1,5 m** do eixo: a altura máxima seria 20,17 m, abaixo do teto de 21 m do ginásio IV.",
         "E": "Para anular também no ginásio V, a bola teria de passar de 40 m, quase o dobro da altura máxima real. Um erro que leva a isso é usar **2a** no denominador da fórmula do vértice (confundindo com −b/2a): −Δ ÷ (2a) = (121/9) ÷ (1/3) = 121/3 ≈ 40,3 m, acima dos 40 m do ginásio V."},
        "Altura máxima de parábola: **y do vértice** (= −Δ/4a). Depois some o deslocamento do eixo (1,5 m) antes de comparar com o teto.",
        [rec("elite22", "correta", "Elite"), rec("obj22", "analise", "Curso Objetivo")],
        [cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Altura máxima pelo vértice da parábola (trajetória de saque)"),
         cl(MAT, ALG, "gráficos e funções", "Translação vertical do referencial (eixo a 1,5 m do piso)")],
        "**Objetivo:** calcular o vértice de uma parábola com coeficientes fracionários e interpretar no contexto.\n\n**O que facilita:** a figura mostra o eixo x a 1,5 m do piso.\n\n**O que dificulta:** as frações nos coeficientes e o detalhe do 1,5 m, que separa C de D (conferido). Foi uma das questões mais difíceis da prova." + SEM_FONTE + "\n\n**Dados do INEP:** H22 (utilizar conhecimentos algébricos/geométricos como recurso para a construção de argumentação); dificílima.",
        "Peça aos alunos que calculem o vértice pelas duas fórmulas (−b/2a e −Δ/4a) e confiram. Depois plotem a parábola num aplicativo gráfico e marquem as linhas dos tetos dos ginásios.",
        "O saque \"Jornada nas Estrelas\", em que a bola sobe muito alto, ficou famoso no vôlei brasileiro nos anos 1980; em ginásios, a altura do teto limita esse tipo de saque.",
        recp("elite22", "obj22"),
        (OBJ, ELITE)),
}

salvar(PROVA, F)
