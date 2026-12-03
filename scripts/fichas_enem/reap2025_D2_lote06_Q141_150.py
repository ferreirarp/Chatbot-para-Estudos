#!/usr/bin/env python3
"""ENEM 2025, reaplicação, 2º dia (caderno 7): fichas das questões 141 a 150."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_reaplicacao_D2_CD7"
MAT = "Matemática"
SEM_RES = ("**Resoluções publicadas:** não foram encontradas resoluções publicadas desta questão da reaplicação "
           "nas buscas desta sessão; a resolução acima foi feita e conferida aqui.")

novo("porcentagem", "Porcentagem", "https://pt.wikipedia.org/wiki/%25", "wikipedia")
novo("formula_percentual", "Fórmula percentual (aumentos e fator multiplicativo)", "https://pt.wikipedia.org/wiki/F%C3%B3rmula_percentual", "wikipedia")
novo("escala_medidas", "Escala (medidas)", "https://pt.wikipedia.org/wiki/Escala_(medidas)", "wikipedia")
novo("maquete", "Maquete (modelos em escala)", "https://pt.wikipedia.org/wiki/Maquete", "wikipedia")
novo("regra3_composta", "Regra de três composta", "https://pt.wikipedia.org/wiki/Regra_de_tr%C3%AAs_composta", "wikipedia")
novo("equiprob", "Equiprobabilidade", "https://pt.wikipedia.org/wiki/Equiprobabilidade", "wikipedia")
novo("espaco_amostral", "Espaço amostral", "https://pt.wikipedia.org/wiki/Espa%C3%A7o_amostral", "wikipedia")
novo("licitacao", "Licitações públicas", "https://pt.wikipedia.org/wiki/Licita%C3%A7%C3%A3o", "wikipedia")
novo("pregao", "Pregão eletrônico", "https://pt.wikipedia.org/wiki/Preg%C3%A3o_eletr%C3%B4nico", "wikipedia")
novo("func_quadratica", "Função quadrática (vértice da parábola)", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_quadr%C3%A1tica", "wikipedia")
novo("pg", "Progressão geométrica", "https://pt.wikipedia.org/wiki/Progress%C3%A3o_geom%C3%A9trica", "wikipedia")
novo("pa", "Progressão aritmética", "https://pt.wikipedia.org/wiki/Progress%C3%A3o_aritm%C3%A9tica", "wikipedia")
novo("perimetro", "Perímetro", "https://pt.wikipedia.org/wiki/Per%C3%ADmetro", "wikipedia")
novo("retangulo", "Retângulo", "https://pt.wikipedia.org/wiki/Ret%C3%A2ngulo", "wikipedia")

F = {
    "141": mc(
        "Uma loja compra TVs a **R$ 1 200,00** cada e ia pedir **40 unidades**. O frete custa **R$ 12 000,00** para até **120 TVs**. A loja quer aumentar o pedido para que o **frete por TV caia 60%**.\n\nA pergunta: quanto a loja vai gastar **a mais com televisores**, em relação ao plano inicial?",
        "**1. Frete por TV no plano inicial:** 12 000 / 40 = **R$ 300,00**.\n\n**2. Com redução de 60%:** 300 × 0,4 = **R$ 120,00** por TV.\n\n**3. Quantas TVs dão esse frete:** 12 000 / n = 120 → n = **100 TVs** (cabe no limite de 120).\n\n**4. TVs a mais:** 100 − 40 = **60**. Gasto a mais: 60 × 1 200 = **R$ 72 000,00**.\n\nResposta **D**.",
        {"A": "19 200 não corresponde ao número de TVs que faz o frete cair 60%.",
         "B": "28 800 = 24 × 1 200: aplica os 60% ao número de TVs (60% de 40 = 24), e não ao custo do frete por TV.",
         "C": "32 400 não sai das contas corretas; o frete total (R$ 12 000) não muda, e a diferença vem só das TVs a mais.",
         "E": "96 000 = 80 × 1 200: completaria as 120 TVs do caminhão, mais do que o necessário."},
        "\"Reduzir 60%\" = ficar com **40%** do valor (multiplicar por 0,4). Depois, como o frete total é fixo, frete por unidade e quantidade são **inversamente proporcionais**.",
        [rec("porcentagem", "correta"), rec("formula_percentual", "dica")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Redução percentual do custo unitário de frete"),
         cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Custo fixo dividido: quantidade e custo unitário inversamente proporcionais")],
        "**Objetivo:** aplicar redução percentual a um custo unitário e traduzir isso em quantidade.\n\n**O que facilita:** os números são redondos.\n\n**O que dificulta:** aplicar os 60% na grandeza errada (quantidade, em vez do custo por TV) leva a B. A pergunta pede o gasto a mais **com televisores**, não com frete.\n\n**Dados do INEP:** habilidade H3; difícil.\n\n" + SEM_RES,
        "Monte uma tabela com a turma: número de TVs (40, 60, 80, 100, 120) × frete por TV. Os alunos veem que o frete por unidade cai à medida que o pedido cresce, e discutem o \"ganho de escala\" do comércio.",
        "O custo do frete pesa muito no preço final de produtos no Brasil, onde a maior parte da carga viaja por rodovias. Por isso lojas compram em lotes maiores para diluir o transporte.",
        recp("porcentagem", "formula_percentual")),
    "142": mc(
        "Para economizar água, uma companhia compara o consumo de um mês com o do **mesmo mês do ano anterior**:\n- acréscimo de **até 20%** → conta **+50%**;\n- acréscimo **acima de 20%** → conta **+100%**.\n\nUma família consumiu **25% a mais**. Sem a medida, a conta seria de **R$ 120,00**.\n\nA pergunta: quanto ela vai pagar?",
        "**1. Faixa:** 25% é **mais que 20%** → aumento de **100%** na conta.\n\n**2. Valor:** aumentar 100% é **dobrar**: 120 × 2 = **R$ 240,00**.\n\nResposta **E**.",
        {"A": "R$ 60,00 é a **metade** da conta: aplicou 50% como desconto.",
         "B": "R$ 80,00 não corresponde a nenhum aumento previsto pela regra.",
         "C": "R$ 150,00 aplica os 25% de consumo como aumento da conta; a regra usa outra porcentagem.",
         "D": "R$ 180,00 aplica +50%, que vale só para acréscimos de **até** 20%."},
        "Primeiro descubra **em que faixa** o caso se encaixa; só depois aplique a porcentagem. Aumentar 100% = **multiplicar por 2**.",
        [rec("formula_percentual", "correta"), rec("porcentagem", "dica")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Aumento percentual por faixas de consumo"),
         cl(MAT, "Conhecimentos numéricos", "desigualdades", "Enquadramento em faixa: acréscimo acima de 20%")],
        "**Objetivo:** aplicar uma regra de aumento por faixas.\n\n**O que facilita:** a conta final é só dobrar.\n\n**O que dificulta:** misturar a porcentagem de consumo (25%) com a de aumento da conta (100%), ou usar a faixa errada (D).\n\n**Dados do INEP:** H16; dificuldade mediana.\n\n" + SEM_RES,
        "Leve uma conta de água real e peça que os alunos localizem o consumo em m³, a tarifa por faixa e o histórico dos últimos meses. Discuta como as tarifas por faixa incentivam a economia.",
        "Tarifas de contingência parecidas foram adotadas em cidades brasileiras durante crises hídricas, como a de São Paulo em 2014 e 2015, em que consumidores que gastavam mais pagavam multa.",
        recp("formula_percentual", "porcentagem")),
    "143": mc(
        "Uma empresa fará uma miniatura do **Megalossauro**, que tinha cerca de **900 cm** de comprimento. A imagem mostra o brinquedo com **36 cm**.\n\nA pergunta: qual é a escala da miniatura?",
        "Escala = **tamanho no modelo : tamanho real**, na mesma unidade:\n\n36 : 900. Dividindo os dois por 36: **1 : 25**.\n\nOu seja, cada 1 cm do brinquedo representa 25 cm do dinossauro real. Resposta **A**.",
        {"B": "1 : 36 usa o tamanho do brinquedo como se fosse o fator de redução.",
         "C": "1 : 864 vem de **subtrair** (900 − 36). Escala é divisão, não subtração.",
         "D": "1 : 900 usa o tamanho real como fator, esquecendo que o brinquedo tem 36 cm, não 1 cm.",
         "E": "1 : 936 vem de **somar** (900 + 36)."},
        "Escala é uma **razão**: divida o real pelo modelo (900 / 36 = 25) e escreva **1 : 25**. Confira se as duas medidas estão na **mesma unidade**.",
        [rec("escala_medidas", "correta"), rec("maquete", "dica")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Escala de miniatura: 36 cm para 900 cm"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Simplificação de razão")],
        "**Objetivo:** determinar a escala de redução de um modelo.\n\n**O que facilita:** as duas medidas já estão em centímetros.\n\n**O que dificulta:** quase nada; as alternativas C e E pegam quem soma ou subtrai em vez de dividir.\n\n**Observação:** na base de dados, a referência bibliográfica aparece colada ao fim da alternativa E; não faz parte da alternativa.\n\n**Dados do INEP:** H11; fácil.\n\n" + SEM_RES,
        "Peça que cada aluno meça um brinquedo ou miniatura (carrinho, boneco) e pesquise o tamanho real do objeto para calcular a escala. Compare com as escalas de mapas usadas em Geografia.",
        "Miniaturas colecionáveis costumam trazer a escala na caixa (1:18, 1:43, 1:64). Museus também usam réplicas em escala para expor dinossauros cujos esqueletos são grandes demais ou frágeis.",
        recp("escala_medidas", "maquete")),
    "144": mc(
        "Uma empresa tem **14 dias** para instalar placas solares. Começou com **4 funcionários**, **8 horas por dia**. Ao fim do **10º dia**, só **2/5** do serviço estava pronto. O gerente vai contratar mais funcionários (de mesmo rendimento), e **todos** passarão a trabalhar **10 horas por dia**.\n\nA pergunta: qual é o número mínimo de funcionários a mais?",
        "Conte o trabalho em **horas-funcionário**:\n\n**1. Feito até agora:** 4 × 8 × 10 = **320 h** → corresponde a 2/5 do serviço.\n\n**2. Serviço todo:** 320 / (2/5) = **800 h**. Faltam 800 − 320 = **480 h** (os 3/5 restantes).\n\n**3. Tempo disponível:** 14 − 10 = **4 dias**, de **10 h**: cada funcionário rende 40 h.\n\n**4. Funcionários necessários:** 480 / 40 = **12**. Já existem 4 → contratar **8**. Resposta **D**.",
        {"A": "1 funcionário a mais (5 no total, 200 h em 4 dias) está muito longe das 480 h que faltam.",
         "B": "2 a mais daria 6 funcionários × 40 h = 240 h, metade do necessário.",
         "C": "5 a mais daria 9 × 40 = 360 h, ainda insuficiente.",
         "E": "9 a mais daria 13 funcionários, um a mais que o necessário: com 8 a mais (12 no total) já se fecham as 480 h."},
        "Em problemas de \"trabalho\", converta tudo numa unidade só: **pessoas × horas × dias**. Depois é só dividir o que falta pelo que cada pessoa consegue fazer.",
        [rec("regra3_composta", "correta")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Regra de três composta: funcionários, horas e dias"),
         cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Grandezas diretamente e inversamente proporcionais no trabalho")],
        "**Objetivo:** resolver um problema de regra de três composta com mudança de jornada.\n\n**O que facilita:** os números são redondos.\n\n**O que dificulta:** são três grandezas, a jornada muda no meio e a pergunta é \"a mais\" (não o total). Pelos dados do INEP, uma das mais difíceis da prova.\n\n**Dados do INEP:** H18; difícil.\n\n" + SEM_RES,
        "Resolva o problema de duas formas (horas-funcionário e regra de três composta montada em tabela) e peça que os alunos digam qual acharam mais segura. A primeira costuma evitar erros de \"inverter ou não inverter\".",
        "A instalação de painéis solares em casas e condomínios cresceu muito no Brasil com a geração distribuída, e o setor passou a ser um dos que mais geram empregos técnicos na área de energia.",
        recp("regra3_composta")),
    "145": mc(
        "Uma urna tem **20 fichas brancas, 30 azuis e 50 vermelhas** (100 no total). O gerente quer acrescentar fichas **brancas** para que a chance de tirar branca seja **maior que 50%**.\n\nA pergunta: qual é o número **mínimo** de fichas brancas a acrescentar?",
        "Chame de x as fichas acrescentadas. Brancas: 20 + x; total: 100 + x.\n\nQueremos (20 + x) / (100 + x) **> 1/2**:\n2(20 + x) > 100 + x → 40 + 2x > 100 + x → **x > 60**.\n\nCom x = 60, a probabilidade seria exatamente 80/160 = 50%, que **não** é \"superior\". O menor inteiro maior que 60 é **61**. Resposta **B**.",
        {"A": "81 funciona, mas não é o **mínimo**.",
         "C": "Com 41 brancas a mais: 61/141 ≈ 43%, ainda abaixo de 50%.",
         "D": "Com 31: 51/131 ≈ 39%.",
         "E": "Com 21: 41/121 ≈ 34%. Quem acha que basta ter mais brancas que as 30 azuis esquece que o **total** também cresce."},
        "Ao acrescentar fichas, **o total também aumenta**. Monte a inequação e cuidado com \"superior\" (>) × \"pelo menos\" (≥).",
        [rec("equiprob", "correta"), rec("espaco_amostral", "dica")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade com alteração da composição da urna"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Inequação (20 + x)/(100 + x) > 1/2")],
        "**Objetivo:** montar e resolver uma inequação a partir de uma condição de probabilidade.\n\n**O que facilita:** a inequação é de 1º grau.\n\n**O que dificulta:** esquecer que o total cresce junto e a diferença entre \"> 50%\" e \"≥ 50%\" (61 × 60).\n\n**Dados do INEP:** H30; dificuldade mediana.\n\n" + SEM_RES,
        "Faça a turma testar valores numa tabela (x = 20, 40, 60, 61) com calculadora antes de montar a inequação. Depois, compare com a resolução algébrica.",
        "Promoções com sorteio de brindes são reguladas no Brasil e precisam de autorização quando envolvem sorte. Entender probabilidade ajuda o consumidor a avaliar as chances reais de ganhar.",
        recp("equiprob", "espaco_amostral")),
    "146": mc(
        "Cinco empresas disputam uma licitação. Vence quem tiver a **menor soma** dos lances em três itens (maquinário, recursos humanos e manta asfáltica). Lances em **múltiplos de R$ 500,00**. **Empate:** vence quem deu o **menor lance em maquinário**. Somas já conhecidas:\n- Empresa 1: 10 000 + 5 500 + 12 000 = **27 500**\n- Empresa 3: 11 500 + 6 000 + 11 000 = 28 500\n- Empresa 4: 12 000 + 5 000 + 11 500 = 28 500\n- Empresa 5: 11 000 + 5 000 + 12 500 = 28 500\n- Empresa 2: 11 000 + 7 000 + **x** = 18 000 + x\n\nA pergunta: qual o **maior** lance x que faz a Empresa 2 ser a **única vencedora**?",
        "A menor soma das concorrentes é a da Empresa 1: **27 500**.\n- Se a Empresa 2 **empatar** (x = 9 500 → soma 27 500), o desempate é pelo maquinário: Empresa 1 deu 10 000 e Empresa 2 deu 11 000 → **Empresa 1 vence**.\n- Então a Empresa 2 precisa ficar **abaixo** de 27 500: 18 000 + x < 27 500 → x < 9 500.\n\nO maior múltiplo de 500 menor que 9 500 é **R$ 9 000,00**. Resposta **C**.",
        {"A": "Com R$ 4 500,00 a empresa vence, mas não é o **maior** lance possível.",
         "B": "R$ 6 500,00 também vence, mas ainda dá para oferecer mais.",
         "D": "R$ 9 500,00 provoca **empate** com a Empresa 1, que vence no desempate por ter o menor lance em maquinário.",
         "E": "R$ 10 500,00 deixa a soma em 28 500, maior que a da Empresa 1."},
        "Em questões com regra de desempate, teste o **caso de empate** separadamente. As colunas \"Nota\" do quadro não entram na regra: são distratores.",
        [rec("licitacao", "correta"), rec("pregao", "dica")],
        [cl(MAT, "Conhecimentos numéricos", "desigualdades", "Inequação com critério de desempate em licitação"),
         cl(MAT, "Conhecimentos numéricos", "divisibilidade", "Maior múltiplo de 500 abaixo de um limite")],
        "**Objetivo:** usar somas, inequação e regra de desempate para decidir um valor máximo.\n\n**O que facilita:** as somas são diretas.\n\n**O que dificulta:** o quadro traz colunas de \"nota\" que não são usadas, e a armadilha do empate (D).\n\n**Dados do INEP:** H5; dificuldade mediana.\n\n" + SEM_RES,
        "Simule um pregão em sala: grupos fazem lances secretos por rodadas, com regra de desempate. Depois, analise com a turma qual seria a melhor estratégia para o último a dar lance, que conhece todos os outros.",
        "Licitações públicas no Brasil seguem a Lei 14.133/2021, e o pregão é a modalidade usada para bens e serviços comuns, com critério de menor preço.",
        recp("licitacao", "pregao")),
    "147": mc(
        "A produtividade P de uma semente depende da quantidade Q de fertilizante e é modelada por uma **função quadrática**. Experimentos:\n- Q = 0 → P = 1 000\n- Q = 100 → P = 6 000\n- Q = 200 → P = 9 000\n- Q = 500 → P = 6 000\n\nA pergunta: qual dosagem dá a produção **máxima**?",
        "Repare: **P(100) = P(500) = 6 000**. A parábola é **simétrica** em relação ao vértice, então o vértice fica **no meio** desses dois valores:\n\nQ = (100 + 500) / 2 = **300 kg/ha**.\n\n**Conferindo:** com P(Q) = aQ² + bQ + 1 000, os pontos dão a = −0,1 e b = 60. Vértice: −b/(2a) = 60/0,2 = **300**. Resposta **C**.",
        {"A": "200 kg/ha é o ponto com a **maior produtividade medida**, mas não é o vértice da parábola: a função ainda cresce depois dele.",
         "B": "250 kg/ha não é o ponto médio entre os pontos de mesma produtividade (100 e 500).",
         "D": "350 kg/ha passou do vértice.",
         "E": "500 kg/ha tem a mesma produtividade de 100 kg/ha (6 000): já está do lado em que a parábola desce."},
        "Dois pontos com o **mesmo valor de P** numa parábola? O vértice está **exatamente no meio** deles. É o atalho mais rápido.",
        [rec("func_quadratica", "correta")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Vértice da parábola pela simetria: P(100) = P(500)"),
         cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Máximo de função quadrática em contexto agrícola")],
        "**Objetivo:** encontrar o ponto de máximo de uma função quadrática a partir de dados.\n\n**O que facilita:** os dois pontos com P = 6 000 permitem usar a simetria sem resolver sistema.\n\n**O que dificulta:** quem não vê a simetria precisa montar e resolver um sistema; A atrai quem escolhe o maior valor da tabela. Pelos dados do INEP, uma das mais difíceis da prova.\n\n**Dados do INEP:** H23; difícil.\n\n" + SEM_RES,
        "Peça que os alunos marquem os quatro pontos num plano cartesiano e esbocem a parábola. Depois, discuta o sentido agrícola: adubo demais também prejudica (excesso de sais, custo, poluição).",
        "O uso excessivo de fertilizantes encarece a produção e pode poluir rios por eutrofização. A agricultura de precisão busca justamente a dose ideal para cada área da lavoura.",
        recp("func_quadratica")),
    "148": mc(
        "Uma chapa metálica de **1 mm** é dobrada **ao meio** várias vezes. Cada dobra coloca uma camada sobre a outra.\n\nA pergunta: quais são as espessuras depois da 1ª, 2ª, 3ª, 4ª e 5ª dobras?",
        "Ao dobrar ao meio, a chapa fica com **duas camadas**: a espessura **dobra**.\n- 1ª dobra: 1 × 2 = **2 mm**\n- 2ª: 2 × 2 = **4 = 2²**\n- 3ª: **8 = 2³**\n- 4ª: **16 = 2⁴**\n- 5ª: **32 = 2⁵**\n\nÉ uma **progressão geométrica** de razão 2. Resposta **B**.",
        {"A": "2, 4, 6, 8, 10 soma 2 a cada vez (progressão aritmética). Mas cada dobra **multiplica** a espessura por 2.",
         "C": "Diminuir a espessura não faz sentido: dobrar empilha camadas.",
         "D": "Metade, um quarto... seria o que acontece com o **comprimento** da chapa, não com a espessura.",
         "E": "Também mostra a espessura diminuindo, além de começar com 1 (que é a chapa antes de qualquer dobra)."},
        "Cada dobra **multiplica** por 2 → **PG** (2ⁿ). Se somasse um valor fixo, seria **PA**. Pergunte sempre: soma ou multiplica?",
        [rec("pg", "correta"), rec("pa", "A")],
        [cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Progressão geométrica de razão 2: espessura após dobras")],
        "**Objetivo:** reconhecer uma progressão geométrica num processo físico.\n\n**O que facilita:** a figura mostra as dobras.\n\n**O que dificulta:** confundir o efeito sobre a espessura (dobra) com o efeito sobre o comprimento (cai pela metade), o que leva a D.\n\n**Dados do INEP:** H2; dificuldade mediana.\n\n" + SEM_RES,
        "Desafio clássico: peça que os alunos dobrem uma folha de papel ao meio o máximo de vezes possível. Depois, calculem a espessura teórica após 42 dobras de uma folha de 0,1 mm e comparem com a distância Terra-Lua.",
        "Crescimentos em PG aparecem em juros compostos, reprodução de bactérias e na propagação de doenças no início de epidemias, por isso o tema é tão cobrado.",
        recp("pg", "pa")),
    "149": mc(
        "Um terreno retangular de **60 m × 70 m** vai ganhar uma cerca de arame farpado com **5 voltas**. Rolos à venda:\n- tipo I: R$ 300,00 por 100 m;\n- tipo II: R$ 440,00 por 150 m.\n\nO dono comprará a **quantidade mínima de rolos de um só tipo**, com o **menor custo**.\n\nA pergunta: qual tipo e qual custo?",
        "**1. Perímetro:** 2 × (60 + 70) = **260 m**.\n\n**2. Arame para 5 voltas:** 260 × 5 = **1 300 m**.\n\n**3. Tipo I:** 1 300 / 100 = **13 rolos** → 13 × 300 = **R$ 3 900,00**.\n\n**4. Tipo II:** 1 300 / 150 ≈ 8,67 → precisa de **9 rolos** → 9 × 440 = **R$ 3 960,00**.\n\nO mais barato é o **tipo I, R$ 3 900,00**. Resposta **B**.",
        {"A": "R$ 2 100,00 são 7 rolos do tipo I (700 m): não chegam aos 1 300 m.",
         "C": "R$ 2 200,00 são 5 rolos do tipo II (750 m): insuficiente.",
         "D": "R$ 3 520,00 são 8 rolos do tipo II (1 200 m): faltariam 100 m. Não dá para comprar \"pedaço\" de rolo.",
         "E": "R$ 3 960,00 é o custo certo do tipo II, mas é **mais caro** que o tipo I."},
        "Quando a divisão não dá exata, **arredonde para cima**: não existe meio rolo. E compare o **custo total**, não o preço do rolo.",
        [rec("perimetro", "correta"), rec("retangulo", "dica")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Perímetro de terreno retangular e quantidade de arame"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Arredondamento para cima e comparação de custos")],
        "**Objetivo:** calcular perímetro e comparar custos de duas embalagens, com arredondamento.\n\n**O que facilita:** as contas são simples.\n\n**O que dificulta:** esquecer as 5 voltas, arredondar 8,67 para baixo (D) ou achar que o rolo maior é sempre mais vantajoso (E).\n\n**Dados do INEP:** H9; dificuldade mediana.\n\n" + SEM_RES,
        "Leve folhetos de supermercado com embalagens de tamanhos diferentes (arroz, sabão em pó) e peça que os alunos calculem o preço por quilo. Discuta quando a embalagem maior não compensa.",
        "Comparar o preço por unidade de medida (por metro, por quilo, por litro) é uma das habilidades mais úteis da educação financeira: a embalagem maior nem sempre é a mais econômica.",
        recp("perimetro", "retangulo")),
    "150": mc(
        "Vendas mensais de dois produtos:\n- **Produto I:** abril 80, maio 90, junho 100 (sobe **10** por mês);\n- **Produto II:** abril 190, maio 170, junho 150 (cai **20** por mês).\n\nO gerente vai **parar de fabricar o produto II no mês seguinte** àquele em que as vendas de I **superarem** as de II.\n\nA pergunta: em que mês o produto II deixou de ser fabricado?",
        "Continue as duas sequências:\n- **Julho:** I = 110; II = 130 → II ainda vende mais.\n- **Agosto:** I = 120; II = 110 → **I supera II**.\n\nA fabricação para **no mês seguinte** a agosto: **setembro**. Resposta **D**.",
        {"A": "Em junho, II ainda vendia 150 contra 100 de I.",
         "B": "Em julho, II (130) ainda vende mais que I (110).",
         "C": "Agosto é o mês em que I **passa** II; a regra manda parar no mês **seguinte**.",
         "E": "Outubro passa um mês da data correta."},
        "Leia a regra até o fim: \"no **mês seguinte** àquele em que...\". Muitos erram por parar no mês da ultrapassagem.",
        [rec("pa", "correta")],
        [cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Duas progressões aritméticas (crescente e decrescente) e o ponto de ultrapassagem"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de tabela de vendas mensais")],
        "**Objetivo:** prolongar duas progressões aritméticas e identificar quando uma supera a outra.\n\n**O que facilita:** os padrões (+10 e −20) são fáceis de ver.\n\n**O que dificulta:** a condição \"no mês seguinte\", que leva muitos a marcar C.\n\n**Dados do INEP:** H24; difícil.\n\n" + SEM_RES,
        "Peça que os alunos façam o gráfico das duas sequências no mesmo plano e localizem o cruzamento. Depois, resolvam por equação: 80 + 10n > 190 − 20n.",
        "Decisões de descontinuar produtos com base em tendências de venda são comuns no comércio; a análise de séries de dados faz parte do trabalho em áreas como administração e ciência de dados.",
        recp("pa")),
}

salvar(PROVA, F)
