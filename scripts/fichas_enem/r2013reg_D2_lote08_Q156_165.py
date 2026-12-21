#!/usr/bin/env python3
"""ENEM 2013, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 156 a 165 (Matemática).

Todas as contas (resposta e valores dos distratores) foram refeitas antes de gravar; figuras conferidas nas
páginas 25-27 do PDF renderizadas com pdftoppm (Q164: as cinco figuras ampliadas; Q161: degraus do gráfico lidos
com a conta 2 × 1,70 + 3 × 2,65 + 4,00 = 15,35, igual ao gabarito).
"""
from base import cl, mc, salvar
from r2013reg_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Firecrawl sem créditos: letras lidas no resultado do WebSearch (21/12/2026) para a página de cada questão no
# Descomplica, todas iguais ao gabarito oficial. Q157: o resumo da busca deu a letra A, mas trocou o valor (1,7 em
# vez de 1,6); a conta da página (r ≤ 1,632) leva a 1,6, que é a A do caderno. Q165: a página do gabarito dá B
# (6 + 3 + 3 = 12); um texto de blog do mesmo site conta 18 sem considerar as joias iguais por simetria.
# Endereços copiados de docs/status/listas/descomplica_2013_D2.txt (os mesmos apareceram na busca).
registrar("156", "uma-fabrica-de-formicas-produz-placas-quadradas-de-lados-de-medida-igual-y-centimetros/")
registrar("157", "num-parque-aquatico-existe-uma-piscina-infantil-na-forma-de-um-cilindro-circular-reto-de-1-m/")
registrar("158", "o-contribuinte-que-vende-mais-de-r-20-mil-de-acoes-em-bolsa-de-valores-em-um-mes-devera-pagar/")
registrar("159", "para-se-construir-um-contrapiso-e-comum-na-constituicao-concreto-se-utilizar-cimento-areia/")
registrar("160", "cinco-empresas-de-generos-alimenticios-encontram-se-venda-um-empresario-almejando-ampliar-os-seu/")
registrar("161", "deseja-se-postar-cartas-nao-comerciais-sendo-duas-de-100-g-tres-de-200-g-e-uma-de-350-g-o-grafico/")
registrar("162", "foi-realizado-um-levantamento-nos-200-hoteis-de-uma-cidade-no-qual-foram-anotados-os-valores/")
registrar("163", "para-aumentar-vendas-no-inicio-ano-uma-loja-de-departamentos-remarcou-os-precos-de-seus/")
registrar("164", "um-programa-de-edicao-de-imagens-possibilita-transformar-figuras-em-outras-mais-complexas-deseja-se/")
registrar("165", "um-artesao-de-joias-tem-sua-disposicao-pedras-brasileiras-de-tres-cores-vermelhas-azuis-e-verdes/")

SEMORIGEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."
NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
DADOS = "representação e análise de dados"
RAZ = "razões e proporções"
DEP = "relações de dependência entre grandezas"
PORC = "porcentagem e juros"
VOL = "comprimentos, áreas e volumes"
TEND = "medidas de tendência central (médias, moda e mediana)"

F = {
    "156": mc(
        "Uma fábrica produz placas quadradas de fórmica com lado **y** cm, vendidas em caixas com **N** placas; na caixa vem a área máxima **S** que as N placas cobrem. A fábrica **triplicou o lado** das placas e montou uma nova caixa que cobre a **mesma área S**.\n\nQuantas placas X do novo modelo vêm em cada nova caixa?",
        "**Área de uma placa antiga:** y². **Área de uma placa nova:** (3y)² = **9y²** — triplicar o lado multiplica a área por 9.\n\nComo a área total S não muda: N·y² = X·9y², então **X = N/9**. Resposta **A**.",
        {"B": SEMORIGEM,
         "C": "Divide por 3, como se a área triplicasse junto com o lado; mas a área do quadrado cresce com o quadrado do lado (9 vezes).",
         "D": "Multiplica por 3: além de confundir área com lado, aumenta o número de placas, quando placas maiores exigem menos placas.",
         "E": "Usa o fator 9 certo, mas multiplica: placas maiores cobrindo a mesma área exigem menos placas, não mais."},
        "Se o lado de um quadrado triplica, quantas vezes a área aumenta? Com placas maiores, a caixa vai precisar de mais ou de menos placas?",
        recs("156"),
        [cl(MAT, GEO, VOL, "Área do quadrado quando o lado é multiplicado"),
         cl(MAT, NUM, DEP, "Grandezas inversamente proporcionais")],
        prof("156",
             "relacionar a ampliação do lado de um quadrado com a variação da área e com o número de placas.",
             "a situação é concreta e as alternativas mostram as possibilidades de fator.",
             "o aluno precisa perceber que a área cresce com o quadrado do lado (fator 9, e não 3) e que o número de placas é inversamente proporcional à área de cada uma.",
             "A H15 pede identificar a relação de dependência entre grandezas: o aluno reconhece que o número de placas depende da área de cada placa de forma inversa."),
        "Peça que os alunos cubram uma folha com quadradinhos de 1 cm e depois de 3 cm de lado e comparem quantos de cada cabem.",
        "Pisos e revestimentos são vendidos em caixas que informam a área coberta em metros quadrados, o que permite calcular quantas caixas comprar.",
        recsp("156"),
        fontes("156")),
    "157": mc(
        "Uma piscina infantil tem forma de cilindro circular reto, com **1 m de profundidade** e **volume de 12 m³**; a base tem raio R e centro O. No centro dela será construída uma **ilha de lazer** seca, também cilíndrica, com a mesma altura e raio **r** (a figura mostra a ilha no centro e a água em volta). Depois da ilha, a água deve ter volume de **no mínimo 4 m³**. Use **π ≈ 3**.\n\nO raio máximo r da ilha estará mais próximo de quanto, em metros?",
        "O volume de um cilindro é π·r²·h. Com h = 1 m e π ≈ 3, a ilha ocupa **3r²** m³.\n\nA água que sobra precisa ser pelo menos 4 m³: 12 − 3r² ≥ 4 → 3r² ≤ 8 → r² ≤ 8/3 ≈ 2,67 → r ≤ √2,67 ≈ **1,63 m**.\n\nO valor mais próximo é **1,6**. Resposta **A**.",
        {"B": "1,7 passa do limite: 3 × 1,7² = 8,67 m³ de ilha deixaria só 3,33 m³ de água, menos que os 4 m³ exigidos.",
         "C": "2,0 é o raio R da própria piscina (3R² = 12 → R = 2); a ilha ocuparia a piscina toda.",
         "D": SEMORIGEM,
         "E": SEMORIGEM},
        "Quanto de volume a ilha pode ocupar no máximo, se a água precisa ficar com pelo menos 4 m³? Qual é o volume de um cilindro de altura 1 m?",
        recs("157"),
        [cl(MAT, GEO, VOL, "Volume do cilindro"),
         cl(MAT, ALG, "equações e inequações", "Inequação para o raio máximo")],
        prof("157",
             "usar o volume do cilindro e uma inequação para encontrar o maior raio possível da ilha.",
             "a altura é 1 m e π vale 3, o que simplifica as contas.",
             "é preciso montar a condição \"no mínimo 4 m³ de água\" e calcular uma raiz não exata (√2,67); arredondar para 1,7 ultrapassa o limite.",
             "A H14 pede avaliar proposta de intervenção na realidade utilizando conhecimentos geométricos relacionados a grandezas e medidas: o aluno avalia até que tamanho a ilha pode ser construída."),
        "Peça que os alunos calculem o volume de água de uma piscina ou caixa-d'água conhecida e quanto ele muda se um objeto ocupar parte do espaço.",
        "Projetos de piscinas e reservatórios calculam volumes de água para dimensionar bombas, filtros e o tratamento químico.",
        recsp("157"),
        fontes("157")),
    "158": mc(
        "Quem vende mais de R$ 20 mil em ações na Bolsa num mês paga Imposto de Renda de **15% do lucro** obtido com a venda (Folha, 2010).\n\nUm contribuinte vende por **R$ 34 mil** um lote de ações que custou **R$ 26 mil**. Quanto pagará de imposto?",
        "**Lucro:** 34 000 − 26 000 = **R$ 8 000**.\n\n**Imposto:** 15% de 8 000 = 0,15 × 8 000 = **R$ 1 200,00**. Resposta **B**.",
        {"A": "Calcula 15% de 6 000 (26 000 − 20 000), misturando o custo com o limite de isenção.",
         "C": "Calcula 15% de 14 000 (34 000 − 20 000), descontando o limite de R$ 20 mil em vez do custo das ações.",
         "D": "Calcula 15% de 26 000, o custo das ações, e não do lucro.",
         "E": "Calcula 15% de 34 000, o valor da venda, e não do lucro."},
        "O imposto é 15% de quê: da venda, do custo ou do lucro? Quanto o contribuinte lucrou?",
        recs("158"),
        [cl(MAT, NUM, PORC, "Porcentagem sobre o lucro"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Cálculo de lucro")],
        prof("158",
             "calcular uma porcentagem aplicada sobre o lucro de uma operação.",
             "os números são redondos e o texto diz que o imposto incide sobre o lucro.",
             "o valor de R$ 20 mil aparece no texto como limite de isenção e atrai quem o usa na conta (A e C).",
             "A H3 pede resolver situação-problema envolvendo conhecimentos numéricos: o aluno calcula o lucro e aplica a porcentagem do imposto."),
        "Simule com a turma uma compra e venda fictícia de produtos e calcule o lucro e um imposto percentual sobre ele.",
        "A Receita Federal cobra Imposto de Renda sobre o lucro na venda de ações; as regras de isenção e as alíquotas são definidas em lei e podem mudar.",
        recsp("158"),
        fontes("158")),
    "159": mc(
        "No concreto de um contrapiso usa-se **1 parte de cimento, 4 partes de areia e 2 partes de brita**. Uma construtora encomendou um caminhão betoneira com **14 m³** de concreto.\n\nQual é o volume de cimento, em m³, nessa carga?",
        "**Total de partes:** 1 + 4 + 2 = **7**.\n\n**Cada parte:** 14 ÷ 7 = 2 m³.\n\n**Cimento** (1 parte): **2,00 m³**. Resposta **B**.",
        {"A": SEMORIGEM,
         "C": "Divide 14 por 6 (só areia e brita), esquecendo que o cimento também é uma das partes da mistura.",
         "D": "4 m³ é o volume da brita (2 partes de 2 m³).",
         "E": "8 m³ é o volume da areia (4 partes de 2 m³)."},
        "Quantas partes há ao todo na mistura? Quanto vale cada parte, se o total é 14 m³?",
        recs("159"),
        [cl(MAT, NUM, RAZ, "Divisão em partes proporcionais"),
         cl(MAT, NUM, DEP, "Proporção numa mistura")],
        prof("159",
             "dividir um total em partes proporcionais.",
             "as partes somam 7, que divide 14 exatamente.",
             "o aluno precisa somar as partes antes de dividir; as alternativas D e E trazem os volumes da brita e da areia.",
             "A H16 pede resolver situação-problema envolvendo a variação de grandezas, direta ou inversamente proporcionais: cada componente é proporcional ao seu número de partes."),
        "Proponha uma receita (de suco ou de massa) em partes e peça que os alunos calculem as quantidades para volumes diferentes.",
        "Traços de concreto, como 1 : 4 : 2, são usados na construção civil para indicar a proporção entre cimento, areia e brita.",
        recsp("159"),
        fontes("159")),
    "160": mc(
        "Um empresário quer comprar a empresa com **maior lucro médio anual**. Quadro (lucro acumulado em milhões de reais; tempo de existência em anos):\n\n- F: 24; 3,0\n- G: 24; 2,0\n- H: 25; 2,5\n- M: 15; 1,5\n- P: 9; 1,5\n\nQual empresa ele comprou?",
        "**Lucro médio anual** = lucro acumulado ÷ tempo:\n\n- F: 24 ÷ 3 = 8\n- G: 24 ÷ 2 = **12**\n- H: 25 ÷ 2,5 = 10\n- M: 15 ÷ 1,5 = 10\n- P: 9 ÷ 1,5 = 6\n\nO maior é o de **G**. Resposta **B**.",
        {"A": "F empata com G no lucro acumulado (24), mas levou 3 anos para obtê-lo; a média anual é 8.",
         "C": "H tem o maior lucro acumulado (25), mas a média anual é 10, menor que a de G.",
         "D": "M tem média de 10 milhões por ano, menor que os 12 de G.",
         "E": "P tem a menor média anual (6)."},
        "Lucro médio anual é o lucro de quanto tempo? Divida o lucro de cada empresa pelo tempo dela.",
        recs("160"),
        [cl(MAT, EST, TEND, "Média por unidade de tempo"),
         cl(MAT, EST, DADOS, "Leitura de tabela")],
        prof("160",
             "calcular a média anual de lucro a partir de valores acumulados e compará-las.",
             "as divisões são exatas e a tabela é curta.",
             "o aluno precisa dividir pelo tempo e não escolher pelo maior lucro acumulado (H) — e as divisões por 1,5 e 2,5 pedem atenção.",
             "A H25 pede resolver problema com dados apresentados em tabelas ou gráficos: o aluno usa os dados da tabela para calcular e comparar médias."),
        "Dê à turma dados de dois atletas (pontos totais e número de jogos) e peça que decidam quem tem melhor média por jogo.",
        "Investidores comparam empresas por indicadores como o lucro anual, divulgados em balanços.",
        recsp("160"),
        fontes("160")),
    "161": mc(
        "Deseja-se postar cartas não comerciais: **duas de 100 g, três de 200 g e uma de 350 g**. Um gráfico em degraus mostra o custo de envio por massa (Correios, 2012): de mais de 50 g até 100 g custa R$ 1,70; de mais de 150 g até 200 g, R$ 2,65; de mais de 300 g até 350 g, R$ 4,00 (o degrau seguinte de cada faixa custa R$ 2,15, R$ 3,10 e R$ 4,45, respectivamente). Cada degrau tem uma bolinha aberta no início (valor não incluído) e uma fechada no fim (valor incluído).\n\nQual é o valor total gasto para postar essas cartas?",
        "Lendo o gráfico (cada degrau inclui a massa do seu final):\n\n- carta de 100 g: R$ 1,70 → duas: 3,40;\n- carta de 200 g: R$ 2,65 → três: 7,95;\n- carta de 350 g: R$ 4,00.\n\nTotal: 3,40 + 7,95 + 4,00 = **R$ 15,35**. Resposta **D**.",
        {"A": "Soma o custo de uma carta de cada massa (1,70 + 2,65 + 4,00 = 8,35), esquecendo as quantidades.",
         "B": SEMORIGEM,
         "C": SEMORIGEM,
         "E": "Usa o degrau seguinte em cada massa (2,15; 3,10; 4,45): 2 × 2,15 + 3 × 3,10 + 4,45 = 18,05. No gráfico, 100 g, 200 g e 350 g ficam no final do degrau anterior."},
        "No gráfico, a massa de 100 g está no fim de qual degrau? Quantas cartas de cada massa serão enviadas?",
        recs("161"),
        [cl(MAT, ALG, "gráficos e funções", "Gráfico em degraus (função definida por partes)"),
         cl(MAT, EST, DADOS, "Leitura de gráfico de custo")],
        prof("161",
             "ler um gráfico em degraus e calcular um custo total.",
             "as quantidades de cartas são poucas e os valores estão marcados no eixo.",
             "o aluno precisa identificar em qual degrau caem as massas exatas dos limites (100, 200 e 350 g); quem pega o degrau de cima marca E.",
             "A H25 pede resolver problema com dados apresentados em tabelas ou gráficos: o aluno lê o preço no gráfico e calcula o total."),
        "Use a tabela de preços de um serviço por faixa (entrega, estacionamento, ingresso por idade) e peça que os alunos montem o gráfico em degraus.",
        "Os preços de envio de cartas e encomendas pelos Correios variam por faixas de massa, como no gráfico da questão.",
        recsp("161"),
        fontes("161")),
    "162": mc(
        "Num levantamento dos **200 hotéis** de uma cidade, anotou-se o valor da diária de um quarto de casal: A = R$ 200, B = R$ 300, C = R$ 400 e D = R$ 600. Um gráfico de setores mostra a porcentagem de hotéis em cada valor: A 25%, B 25%, C 40% e D 10%.\n\nQual é o **valor mediano** da diária, em reais?",
        "**Número de hotéis em cada valor:** A: 25% de 200 = 50; B: 50; C: 40% de 200 = 80; D: 20.\n\nEm ordem crescente: posições 1 a 50 → R$ 200; 51 a 100 → R$ 300; 101 a 180 → R$ 400; 181 a 200 → R$ 600.\n\nCom 200 valores (número par), o valor mediano é a média dos dois do meio, o **100º** e o **101º**: (300 + 400) ÷ 2 = **R$ 350,00**. Resposta **C**.",
        {"A": "300 é só o 100º valor; com quantidade par de dados, é preciso tirar a média entre o 100º e o 101º.",
         "B": "345 é a média ponderada das diárias (0,25 × 200 + 0,25 × 300 + 0,40 × 400 + 0,10 × 600), e não o valor central.",
         "D": "375 é a média simples dos quatro valores de diária ((200 + 300 + 400 + 600) ÷ 4), sem considerar quantos hotéis há em cada um.",
         "E": "400 é a diária mais frequente (a moda) e também o 101º valor; falta a média com o 100º."},
        "Coloque os 200 valores em ordem. Quais são os dois do meio? Quantos hotéis cobram R$ 200 e R$ 300 juntos?",
        recs("162"),
        [cl(MAT, EST, TEND, "Valor mediano em dados agrupados"),
         cl(MAT, EST, DADOS, "Gráfico de setores")],
        prof("162",
             "calcular o valor mediano de dados apresentados em um gráfico de setores.",
             "as porcentagens são redondas e o total de hotéis é 200.",
             "o aluno precisa converter porcentagens em quantidades, ordenar e, com número par de dados, tirar a média dos dois centrais; as alternativas B, D e E trazem a média ponderada, a média simples e a moda.",
             "A H27 pede calcular medidas de tendência central ou de dispersão de um conjunto de dados expressos em uma tabela de frequências ou gráficos: o aluno calcula o valor mediano a partir do gráfico de setores."),
        "Peça que os alunos organizem em fila as idades de 10 colegas e encontrem o valor central; depois comparem com a média e a moda.",
        "O valor central de um conjunto de preços sofre menos influência de valores muito altos do que a média, por isso é usado em pesquisas de preços.",
        recsp("162"),
        fontes("162")),
    "163": mc(
        "Uma loja remarcou os preços **20% abaixo** do preço original. No caixa, quem tem o **cartão fidelidade** ganha um desconto adicional de **10% sobre o valor total** da compra.\n\nUm cliente quer um produto que custava **R$ 50,00** antes da remarcação e não tem o cartão. Se tivesse o cartão, qual seria a economia adicional, em reais?",
        "**Preço remarcado:** 50 − 20% de 50 = 50 − 10 = **R$ 40,00** (é o que ele paga sem cartão).\n\n**Desconto do cartão:** 10% **sobre o valor da compra** (R$ 40) = **R$ 4,00**. Resposta **E**.",
        {"A": "Soma os descontos (20% + 10% = 30%) e calcula sobre o preço original: 30% de 50 = 15.",
         "B": "14 é a economia total com o cartão em relação ao preço original (50 − 36); a pergunta é só a economia adicional do cartão.",
         "C": "10 é o desconto da remarcação (20% de 50), que o cliente já tem sem o cartão.",
         "D": "Calcula os 10% sobre o preço original (50), e não sobre o preço remarcado (40)."},
        "Quanto o cliente paga sem o cartão? Os 10% do cartão são calculados sobre qual valor?",
        recs("163"),
        [cl(MAT, NUM, PORC, "Descontos sucessivos"),
         cl(MAT, NUM, DEP, "Variação percentual de preço")],
        prof("163",
             "calcular descontos sucessivos e identificar a base de cálculo de cada um.",
             "os valores são redondos (50 → 40 → 36).",
             "o aluno precisa perceber que o segundo desconto incide sobre o preço já remarcado e que a pergunta é só a economia adicional; cada confusão leva a um distrator.",
             "A H17 pede analisar informações envolvendo a variação de grandezas como recurso para a construção de argumentação: o aluno analisa os descontos para calcular a vantagem do cartão."),
        "Mostre anúncios reais de \"desconto de 20% + 10%\" e peça que os alunos calculem o desconto total e verifiquem se é 30%.",
        "Lojas costumam combinar promoções e descontos de cartões de fidelidade; o desconto total nunca é a simples soma das porcentagens.",
        recsp("163"),
        fontes("163")),
    "164": mc(
        "Um programa de edição de imagens vai construir uma nova figura a partir de uma original, com **simetria em relação ao ponto O**. A figura original é um quadrado que fica acima e à esquerda de O (O é o canto inferior direito do quadrado); a metade de cima do quadrado é dividida por uma diagonal em um triângulo escuro (embaixo, à esquerda) e um triângulo cinza (em cima, à direita).\n\nAs alternativas mostram a original junto com uma cópia em posições diferentes: ao lado e girada um quarto de volta (A), à direita e abaixo sem passar pelo outro lado de O (B), espelhada ao lado (C) e abaixo e à direita de O, com duas pinturas diferentes (D e E).\n\nQual imagem representa a nova figura?",
        "Simetria em relação a um ponto (simetria central) equivale a **girar a figura meia-volta (180°)** em torno de O: cada ponto vai para o lado oposto de O, à mesma distância.\n\n- A original está **acima e à esquerda** de O; a cópia fica **abaixo e à direita** de O. Ficam D e E.\n- No giro de 180°, a faixa pintada, que estava em cima, vai para **baixo**; o triângulo escuro, que estava embaixo à esquerda, vai para **cima à direita**; o cinza vai para **baixo à esquerda**.\n\nSó a figura **E** mostra isso. Resposta **E**.",
        {"A": "A cópia foi girada só um quarto de volta (90°) e colocada ao lado; a simetria central é um giro de meia-volta.",
         "B": "A cópia está à direita e abaixo, mas encostada ao lado da original, e não do outro lado do ponto O.",
         "C": "A cópia é um espelhamento em relação a uma reta vertical, e não um giro em torno do ponto O.",
         "D": "A posição está certa, mas a pintura foi espelhada (reflexão numa reta horizontal): o triângulo escuro deveria ficar em cima, à direita."},
        "Imagine um alfinete no ponto O e gire a figura meia-volta. Para onde vai a faixa pintada? E o triângulo escuro?",
        recs("164"),
        [cl(MAT, GEO, "simetrias de figuras planas ou espaciais", "Simetria central (rotação de 180°)"),
         cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Posição e orientação de figuras")],
        prof("164",
             "reconhecer a simetria em relação a um ponto como uma rotação de 180°.",
             "a posição da cópia (do outro lado de O) elimina três alternativas.",
             "D e E diferem só na pintura; o aluno precisa distinguir a simetria central (giro) da reflexão numa reta (espelho).",
             "A H7 pede identificar características de figuras planas ou espaciais: o aluno identifica a figura obtida por simetria central."),
        "Peça que os alunos recortem uma figura em papel, prendam um alfinete num canto e girem meia-volta para desenhar a figura simétrica.",
        "Programas de edição de imagens têm ferramentas de girar e espelhar que aplicam exatamente essas transformações geométricas.",
        recsp("164"),
        fontes("164")),
    "165": mc(
        "Um artesão tem pedras de **três cores**: vermelhas, azuis e verdes. Ele faz joias num molde de **losango não quadrado**, com pedras nos vértices A, B, C e D, de modo que **dois vértices consecutivos tenham sempre cores diferentes**. Na figura, A e C são os vértices das pontas da diagonal maior (em cima e embaixo) e B e D os da diagonal menor (dos lados).\n\nQuantas joias diferentes, nesse formato, o artesão poderá obter?",
        "Duas pinturas que se tornam iguais quando a joia é **virada ou girada** são a **mesma joia**. Como o losango não é quadrado, as pontas da diagonal maior (A e C) nunca trocam de lugar com as da diagonal menor (B e D). Separando em casos:\n\n- **A = C e B = D:** cor de A e C (3) × cor de B e D (2) = **6** joias.\n- **A = C e B ≠ D:** cor de A e C (3); B e D ficam com as outras duas cores. Trocar B com D é só virar a joia, então dá **3** joias.\n- **B = D e A ≠ C:** pelo mesmo raciocínio, **3** joias.\n- A ≠ C e B ≠ D é impossível com três cores: B precisa ser diferente de A e de C, então só sobra uma cor para B e para D.\n\nTotal: 6 + 3 + 3 = **12**. Resposta **B**.",
        {"A": "6 conta só as joias com A = C e B = D.",
         "C": "18 conta as pinturas como se a joia tivesse posição fixa; parte delas são a mesma joia virada ou girada.",
         "D": "Escolhe A (3), B (2), C (2) e D (2) sem exigir que D seja diferente de A: 3 × 2 × 2 × 2 = 24.",
         "E": SEMORIGEM},
        "Pinte uma joia e depois gire-a meia-volta ou vire-a: ela continua sendo a mesma joia? Separe os casos em que A e C têm a mesma cor ou não.",
        recs("165"),
        [cl(MAT, NUM, "princípios de contagem", "Contagem com restrições e simetrias"),
         cl(MAT, GEO, "simetrias de figuras planas ou espaciais", "Simetrias do losango")],
        prof("165",
             "contar configurações com restrição de vizinhança, considerando iguais as que coincidem por simetria.",
             "há só três cores e quatro vértices, o que permite separar os casos à mão.",
             "o aluno precisa perceber que pinturas que coincidem ao girar ou virar o losango formam a mesma joia; quem conta posições fixas chega a 18 (alternativa C).",
             "A H2 pede identificar padrões numéricos ou princípios de contagem: o aluno organiza a contagem em casos e elimina as repetições."),
        "Dê aos alunos losangos de papel e lápis de três cores para pintarem todas as joias possíveis e depois agruparem as que são iguais ao girar ou virar.",
        "Problemas de colorir mapas, em que regiões vizinhas recebem cores diferentes, são um tema clássico da matemática, parecido com o desta questão.",
        recsp("165"),
        fontes("165")),
}

salvar(PROVA, F)
