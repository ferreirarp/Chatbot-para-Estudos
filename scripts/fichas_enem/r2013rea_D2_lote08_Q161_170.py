#!/usr/bin/env python3
"""ENEM 2013, 2ª aplicação, 2º dia (caderno 6 cinza): fichas das questões 161 a 170 (Matemática).

Figuras conferidas nos blocos do banco: gráfico de setores da epilepsia (161); fichas e as cinco retas numéricas das
alternativas (162); símbolo internacional de acesso (163); gráfico de gastos (164); quadro dos pisos (165); alvo com
quatro círculos e o quadrado ABCD (166); mapa de assentos do avião, ampliado: fileiras 10, 11, 24 e 25 com 2 + 2
poltronas, demais com 3 + 3 (169). Contas dos distratores refeitas nesta sessão.
"""
from base import cl, mc, salvar
from r2013rea_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas nesta sessão (job do firecrawl, 22/12/2026): em todas a letra publicada ("caderno
# cinza") aparece e coincide com o gabarito oficial do banco.
registrar("161", "existem-hoje-no-brasil-cerca-de-2-milhoes-de-pessoas-que-sofrem-de-epilepsia/")
registrar("162", "em-um-jogo-educativo-o-tabuleiro-e-uma-representacao-da-reta-numerica-e-o-jogador-deve-posicionar/")
registrar("163", "o-simbolo-internacional-de-acesso-mostrado-na-figura-anuncia-local-acessivel-para-o-portador/")
registrar("164", "uma-dona-de-casa-vai-ao-supermercado-fazer-compra-mensal-ao-concluir-compra-observa-que-ainda/")
registrar("165", "em-uma-casa-ha-um-espaco-retangular-medindo-4-m-por-6-m-onde-se-pretende-colocar-um-piso-de-cerami/")
registrar("166", "ao-realizar-uma-compra-em-uma-loja-de-departamentos-o-cliente-tem-o-direito-de-participar/")
registrar("167", "o-tipo-mais-comum-de-bebida-encontrado-nos-supermercados-nao-e-o-suco-mas-o-nectar-de-frutas/")
registrar("168", "o-matematico-americano-eduardo-kasner-pediu-ao-filho-que-desse-um-nome-um-numero-muito-grande-que/")
registrar("169", "uma-empresa-aerea-lanca-uma-promocao-de-final-de-semana-para-um-voo-comercial/")
registrar("170", "para-um-principiante-em-corrida-foi-estipulado-o-seguinte-plano-de-treinamento-diario-correr-300-m/")

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
RP = "razões e proporções"
PJ = "porcentagem e juros"
OPS = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
PROB = "noções de probabilidade"
SEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."

F = {
    "161": mc(
        "Gráfico de setores \"A doença em números\" (Veja, 2010): dos 2 milhões de brasileiros com epilepsia, **70%** conseguem se recuperar com medicamentos; **15%** se curam com cirurgia para retirar a porção doente do cérebro; 6% só encontram remissão com eletrodos implantados no cérebro; 9% não conseguem se livrar das crises.\n\nA pergunta: num estado com 400 000 pessoas com epilepsia, quantas se recuperam com medicamentos **ou** se curam com a cirurgia?",
        "1. \"Ou\" junta os dois grupos: 70% + 15% = **85%**.\n2. 85% de 400 000 = 0,85 × 400 000 = **340 000** pessoas. Resposta **E**.",
        {"A": "42 000 é 0,70 × 0,15 × 400 000: multiplica as porcentagens em vez de somar os dois grupos.",
         "B": "60 000 é só o grupo da cirurgia (15%).",
         "C": SEM,
         "D": "280 000 é só o grupo dos medicamentos (70%)."},
        "Quais são as duas fatias que a pergunta pede? Some as porcentagens e depois calcule sobre 400 000.",
        recs("161"),
        [cl(MAT, NUM, PJ, "Soma de porcentagens de grupos separados"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de gráfico de setores")],
        prof("161",
             "somar porcentagens de grupos que não se sobrepõem e aplicar o resultado a outro total.",
             "as porcentagens estão escritas no gráfico, e a conta final é simples.",
             "o aluno precisa notar que o total do estado (400 000) substitui o do país (2 milhões); A atrai quem multiplica as porcentagens.",
             "O comentário publicado pelo Descomplica escreve a conta como (0,7 · 0,15) · 400 000, mas o resultado que ele dá (340 000) corresponde a (0,7 + 0,15) · 400 000."),
        "Peça que os alunos calculem quantas pessoas do estado há em cada fatia do gráfico e confiram se a soma dá 400 000.",
        "Campanhas de informação sobre epilepsia ensinam como agir para ajudar uma pessoa durante uma crise.",
        recsp("161"),
        fontes("161")),
    "162": mc(
        "Num jogo, o tabuleiro é uma reta numérica em que as linhas pontilhadas marcam cada unidade. Clara recebe as fichas X = **√3**, Y = **−1/2**, Z = **3/2** e T = **−2,5**, e precisa posicionar as quatro corretamente para fazer 40 pontos.\n\nA pergunta: qual figura mostra o jogo certo?",
        "1. Escrever todos como decimais: X = √3 ≈ **1,73**; Y = **−0,5**; Z = **1,5**; T = **−2,5**.\n2. Ordem na reta: T (−2,5) < Y (−0,5) < Z (1,5) < X (1,73).\n3. Na alternativa D: T entre −3 e −2, Y logo antes do 0, e Z e X juntos entre 1 e 2, com Z à esquerda de X. Resposta **D**.",
        {"A": "Coloca X em 3; mas √3 ≈ 1,73 fica entre 1 e 2.",
         "B": "Coloca X e Z do lado negativo e T do lado positivo: troca os sinais.",
         "C": "Coloca Y perto de −1,5 e Z perto de 3,5; os valores corretos são −0,5 e 1,5.",
         "E": "Coloca T (−2,5) logo à esquerda do 0, junto de Y; ele deveria estar entre −3 e −2."},
        "Escreva cada ficha como número decimal. Entre quais inteiros fica √3?",
        recs("162"),
        [cl(MAT, NUM, OPS, "Números reais na reta numérica"),
         cl(MAT, NUM, "desigualdades", "Comparação e ordenação de números reais")],
        prof("162",
             "localizar números reais (inteiros, frações, decimais e raízes) na reta numérica.",
             "frações e decimais simples (−1/2, 3/2, −2,5) se convertem rápido.",
             "√3 e 3/2 ficam muito próximos (1,73 e 1,5), e é preciso decidir qual vem primeiro; o aluno também precisa contar as linhas pontilhadas a partir do 0."),
        "Faça o jogo com a turma usando fita crepe no chão como reta numérica e fichas com raízes, frações e decimais.",
        "Jogos educativos digitais também usam a reta numérica para treinar a comparação de números.",
        recsp("162"),
        fontes("162")),
    "163": mc(
        "O símbolo internacional de acesso (figura branca de uma pessoa em cadeira de rodas sobre fundo preto) foi desenhado com elementos geométricos elementares.\n\nA pergunta: que elementos geométricos formam os contornos das partes claras da figura?",
        "Os contornos são **linhas**, não regiões. As partes retas do desenho (tronco, braço, perna) têm começo e fim: são **segmentos de reta**. A roda é uma linha curva aberta, um pedaço de circunferência: um **arco de circunferência**; a cabeça é contornada por uma linha curva fechada. Das alternativas, só a E usa elementos com começo e fim (segmentos) junto com as curvas. Resposta **E**.",
        {"A": "Retas são infinitas, e círculos são regiões (a parte de dentro); o contorno é feito de segmentos e de linhas curvas.",
         "B": "As retas não têm fim, e o desenho tem trechos com começo e fim; além disso, a roda não é uma circunferência completa, e sim um arco.",
         "C": "Os arcos estão certos, mas \"retas\" são infinitas; o desenho usa segmentos.",
         "D": "Coroa circular é uma região (o espaço entre duas circunferências), não um contorno."},
        "Uma reta tem fim? E o contorno da roda é uma circunferência inteira ou só um pedaço dela?",
        recs("163"),
        [cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Reta, segmento, circunferência, círculo e arco"),
         cl(MAT, GEO, "circunferências", "Arco de circunferência")],
        prof("163",
             "distinguir entes geométricos: reta × segmento, circunferência × círculo × arco, contorno × região.",
             "o símbolo é conhecido e as formas são simples.",
             "as alternativas usam termos parecidos; o aluno precisa saber a diferença exata entre reta e segmento, e entre circunferência, círculo e coroa."),
        "Peça que os alunos redesenhem o símbolo com régua e compasso e nomeiem cada traço.",
        "O símbolo internacional de acesso aparece em vagas de estacionamento, banheiros e entradas acessíveis.",
        recsp("163"),
        fontes("163")),
    "164": mc(
        "Depois da compra mensal, sobraram **R$ 88,00** para uma dona de casa. O gráfico mostra a porcentagem do valor reservado gasta em cada tipo de produto: carnes e embutidos **30,2%**; produtos de limpeza **17,5%**; frutas e verduras **12,4%**; massas e enlatados **22,3%**.\n\nA pergunta: qual era o valor total reservado para a compra?",
        "1. Total gasto: 30,2 + 17,5 + 12,4 + 22,3 = **82,4%**.\n2. Sobrou: 100% − 82,4% = **17,6%**, que corresponde a R$ 88,00.\n3. Total: 88 ÷ 0,176 = **R$ 500,00**. Resposta **D**.",
        {"A": "106,80 é 88 ÷ 0,824: trata os R$ 88,00 como se fossem os 82,4% gastos.",
         "B": SEM,
         "C": "412,00 é o valor gasto (500 − 88), não o total reservado.",
         "E": "588,00 é 500 + 88: soma a sobra ao total."},
        "Que porcentagem do dinheiro sobrou? Se essa porcentagem vale R$ 88,00, quanto vale 100%?",
        recs("164"),
        [cl(MAT, NUM, PJ, "Cálculo do todo a partir de uma porcentagem"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de gráfico de colunas")],
        prof("164",
             "encontrar o valor total a partir da porcentagem que sobrou.",
             "as porcentagens estão escritas no gráfico e o resultado dá um número redondo (500).",
             "o aluno precisa perceber que os R$ 88,00 correspondem à parte que sobrou (17,6%), e não ao que foi gasto; A e C atraem quem troca as partes."),
        "Peça que os alunos montem o orçamento de uma compra mensal e representem os gastos num gráfico de colunas.",
        "Aplicativos de controle financeiro mostram os gastos por categoria em gráficos.",
        recsp("164"),
        fontes("164")),
    "165": mc(
        "Um espaço retangular de **4 m × 6 m** vai receber piso de cerâmica. Opções: I, quadrado de 20 cm, R$ 15,00 a peça; II, retângulo de 30 cm × 20 cm, R$ 20,00; III, quadrado de 25 cm, R$ 25,00; IV, retângulo de 16 cm × 25 cm, R$ 20,00; V, quadrado de 40 cm, R$ 60,00.\n\nA pergunta: sem perda de material, qual piso dá o menor custo?",
        "1. Área do espaço: 4 × 6 = 24 m² = **240 000 cm²**.\n2. Custo de cada opção (número de peças × preço):\n- I: 240 000 ÷ 400 = 600 peças × 15 = R$ 9 000.\n- **II: 240 000 ÷ 600 = 400 peças × 20 = R$ 8 000.**\n- III: 240 000 ÷ 625 = 384 peças × 25 = R$ 9 600.\n- IV: 240 000 ÷ 400 = 600 peças × 20 = R$ 12 000.\n- V: 240 000 ÷ 1 600 = 150 peças × 60 = R$ 9 000.\nO menor custo é o do piso II. Resposta **B**.",
        {"A": "O piso I é o mais barato por peça (R$ 15,00), mas custa R$ 9 000 no total, porque cada peça cobre só 400 cm².",
         "C": "O piso III custa R$ 9 600 no total.",
         "D": "O piso IV é o mais caro: R$ 12 000 (peça de 400 cm² por R$ 20,00).",
         "E": "O piso V custa R$ 9 000; a peça grande é cara demais para compensar."},
        "Compare o preço por centímetro quadrado de cada piso: divida o preço da peça pela área dela.",
        recs("165"),
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Área de retângulos e conversão de m² para cm²"),
         cl(MAT, NUM, RP, "Preço por unidade de área")],
        prof("165",
             "comparar custos totais a partir da área de cada peça e do preço por peça.",
             "todas as divisões dão números inteiros.",
             "é preciso converter 24 m² para cm² (× 10 000); A atrai quem escolhe a peça mais barata sem considerar a área."),
        "Peça que os alunos pesquisem preços reais de pisos por m² e calculem o custo para a sala de aula.",
        "Lojas de material de construção costumam vender pisos por caixa, informando quantos m² cada caixa cobre.",
        recsp("165"),
        fontes("165")),
    "166": mc(
        "Num jogo de dardo, o alvo tem quatro círculos que se cruzam (torradeira, liquidificador, cafeteira e batedeira). Cada região dá os prêmios dos círculos em que está. Quem acerta o quadrado ABCD, no centro, ganha também um prêmio extra. Os vértices A, B, C e D são pontos onde os círculos se cruzam. Quem acerta fora dos círculos joga de novo.\n\nA pergunta: que quantidade de prêmios João tem a menor probabilidade de ganhar, jogando o dardo ao acaso?",
        "A chance de cada quantidade de prêmios depende da **área** das regiões que dão aquela quantidade.\n1. A região central, que está dentro dos quatro círculos, tem forma de quadrado de lados curvos, com vértices em A, B, C e D.\n2. Quase toda ela é ocupada pelo quadrado ABCD: ali o jogador ganha 4 prêmios + o extra = 5.\n3. Para ganhar **exatamente 4**, o dardo precisa cair dentro dos quatro círculos, mas fora do quadrado: são só as quatro faixas finas entre os lados do quadrado e os arcos. Essa é a menor área. Resposta **D**.",
        {"A": "As regiões que dão 1 prêmio são as partes externas dos círculos, as maiores do alvo.",
         "B": "As regiões de 2 prêmios (onde dois círculos se cruzam) são bem maiores que as faixas finas de 4 prêmios.",
         "C": "As regiões de 3 prêmios também têm área maior que as faixas em volta do quadrado.",
         "E": "Os 5 prêmios vêm do quadrado ABCD inteiro, que ocupa quase toda a região central; as faixas de 4 prêmios são menores."},
        "Onde o dardo precisa cair para ganhar 4 prêmios, sem ganhar o extra? Essa região é grande ou pequena?",
        recs("166"),
        [cl(MAT, EST, PROB, "Probabilidade geométrica (proporcional à área)"),
         cl(MAT, GEO, "circunferências", "Regiões formadas por círculos que se cruzam")],
        prof("166",
             "relacionar probabilidade e área numa figura formada por círculos que se cruzam.",
             "não há contas: basta comparar áreas olhando a figura.",
             "o aluno precisa perceber que o quadrado ABCD dá o prêmio extra e por isso tira dos 4 prêmios a maior parte da região central; muitos escolhem 5, pensando que o centro é sempre o mais raro."),
        "Peça que os alunos pintem cada região do alvo com uma cor por quantidade de prêmios e comparem as áreas.",
        "Promoções com jogos de sorte são comuns no comércio; a chance de cada prêmio depende do tamanho de cada região do alvo.",
        recsp("166"),
        fontes("166")),
    "167": mc(
        "Segundo a Superinteressante, só pode ser chamado de suco o produto com pelo menos **50% de polpa**; o néctar de frutas tem de 20% a 30%. Uma pessoa compra 1 litro de \"néctar de frutas com **30%** de polpa\".\n\nA pergunta: para ser suco, de quanto, aproximadamente, deveria ser o aumento percentual de polpa?",
        "1. A polpa teria de passar de 30% para 50%: aumento de 20 pontos.\n2. Em relação ao que já existe: 20 ÷ 30 ≈ 0,667, ou seja, cerca de **67%** de aumento. Resposta **B**.",
        {"A": "20% é a diferença em pontos percentuais (50 − 30), não o aumento relativo à quantidade que já existe.",
         "C": SEM,
         "D": "167% é 50 ÷ 30: é quanto a nova quantidade representa da antiga; o aumento é o que passa de 100%.",
         "E": SEM},
        "A polpa precisa crescer quanto, em relação aos 30% que já existem?",
        recs("167"),
        [cl(MAT, NUM, PJ, "Aumento percentual × pontos percentuais"),
         cl(MAT, NUM, RP, "Razão entre a variação e o valor inicial")],
        prof("167",
             "calcular um aumento percentual relativo e distingui-lo da diferença em pontos percentuais.",
             "os números são simples (de 30 para 50).",
             "A e D são os dois erros clássicos: usar a diferença de pontos (20) ou a razão sem tirar os 100% (167%)."),
        "Dê aos alunos outros exemplos de \"passar de x% para y%\" e peça que calculem a diferença em pontos e o aumento percentual.",
        "As embalagens de bebidas de fruta indicam se o produto é suco, néctar ou refresco.",
        recsp("167"),
        fontes("167")),
    "168": mc(
        "O matemático Kasner pediu ao filho um nome para o número formado pelo algarismo 1 seguido de **100 zeros**; o filho o chamou de **gugol**. Depois, o matemático criou o **gugolplex**: 10 elevado a um gugol.\n\nA pergunta: quantos algarismos tem um gugolplex?",
        "1. Padrão: 10² = 100 tem 3 algarismos; 10³ = 1 000 tem 4. Uma potência 10ⁿ tem **n + 1** algarismos (o 1 e mais n zeros).\n2. Gugol = 10¹⁰⁰. Gugolplex = 10^(gugol) = 10^(10¹⁰⁰).\n3. Número de algarismos: gugol + 1 = **10¹⁰⁰ + 1**. Resposta **D**.",
        {"A": "100 é o número de zeros do gugol, não do gugolplex.",
         "B": "101 é o número de algarismos do gugol (o 1 e os 100 zeros).",
         "C": "10¹⁰⁰ é o número de zeros do gugolplex; falta contar o algarismo 1.",
         "E": "Usa o expoente 1 000 no lugar de 100; o gugol é 10¹⁰⁰."},
        "Quantos algarismos tem 10³? E 10⁵? Qual é a regra? Agora aplique ao expoente gugol.",
        recs("168"),
        [cl(MAT, NUM, OPS, "Potências de 10 e número de algarismos"),
         cl(MAT, NUM, OPS, "Notação de potência com expoente grande")],
        prof("168",
             "generalizar a relação entre o expoente de uma potência de 10 e o número de algarismos.",
             "o padrão (10ⁿ tem n + 1 algarismos) aparece com exemplos pequenos.",
             "o aluno precisa lidar com uma potência cujo expoente já é uma potência; B e C atraem quem confunde gugol com gugolplex ou esquece o algarismo 1."),
        "Peça que os alunos escrevam potências de 10 por extenso até 10⁶ e descubram a regra antes de aplicá-la ao gugolplex.",
        "Números muito grandes, como distâncias no universo, são escritos em notação científica, com potências de 10.",
        recsp("168"),
        fontes("168")),
    "169": mc(
        "Numa promoção, as poltronas de um avião são sorteadas ao acaso. O mapa mostra 38 fileiras com poltronas de A a F, divididas em dois lados (ABC e DEF). Um passageiro só viaja se a chance de cair numa poltrona entre duas pessoas for menor que 30%.\n\nA pergunta: qual é, aproximadamente, a chance de ele ser sorteado para uma poltrona entre duas pessoas?",
        "1. Contando no mapa: as fileiras 10, 11, 24 e 25 têm 2 + 2 poltronas (4 por fileira, sem poltrona do meio). As outras **34 fileiras** têm 3 + 3 (6 por fileira).\n2. Total: 34 × 6 + 4 × 4 = 204 + 16 = **220** poltronas.\n3. Poltronas do meio (B e E) só nas fileiras de 6: 34 × 2 = **68**.\n4. Chance: 68 ÷ 220 ≈ 0,309 ≈ **31%**. Como é mais de 30%, ele desiste. Resposta **A**.",
        {"B": "33% é 2 ÷ 6: supõe que todas as fileiras têm 6 poltronas, mas quatro têm só 4.",
         "C": SEM,
         "D": "68 é o número de poltronas do meio, não a porcentagem.",
         "E": "69% é a chance de não cair entre duas pessoas (100% − 31%)."},
        "Olhe o mapa com atenção: todas as fileiras têm 6 poltronas? Em quais fileiras não existe poltrona do meio?",
        recs("169"),
        [cl(MAT, EST, PROB, "Probabilidade como casos favoráveis ÷ casos possíveis"),
         cl(MAT, NUM, "princípios de contagem", "Contagem de poltronas por fileira")],
        prof("169",
             "contar casos favoráveis e possíveis numa figura e calcular uma probabilidade.",
             "a ideia (poltronas do meio ÷ total) é direta.",
             "o detalhe das quatro fileiras com 4 poltronas é pequeno no mapa; quem não o vê chega a 33% (B)."),
        "Peça que os alunos calculem a mesma chance para a poltrona da janela e para a do corredor.",
        "Muitos sistemas de reserva de passagens mostram o mapa de assentos para o passageiro escolher.",
        recsp("169"),
        fontes("169")),
    "170": mc(
        "Um corredor iniciante corre **300 m** no 1º dia e aumenta **200 m** por dia a partir do 2º. Um chip no tênis registra a distância e guarda no máximo **9,5 km**; é colocado no 1º dia e descartado quando enche.\n\nA pergunta: por quantos dias seguidos o chip consegue registrar o treino?",
        "1. Distâncias diárias: 300, 500, 700, 900, ... (progressão aritmética de razão 200).\n2. Somando dia a dia: 300; 800; 1 500; 2 400; 3 500; 4 800; 6 300; **8 000** (8º dia).\n3. O 9º dia (1 900 m) levaria o total a 9 900 m, mais que 9 500 m.\n4. O chip registra **8 dias** completos. Resposta **B**.",
        {"A": "Em 7 dias o total é 6 300 m; ainda cabe o 8º dia (1 700 m), que leva a 8 000 m.",
         "C": "No 9º dia o total chegaria a 9 900 m, acima do limite de 9 500 m.",
         "D": SEM,
         "E": SEM},
        "Some as distâncias dia a dia. Em que dia o total passa de 9 500 m?",
        recs("170"),
        [cl(MAT, NUM, "sequências e progressões", "Soma dos termos de uma progressão aritmética"),
         cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Conversão de km para m")],
        prof("170",
             "somar os termos de uma progressão aritmética e comparar com um limite.",
             "somar dia a dia, sem fórmula, resolve em poucas linhas.",
             "é preciso somar as distâncias acumuladas, e não olhar só a distância de um dia; também é preciso converter 9,5 km em 9 500 m."),
        "Peça que os alunos montem uma tabela com a distância do dia e o total acumulado e depois comparem com a fórmula da soma da PA.",
        "Relógios e aplicativos com GPS registram a distância percorrida nos treinos de corrida.",
        recsp("170"),
        fontes("170")),
}

salvar(PROVA, F)
