#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 166 a 175 (Matemática).

Todas as contas (resposta e valores dos distratores) foram conferidas em Python antes de gravar.
"""
from base import cl, mc, salvar
from r2016reg_D2_comum import MAT, PROVA, fontes, inep, nota, recs, recsp

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
AG = "Conhecimentos algébricos/geométricos"
FUNC = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"

F = {
    "166": mc(
        "Uma galeria levará água da fonte **F = (−1, 1)** ao bairro **B = (1, −1)** (unidades em km). Dois projetos: um **segmento de reta** FB (passando pela origem) ou uma **semicircunferência** de diâmetro FB, contornando outros bairros. Construir 1 m em linha reta leva **1,0 h**; 1 m na semicircunferência leva **0,6 h**. Use π = 3 e √2 = 1,4.\n\nA pergunta: qual o menor tempo possível de construção?",
        "1. **Segmento:** FB = √(2² + 2²) = 2√2 ≈ 2,8 km = 2 800 m → 2 800 · 1,0 = **2 800 h**.\n2. **Semicircunferência:** raio = metade de FB = √2 ≈ 1,4 km; comprimento = π · r = 3 · 1,4 = 4,2 km = 4 200 m → 4 200 · 0,6 = **2 520 h**.\n3. O menor tempo é **2 520 h** (pela semicircunferência, apesar de ser mais longa).\n\nResposta **B**.",
        {"A": "1 260 h é a metade do tempo correto: usa um quarto de circunferência (2,1 km) em vez de meia.",
         "C": "2 800 h é o tempo pelo segmento de reta, que é maior.",
         "D": "3 600 h = 6 000 m · 0,6: usa raio 2 km na semicircunferência (por exemplo, tomando como raio a diferença de 2 km entre as abscissas de F e B), em vez de √2 ≈ 1,4 km.",
         "E": "Não achamos erro natural que leve a 4 000 h; o mais próximo seria 4 200 h, o comprimento da semicircunferência em metros multiplicado por 1,0 h."},
        "Calcule o comprimento de cada trajeto, converta para metros e multiplique pelo tempo de cada tipo. Compare.",
        recs(166),
        [cl(MAT, AG, "plano cartesiano", "Distância entre dois pontos"),
         cl(MAT, GEO, "circunferências", "Comprimento de semicircunferência")],
        "**Objetivo:** comparar dois trajetos considerando comprimento e custo por metro.\n\n**O que facilita:** π = 3 e √2 = 1,4 deixam contas simples.\n\n**O que dificulta:** perceber que o caminho mais longo pode ser o mais rápido; quem para no segmento marca C."
        + nota(166) + inep(166),
        "Peça que a turma calcule o tempo de dois caminhos até a escola com velocidades diferentes (a pé e de bicicleta).",
        "Obras de saneamento usam métodos sem abertura de valas, mais caros por metro, para evitar desapropriações e interdições.",
        recsp(166),
        fontes(166)),
    "167": mc(
        "A entrada de um túnel tem o contorno da parábola **y = 9 − x²** (eixo x no chão, eixo y no eixo de simetria). A área sob uma parábola assim é **2/3 da área do retângulo** de mesma base e mesma altura.\n\nA pergunta: qual a área da tampa de concreto?",
        "1. **Base:** a parábola toca o chão em y = 0 → x² = 9 → x = ±3; base = 6 m.\n2. **Altura:** em x = 0, y = 9 m.\n3. **Retângulo:** 6 · 9 = 54 m².\n4. **Área:** 2/3 · 54 = **36 m²**.\n\nResposta **C**.",
        {"A": "18 m² usa base 3 (só metade, de 0 a 3): 2/3 · 3 · 9.",
         "B": "Não achamos erro natural que leve a 20 m².",
         "D": "Não achamos erro natural que leve a 45 m²; o valor fica entre a área correta (36) e a do retângulo (54).",
         "E": "54 m² é a área do retângulo, sem aplicar os 2/3."},
        "Ache onde a parábola toca o chão (y = 0) para ter a base; a altura é o valor de y em x = 0.",
        recs(167),
        [cl(MAT, ALG, FUNC, "Raízes e vértice da função quadrática"),
         cl(MAT, GEO, "comprimentos, áreas e volumes", "Área sob arco de parábola (2/3 do retângulo)")],
        "**Objetivo:** extrair base e altura de uma função quadrática.\n\n**O que facilita:** o enunciado dá a fórmula da área.\n\n**O que dificulta:** lembrar que a base vai de −3 a 3 (6 m), e não de 0 a 3."
        + nota(167) + inep(167),
        "Desenhe a parábola em papel quadriculado e conte os quadradinhos para conferir a regra dos 2/3.",
        "Túneis e pontes em arco usam formas parabólicas pela boa distribuição de esforços.",
        recsp(167),
        fontes(167)),
    "168": mc(
        "Uma senha tem **4 caracteres**: **2 algarismos** e **2 letras** (maiúsculas ou minúsculas, que são diferentes entre si), em qualquer posição. O alfabeto tem 26 letras.\n\nA pergunta: quantas senhas são possíveis?",
        "1. **Posições:** escolher quais 2 das 4 posições serão algarismos: C(4,2) = 4!/(2!·2!) = **6**.\n2. **Algarismos:** 10 · 10 = 10².\n3. **Letras:** 26 maiúsculas + 26 minúsculas = 52 opções por posição → 52².\n4. Total: **10² · 52² · 4!/(2!·2!)**.\n\nResposta **E**.",
        {"A": "Usa 26 letras (ignora maiúsculas e minúsculas) e não conta as posições.",
         "B": "Conta bem algarismos e letras, mas esquece que eles podem ocupar posições diferentes.",
         "C": "4!/2! = 12 conta posições demais: só divide pela troca entre os algarismos, e não também pela troca entre as letras (o certo é 6).",
         "D": "Conta as posições, mas usa 26 letras, esquecendo que maiúscula e minúscula são diferentes."},
        "Faça em três partes: onde ficam os algarismos, quais algarismos e quais letras (contando maiúsculas e minúsculas).",
        recs(168),
        [cl(MAT, NUM, "princípios de contagem", "Princípio multiplicativo com escolha de posições"),
         cl(MAT, NUM, "princípios de contagem", "Permutação com repetição: 4!/(2!·2!)")],
        "**Objetivo:** combinar princípio multiplicativo e permutação com repetição.\n\n**O que facilita:** as alternativas mostram as partes da conta.\n\n**O que dificulta:** lembrar das posições e das 52 letras ao mesmo tempo."
        + nota(168) + inep(168),
        "Peça que a turma liste as 6 posições possíveis (AALL, ALAL...) para uma senha de 2 algarismos e 2 letras.",
        "Senhas mais longas e com mais tipos de caracteres são recomendadas porque o número de combinações cresce muito.",
        recsp(168),
        fontes(168)),
    "169": mc(
        "O gráfico de concentração de renda de uma empresa: eixo x = % de funcionários (do menor para o maior salário), eixo y = % da massa salarial. A linha é formada por dois segmentos, de (0, 0) a **P = (90, y)** e de P a (100, 100). **A** é a área entre a diagonal e a linha; **B** é a área abaixo da linha. O **Índice de Gini** é A/(A + B). A meta é Gini = **0,3**.\n\nA pergunta: qual deve ser o percentual da massa salarial recebido pelos **10% de maior salário**?",
        "1. A + B = triângulo abaixo da diagonal = 100 · 100 / 2 = **5 000**.\n2. Gini = 0,3 → A = 0,3 · 5 000 = **1 500** → B = **3 500**.\n3. B (abaixo da linha) = triângulo de 0 a 90 + trapézio de 90 a 100:\nB = 90 · y/2 + (y + 100) · 10/2 = 45y + 5y + 500 = 50y + 500.\n4. 50y + 500 = 3 500 → y = **60**: os 90% de menor salário recebem 60% da massa.\n5. Os 10% de maior salário recebem 100 − 60 = **40%**.\n\nResposta **A**.",
        {"B": "Com 20%, os 90% receberiam 80%: B = 4 500, Gini = 0,1.",
         "C": "60% é a parte dos **90%** de menor salário (a ordenada de P), não dos 10% do topo.",
         "D": "30% é o valor do Gini (0,3) escrito como percentual; com ele, B = 4 000 e Gini = 0,2.",
         "E": "70% é 1 − 0,3; com ele, B = 2 000 e Gini = 0,6."},
        "Escreva a área B em função da altura y do ponto P, use A + B = 5 000 e Gini = 0,3.",
        recs(169),
        [cl(MAT, AG, "plano cartesiano", "Áreas de triângulo e trapézio no plano cartesiano"),
         cl(MAT, EST, "representação e análise de dados", "Curva de Lorenz e índice de Gini")],
        "**Objetivo:** modelar áreas para atingir um valor de índice.\n\n**O que facilita:** as figuras são triângulos e trapézio.\n\n**O que dificulta:** foi a questão mais difícil da prova segundo o INEP (nota equivalente acima de 1 800); exige montar B em função de y e lembrar que a pergunta é sobre os 10% do topo (quem acha y = 60 e para marca C)."
        + nota(169) + inep(169),
        "Peça que os alunos montem a curva de Lorenz com dados de renda do IBGE e estimem o Gini do Brasil.",
        "O Brasil segue entre os países com maior desigualdade de renda do mundo segundo o índice de Gini divulgado pelo IBGE e pelo Banco Mundial.",
        recsp(169),
        fontes(169)),
    "170": mc(
        "Um ascensorista registra quem entra e sai do elevador na primeira subida, do térreo (de onde partem **ele e mais três pessoas**) ao 5º andar:\n- entram: térreo 4, 1º 4, 2º 1, 3º 2, 4º 2, 5º 2;\n- saem: térreo 0, 1º 3, 2º 1, 3º 2, 4º 0, 5º 6.\n\nA pergunta: qual é a **moda** do número de pessoas no elevador durante a subida?",
        "Número de pessoas depois de cada parada:\n- térreo: 4 (ele + 3)\n- 1º: 4 + 4 − 3 = **5**\n- 2º: 5 + 1 − 1 = **5**\n- 3º: 5 + 2 − 2 = **5**\n- 4º: 5 + 2 − 0 = 7\n- 5º: 7 + 2 − 6 = 3\n\nO valor que mais se repete é **5**. Resposta **D**.",
        {"A": "2 é a moda do número de pessoas que **entram** (2, 2, 2 nos andares 3, 4 e 5), não do número dentro do elevador.",
         "B": "3 é o número de pessoas no elevador só depois do 5º andar; aparece uma vez.",
         "C": "4 seria a moda se o ascensorista não fosse contado (3, 4, 4, 4, 6, 2).",
         "E": "6 seria a moda se o ascensorista fosse contado duas vezes (somado aos 4 que entram no térreo)."},
        "Monte uma linha com o total de pessoas após cada andar. Depois veja qual número aparece mais.",
        recs(170),
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Moda de uma sequência construída a partir de tabela"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Entradas e saídas acumuladas")],
        "**Objetivo:** construir os dados certos antes de calcular a moda.\n\n**O que facilita:** contas pequenas.\n\n**O que dificulta:** a tabela não mostra o número de pessoas dentro do elevador; é preciso calculá-lo."
        + nota(170) + inep(170),
        "Proponha que a turma registre entradas e saídas da cantina num intervalo e calcule a moda de pessoas presentes.",
        "Contadores de passageiros em ônibus e metrôs usam registros de entrada e saída como estes para planejar a frota.",
        recsp(170),
        fontes(170)),
    "171": mc(
        "Tabela do IBGE com a população residente (total, capital e interior) das cinco grandes regiões em 1940 e 2000. Para o **Nordeste**: capitais com **1 270 729** habitantes em 1940 e **10 162 346** em 2000.\n\nA pergunta: qual o valor mais próximo do aumento percentual da população das capitais do Nordeste?",
        "1. Razão: 10 162 346 ÷ 1 270 729 ≈ **8,0** (a população ficou cerca de 8 vezes maior).\n2. Aumento: 8,0 − 1 = 7,0 → **700%**.\n\nResposta **D**.",
        {"A": "Não achamos na tabela uma conta natural que dê 125% para o Nordeste.",
         "B": "231% é o aumento da população **total** do Nordeste (47 741 711 ÷ 14 434 080 ≈ 3,31 → 231%), não das capitais.",
         "C": "331% vem da razão da população total (≈ 3,31) lida como percentual de aumento.",
         "E": "800% é a razão (≈ 8 vezes) tomada como aumento; falta descontar os 100% iniciais."},
        "Se algo fica 8 vezes maior, aumentou quanto por cento? (Dica: dobrar é aumentar 100%.)",
        recs(171),
        [cl(MAT, NUM, "porcentagem e juros", "Aumento percentual a partir de uma razão"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de tabela do censo")],
        "**Objetivo:** calcular aumento percentual a partir de uma tabela.\n\n**O que facilita:** a razão é quase exatamente 8.\n\n**O que dificulta:** E é a armadilha principal (confundir \"8 vezes\" com \"aumento de 800%\"); B e C usam a coluna errada."
        + nota(171) + inep(171),
        "Use dados do Censo 2022 da sua região e peça que a turma calcule o aumento percentual entre dois censos.",
        "O Censo 2022 mostrou o crescimento mais lento da população brasileira desde o primeiro recenseamento.",
        recsp(171),
        fontes(171)),
    "172": mc(
        "Um bloco de madeira tem furos com base **quadrada (Q, lado 4 cm)**, **retangular (R, 3 cm × 4 cm)** e **triangular equilátera (T, lado 6,8 cm)**. Falta um furo **circular**. O marceneiro não quer que as outras peças caibam no furo circular nem que a peça circular caiba nos outros furos. Serras disponíveis: (I) 3,8 cm; (II) 4,7 cm; (III) 5,6 cm; (IV) 7,2 cm; (V) 9,4 cm. Use √2 = 1,4 e √3 = 1,7.\n\nA pergunta: qual serra ele deve usar?",
        "**Para as outras peças não entrarem no círculo**, o diâmetro tem de ser menor que a maior medida de cada uma:\n- diagonal do quadrado: 4√2 ≈ 5,6 cm;\n- diagonal do retângulo: √(3² + 4²) = 5 cm;\n- diâmetro do círculo que passa pelos vértices do triângulo: 2 · 6,8/√3 = 2 · 6,8/1,7 = 8 cm.\nLogo, diâmetro **menor que 5 cm**.\n\n**Para a peça circular não entrar nos outros furos**, o diâmetro tem de ser maior que o maior círculo que cabe em cada furo:\n- no quadrado: 4 cm; no retângulo: 3 cm;\n- no triângulo: 2 · 6,8/(2√3) = 6,8/1,7 = 4 cm.\nLogo, diâmetro **maior que 4 cm**.\n\nEntre 4 e 5 cm, só a serra **II (4,7 cm)**. Resposta **B**.",
        {"A": "3,8 cm: a peça circular caberia no furo quadrado (4 cm) e no triangular.",
         "C": "5,6 cm: a peça retangular (diagonal 5 cm) caberia no furo circular.",
         "D": "7,2 cm: as peças quadrada e retangular caberiam no furo circular.",
         "E": "9,4 cm: todas as outras peças caberiam no furo circular (até a triangular, que precisa de 8 cm)."},
        "Ache o intervalo de diâmetros: maior que o maior círculo que cabe nos furos e menor que a menor diagonal das peças.",
        recs(172),
        [cl(MAT, GEO, "circunferências", "Círculo inscrito e circunscrito a polígonos"),
         cl(MAT, GEO, "relações métricas nos triângulos", "Diagonais e altura do triângulo equilátero")],
        "**Objetivo:** usar circunferências inscritas e circunscritas para tomar uma decisão.\n\n**O que facilita:** as aproximações dão valores redondos (4 e 8 cm no triângulo).\n\n**O que dificulta:** são duas condições ao mesmo tempo e cinco figuras para analisar."
        + nota(172) + inep(172),
        "Recorte as peças em papelão e teste fisicamente quais passam por furos circulares de vários tamanhos.",
        "Brinquedos de encaixe de formas são usados no desenvolvimento infantil justamente para trabalhar essas relações.",
        recsp(172),
        fontes(172)),
    "173": mc(
        "O gráfico mostra, em 24 horas, os níveis de duas substâncias no sangue: **A** (curva grossa) e **B** (curva fina), ambas oscilando; uma linha tracejada marca o **nível mínimo de A**. O parâmetro da dieta semanal é o número de vezes em que os níveis de A e B ficam **iguais e maiores que o mínimo de A**. O padrão se repete todos os dias.\n\nA pergunta: qual o valor do parâmetro para uma semana?",
        "1. Num dia, as curvas se cruzam **4 vezes**.\n2. Em **2** desses cruzamentos, o encontro acontece exatamente no mínimo de A (sobre a linha tracejada): não contam, porque o nível precisa ser **maior** que o mínimo.\n3. Restam **2 cruzamentos por dia** acima do mínimo.\n4. Na semana: 2 · 7 = **14**.\n\nResposta **E**.",
        {"A": "28 = 4 · 7: conta todos os cruzamentos, inclusive os que ocorrem no mínimo de A.",
         "B": "21 = 3 · 7: conta três cruzamentos por dia.",
         "C": "2 é o valor de **um dia**, não da semana.",
         "D": "7 = 1 · 7: conta só um cruzamento por dia."},
        "Marque no gráfico os pontos em que as curvas se cruzam e veja quais estão acima da linha tracejada.",
        recs(173),
        [cl(MAT, ALG, "gráficos e funções", "Interseção de curvas periódicas"),
         cl(MAT, ALG, "relações no ciclo trigonométrico e funções trigonométricas", "Funções periódicas: repetição diária")],
        "**Objetivo:** ler interseções num gráfico e aplicar uma condição.\n\n**O que facilita:** o padrão se repete e basta multiplicar por 7.\n\n**O que dificulta:** excluir os cruzamentos que ocorrem exatamente no mínimo de A (A é a armadilha)."
        + nota(173) + inep(173),
        "Mostre gráficos de glicemia ao longo do dia e discuta o que significam picos e vales.",
        "Sensores contínuos de glicose geram gráficos parecidos e ajudam pessoas com diabetes a ajustar a dieta.",
        recsp(173),
        fontes(173)),
    "174": mc(
        "Um paciente recebe **5 frascos de 800 mL** de soro em **24 h**. Nas **4 primeiras horas**, recebe **40%** do total. Cada mL tem **12 gotas**.\n\nA pergunta: quantas gotas por minuto ele recebe **depois das 4 primeiras horas**?",
        "1. Total: 5 · 800 = **4 000 mL**.\n2. Nas 4 primeiras horas: 40% → 1 600 mL. Restam **2 400 mL**.\n3. Tempo restante: 24 − 4 = 20 h = **1 200 min**.\n4. Volume por minuto: 2 400 ÷ 1 200 = 2 mL/min → 2 · 12 = **24 gotas/min**.\n\nResposta **C**.",
        {"A": "16 = 1 600 · 12 ÷ 1 200: usa os 40% (que já foram aplicados) nas 20 horas restantes.",
         "B": "20 = 2 400 · 12 ÷ 1 440: divide pelas 24 h inteiras, em vez das 20 h restantes.",
         "D": "34 ≈ 4 000 · 12 ÷ 1 440 = 33,3: distribui todo o soro igualmente nas 24 h.",
         "E": "40 = 4 000 · 12 ÷ 1 200: põe o volume total nas 20 h restantes."},
        "Desconte o que foi dado nas 4 primeiras horas e divida o resto pelos minutos que sobram.",
        recs(174),
        [cl(MAT, NUM, "porcentagem e juros", "Porcentagem do volume total"),
         cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Conversão: mL, gotas, horas e minutos")],
        "**Objetivo:** resolver problema com várias unidades.\n\n**O que facilita:** contas exatas.\n\n**O que dificulta:** usar o volume e o tempo **restantes**; cada combinação errada dá uma alternativa."
        + nota(174) + inep(174),
        "Convide um profissional de enfermagem para mostrar como se calcula o gotejamento de soro.",
        "O cálculo de gotejamento é conteúdo obrigatório nos cursos de enfermagem, e bombas de infusão fazem esse controle automaticamente.",
        recsp(174),
        fontes(174)),
    "175": mc(
        "Um artista quer retratar os polígonos que aparecem quando um **plano corta uma pirâmide regular de base quadrada**.\n\nA pergunta: que polígonos são possíveis?",
        "A pirâmide de base quadrada tem **5 faces** (4 triângulos + o quadrado da base). Um plano corta cada face no máximo uma vez, então a seção pode ter de 3 a 5 lados:\n- **triângulo:** plano que corta três faces perto do vértice ou um plano vertical que passa pelo vértice;\n- **quadrado:** plano paralelo à base;\n- **trapézio:** plano vertical paralelo a um lado da base, ou plano inclinado que corta duas faces laterais opostas e a base;\n- **quadrilátero irregular:** plano inclinado que corta as quatro faces laterais sem ser paralelo à base;\n- **pentágono:** plano inclinado que corta a base e as quatro faces laterais.\n\nResposta **E**.",
        {"A": "Só considera cortes paralelos à base.",
         "B": "Esquece os trapézios e os cortes inclinados.",
         "C": "Esquece os quadriláteros irregulares e o pentágono.",
         "D": "Esquece o pentágono, que aparece quando o plano corta as cinco faces."},
        "Quantas faces a pirâmide tem? Um plano pode cortar quantas delas ao mesmo tempo?",
        recs(175),
        [cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Secções planas de pirâmide de base quadrada"),
         cl(MAT, GEO, "posições de retas", "Interseção de plano com faces de um sólido")],
        "**Objetivo:** visualizar secções planas de um sólido.\n\n**O que facilita:** as alternativas são cumulativas.\n\n**O que dificulta:** imaginar o pentágono; é uma das questões mais difíceis da prova (\"dificílima\" para o INEP)."
        + nota(175) + inep(175),
        "Molde pirâmides de massinha e corte-as com fio de náilon em várias inclinações para ver as secções.",
        "Tomografias produzem imagens de secções planas do corpo, a mesma ideia aplicada à medicina.",
        recsp(175),
        fontes(175)),
}

salvar(PROVA, F)
