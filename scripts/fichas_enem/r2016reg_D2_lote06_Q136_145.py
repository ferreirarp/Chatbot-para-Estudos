#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 136 a 145 (Matemática).

Todas as contas (resposta e valores dos distratores) foram conferidas em Python antes de gravar.
"""
from base import cl, mc, salvar
from r2016reg_D2_comum import MAT, PROVA, fontes, inep, nota, recs, recsp

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
AG = "Conhecimentos algébricos/geométricos"

F = {
    "136": mc(
        "Um silo tem a forma de um **cilindro** (raio 3 m, altura 12 m) com um **cone** em cima (raio 3 m, altura 3 m). Ele está cheio de grãos, que serão levados por um caminhão de **20 m³** por viagem. Use π = 3.\n\nA pergunta: qual o número mínimo de viagens?",
        "1. Cilindro: V = π·r²·h = 3·3²·12 = **324 m³**.\n2. Cone: V = (1/3)·π·r²·h = (1/3)·3·3²·3 = **27 m³**.\n3. Total: 324 + 27 = **351 m³**.\n4. Viagens: 351 ÷ 20 = 17,55. Com 17 viagens sobram grãos (17·20 = 340 m³), então são necessárias **18 viagens**.\n\nResposta **D**.",
        {"A": "6 sai de esquecer o π: (9·12 + 9·3/3) ÷ 20 = 5,85 ≈ 6.",
         "B": "16 vem de considerar só o cilindro: 324 ÷ 20 = 16,2, arredondado para baixo.",
         "C": "17 é 17,55 arredondado para baixo; mas 17 viagens levam só 340 m³ e deixam 11 m³ no silo.",
         "E": "21 vem de esquecer o 1/3 do cone: (324 + 81) ÷ 20 = 20,25, arredondado para cima."},
        "Some o volume do cilindro e o do cone (lembre do 1/3). Depois, se a divisão não der exata, arredonde **para cima**.",
        recs(136),
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Volume de cilindro e cone: silo de grãos"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Arredondamento para cima em problema de viagens")],
        "**Objetivo:** calcular volume de sólido composto e interpretar o resultado.\n\n**O que facilita:** π = 3 e medidas inteiras.\n\n**O que dificulta:** dois descuidos levam a alternativas: esquecer o 1/3 do cone (E) e arredondar para baixo (C)."
        + nota(136) + inep(136),
        "Leve embalagens cilíndricas e cônicas (copinho de sorvete) e compare volumes enchendo com arroz.",
        "A falta de armazéns para grãos é um gargalo conhecido da agricultura brasileira, que bate recordes de safra.",
        recsp(136),
        fontes(136)),
    "137": mc(
        "Um guarda-roupa mede **220 cm** de altura, **120 cm** de largura e **50 cm** de profundidade. O desenho foi feito na escala **1:8** e, na impressão, foi **reduzido em 20%**.\n\nA pergunta: quais as medidas do desenho impresso?",
        "1. Escala 1:8: divide-se por 8 → 27,5 cm; 15 cm; 6,25 cm.\n2. Redução de 20%: multiplica-se por 0,8 → 27,5·0,8 = **22 cm**; 15·0,8 = **12 cm**; 6,25·0,8 = **5 cm**.\n\nConferência: as duas etapas juntas equivalem a multiplicar por 0,8/8 = 0,1, isto é, dividir cada medida real por 10 (220 → 22). Resposta **A**.",
        {"B": "São as medidas só na escala 1:8 (27,5; 15; 6,25), sem a redução de 20%.",
         "C": "Divide o desenho por 0,8 (27,5 ÷ 0,8 = 34,37), aumentando em vez de reduzir.",
         "D": "Equivale a tirar 20% das medidas reais (44; 24; 10) e depois reduzir mais 20% (× 0,8); ignora a escala 1:8.",
         "E": "São 20% das medidas reais (220 × 0,2 = 44), confundindo a redução de 20% com a escala."},
        "Faça em duas etapas: primeiro a escala (÷ 8), depois a redução (× 0,8).",
        recs(137),
        [cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Escala 1:8 seguida de redução percentual"),
         cl(MAT, NUM, "porcentagem e juros", "Redução de 20% como multiplicação por 0,8")],
        "**Objetivo:** aplicar escala e porcentagem em sequência.\n\n**O que facilita:** contas exatas.\n\n**O que dificulta:** lembrar das duas etapas; quem para na escala marca B."
        + nota(137) + inep(137),
        "Peça que os alunos desenhem a planta da sala em escala e depois a reduzam numa copiadora, recalculando as medidas.",
        "Projetos de móveis planejados são feitos em programas que permitem imprimir em várias escalas.",
        recsp(137),
        fontes(137)),
    "138": mc(
        "A roda-gigante London Eye tem diâmetro de **443 pés**. Sabe-se que **1 pé = 12 polegadas** e **1 polegada = 2,54 cm**.\n\nA pergunta: qual medida, em metros, mais se aproxima do diâmetro?",
        "1. Em polegadas: 443 · 12 = 5 316 polegadas.\n2. Em centímetros: 5 316 · 2,54 = 13 502,64 cm.\n3. Em metros: 13 502,64 ÷ 100 ≈ **135 m**.\n\nResposta **D**.",
        {"A": "53 sai de esquecer a conversão de polegada para centímetro: 443 · 12 ÷ 100 = 53,16.",
         "B": "94 sai de dividir por 12 em vez de multiplicar: 443 ÷ 12 · 2,54 ≈ 93,8.",
         "C": "113 sai de usar 10 polegadas por pé: 443 · 10 · 2,54 ÷ 100 ≈ 112,5.",
         "E": "Não encontramos erro de conversão que dê 145; o valor é cerca de 7% maior que o correto."},
        "Converta em cadeia: pé → polegada (× 12) → centímetro (× 2,54) → metro (÷ 100).",
        recs(138),
        [cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Conversão de pés para metros"),
         cl(MAT, NUM, "razões e proporções", "Fatores de conversão em cadeia")],
        "**Objetivo:** converter unidades de comprimento.\n\n**O que facilita:** os fatores são dados no enunciado (questão facílima para o INEP).\n\n**O que dificulta:** fazer as três conversões na ordem certa."
        + nota(138) + inep(138),
        "Peça que os alunos meçam a altura de cada um em centímetros e convertam para pés e polegadas, como nos documentos dos EUA.",
        "Telas de TV e celulares ainda são vendidas no Brasil com tamanho em polegadas.",
        recsp(138),
        fontes(138)),
    "139": mc(
        "Uma cisterna de **6 000 L** é esvaziada em **3 h**. Na 1ª hora, só uma bomba funciona; nas 2 horas seguintes, outra bomba é ligada junto. O gráfico mostra o volume: de 6 000 L (t = 0) a **5 000 L** (t = 1 h) e depois a **0 L** (t = 3 h), em dois segmentos de reta.\n\nA pergunta: qual a vazão da bomba ligada no início da 2ª hora?",
        "1. Primeira bomba (1ª hora): 6 000 − 5 000 = **1 000 L/h**.\n2. As duas juntas (2 horas): 5 000 L ÷ 2 h = **2 500 L/h**.\n3. Segunda bomba: 2 500 − 1 000 = **1 500 L/h**.\n\nResposta **C**.",
        {"A": "1 000 L/h é a vazão da **primeira** bomba.",
         "B": "1 250 L/h é a metade de 2 500: divide a vazão conjunta igualmente entre as duas bombas, o que não é o caso.",
         "D": "2 000 L/h é a média geral (6 000 ÷ 3), que mistura os dois trechos.",
         "E": "2 500 L/h é a vazão das **duas bombas juntas**."},
        "A inclinação de cada trecho do gráfico é a vazão naquele período. Depois, subtraia a vazão da primeira bomba.",
        recs(139),
        [cl(MAT, ALG, "gráficos e funções", "Função afim por partes: vazão como taxa de variação"),
         cl(MAT, NUM, "relações de dependência entre grandezas", "Vazão em litros por hora")],
        "**Objetivo:** ler a taxa de variação num gráfico.\n\n**O que facilita:** os pontos B e C têm valores claros.\n\n**O que dificulta:** lembrar que a primeira bomba continua ligada; quem esquece marca E."
        + nota(139) + inep(139),
        "Monte com a turma um experimento com duas garrafas furadas e cronômetro para medir vazões.",
        "Cisternas são usadas no semiárido brasileiro para guardar água da chuva em programas como o Um Milhão de Cisternas.",
        recsp(139),
        fontes(139)),
    "140": mc(
        "Quatro atletas fizeram três pesagens. O quadro traz, para cada um, as pesagens, a média, a mediana e o **desvio padrão**: I = 4,90; II = 8,49; III = 4,08; IV = 7,87. A primeira luta será entre o atleta **mais regular** e o **menos regular**.\n\nA pergunta: quais atletas lutam primeiro?",
        "O **desvio padrão** mede o quanto os valores se afastam da média: quanto menor, mais regular.\n- Mais regular: menor desvio → **III** (4,08).\n- Menos regular: maior desvio → **II** (8,49).\n\nResposta **C** (II e III).",
        {"A": "I e III são os dois **mais** regulares (menores desvios).",
         "B": "I e IV não são o mais e o menos regular: seus desvios (4,90 e 7,87) não são o menor nem o maior.",
         "D": "II e IV são os dois **menos** regulares (e também os de menor e maior **mediana**, 65 e 77).",
         "E": "III e IV têm a menor e a maior **média** (70 e 73): escolhe pela média, que não mede regularidade. O maior desvio é o de II."},
        "Regularidade se mede pela dispersão, e a dispersão do quadro é o desvio padrão.",
        recs(140),
        [cl(MAT, EST, "desvios e variância", "Desvio padrão como medida de regularidade"),
         cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Média e mediana não medem dispersão")],
        "**Objetivo:** escolher a medida estatística adequada.\n\n**O que facilita:** o desvio já vem calculado.\n\n**O que dificulta:** o quadro traz também média e mediana, que podem distrair."
        + nota(140) + inep(140),
        "Peça que dois grupos joguem dardos e comparem a regularidade calculando o desvio padrão das distâncias ao alvo.",
        "Atletas de luta fazem cortes de peso antes das pesagens, prática discutida por médicos por causa dos riscos à saúde.",
        recsp(140),
        fontes(140)),
    "141": mc(
        "Pneus têm a marcação **abc/deRfg**: abc = largura (mm); de = 100 × altura/largura; fg = diâmetro interno (polegadas). As opções: 175/65R15, 175/75R15, 175/80R15, 185/60R15 e 205/55R15. O dono quer o pneu de **menor altura**.\n\nA pergunta: qual marcação ele deve comprar?",
        "Altura = largura × de/100:\n- 175/65: 175 · 0,65 = 113,75 mm\n- 175/75: 131,25 mm\n- 175/80: 140 mm\n- 185/60: 185 · 0,60 = **111 mm**\n- 205/55: 205 · 0,55 = 112,75 mm\n\nA menor é a do **185/60R15**. Resposta **E**.",
        {"A": "205/55 tem a menor **razão** (55), mas a largura maior faz a altura ficar 112,75 mm, acima de 111 mm.",
         "B": "175/65 tem a menor largura, mas altura 113,75 mm.",
         "C": "175/75 tem altura 131,25 mm.",
         "D": "175/80 tem a maior altura (140 mm)."},
        "\"de\" não é a altura: é uma porcentagem da largura. Calcule a altura de cada pneu.",
        recs(141),
        [cl(MAT, NUM, "razões e proporções", "Razão altura/largura em pneus"),
         cl(MAT, NUM, "porcentagem e juros", "Percentual aplicado à largura")],
        "**Objetivo:** interpretar uma codificação e comparar grandezas.\n\n**O que facilita:** contas simples.\n\n**O que dificulta:** a armadilha A, de achar que a menor razão (55) dá a menor altura."
        + nota(141) + inep(141),
        "Peça que os alunos fotografem a lateral de pneus e calculem a altura de cada um.",
        "Trocar a medida do pneu sem autorização pode alterar o velocímetro e é infração de trânsito.",
        recsp(141),
        fontes(141)),
    "142": mc(
        "Num bairro em grade (ruas A a F paralelas, ruas 1 a 6 perpendiculares, quarteirões quadrados iguais), só se anda na horizontal e na vertical. A família quer um imóvel **à mesma distância de percurso** do trabalho da mãe (rua 6 com E), do consultório do pai (rua 2 com E) e da escola (rua 4 com A).\n\nA pergunta: em que cruzamento deve ficar o imóvel?",
        "A distância de percurso é o número de quarteirões andados na horizontal mais na vertical. Teste o cruzamento **4 com D**:\n- até 6/E: 2 + 1 = 3;\n- até 2/E: 2 + 1 = 3;\n- até 4/A: 0 + 3 = 3.\n\nTodas iguais a 3. Resposta **C**.\n\nConferência: o imóvel precisa estar na rua 4, a meio caminho entre as ruas 2 e 6; na rua 4, a distância até a escola (rua A) deve ser igual a 2 + distância até a rua E, e isso só ocorre na rua D.",
        {"A": "3/C: distâncias 5, 3 e 3.",
         "B": "4/C: distâncias 4, 4 e 2.",
         "D": "4/E: distâncias 2, 2 e 4.",
         "E": "5/C: distâncias 3, 5 e 3."},
        "Conte quarteirões na horizontal e na vertical (não em linha reta). Teste as alternativas.",
        recs(142),
        [cl(MAT, AG, "plano cartesiano", "Distância de percurso em malha quadriculada"),
         cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Equidistância em grade")],
        "**Objetivo:** localizar pontos e medir distâncias numa malha.\n\n**O que facilita:** dá para testar as alternativas.\n\n**O que dificulta:** quem mede em linha reta (e não pelo percurso) se confunde."
        + nota(142) + inep(142),
        "Use o mapa do bairro da escola para propor problemas de \"ponto de encontro\" equidistante.",
        "Aplicativos de transporte calculam rotas pela malha de ruas, não pela distância em linha reta.",
        recsp(142),
        fontes(142)),
    "143": mc(
        "O filho mais velho comprou o terreno da **Figura B**: um quadrilátero com dois catetos de **15 m** (ângulo reto entre eles) e, do outro lado, lados de **21 m** e **3 m** com ângulo reto entre si. O mais novo quer um terreno **retangular de mesma área**, com comprimento **7 m maior** que a largura (Figura A: lados x e x + 7).\n\nA pergunta: quais as medidas do terreno retangular?",
        "1. A diagonal que liga os vértices dos dois lados de 15 m divide a Figura B em dois triângulos retângulos. Confira: 15² + 15² = 450 e 21² + 3² = 450, a mesma diagonal.\n2. Área = 15·15/2 + 21·3/2 = 112,5 + 31,5 = **144 m²**.\n3. Retângulo: x(x + 7) = 144 → x² + 7x − 144 = 0 → x = (−7 + 25)/2 = **9**.\n4. Lados: **9 m e 16 m** (9·16 = 144).\n\nResposta **B**.",
        {"A": "7,5 × 14,5 = 108,75 m². Fica perto do que se obtém usando só o triângulo maior (112,5 m², que dá x ≈ 7,7), esquecendo o triângulo pequeno.",
         "C": "9,3 × 16,3 ≈ 151,6 m²; não achamos erro natural que leve a essa área.",
         "D": "10 e 17 dão um retângulo com o mesmo **perímetro** do terreno B (15 + 15 + 3 + 21 = 54 m = 2 · (10 + 17)), e não com a mesma área: 10 × 17 = 170 m².",
         "E": "13,5 × 20,5 ≈ 276,8 m², muito acima da área do terreno B (que cabe num quadrado de 15 × 15 = 225 m² mais um triângulo de 31,5 m²)."},
        "Divida a Figura B em dois triângulos retângulos pela diagonal. Depois resolva x(x + 7) = área.",
        recs(143),
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Área de quadrilátero dividido em triângulos retângulos"),
         cl(MAT, ALG, "equações e inequações", "Equação do 2º grau: x(x + 7) = 144")],
        "**Objetivo:** calcular área de figura composta e resolver equação do 2º grau.\n\n**O que facilita:** os valores dão raiz exata (Δ = 625).\n\n**O que dificulta:** enxergar a divisão em triângulos e lembrar de dividir por 2 a área do triângulo pequeno."
        + nota(143) + inep(143),
        "Desenhe a Figura B em papel quadriculado e peça que os alunos confirmem a área contando quadradinhos.",
        "Na compra de terrenos, a área registrada em cartório costuma vir calculada pela divisão do lote em triângulos.",
        recsp(143),
        fontes(143)),
    "144": mc(
        "Lucros (em milhões de reais) de 7 meses: I = 37, II = 33, III = 35, IV = 22, V = 30, VI = 35, VII = 25. A empresa vai repetir a compra de matéria-prima do mês cujo lucro **mais se aproximou da média**.\n\nA pergunta: qual mês?",
        "Média = (37 + 33 + 35 + 22 + 30 + 35 + 25) ÷ 7 = 217 ÷ 7 = **31**.\nO lucro mais próximo de 31 é **30**, do mês **V** (diferença 1; o mês II, com 33, fica a 2).\n\nResposta **D**.",
        {"A": "O mês I tem o maior lucro (37), a 6 da média.",
         "B": "O mês II (33) tem a mediana dos lucros e está a 2 da média; o mês V está mais perto.",
         "C": "O mês IV tem o menor lucro (22).",
         "E": "O mês VII (25) está a 6 da média."},
        "Calcule a média e compare a distância de cada lucro até ela.",
        recs(144),
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Média aritmética e valor mais próximo"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de tabela de lucros")],
        "**Objetivo:** calcular a média e compará-la com os dados.\n\n**O que facilita:** média inteira.\n\n**O que dificulta:** confundir média com mediana (33, mês II)."
        + nota(144) + inep(144),
        "Peça que a turma calcule média e mediana das próprias notas e discuta quando cada uma representa melhor o grupo.",
        "Empresas usam médias móveis de vendas e lucros para planejar compras e estoques.",
        recsp(144),
        fontes(144)),
    "145": mc(
        "A Lei 8.213/91 obriga empresas com mais de 1 000 empregados a ter **5%** dos cargos com pessoas reabilitadas ou com deficiência. A empresa tem **1 200** funcionários, **10** deles com esse perfil, e vai contratar **apenas** pessoas desse perfil.\n\nA pergunta: qual o número mínimo de contratações?",
        "Cada contratação aumenta também o total de funcionários. Com x contratados:\n(10 + x) ≥ 0,05 · (1 200 + x)\n10 + x ≥ 60 + 0,05x\n0,95x ≥ 50\nx ≥ 52,6 → **x = 53**.\n\nConferência: com 53, são 63 de 1 253 = 5,03% (com 52, seriam 62 de 1 252 = 4,95%). Resposta **E**.",
        {"A": "74 vem de **somar** os 10 que já existem em vez de descontá-los: x − 10 ≥ 0,05 · (1 200 + x) → 0,95x ≥ 70 → x ≥ 73,7 → 74.",
         "B": "70 soma os 10 que já existem aos 60 (5% de 1 200), em vez de descontá-los.",
         "C": "64 esquece os 10 que já existem, mas lembra que o total cresce: x ≥ 0,05 · (1 200 + x) → 0,95x ≥ 60 → x ≥ 63,2 → 64.",
         "D": "60 é 5% de 1 200: esquece os 10 que já existem e que o total cresce com as contratações."},
        "Monte a desigualdade com o total **depois** das contratações: (10 + x)/(1 200 + x) ≥ 5%.",
        recs(145),
        [cl(MAT, NUM, "porcentagem e juros", "Cota de 5% com total que aumenta"),
         cl(MAT, ALG, "equações e inequações", "Inequação do 1º grau")],
        "**Objetivo:** modelar uma porcentagem em que o total também muda.\n\n**O que facilita:** a lei vem no enunciado.\n\n**O que dificulta:** perceber que contratar aumenta o total; a conta \"60 − 10 = 50\" não está nas alternativas, mas 60 (D) atrai quem esquece os 10 já contratados."
        + nota(145) + inep(145),
        "Pesquise com a turma empresas da cidade e discuta como a Lei de Cotas para pessoas com deficiência é cumprida.",
        "A Lei 8.213/91 (Lei de Cotas) completou mais de 30 anos e ainda tem cumprimento parcial no Brasil, segundo fiscalizações do trabalho.",
        recsp(145),
        fontes(145)),
}

salvar(PROVA, F)
