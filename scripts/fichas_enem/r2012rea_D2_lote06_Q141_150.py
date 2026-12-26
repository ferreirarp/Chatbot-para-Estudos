#!/usr/bin/env python3
"""ENEM 2012, 2ª aplicação, 2º dia (caderno 6): fichas das questões 141 a 150 (Matemática), menos a Q146 e a Q147.

Q146 e Q147 ficam sem ficha até a correção decidir o gabarito (ver docs/status/correcao.md e docs/status/fichas.md):
o gabarito oficial do INEP (caderno 6, cinza) dá C na Q146 e D na Q147, mas as contas dão D (insetos: MMC) e C
(reservatório: 30 - 140 x 0,03 = 25,8), como as páginas do Descomplica. As alternativas da página estão na mesma
ordem que as do banco.
"""
from base import cl, mc, salvar
from r2012rea_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 26/12/2026 (finais da lista docs/status/listas/descomplica_2012rea_D2.txt).
# Nas 8 questões abaixo, a frase "A resposta correta da questão N ... (caderno cinza) é a alternativa X" traz o número
# da questão e a letra do gabarito oficial (C D A C C . . A E A).
registrar("141", "segundo-dia/acidentes-banais-como-escorregoes-quedas-e-tropecos-se-tornaram-segunda-maior-causa-de-morte/")
registrar("142", "segundo-dia/o-brasil-e-um-dos-maiores-produtores-de-leite-mundo-em-2010-para-producao-de-307-bilhoes/")
registrar("143", "segundo-dia/o-ministerio-da-saude-acompanha-com-preocupacao-difusao-da-tuberculose-no-brasil/")
registrar("144", "segundo-dia/em-uma-aula-de-matematica-professora-propos-que-os-alunos-construissem-um-cubo/")
registrar("145", "segundo-dia/uma-churrascaria-cobra-no-almoco-r-1200-por-pessoa-apos-15-h-esse-valor-cai-para-r-900/")
registrar("148", "segundo-dia/uma-pesquisa-foi-realizada-com-intencao-de-conhecer-o-que-pessoas-sabem-sobre-o-diabetes/")
registrar("149", "segundo-dia/uma-coleta-de-dados-em-mais-de-5-mil-sites-da-internet-apresentou-os-conteudos-de-interesse-de-cada/")
registrar("150", "segundo-dia/o-sistema-de-numeracao-romana-hoje-em-desuso-ja-foi-o-principal-sistema-de-numeracao-da-europa/")

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
OPER = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
RAZ = "razões e proporções"
PORC = "porcentagem e juros"
DADOS = "representação e análise de dados"
MEDIAS = "medidas de tendência central (médias, moda e mediana)"
PROB = "noções de probabilidade"
FIG = "características das figuras geométricas planas e espaciais"
SEM_CONTA = "Não identificamos a conta que leva a esse valor com os dados do enunciado."

F = {
    "141": mc(
        "Segundo a revista Superinteressante (2011), acidentes banais como escorregões, quedas e tropeços se tornaram a segunda maior causa de morte na humanidade. A tabela mostra alguns tipos de acidente e o número de machucados, em milhares, nos EUA em 2009:\n\n| Tipo de acidente | Machucados em 2009 |\n|---|---|\n| Andando a cavalo | 80 |\n| Andando de bicicleta | 400 |\n| Acidentes na cama | 500 |\n| Acidentes na piscina | 160 |\n| Acidentes no banheiro | 400 |\n| Jogando futebol | 200 |\n\nA pergunta: qual foi a média de machucados em 2009, em milhares?\n\nA) 200\nB) 268\nC) 290\nD) 300\nE) 330",
        "A média é a soma dos valores dividida pela quantidade de tipos de acidente (6):\n\n80 + 400 + 500 + 160 + 400 + 200 = **1 740**\n\n1 740 ÷ 6 = **290**. Resposta **C**.",
        {"A": "É o número de machucados jogando futebol, a última linha da tabela, e não a média.",
         "B": "É a média dos valores diferentes, contando o 400 uma vez só: 1 340 ÷ 5 = 268. Os dois tipos com 400 mil machucados contam separadamente.",
         "D": "É a mediana (com os valores em ordem, a média dos dois do meio, 200 e 400), e não a média.",
         "E": SEM_CONTA},
        "Some os seis valores da tabela. Depois divida pelo número de tipos de acidente.",
        recs("141"),
        [cl(MAT, EST, MEDIAS, "Média aritmética"),
         cl(MAT, EST, DADOS, "Leitura de tabela")],
        prof("141",
             "calcular a média aritmética dos valores de uma tabela.",
             "os seis valores são números redondos, e a conta é direta.",
             "o valor 400 aparece duas vezes; quem o conta uma vez só chega a B. A mediana (D) também está entre as alternativas.",
             "A H27 pede calcular medidas de tendência central ou de dispersão de um conjunto de dados expressos em uma tabela de frequências de dados agrupados (não em classes) ou em gráficos; aqui o passo decisivo é somar todos os valores, inclusive os repetidos, e dividir por 6."),
        "Peça que os alunos anotem quantos minutos usaram o celular em cada dia da semana e calculem a média, a moda e a mediana desses tempos.",
        "A Organização Mundial da Saúde aponta as quedas como uma das principais causas de morte por ferimentos não intencionais no mundo.",
        recsp("141"),
        fontes("141")),
    "142": mc(
        "Segundo o IBGE, em 2010 o Brasil produziu 30,7 bilhões de litros de leite, com 22,9 milhões de vacas ordenhadas. Essa quantidade de vacas representa **10,9%** do rebanho brasileiro de bovinos.\n\nA pergunta: qual número mais se aproxima da quantidade de bovinos no Brasil em 2010, em milhões?\n\nA) 25,40\nB) 33,80\nC) 187,19\nD) 210,09\nE) 281,65",
        "As vacas ordenhadas (22,9 milhões) são 10,9% do rebanho total **R**:\n\n0,109 × R = 22,9\n\nR = 22,9 ÷ 0,109 ≈ **210,09** milhões. Resposta **D**.\n\nConferindo: 10% de 210 é 21, e 0,9% de 210 é cerca de 1,9; 21 + 1,9 = 22,9.",
        {"A": "Resulta de somar 10,9% às vacas ordenhadas (22,9 × 1,109 ≈ 25,40), em vez de achar o total do qual elas são 10,9%.",
         "B": "Resulta de somar 22,9 e 10,9, misturando milhões de vacas com porcentagem.",
         "C": "É o rebanho sem as vacas ordenhadas (210,09 − 22,9 ≈ 187,19); a pergunta é sobre o rebanho inteiro.",
         "E": "Resulta de usar os litros de leite (30,7 ÷ 0,109 ≈ 281,65) no lugar do número de vacas."},
        "22,9 milhões são 10,9% de quanto? Escreva a equação 0,109 × R = 22,9.",
        recs("142"),
        [cl(MAT, NUM, PORC, "Achar o total a partir de uma parte percentual"),
         cl(MAT, NUM, RAZ, "Parte e todo")],
        prof("142",
             "calcular o total a partir de uma parte e da porcentagem que ela representa.",
             "o texto dá a parte (22,9 milhões) e a porcentagem (10,9%) de forma clara.",
             "o texto tem dados que não entram na conta (os 30,7 bilhões de litros, que levam a E); e A e C saem de erros comuns com porcentagem.",
             "A H3 pede resolver situação-problema envolvendo conhecimentos numéricos; aqui o passo decisivo é dividir a parte pela porcentagem, e não multiplicar."),
        "Dê aos alunos situações do tipo \"30 alunos são 25% da escola\" e peça que calculem o total. Depois, que confiram a resposta calculando 25% do total encontrado.",
        "O IBGE faz todo ano a Pesquisa da Pecuária Municipal, que conta o rebanho de cada município do país.",
        recsp("142"),
        fontes("142")),
    "143": mc(
        "O Ministério da Saúde acompanha a difusão da tuberculose pelas taxas de incidência nos estados. O quadro mostra as taxas em 2000 e 2004:\n\n| Estado | 2000 | 2004 |\n|---|---|---|\n| Amapá | 9,0 | 37,1 |\n| Amazonas | 72,8 | 69,0 |\n| Goiás | 20,5 | 16,7 |\n| Minas Gerais | 0,3 | 27,2 |\n| Pernambuco | 43,3 | 51,0 |\n| Rio de Janeiro | 90,7 | 79,7 |\n| São Paulo | 45,8 | 38,2 |\n\nA pergunta: se a prioridade dos recursos for para o estado com **maior aumento absoluto** da taxa, qual será ele?\n\nA) Amapá\nB) Amazonas\nC) Minas Gerais\nD) Pernambuco\nE) Rio de Janeiro",
        "Aumento absoluto é a diferença entre a taxa de 2004 e a de 2000:\n\n- Amapá: 37,1 − 9,0 = **28,1**\n- Amazonas: 69,0 − 72,8 = −3,8 (diminuiu)\n- Goiás: 16,7 − 20,5 = −3,8 (diminuiu)\n- Minas Gerais: 27,2 − 0,3 = 26,9\n- Pernambuco: 51,0 − 43,3 = 7,7\n- Rio de Janeiro: 79,7 − 90,7 = −11,0 (diminuiu)\n- São Paulo: 38,2 − 45,8 = −7,6 (diminuiu)\n\nO maior aumento absoluto é o do **Amapá**. Resposta **A**.",
        {"B": "A taxa do Amazonas diminuiu de 72,8 para 69,0.",
         "C": "Minas Gerais teve o maior aumento relativo (a taxa ficou cerca de 90 vezes maior), mas o aumento absoluto foi de 26,9, menor que o do Amapá (28,1).",
         "D": "Pernambuco aumentou só 7,7.",
         "E": "O Rio de Janeiro tem a maior taxa, mas ela diminuiu 11,0 entre 2000 e 2004."},
        "Para cada estado, faça a conta taxa de 2004 menos taxa de 2000. Qual diferença é a maior?",
        recs("143"),
        [cl(MAT, EST, DADOS, "Comparação de dados em tabela"),
         cl(MAT, NUM, OPER, "Subtração de números decimais")],
        prof("143",
             "calcular a variação absoluta das taxas e escolher a maior.",
             "as contas são subtrações simples, e vários estados diminuem, o que logo os elimina.",
             "Minas Gerais (C) chama atenção pelo salto de 0,3 para 27,2; o aluno precisa distinguir aumento absoluto de aumento relativo. E atrai quem procura a maior taxa.",
             "A H26 pede analisar informações expressas em gráficos ou tabelas como recurso para a construção de argumentos; aqui o passo decisivo é aplicar o critério pedido (aumento absoluto) para justificar a escolha do estado."),
        "Peça que os alunos calculem também o aumento relativo (taxa de 2004 dividida pela de 2000) e discutam qual critério seria mais justo para distribuir os recursos.",
        "O tratamento da tuberculose é gratuito no SUS e dura, em geral, pelo menos seis meses.",
        recsp("143"),
        fontes("143")),
    "144": mc(
        "Uma professora pediu aos alunos que montassem um cubo a partir de uma planificação. A figura mostra seis quadrados com letras, em forma de escada: no alto, **E**; abaixo dele, **N**, com um segundo **E** à direita; abaixo desse segundo E, **M**, com **B** à direita; abaixo do B, **R**. Depois de montado, o cubo foi apoiado na mesa pela face M.\n\nA pergunta: quais pares de letras representam as faces paralelas (opostas) do cubo?\n\nA) E-N, E-M e B-R\nB) B-N, E-E e M-R\nC) E-M, B-N e E-R\nD) B-E, E-R e M-N\nE) E-N, B-M e E-R",
        "Faces vizinhas na planificação nunca são opostas no cubo: elas ficam lado a lado. Os quadrados que se tocam na figura são: E de cima e N; N e segundo E; segundo E e M; M e B; B e R. Isso já elimina A (E-N, B-R) e E (E-N, B-M).\n\nDobrando a figura (vale fazer com papel):\n\n- o **E de cima** fica oposto ao **M**;\n- o **N** fica oposto ao **B**;\n- o **segundo E** fica oposto ao **R**.\n\nOs pares são **E-M, B-N e E-R**. Resposta **C**.",
        {"A": "E-N e B-R são quadrados vizinhos na planificação; no cubo, são faces lado a lado.",
         "B": "Os dois E não são opostos: o E de cima fica oposto ao M, e o segundo E, ao R. Por isso M e R também não formam par.",
         "D": "B e E não são opostas, nem M e N: o N fica oposto ao B, e o M, ao E de cima.",
         "E": "E-N e B-M são quadrados vizinhos na planificação; no cubo, são faces lado a lado."},
        "Faces que se tocam na planificação ficam lado a lado no cubo. Recorte um papel e dobre para conferir.",
        recs("144"),
        [cl(MAT, GEO, FIG, "Planificação do cubo e faces opostas")],
        prof("144",
             "identificar as faces opostas de um cubo a partir da sua planificação.",
             "a regra \"quadrados vizinhos não são opostos\" já elimina A e E.",
             "a planificação em escada exige imaginar a dobra; as duas faces com a mesma letra E também confundem.",
             "A H7 pede identificar características de figuras planas ou espaciais; aqui o passo decisivo é relacionar a posição dos quadrados na planificação com a posição das faces no cubo montado."),
        "Entregue a planificação impressa, peça que os alunos pintem com a mesma cor os pares que acham opostos e depois montem o cubo para conferir.",
        "Nos dados de jogar comuns, os números das faces opostas somam sempre 7.",
        recsp("144"),
        fontes("144")),
    "145": mc(
        "Uma churrascaria cobra R$ 12,00 por pessoa no almoço; depois das 15 h, cobra R$ 9,00. O custo de cada almoço é de R$ 7,00 por pessoa. Em média, almoçam lá 1 000 clientes por dia, e **3/4** deles chegam até as 15 h.\n\nA pergunta: qual é o lucro médio por dia da churrascaria?\n\nA) R$ 9 000,00\nB) R$ 7 000,00\nC) R$ 4 250,00\nD) R$ 3 750,00\nE) R$ 2 250,00",
        "Clientes até as 15 h: 3/4 de 1 000 = **750**; depois das 15 h: **250**.\n\n- Receita: 750 × 12 + 250 × 9 = 9 000 + 2 250 = **R$ 11 250**\n- Custo: 1 000 × 7 = **R$ 7 000**\n- Lucro: 11 250 − 7 000 = **R$ 4 250**\n\nOu, por cliente: 750 × (12 − 7) + 250 × (9 − 7) = 3 750 + 500 = **4 250**. Resposta **C**.",
        {"A": "É só a receita dos clientes que chegam até as 15 h (750 × 12).",
         "B": "É o custo total do dia (1 000 × 7), e não o lucro.",
         "D": "É só o lucro com os clientes que chegam até as 15 h (750 × 5); faltam os R$ 500 dos outros 250.",
         "E": "É só a receita dos clientes que chegam depois das 15 h (250 × 9)."},
        "Quantos clientes chegam antes e quantos depois das 15 h? Lucro é o que entra menos o que se gasta.",
        recs("145"),
        [cl(MAT, NUM, OPER, "Receita, custo e lucro"),
         cl(MAT, NUM, RAZ, "Fração de um total")],
        prof("145",
             "calcular o lucro somando as receitas dos dois horários e subtraindo o custo.",
             "os números são redondos e a fração 3/4 de 1 000 é simples.",
             "cada distrator é um resultado parcial (A, B, D, E); o aluno precisa juntar as partes certas.",
             "A H28 pede resolver situação-problema que envolva conhecimentos de estatística e probabilidade; aqui o passo decisivo é usar o lucro médio por dia, com a divisão média dos clientes entre os dois horários, para montar a conta."),
        "Peça que os alunos simulem uma cantina da escola: preço de venda, custo e número de clientes, e calculem o lucro de um dia.",
        "Muitos restaurantes, bares e cinemas dão desconto nos horários de menor movimento para atrair mais clientes.",
        recsp("145"),
        fontes("145")),
    "148": mc(
        "Uma pesquisa sobre diabetes entrevistou pessoas na entrada de estações do metrô de São Paulo. Dois gráficos de setores mostram as respostas:\n\n- \"Você conhece alguém com diabetes?\": **Sim 37%**, Não 63%.\n- \"Caso conheça, indique onde\": Na família 48%, No trabalho 21%, Na família e no trabalho 16%, **Na escola 15%**.\n\nA pergunta: qual percentual mais se aproxima do número de entrevistados que conhecem pessoas diabéticas na escola?\n\nA) 6%\nB) 15%\nC) 37%\nD) 41%\nE) 52%",
        "O segundo gráfico só considera quem conhece alguém com diabetes, ou seja, os 37% do primeiro. Os 15% são 15% **desses 37%**:\n\n0,15 × 0,37 = 0,0555 ≈ **6%** do total de entrevistados. Resposta **A**.",
        {"B": "É a porcentagem do segundo gráfico, que se refere só a quem conhece alguém com diabetes, e não a todos os entrevistados.",
         "C": "É a porcentagem dos que conhecem alguém com diabetes, em qualquer lugar.",
         "D": SEM_CONTA,
         "E": "Resulta de somar 37% e 15%; a porcentagem de uma porcentagem se calcula multiplicando."},
        "Os 15% do segundo gráfico são de todos os entrevistados ou só dos que responderam \"sim\" no primeiro?",
        recs("148"),
        [cl(MAT, EST, DADOS, "Leitura de gráficos de setores"),
         cl(MAT, NUM, PORC, "Porcentagem de porcentagem")],
        prof("148",
             "calcular a porcentagem de uma porcentagem, relacionando os dois gráficos.",
             "os dois gráficos trazem os valores escritos.",
             "B atrai quem lê o 15% direto, sem perceber que o segundo gráfico se refere só a uma parte dos entrevistados.",
             "A H25 pede resolver problema com dados apresentados em tabelas ou gráficos; aqui o passo decisivo é ver que o segundo gráfico parte dos 37% do primeiro."),
        "Faça com a turma duas perguntas em sequência (\"Você tem animal de estimação?\" e, para quem disse sim, \"Qual?\") e calcule que porcentagem da turma tem cada tipo de animal.",
        "O SUS distribui de graça remédios para diabetes, inclusive pelo programa Farmácia Popular.",
        recsp("148"),
        fontes("148")),
    "149": mc(
        "Uma coleta de dados em mais de 5 mil sites mostrou os conteúdos de interesse da faixa etária de 0 a 17 anos:\n\n| Preferência | Porcentagem |\n|---|---|\n| Música | 22,5 |\n| Blogs | 15,0 |\n| Serviços web | 10,2 |\n| Games | 10,0 |\n| Horóscopo | 9,0 |\n| Games on-line | 7,4 |\n| Educação | 6,5 |\n| Teen | 4,0 |\n| Compras | 3,4 |\n| Outras | 12,0 |\n\nConsidere que os dados refletem os interesses dos brasileiros dessa faixa etária.\n\nA pergunta: escolhendo ao acaso uma pessoa dessa faixa etária, qual é a probabilidade de ela **não** ter preferência por horóscopo?\n\nA) 0,09\nB) 0,10\nC) 0,11\nD) 0,79\nE) 0,91",
        "A probabilidade de ter preferência por horóscopo é 9%, ou 0,09. A de **não** ter é o complemento:\n\n1 − 0,09 = **0,91**. Resposta **E**.\n\nConferindo: a soma das outras preferências é 100 − 9 = 91%.",
        {"A": "É a probabilidade de ter preferência por horóscopo; a pergunta pede a de não ter.",
         "B": "É a porcentagem de Games (10%), que não tem relação com a pergunta.",
         "C": SEM_CONTA,
         "D": "Resulta de tirar, além do horóscopo, a linha \"Outras\" (1 − 0,09 − 0,12 = 0,79); as outras preferências também contam como \"não horóscopo\"."},
        "Qual é a porcentagem de quem prefere horóscopo? E de quem não prefere?",
        recs("149"),
        [cl(MAT, EST, PROB, "Probabilidade do evento complementar"),
         cl(MAT, EST, DADOS, "Leitura de tabela de porcentagens")],
        prof("149",
             "calcular a probabilidade do evento complementar a partir de uma tabela de porcentagens.",
             "a tabela dá o valor do horóscopo e as porcentagens somam 100%.",
             "a palavra \"não\" na pergunta decide; quem lê rápido marca A.",
             "A H28 pede resolver situação-problema que envolva conhecimentos de estatística e probabilidade; aqui o passo decisivo é usar o complemento: a probabilidade de não acontecer é 1 menos a de acontecer."),
        "Peça que os alunos façam uma enquete sobre o aplicativo favorito da turma e calculem, para cada opção, a probabilidade de sortear alguém que não a prefere.",
        "No Brasil, a classificação indicativa informa a idade recomendada para filmes, programas de TV e jogos eletrônicos.",
        recsp("149"),
        fontes("149")),
    "150": mc(
        "O enunciado explica que os romanos, para escrever números grandes, colocavam um traço sobre o número para indicar que ele devia ser multiplicado por 1 000. Por exemplo, X com traço representa 10 × 1 000 = 10 000.\n\nA pergunta: quanto valem os números MCCV e XLIII, ambos escritos com traço por cima, respectivamente?\n\nA) 1 205 000 e 43 000\nB) 1 205 000 e 63 000\nC) 1 205 000 e 493 000\nD) 1 250 000 e 43 000\nE) 1 250 000 e 63 000",
        "Primeiro leia os números sem o traço:\n\n- **MCCV** = M (1 000) + CC (200) + V (5) = **1 205**\n- **XLIII** = XL (50 − 10 = 40) + III (3) = **43**\n\nO traço multiplica por 1 000: 1 205 × 1 000 = **1 205 000** e 43 × 1 000 = **43 000**. Resposta **A**.",
        {"B": "Lê XL como 60 (somando 50 + 10); com o X antes do L, subtrai-se: XL = 40.",
         "C": SEM_CONTA,
         "D": "Lê V como 50 (CCV = 250); quem vale 50 é o L. V vale 5.",
         "E": "Erra as duas leituras: V como 50 e XL como 60."},
        "Quanto vale MCCV sem o traço? E XLIII? Lembre: um símbolo menor antes de um maior é subtraído (XL = 40).",
        recs("150"),
        [cl(MAT, NUM, OPER, "Sistema de numeração romano e multiplicação por 1 000")],
        prof("150",
             "ler números romanos e aplicar a regra do traço (multiplicar por 1 000).",
             "o enunciado explica a regra do traço com um exemplo.",
             "o aluno precisa lembrar que um símbolo menor antes de um maior é subtraído (XL = 40) e não confundir V (5) com L (50).",
             "A H1 pede reconhecer, no contexto social, diferentes significados e representações dos números e operações - naturais, inteiros, racionais ou reais; aqui o passo decisivo é traduzir a representação romana, com a regra do traço, para o sistema decimal."),
        "Peça que os alunos escrevam em números romanos, com e sem traço, o ano de nascimento deles e a população aproximada da sua cidade.",
        "Os números romanos ainda aparecem em mostradores de relógio, na numeração de séculos e capítulos e nos nomes de reis e papas.",
        recsp("150"),
        fontes("150")),
}

if __name__ == "__main__":
    salvar(PROVA, F)
