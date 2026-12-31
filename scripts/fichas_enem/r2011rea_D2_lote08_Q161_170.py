#!/usr/bin/env python3
"""ENEM 2011, 2ª aplicação, 2º dia (caderno 6): fichas das questões 161 a 170 (Matemática)."""
from base import cl, mc, salvar
from r2011rea_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 31/12/2026 (finais da lista docs/status/listas/descomplica_2011rea_D2.txt).
# Nas 10, a frase "A resposta correta da questão N ... é a alternativa X" traz a mesma letra do banco
# (na Q163, D: o banco usa D por decisão da Roberta de 20/12, e não o B do gabarito oficial).
registrar("161", "uma-escola-tem-um-terreno-vazio-no-formato-retangular-cujo-perimetro-e-40-m-onde-se-pretende/")
registrar("162", "observe-os-dados-da-tabela-seguinte-sobre-o-numero-de-ocorrencias-de-acidente-de-trabalho-no-brasil/")
registrar("163", "uma-cidade-possui-um-reservatorio-de-agua-c1-na-forma-de-um-cilindro-circular-reto-com-5-metros-de/")
registrar("164", "em-uma-cidade-cada-inauguracao-de-predios-orientacao-da-prefeitura-por-meio-de-uma-lei/")
registrar("165", "um-curso-preparatorio-oferece-aulas-de-8-disciplinas-distintas-um-aluno-ao-se-matricular/")
registrar("166", "um-administrador-de-um-campo-de-futebol-deseja-recobri-lo-com-um-tipo-de-grama-que-em-condicoes/")
registrar("167", "fabricas-de-pneus-utilizam-se-de-modelos-matematicos-proprios-em-sua-producao-para-adaptacao/")
registrar("168", "no-brasil-costumamos-medir-temperaturas-utilizando-escala-celsius-os-paises-de-lingua-inglesa/")
registrar("169", "um-pesquisador-analisava-duas-culturas-diferentes-com-o-objetivo-de-verificar-como-ocorria/")
registrar("170", "o-salario-minimo-menor-salario-que-um-trabalhador-pode-receber-e-estabelecido-por-lei-e-reavalia/")

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
AG = "Conhecimentos algébricos/geométricos"
OPER = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
RAZ = "razões e proporções"
PORC = "porcentagem e juros"
DEP = "relações de dependência entre grandezas"
DADOS = "representação e análise de dados"
PROB = "noções de probabilidade"
AREAS = "comprimentos, áreas e volumes"
FIG = "características das figuras geométricas planas e espaciais"
GRAF = "gráficos e funções"
FUNC = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"
INEQ = "equações e inequações"
SEM_CONTA = "Não identificamos a conta que leva a esse valor com os dados do enunciado."

F = {
    "161": mc(
        "Uma escola tem um terreno vazio retangular, com perímetro de 40 m, onde quer fazer uma única construção que aproveite o máximo de área possível.\n\nA pergunta: segundo o engenheiro, qual seria a obra ideal para atingir o máximo de área do terreno?",
        "Com perímetro 40 m, os lados x e y somam 20 m. A área x · y é máxima quando os lados são iguais: o quadrado de 10 m por 10 m, com **100 m²**.\n\nComo exemplos: 8 × 12 = 96 m²; 5 × 15 = 75 m²; 10 × 10 = 100 m². A obra que aproveita a área máxima é **um pátio com 100 m²**. Resposta **D**.",
        {"A": "Cabe no terreno, mas usa só 8 m² dos 100 m² possíveis.",
         "B": "Cabe no terreno, mas usa só 16 m² dos 100 m² possíveis.",
         "C": "Cabe no terreno, mas usa só 36 m² dos 100 m² possíveis.",
         "E": "Nenhum retângulo de perímetro 40 m tem 160 m²: a área máxima possível é 100 m²."},
        "Experimente retângulos com perímetro 40 m: 1 × 19, 5 × 15, 8 × 12, 10 × 10. Qual tem a maior área?",
        recs("161"),
        [cl(MAT, GEO, AREAS, "Área máxima com perímetro fixo"),
         cl(MAT, ALG, FUNC, "Máximo de função do 2º grau")],
        prof("161",
             "reconhecer que, entre retângulos de mesmo perímetro, o quadrado tem a maior área.",
             "basta testar alguns retângulos para ver o padrão.",
             "E atrai quem multiplica sem conferir se a área é possível; o aluno precisa justificar por que 100 m² é o máximo.",
             "A H22 pede utilizar conhecimentos algébricos/geométricos como recurso para a construção de argumentação; aqui o passo decisivo é argumentar que a área x(20 − x) é máxima em x = 10."),
        "Peça que os alunos usem um barbante de 40 cm para formar retângulos diferentes num papel quadriculado e anotem as áreas.",
        "Arquitetos calculam a área útil de um terreno para planejar o que pode ser construído nele.",
        recsp("161"),
        fontes("161")),
    "162": mc(
        "Tabela de acidentes de trabalho registrados no Brasil em 2004, por sexo e grupo de idade (Dataprev). Alguns dados: total geral **458 824** acidentes (355 608 homens e 103 216 mulheres); de 25 a 29 anos, 88 463 no total, sendo **69 561 homens** e 18 902 mulheres. O risco de acidente de um grupo é a probabilidade experimental calculada a partir desses dados.\n\nA pergunta: qual é o risco aproximado de um acidentado ser um homem com idade entre 25 e 29 anos?",
        "O espaço de referência são todos os acidentados: 458 824.\n\nCasos favoráveis: homens de 25 a 29 anos, 69 561.\n\nProbabilidade = 69 561 ÷ 458 824 ≈ 0,152 ≈ **15%**. Resposta **A**.",
        {"B": "É 18 902 ÷ 103 216 ≈ 18%: a fração de mulheres de 25 a 29 anos entre as mulheres acidentadas.",
         "C": "É 69 561 ÷ 355 608 ≈ 20%: divide só pelo total de homens, e não pelo total de acidentados.",
         "D": "É 355 608 ÷ 458 824 ≈ 78%: a fração de homens entre todos os acidentados, sem considerar a idade.",
         "E": "É 69 561 ÷ 88 463 ≈ 79%: a fração de homens entre os acidentados de 25 a 29 anos, e não entre todos."},
        "Entre todos os acidentados, quantos são homens de 25 a 29 anos? Divida pelo total geral.",
        recs("162"),
        [cl(MAT, EST, PROB, "Probabilidade experimental a partir de tabela"),
         cl(MAT, EST, DADOS, "Leitura de tabela de dupla entrada")],
        prof("162",
             "calcular a probabilidade de um acidentado pertencer a um grupo, usando o total geral como base.",
             "os dados necessários estão numa só linha e no total da tabela.",
             "cada alternativa errada corresponde a uma base diferente (total de homens, total do grupo de idade, total de mulheres); o aluno precisa escolher o total geral.",
             "A H28 pede resolver situação-problema que envolva conhecimentos de estatística e probabilidade; aqui o passo decisivo é escolher o espaço de referência certo: todos os acidentados."),
        "Peça que os alunos calculem, com a mesma tabela, a probabilidade de um acidentado ser mulher de 20 a 24 anos e comparem com a dos homens.",
        "A Comunicação de Acidente de Trabalho (CAT) é o documento usado para registrar o acidente junto ao INSS.",
        recsp("162"),
        fontes("162")),
    "163": mc(
        "Uma cidade tem um reservatório de água C₁ em forma de cilindro circular reto, com 5 m de altura e capacidade para 100 m³. Foi construído outro reservatório, C₂, com o mesmo formato e a mesma altura, mas com o raio da base igual ao dobro do raio de C₁.\n\nA pergunta: qual é a razão entre os volumes de C₁ e de C₂?",
        "O volume do cilindro é V = π · r² · h. Com a mesma altura e o raio dobrado:\n\nV₂ = π · (2r)² · h = 4 · π · r² · h = 4 · V₁.\n\nRazão V₁ ÷ V₂ = V₁ ÷ (4 · V₁) = **1/4**. Resposta **D**.\n\nObservação: o gabarito oficial divulgado pelo INEP para esta questão é a alternativa B (razão 1), mas a conta mostra que a razão é 1/4. Neste banco, a resposta considerada é a D.",
        {"A": "É a razão entre os raios ao contrário (C₂ tem o dobro do raio); o volume não cresce na mesma proporção do raio.",
         "B": "Razão 1 quer dizer volumes iguais; mas C₂ tem raio maior e a mesma altura, então tem volume maior. (Esta é a letra do gabarito oficial.)",
         "C": "É a razão entre os raios (r ÷ 2r); o volume depende do raio ao quadrado.",
         "E": "Seria a razão se o raio e a altura dobrassem (2³ = 8); aqui só o raio dobra."},
        "Na fórmula V = π · r² · h, o que acontece com o volume se só o raio dobra?",
        recs("163"),
        [cl(MAT, GEO, AREAS, "Volume do cilindro"),
         cl(MAT, NUM, RAZ, "Razão entre volumes")],
        prof("163",
             "perceber que, com a mesma altura, o volume do cilindro é proporcional ao quadrado do raio.",
             "a fórmula do volume do cilindro é conhecida.",
             "C atrai quem acha que o volume dobra junto com o raio; a capacidade de 100 m³ é um dado que não entra na conta.",
             "A H10 pede identificar relações entre grandezas e unidades de medida; aqui o passo decisivo é ver que o volume varia com o quadrado do raio.",
             extra="O gabarito oficial do INEP é B. Este banco usa D, que é o valor correto da razão (1/4), por decisão registrada em 20/12/2026. Vale discutir com a turma por que B não pode estar certa."),
        "Peça que os alunos encham de água dois copos cilíndricos de mesma altura e raios diferentes e comparem os volumes com a fórmula.",
        "Caixas-d'água cilíndricas são vendidas por capacidade em litros, que depende do diâmetro e da altura.",
        recsp("163"),
        fontes("163")),
    "164": mc(
        "Numa cidade, uma lei de incentivo à cultura pede uma obra de arte na entrada de cada prédio novo, em troca de abatimento em impostos. No edifício das Acácias, o artista fez um quadro com 12 mosaicos retangulares iguais, de 12 cm por 6 cm cada, em 2 fileiras de 6 (cada mosaico em pé: 6 cm de largura e 12 cm de altura). No quadro há dois losangos com as mesmas pontas de cima e de baixo, no meio do quadro: um maior, cujas pontas laterais são os meios das bordas do quadro, e um menor, cujas pontas laterais estão a um mosaico das bordas. A parte sombreada é a região entre os dois losangos.\n\nA pergunta: qual é a área da figura sombreada?",
        "O quadro tem 6 × 6 = 36 cm de largura e 2 × 12 = 24 cm de altura.\n- Losango maior: diagonais de 36 cm e 24 cm → área = 36 × 24 ÷ 2 = **432 cm²**;\n- losango menor: diagonais de 24 cm (36 − 2 × 6) e 24 cm → área = 24 × 24 ÷ 2 = **288 cm²**.\n\nÁrea sombreada = 432 − 288 = **144 cm²**. Resposta **C**.\n\n(Outra forma: são 4 triângulos sombreados, cada um com base 6 cm e altura 12 cm: 4 × 36 = 144 cm².)",
        {"A": "É a área de um só dos quatro triângulos sombreados (6 × 12 ÷ 2 = 36 cm²).",
         "B": "É a área de dois dos quatro triângulos sombreados, ou seja, só de um lado do quadro.",
         "D": "É a área do losango menor (a parte branca do meio), e não a da parte sombreada.",
         "E": "É a área do losango maior inteiro, incluindo a parte branca do meio."},
        "Calcule a área do losango maior e a do menor (diagonal × diagonal ÷ 2). A parte sombreada é a diferença.",
        recs("164"),
        [cl(MAT, GEO, AREAS, "Área de losango e de triângulo"),
         cl(MAT, GEO, FIG, "Decomposição de figuras planas")],
        prof("164",
             "calcular a área sombreada como diferença entre as áreas de dois losangos (ou soma de quatro triângulos).",
             "a malha dos mosaicos dá as medidas das diagonais.",
             "o aluno precisa ver que o mosaico está em pé (6 cm de largura) e montar as medidas do quadro inteiro; cada alternativa errada é uma parte da figura.",
             "A H8 pede resolver situação-problema que envolva conhecimentos geométricos de espaço e forma; aqui o passo decisivo é decompor a região sombreada em figuras de área conhecida."),
        "Peça que os alunos desenhem o quadro em papel quadriculado, recortem os quatro triângulos sombreados e verifiquem que eles formam dois mosaicos inteiros.",
        "Leis de incentivo à cultura permitem que empresas e pessoas abatam parte do imposto ao patrocinar projetos culturais.",
        recsp("164"),
        fontes("164")),
    "165": mc(
        "Um curso preparatório tem 8 disciplinas; o aluno escolhe de 3 a 8. A mensalidade é P(n) = 980 − 1 680/n reais, em que n é o número de disciplinas. Alex pode pagar no máximo R$ 720,00 pela mensalidade do filho, Júlio.\n\nA pergunta: qual é o número máximo de disciplinas que Júlio pode escolher sem estourar o orçamento?",
        "A mensalidade aumenta com o número de disciplinas. É preciso P(n) ≤ 720:\n\n980 − 1 680/n ≤ 720 → 1 680/n ≥ 260 → n ≤ 1 680 ÷ 260 ≈ 6,46.\n\nConferindo: P(6) = 980 − 280 = **R$ 700,00** (cabe); P(7) = 980 − 240 = R$ 740,00 (estoura). O máximo é **6 disciplinas**. Resposta **C**.",
        {"A": "Com 3 disciplinas a mensalidade é R$ 420,00: cabe no orçamento, mas não é o máximo.",
         "B": "Com 4 disciplinas a mensalidade é R$ 560,00: cabe no orçamento, mas não é o máximo.",
         "D": "Com 7 disciplinas a mensalidade é R$ 740,00, acima dos R$ 720,00.",
         "E": "Com 8 disciplinas a mensalidade é R$ 770,00, acima dos R$ 720,00."},
        "Calcule a mensalidade para 6 e para 7 disciplinas. Qual delas passa de R$ 720,00?",
        recs("165"),
        [cl(MAT, ALG, INEQ, "Inequação com função racional"),
         cl(MAT, ALG, FUNC, "Valor de uma função")],
        prof("165",
             "resolver a inequação P(n) ≤ 720 e escolher o maior número inteiro de disciplinas.",
             "dá para testar os valores de n de 3 a 8.",
             "o aluno precisa perceber que P cresce com n (o termo subtraído diminui) e arredondar 6,46 para baixo.",
             "A H23 pede avaliar propostas de intervenção na realidade utilizando conhecimentos algébricos; aqui o passo decisivo é usar a fórmula para avaliar quantas disciplinas cabem no orçamento."),
        "Peça que os alunos montem uma tabela de P(n) para n de 3 a 8 e calculem o preço por disciplina em cada caso.",
        "Cursos e escolas costumam dar desconto por disciplina para quem se matricula em mais matérias, como sugere a fórmula.",
        recsp("165"),
        fontes("165")),
    "166": mc(
        "Um administrador quer recobrir um campo de futebol com uma grama cujo crescimento, em condições normais, segue o gráfico: de 0 a 5 cm nas 2 primeiras semanas, de 5 a 11 cm da semana 2 à semana 5, e depois quase não cresce. O campo deve estar pronto em 11 de junho de 2012, com a grama medindo no mínimo 7 cm.\n\nA pergunta: até que dia, no máximo, a grama deve ser plantada?",
        "Da semana 2 à 5, a grama cresce 6 cm em 3 semanas: **2 cm por semana**.\n\nEla chega a 5 cm na semana 2 e precisa de mais 2 cm: mais 1 semana. Chega a 7 cm em **3 semanas = 21 dias**.\n\n11 de junho − 21 dias = **21 de maio de 2012** (maio tem 31 dias: 11 de junho menos 11 dias é 31 de maio; menos mais 10, 21 de maio). Resposta **B**.",
        {"A": SEM_CONTA,
         "C": "Usa o ritmo das duas primeiras semanas (2,5 cm por semana) o tempo todo: 7 ÷ 2,5 = 2,8 semanas ≈ 19 dias.",
         "D": "Conta 3 dias em vez de 3 semanas.",
         "E": SEM_CONTA},
        "No gráfico, quanto a grama cresce por semana entre a semana 2 e a 5? Em que semana ela chega a 7 cm?",
        recs("166"),
        [cl(MAT, ALG, GRAF, "Gráfico de função definida por partes"),
         cl(MAT, NUM, DEP, "Taxa de crescimento")],
        prof("166",
             "ler o gráfico por partes, achar quando a grama chega a 7 cm e contar os dias para trás no calendário.",
             "o gráfico tem pontos marcados (2, 5) e (5, 11).",
             "o crescimento muda de ritmo na semana 2, e a contagem de dias precisa atravessar o fim de maio.",
             "A H24 pede utilizar informações expressas em gráficos ou tabelas para fazer inferências; aqui o passo decisivo é usar a taxa do segundo trecho do gráfico para achar as 3 semanas."),
        "Peça que os alunos plantem sementes de feijão, meçam a altura a cada dois dias e construam o gráfico do crescimento.",
        "Os gramados de estádios são mantidos por equipes que controlam a altura de corte da grama.",
        recsp("166"),
        fontes("166")),
    "167": mc(
        "Fabricantes de pneus usam o índice de carga, ligado à carga máxima que o pneu suporta. A tabela de um fabricante mostra, para os índices de 70 a 80, as cargas: 70 → 335 kg; 71 → 345; 72 → 355; 73 → 365; 74 → 375; 75 → 387; 76 → 400; 77 → 412; 78 → 425; 79 → 437; 80 → 450. Entre 70 e 74, o comportamento é regular.\n\nA pergunta: qual equação representa a dependência entre o índice de carga (I) e a carga máxima (C), em kg, no intervalo de 70 a 74?",
        "De 70 a 74, cada aumento de 1 no índice aumenta a carga em 10 kg: C = 10 · I + b. Com I = 70 e C = 335: 335 = 700 + b → b = −365. Então C = 10I − 365.\n\nIsolando I: 10I = C + 365 → **I = C/10 + 36,5**.\n\nConferindo: C = 375 → I = 37,5 + 36,5 = 74. Resposta **B**.",
        {"A": "Com C = 335 dá I = 33,5 − 70, um valor negativo, e não 70.",
         "C": "Com C = 335 dá I = 33,5 − 328, um valor negativo, e não 70.",
         "D": "Com C = 335 dá I = 3 350 − 3 280 = 70, mas com C = 345 dá 170, e não 71: troca o papel de I e C na taxa de variação.",
         "E": "Com C = 335 dá I = 3 350 − 70 = 3 280, e não 70."},
        "Quanto a carga aumenta a cada ponto do índice? Escreva C em função de I e depois isole I. Confira com um par da tabela.",
        recs("167"),
        [cl(MAT, ALG, FUNC, "Função do 1º grau a partir de tabela"),
         cl(MAT, NUM, DEP, "Taxa de variação constante")],
        prof("167",
             "obter a lei da função do 1º grau a partir da tabela e escrever I em função de C.",
             "a taxa de variação (10 kg por ponto) aparece logo na tabela.",
             "a pergunta pede I em função de C, e não o contrário; conferir cada alternativa com um par da tabela evita erros.",
             "A H24 pede utilizar informações expressas em gráficos ou tabelas para fazer inferências; aqui o passo decisivo é ler a regularidade de 70 a 74 e transformá-la em equação."),
        "Peça que os alunos verifiquem se a equação de 70 a 74 também vale de 75 a 80 e expliquem por que não.",
        "Os pneus trazem gravados na lateral o índice de carga e o índice de velocidade.",
        recsp("167"),
        fontes("167")),
    "168": mc(
        "No Brasil, medimos temperaturas na escala Celsius; os países de língua inglesa usam a Fahrenheit. A relação entre as duas é F = C × 1,8 + 32.\n\nA pergunta: qual gráfico representa essa relação? As alternativas mostram: (A) uma reta decrescente que corta o eixo F em 32 e o eixo C em 1,8; (B) uma reta crescente que corta o eixo F em 32 e o eixo C em −17,8; (C) uma reta crescente que corta o eixo F em −32 e o eixo C em 1,8; (D) uma curva crescente que parte de 1,8 no eixo F; (E) uma curva que cresce cada vez mais devagar e passa por 32 no eixo F.",
        "F = 1,8C + 32 é uma função do 1º grau: o gráfico é uma **reta**. O coeficiente 1,8 é positivo, então ela é **crescente**.\n- Com C = 0: F = **32** (corta o eixo F em 32);\n- com F = 0: 1,8C = −32 → C ≈ **−17,8** (corta o eixo C em −17,8).\n\nÉ o gráfico da alternativa **B**. Resposta **B**.",
        {"A": "A reta é decrescente; mas o coeficiente 1,8 é positivo, então F aumenta quando C aumenta.",
         "C": "A reta corta o eixo F em −32; mas com C = 0 temos F = +32.",
         "D": "É uma curva; a relação é do 1º grau, e o gráfico é uma reta.",
         "E": "É uma curva; a relação é do 1º grau, e o gráfico é uma reta."},
        "Que tipo de gráfico tem uma função F = a · C + b? Quanto vale F quando C = 0? E C quando F = 0?",
        recs("168"),
        [cl(MAT, ALG, FUNC, "Gráfico da função do 1º grau"),
         cl(MAT, AG, "plano cartesiano", "Pontos de corte com os eixos")],
        prof("168",
             "reconhecer o gráfico da função do 1º grau pelo sinal do coeficiente e pelos pontos de corte nos eixos.",
             "duas alternativas são curvas e saem logo.",
             "o aluno precisa calcular o corte no eixo C (−17,8), que não está escrito na fórmula; A e C usam os números da fórmula no lugar errado.",
             "A H15 pede identificar a relação de dependência entre grandezas; aqui o passo decisivo é reconhecer a relação linear crescente e calcular os pontos (0, 32) e (−17,8, 0)."),
        "Peça que os alunos convertam temperaturas de uma previsão do tempo para Fahrenheit e marquem os pontos num gráfico, conferindo que ficam numa reta.",
        "Os Estados Unidos estão entre os poucos países que ainda usam a escala Fahrenheit no dia a dia.",
        recsp("168"),
        fontes("168")),
    "169": mc(
        "Um pesquisador acompanhou o número de bactérias em duas culturas ao longo do tempo. O gráfico mostra as curvas da colônia I (linha contínua) e da colônia II (linha pontilhada) de 0 a 20 minutos: as duas começam perto de 3; até 10 minutos a I fica um pouco acima; as curvas se cruzam perto de 10 minutos (cerca de 30 bactérias) e de novo perto de 15 minutos (cerca de 55); no fim, a I chega a 75 e a II a 60.\n\nA pergunta: em que intervalo de tempo o número de bactérias da colônia II foi maior que o da colônia I?",
        "A colônia II fica acima da I entre os dois pontos em que as curvas se cruzam: **de 10 a 15 minutos**. Antes de 10 e depois de 15 minutos, a colônia I tem mais bactérias. Resposta **B**.",
        {"A": "De 0 a 10 minutos, a curva da colônia I está acima da II.",
         "C": "De 15 a 20 minutos, a colônia I volta a ficar acima e termina com 75, contra 60 da II.",
         "D": "O gráfico vai só até 20 minutos; 30 a 55 são valores do eixo do número de bactérias, e não do tempo.",
         "E": "O gráfico vai só até 20 minutos; 55 a 75 são valores do eixo do número de bactérias, e não do tempo."},
        "Onde as duas curvas se cruzam? Entre esses pontos, qual curva está mais alta?",
        recs("169"),
        [cl(MAT, ALG, GRAF, "Comparação de curvas num gráfico"),
         cl(MAT, EST, DADOS, "Leitura de gráfico cartesiano")],
        prof("169",
             "comparar duas curvas e identificar o intervalo em que uma está acima da outra.",
             "os pontos de cruzamento estão em valores redondos do eixo do tempo.",
             "D e E atraem quem lê os números do eixo vertical como tempo.",
             "A H20 pede interpretar gráfico cartesiano que represente relações entre grandezas; aqui o passo decisivo é localizar os cruzamentos e ver qual curva fica por cima entre eles."),
        "Peça que os alunos comparem num gráfico o número de alunos de duas turmas ao longo dos meses e identifiquem os intervalos em que uma supera a outra.",
        "Laboratórios usam curvas de crescimento de bactérias para estudar o efeito de antibióticos.",
        recsp("169"),
        fontes("169")),
    "170": mc(
        "O salário-mínimo é estabelecido por lei e reavaliado todos os anos com base no custo de vida. Série histórica (Banco Central): 1994, R$ 70,00; 1999, R$ 136,00; 2003, R$ 240,00; 2008, R$ 415,00.\n\nA pergunta: que número inteiro representa, aproximadamente, o aumento do salário-mínimo de 1994 a 2008, em pontos percentuais?",
        "Aumento em reais: 415 − 70 = **345**.\n\nEm porcentagem do valor de 1994: 345 ÷ 70 ≈ 4,93 = **493%**. Resposta **E**.",
        {"A": "É 2008 − 1994 = 14: o número de anos do período, e não o aumento.",
         "B": SEM_CONTA,
         "C": SEM_CONTA,
         "D": SEM_CONTA},
        "Quanto o salário aumentou em reais de 1994 a 2008? Que porcentagem esse aumento representa do valor de 1994?",
        recs("170"),
        [cl(MAT, NUM, PORC, "Aumento percentual"),
         cl(MAT, EST, DADOS, "Leitura de série histórica em tabela")],
        prof("170",
             "calcular o aumento percentual entre o primeiro e o último valor da tabela.",
             "só dois valores da tabela entram na conta.",
             "o aluno precisa dividir o aumento pelo valor inicial (70), e não pelo final; e um aumento de quase 6 vezes dá mais de 100%.",
             "A H25 pede resolver problema com dados apresentados em tabelas ou gráficos; aqui o passo decisivo é calcular (415 − 70) ÷ 70."),
        "Peça que os alunos pesquisem o salário-mínimo atual e calculem o aumento percentual desde 2008.",
        "O valor do salário-mínimo é reajustado todo ano por decreto do governo federal.",
        recsp("170"),
        fontes("170")),
}

if __name__ == "__main__":
    salvar(PROVA, F)
