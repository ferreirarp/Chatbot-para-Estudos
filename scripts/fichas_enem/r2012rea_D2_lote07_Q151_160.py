#!/usr/bin/env python3
"""ENEM 2012, 2ª aplicação, 2º dia (caderno 6): fichas das questões 151 a 160 (Matemática), menos a Q157 e a Q158.

Q157 e Q158 ficam sem ficha até a correção decidir o gabarito (pedido 9 em docs/status/correcao.md): o gabarito
oficial dá A na Q157 e D na Q158, mas a leitura do gráfico dá D (a bola passa por 35 m quatro vezes) e a conta das
áreas dá A (Alan), como as páginas do Descomplica. Mesmo caso da Q146/Q147 (pedido 8): par vizinho trocado.
"""
from base import cl, mc, salvar
from r2012rea_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 26/12/2026 (finais da lista docs/status/listas/descomplica_2012rea_D2.txt).
# Em 151-156 e 160, a frase "A resposta correta da questão N ... (caderno cinza) é a alternativa X" traz o número da
# questão e a letra do gabarito oficial (C B D A C C . . . C).
# 159: a página do Descomplica indica A (R$ 21,60, que é o custo só da área lateral); a conta com o fundo dá B, o
# gabarito oficial. Por isso a página fica fora dos recursos, e a ficha diz que a resposta foi refeita.
registrar("151", "segundo-dia/alguns-paises-tem-regulamentos-que-obrigam-misturar-5-10-ou-20-de-etanol-com-gasolina/")
registrar("152", "segundo-dia/o-apresentador-de-um-programa-de-auditorio-propos-aos-participantes-de-uma-competicao-seguinte/")
registrar("153", "segundo-dia/um-jornaleiro-ira-receber-21-revistas-cada-uma-tera-um-carrinho-na-escala-de-143-tamanho-real/")
registrar("154", "segundo-dia/em-um-terreno-deseja-se-instalar-uma-piscina-com-formato-de-um-bloco-retangular/")
registrar("155", "segundo-dia/o-indice-de-desenvolvimento-humano-idh-mede-qualidade-de-vida-dos-paises-para-alem-dos-indicador/")
registrar("156", "segundo-dia/vitor-deseja-revestir-uma-sala-retangular-de-dimensoes-3-m-x-4-m-usando-um-tipo-de-peca-de-ceramica/")
registrar("159", sem_letra=True)
registrar("160", "segundo-dia/durante-seu-treinamento-um-atleta-percorre-metade-de-uma-pista-circular-de-raio-r-conforme-figura/")

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
ALG = "Conhecimentos algébricos"
EST = "Conhecimentos de estatística e probabilidade"
OPER = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
RAZ = "razões e proporções"
PORC = "porcentagem e juros"
DEP = "relações de dependência entre grandezas"
DADOS = "representação e análise de dados"
FIG = "características das figuras geométricas planas e espaciais"
ESC = "grandezas, unidades de medida e escalas"
VOL = "comprimentos, áreas e volumes"
FUNC = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"
SEM_CONTA = "Não identificamos a conta que leva a esse valor com os dados do enunciado."

F = {
    "151": mc(
        "Segundo o portal G1, em agosto de 2011 o governo reduziu a mistura de etanol na gasolina de 25% para 20%: os postos não puderam mais vender o tipo E25 (25% de etanol e 75% de gasolina), só o E20 (20% de etanol e 80% de gasolina). Uma distribuidora tinha **40 mil litros de E25** em estoque.\n\nA pergunta: quantos litros de gasolina precisam ser adicionados para obter uma mistura E20?\n\nA) 32 000\nB) 16 000\nC) 10 000\nD) 8 000\nE) 2 000",
        "Só se acrescenta gasolina, então a quantidade de **etanol não muda**:\n\n- Etanol no tanque: 25% de 40 000 = **10 000 L**.\n- Na mistura E20, esses 10 000 L devem ser 20% do total: total = 10 000 ÷ 0,20 = **50 000 L**.\n- Gasolina a acrescentar: 50 000 − 40 000 = **10 000 L**.\n\nResposta **C**.\n\nConferindo: 10 000 L de etanol em 50 000 L de mistura é 20%.",
        {"A": "É 80% de 40 000; a pergunta é quanto acrescentar, e não quanto de gasolina a mistura deve ter.",
         "B": SEM_CONTA,
         "D": "É 20% de 40 000; tomar 20% do volume atual não mantém o etanol fixo.",
         "E": "Resulta de tomar a diferença de 5% (25% − 20%) sobre 40 000 litros; acrescentar 2 000 L deixaria cerca de 23,8% de etanol."},
        "Ao acrescentar gasolina, a quantidade de etanol muda? Quanto etanol há nos 40 mil litros?",
        recs("151"),
        [cl(MAT, NUM, PORC, "Mistura e porcentagem"),
         cl(MAT, NUM, RAZ, "Proporção de etanol na mistura")],
        prof("151",
             "calcular quanto de gasolina acrescentar para mudar a porcentagem de etanol de 25% para 20%.",
             "os números são redondos (40 mil litros, 25% e 20%).",
             "o aluno precisa perceber que o etanol fica fixo e que o total muda; D e E saem de aplicar as porcentagens sobre os 40 mil litros.",
             "A H5 pede avaliar propostas de intervenção na realidade utilizando conhecimentos numéricos; aqui o passo decisivo é usar a quantidade fixa de etanol para achar o novo total exigido pela regra do governo."),
        "Faça com a turma uma mistura de suco: 1 copo de suco concentrado em 4 copos de mistura. Pergunte quanta água acrescentar para o suco ficar com 20% de concentrado.",
        "Em 2025, o Brasil passou a exigir 30% de etanol na gasolina comum (E30).",
        recsp("151"),
        fontes("151")),
    "152": mc(
        "Num programa de auditório, cada participante recolhe moedas durante 10 minutos. A pontuação é o número de moedas menos uma porcentagem **igual ao número de moedas**. Por exemplo, com 60 moedas: 60 − 36 (60% de 60) = 24.\n\nA pergunta: qual é o limite máximo de pontos que um competidor pode alcançar?\n\nA) 0\nB) 25\nC) 50\nD) 75\nE) 100",
        "Com **n** moedas, a pontuação é n − n% de n:\n\nP = n − n × n/100 = n − n²/100\n\nÉ uma função do 2º grau com a concavidade para baixo, que vale zero em n = 0 e em n = 100. O máximo fica no meio, em **n = 50**:\n\nP = 50 − 2 500/100 = 50 − 25 = **25** pontos. Resposta **B**.\n\nConferindo: com 40 moedas, 40 − 16 = 24; com 60, 24; com 50, 25.",
        {"A": "É a pontuação de quem recolhe 100 moedas (100 − 100), ou nenhuma; não é o máximo.",
         "C": "É o número de moedas que dá a maior pontuação, e não a pontuação.",
         "D": SEM_CONTA,
         "E": "É o número de moedas em que a pontuação volta a zero."},
        "Calcule a pontuação para 40, 50 e 60 moedas. Qual é a maior? Depois escreva a pontuação como uma função de n.",
        recs("152"),
        [cl(MAT, ALG, FUNC, "Máximo de uma função do 2º grau"),
         cl(MAT, NUM, PORC, "Porcentagem variável")],
        prof("152",
             "modelar a pontuação como função do 2º grau e achar o seu valor máximo.",
             "o exemplo de 60 moedas mostra como calcular; testar alguns valores já sugere o máximo.",
             "o aluno precisa montar P = n − n²/100 e distinguir o número de moedas (C) da pontuação máxima.",
             "A H21 pede resolver situação-problema cuja modelagem envolva conhecimentos algébricos; aqui o passo decisivo é escrever a pontuação como função de n e achar o vértice."),
        "Peça que os alunos montem uma tabela de pontuação para 0, 10, 20, ..., 100 moedas e desenhem o gráfico. Onde fica o ponto mais alto?",
        "Funções do 2º grau aparecem em muitos cálculos de máximo, como o preço que dá o maior lucro a uma loja.",
        recsp("152"),
        fontes("152")),
    "153": mc(
        "Um jornaleiro vai receber 21 revistas, cada uma com um carrinho na escala **1:43**, em caixinha à parte. A figura mostra o carrinho visto de cima dentro da caixa, com folga de **0,5 cm** em cada um dos quatro lados. Os carros reais medem **387 cm** de comprimento por **172 cm** de largura. As caixas vão em três prateleiras de **95 cm** de comprimento por **7 cm** de largura, inteiramente dentro delas.\n\nA pergunta: quantos carrinhos, no máximo, cabem em cada prateleira?\n\nA) 2\nB) 3\nC) 7\nD) 9\nE) 10",
        "Medidas do carrinho na escala 1:43:\n\n- comprimento: 387 ÷ 43 = **9 cm**;\n- largura: 172 ÷ 43 = **4 cm**.\n\nCom 0,5 cm de folga em cada lado, a caixa mede 9 + 1 = **10 cm** por 4 + 1 = **5 cm**.\n\nA prateleira tem 7 cm de largura: cabe a caixa com os 5 cm na largura (os 10 cm não cabem). Então as caixas ficam em fila, cada uma ocupando 10 cm do comprimento: 95 ÷ 10 = 9,5, ou seja, **9 caixas**. Resposta **D**.",
        {"A": SEM_CONTA,
         "B": SEM_CONTA,
         "C": "É 21 ÷ 3, as revistas divididas igualmente entre as prateleiras; a pergunta é quantas cabem, no máximo.",
         "E": "Resulta de esquecer a folga: 95 ÷ 9 ≈ 10,5. Com a folga, cada caixa tem 10 cm."},
        "Primeiro ache as medidas do carrinho (divida por 43). Depois some a folga dos dois lados.",
        recs("153"),
        [cl(MAT, GEO, ESC, "Escala 1:43"),
         cl(MAT, GEO, VOL, "Comprimentos e encaixe em prateleira")],
        prof("153",
             "usar a escala para achar as medidas da caixa e calcular quantas cabem na prateleira.",
             "387 e 172 são múltiplos exatos de 43.",
             "o aluno precisa somar a folga dos dois lados (1 cm em cada medida) e ver que só uma posição da caixa cabe na largura de 7 cm.",
             "A H11 pede utilizar a noção de escalas na leitura de representação de situação do cotidiano; aqui o passo decisivo é converter as medidas reais para as da miniatura antes de pensar no encaixe."),
        "Leve miniaturas de carros (ou fotos com as medidas) e peça que os alunos calculem as medidas reais a partir da escala da caixa.",
        "Miniaturas de carros nas escalas 1:43 e 1:64 são muito procuradas por colecionadores.",
        recsp("153"),
        fontes("153")),
    "154": mc(
        "Uma piscina em forma de bloco retangular terá 1 m de altura e base de 20 m × 10 m. As faces laterais e o fundo receberão impermeabilizante, na razão de **1 L por m²**. O fornecedor A vende latas de 10 L por R$ 100,00; o B, latas de 15 L por R$ 145,00.\n\nA pergunta: quantas latas comprar, e de qual fornecedor, para ter o menor custo?\n\nA) Fabricante A, 26 latas\nB) Fabricante A, 46 latas\nC) Fabricante B, 17 latas\nD) Fabricante B, 18 latas\nE) Fabricante B, 31 latas",
        "Área a impermeabilizar (fundo e quatro laterais; a piscina não tem tampa):\n\n- fundo: 20 × 10 = 200 m²;\n- laterais: 2 × (20 × 1) + 2 × (10 × 1) = 40 + 20 = 60 m²;\n- total: **260 m²**, ou seja, **260 L**.\n\nCusto em cada fornecedor:\n\n- A: 260 ÷ 10 = **26 latas** × R$ 100 = **R$ 2 600**.\n- B: 260 ÷ 15 ≈ 17,3, então são precisas **18 latas** × R$ 145 = **R$ 2 610**.\n\nO menor custo é com o fornecedor A, 26 latas. Resposta **A**.",
        {"B": "Resulta de contar o fundo duas vezes, como se a piscina tivesse tampa (460 L).",
         "C": "17 latas de 15 L dão 255 L, menos que os 260 L necessários.",
         "D": "18 latas do fornecedor B bastam, mas custam R$ 2 610, R$ 10 a mais que as 26 latas do A.",
         "E": "Resulta de contar o fundo duas vezes (460 L ÷ 15 ≈ 30,7, ou 31 latas)."},
        "Quais faces da piscina recebem o produto? Some as áreas e compare o custo dos dois fornecedores.",
        recs("154"),
        [cl(MAT, GEO, VOL, "Área do fundo e das laterais de um bloco"),
         cl(MAT, NUM, OPER, "Comparação de custos")],
        prof("154",
             "calcular a área a impermeabilizar e comparar o custo nos dois fornecedores.",
             "a altura de 1 m simplifica as áreas laterais.",
             "a diferença de custo é pequena (R$ 10), e B exige arredondar para cima (17,3 → 18 latas); quem esquece isso marca C.",
             "A H14 pede avaliar proposta de intervenção na realidade utilizando conhecimentos geométricos relacionados a grandezas e medidas; aqui o passo decisivo é calcular a área certa (sem tampa) e comparar as duas propostas de compra."),
        "Peça que os alunos calculem quanta tinta é necessária para pintar as paredes da sala de aula (sem o teto e descontando a porta) e comparem preços de latas de tamanhos diferentes.",
        "Cada metro cúbico tem 1 000 litros: cheia, a piscina da questão teria 200 mil litros de água.",
        recsp("154"),
        fontes("154")),
    "155": mc(
        "Segundo o jornal O Globo (2011), o Índice de Desenvolvimento Humano (IDH), que mede a qualidade de vida além dos indicadores econômicos, cresceu no Brasil: **0,600 em 1990**, **0,665 em 2000** e **0,715 em 2010**. Quanto mais perto de 1,00, maior o desenvolvimento.\n\nA pergunta: o que se constata sobre o IDH brasileiro de 1990 a 2010?\n\nA) diminuiu com variações decenais crescentes.\nB) diminuiu em proporção direta com o tempo.\nC) aumentou com variações decenais decrescentes.\nD) aumentou em proporção direta com o tempo.\nE) aumentou em proporção inversa com o tempo.",
        "O IDH subiu nas duas décadas. Variação em cada década:\n\n- 1990 → 2000: 0,665 − 0,600 = **0,065**\n- 2000 → 2010: 0,715 − 0,665 = **0,050**\n\nO índice **aumentou**, mas a segunda variação foi menor que a primeira: as variações decenais são **decrescentes**. Resposta **C**.",
        {"A": "O IDH aumentou (0,600 → 0,665 → 0,715), e não diminuiu.",
         "B": "O IDH aumentou, e não diminuiu.",
         "D": "Se fosse proporcional ao tempo, as duas décadas teriam a mesma variação; foram 0,065 e 0,050.",
         "E": "Proporção inversa faria o índice diminuir quando o tempo aumenta; e as variações não seguem essa regra."},
        "Calcule quanto o IDH subiu de 1990 para 2000 e de 2000 para 2010. A subida foi igual?",
        recs("155"),
        [cl(MAT, NUM, DEP, "Variação de uma grandeza no tempo"),
         cl(MAT, EST, DADOS, "Comparação de dados")],
        prof("155",
             "comparar as variações do IDH em cada década.",
             "são só três valores, e o aumento é evidente.",
             "o aluno precisa calcular as variações para ver que diminuem; D atrai quem só vê que o índice sobe.",
             "A H15 pede identificar a relação de dependência entre grandezas; aqui o passo decisivo é ver como o IDH depende do tempo, comparando as variações de cada década."),
        "Peça que os alunos marquem os três pontos num gráfico e liguem: a linha fica mais inclinada na primeira ou na segunda década?",
        "O IDH foi criado em 1990 pelo Programa das Nações Unidas para o Desenvolvimento (PNUD).",
        recsp("155"),
        fontes("155")),
    "156": mc(
        "Vítor quer revestir uma sala retangular de **3 m × 4 m** com peças de cerâmica. Ele escolheu cinco tipos:\n\n- Tipo I: quadrados de 0,5 m de lado.\n- Tipo II: triângulos equiláteros de 0,5 m de lado.\n- Tipo III: retângulos de 0,5 m × 0,6 m.\n- Tipo IV: triângulos retângulos isósceles com catetos de 0,5 m.\n- Tipo V: quadrados de 0,6 m de lado.\n\nO mestre de obras recomendou o tipo que usasse o **menor número de peças**, sem sobreposições nem cortes.\n\nA pergunta: qual tipo ele recomendou?\n\nA) Tipo I\nB) Tipo II\nC) Tipo III\nD) Tipo IV\nE) Tipo V",
        "Para não haver cortes, os lados das peças precisam caber um número exato de vezes nos lados da sala.\n\n- Tipo I: 3 ÷ 0,5 = 6 e 4 ÷ 0,5 = 8 → 6 × 8 = **48 peças**.\n- Tipo II: triângulos equiláteros não formam os cantos retos da sala sem cortes.\n- Tipo III: com o lado de 0,6 m ao longo dos 3 m e o de 0,5 m ao longo dos 4 m, 3 ÷ 0,6 = 5 e 4 ÷ 0,5 = 8 → 5 × 8 = **40 peças**. (Na outra posição, 4 ÷ 0,6 não é exato.)\n- Tipo IV: dois triângulos formam um quadrado de 0,5 m → 2 × 48 = **96 peças**.\n- Tipo V: 4 ÷ 0,6 ≈ 6,67, não é exato; precisaria cortar.\n\nO tipo com menos peças, sem cortes, é o **III**. Resposta **C**.",
        {"A": "Cobre a sala sem cortes, mas usa 48 peças, mais que as 40 do tipo III.",
         "B": "Triângulos equiláteros não completam os cantos retos da sala sem cortar peças.",
         "D": "Cobre a sala sem cortes, mas usa 96 peças.",
         "E": "É a peça maior, mas 4 m não é múltiplo de 0,6 m; seria preciso cortar."},
        "Para cada peça, veja se os lados cabem um número exato de vezes em 3 m e em 4 m. Depois conte as peças.",
        recs("156"),
        [cl(MAT, GEO, FIG, "Pavimentação com figuras planas"),
         cl(MAT, GEO, VOL, "Área e número de peças")],
        prof("156",
             "escolher a peça que cobre a sala sem cortes e com o menor número de peças.",
             "as medidas das peças e da sala são simples.",
             "o aluno precisa testar as duas posições do retângulo do tipo III e perceber que a peça maior (V) não serve.",
             "A H9 pede utilizar conhecimentos geométricos de espaço e forma na seleção de argumentos propostos como solução de problemas do cotidiano; aqui o passo decisivo é verificar o encaixe das medidas e a forma das peças antes de contar."),
        "Dê aos alunos papel quadriculado e peça que desenhem a sala em escala e testem o encaixe de cada tipo de peça.",
        "Peças hexagonais, como os favos de mel das abelhas, também cobrem o chão sem deixar espaços.",
        recsp("156"),
        fontes("156")),
    "159": mc(
        "Uma prefeitura tem lixeiras cilíndricas **sem tampa**, com raio de 10 cm e altura de 50 cm. Só comprará novas lixeiras se a capacidade de cada uma for **pelo menos 10 vezes** a atual e o custo unitário **não passar de R$ 20,00**. O custo é proporcional à área total: **R$ 0,20 para cada 100 cm²**. A empresa propõe raio **triplo** (30 cm) e altura **10 cm maior** (60 cm). Use π = 3.\n\nA pergunta: por que o orçamento é rejeitado?\n\nA) o custo de cada lixeira ficou em R$ 21,60.\nB) o custo de cada lixeira ficou em R$ 27,00.\nC) o custo de cada lixeira ficou em R$ 32,40.\nD) a capacidade de cada lixeira ficou 3 vezes maior.\nE) capacidade de cada lixeira ficou 9 vezes maior.",
        "Primeiro, a capacidade (volume = π r² h):\n\n- atual: 3 × 10² × 50 = 15 000 cm³;\n- nova: 3 × 30² × 60 = 162 000 cm³, ou seja, **10,8 vezes** maior. A capacidade atende.\n\nAgora, o custo. A lixeira não tem tampa, então a área total é o fundo mais a lateral:\n\n- fundo: π r² = 3 × 900 = 2 700 cm²;\n- lateral: 2 π r h = 2 × 3 × 30 × 60 = 10 800 cm²;\n- total: **13 500 cm²**.\n\nCusto: 13 500 ÷ 100 × 0,20 = **R$ 27,00**, acima de R$ 20,00. Resposta **B**.",
        {"A": "É o custo só da lateral (10 800 cm²); falta o fundo da lixeira.",
         "C": "É o custo com fundo e tampa (16 200 cm²); a lixeira não tem tampa.",
         "D": "Triplicar o raio não triplica o volume; com a altura nova, a capacidade fica 10,8 vezes maior.",
         "E": "Seria o efeito só do raio triplicado (3² = 9); com a altura de 60 cm, a capacidade fica 10,8 vezes maior, o que atende à exigência."},
        "A lixeira tem tampa? Quais partes entram na área: o fundo, a lateral, ou os dois?",
        recs("159"),
        [cl(MAT, GEO, VOL, "Área e volume do cilindro"),
         cl(MAT, NUM, RAZ, "Custo proporcional à área")],
        prof("159",
             "calcular o volume e a área total de um cilindro sem tampa e conferir as duas condições da prefeitura.",
             "o enunciado dá π = 3 e as medidas novas de forma clara.",
             "o aluno precisa conferir as duas condições (a capacidade atende, o custo não) e lembrar que a lixeira não tem tampa; A e C saem de contar a área errada.",
             "A H13 pede avaliar o resultado de uma medição na construção de um argumento consistente; aqui o passo decisivo é calcular a área certa para justificar por que o orçamento não atende.",
             extra=("A página do Descomplica desta questão indica a alternativa A (R$ 21,60, que é o custo só da área "
                    "lateral); por isso ela não está nos recursos.")),
        "Peça que os alunos montem um cilindro sem tampa com papel e calculem a área do papel usado.",
        "Na coleta seletiva, as cores das lixeiras indicam o material: azul para papel, vermelho para plástico, verde para vidro e amarelo para metal.",
        recsp("159"),
        fontes("159")),
    "160": mc(
        "Um atleta percorre metade de uma pista circular de raio R. A figura mostra a semicircunferência com a largada **L** e a chegada **C** nas pontas do diâmetro LC, o centro **F** no meio (LF = FC = R) e o atleta **A** sobre a curva. Os segmentos LA e AC (tracejados) são perpendiculares em qualquer posição. O ângulo **θ** é o ângulo entre AF e FC, no centro F.\n\nA pergunta: quanto mede θ quando o segmento AC mede R?\n\nA) 15 graus\nB) 30 graus\nC) 60 graus\nD) 90 graus\nE) 120 graus",
        "Olhe o triângulo **AFC**:\n\n- FA = R (raio, pois A está na circunferência);\n- FC = R (raio);\n- AC = R (dado do problema).\n\nOs três lados medem R: o triângulo é **equilátero**, e todos os seus ângulos medem **60°**. O ângulo θ, em F, mede **60 graus**. Resposta **C**.",
        {"A": SEM_CONTA,
         "B": "É o ângulo em L (ângulo ALC), e não o ângulo θ em F.",
         "D": "É o ângulo em A entre LA e AC, que é sempre reto; θ é o ângulo no centro.",
         "E": "É o ângulo LFA, ao lado de θ (180° − 60°), e não o ângulo entre AF e FC."},
        "Quanto medem FA e FC? Se AC também mede R, que tipo de triângulo é AFC?",
        recs("160"),
        [cl(MAT, GEO, "circunferências", "Raios e triângulo inscrito"),
         cl(MAT, GEO, "ângulos", "Triângulo equilátero")],
        prof("160",
             "reconhecer que o triângulo AFC é equilátero quando AC = R.",
             "a figura marca R nos dois raios do diâmetro.",
             "o enunciado traz informações que não são necessárias (LA perpendicular a AC), e B, D e E são outros ângulos da mesma figura.",
             "A H6 pede interpretar a localização e a movimentação de pessoas/objetos no espaço tridimensional e sua representação no espaço bidimensional; aqui o passo decisivo é localizar o atleta na figura e ver que AF também é um raio."),
        "Peça que os alunos desenhem com compasso uma semicircunferência, marquem um ponto A tal que AC seja igual ao raio e meçam o ângulo com transferidor.",
        "Todo triângulo com um lado no diâmetro e o outro vértice na circunferência tem um ângulo reto; é uma das ideias atribuídas a Tales de Mileto.",
        recsp("160"),
        fontes("160")),
}

if __name__ == "__main__":
    salvar(PROVA, F)
