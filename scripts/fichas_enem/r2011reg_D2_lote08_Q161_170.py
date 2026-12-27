#!/usr/bin/env python3
"""ENEM 2011, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 161 a 170 (Matemática)."""
from base import cl, mc, salvar
from r2011reg_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 27/12/2026 (endereços da lista docs/status/listas/descomplica_2011_D2.txt).
# Em todas as 10, a frase "A resposta correta da questão N ... é a alternativa X" traz o número certo da questão
# e a letra do gabarito oficial.
registrar("161", "cerca-de-20-milhoes-de-brasileiros-vivem-na-regiao-coberta-pela-caatinga-em-quase-800-mil-km/")
registrar("162", "o-numero-mensal-de-passagens-de-uma-determinada-empresa-aerea-aumentou-no-ano-passado-nas-seguintes/")
registrar("163", "rafael-mora-no-centro-de-uma-cidade-e-decidiu-se-mudar-por-recomendacoes-medicas/")
registrar("164", "muitas-medidas-podem-ser-tomadas-em-nossas-casas-visando-utilizacao-racional-de-energia-eletrica/")
registrar("165", "o-atletismo-e-um-dos-esportes-que-mais-se-identificam-com-o-espirito-olimpico-figura-ilustra-uma/")
registrar("166", "nos-ultimos-cinco-anos-32-mil-mulheres-de-20-24-anos-foram-internadas-nos-hospitais-sus/")
registrar("167", "e-possivel-usar-agua-ou-comida-para-atrair-aves-e-observa-las-muitas-pessoas-costumam-usar-agua/")
registrar("168", "em-um-jogo-disputado-em-uma-mesa-de-sinuca-ha-16-bolas-1-branca-e-15-coloridas/")
registrar("169", "figura-apresenta-informacoes-biometricas-de-um-homem-duilio-e-de-uma-mulher-sandra/")
registrar("170", "todo-o-pais-passa-pela-primeira-fase-de-campanha-de-vacinacao-contra-gripe-suina-h1n1/")

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
OPER = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
RAZ = "razões e proporções"
DEP = "relações de dependência entre grandezas"
SEQ = "sequências e progressões"
CONT = "princípios de contagem"
ESC = "grandezas, unidades de medida e escalas"
VOL = "comprimentos, áreas e volumes"
CIRC = "circunferências"
DADOS = "representação e análise de dados"
PROB = "noções de probabilidade"

F = {
    "161": mc(
        "Texto do WWF (2010): cerca de **20 milhões de brasileiros** vivem na região coberta pela caatinga, em quase **800 mil km²**. Quando não chove, o sertanejo e sua família caminham quilômetros em busca da água dos açudes.\n\nA pergunta: qual é a densidade demográfica da região, em habitantes por km²?\n\nA) 250\nB) 25\nC) 2,5\nD) 0,25\nE) 0,025",
        "Densidade demográfica é o número de habitantes dividido pela área:\n20 000 000 ÷ 800 000 = 200 ÷ 8 = **25 habitantes por km²**.\n\nResposta **B**.",
        {"A": "Erra a quantidade de zeros por um fator de 10 para mais.",
         "C": "Erra a quantidade de zeros por um fator de 10 para menos.",
         "D": "Erra a quantidade de zeros por um fator de 100 para menos.",
         "E": "Divide a área pela população em vez da população pela área, além de errar os zeros."},
        "Corte os zeros em comum: 20 milhões têm seis zeros e 800 mil têm cinco. Quanto sobra para dividir?",
        recs("161"),
        [cl(MAT, NUM, RAZ, "Densidade demográfica como razão"),
         cl(MAT, NUM, OPER, "Divisão com números grandes")],
        prof("161",
             "calcular a densidade demográfica dividindo a população pela área.",
             "a divisão fica simples depois de cortar os zeros (200 ÷ 8).",
             "o aluno precisa escrever \"milhões\" e \"mil\" com os zeros certos; cada alternativa errada corresponde a um erro de zeros.",
             "A H3 pede resolver situação-problema envolvendo conhecimentos numéricos; aqui o passo decisivo é transformar \"20 milhões\" e \"800 mil\" em números e simplificar."),
        "Peça que os alunos pesquisem a população e a área do próprio município no site do IBGE e calculem a densidade demográfica.",
        "A caatinga é o único bioma exclusivamente brasileiro.",
        recsp("161"),
        fontes("161")),
    "162": mc(
        "Uma empresa aérea vendeu **33 000** passagens em janeiro, **34 500** em fevereiro e **36 000** em março. O padrão de crescimento se manteve nos meses seguintes.\n\nA pergunta: quantas passagens foram vendidas em julho?\n\nA) 38 000\nB) 40 500\nC) 41 000\nD) 42 000\nE) 48 000",
        "A cada mês, as vendas aumentam **1 500** (34 500 − 33 000 = 1 500; 36 000 − 34 500 = 1 500). É uma progressão aritmética.\n\nDe janeiro a julho são 6 aumentos:\n33 000 + 6 × 1 500 = 33 000 + 9 000 = **42 000**.\n\n(Mês a mês: abril 37 500, maio 39 000, junho 40 500, julho 42 000.) Resposta **D**.",
        {"A": "Não segue o padrão de aumento de 1 500 por mês.",
         "B": "É o valor de junho, um mês antes de julho.",
         "C": "Não segue o padrão: os valores da sequência terminam em 000 ou 500, alternando.",
         "E": "Resulta de contar aumentos demais (10 em vez de 6)."},
        "Quanto aumenta de um mês para o outro? Continue a sequência até julho.",
        recs("162"),
        [cl(MAT, NUM, SEQ, "Progressão aritmética")],
        prof("162",
             "identificar o padrão de crescimento constante e continuar a sequência.",
             "a razão (1 500) é clara, e dá para escrever mês a mês até julho.",
             "o aluno pode errar a contagem dos meses e parar em junho (B).",
             "A H2 pede identificar padrões numéricos ou princípios de contagem; aqui o passo decisivo é reconhecer o aumento constante de 1 500 e contar seis aumentos até julho."),
        "Peça que os alunos criem uma sequência com aumento constante a partir de uma situação real (economia mensal, por exemplo) e calculem o valor no 12º mês.",
        "A Agência Nacional de Aviação Civil (Anac) divulga mensalmente o número de passageiros transportados pelas companhias aéreas no Brasil.",
        recsp("162"),
        fontes("162")),
    "163": mc(
        "Rafael mora no Centro e vai se mudar para uma de quatro regiões: Rural, Comercial, Residencial Urbano ou Residencial Suburbano. O médico recomendou uma região com temperatura de \"ilha de calor\" **abaixo de 31 °C**. O gráfico (perfil da ilha de calor urbana) mostra, com escalas em °F e °C, as temperaturas aproximadas: Rural, menos de 30 °C; Comercial, um pouco acima de 31 °C; Centro, acima de 33 °C; Residencial Urbano, perto de 30 °C; Residencial Suburbano, menos de 30 °C.\n\nA pergunta: escolhendo ao acaso uma das outras regiões, qual a probabilidade de ser adequada?\n\nA) 1/5\nB) 1/4\nC) 2/5\nD) 3/5\nE) 3/4",
        "As \"outras regiões\" são **4** (o Centro, onde ele já mora, fica de fora).\n\nAbaixo de 31 °C pela escala em °C do gráfico: **Rural, Residencial Urbano e Residencial Suburbano** (3 regiões). A Comercial fica acima de 31 °C.\n\nProbabilidade = casos favoráveis ÷ casos possíveis = **3/4**. Resposta **E**.",
        {"A": "Conta só uma região adequada e inclui o Centro no total (1/5).",
         "B": "Conta só uma região adequada (1/4).",
         "C": "Conta duas regiões adequadas e inclui o Centro no total (2/5).",
         "D": "Conta as três regiões adequadas, mas inclui o Centro no total (3/5); ele não é uma das \"outras\" regiões."},
        "Quantas são as \"outras\" regiões, sem contar o Centro? Use a escala em °C, à direita do gráfico.",
        recs("163"),
        [cl(MAT, EST, PROB, "Probabilidade simples"),
         cl(MAT, EST, DADOS, "Leitura de gráfico com duas escalas")],
        prof("163",
             "ler um gráfico com duas escalas e calcular uma probabilidade simples.",
             "a conta final é uma fração com números pequenos.",
             "o gráfico tem escalas em °F e em °C, e o aluno precisa usar a de °C; também precisa excluir o Centro do total (D é essa armadilha).",
             "A H30 pede avaliar propostas de intervenção na realidade utilizando conhecimentos de estatística e probabilidade; aqui o passo decisivo é definir o espaço amostral como as quatro outras regiões."),
        "Peça que os alunos meçam a temperatura em pontos diferentes da escola (pátio com cimento, área com árvores, sala) e discutam a ideia de ilha de calor.",
        "Ilhas de calor são áreas urbanas mais quentes que o entorno por causa do asfalto, do concreto e da falta de vegetação; arborizar as cidades ajuda a reduzi-las.",
        recsp("163"),
        fontes("163")),
    "164": mc(
        "Um chuveiro de **4 800 W** consome 4,8 kW por hora de uso. Uma pessoa toma **dois banhos por dia, de 10 minutos cada**.\n\nA pergunta: quanto ela consumirá em **sete dias**?\n\nA) 0,8\nB) 1,6\nC) 5,6\nD) 11,2\nE) 33,6",
        "Tempo de banho por dia: 2 × 10 min = 20 min = **1/3 de hora**.\nConsumo por dia: 4,8 × 1/3 = **1,6** (kWh).\nEm sete dias: 1,6 × 7 = **11,2**.\n\nResposta **D**.\n\n(O enunciado usa \"kW\", mas a energia consumida se mede em quilowatt-hora, kWh: potência vezes tempo.)",
        {"A": "É o consumo de um só banho (4,8 × 1/6 h).",
         "B": "É o consumo de um só dia, não de sete.",
         "C": "Considera um banho por dia: 0,8 × 7.",
         "E": "Multiplica 4,8 por 7, como se a pessoa tomasse uma hora de banho por dia."},
        "Quantos minutos de banho por dia? Que fração de uma hora isso representa?",
        recs("164"),
        [cl(MAT, NUM, DEP, "Consumo proporcional ao tempo"),
         cl(MAT, GEO, ESC, "Potência, tempo e energia (kWh)")],
        prof("164",
             "calcular o consumo de energia a partir da potência e do tempo de uso.",
             "os números são redondos (20 minutos é 1/3 de hora).",
             "o aluno precisa converter minutos em horas e lembrar dos dois banhos e dos sete dias; cada alternativa errada esquece uma dessas etapas.",
             "A H16 pede resolver situação-problema que envolva a variação de grandezas, direta ou inversamente proporcionais; aqui o passo decisivo é transformar 20 minutos em 1/3 de hora.",
             extra="Nota ao professor: o enunciado diz \"4,8 kW por hora\" e pede o consumo \"em kW\"; vale comentar com a turma que potência se mede em kW e energia consumida, em kWh."),
        "Peça que os alunos levantem a potência dos aparelhos de casa (etiqueta) e calculem o consumo mensal de cada um, comparando com a conta de luz.",
        "O chuveiro elétrico costuma estar entre os aparelhos que mais consomem energia nas casas brasileiras.",
        recsp("164"),
        fontes("164")),
    "165": mc(
        "A figura mostra uma pista de atletismo com oito raias, largura total de 9,76 m, formada por duas retas paralelas de **84,39 m** e dois semicírculos iguais; o raio interno indicado é **36,5 m**. As raias são numeradas do centro da pista (raia 1) para a borda externa (raia 8).\n\nA pergunta: se todos os atletas partissem do mesmo ponto e dessem uma volta completa, qual corredor seria beneficiado?\n\nA) 1\nB) 4\nC) 5\nD) 7\nE) 8",
        "As retas têm o mesmo tamanho em todas as raias. A diferença está nas curvas: cada volta inclui dois semicírculos, que juntos formam uma circunferência de comprimento **2πr**. Quanto menor o raio, menor a volta.\n\nA raia 1 é a mais interna, com o menor raio (36,5 m); a raia 8 é a mais externa. Partindo do mesmo ponto, o corredor da **raia 1** percorre a menor distância e é beneficiado. Resposta **A**.\n\n(Por isso, nas provas com curvas, os atletas das raias externas largam mais à frente.)",
        {"B": "Uma raia intermediária tem volta maior que a da raia 1.",
         "C": "Uma raia intermediária tem volta maior que a da raia 1.",
         "D": "A raia 7 está perto da borda externa e tem uma das voltas mais longas.",
         "E": "A raia 8 é a mais externa: tem o maior raio e a volta mais longa; seria a mais prejudicada."},
        "As retas são iguais para todos. Nas curvas, quem corre por dentro ou por fora percorre menos?",
        recs("165"),
        [cl(MAT, GEO, CIRC, "Comprimento da circunferência e raio"),
         cl(MAT, GEO, VOL, "Perímetro da pista")],
        prof("165",
             "comparar o comprimento das voltas em raias com raios diferentes.",
             "a ideia é intuitiva para quem já correu em pista.",
             "o aluno precisa saber que a raia 1 é a mais interna e que o comprimento da circunferência cresce com o raio.",
             "A H9 pede utilizar conhecimentos geométricos de espaço e forma na seleção de argumentos propostos como solução de problemas do cotidiano; aqui o passo decisivo é ligar o raio menor da raia interna à volta mais curta."),
        "Peça que os alunos calculem o comprimento da volta na raia 1 e na raia 8 (com o raio interno de 36,5 m e o externo de cerca de 36,5 + 9,76 m) e expliquem por que a largada é escalonada.",
        "Nas pistas oficiais de atletismo, a volta na raia 1, medida a 30 cm da borda interna, tem 400 m.",
        recsp("165"),
        fontes("165")),
    "166": mc(
        "Revista Época (2010): nos últimos cinco anos, **32 mil mulheres** de 20 a 24 anos foram internadas no SUS por AVC; entre os homens da mesma idade, foram **28 mil**. Suponha que, nos próximos cinco anos, haja **acréscimo de 8 mil** internações de mulheres e que o acréscimo de homens ocorra **na mesma proporção**.\n\nA pergunta: quantos homens seriam internados por AVC nos próximos cinco anos?\n\nA) 4 mil\nB) 9 mil\nC) 21 mil\nD) 35 mil\nE) 39 mil",
        "O acréscimo das mulheres, em proporção: 8 ÷ 32 = **1/4** (25%).\n\nAcréscimo dos homens na mesma proporção: 28 × 1/4 = **7 mil**.\n\nInternações de homens: 28 + 7 = **35 mil**. Resposta **D**.",
        {"A": "Não corresponde ao acréscimo proporcional (7 mil) nem ao total.",
         "B": "Não corresponde ao acréscimo proporcional (7 mil) nem ao total.",
         "C": "Subtrai o acréscimo em vez de somar: 28 − 7 = 21.",
         "E": "Não segue a proporção: somaria 11 mil a 28 mil."},
        "Que fração de 32 mil são 8 mil? Aplique a mesma fração aos 28 mil e some.",
        recs("166"),
        [cl(MAT, NUM, RAZ, "Acréscimo proporcional"),
         cl(MAT, NUM, "porcentagem e juros", "Aumento de 25%")],
        prof("166",
             "aplicar a mesma proporção de aumento a outra quantidade.",
             "a proporção é simples (8 de 32 é 1/4).",
             "o aluno pode responder só o acréscimo (7 mil, que não está nas alternativas) ou somar os mesmos 8 mil aos homens (36 mil, também ausente); precisa somar o acréscimo proporcional ao valor original.",
             "A H16 pede resolver situação-problema que envolva a variação de grandezas, direta ou inversamente proporcionais; aqui o passo decisivo é transformar \"mesma proporção\" em 1/4 de 28 mil."),
        "Peça que os alunos comparem dois aumentos: \"mais 8 mil\" e \"mais 25%\". Em que situações os dois dão o mesmo resultado?",
        "O SAMU atende pelo telefone 192; nos sintomas de AVC (boca torta, fraqueza de um lado do corpo, fala enrolada), procurar atendimento rápido reduz as sequelas.",
        recsp("166"),
        fontes("166")),
    "167": mc(
        "Texto da Ciência Hoje das Crianças (1996): para atrair beija-flores, usa-se água com açúcar, sempre na proporção de **uma parte de açúcar para cinco partes de água**; em dias quentes, a água deve ser trocada de duas a três vezes, e o excesso de açúcar pode fazer mal à ave. Um copo cilíndrico de **10 cm de altura e 4 cm de diâmetro** será enchido completamente com a mistura. Use π = 3.\n\nA pergunta: quanta água deve ser usada?\n\nA) 20 mL\nB) 24 mL\nC) 100 mL\nD) 120 mL\nE) 600 mL",
        "**Volume do copo** (cilindro): V = π · r² · h, com raio = 4 ÷ 2 = 2 cm:\nV = 3 · 2² · 10 = 3 · 4 · 10 = **120 cm³ = 120 mL**.\n\n**Divisão da mistura:** 1 parte de açúcar + 5 de água = **6 partes**. Cada parte vale 120 ÷ 6 = 20 mL.\nÁgua: 5 × 20 = **100 mL**. Resposta **C**.",
        {"A": "É a quantidade de açúcar (1 parte), não de água.",
         "B": "Resulta de dividir 120 por 5, como se o total tivesse 5 partes.",
         "D": "É o volume do copo inteiro, que inclui o açúcar.",
         "E": "Resulta de multiplicar o volume do copo por 5."},
        "Calcule o volume do copo. Depois lembre: a mistura tem 1 + 5 = 6 partes. Quantas delas são de água?",
        recs("167"),
        [cl(MAT, GEO, VOL, "Volume do cilindro"),
         cl(MAT, NUM, RAZ, "Divisão em partes proporcionais")],
        prof("167",
             "calcular o volume de um cilindro e dividi-lo na proporção da mistura.",
             "com π = 3 e raio 2, o volume sai inteiro (120 mL).",
             "duas armadilhas: usar o diâmetro no lugar do raio e esquecer que a mistura tem 6 partes no total (1 + 5), não 5.",
             "A H12 pede resolver situação-problema que envolva medidas de grandezas; aqui o passo decisivo é dividir o volume total em 6 partes e tomar 5 delas."),
        "Peça que os alunos meçam um copo cilíndrico de casa, calculem o volume e confiram enchendo-o com um copo medidor.",
        "O Brasil tem dezenas de espécies de beija-flores; eles são importantes polinizadores de muitas plantas.",
        recsp("167"),
        fontes("167")),
    "168": mc(
        "Numa mesa de sinuca há 15 bolas coloridas, numeradas de 1 a 15 pontos, e uma branca. O jogador precisa encaçapar **duas** bolas coloridas cuja soma seja o número que escolheu antes da jogada. Arthur escolhe **12**, Bernardo **17** e Caio **22**.\n\nA pergunta: quem tem a maior probabilidade de ganhar?\n\nA) Arthur, pois a soma que escolheu é a menor\nB) Bernardo, com 7 possibilidades, contra 4 de Arthur e 4 de Caio\nC) Bernardo, com 7 possibilidades, contra 5 de Arthur e 4 de Caio\nD) Caio, com 10 possibilidades, contra 5 de Arthur e 8 de Bernardo\nE) Caio, pois a soma que escolheu é a maior",
        "Conte os pares de bolas **diferentes** (de 1 a 15) que dão cada soma:\n- **12** (Arthur): 1+11, 2+10, 3+9, 4+8, 5+7 → **5** pares (6+6 não vale: só há uma bola 6)\n- **17** (Bernardo): 2+15, 3+14, 4+13, 5+12, 6+11, 7+10, 8+9 → **7** pares\n- **22** (Caio): 7+15, 8+14, 9+13, 10+12 → **4** pares (11+11 não vale)\n\nBernardo tem mais possibilidades. Resposta **C**.",
        {"A": "Uma soma menor não garante mais possibilidades; Arthur tem 5 pares, menos que Bernardo.",
         "B": "Acerta Bernardo, mas conta 4 pares para Arthur; são 5.",
         "D": "Caio tem só 4 pares, porque as bolas vão até 15.",
         "E": "Uma soma maior não garante mais possibilidades; Caio tem o menor número de pares."},
        "Liste os pares para cada soma. Lembre que só há uma bola de cada número e que a maior é a 15.",
        recs("168"),
        [cl(MAT, NUM, CONT, "Contagem de pares com soma dada"),
         cl(MAT, EST, PROB, "Comparação de probabilidades")],
        prof("168",
             "contar os pares de bolas que dão cada soma para comparar probabilidades.",
             "as listas são curtas e dá para escrevê-las todas.",
             "o aluno precisa lembrar que não há bolas repetidas (6+6 e 11+11 não valem) e que a maior bola é a 15; B e D trazem contagens erradas.",
             "A H29 pede utilizar conhecimentos de estatística e probabilidade como recurso para a construção de argumentação; aqui o passo decisivo é listar os pares de forma organizada, sem repetir bolas."),
        "Peça que os alunos descubram qual soma de duas bolas (de 1 a 15) tem mais possibilidades e expliquem o padrão que encontraram.",
        "A sinuca é praticada no Brasil com regras que variam de região para região; a modalidade internacional mais conhecida é o snooker.",
        recsp("168"),
        fontes("168")),
    "169": mc(
        "A figura traz dados de dois corredores: **Duílio**, 1,88 m e 96,4 kg; **Sandra**, 1,70 m e 84 kg. O IMC é calculado por **IMC = m/h²** (massa em kg, altura em m). A escala de IMC classifica: peso normal de 20 a 24,9; **sobrepeso de 25 a 29,9**; obesidade de 30 a 39,9.\n\nA pergunta: qual o IMC e a categoria de cada um?\n\nA) Duílio 26,7 e Sandra 26,6, ambos com sobrepeso\nB) Duílio 27,3 e Sandra 29,1, ambos com sobrepeso\nC) Duílio 27,3 e Sandra 26,6, ambos com sobrepeso\nD) Duílio 25,6, sobrepeso, e Sandra 24,7, peso normal\nE) Duílio 25,1, sobrepeso, e Sandra 22,6, peso normal",
        "**Duílio:** 1,88² = 3,5344; 96,4 ÷ 3,5344 ≈ **27,3**.\n**Sandra:** 1,70² = 2,89; 84 ÷ 2,89 ≈ **29,1**.\n\nOs dois estão entre 25 e 29,9: **sobrepeso**. Resposta **B**.",
        {"A": "Usa o peso ideal dos dois (94,5 kg e 77 kg) em vez do peso atual.",
         "C": "Acerta Duílio, mas erra Sandra; 26,6 corresponderia a cerca de 77 kg, o peso ideal dela na figura, e não o peso atual.",
         "D": "Os valores não correspondem aos dados; não resultam de dividir a massa pelo quadrado da altura.",
         "E": "Os valores não correspondem aos dados; não resultam de dividir a massa pelo quadrado da altura."},
        "Eleve a altura ao quadrado antes de dividir. Use o peso atual, não o peso ideal.",
        recs("169"),
        [cl(MAT, EST, DADOS, "Leitura de quadro e de tabela de classificação"),
         cl(MAT, NUM, OPER, "Potência e divisão com decimais")],
        prof("169",
             "calcular o IMC de duas pessoas e classificá-las pela escala.",
             "a fórmula é dada e a escala tem faixas largas.",
             "a figura traz também o \"peso ideal\", que pode ser usado por engano (C usa o peso ideal de Sandra); e as contas com decimais exigem cuidado.",
             "A H26 pede analisar informações expressas em gráficos ou tabelas como recurso para a construção de argumentos; aqui o passo decisivo é escolher os dados certos (altura e peso atual) e comparar o resultado com a escala."),
        "Peça que os alunos calculem o IMC com dados fictícios e discutam por que o IMC sozinho não basta para avaliar a saúde de uma pessoa.",
        "A Organização Mundial da Saúde classifica como sobrepeso o IMC de 25 a 29,9 e como obesidade o IMC de 30 ou mais, faixas iguais às da escala da questão nesses pontos.",
        recsp("169"),
        fontes("169")),
    "170": mc(
        "Notícia sobre a campanha de vacinação contra a gripe H1N1 (2010). A tabela mostra as pessoas vacinadas num posto, por público-alvo: trabalhadores da saúde e indígenas, **42**; portadores de doenças crônicas, **22**; adultos saudáveis de 20 a 29 anos, **56**; população com mais de 60 anos, **30**; adultos saudáveis de 30 a 39 anos, **50**.\n\nA pergunta: escolhendo ao acaso uma pessoa atendida nesse posto, qual a probabilidade de ela ser portadora de doença crônica?\n\nA) 8%\nB) 9%\nC) 11%\nD) 12%\nE) 22%",
        "Total de pessoas atendidas: 42 + 22 + 56 + 30 + 50 = **200**.\nPortadores de doenças crônicas: **22**.\n\nProbabilidade = 22 ÷ 200 = 0,11 = **11%**. Resposta **C**.",
        {"A": "Não corresponde à razão 22/200.",
         "B": "Não corresponde à razão 22/200.",
         "D": "Não corresponde à razão 22/200.",
         "E": "Usa o número de pessoas (22) como se fosse a porcentagem, sem dividir pelo total."},
        "Some todas as pessoas vacinadas. Que fração desse total são os portadores de doenças crônicas?",
        recs("170"),
        [cl(MAT, EST, PROB, "Probabilidade com dados de tabela"),
         cl(MAT, EST, DADOS, "Leitura de tabela")],
        prof("170",
             "calcular uma probabilidade a partir dos dados de uma tabela.",
             "o total dá um número redondo (200).",
             "o aluno que lê o 22 como porcentagem marca E sem fazer a divisão.",
             "A H28 pede resolver situação-problema que envolva conhecimentos de estatística e probabilidade; aqui o passo decisivo é somar todos os grupos para obter o total de casos possíveis."),
        "Peça que os alunos calculem a probabilidade para cada grupo da tabela e confiram que a soma dá 100%.",
        "A vacina contra a gripe é oferecida todo ano pelo SUS, em campanhas que priorizam idosos, crianças, gestantes, profissionais de saúde e portadores de doenças crônicas.",
        recsp("170"),
        fontes("170")),
}

if __name__ == "__main__":
    salvar(PROVA, F)
