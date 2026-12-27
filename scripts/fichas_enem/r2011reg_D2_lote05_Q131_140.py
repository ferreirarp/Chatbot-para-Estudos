#!/usr/bin/env python3
"""ENEM 2011, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 131 a 140 (Linguagens e Matemática)."""
from base import cl, mc, salvar
from r2011reg_D2_comum import MAT, POR, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 27/12/2026 (endereços da lista docs/status/listas/descomplica_2011_D2.txt).
# Em todas as 10, a frase "A resposta correta da questão N ... é a alternativa X" traz o número certo da questão
# e a letra do gabarito oficial.
registrar("131", "ha-certos-usos-consagrados-na-fala-e-ate-mesmo-na-escrita-que-depender-estrato-social-e/")
registrar("132", "palavra-indigena-historia-da-tribo-sapucai-que-traduziu-para-o-idioma-guarani-os-artefatos-da-era/")
registrar("133", "o-homem-evoluiu-independentemente-de-teoria-essa-evolucao-ocorreu-de-varias-formas-no-que/")
registrar("134", "o-argumento-presente-na-charge-consiste-em-uma-metafora-relativa-teoria-evolucionista-e-ao/")
registrar("135", "o-que-e-possivel-dizer-em-140-caracteres-sucesso-twitter-no-brasil-e-oportunidade-unica-de/")
registrar("136", "o-dono-de-uma-oficina-mecanica-precisa-de-um-pistao-das-partes-de-um-motor-de-68-mm-de-diametro/")
registrar("137", "escala-e-magnitude-de-momento-abreviada-como-mms-e-denotada-como-mw-introduzida-em-1979/")
registrar("138", "um-mecanico-de-uma-equipe-de-corrida-necessita-que-seguintes-medidas-realizadas-em-um-carro/")
registrar("139", "o-medidor-de-energia-eletrica-de-uma-residencia-conhecido-por-relogio-de-luz-e-constituido/")
registrar("140", "em-uma-certa-cidade-os-moradores-de-um-bairro-carente-de-espacos-de-lazer-reivindicam-prefeitura/")

ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
FUN = "Funções da linguagem e comunicação (complemento)"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
DIG = "Estudo dos gêneros digitais"
EF = "Educação Física"
COR = "Estudo das práticas corporais"
CONTEXTO = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
            "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
ALG = "Conhecimentos algébricos"
OPER = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
ESC = "grandezas, unidades de medida e escalas"
VOL = "comprimentos, áreas e volumes"
FUNC = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"
DES = "desigualdades"

# Charge comum às questões 133 e 134.
CHARGE = ("Charge (wordinfo.info, 2010) que imita a famosa imagem da evolução humana: da esquerda para a direita, um "
          "macaco, depois figuras cada vez mais eretas, um homem de pé com uma lança, outro com um arado, outro com uma "
          "ferramenta mecânica e, por fim, um homem sentado numa cadeira giratória, curvado diante de um computador, "
          "com as costas tão arqueadas quanto as das primeiras figuras.")

F = {
    "131": mc(
        "Trecho da linguista Dinah Callou (2007): há usos consagrados na fala, e até na escrita, que são previsíveis conforme o estrato social e a escolaridade do falante. \"Ocorrem até mesmo em falantes que dominam a variedade padrão\", pois revelam tendências de mudança da língua que não podem ser bloqueadas em nome de um \"ideal linguístico\" da gramática normativa. Exemplos: \"tem muitos livros na estante\" (ter por haver), \"para mim fazer o trabalho\" (pronome objeto como sujeito) e \"aluga-se casas\" (sem concordância na passiva com \"se\"). Isso indica \"não uma norma única, mas uma pluralidade de normas\", entendida norma como conjunto de hábitos linguísticos, sem juízo de valor.\n\nA pergunta: considerando essa reflexão, o que se verifica?",
        "O texto diz que esses usos aparecem \"até mesmo em falantes que dominam a variedade padrão\" e que há uma diferença entre o \"ideal linguístico\" da gramática normativa e os hábitos reais dos falantes. Verifica-se que **falantes que dominam a variedade padrão demonstram usos que confirmam a diferença entre a norma idealizada e a efetivamente praticada**. Resposta **B**.",
        {"A": "O texto não trata de estudantes que confundem fala e escrita; diz que esses usos ocorrem até em quem domina a norma padrão.",
         "C": "O texto não liga esses usos a regiões nem a quem tem problemas para escrever.",
         "D": "O texto não fala de pessoas que contrariam a gramática de propósito; trata os usos sem juízo de valor.",
         "E": "O texto não diz que esses falantes \"deveriam\" usar outra forma; essa é a visão normativa que ele questiona."},
        "Procure no texto quem usa formas como \"tem muitos livros\". Só quem não estudou, ou também quem domina a norma padrão?",
        recs("131"),
        [cl(POR, ALP, CONTEXTO, "Norma padrão e norma praticada"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Variação linguística sem juízo de valor")],
        prof("131",
             "reconhecer, num texto sobre variação, a diferença entre a norma idealizada e a norma praticada.",
             "a alternativa certa retoma ideias e palavras do texto (\"variedade padrão\", \"ideal\").",
             "as alternativas A, D e E trazem juízos de valor sobre os falantes que o texto rejeita; o aluno que pensa a língua como certo e errado tende a escolhê-las.",
             "A H26 pede relacionar as variedades linguísticas a situações específicas de uso social; aqui o passo decisivo é ver que mesmo os falantes escolarizados usam formas fora da norma padrão."),
        "Peça que os alunos anotem, durante um dia, frases como \"tem muita gente aqui\" ditas por professores, jornalistas e familiares, e discutam o que isso mostra sobre a norma praticada.",
        "Gramáticas que descrevem o português falado no Brasil registram o uso de \"ter\" no lugar de \"haver\" (\"tem muita gente\") como traço comum da fala, inclusive de pessoas escolarizadas.",
        recsp("131"),
        fontes("131")),
    "132": mc(
        "Reportagem da Revista Língua (2010), \"Palavra indígena\": a internet chegou à aldeia Sapucaí, com cerca de 400 guaranis, por um projeto do Comitê para Democratização da Informática (CDI). Os guaranis usam a rede para preparar e enviar documentos e perceberam que ela pode ajudar a preservar a cultura indígena. A importância da internet aparece num caso raro: o do vocabulário. O cacique não queria chamar computador de \"computador\"; os guaranis criaram \"aiú irú rive\" (\"caixa pra acumular a língua\") e adaptaram outros termos: mouse virou \"angojhá\" (rato) e windows, \"oventã\" (janela).\n\nA pergunta: o que revela a adaptação dos termos da informática para a língua indígena?",
        "Em vez de adotar as palavras em inglês, como faz boa parte dos brasileiros, os guaranis criaram nomes na própria língua. Eles usam a tecnologia de outro grupo social, mas mantêm o idioma. Isso revela **a preservação da identidade, demonstrada pela conservação do idioma, mesmo com o uso de novas tecnologias**. Resposta **C**.",
        {"A": "Fala das possibilidades de comunicação que o índio viu na internet, não da adaptação dos termos; e o texto não cita conversa em tempo real.",
         "B": "O uso para enviar documentos é citado no texto, mas não é o que a adaptação dos termos revela.",
         "D": "A adesão ao projeto explica a chegada da internet, não a criação de palavras em guarani.",
         "E": "A apropriação gradual da tecnologia é citada no texto, mas a questão pergunta o que a adaptação do vocabulário revela."},
        "Por que o cacique não quis usar a palavra \"computador\"? O que a tribo protege ao criar uma palavra em guarani?",
        recs("132"),
        [cl(POR, DIG, "a função social das novas tecnologias", "Tecnologia e preservação cultural"),
         cl(POR, ALP, CONTEXTO, "Criação de palavras e identidade")],
        prof("132",
             "reconhecer que a criação de palavras em guarani para termos da informática revela a preservação da identidade.",
             "o próprio texto diz que a internet pode ajudar na preservação da cultura indígena.",
             "as alternativas A, B, D e E trazem informações que estão no texto, mas não respondem ao que a adaptação dos termos revela.",
             "A H28 pede reconhecer a função e o impacto social das diferentes tecnologias da comunicação e informação; aqui o passo decisivo é ver como a tribo usa a tecnologia sem abrir mão da própria língua."),
        "Peça que os alunos listem palavras em inglês usadas no dia a dia (\"delivery\", \"live\", \"print\") e proponham equivalentes em português. Discutam por que algumas pegam e outras não.",
        "A Unesco declarou o período de 2022 a 2032 a Década Internacional das Línguas Indígenas.",
        recsp("132"),
        fontes("132")),
    "133": mc(
        CHARGE + " O enunciado diz que o homem percorreu longo trajeto da pedra lascada ao mundo virtual, o que culminou num problema físico habitual, ilustrado na imagem, que piora a qualidade de vida do usuário.\n\nA pergunta: por que esse problema piora a qualidade de vida?",
        "Na charge, a última figura, diante do computador, volta a ter as costas curvadas como as das primeiras figuras. O problema físico ilustrado é a **postura**: **o uso contínuo do computador de forma inadequada tem ocasionado má postura corporal**. Resposta **E**.",
        {"A": "Dor de cabeça, estresse e falta de atenção à família não aparecem na imagem.",
         "B": "A charge não fala de problemas de visão; e o uso do computador não os tem diminuído.",
         "C": "A charge não mostra cientistas, e a lesão por esforço repetitivo não é o problema ilustrado.",
         "D": "A charge não mostra sedentarismo nem obesidade; mostra uma postura curvada."},
        "Compare a postura da primeira figura com a da última. O que aconteceu com a coluna do homem diante do computador?",
        recs("133"),
        [cl(EF, COR, "exercício físico e saúde", "Postura e uso do computador"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Leitura de charge")],
        prof("133",
             "identificar na charge o problema da má postura causada pelo uso inadequado do computador.",
             "a imagem é direta: a última figura volta a ficar curvada.",
             "as alternativas citam problemas reais ligados ao uso do computador, mas que a charge não mostra.",
             "A H10 pede reconhecer a necessidade de transformação de hábitos corporais em função das necessidades cinestésicas; aqui o passo decisivo é ligar a postura da última figura a um hábito que precisa mudar."),
        "Peça que os alunos observem a própria postura ao usar o celular e o computador e montem, em grupo, uma lista de pausas e alongamentos para quem estuda sentado.",
        "No Brasil, a Norma Regulamentadora 17 (NR-17), do Ministério do Trabalho, trata da ergonomia nos postos de trabalho, inclusive dos que usam computador.",
        recsp("133"),
        fontes("133")),
    "134": mc(
        CHARGE + " O enunciado diz que o argumento da charge é uma metáfora relativa à teoria evolucionista e ao desenvolvimento tecnológico.\n\nA pergunta: segundo a charge, o que o impacto tecnológico pode ocasionar?",
        "A sequência mostra o homem usando ferramentas cada vez mais complexas: a lança, o arado, a máquina e, por fim, o computador. Na última figura, ele está sentado, curvado, preso à máquina. A charge sugere **o surgimento de um homem dependente de um novo modelo tecnológico**. Resposta **A**.",
        {"B": "A charge não mostra inventos que destroem a realidade do homem.",
         "C": "A exclusão digital não aparece na charge: o homem tem acesso ao computador.",
         "D": "A charge não diz que os equipamentos dificultam o trabalho.",
         "E": "A lança e a máquina aparecem como etapas do avanço; a volta da postura curvada é uma crítica ao uso do computador, não um retrocesso causado por todas as ferramentas."},
        "Na última figura, o homem está livre para se mover ou preso à máquina? Que relação a charge sugere entre ele e o computador?",
        recs("134"),
        [cl(POR, DIG, "a função social das novas tecnologias", "Tecnologia e dependência"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Metáfora visual na charge")],
        prof("134",
             "interpretar a metáfora da charge sobre a relação entre o homem e a tecnologia.",
             "a imagem da evolução é conhecida e a última figura chama atenção.",
             "a alternativa E também fala de retrocesso, e o aluno precisa perceber que a charge não condena todas as ferramentas.",
             "A H30 pede relacionar as tecnologias de comunicação e informação ao desenvolvimento das sociedades e ao conhecimento que elas produzem; aqui o passo decisivo é ver a última figura como um homem dependente do computador."),
        "Peça que os alunos criem uma continuação da charge: qual seria a próxima figura? Discutam se ela mostraria mais dependência ou mais equilíbrio com a tecnologia.",
        "Pesquisas sobre o uso de celulares mostram que muitos brasileiros passam várias horas por dia conectados; o tema do tempo de tela é debatido nas escolas.",
        recsp("134"),
        fontes("134")),
    "135": mc(
        "Texto da Revista Língua (2010), \"O que é possível dizer em 140 caracteres?\": a máxima \"menos é mais\" nunca fez tanto sentido como no Twitter, microblog cuja premissa é dizer algo em 140 caracteres. Desde 2006, o número de usuários e a variedade de usos crescem: diário, literatura concisa, aforismos, citações, jornalismo, fofoca, humor. Entender seu sucesso pode indicar um caminho para aprimorar um recurso vital à escrita: a concisão.\n\nA pergunta: como o Twitter se presta à comunicação concisa, o que essa rede social faz?",
        "O limite de 140 caracteres obriga o usuário a dizer o essencial com poucas palavras. O texto diz que isso pode ajudar a aprimorar a **concisão**. A rede **estimula a produção de frases com clareza e objetividade**, o que favorece a comunicação interativa. Resposta **E**.",
        {"A": "O texto mostra usos variados (fofoca, humor, diário), não um público restrito a quem domina a norma padrão.",
         "B": "O texto não diz que o Twitter serve para aprender a escrever; fala de aprimorar a concisão.",
         "C": "O texto valoriza os textos curtos, sem chamá-los de pouco significativos.",
         "D": "O texto não diz que o Twitter prejudica a escrita; diz o contrário."},
        "O texto vê o limite de 140 caracteres como problema ou como oportunidade para a escrita?",
        recs("135"),
        [cl(POR, DIG, "os recursos linguísticos e os gêneros digitais", "Concisão no microblog"),
         cl(POR, DIG, "a caracterização dos interlocutores na comunicação tecnológica", "Comunicação interativa nas redes")],
        prof("135",
             "reconhecer a concisão como característica e contribuição do Twitter.",
             "o texto fala abertamente da concisão como recurso vital.",
             "as alternativas C e D trazem críticas comuns às redes sociais, que podem atrair quem não leu o texto com atenção.",
             "A H29 pede identificar, pela análise de suas linguagens, as tecnologias da comunicação e informação; aqui o passo decisivo é ligar o limite de caracteres à escrita clara e objetiva."),
        "Peça que os alunos resumam uma notícia do dia em até 140 caracteres e comparem os resumos: quais mantiveram a informação principal?",
        "Em 2017, o Twitter ampliou o limite de cada mensagem de 140 para 280 caracteres; em 2023, a rede passou a se chamar X.",
        recsp("135"),
        fontes("135")),
    "136": mc(
        "O dono de uma oficina precisa de um pistão de **68 mm** de diâmetro. No ferro-velho, encontra pistões de 68,21 mm; 68,102 mm; 68,001 mm; 68,02 mm e 68,012 mm. Ele deve comprar o de diâmetro mais próximo do que precisa.\n\nA pergunta: qual pistão ele deve comprar?\n\nA) 68,21 mm\nB) 68,102 mm\nC) 68,02 mm\nD) 68,012 mm\nE) 68,001 mm",
        "Todos os pistões passam de 68 mm; basta ver quanto cada um passa:\n- 68,21 − 68 = 0,21\n- 68,102 − 68 = 0,102\n- 68,02 − 68 = 0,02\n- 68,012 − 68 = 0,012\n- 68,001 − 68 = **0,001**\n\nPara comparar, escreva todos com três casas: 0,210; 0,102; 0,020; 0,012; 0,001. O menor excesso é 0,001 mm. Resposta **E**.",
        {"A": "Passa 0,21 mm: o maior excesso de todos.",
         "B": "Passa 0,102 mm. Quem compara só a quantidade de algarismos depois da vírgula pode achar que 0,102 é pequeno.",
         "C": "Passa 0,02 mm, ou 0,020: vinte vezes mais que 0,001.",
         "D": "Passa 0,012 mm: doze vezes mais que 0,001."},
        "Complete com zeros para todos os números terem três casas depois da vírgula. Assim dá para ver qual excede menos os 68 mm.",
        recs("136"),
        [cl(MAT, NUM, OPER, "Comparação de números decimais"),
         cl(MAT, GEO, ESC, "Medidas em milímetros")],
        prof("136",
             "comparar números decimais para encontrar o mais próximo de 68.",
             "as subtrações são simples e todos os números começam com 68.",
             "o aluno que compara decimais pelo número de algarismos (achando 68,102 menor que 68,02) erra.",
             "A H5 pede avaliar propostas de intervenção na realidade utilizando conhecimentos numéricos; aqui o passo decisivo é igualar as casas decimais para comparar os excessos."),
        "Dê aos alunos uma lista de preços com números de casas decimais diferentes (R$ 2,5; R$ 2,05; R$ 2,50) e peça que os ordenem. Discutam por que completar com zeros ajuda.",
        "Peças de motor são fabricadas com tolerâncias de centésimos ou milésimos de milímetro; por isso as medidas precisam de várias casas decimais.",
        recsp("136"),
        fontes("136")),
    "137": mc(
        "A Escala de Magnitude de Momento (MMS), criada em 1979, substituiu a Escala Richter para medir a magnitude dos terremotos pela energia liberada. É uma escala logarítmica. A magnitude Mw e o momento sísmico M₀ (em dina·cm) se relacionam pela fórmula:\nMw = −10,7 + (2/3)·log₁₀(M₀)\nO terremoto de Kobe, no Japão, em 17 de janeiro de 1995, teve magnitude Mw = 7,3.\n\nA pergunta: qual foi o momento sísmico M₀ do terremoto de Kobe, em dina·cm?\n\nA) 10^(−5,10)\nB) 10^(−0,73)\nC) 10^(12,00)\nD) 10^(21,65)\nE) 10^(27,00)",
        "Substitua Mw = 7,3 na fórmula:\n7,3 = −10,7 + (2/3)·log M₀\n\nSome 10,7 aos dois lados:\n18 = (2/3)·log M₀\n\nMultiplique os dois lados por 3/2:\nlog M₀ = 27\n\nPela definição de logaritmo, log₁₀(M₀) = 27 quer dizer M₀ = **10²⁷** dina·cm. Resposta **E**.",
        {"A": "Resulta de subtrair 10,7 em vez de somar: (7,3 − 10,7)·3/2 = −5,1.",
         "B": "Não satisfaz a fórmula: com log M₀ = −0,73, a magnitude daria cerca de −11,2.",
         "C": "Resulta de multiplicar 18 por 2/3 em vez de 3/2: 18·2/3 = 12.",
         "D": "Não satisfaz a fórmula: com log M₀ = 21,65, a magnitude daria cerca de 3,7."},
        "Isole o log M₀ na fórmula, como numa equação comum. Depois lembre: se log₁₀(x) = n, então x = 10ⁿ.",
        recs("137"),
        [cl(MAT, ALG, FUNC, "Logaritmo na escala de terremotos"),
         cl(MAT, ALG, "equações e inequações", "Isolar a incógnita numa equação")],
        prof("137",
             "resolver uma equação com logaritmo e aplicar a definição para achar M₀.",
             "depois de isolar log M₀, a conta dá um número inteiro (27).",
             "o texto é longo e técnico, e o aluno precisa lembrar a definição de logaritmo; quem inverte a fração 2/3 chega a C.",
             "A H21 pede resolver situação-problema cuja modelagem envolva conhecimentos algébricos; aqui o passo decisivo é isolar log M₀ e passar do logaritmo para a potência de 10."),
        "Peça que os alunos calculem o momento sísmico de outros terremotos a partir da magnitude e comparem: quantas vezes maior é M₀ quando a magnitude sobe 2 pontos?",
        "O terremoto de Tohoku, no Japão, em março de 2011, teve magnitude 9,0 a 9,1 na escala de momento e provocou o tsunami que atingiu a usina nuclear de Fukushima.",
        recsp("137"),
        fontes("137")),
    "138": mc(
        "Um mecânico precisa, em metros, de duas medidas de um carro de corrida. A figura mostra o carro com a distância entre os eixos **a = 2 300 mm** e a altura entre o solo e o encosto do piloto **b = 160 cm**.\n\nA pergunta: em metros, quanto valem a e b?\n\nA) 0,23 e 0,16\nB) 2,3 e 1,6\nC) 23 e 16\nD) 230 e 160\nE) 2 300 e 1 600",
        "- **a**: 1 m = 1 000 mm, então 2 300 mm ÷ 1 000 = **2,3 m**.\n- **b**: 1 m = 100 cm, então 160 cm ÷ 100 = **1,6 m**.\n\nResposta **B**.",
        {"A": "Resulta de dividir demais: 2 300 por 10 000 e 160 por 1 000.",
         "C": "Resulta de dividir 2 300 por 100 e 160 por 10.",
         "D": "Passa a para centímetros (230 cm) e mantém b em centímetros (160 cm); nenhuma das duas está em metros.",
         "E": "São as duas medidas em milímetros (2 300 mm e 1 600 mm), não em metros."},
        "Quantos milímetros há em um metro? E quantos centímetros?",
        recs("138"),
        [cl(MAT, GEO, ESC, "Conversão de mm e cm para m"),
         cl(MAT, GEO, VOL, "Medidas de comprimento")],
        prof("138",
             "converter medidas de milímetros e centímetros para metros.",
             "as conversões são diretas e os números são redondos.",
             "as duas medidas estão em unidades diferentes; o aluno que usa o mesmo divisor para as duas erra.",
             "A H10 pede identificar relações entre grandezas e unidades de medida; aqui o passo decisivo é usar o fator certo para cada unidade (1 000 para mm, 100 para cm)."),
        "Peça que os alunos meçam objetos da sala com régua (em cm e mm) e registrem as medidas em metros numa tabela.",
        "No Sistema Internacional de Unidades (SI), a unidade de comprimento é o metro; o centímetro e o milímetro são seus submúltiplos.",
        recsp("138"),
        fontes("138")),
    "139": mc(
        "O \"relógio de luz\" de uma casa tem quatro pequenos relógios (milhar, centena, dezena e unidade), cada um com setas indicando o sentido de rotação: o do milhar e o da dezena giram no sentido anti-horário; o da centena e o da unidade, no sentido horário. A medida é em kWh e tem 4 algarismos; cada posição é o **último algarismo ultrapassado pelo ponteiro**. Na figura, o ponteiro do milhar está entre 2 e 3; o da centena, entre 6 e 7; o da dezena, entre 1 e 2; o da unidade, entre 4 e 5.\n\nA pergunta: qual é a leitura, em kWh?\n\nA) 2 614\nB) 3 624\nC) 2 715\nD) 3 725\nE) 4 162",
        "Em cada relógio, vale o último número que o ponteiro já passou, seguindo o sentido de rotação:\n- milhar: entre 2 e 3, já passou o 2 → **2**\n- centena: entre 6 e 7, já passou o 6 → **6**\n- dezena: entre 1 e 2, já passou o 1 → **1**\n- unidade: entre 4 e 5, já passou o 4 → **4**\n\nLeitura: **2 614** kWh. Resposta **A**.",
        {"B": "Usa o número seguinte (3) no milhar, mas o ponteiro ainda não chegou ao 3.",
         "C": "Usa o número seguinte na centena (7) e na unidade (5), que o ponteiro ainda não alcançou.",
         "D": "Usa sempre o número para o qual o ponteiro vai, e não o último que ele passou.",
         "E": "Traz os algarismos certos na ordem inversa, lidos da unidade para o milhar."},
        "Em cada relógio, siga a seta do sentido de rotação. Qual foi o último número que o ponteiro já deixou para trás?",
        recs("139"),
        [cl(MAT, NUM, OPER, "Sistema de numeração decimal: valor posicional"),
         cl(MAT, GEO, ESC, "Leitura de instrumento de medida")],
        prof("139",
             "ler um medidor de energia com relógios que giram em sentidos alternados.",
             "a regra da leitura está explicada no enunciado.",
             "os relógios giram em sentidos opostos, e o aluno tende a usar o número mais próximo, e não o último ultrapassado.",
             "A H1 pede reconhecer, no contexto social, diferentes significados e representações dos números e operações; aqui o passo decisivo é aplicar a regra do último algarismo ultrapassado em cada posição."),
        "Peça que os alunos fotografem o medidor de luz de casa (ou usem a conta de luz) e calculem o consumo entre duas leituras.",
        "Muitas distribuidoras vêm trocando os medidores de ponteiro por medidores digitais, que mostram o consumo diretamente em números.",
        recsp("139"),
        fontes("139")),
    "140": mc(
        "A prefeitura vai construir uma praça retangular e pode gastar no máximo **180 m de tela** para cercá-la. Os terrenos disponíveis são:\n- Terreno 1: 55 m por 45 m\n- Terreno 2: 55 m por 55 m\n- Terreno 3: 60 m por 30 m\n- Terreno 4: 70 m por 20 m\n- Terreno 5: 95 m por 85 m\n\nA pergunta: qual terreno tem a maior área e atende ao limite de tela?\n\nA) 1\nB) 2\nC) 3\nD) 4\nE) 5",
        "A tela cerca o contorno: é o **perímetro**, 2 × (comprimento + largura).\n- T1: 2 × (55 + 45) = 200 m → passa de 180\n- T2: 2 × (55 + 55) = 220 m → passa de 180\n- T3: 2 × (60 + 30) = **180 m** → serve\n- T4: 2 × (70 + 20) = **180 m** → serve\n- T5: 2 × (95 + 85) = 360 m → passa de 180\n\nEntre os que servem, compare as **áreas**: T3 = 60 × 30 = **1 800 m²**; T4 = 70 × 20 = 1 400 m². O terreno 3 tem a maior área. Resposta **C**.",
        {"A": "O terreno 1 precisaria de 200 m de tela, mais que os 180 m permitidos.",
         "B": "O terreno 2 precisaria de 220 m de tela.",
         "D": "O terreno 4 atende ao limite, mas sua área (1 400 m²) é menor que a do terreno 3.",
         "E": "O terreno 5 tem a maior área de todos, mas precisaria de 360 m de tela."},
        "Primeiro descarte os terrenos cujo contorno passa de 180 m. Só depois compare as áreas dos que sobraram.",
        recs("140"),
        [cl(MAT, GEO, VOL, "Perímetro e área do retângulo"),
         cl(MAT, NUM, DES, "Limite máximo de 180 m")],
        prof("140",
             "usar o perímetro como restrição e a área como critério de escolha.",
             "as contas são simples e os números são redondos.",
             "o aluno precisa separar os dois conceitos: quem só olha a área escolhe E; quem confunde perímetro com a soma de dois lados pode aceitar os terrenos 1 e 2.",
             "A H13 pede avaliar o resultado de uma medição na construção de um argumento consistente; aqui o passo decisivo é aplicar primeiro a restrição do perímetro e depois comparar as áreas."),
        "Peça que os alunos usem um barbante de 36 cm para formar retângulos diferentes sobre papel quadriculado e anotem a área de cada um. Qual forma dá a maior área?",
        "Entre todos os retângulos com o mesmo perímetro, o quadrado é o de maior área: com 180 m de tela, um quadrado de 45 m de lado teria 2 025 m².",
        recsp("140"),
        fontes("140")),
}

if __name__ == "__main__":
    salvar(PROVA, F)
