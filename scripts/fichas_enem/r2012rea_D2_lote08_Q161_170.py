#!/usr/bin/env python3
"""ENEM 2012, 2ª aplicação, 2º dia (caderno 6): fichas das questões 161 a 170 (Matemática), menos a Q167 e a Q168.

Q167 e Q168 ficam sem ficha até a correção decidir o gabarito (pedido 10 em docs/status/correcao.md): o gabarito
oficial dá E na Q167 e D na Q168, mas a dobradura dá D (NC = ND e MB = MD) e o gráfico dá E (reta decrescente de
8 di aos 10 anos a 0 aos 60), como as páginas do Descomplica. Mesmo caso das Q146/Q147 e Q157/Q158: par vizinho trocado.
"""
from base import cl, mc, salvar
from r2012rea_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 26/12/2026 (finais da lista docs/status/listas/descomplica_2012rea_D2.txt).
# A frase "A resposta correta da questão N ... é a alternativa X" traz o número da questão e a letra, igual ao
# gabarito oficial em 161-166, 169 e 170 (C B B C C B . . A D).
registrar("161", "segundo-dia/o-museu-louvre-localizado-em-paris-na-franca-e-um-dos-museus-mais-visitados-mundo/")
registrar("162", "segundo-dia/o-abandono-escolar-no-ensino-medio-e-um-dos-principais-problemas-da-educacao-no-brasil/")
registrar("163", "segundo-dia/no-mes-de-setembro-de-2011-petrobras-atingiu-producao-diaria-de-129-mil-barris-de-petroleo/")
registrar("164", "segundo-dia/uma-aluna-registrou-notas-de-matematica-obtidas-nos-3-primeiros-bimestres-ano-letivo/")
registrar("165", "segundo-dia/nas-empresas-em-geral-sao-utilizados-dois-tipos-de-copos-plasticos-descartaveis-ambos-com-forma/")
registrar("166", "segundo-dia/um-pequeno-caminhao-dispoe-de-dois-reservatorios-vazios-cada-um-com-capacidade-de-2-000-kg/")
registrar("169", "segundo-dia/o-governo-de-um-pais-criou-o-fundo-da-soja-e-milho-que-tem-como-expectativa-inicial-arrecadar/")
registrar("170", "segundo-dia/os-procedimentos-de-decolagem-e-pouso-de-uma-aeronave-sao-os-momentos-mais-criticos-de-operacao/")

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
ALG = "Conhecimentos algébricos"
ALGGEO = "Conhecimentos algébricos/geométricos"
EST = "Conhecimentos de estatística e probabilidade"
OPER = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
PORC = "porcentagem e juros"
RAZ = "razões e proporções"
FIG = "características das figuras geométricas planas e espaciais"
ESC = "grandezas, unidades de medida e escalas"
VOL = "comprimentos, áreas e volumes"
FUNC = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"
SIST = "paralelismo e perpendicularidade, sistemas de equações"
MEDIAS = "medidas de tendência central (médias, moda e mediana)"
SEM_CONTA = "Não identificamos a conta que leva a esse valor com os dados do enunciado."

F = {
    "161": mc(
        "A Pirâmide de Vidro do Museu do Louvre, em Paris, é representada por uma pirâmide reta de base quadrada. Na figura, **A** é um vértice da base, **B** é o vértice do alto, **C** fica numa aresta lateral (entre B e o canto da frente da base) e **D** em outra aresta lateral (entre B e o canto da direita). Uma pessoa faz este trajeto:\n\n1. de A até B pela aresta AB;\n2. de B até C pela aresta que contém os dois pontos;\n3. de C até D pelo caminho mais curto;\n4. de D até B pela aresta que contém os dois pontos.\n\nA pergunta: qual figura representa melhor a **projeção** do trajeto no plano da base?\n\nAs alternativas são cinco desenhos (veja a questão): todos têm um segmento que chega a um ponto e, a partir dele, um triângulo. Em C, o triângulo tem um ângulo reto nesse ponto e um de seus lados continua o segmento na mesma direção.",
        "Projetar é olhar a pirâmide **de cima**: cada ponto cai na base, bem abaixo dele.\n\n- O vértice B cai no **centro O** do quadrado.\n- A aresta AB vira o segmento de A até O: **meia diagonal**.\n- As arestas laterais que contêm C e D viram meias diagonais que saem de O para os cantos da frente e da direita. As duas diagonais de um quadrado são **perpendiculares**, então essas duas meias diagonais formam um **ângulo reto** em O.\n- O canto da direita é o oposto de A: a meia diagonal até D' **continua a linha de A até O**.\n- C e D estão na mesma face lateral, então o caminho mais curto entre eles é um segmento reto nessa face, que vira um segmento de C' até D'.\n\nO trajeto visto de cima: um segmento de A até O, depois um **triângulo retângulo O C' D'**, com um lado na continuação de AO. É o desenho da alternativa **C**.",
        {"A": "O triângulo não tem ângulo reto no ponto em que o segmento chega, e o segmento não continua um de seus lados.",
         "B": "O segmento é horizontal e o triângulo não tem ângulo reto no ponto de chegada.",
         "D": "O triângulo tem um ângulo aberto no ponto de chegada; as projeções de duas arestas vizinhas formam ângulo reto.",
         "E": "Tem ângulo reto, mas nenhum lado do triângulo continua o segmento; a projeção de D até B fica na mesma linha de A até O."},
        "Olhe a pirâmide de cima. Onde cai o vértice B? O que as arestas laterais viram nesse desenho?",
        recs("161"),
        [cl(MAT, GEO, FIG, "Pirâmide e projeção ortogonal")],
        prof("161",
             "representar no plano da base a projeção de um trajeto sobre a pirâmide.",
             "a figura indica os pontos, e as alternativas diferem em detalhes que se pode conferir um a um.",
             "o aluno precisa saber que o vértice cai no centro da base, que as diagonais do quadrado são perpendiculares e que o canto oposto a A fica na mesma linha de A até o centro.",
             "A H8 pede resolver situação-problema que envolva conhecimentos geométricos de espaço e forma; aqui o passo decisivo é passar do sólido para a vista de cima, ponto por ponto."),
        "Monte uma pirâmide de cartolina, marque o trajeto com barbante e fotografe de cima. Compare a foto com as alternativas.",
        "A Pirâmide de Vidro foi projetada pelo arquiteto I. M. Pei e inaugurada em 1989.",
        recsp("161"),
        fontes("161")),
    "162": mc(
        "O gráfico mostra a taxa de abandono no ensino médio no Brasil: **13,2%** em 2007, **12,8%** em 2008, **11,5%** em 2009 e **10,3%** em 2010. A meta é chegar a cerca de **5,2%** no fim de **2013**.\n\nA pergunta: qual taxa de redução anual deve ser obtida para chegar a esse patamar? Considere (0,8)³ = 0,51.\n\nA) 10%\nB) 20%\nC) 41%\nD) 49%\nE) 51%",
        "De 2010 a 2013 são **3 anos**. Reduzir a taxa em r% por ano é multiplicá-la por (1 − r) a cada ano:\n\n10,3 × (1 − r)³ = 5,2\n\n(1 − r)³ = 5,2 ÷ 10,3 ≈ 0,505 ≈ 0,51\n\nComo (0,8)³ = 0,51, temos 1 − r = 0,8, ou seja, **r = 0,2 = 20%** ao ano. Resposta **B**.\n\nConferindo: 10,3 → 8,24 → 6,59 → 5,27, perto de 5,2.",
        {"A": "Com 10% ao ano, a taxa iria a 10,3 × 0,9³ ≈ 7,5%, longe de 5,2%.",
         "C": SEM_CONTA,
         "D": "É a redução total dos três anos (1 − 0,51); a pergunta é a redução de cada ano.",
         "E": "É o fator 0,51 (o que sobra da taxa depois de três anos), e não a redução anual."},
        "De 2010 a 2013 são quantos anos? Reduzir 20% é multiplicar por quanto?",
        recs("162"),
        [cl(MAT, NUM, PORC, "Redução percentual sucessiva"),
         cl(MAT, ALG, FUNC, "Decrescimento exponencial")],
        prof("162",
             "achar a taxa de redução anual constante que leva de 10,3% a 5,2% em três anos.",
             "o enunciado dá (0,8)³ = 0,51, que indica o caminho.",
             "o aluno precisa começar de 2010 (os anos anteriores são distração), contar três anos e ver que reduções sucessivas se multiplicam; D e E saem de confundir o total com a taxa anual.",
             "A H30 pede avaliar propostas de intervenção na realidade utilizando conhecimentos de estatística e probabilidade; aqui o passo decisivo é ler no gráfico o ponto de partida e traduzir a meta em reduções anuais iguais."),
        "Peça que os alunos calculem a taxa ano a ano com 10%, 20% e 49% de redução e vejam qual chega mais perto de 5,2% em 2013.",
        "O Censo Escolar, que dá esses números, é feito todos os anos pelo Inep com dados de todas as escolas do país.",
        recsp("162"),
        fontes("162")),
    "163": mc(
        "Segundo a revista Veja (2011), em setembro de 2011 a Petrobras atingiu a produção diária de **129 mil barris** de petróleo no pré-sal. Um barril tem **159 litros**.\n\nA pergunta: qual foi a produção diária, em **m³**?\n\nA) 20,511\nB) 20 511\nC) 205 110\nD) 2 051 100\nE) 20 511 000",
        "Em litros: 129 000 × 159 = **20 511 000 L**.\n\nCada **1 m³ = 1 000 L**. Então: 20 511 000 ÷ 1 000 = **20 511 m³**. Resposta **B**.",
        {"A": "Resulta de dividir por 1 000 duas vezes; 1 m³ tem 1 000 litros, então se divide uma vez só.",
         "C": "Erro de casas decimais na conversão; 20 511 000 L ÷ 1 000 = 20 511 m³.",
         "D": "Erro de casas decimais na conversão; 20 511 000 L ÷ 1 000 = 20 511 m³.",
         "E": "É a produção em litros; falta converter para m³."},
        "Quantos litros cabem em 1 m³?",
        recs("163"),
        [cl(MAT, GEO, ESC, "Conversão de litros para metros cúbicos")],
        prof("163",
             "converter a produção de barris para litros e de litros para m³.",
             "a multiplicação é direta e as alternativas mostram o mesmo número com casas diferentes.",
             "o aluno precisa saber que 1 m³ = 1 000 L; E atrai quem para nos litros.",
             "A H10 pede identificar relações entre grandezas e unidades de medida; aqui o passo decisivo é a relação entre litro e metro cúbico."),
        "Mostre uma caixa-d'água de 1 000 L e pergunte quantos metros cúbicos ela tem. Depois peça a conversão de outros volumes do dia a dia.",
        "O nome pré-sal vem da camada de sal que fica acima dessas rochas com petróleo, no fundo do mar.",
        recsp("163"),
        fontes("163")),
    "164": mc(
        "Uma aluna tem estas notas de matemática:\n\n| Bimestre | Nota | Peso |\n|---|---|---|\n| 1 | 2,5 | 1 |\n| 2 | 5,8 | 2 |\n| 3 | 7,4 | 3 |\n\nO 4º bimestre tem **peso 4**. As notas têm uma casa decimal (com arredondamento). A média final mínima é **7**. Se ficar abaixo de 7, ela faz uma prova que **substitui a menor nota**, para chegar à média 7, mantidos os pesos.\n\nA pergunta: se ela precisar substituir a nota do 1º bimestre, e essa nova nota precisar ser **4,8**, qual foi a nota do 4º bimestre?\n\nA) 2,3\nB) 7,3\nC) 7,9\nD) 9,2\nE) 10,0",
        "A soma dos pesos é 1 + 2 + 3 + 4 = **10**. Com a nota 4,8 no lugar de 2,5, a média tem de dar 7:\n\n(4,8 × 1 + 5,8 × 2 + 7,4 × 3 + 4 x) ÷ 10 = 7\n\n4,8 + 11,6 + 22,2 + 4 x = 70\n\n38,6 + 4 x = 70 → 4 x = 31,4 → x = **7,85**, que arredonda para **7,9**. Resposta **C**.\n\nConferindo: com 7,9 no 4º bimestre e as notas originais, a média é (2,5 + 11,6 + 22,2 + 31,6) ÷ 10 = 6,79, abaixo de 7; por isso ela precisa da prova.",
        {"A": "Com 2,3 no 4º bimestre, mesmo com 4,8 no lugar de 2,5 a média seria 4,78, longe de 7.",
         "B": "Com 7,3, a média com o 4,8 seria 6,78; ainda não chegaria a 7.",
         "D": "Com 9,2, a média já seria 7,31 sem a prova; ela não precisaria substituir nota nenhuma.",
         "E": "Com 10,0, a média já seria 7,63 sem a prova."},
        "Escreva a média ponderada com 4,8 no lugar de 2,5 e o 4º bimestre como x. Quanto deve dar a soma de notas × pesos?",
        recs("164"),
        [cl(MAT, EST, MEDIAS, "Média ponderada")],
        prof("164",
             "usar a média ponderada para achar a nota do 4º bimestre.",
             "a equação é de 1º grau e a tabela traz todos os dados.",
             "o enunciado é longo, e o aluno precisa usar o 4,8 no lugar do 2,5 e arredondar 7,85; conferir as alternativas mostra que D e E dispensariam a prova.",
             "A H29 pede utilizar conhecimentos de estatística e probabilidade como recurso para a construção de argumentação; aqui o passo decisivo é montar a média ponderada com a nota substituída e testar se a situação descrita acontece."),
        "Peça que cada aluno calcule a própria média ponderada com os pesos da escola e descubra a nota que falta para chegar à média.",
        "Muitas escolas dão peso maior às últimas avaliações do ano, como na questão.",
        recsp("164"),
        fontes("164")),
    "165": mc(
        "Uma empresa usa dois copos descartáveis em forma de tronco de cone:\n\n- pequenos (café): raios 2,4 cm e 1,8 cm, altura 3,6 cm;\n- grandes (água): raios 3,6 cm e 2,4 cm, altura 8,0 cm.\n\nEla vai trocá-los por **canecas cilíndricas** de altura **6 cm** e raio **y**, usadas para café e para água. O volume do tronco de cone é V = (π h ÷ 3) × (R² + r² + R r).\n\nA pergunta: qual deve ser, no mínimo, o valor de y²?\n\nA) 2,664\nB) 7,412\nC) 12,160\nD) 14,824\nE) 19,840\n\n(As alternativas trazem a unidade cm; como é y², a unidade é cm².)",
        "A caneca precisa caber o conteúdo do **copo maior**, o de água.\n\n- Copo grande: V = (π × 8 ÷ 3) × (3,6² + 2,4² + 3,6 × 2,4) = (8π ÷ 3) × (12,96 + 5,76 + 8,64) = (8π ÷ 3) × 27,36 = **72,96π cm³**.\n- Copo pequeno, para comparar: (π × 3,6 ÷ 3) × (5,76 + 3,24 + 4,32) = 1,2π × 13,32 = 15,984π cm³.\n\nCaneca: V = π y² × 6. Para caber a água:\n\n6π y² ≥ 72,96π → y² ≥ **12,16**. Resposta **C**.",
        {"A": "É o valor para caber só o café (15,984 ÷ 6); a caneca também serve para água.",
         "B": "É a média entre os dois valores; a caneca precisa caber o copo maior.",
         "D": "É o valor para caber os dois copos juntos (88,944 ÷ 6); a caneca recebe um de cada vez.",
         "E": SEM_CONTA},
        "Qual dos dois copos tem mais líquido? A caneca precisa caber pelo menos esse volume.",
        recs("165"),
        [cl(MAT, GEO, VOL, "Volume do tronco de cone e do cilindro")],
        prof("165",
             "comparar volumes de troncos de cone e de um cilindro para achar o raio mínimo da caneca.",
             "a fórmula do tronco de cone é dada, e o π se cancela.",
             "as contas com decimais são longas, e o aluno precisa entender que a caneca deve caber o maior volume, não a soma nem a média; as alternativas trazem esses valores.",
             "A H22 pede utilizar conhecimentos algébricos/geométricos como recurso para a construção de argumentação; aqui o passo decisivo é argumentar que a condição mínima vem do copo maior e montar a desigualdade."),
        "Leve copos descartáveis dos dois tamanhos e uma caneca. Peça que os alunos meçam, calculem os volumes e confiram com água.",
        "Trocar copos descartáveis por canecas reutilizáveis diminui o lixo plástico produzido no trabalho.",
        recsp("165"),
        fontes("165")),
    "166": mc(
        "Um caminhão tem dois reservatórios vazios, cada um com capacidade de 2 000 kg. Às **12h** abre-se o silo 1, que enche o reservatório 1 com **milho** a **120 kg/min**. **Cinco minutos depois**, abre-se o silo 2, que enche o reservatório 2 com **soja** a **80 kg/min**. A encomenda de milho é de **1 800 kg**, e a lei permite no máximo **3 400 kg** por caminhão.\n\nA pergunta: em que instantes devem ser fechados os silos 1 e 2 para que a quantidade de soja seja a máxima possível?\n\nA) 12h15min e 12h20min\nB) 12h15min e 12h25min\nC) 12h15min e 12h27min30seg\nD) 12h15min e 12h30min\nE) 12h15min e 12h32min30seg",
        "**Milho:** 1 800 kg ÷ 120 kg/min = 15 min → fecha às **12h15**.\n\n**Soja:** o caminhão leva no máximo 3 400 kg; com 1 800 kg de milho, sobram **1 600 kg** para a soja (cabe no reservatório de 2 000 kg).\n\n1 600 ÷ 80 = **20 min**. O silo 2 abre às 12h05, então fecha às **12h25**. Resposta **B**.",
        {"A": "Resulta de contar os 20 minutos a partir das 12h; o silo da soja só abre às 12h05.",
         "C": "Daria 1 800 kg de soja (22,5 min × 80), e o caminhão passaria do limite: 3 600 kg.",
         "D": "Encheria o reservatório (2 000 kg), mas o caminhão levaria 3 800 kg, acima do limite da lei.",
         "E": SEM_CONTA},
        "Quanto tempo leva para ter 1 800 kg de milho? Depois, quanto de soja ainda cabe no limite de 3 400 kg?",
        recs("166"),
        [cl(MAT, NUM, RAZ, "Vazão e tempo"),
         cl(MAT, NUM, OPER, "Limite de carga")],
        prof("166",
             "calcular os horários de fechamento dos silos respeitando a encomenda e o limite de carga.",
             "as taxas são números redondos e as alternativas já fixam 12h15 para o milho.",
             "o aluno precisa usar o limite da lei (e não a capacidade do reservatório) e lembrar que a soja começa às 12h05; A e D saem de esquecer um desses dados.",
             "A H5 pede avaliar propostas de intervenção na realidade utilizando conhecimentos numéricos; aqui o passo decisivo é escolher qual limite vale para a soja e converter a quantidade em tempo."),
        "Proponha que os alunos montem uma tabela minuto a minuto da carga de milho e de soja e marquem quando o total chega a 3 400 kg.",
        "As balanças nas rodovias conferem o peso dos caminhões; o excesso de carga danifica o asfalto.",
        recsp("166"),
        fontes("166")),
    "169": mc(
        "Um país criou o Fundo da Soja e do Milho, que espera arrecadar **R$ 36,14 milhões** por ano: **R$ 0,28** por tonelada de soja e **R$ 0,22** por tonelada de milho vendidas. A produção esperada de soja e milho juntos é de **150,5 milhões de toneladas**. Cinco funcionários propuseram sistemas, com **x** e **y** como as quantidades de **toneladas** de soja e de milho:\n\n- André: x + y = 150 500 000 e 0,28x + 0,22y = 36 140 000\n- Bruno: 100 000 000x + 100 000 000y = 150,5 e 0,28x + 0,22y = 36 140 000\n- Caio: x + y = 150,5 e 0,28x + 0,22y = 36 140 000\n- Douglas: x + y = 150,5 e 0,28x + 0,22y = 36,14\n- Eduardo: x + y = 150 500 000 e 0,28x + 0,22y = 36,14\n\nA pergunta: quem fez a modelagem correta?\n\nA) André\nB) Bruno\nC) Caio\nD) Douglas\nE) Eduardo",
        "Com x e y em **toneladas**:\n\n- total de toneladas: x + y = 150,5 milhões = **150 500 000**;\n- arrecadação em reais: 0,28x + 0,22y = 36,14 milhões = **36 140 000**.\n\nÉ o sistema de **André**. Resposta **A**.",
        {"B": "Multiplicar x e y por 100 milhões não converte a unidade; a primeira equação fica sem sentido.",
         "C": "A primeira equação usa milhões de toneladas e a segunda, toneladas; as unidades se misturam.",
         "D": "Usa milhões nas duas equações, mas o enunciado diz que x e y são toneladas, e não milhões de toneladas.",
         "E": "A primeira equação usa toneladas e a segunda, milhões de reais; as unidades se misturam."},
        "Se x é o número de toneladas de soja, quanto vale x + y em toneladas? E 0,28x dá o valor em quê?",
        recs("169"),
        [cl(MAT, ALGGEO, SIST, "Sistema de equações do 1º grau")],
        prof("169",
             "escolher o sistema que modela os dados com as unidades certas.",
             "não é preciso resolver o sistema, só conferir as equações.",
             "as alternativas diferem só na forma de escrever os milhões; Douglas é coerente se x estivesse em milhões, e o aluno precisa ler que x e y são toneladas.",
             "A H19 pede identificar representações algébricas que expressem a relação entre grandezas; aqui o passo decisivo é conferir se as duas equações usam a mesma unidade para x, y e o dinheiro."),
        "Dê aos alunos um problema com unidades misturadas (gramas e quilos, por exemplo) e peça que encontrem o erro nas equações propostas.",
        "Soja e milho estão entre os principais produtos agrícolas exportados pelo Brasil.",
        recsp("169"),
        fontes("169")),
    "170": mc(
        "Segundo levantamento da Boeing (2009), grande parte dos acidentes aéreos com vítimas ocorre depois de iniciada a descida da aeronave. A tabela mostra a altitude **y** de um avião **t** minutos depois do início do pouso:\n\n| t (min) | 0 | 5 | 10 | 15 | 20 |\n|---|---|---|---|---|---|\n| y (m) | 10 000 | 8 000 | 6 000 | 4 000 | 2 000 |\n\nA relação entre y e t é linear.\n\nA pergunta: qual é a relação entre y e t?\n\nA) y = −400 t\nB) y = −2 000 t\nC) y = 8 000 − 400 t\nD) y = 10 000 − 400 t\nE) y = 10 000 − 2 000 t",
        "Uma relação linear é da forma y = a + b t.\n\n- Em t = 0, y = 10 000: então **a = 10 000**.\n- A cada 5 minutos, a altitude cai 2 000 m: por minuto, cai 2 000 ÷ 5 = **400 m**. Então **b = −400**.\n\ny = **10 000 − 400 t**. Resposta **D**.\n\nConferindo: em t = 20, y = 10 000 − 8 000 = 2 000.",
        {"A": "Falta a altitude inicial: em t = 0, daria y = 0.",
         "B": "Falta a altitude inicial, e 2 000 m é a queda a cada 5 minutos, não a cada minuto.",
         "C": "Usa 8 000 m, que é a altitude em t = 5, como valor inicial.",
         "E": "A altitude cai 2 000 m a cada 5 minutos, não a cada minuto: em t = 5 daria 0."},
        "Qual é a altitude em t = 0? Quantos metros o avião desce em 1 minuto?",
        recs("170"),
        [cl(MAT, ALG, FUNC, "Função do 1º grau a partir de tabela")],
        prof("170",
             "escrever a função do 1º grau que corresponde à tabela.",
             "a tabela tem valores redondos e o valor inicial aparece em t = 0.",
             "a tabela anda de 5 em 5 minutos, e o aluno precisa dividir 2 000 por 5; E atrai quem usa a queda de cada coluna como taxa por minuto.",
             "A H19 pede identificar representações algébricas que expressem a relação entre grandezas; aqui o passo decisivo é achar o valor inicial e a taxa por minuto na tabela."),
        "Peça que os alunos testem cada alternativa nos valores da tabela: substituir t = 5 já elimina quase todas.",
        "Na aproximação para o pouso, a torre de controle acompanha a altitude e a posição de cada avião.",
        recsp("170"),
        fontes("170")),
}

if __name__ == "__main__":
    salvar(PROVA, F)
