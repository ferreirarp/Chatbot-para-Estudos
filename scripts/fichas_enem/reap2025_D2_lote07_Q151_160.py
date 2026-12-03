#!/usr/bin/env python3
"""ENEM 2025, reaplicação, 2º dia (caderno 7): fichas das questões 151 a 160."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_reaplicacao_D2_CD7"
MAT = "Matemática"
SEM_RES = ("**Resoluções publicadas:** não foram encontradas resoluções publicadas desta questão da reaplicação "
           "nas buscas desta sessão; a resolução acima foi feita e conferida aqui.")

novo("cilindro", "Cilindro (volume)", "https://pt.wikipedia.org/wiki/Cilindro", "wikipedia")
novo("agua_pluvial", "Captação e aproveitamento de águas pluviais", "https://pt.wikipedia.org/wiki/Capta%C3%A7%C3%A3o_e_aproveitamento_de_%C3%A1guas_pluviais", "wikipedia")
novo("cubo", "Cubo (vértices, arestas e diagonais)", "https://pt.wikipedia.org/wiki/Cubo_(geometria)", "wikipedia")
novo("pfc", "Princípio fundamental da contagem", "https://pt.wikipedia.org/wiki/Princ%C3%ADpio_fundamental_da_contagem", "wikipedia")
novo("tendencia_central", "Tendência central (média, mediana e moda)", "https://pt.wikipedia.org/wiki/Tend%C3%AAncia_central", "wikipedia")
novo("media_pond", "Média aritmética ponderada", "https://pt.wikipedia.org/wiki/M%C3%A9dia_aritm%C3%A9tica_ponderada", "wikipedia")
novo("sistema_metrico", "Sistema métrico", "https://pt.wikipedia.org/wiki/Sistema_m%C3%A9trico", "wikipedia")
novo("lista_unidades", "Lista de unidades de medida", "https://pt.wikipedia.org/wiki/Lista_de_unidades_de_medida", "wikipedia")
novo("ideb", "Índice de Desenvolvimento da Educação Básica (Ideb)", "https://pt.wikipedia.org/wiki/%C3%8Dndice_de_Desenvolvimento_da_Educa%C3%A7%C3%A3o_B%C3%A1sica", "wikipedia")
novo("multiconjunto", "Multiconjunto (permutações com elementos repetidos)", "https://pt.wikipedia.org/wiki/Multiconjunto", "wikipedia")
novo("permutacao", "Permutação", "https://pt.wikipedia.org/wiki/Permuta%C3%A7%C3%A3o", "wikipedia")
novo("equiprob", "Equiprobabilidade", "https://pt.wikipedia.org/wiki/Equiprobabilidade", "wikipedia")
novo("funcao_afim", "Função afim (taxa de variação)", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_afim", "wikipedia")
novo("idr", "Ingestão diária recomendada (valor diário)", "https://pt.wikipedia.org/wiki/Ingest%C3%A3o_di%C3%A1ria_recomendada", "wikipedia")
novo("porcentagem", "Porcentagem", "https://pt.wikipedia.org/wiki/%25", "wikipedia")
novo("combinacao", "Combinação", "https://pt.wikipedia.org/wiki/Combina%C3%A7%C3%A3o", "wikipedia")
novo("media", "Média", "https://pt.wikipedia.org/wiki/M%C3%A9dia", "wikipedia")

F = {
    "151": mc(
        "Um prédio vai captar a água da chuva da laje (**450 m²**) num reservatório **cilíndrico** de **diâmetro 3 m**. A capacidade deve ser igual à água de **um dia de chuva de 60 mm** (60 litros por metro quadrado). Use π = 3.\n\nA pergunta: qual deve ser a altura interna mínima do reservatório?",
        "**1. Volume de água:** 450 m² × 60 L/m² = 27 000 L = **27 m³** (ou 450 × 0,06 m = 27 m³).\n\n**2. Área da base:** raio = 3 / 2 = 1,5 m → A = π·r² = 3 × 2,25 = **6,75 m²**.\n\n**3. Altura:** V = A·h → h = 27 / 6,75 = **4 m**.\n\nResposta **E**.",
        {"A": "1 m não comporta 27 m³ com base de 6,75 m² (daria só 6,75 m³).",
         "B": "1,5 m é o **raio**, não a altura.",
         "C": "2,25 m é o raio ao quadrado; usar esse valor como altura não tem relação com o volume.",
         "D": "3 m é o **diâmetro** do reservatório, não a altura. (E quem usa o diâmetro no lugar do raio na área da base acha 27 m² e altura de 1 m, que é a alternativa A.)"},
        "\"60 mm de chuva\" = **60 litros por m²** = 0,06 m de altura de água. E na área do círculo use o **raio** (metade do diâmetro).",
        [rec("cilindro", "correta"), rec("agua_pluvial", "dica")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Volume do cilindro: altura a partir do volume de chuva captado"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Milímetro de chuva → litros por m² → m³")],
        "**Objetivo:** calcular a altura de um cilindro a partir de um volume obtido por conversão de unidades.\n\n**O que facilita:** π = 3 e números que dão divisão exata.\n\n**O que dificulta:** entender o que é \"60 mm de chuva\" e usar o raio (não o diâmetro). Pelos dados do INEP, uma das mais difíceis da prova.\n\n**Dados do INEP:** habilidade H14; difícil.\n\n" + SEM_RES,
        "Monte um pluviômetro com garrafa PET e régua e peça que os alunos meçam a chuva de uma semana. Depois calculem quantos litros caíram sobre o telhado da escola (área × altura da chuva).",
        "A captação de água da chuva é tradicional no semiárido nordestino, com as cisternas de placas, e cresce nas cidades. No Brasil, a norma ABNT NBR 15527 trata do aproveitamento da chuva para fins não potáveis.",
        recp("cilindro", "agua_pluvial")),
    "152": mc(
        "Num jogo, uma nave fica sempre num **vértice de um cubo** e só pode se mover para um vértice **não adjacente** (que não esteja ligado ao seu por uma aresta). A figura mostra dois movimentos possíveis a partir do vértice V.\n\nA pergunta: quantos deslocamentos diferentes podem acontecer no jogo?",
        "**1. A partir de um vértice:** o cubo tem 8 vértices. Tirando o próprio vértice e os **3 adjacentes**, sobram 8 − 1 − 3 = **4** destinos (3 pelas diagonais das faces e 1 pela diagonal do cubo).\n\n**2. Todos os vértices:** são 8 pontos de partida, cada um com 4 destinos: 8 × 4 = **32**.\n\nAtenção: ir de V para A e ir de A para V são deslocamentos **diferentes** (têm sentidos opostos), por isso não se divide por 2. Resposta **D**.",
        {"A": "16 conta cada par de vértices uma vez só (8 × 4 / 2), como se ir e voltar fossem o mesmo deslocamento.",
         "B": "24 = 8 × 3: considera só as diagonais das faces e esquece a diagonal que atravessa o cubo.",
         "C": "26 não sai da contagem correta.",
         "E": "56 = 8 × 7: conta todos os outros vértices, inclusive os adjacentes, que são proibidos."},
        "Em contagem, pergunte sempre: **a ordem importa?** Aqui importa (sair de V e chegar em A ≠ sair de A e chegar em V). Use o **princípio multiplicativo**.",
        [rec("pfc", "correta"), rec("cubo", "dica")],
        [cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Princípio multiplicativo: deslocamentos entre vértices não adjacentes do cubo"),
         cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Vértices, arestas e diagonais do cubo")],
        "**Objetivo:** aplicar o princípio multiplicativo num contexto geométrico.\n\n**O que facilita:** a figura mostra exemplos de deslocamento.\n\n**O que dificulta:** lembrar da diagonal do cubo (B) e decidir se a ordem importa (A). Pelos dados do INEP, uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H7; difícil.\n\n" + SEM_RES,
        "Use um cubo de papel ou um dado com os vértices numerados. Cada aluno escolhe um vértice e lista os destinos permitidos. Depois a turma soma tudo e discute se deve ou não dividir por 2.",
        "Problemas de deslocamento em grafos, como este, são a base de algoritmos que calculam rotas em aplicativos de mapa e em jogos.",
        recp("pfc", "cubo")),
    "153": mc(
        "O quadro traz a chuva média de cada mês num município (em mm):\njan 237 · fev 222 · mar 161 · abr 73 · mai 71 · jun 50 · jul 44 · ago 40 · set 71 · out 127 · nov 143 · dez 201.\n\nA pergunta: qual é a **mediana** desses valores?",
        "**1. Coloque em ordem crescente:** 40, 44, 50, 71, 71, **73**, **127**, 143, 161, 201, 222, 237.\n\n**2. São 12 valores (par):** a mediana é a média dos dois do meio, o 6º e o 7º: (73 + 127) / 2 = **100 mm**.\n\nResposta **B**.",
        {"A": "120 mm é a **média** (soma 1 440 ÷ 12), não a mediana.",
         "C": "73 é só o 6º valor; com quantidade par, é preciso fazer a média dos dois centrais.",
         "D": "50 mm é o valor de junho; não é central.",
         "E": "47 é a média de junho e julho (50 e 44), os dois meses do \"meio do ano\": pega quem não ordena os dados."},
        "Mediana: **primeiro ordene**. Quantidade ímpar → o do meio; quantidade par → média dos dois do meio.",
        [rec("tendencia_central", "correta"), rec("media", "A")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Mediana de 12 valores (quantidade par)")],
        "**Objetivo:** calcular a mediana de um conjunto de dados apresentado em ordem não crescente.\n\n**O que facilita:** é um cálculo clássico.\n\n**O que dificulta:** esquecer de ordenar (o quadro está na ordem dos meses) ou confundir mediana com média (A).\n\n**Dados do INEP:** H27; fácil.\n\n" + SEM_RES,
        "Peça que os alunos busquem as normais climatológicas da cidade deles (o Inmet publica esses dados) e calculem média e mediana da chuva mensal. Discuta por que as duas medidas diferem quando há meses muito chuvosos.",
        "As normais climatológicas são médias de 30 anos usadas para comparar o clima de cada ano. Mudanças nesses valores ao longo das décadas ajudam a acompanhar as mudanças climáticas.",
        recp("tendencia_central", "media")),
    "154": mc(
        "O painel do carro mostrou uma viagem de **428,97 km**. O filho perguntou: quantos **decímetros** o algarismo **7** representa nesse número?\n\nA pergunta: qual foi a resposta correta?",
        "**1. Valor do 7:** em 428,97, o 7 está na casa dos **centésimos**: vale **0,07 km**.\n\n**2. Converta para decímetros:** 1 km = 10 000 dm (1 km = 1 000 m e 1 m = 10 dm).\n0,07 × 10 000 = **700 dm**.\n\nResposta **D**.",
        {"A": "0,07 é o valor do algarismo em **quilômetros**, não em decímetros.",
         "B": "0,7 é o valor em hectômetros (1 km = 10 hm).",
         "C": "7 seria o valor em decâmetros (0,07 km = 7 dam).",
         "E": "70 000 é o valor em **milímetros** (0,07 km = 70 m = 70 000 mm)."},
        "Faça em duas etapas: **valor posicional** do algarismo (centésimo = 0,01) e depois a **conversão** (km → m → dm). Escreva a escadinha km, hm, dam, m, dm, cm, mm.",
        [rec("sistema_metrico", "correta"), rec("lista_unidades", "dica")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão de quilômetro para decímetro"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Valor posicional do algarismo na casa dos centésimos")],
        "**Objetivo:** combinar valor posicional e conversão de unidades de comprimento.\n\n**O que facilita:** cada alternativa errada corresponde a outra unidade, o que permite conferir.\n\n**O que dificulta:** são duas ideias em sequência; quem para no valor posicional marca A.\n\n**Dados do INEP:** H12; dificuldade mediana.\n\n" + SEM_RES,
        "Desenhe a \"escadinha\" de unidades (km, hm, dam, m, dm, cm, mm) no chão da sala ou na lousa e faça os alunos \"descerem\" degraus multiplicando por 10. Use o número 428,97 km e peça o valor de cada algarismo em várias unidades.",
        "Painéis de carro, aplicativos de corrida e relógios esportivos mostram distâncias com casas decimais. Saber ler o valor de cada algarismo evita erros comuns, como achar que 0,5 km são 5 metros.",
        recp("sistema_metrico", "lista_unidades")),
    "155": mc(
        "A tabela mostra o **Ideb** de cinco escolas em 2015 e 2017 e as **metas de 2017**, para anos iniciais e anos finais do ensino fundamental. \"Atingir a meta\" é alcançar ou superar o valor.\n\nA pergunta: que escola **aumentou o Ideb** e **atingiu a meta** nas duas etapas?",
        "Confira as duas condições para cada escola (iniciais | finais):\n- **I:** 5,7 → 5,9 (meta 6,0 ✘) | 4,0 → 4,5 (meta 4,5 ✔) → falha nos iniciais.\n- **II:** 5,1 → 5,4 (meta 5,3 ✔) | 4,2 → 4,3 (meta 4,3 ✔) → **aumentou e atingiu nas duas**.\n- **III:** 6,5 → 7,1 ✔ | 6,1 → 5,9 (caiu e ficou abaixo de 6,1) ✘.\n- **IV:** 6,4 → 6,2 (caiu) ✘.\n- **V:** 5,4 → 5,4 (não aumentou, meta 5,6) ✘.\n\nResposta **B**.",
        {"A": "A escola I ficou em 5,9 nos anos iniciais, abaixo da meta de 6,0.",
         "C": "A escola III caiu nos anos finais (6,1 → 5,9) e ficou abaixo da meta.",
         "D": "A escola IV **diminuiu** nos anos iniciais (6,4 → 6,2), mesmo atingindo a meta.",
         "E": "A escola V não aumentou nos anos iniciais e ficou abaixo das metas."},
        "Quando a pergunta tem **duas ou mais condições**, faça uma tabelinha de ✔ e ✘. Só serve a linha com ✔ em tudo.",
        [rec("ideb", "correta")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de tabela com múltiplas condições (Ideb e metas)"),
         cl(MAT, "Conhecimentos numéricos", "desigualdades", "Comparação de decimais: atingir ou superar a meta")],
        "**Objetivo:** analisar dados de uma tabela com várias condições simultâneas.\n\n**O que facilita:** as comparações são simples.\n\n**O que dificulta:** são quatro comparações por escola; a escola IV atinge as metas mas não aumenta, e a I aumenta mas não atinge.\n\n**Dados do INEP:** H26; dificuldade mediana.\n\n" + SEM_RES,
        "Pesquise com a turma o Ideb da própria escola (ou do município) no portal do Inep e compare com as metas. Discuta o que entra no cálculo do índice (aprovação e desempenho no Saeb).",
        "O Ideb foi criado pelo Inep em 2007, numa escala de 0 a 10, e é divulgado a cada dois anos. Ele combina taxas de aprovação com o desempenho dos alunos nas provas do Saeb.",
        recp("ideb")),
    "156": mc(
        "Paulo esqueceu a senha do banco. Ele sabe que é uma das **permutações da palavra DETETIVE** que **começam com D**. Ele pode fazer **4 tentativas** antes do bloqueio e não repete combinações.\n\nA pergunta: qual a probabilidade de ele acertar sem bloquear a conta?",
        "**1. Fixe o D:** sobram 7 letras para permutar: E, T, E, T, I, V, E (E aparece **3 vezes**, T **2 vezes**).\n\n**2. Permutação com repetição:** 7! / (3! × 2!) = 5 040 / 12 = **420** senhas possíveis.\n\n**3. Probabilidade:** com 4 tentativas diferentes, ele cobre 4 das 420 possibilidades: 4 / 420 = **1/105**.\n\nResposta **A**.",
        {"B": "1/420 é a chance com **uma** tentativa só. Ele tem quatro.",
         "C": "1/840 usa 7!/3! (desconta só a repetição do E) e uma tentativa.",
         "D": "1/1 260 não corresponde ao número correto de senhas nem às 4 tentativas.",
         "E": "1/10 080 usa 8!/(3!·2!), sem fixar o D na primeira posição, e uma tentativa só."},
        "Anagramas com letras repetidas: **n! dividido pelo fatorial de cada repetição**. E com várias tentativas diferentes, a probabilidade é **tentativas ÷ total**.",
        [rec("multiconjunto", "correta"), rec("permutacao", "dica"), rec("equiprob", "B")],
        [cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Permutação com repetição: anagramas de DETETIVE iniciados por D"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade com várias tentativas sem repetição")],
        "**Objetivo:** contar anagramas com letras repetidas e calcular uma probabilidade com várias tentativas.\n\n**O que facilita:** a palavra é curta.\n\n**O que dificulta:** contar as repetições certas (3 E e 2 T) e lembrar das 4 tentativas (B). Pelos dados do INEP, uma das mais difíceis da prova.\n\n**Dados do INEP:** H28; difícil.\n\n" + SEM_RES,
        "Comece com palavras curtas (OVO, ARARA) e peça que os alunos listem todos os anagramas à mão antes de usar a fórmula. Depois, discuta por que bancos limitam o número de tentativas.",
        "Senhas com mais caracteres e com letras, números e símbolos misturados aumentam enormemente o número de combinações, o que dificulta ataques por tentativa e erro.",
        recp("multiconjunto", "permutacao")),
    "157": mc(
        "Uma locadora cobra **R$ 50,00 a cada 6 horas** de aluguel, **mais o seguro**, dado no gráfico (para os 5 primeiros dias): o seguro vale R$ 40,00 em 3 dias e R$ 80,00 em 4 dias, com uma reta entre esses pontos.\n\nA pergunta: quanto o cliente paga por **3 dias e três quartos**?",
        "**1. Tempo em horas:** 3 dias = 72 h; 3/4 de dia = 18 h. Total: **90 h**.\n\n**2. Aluguel:** 90 / 6 = 15 períodos × R$ 50,00 = **R$ 750,00**.\n\n**3. Seguro:** entre 3 dias (R$ 40) e 4 dias (R$ 80), o gráfico é uma reta: sobe R$ 40 por dia. Em 3/4 de dia, sobe 0,75 × 40 = 30 → 40 + 30 = **R$ 70,00**.\n\n**4. Total:** 750 + 70 = **R$ 820,00**. Resposta **D**.",
        {"A": "R$ 640,00 = 600 + 40: aluguel e seguro de 3 dias só, esquecendo os três quartos de dia.",
         "B": "R$ 670,00 = 600 + 70: seguro certo, mas aluguel de só 3 dias.",
         "C": "R$ 790,00 = 750 + 40: aluguel certo, mas o seguro de 3 dias.",
         "E": "R$ 830,00 = 750 + 80: usou o seguro de 4 dias inteiros."},
        "Divida o problema em **partes** (aluguel e seguro) e calcule cada uma com o tempo exato. No gráfico, entre dois pontos ligados por reta, use **proporção**.",
        [rec("funcao_afim", "correta")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Leitura de gráfico por partes e interpolação linear"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão de dias em horas e cobrança por período")],
        "**Objetivo:** ler um gráfico de função definida por partes e combinar com uma cobrança por período.\n\n**O que facilita:** os valores caem em linhas da grade.\n\n**O que dificulta:** converter 3/4 de dia em horas e interpolar no trecho entre 3 e 4 dias; cada alternativa errada corresponde a um desses descuidos.\n\n**Dados do INEP:** H25; dificuldade mediana.\n\n" + SEM_RES,
        "Peça que os alunos escrevam a fórmula do seguro em cada trecho do gráfico (0-1 dia, 1-2, 2-3, 3-4, 4-5) e depois calculem o custo de diferentes períodos de aluguel.",
        "Contratos de aluguel de carros e de outros serviços costumam ter tarifas por período e taxas que crescem em faixas. Ler esses contratos com atenção evita surpresas na conta final.",
        recp("funcao_afim")),
    "158": mc(
        "Uma porção de **60 g** de um alimento tem, em % do valor diário (VD): **proteínas 9%** e **sódio 12%**. Um nutricionista quer que a atleta:\n- **aumente em 80%** a proteína que já ingere com esse alimento;\n- **não ultrapasse 36%** do VD de sódio.\n\nA pergunta: quais as quantidades mínima e máxima do alimento, em gramas?",
        "**Mínimo (proteína):** aumentar 80% = multiplicar por 1,8. A quantidade de alimento também é multiplicada por 1,8: 60 × 1,8 = **108 g** (proteína 9% × 1,8 = 16,2% do VD).\n\n**Máximo (sódio):** 36% / 12% = 3 porções → 60 × 3 = **180 g**.\n\nResposta **E**.",
        {"A": "48,0 e 89,0 não correspondem às proporções da tabela; 48 g daria **menos** proteína do que ela já ingere.",
         "B": "74,4 e 102,6 não saem das proporções corretas.",
         "C": "81,6 e 108,0 usam o 108 como máximo, mas ele é o **mínimo** (vem da proteína).",
         "D": "88,8 e 113,4 não correspondem às contas com os dados da tabela."},
        "A informação do rótulo é **proporcional** à massa: dobrou a porção, dobrou cada % VD. Para \"aumentar 80%\", multiplique por **1,8**.",
        [rec("idr", "correta"), rec("porcentagem", "dica")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Proporcionalidade entre massa do alimento e % do valor diário"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Aumento de 80% e limite máximo de sódio")],
        "**Objetivo:** usar proporcionalidade e porcentagem para encontrar limites mínimo e máximo.\n\n**O que facilita:** os números dão contas exatas (60 × 1,8 e 36 ÷ 12).\n\n**O que dificulta:** interpretar \"aumentar 80%\" (× 1,8, não × 0,8) e perceber que cada condição dá um limite diferente. Pelos dados do INEP, uma das mais difíceis da prova.\n\n**Dados do INEP:** H25; difícil.\n\n" + SEM_RES,
        "Leve rótulos reais e peça que os alunos calculem quantas porções de um alimento chegariam a 100% do VD de sódio. Compare alimentos ultraprocessados com alimentos in natura.",
        "A nova rotulagem nutricional no Brasil incluiu um selo de lupa na frente das embalagens para alertar sobre alto teor de sódio, açúcar adicionado e gordura saturada.",
        recp("idr", "porcentagem")),
    "159": mc(
        "Na bolsa de Paula há **8 cédulas** (uma de R$ 2, duas de R$ 5, duas de R$ 10, uma de R$ 20 e duas de R$ 50) e **4 moedas** (R$ 0,10, R$ 0,25, R$ 0,50 e R$ 1,00). Ela tira, sem olhar, **uma cédula e duas moedas**.\n\nA pergunta: qual a probabilidade de tirar exatamente **R$ 10,75**?",
        "**1. Total de resultados:** cédulas: 8 opções. Moedas: pares de 4 moedas = C(4,2) = **6**. Total: 8 × 6 = **48**.\n\n**2. Casos favoráveis:** 10,75 = **10 + 0,75**. A única dupla de moedas que dá 0,75 é **0,25 + 0,50**. Há **2 cédulas de R$ 10**. Favoráveis: 2 × 1 = **2**. (Outras cédulas exigiriam moedas somando valores impossíveis, como 5,75 ou 8,75.)\n\n**3. Probabilidade:** 2 / 48 = **1/24**. Resposta **B**.",
        {"A": "1/48 esquece que há **duas** cédulas de R$ 10.",
         "C": "1/16 não corresponde à contagem correta de casos possíveis.",
         "D": "5/12 é muito alto; seria a chance de algo bem mais comum, não de um valor exato.",
         "E": "1/4 corresponde só à chance de tirar uma cédula de R$ 10 (2 em 8), sem considerar as moedas."},
        "Probabilidade = **favoráveis ÷ possíveis**. Conte as cédulas iguais como **objetos diferentes** (cada uma pode ser sorteada) e use combinação para as moedas (a ordem não importa).",
        [rec("combinacao", "correta"), rec("pfc", "dica"), rec("equiprob", "E")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade de retirar um valor exato (cédula + duas moedas)"),
         cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Combinação de moedas e princípio multiplicativo")],
        "**Objetivo:** contar casos possíveis e favoráveis num sorteio composto.\n\n**O que facilita:** só existe uma combinação de moedas que dá 0,75.\n\n**O que dificulta:** montar o espaço amostral (8 × 6) e lembrar que há duas cédulas de R$ 10 (A). Pelos dados do INEP, a questão de Matemática mais difícil desta parte.\n\n**Dados do INEP:** H28; dificílima.\n\n" + SEM_RES,
        "Monte a situação com notas e moedas de brinquedo em saquinhos e faça a turma sortear várias vezes, anotando os resultados. Compare a frequência observada com a probabilidade calculada.",
        "Pagamentos por Pix e cartão reduziram o uso de dinheiro vivo no Brasil, mas problemas de troco e de contagem de moedas continuam aparecendo no comércio e em provas.",
        recp("combinacao", "pfc")),
    "160": mc(
        "O gráfico de barras mostra quantos funcionários recebem cada quantidade de salários mínimos:\n- 1 salário: 10 funcionários\n- 2 salários: 30\n- 4 salários: 30\n- 5 salários: 50\n- 7 salários: 40\n\nA pergunta: qual é a **média** de salários mínimos por funcionário?",
        "Use a **média ponderada** (cada valor multiplicado pelo número de funcionários):\n\n**1. Soma dos salários:** 1×10 + 2×30 + 4×30 + 5×50 + 7×40 = 10 + 60 + 120 + 250 + 280 = **720**.\n\n**2. Total de funcionários:** 10 + 30 + 30 + 50 + 40 = **160**.\n\n**3. Média:** 720 / 160 = **4,5**. Resposta **D**.",
        {"A": "2,7 não corresponde à média ponderada dos dados.",
         "B": "3,8 = (1 + 2 + 4 + 5 + 7) / 5: média simples dos valores, ignorando quantos funcionários recebem cada um.",
         "C": "4,0 é a média de 1 a 7 (incluindo 3 e 6, que ninguém recebe).",
         "E": "5,0 é a **moda** (valor mais frequente) e também a mediana; não é a média."},
        "Em gráfico de frequências, a média é **ponderada**: soma de (valor × frequência) dividida pelo **total de pessoas**, não pelo número de barras.",
        [rec("media_pond", "correta"), rec("tendencia_central", "E")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média aritmética ponderada a partir de gráfico de barras"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de gráfico de frequências")],
        "**Objetivo:** calcular a média ponderada a partir de um gráfico de barras.\n\n**O que facilita:** os valores das barras são redondos.\n\n**O que dificulta:** fazer a média simples dos valores do eixo (B) ou confundir média com moda (E).\n\n**Dados do INEP:** H27; dificuldade mediana.\n\n" + SEM_RES,
        "Faça uma pesquisa rápida na turma (por exemplo, número de irmãos), monte o gráfico de barras e calcule média, moda e mediana. Discuta qual medida representa melhor a turma.",
        "Médias salariais podem esconder desigualdades: poucos salários muito altos puxam a média para cima. Por isso pesquisas como a PNAD, do IBGE, divulgam também a mediana da renda.",
        recp("media_pond", "tendencia_central")),
}

salvar(PROVA, F)
