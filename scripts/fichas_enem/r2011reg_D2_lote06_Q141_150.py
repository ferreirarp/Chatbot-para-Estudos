#!/usr/bin/env python3
"""ENEM 2011, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 141 a 150 (Matemática)."""
from base import cl, mc, salvar
from r2011reg_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 27/12/2026 (endereços da lista docs/status/listas/descomplica_2011_D2.txt).
# Em todas as 10, a frase "A resposta correta da questão N ... é a alternativa X" traz o número certo da questão
# e a letra do gabarito oficial.
registrar("141", "voce-pode-adaptar-atividades-seu-dia-dia-de-uma-forma-que-possa-queimar-mais-calorias/")
registrar("142", "uma-equipe-de-especialistas-centro-meteorologico-de-uma-cidade-mediu-temperatura-ambiente/")
registrar("143", "para-uma-atividade-realizada-no-laboratorio-de-matematica-um-aluno-precisa-construir-uma-maquete/")
registrar("144", "uma-industria-fabrica-brindes-promocionais-em-forma-de-piramide-piramide-e-obtida-partir/")
registrar("145", "o-consumo-atingiu-o-maior-nivel-da-historia-no-ano-passado-os-brasileiros-beberam-o-equivalente/")
registrar("146", "sabe-se-que-distancia-real-em-linha-reta-de-uma-cidade-localizada-no-estado-de-sao-paulo/")
registrar("147", "figura-seguinte-mostra-um-modelo-de-sombrinha-muito-usado-em-paises-orientais/")
registrar("148", "em-2010-um-caos-aereo-afetou-o-continente-europeu-devido-quantidade-de-fumaca-expelida-por-um-vu/")
registrar("149", "indice-de-massa-corporal-imc-e-largamente-utilizado-ha-cerca-de-200-anos-mas-esse-calculo/")
registrar("150", "um-bairro-de-uma-cidade-foi-planejado-em-uma-regiao-plana-com-ruas-paralelas-e-perpendiculares/")

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
AGEO = "Conhecimentos algébricos/geométricos"
OPER = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
RAZ = "razões e proporções"
DEP = "relações de dependência entre grandezas"
ESC = "grandezas, unidades de medida e escalas"
FIG = "características das figuras geométricas planas e espaciais"
TEND = "medidas de tendência central (médias, moda e mediana)"
POT = "porcentagem e juros"
EQ = "equações e inequações"
FUNC = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"

F = {
    "141": mc(
        "Um site lista atividades do dia a dia e as calorias que elas gastam:\n- agachamentos ao telefone: 100 calorias em 20 minutos;\n- meia hora de supermercado: 100 calorias;\n- cuidar do jardim por 30 minutos: 200 calorias;\n- passear com o cachorro: 200 calorias em 30 minutos;\n- tirar o pó dos móveis: 150 calorias em 30 minutos;\n- lavar roupas por 30 minutos: 200 calorias.\nUma pessoa quer ajustar o tempo de cada atividade para gastar **200 calorias em cada uma**.\n\nA pergunta: quanto tempo a mais será necessário para realizar todas as atividades?\n\nA) 50 minutos\nB) 60 minutos\nC) 80 minutos\nD) 120 minutos\nE) 170 minutos",
        "Jardim, cachorro e roupas já gastam 200 calorias: não mudam. Nas outras, o tempo é proporcional às calorias:\n- agachamentos: 100 cal em 20 min → 200 cal em **40 min** (+20 min)\n- supermercado: 100 cal em 30 min → 200 cal em **60 min** (+30 min)\n- pó: 150 cal em 30 min → 10 cal por 2 min → 200 cal em **40 min** (+10 min)\n\nTempo a mais: 20 + 30 + 10 = **60 minutos**. Resposta **B**.",
        {"A": "Soma só os acréscimos dos agachamentos e do supermercado (20 + 30) e esquece o do pó.",
         "C": "Não corresponde à soma dos acréscimos; o tempo extra total é 60 minutos.",
         "D": "Não corresponde à soma dos acréscimos; pode vir de somar os novos tempos de algumas atividades em vez de só a diferença.",
         "E": "É o tempo total original das seis atividades (20 + 30 + 30 + 30 + 30 + 30), não o tempo a mais."},
        "Quais atividades já gastam 200 calorias? Para as outras, se dobrar as calorias, o que acontece com o tempo?",
        recs("141"),
        [cl(MAT, NUM, RAZ, "Tempo proporcional às calorias"),
         cl(MAT, NUM, DEP, "Grandezas diretamente proporcionais")],
        prof("141",
             "calcular, por proporção, o tempo extra de cada atividade para gastar 200 calorias.",
             "três atividades já gastam 200 calorias e não mudam.",
             "a atividade de tirar o pó (150 calorias) exige uma proporção menos direta; e o enunciado pede só o tempo a mais, não o total.",
             "A H12 pede resolver situação-problema que envolva medidas de grandezas; aqui o passo decisivo é calcular o tempo novo de cada atividade por proporção e subtrair o tempo original."),
        "Peça que os alunos montem uma tabela com atividades que fazem no dia, estimem o tempo de cada uma e calculem, por proporção, quanto tempo levariam para gastar a mesma quantidade de energia.",
        "A Organização Mundial da Saúde recomenda que adultos façam ao menos 150 minutos de atividade física moderada por semana.",
        recsp("141"),
        fontes("141")),
    "142": mc(
        "Um centro meteorológico mediu a temperatura no mesmo horário em 15 dias alternados de um mês. O quadro mostra os valores (em °C), na ordem dos dias 1, 3, 5, ..., 29: 15,5; 14; 13,5; 18; 19,5; 20; 13,5; 13,5; 18; 20; 18,5; 13,5; 21,5; 20; 16.\n\nA pergunta: quais são, respectivamente, a média, a mediana e a moda das temperaturas?\n\nA) 17 °C, 17 °C e 13,5 °C\nB) 17 °C, 18 °C e 13,5 °C\nC) 17 °C, 13,5 °C e 18 °C\nD) 17 °C, 18 °C e 21,5 °C\nE) 17 °C, 13,5 °C e 21,5 °C",
        "**Média**: a soma das 15 temperaturas é 255; 255 ÷ 15 = **17 °C**.\n\n**Mediana**: coloque os valores em ordem crescente:\n13,5; 13,5; 13,5; 13,5; 14; 15,5; 16; **18**; 18; 18,5; 19,5; 20; 20; 20; 21,5.\nCom 15 valores, a mediana é o 8º: **18 °C**.\n\n**Moda**: o valor que mais se repete é 13,5 (quatro vezes): **13,5 °C**.\n\nResposta **B**.",
        {"A": "Usa a média (17) também como mediana; a mediana é o valor do meio da lista ordenada.",
         "C": "Toma como mediana o 8º valor do quadro sem ordenar (13,5, do dia 15) e inverte a moda.",
         "D": "Toma como moda o maior valor (21,5), que aparece uma só vez.",
         "E": "Erra a mediana (13,5, sem ordenar os dados) e a moda (21,5, o maior valor)."},
        "Para achar a mediana, primeiro coloque os 15 valores em ordem. Para a moda, conte qual valor aparece mais vezes.",
        recs("142"),
        [cl(MAT, EST, TEND, "Média, mediana e moda"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de dados em quadro")],
        prof("142",
             "calcular média, mediana e moda de um conjunto de 15 valores.",
             "a média é a mesma em todas as alternativas, e a moda (13,5) se repete quatro vezes.",
             "a mediana exige ordenar os valores; quem pega o valor do meio do quadro, na ordem dos dias, chega a 13,5.",
             "A H27 pede calcular medidas de tendência central ou de dispersão de um conjunto de dados expressos em uma tabela de frequências de dados agrupados (não em classes) ou em gráficos; aqui o passo decisivo é ordenar os dados antes de achar a mediana."),
        "Peça que os alunos registrem a temperatura máxima da cidade durante duas semanas (pela previsão do tempo) e calculem média, mediana e moda.",
        "O Instituto Nacional de Meteorologia (Inmet) mantém estações que medem a temperatura em todo o país e divulga os dados publicamente.",
        recsp("142"),
        fontes("142")),
    "143": mc(
        "Um aluno vai construir a maquete de uma quadra de esportes de **28 m de comprimento por 12 m de largura**, na escala **1:250**.\n\nA pergunta: quais serão o comprimento e a largura da maquete, em cm?\n\nA) 4,8 e 11,2\nB) 7,0 e 3,0\nC) 11,2 e 4,8\nD) 28,0 e 12,0\nE) 30,0 e 70,0",
        "Escala 1:250 quer dizer que cada 1 cm da maquete vale 250 cm reais. Passe as medidas para centímetros e divida por 250:\n- comprimento: 28 m = 2 800 cm → 2 800 ÷ 250 = **11,2 cm**\n- largura: 12 m = 1 200 cm → 1 200 ÷ 250 = **4,8 cm**\n\nResposta **C**.",
        {"A": "Tem os valores certos, mas na ordem trocada: o comprimento é 11,2 cm e a largura, 4,8 cm.",
         "B": "Resulta de dividir 28 e 12 por 4, sem usar a escala de 1:250 com as unidades certas.",
         "D": "Repete os números das medidas reais, sem aplicar a escala.",
         "E": "Não corresponde à divisão das medidas reais pela escala."},
        "Converta os metros em centímetros antes de dividir por 250. Qual medida é o comprimento e qual é a largura?",
        recs("143"),
        [cl(MAT, GEO, ESC, "Escala de maquete"),
         cl(MAT, NUM, RAZ, "Escala como razão")],
        prof("143",
             "aplicar uma escala para obter as medidas de uma maquete.",
             "a conta é uma divisão por 250 depois da conversão para centímetros.",
             "o aluno precisa converter metros em centímetros e manter a ordem comprimento e largura (A tem os números certos trocados).",
             "A H11 pede utilizar a noção de escalas na leitura de representação de situação do cotidiano; aqui o passo decisivo é converter as medidas para centímetros antes de aplicar a escala."),
        "Peça que os alunos meçam a sala de aula e façam a planta dela em papel quadriculado, escolhendo uma escala adequada ao tamanho da folha.",
        "Uma quadra oficial de futsal mede de 38 a 42 m de comprimento por 20 a 25 m de largura, maior que a quadra do enunciado.",
        recsp("143"),
        fontes("143")),
    "144": mc(
        "Uma indústria faz brindes em forma de pirâmide a partir de um cubo. A figura mostra o cubo, com os vértices da base A, B, C e D e o ponto O no centro da face de cima, e a pirâmide de base ABCD e vértice O. São feitos quatro cortes saindo de O em direção às arestas AD, BC, AB e CD, **nessa ordem**, e quatro sólidos são descartados.\n\nA pergunta: quais são os formatos dos sólidos descartados?\n\nA) todos iguais\nB) todos diferentes\nC) três iguais e um diferente\nD) apenas dois iguais\nE) iguais dois a dois",
        "Os dois primeiros cortes (em direção a AD e BC, arestas opostas) atravessam o cubo de um lado a outro. Cada um retira um **prisma de base triangular**, e os dois prismas são iguais. O que sobra é um sólido em forma de \"telhado\".\n\nOs dois últimos cortes (em direção a AB e CD) são feitos nesse sólido que sobrou e retiram duas **pirâmides**, também iguais entre si, mas com forma diferente dos prismas.\n\nSão dois prismas iguais e duas pirâmides iguais: **iguais dois a dois**. Resposta **E**.",
        {"A": "Seria verdade se os quatro pedaços fossem retirados ao mesmo tempo do cubo; como os cortes são feitos em ordem, os dois últimos pegam um sólido já cortado.",
         "B": "Os cortes em arestas opostas retiram sólidos iguais, por simetria.",
         "C": "Os dois últimos cortes são simétricos entre si, então não pode haver só um diferente.",
         "D": "Os dois últimos sólidos também são iguais entre si."},
        "Imagine os dois primeiros cortes: o que sobra do cubo? Depois imagine os dois últimos cortes nesse sólido que sobrou.",
        recs("144"),
        [cl(MAT, GEO, FIG, "Cortes no cubo: prismas e pirâmides"),
         cl(MAT, GEO, "simetrias de figuras planas ou espaciais", "Simetria dos sólidos descartados")],
        prof("144",
             "visualizar os sólidos retirados de um cubo por cortes feitos em sequência.",
             "a figura mostra o cubo e a pirâmide final com os mesmos pontos.",
             "exige visão espacial e atenção à expressão \"nessa ordem\": quem imagina os quatro cortes ao mesmo tempo marca A.",
             "A H7 pede identificar características de figuras planas ou espaciais; aqui o passo decisivo é perceber que os dois primeiros cortes retiram prismas e os dois últimos, pirâmides."),
        "Peça que os alunos modelem um cubo de massinha e façam os quatro cortes com uma linha, na ordem do enunciado, comparando os pedaços retirados.",
        "As pirâmides de Gizé, no Egito, têm base quadrada, como a pirâmide do enunciado; a maior delas é a única das sete maravilhas do mundo antigo que ainda existe.",
        recsp("144"),
        fontes("144")),
    "145": mc(
        "Notícia da revista *Veja* (2010): o consumo de café no Brasil atingiu o maior nível da história no ano anterior, o equivalente a **331 bilhões de xícaras**. Cada xícara tem cerca de **120 mL**. Suponha que em 2010 o consumo aumente **1/5** em relação ao ano anterior.\n\nA pergunta: qual a previsão mais aproximada para o consumo de café em 2010?\n\nA) 8 bilhões de litros\nB) 16 bilhões de litros\nC) 32 bilhões de litros\nD) 40 bilhões de litros\nE) 48 bilhões de litros",
        "**Consumo do ano anterior**: 331 bilhões × 120 mL = 39 720 bilhões de mL. Como 1 L = 1 000 mL, isso dá cerca de **39,7 bilhões de litros** (quase 40).\n\n**Aumento de 1/5**: o consumo de 2010 será 1 + 1/5 = 6/5 do anterior:\n39,7 × 6/5 ≈ 47,7 → cerca de **48 bilhões de litros**. Resposta **E**.",
        {"A": "É só o aumento (1/5 de 40 = 8), e não o consumo total de 2010.",
         "B": "Não corresponde ao cálculo; o consumo já passava de 39 bilhões de litros no ano anterior.",
         "C": "Resulta de diminuir 1/5 em vez de aumentar: 40 × 4/5 = 32.",
         "D": "É o consumo do ano anterior (cerca de 40 bilhões de litros), sem o aumento."},
        "Primeiro calcule o consumo do ano anterior em litros. Depois some a ele 1/5 desse valor.",
        recs("145"),
        [cl(MAT, NUM, POT, "Aumento de 1/5 (20%)"),
         cl(MAT, GEO, ESC, "Conversão de mL para L")],
        prof("145",
             "calcular um consumo em litros e aplicar um aumento fracionário.",
             "os números se aproximam bem de 40 bilhões de litros.",
             "o aluno precisa converter mililitros em litros, lidar com bilhões e lembrar de somar o aumento ao valor original (A e D são as armadilhas).",
             "A H17 pede analisar informações envolvendo a variação de grandezas como recurso para a construção de argumentação; aqui o passo decisivo é transformar \"aumentar 1/5\" em multiplicar por 6/5."),
        "Peça que os alunos estimem quantas xícaras de café a família consome por mês e calculem, em litros, o consumo de um ano.",
        "O Brasil é o maior produtor e exportador de café do mundo.",
        recsp("145"),
        fontes("145")),
    "146": mc(
        "A distância real, em linha reta, entre uma cidade A, em São Paulo, e uma cidade B, em Alagoas, é **2 000 km**. Num mapa, um estudante mediu com a régua **8 cm** entre as duas cidades.\n\nA pergunta: qual é a escala do mapa?\n\nA) 1:250\nB) 1:2 500\nC) 1:25 000\nD) 1:250 000\nE) 1:25 000 000",
        "Passe a distância real para centímetros: 1 km = 100 000 cm, então 2 000 km = **200 000 000 cm**.\n\nEscala = mapa : real = 8 : 200 000 000. Dividindo os dois por 8: 200 000 000 ÷ 8 = **25 000 000**. A escala é **1:25 000 000**. Resposta **E**.",
        {"A": "Resulta de dividir 2 000 por 8 sem converter os quilômetros em centímetros.",
         "B": "Resulta de uma conversão incompleta de unidades (faltam vários zeros).",
         "C": "Resulta de uma conversão incompleta de unidades (faltam três zeros).",
         "D": "Resulta de converter só para metros: 2 000 000 m ÷ 8 = 250 000."},
        "Quantos centímetros há em 1 km? Converta os 2 000 km antes de comparar com os 8 cm do mapa.",
        recs("146"),
        [cl(MAT, GEO, ESC, "Escala de mapa"),
         cl(MAT, NUM, RAZ, "Escala como razão")],
        prof("146",
             "determinar a escala de um mapa a partir da distância real e da medida no mapa.",
             "a divisão 2 000 ÷ 8 = 250 é simples; o resto é colocar os zeros.",
             "a conversão de quilômetros para centímetros (cinco zeros) é o ponto em que o aluno erra; cada alternativa errada corresponde a uma conversão incompleta.",
             "A H11 pede utilizar a noção de escalas na leitura de representação de situação do cotidiano; aqui o passo decisivo é colocar as duas distâncias na mesma unidade."),
        "Peça que os alunos usem um mapa do Brasil com escala impressa para medir a distância entre a cidade deles e a capital do estado.",
        "O IBGE disponibiliza gratuitamente mapas do Brasil em várias escalas no seu site.",
        recsp("146"),
        fontes("146")),
    "147": mc(
        "A figura mostra uma sombrinha muito usada em países orientais: as varetas saem de um único ponto no alto e se abrem até uma borda circular, formando uma superfície pontuda, como um chapéu.\n\nA pergunta: essa figura representa qual superfície de revolução?\n\nA) pirâmide\nB) semiesfera\nC) cilindro\nD) tronco de cone\nE) cone",
        "A sombrinha tem **um vértice** (o ponto de onde saem as varetas) e uma **borda circular**. Essa superfície é obtida girando um segmento inclinado em torno de um eixo que passa pelo vértice: é um **cone**. Resposta **E**.",
        {"A": "A pirâmide tem base poligonal e faces planas; não é uma superfície de revolução.",
         "B": "A semiesfera é arredondada; a sombrinha é reta do vértice até a borda.",
         "C": "O cilindro tem duas bases circulares iguais e não tem vértice.",
         "D": "O tronco de cone não tem vértice: é um cone cortado, com duas bordas circulares."},
        "A superfície da sombrinha termina num ponto ou numa segunda borda circular? E as varetas são retas ou curvas?",
        recs("147"),
        [cl(MAT, GEO, FIG, "Cone como superfície de revolução")],
        prof("147",
             "reconhecer o cone numa figura do cotidiano.",
             "a forma da sombrinha é bem marcada, com vértice e borda circular.",
             "o aluno pode hesitar entre cone e tronco de cone se não souber que o tronco não tem vértice.",
             "A H7 pede identificar características de figuras planas ou espaciais; aqui o passo decisivo é ligar o vértice e a borda circular ao cone."),
        "Peça que os alunos tragam objetos com forma de cone, cilindro e esfera e os classifiquem, dizendo quais são superfícies de revolução.",
        "O chapéu cônico de palha usado no Vietnã e em outros países asiáticos tem a mesma forma da sombrinha da questão.",
        recsp("147"),
        fontes("147")),
    "148": mc(
        "Em 2010, a fumaça de um vulcão na Islândia cancelou muitos voos na Europa. Cinco dias depois, todo o espaço aéreo europeu acima de **6 000 metros** estava liberado, exceto o da Finlândia, onde só voos internacionais acima de **31 mil pés** podiam voar. Considere 1 metro ≈ **3,3 pés**.\n\nA pergunta: qual a diferença, em pés, entre as altitudes liberadas na Finlândia e no resto da Europa?\n\nA) 3 390 pés\nB) 9 390 pés\nC) 11 200 pés\nD) 19 800 pés\nE) 50 800 pés",
        "Passe os 6 000 m para pés: 6 000 × 3,3 = **19 800 pés**.\n\nDiferença: 31 000 − 19 800 = **11 200 pés**. Resposta **C**.",
        {"A": "Resulta de converter 31 000 pés em metros (cerca de 9 390 m) e subtrair 6 000; a diferença sai em metros, não em pés.",
         "B": "É a altitude da Finlândia convertida em metros (31 000 ÷ 3,3 ≈ 9 390), não a diferença em pés.",
         "D": "É só a altitude do resto da Europa em pés (19 800), sem a subtração.",
         "E": "Soma as duas altitudes (31 000 + 19 800) em vez de subtrair."},
        "As duas altitudes estão em unidades diferentes. Converta os metros em pés antes de calcular a diferença.",
        recs("148"),
        [cl(MAT, GEO, ESC, "Conversão de metros em pés"),
         cl(MAT, NUM, OPER, "Diferença entre medidas")],
        prof("148",
             "converter metros em pés e calcular a diferença entre duas altitudes.",
             "a conversão é uma multiplicação simples por 3,3.",
             "o enunciado pede a resposta em pés; quem converte para metros (A, B) ou esquece a subtração (D) erra.",
             "A H10 pede identificar relações entre grandezas e unidades de medida; aqui o passo decisivo é deixar as duas altitudes na mesma unidade, a pedida na resposta."),
        "Peça que os alunos pesquisem em que unidade a aviação informa a altitude dos voos e convertam a altitude de cruzeiro de um avião comercial para metros.",
        "O vulcão era o Eyjafjallajökull; a erupção de abril de 2010 fechou grande parte do espaço aéreo europeu por vários dias.",
        recsp("148"),
        fontes("148")),
    "149": mc(
        "O IMC (Índice de Massa Corporal) é massa ÷ (altura × altura). Uma nova pesquisa propõe o IAC (Índice de Adiposidade Corporal), que dá o **percentual de gordura**: IAC = circunferência do quadril (cm) ÷ (altura × √altura) − 18, com a altura em metros. Em mulheres, a adiposidade normal fica **entre 19% e 26%**. Uma jovem tem IMC = 20 kg/m², 100 cm de quadril e 60 kg. Use √3 = 1,7 e √1,7 = 1,3.\n\nA pergunta: para ficar na faixa normal, o que essa jovem deve fazer?\n\nA) reduzir seu excesso de gordura em cerca de 1%\nB) reduzir seu excesso de gordura em cerca de 27%\nC) manter seus níveis atuais de gordura\nD) aumentar seu nível de gordura em cerca de 1%\nE) aumentar seu nível de gordura em cerca de 27%",
        "**Altura** pelo IMC: 20 = 60 ÷ altura² → altura² = 3 → altura = √3 = **1,7 m**.\n\n**IAC**: altura × √altura = 1,7 × 1,3 = 2,21.\n100 ÷ 2,21 ≈ 45,2 → 45,2 − 18 ≈ **27%**.\n\nO normal vai até 26%. Com 27%, ela está cerca de **1% acima**: deve **reduzir o excesso de gordura em cerca de 1%**. Resposta **A**.",
        {"B": "Confunde o IAC da jovem (cerca de 27%) com o quanto ela precisa reduzir.",
         "C": "27% está acima do limite de 26%; ela não está na faixa normal.",
         "D": "Ela está acima da faixa, não abaixo; não precisa aumentar a gordura.",
         "E": "Erra o sentido e confunde o valor do IAC com a mudança necessária."},
        "Use o IMC para descobrir a altura. Depois calcule o IAC e compare com a faixa de 19% a 26%.",
        recs("149"),
        [cl(MAT, ALG, EQ, "Altura a partir do IMC"),
         cl(MAT, ALG, FUNC, "Fórmula do IAC com raiz quadrada")],
        prof("149",
             "usar duas fórmulas em sequência para calcular o IAC e compará-lo com uma faixa de referência.",
             "o enunciado dá as raízes aproximadas, e a altura sai exata (√3).",
             "são várias etapas: descobrir a altura pelo IMC, calcular o IAC e interpretar o resultado; quem confunde o IAC com a mudança necessária marca B.",
             "A H23 pede avaliar propostas de intervenção na realidade utilizando conhecimentos algébricos; aqui o passo decisivo é comparar o IAC calculado (27%) com o limite de 26%."),
        "Peça que os alunos calculem o IMC com dados fictícios e discutam, a partir do texto, por que pessoas musculosas podem ter IMC alto sem excesso de gordura.",
        "O IMC continua sendo usado pela Organização Mundial da Saúde como referência para classificar o peso de adultos, apesar de suas limitações.",
        recsp("149"),
        fontes("149")),
    "150": mc(
        "Um bairro foi planejado no segundo quadrante de um plano cartesiano, com distâncias em quilômetros. A reta **y = x + 4** representa o percurso de uma linha de metrô. No ponto **P = (−5, 5)** há um hospital. A comunidade pediu uma estação a **no máximo 5 km** do hospital, em linha reta. O comitê respondeu que isso já estava garantido por uma estação prevista.\n\nA pergunta: em que ponto estava prevista essa estação?\n\nA) (−5, 0)\nB) (−3, 1)\nC) (−2, 1)\nD) (0, 4)\nE) (2, 6)",
        "A estação precisa **estar na reta do metrô** e a **no máximo 5 km** de P.\n\n**1. Está na reta y = x + 4?**\n- (−5, 0): −5 + 4 = −1 ≠ 0 → não\n- (−3, 1): −3 + 4 = 1 → sim\n- (−2, 1): −2 + 4 = 2 ≠ 1 → não\n- (0, 4): 0 + 4 = 4 → sim\n- (2, 6): 2 + 4 = 6 → sim\n\n**2. Distância até P = (−5, 5)**, pela fórmula d = √[(x₂ − x₁)² + (y₂ − y₁)²]:\n- (−3, 1): √(2² + 4²) = √20 ≈ **4,5 km** → serve\n- (0, 4): √(5² + 1²) = √26 ≈ 5,1 km → passa de 5\n- (2, 6): √(7² + 1²) = √50 ≈ 7,1 km → passa de 5\n\nResposta **B**.",
        {"A": "Fica a exatamente 5 km do hospital, mas não está na reta do metrô (para x = −5, a reta dá y = −1).",
         "C": "Não está na reta do metrô (para x = −2, a reta dá y = 2).",
         "D": "Está na reta, mas a distância até o hospital é √26, um pouco mais de 5 km.",
         "E": "Está na reta, mas fica a cerca de 7,1 km do hospital."},
        "Primeiro descarte os pontos que não estão na reta y = x + 4. Depois calcule a distância de cada ponto restante até (−5, 5).",
        recs("150"),
        [cl(MAT, AGEO, "retas", "Ponto pertencente à reta"),
         cl(MAT, AGEO, "plano cartesiano", "Distância entre dois pontos")],
        prof("150",
             "verificar se um ponto pertence a uma reta e calcular a distância entre dois pontos.",
             "a verificação na reta é uma substituição simples e já elimina duas alternativas.",
             "o aluno precisa aplicar as duas condições; a alternativa A atrai porque fica a 5 km do hospital, e D quase satisfaz a distância (√26).",
             "A H22 pede utilizar conhecimentos algébricos/geométricos como recurso para a construção de argumentação; aqui o passo decisivo é combinar a equação da reta com a fórmula da distância."),
        "Peça que os alunos marquem num plano cartesiano a escola e alguns pontos do bairro e calculem as distâncias em linha reta, comparando com o caminho pelas ruas.",
        "A fórmula da distância entre dois pontos vem do teorema de Pitágoras: as diferenças das coordenadas são os catetos, e a distância é a hipotenusa.",
        recsp("150"),
        fontes("150")),
}

if __name__ == "__main__":
    salvar(PROVA, F)
