#!/usr/bin/env python3
"""ENEM 2014, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 156 a 165 (Matemática).

Todas as contas (resposta e valores dos distratores) foram conferidas em Python antes de gravar.
"""
from base import cl, mc, salvar
from r2014reg_D2_comum import PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="
AG = "https://projetoagathaedu.com.br/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026).
# Assaad: título "Questão NNN, caderno azul do ENEM 2014" na busca.
registrar(156, "o-condominio-de-um-edificio-permite-que-cada-proprietario-de-apartamento-construa-um-armario-em-sua/", AS + "31811",
          AG + "resolucao-algebra/grandezas-proporcionais/09-enem-2014-o-condominio-de-um-edificio-permite-que-cada-proprietario-de-apartamento-construa-um-armario.php")
registrar(157, "uma-loja-que-vende-sapatos-recebeu-diversas-reclamacoes-de-seus-clientes-relacionadas-a-venda/", AS + "31810")
registrar(158, "para-analisar-o-desempenho-de-um-metodo-diagnostico-realizam-se-estudos-em-populacoes-contendo/", AS + "31809")
registrar(159, "uma-pessoa-possui-um-espaco-retangular-de-lados-115-m-e-14-m-no-quintal-de-sua-casa-e-pretende/", AS + "31808")
registrar(160, "o-acesso-entre-os-dois-andares-de-uma-casa-e-feito-atraves-de-uma-escada-circular-escada-caracol/", AS + "31807")
registrar(161, "um-pesquisador-esta-realizando-varias-series-de-experimentos-com-alguns-reagentes-para-verificar/", AS + "31817")
registrar(162, "em-uma-cidade-o-valor-total-da-conta-de-energia-eletrica-e-obtido-pelo-produto-entre-o-consumo/", AS + "31818")
registrar(163, "um-cliente-de-uma-videolocadora-tem-o-habito-de-alugar-dois-filmes-por-vez/", AS + "31819")
registrar(164, "o-psicologo-de-uma-empresa-aplica-um-teste-para-analisar-a-aptidao-de-um-candidato-a-determinado/", AS + "31826")
registrar(165, "a-companhia-de-engenharia-de-trafego-cet-de-sao-paulo-testou-em-2013-novos-radares/", AS + "31825",
          AG + "resolucao-questoes-enem/fisica/cinematica-3/12-enem-2014-a-companhia-de-engenharia-de-trafego-cet-de-sao-paulo-testou-em-2013-novos-radares-que-permitem-o.php")

MAT = "Matemática"
NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
VOL = "comprimentos, áreas e volumes"
UNI = "grandezas, unidades de medida e escalas"
MTC = "medidas de tendência central (médias, moda e mediana)"
SEMORIGEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."
DESCARTE = ("Observação: o INEP descartou esta questão do cálculo da nota (o modelo estatístico da TRI não convergiu "
            "para ela). Ela continua valendo como exercício.")

F = {
    156: mc(
        "O projeto de uma garagem está na escala **1 : 100**. Nele, um armário em forma de paralelepípedo tem dimensões **3 cm, 1 cm e 2 cm**.\n\nA pergunta: qual será o volume real do armário, em centímetros cúbicos?",
        "1. Escala 1 : 100: cada 1 cm do projeto vale **100 cm** na realidade.\n2. Dimensões reais: 3 × 100 = **300 cm**, 1 × 100 = **100 cm**, 2 × 100 = **200 cm**.\n3. Volume real: 300 × 100 × 200 = **6 000 000 cm³** (6 m³).\n\nAtalho: o volume no projeto é 6 cm³, e o volume é multiplicado por 100³ = 1 000 000. Resposta **E**.",
        {"A": "6 cm³ é o volume **no projeto**, sem aplicar a escala.",
         "B": "600 = 6 × 100: aplica a escala uma vez só, como se volume variasse como comprimento.",
         "C": "6 000 = 6 × 1 000: o fator 10³ corresponderia a uma escala 1 : 10. Com 1 : 100, o fator do volume é 100³.",
         "D": "60 000 = 6 × 100²: usa o fator de **área** (100²) em vez do fator de volume (100³)."},
        "Transforme cada medida do projeto em medida real antes de multiplicar. Ou lembre: se o comprimento é multiplicado por 100, o volume é multiplicado por 100 × 100 × 100.\n\nNa escala 1 : 100, comprimento ×100, área ×100², volume ×100³.",
        recs(156),
        [cl(MAT, GEO, UNI, "Escala e volume: fator 100³"),
         cl(MAT, GEO, VOL, "Volume do paralelepípedo")],
        prof(156,
             "aplicar a escala às três dimensões para obter o volume real.",
             "as medidas do projeto são números pequenos e a escala é redonda.",
             "lembrar que o fator do volume é o cubo da escala; B e D atraem quem aplica o fator uma ou duas vezes.",
             "A H11 pede utilizar a noção de escalas na leitura de representação de situação do cotidiano; aqui o passo decisivo é aplicar a escala 1 : 100 a cada uma das três dimensões (ou usar o fator 100³) para obter o volume real."),
        "Peça que a turma meça um móvel da sala, faça um desenho em escala 1 : 10 e compare o volume real com o do desenho (fator 1 000).",
        "Projetos de arquitetura e plantas de imóveis usam escalas como 1 : 50 e 1 : 100; saber lê-las ajuda a conferir a área anunciada de um apartamento.",
        recsp(156),
        fontes(156)),
    157: mc(
        "Uma loja anotou a numeração dos sapatos com defeito. Tabela: **média 36**, **mediana 37**, **moda 38**. Para as cores, representou **branca por 0** e **preta por 1**; a média desses zeros e uns foi **0,45**. A loja vai deixar de vender a numeração e a cor com **mais reclamações**.\n\nA pergunta: que sapatos deixarão de ser encomendados?",
        "1. **Numeração:** a que aparece mais vezes é a **moda**, **38**.\n2. **Cor:** a média de zeros e uns é a proporção de uns. Média 0,45 significa que **45%** dos sapatos com defeito eram pretos e **55%** brancos. A cor com mais reclamações é a **branca**.\n\nResposta **A**: branca e número 38.",
        {"B": "37 é a **mediana**, não a numeração mais frequente.",
         "C": "36 é a **média**, não a numeração mais frequente.",
         "D": "Acerta a numeração, mas inverte a cor: 0,45 < 0,5 indica menos sapatos pretos (1) que brancos (0).",
         "E": "Usa a mediana e inverte a cor."},
        "\"Maior número de reclamações\" é a medida que indica o valor mais frequente. E a média 0,45 diz que proporção dos sapatos é 1 (preto)?\n\nA média de uma lista de zeros e uns é a proporção de uns.",
        recs(157),
        [cl(MAT, EST, MTC, "Moda como valor mais frequente"),
         cl(MAT, EST, MTC, "Média de variável 0/1 como proporção")],
        prof(157,
             "escolher a medida adequada (moda) e interpretar a média de uma variável 0/1 como proporção.",
             "a tabela já traz as três medidas.",
             "perceber que a média de zeros e uns indica a proporção de uns; quem lê 0,45 como \"perto de 1\" escolhe preta.",
             "A H29 pede utilizar conhecimentos de estatística e probabilidade como recurso para a construção de argumentação; aqui o passo decisivo é argumentar com a moda (numeração mais frequente) e com a média 0,45 (55% de brancos) para decidir o que deixar de vender."),
        "Peça que a turma codifique uma pergunta de sim/não da sala com 0 e 1, calcule a média e confira que ela é a proporção de \"sim\".",
        "Lojas e fabricantes usam dados de devoluções e reclamações para decidir quais produtos manter; os sites de compra mostram essas estatísticas para o consumidor.",
        recsp(157),
        fontes(157)),
    158: mc(
        "A **sensibilidade** de um teste diagnóstico é a probabilidade de o resultado ser **positivo** quando o paciente **tem** a doença. Quadro de um teste aplicado em 200 pessoas:\n- doença presente: **95 positivos** e **5 negativos**;\n- doença ausente: **15 positivos** e **85 negativos**.\n\nA pergunta: qual é a sensibilidade do teste?",
        "A sensibilidade olha só para quem **tem a doença**:\n1. Doentes: 95 + 5 = **100**.\n2. Desses, positivos: **95**.\n3. Sensibilidade = 95 ÷ 100 = **95,0%**.\n\nResposta **E**.",
        {"A": "47,5% = 95 ÷ 200: divide pelo total de pessoas, e não só pelos doentes.",
         "B": "85% = 85 ÷ 100 é a **especificidade** (negativos entre os sadios), não a sensibilidade.",
         "C": "86,3% ≈ 95 ÷ 110: divide pelos positivos (é a chance de estar doente dado que o teste deu positivo).",
         "D": "94,4% ≈ 85 ÷ 90: divide os sadios negativos pelo total de negativos (chance de estar sadio dado teste negativo)."},
        "A definição diz \"se o paciente estiver com a doença\": olhe só a coluna dos doentes. Quantos são? Quantos deram positivo?\n\nEm probabilidade condicional, o \"se\" define o grupo que vai no denominador.",
        recs(158),
        [cl(MAT, EST, "noções de probabilidade", "Probabilidade condicional: sensibilidade de teste diagnóstico"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de tabela de dupla entrada")],
        prof(158,
             "calcular uma probabilidade condicional a partir de uma tabela de dupla entrada.",
             "a definição de sensibilidade está no enunciado e as contas são simples.",
             "escolher o denominador certo (doentes = 100); as quatro alternativas erradas são as outras razões possíveis da tabela.",
             "A H28 pede resolver situação-problema que envolva conhecimentos de estatística e probabilidade; aqui o passo decisivo é restringir o cálculo ao grupo dos doentes, como manda a definição de sensibilidade."),
        "Mostre que as quatro alternativas erradas são outras razões da mesma tabela (especificidade, valores preditivos) e discuta o que cada uma significa para um paciente.",
        "Durante a pandemia de covid-19, a sensibilidade e a especificidade dos testes rápidos e do RT-PCR foram muito discutidas na imprensa.",
        recsp(158),
        fontes(158)),
    159: mc(
        "Um terreno retangular mede **11,5 m × 14 m**. Mudas de maçã devem ficar a pelo menos **3 m** umas das outras e das laterais do terreno, e as covas serão dispostas em **filas paralelas ao lado maior** (14 m).\n\nA pergunta: qual é o número máximo de mudas?",
        "1. **Área útil:** as covas precisam ficar a 3 m das laterais. Sobra uma faixa de 14 − 6 = **8 m** por 11,5 − 6 = **5,5 m**.\n2. **Uma fila** ao longo dos 8 m: covas a cada 3 m → posições 0, 3 e 6 (a próxima, em 9, passaria de 8) → **3 mudas** por fila.\n3. **Filas intercaladas:** deslocando a fila seguinte 1,5 m para o lado, a distância entre covas de filas vizinhas é 3 m com as filas separadas por só 3 · √3/2 ≈ **2,6 m**. Nos 5,5 m cabem **3 filas** (0; 2,6; 5,2).\n4. A fila do meio, deslocada 1,5 m, fica nas posições 1,5; 4,5 e 7,5, ainda dentro dos 8 m: também tem 3 mudas.\n\nTotal: 3 × 3 = **9 mudas**. Resposta **C**.\n\n(Numa grade quadrada, com filas a 3 m, caberiam só 2 filas de 3, ou seja, 6 mudas, valor que não está entre as alternativas.)",
        {"A": SEMORIGEM,
         "B": SEMORIGEM,
         "D": "12 = 4 × 3: divide 14 e 11,5 por 3 sem descontar a distância mínima às laterais.",
         "E": SEMORIGEM},
        "Primeiro desconte 3 m de cada lateral. Depois pense: se a segunda fila for deslocada para o meio dos espaços da primeira, ela pode ficar mais perto do que 3 m?\n\nDisposição em triângulo (intercalada) aproveita melhor o espaço do que a grade quadrada.",
        recs(159),
        [cl(MAT, GEO, VOL, "Área útil e espaçamento mínimo"),
         cl(MAT, GEO, "relações métricas nos triângulos", "Altura do triângulo equilátero no arranjo intercalado (3·√3/2)")],
        prof(159,
             "organizar covas com espaçamento mínimo dentro de um retângulo, descontando a distância às bordas.",
             "o enunciado indica a direção das filas.",
             "a grade quadrada dá 6, valor ausente das alternativas; chegar a 9 exige o arranjo intercalado, que o enunciado não descreve. A distância mínima às laterais também costuma ser esquecida (D).",
             "A H13 pede avaliar o resultado de uma medição na construção de um argumento consistente; aqui o passo decisivo é avaliar as medidas úteis (8 m × 5,5 m) e argumentar que o arranjo intercalado permite 3 filas de 3 mudas.",
             DESCARTE),
        "Dê à turma um retângulo de papel quadriculado em escala e moedas representando as covas; peça que testem a grade e o arranjo intercalado.",
        "Pomares comerciais e reflorestamentos usam o plantio em quincôncio (covas intercaladas) para aproveitar melhor o terreno.",
        recsp(159),
        fontes(159)),
    160: mc(
        "Uma escada caracol tem um corrimão com cinco pontos **A, B, C, D, E** igualmente espaçados; **P, A e E** estão numa mesma reta vertical (E fica bem acima de A, uma volta completa depois). Uma pessoa sobe deslizando a mão de **A até D**.\n\nA pergunta: qual figura representa a projeção ortogonal, no piso, do caminho da mão? (As alternativas mostram: A, um arco de cerca de um quarto de circunferência; B, uma semicircunferência; C, um arco de três quartos de circunferência; D, um arco que termina enrolando para dentro; E, um traçado que se cruza formando um laço.)",
        "1. O corrimão gira em torno do eixo da escada sempre à **mesma distância** dele: projetado no piso, vira um **arco de circunferência** (o raio não muda).\n2. Como E está bem acima de A, de A a E é **uma volta completa**, dividida em 4 partes iguais (A-B, B-C, C-D, D-E).\n3. De A até D são **3 partes**, ou seja, **3/4 de volta**.\n\nA projeção é um arco de **três quartos de circunferência**. Resposta **C**.",
        {"A": "Um quarto de volta corresponde ao trecho de A até B.",
         "B": "Meia volta corresponde ao trecho de A até C.",
         "D": "O arco que se enrola para dentro tem raio variável (espiral); o corrimão gira a uma distância constante do eixo.",
         "E": "Um traçado que se cruza indicaria mais de uma volta ou mudança de raio; de A a D são só 3/4 de volta."},
        "Olhe a escada de cima: o corrimão faz que desenho no chão? E, se de A a E é uma volta inteira, quanto é de A a D?\n\nProjeção ortogonal no piso é a \"sombra\" do objeto com a luz vindo bem de cima.",
        recs(160),
        [cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Projeção ortogonal de uma hélice"),
         cl(MAT, GEO, "circunferências", "Arco de 3/4 de circunferência")],
        prof(160,
             "interpretar a projeção ortogonal de um corrimão em hélice sobre o plano do piso.",
             "as alternativas são visuais e diferentes entre si.",
             "perceber que E está sobre A (uma volta inteira) e contar 3 das 4 partes; D atrai quem confunde hélice com espiral.",
             "A H6 pede interpretar a localização e a movimentação de pessoas/objetos no espaço tridimensional e sua representação no espaço bidimensional; aqui o passo decisivo é representar no plano o movimento em hélice como arco de circunferência de 3/4 de volta."),
        "Enrole um barbante em espiral num rolo de papel-toalha, marque quatro pontos igualmente espaçados numa volta e observe a sombra com uma lanterna vinda de cima.",
        "Programas de arquitetura e engenharia geram automaticamente as vistas de cima (plantas) de escadas e rampas a partir do modelo 3D.",
        recsp(160),
        fontes(160)),
    161: mc(
        "Um pesquisador testou 5 reagentes em 5 experimentos cada. Ele procura o reagente com **mais resultados acima da média** do próprio reagente. Resultados (experimentos 1 a 5):\n- Reagente 1: 1, 6, 6, 6, 11\n- Reagente 2: 0, 6, 7, 6, 5\n- Reagente 3: 2, 3, 8, 10, 11\n- Reagente 4: 2, 4, 7, 8, 12\n- Reagente 5: 1, 2, 9, 10, 11\n\nA pergunta: qual reagente atende ao pesquisador?",
        "Calcule a média de cada reagente e conte os resultados acima dela:\n- R1: média 30 ÷ 5 = **6**; acima de 6: só o 11 → **1**.\n- R2: média 24 ÷ 5 = **4,8**; acima: 6, 7, 6, 5 → **4**.\n- R3: média 34 ÷ 5 = **6,8**; acima: 8, 10, 11 → **3**.\n- R4: média 33 ÷ 5 = **6,6**; acima: 7, 8, 12 → **3**.\n- R5: média 33 ÷ 5 = **6,6**; acima: 9, 10, 11 → **3**.\n\nO reagente **2** tem mais resultados acima da média. Resposta **B**.",
        {"A": "R1 tem três resultados **iguais** à média (6), que não contam como \"acima\"; só 1 resultado fica acima.",
         "C": "R3 tem a **maior média** (6,8), mas só 3 resultados acima dela.",
         "D": "R4 tem o maior resultado isolado (12), mas só 3 resultados acima da média.",
         "E": "R5 também tem só 3 resultados acima da média."},
        "O critério não é a maior média: é quantos resultados de cada reagente ficam acima da média dele mesmo. Calcule as cinco médias e conte.\n\nUm valor muito baixo (como o 0 do reagente 2) puxa a média para baixo e deixa mais resultados acima dela.",
        recs(161),
        [cl(MAT, EST, MTC, "Média aritmética e comparação dos dados com a média"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de tabela de resultados")],
        prof(161,
             "calcular a média de cada série e contar os valores acima dela.",
             "os números são pequenos e as médias saem rápido.",
             "não confundir o critério com \"maior média\" (C) e não contar valores iguais à média (A).",
             "A H27 pede calcular medidas de tendência central ou de dispersão de um conjunto de dados expressos em uma tabela; aqui o passo decisivo é calcular a média de cada reagente e comparar cada resultado com a média do próprio reagente."),
        "Peça que a turma crie um conjunto de 5 notas em que 4 fiquem acima da média e explique por que isso é possível.",
        "Laboratórios e indústrias usam esse tipo de análise para escolher matérias-primas e processos mais estáveis.",
        recsp(161),
        fontes(161)),
    162: mc(
        "Conta de luz = valor do kWh (com tributos) × consumo + **Cosip** (taxa fixa por faixa). Faixas da Cosip: até 80 kWh → R$ 0,00; acima de 80 até 100 → R$ 2,00; acima de 100 até 140 → **R$ 3,00**; acima de 140 até 200 → **R$ 4,50**. Uma casa consome **150 kWh** por mês, a **R$ 0,50** o kWh, e quer reduzir a conta em **pelo menos 10%**.\n\nA pergunta: qual deve ser o consumo máximo?",
        "1. Conta atual: 150 × 0,50 + 4,50 = 75 + 4,50 = **R$ 79,50**.\n2. Meta (10% menor): 0,9 × 79,50 = **R$ 71,55** ou menos.\n3. Testando a faixa de 140 a 200 (Cosip R$ 4,50): 0,5c + 4,50 ≤ 71,55 → c ≤ 134,1. Mas 134,1 kWh **não está nessa faixa**, então essa conta não vale.\n4. Na faixa de 100 a 140 (Cosip R$ 3,00): 0,5c + 3,00 ≤ 71,55 → 0,5c ≤ 68,55 → c ≤ **137,1 kWh**, que está dentro da faixa ✔.\n\nResposta **C**.",
        {"A": "134,1 usa a Cosip de R$ 4,50, mas com 134,1 kWh a casa já estaria na faixa de R$ 3,00; o resultado contradiz a própria suposição.",
         "B": "135 = 90% de 150: reduz o **consumo** em 10%, mas a pergunta é reduzir a **conta** em 10%, e a conta inclui a Cosip.",
         "D": SEMORIGEM,
         "E": "143,1 = 71,55 ÷ 0,5: esquece de descontar a Cosip na nova conta."},
        "Calcule a conta de hoje e a meta. Depois, ao diminuir o consumo, confira em que faixa da Cosip a casa vai cair.\n\nEm tarifas por faixa, sempre confira se o resultado ficou na faixa que você usou na conta.",
        recs(162),
        [cl(MAT, NUM, "porcentagem e juros", "Redução de 10% no valor da conta"),
         cl(MAT, ALG, "equações e inequações", "Inequação com tarifa por faixas")],
        prof(162,
             "resolver uma inequação com uma taxa que depende da faixa de consumo.",
             "os números são simples e o quadro das faixas é claro.",
             "conferir a faixa: a primeira conta (com Cosip de R$ 4,50) dá 134,1, que cai em outra faixa; quem não confere marca A.",
             "A H5 pede avaliar propostas de intervenção na realidade utilizando conhecimentos numéricos; aqui o passo decisivo é avaliar a meta de economia testando as faixas da Cosip e verificando que 137,1 kWh está na faixa de R$ 3,00 usada na conta."),
        "Leve contas de luz reais (sem dados pessoais) e peça que a turma identifique o valor do kWh, os tributos e a contribuição de iluminação pública.",
        "As bandeiras tarifárias (verde, amarela, vermelha) mudam o valor do kWh ao longo do ano, e a contribuição de iluminação pública segue cobrada por faixa em muitas cidades.",
        recsp(162),
        fontes(162)),
    163: mc(
        "Um cliente aluga **dois filmes por vez**. Há **8 de ação**, **5 de comédia** e **3 de drama**. Estratégia: primeiro, a cada vez, um de ação e um de comédia; quando acabarem as comédias, um de ação e um de drama, até ver todos, sem repetir.\n\nA pergunta: de quantas formas distintas a estratégia pode ser posta em prática?",
        "As 8 locações têm sempre um filme de ação. Basta decidir três ordens:\n1. **Ordem dos filmes de ação** nas 8 locações: **8!**.\n2. **Ordem das comédias** nas 5 primeiras locações: **5!**.\n3. **Ordem dos dramas** nas 3 últimas locações: **3!**.\n\nPelo princípio multiplicativo: **8! × 5! × 3!**. Resposta **B**.",
        {"A": SEMORIGEM,
         "C": "Dividir por 2⁸ seria descontar a ordem dos dois filmes dentro de cada locação, mas eles são alugados juntos e cada um tem um papel fixo (ação + outro); não há contagem dupla.",
         "D": "Dividir por 2² também desconta uma ordem que não foi contada duas vezes.",
         "E": "16! ÷ 2⁸ conta todas as formas de formar 8 pares ordenados com os 16 filmes, sem respeitar a estratégia (ação com comédia, depois ação com drama)."},
        "Cada locação tem um filme de ação. De quantas formas dá para ordenar os 8 de ação? E as 5 comédias? E os 3 dramas?\n\nQuando escolhas independentes se combinam, multiplique as possibilidades.",
        recs(163),
        [cl(MAT, NUM, "princípios de contagem", "Permutações e princípio multiplicativo"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Cálculo com fatoriais")],
        prof(163,
             "modelar a estratégia como produto de três permutações independentes.",
             "a resposta tem forma simples (produto de fatoriais).",
             "perceber que a estratégia fixa a estrutura dos pares e que não há contagem dupla a descontar; alternativas com divisões atraem quem decora \"dividir pelas repetições\".",
             "A H2 pede identificar padrões numéricos ou princípios de contagem; aqui o passo decisivo é identificar que a contagem se reduz a ordenar separadamente ação (8!), comédia (5!) e drama (3!) e multiplicar."),
        "Faça uma versão pequena com a turma (3 de ação, 2 de comédia, 1 de drama), liste todas as possibilidades e confira que são 3! × 2! × 1! = 12.",
        "Plataformas de streaming substituíram as videolocadoras, mas problemas de ordenar listas (como montar uma playlist) usam o mesmo princípio de contagem.",
        recsp(163),
        fontes(163)),
    164: mc(
        "Um teste de verdadeiro ou falso termina na **10ª pergunta** ou quando o candidato der a **segunda resposta errada**. A probabilidade de errar cada resposta é **0,20**.\n\nA pergunta: qual é a probabilidade de o teste terminar na **5ª pergunta**?",
        "Terminar na 5ª pergunta significa: **exatamente 1 erro** nas 4 primeiras e **erro na 5ª**.\n1. Uma sequência possível (E, C, C, C, E): 0,2 × 0,8³ × 0,2 = 0,02048.\n2. O primeiro erro pode estar em qualquer uma das **4** primeiras posições: 4 × 0,02048 = **0,08192**.\n\nResposta **B**.",
        {"A": "0,02048 é a probabilidade de **uma** sequência só; esquece que o primeiro erro pode estar em 4 posições.",
         "C": SEMORIGEM,
         "D": "0,4096 = 0,8⁴ é a probabilidade de acertar as 4 primeiras; não inclui os dois erros.",
         "E": SEMORIGEM},
        "Para o teste acabar na 5ª, quantos erros devem ter acontecido antes? Em que posições pode estar o primeiro erro?\n\nQuando o mesmo evento pode acontecer em posições diferentes, multiplique pelo número de posições.",
        recs(164),
        [cl(MAT, EST, "noções de probabilidade", "Eventos independentes e princípio multiplicativo"),
         cl(MAT, NUM, "princípios de contagem", "Posições possíveis do primeiro erro")],
        prof(164,
             "calcular a probabilidade de o segundo erro ocorrer exatamente na 5ª pergunta.",
             "as probabilidades são potências de 0,8 e 0,2, fáceis de calcular.",
             "traduzir \"terminar na 5ª\" (1 erro antes + erro na 5ª) e multiplicar pelas 4 posições do primeiro erro; quem esquece o fator 4 marca A.",
             "A H28 pede resolver situação-problema que envolva conhecimentos de estatística e probabilidade; aqui o passo decisivo é descrever o evento (um erro nas quatro primeiras e erro na quinta) e contar as 4 posições possíveis do primeiro erro."),
        "Simule o teste com um dado (erro = sair 1 num dado de 5 faces, ou use sorteio de papéis) e compare a frequência de \"terminar na 5ª\" com 8,2%.",
        "Processos seletivos e jogos com eliminação por erros usam esse tipo de modelo para estimar quanto tempo uma etapa vai durar.",
        recsp(164),
        fontes(164)),
    165: mc(
        "A CET de São Paulo testou radares de velocidade média: o sistema mede o tempo entre dois radares, que ficavam a **2,1 km** um do outro. O tempo mínimo seguro entre eles é **1 min 24 s**. A placa antes do primeiro radar deve mostrar a **maior velocidade média permitida** que respeite esse tempo. Opções de placa: 25, 69, 90, 102 e 110 km/h.\n\nA pergunta: que placa atende a essas condições?",
        "1. Tempo mínimo: 1 min 24 s = 60 + 24 = **84 s** = 84 ÷ 3 600 h.\n2. Velocidade máxima: 2,1 km ÷ (84/3 600 h) = 2,1 × 3 600 ÷ 84 = **90 km/h**.\n3. Velocidade maior que 90 faria o carro passar em menos de 84 s.\n\nA placa deve indicar **90 km/h**. Resposta **C**.",
        {"A": "25 é a velocidade em **m/s** (2 100 m ÷ 84 s); a placa está em km/h (25 × 3,6 = 90).",
         "B": SEMORIGEM + " Além disso, 69 km/h respeita o tempo, mas não é o maior valor possível.",
         "D": "102 ≈ 2,1 ÷ (1,24 ÷ 60): lê 1 min 24 s como 1,24 minuto (o certo é 1,4 minuto).",
         "E": SEMORIGEM + " Com 110 km/h, o carro passaria em menos de 84 s."},
        "Converta 1 min 24 s em segundos e depois em horas. Velocidade média = distância ÷ tempo.\n\n1 min 24 s não é 1,24 min: 24 s = 0,4 min.",
        recs(165),
        [cl(MAT, NUM, "razões e proporções", "Velocidade média como razão distância/tempo"),
         cl(MAT, GEO, UNI, "Conversão de unidades: min e s para h; m/s para km/h")],
        prof(165,
             "calcular a velocidade média máxima a partir da distância e do tempo mínimo, com conversões de unidade.",
             "o resultado é um número redondo (90 km/h).",
             "converter o tempo corretamente (84 s, não 1,24 min) e dar a resposta em km/h; A e D atraem quem erra uma das conversões.",
             "A H13 pede avaliar o resultado de uma medição na construção de um argumento consistente; aqui o passo decisivo é avaliar que o tempo mínimo de 84 s nos 2,1 km corresponde a 90 km/h e argumentar que esse é o maior valor seguro."),
        "Peça que a turma meça com cronômetro o tempo de caminhada num trecho de 50 m e calcule a velocidade média em m/s e em km/h.",
        "Radares de velocidade média são usados em rodovias de vários países, como Reino Unido e Itália, e desestimulam quem só freia na frente do radar.",
        recsp(165),
        fontes(165)),
}

salvar(PROVA, {str(k): v for k, v in F.items()})  # o JSON guarda chaves em texto
