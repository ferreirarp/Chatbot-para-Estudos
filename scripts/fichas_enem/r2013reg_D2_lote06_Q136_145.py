#!/usr/bin/env python3
"""ENEM 2013, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 136 a 145 (Matemática).

Todas as contas (resposta e valores dos distratores) foram refeitas antes de gravar; figuras conferidas nas
páginas 19-21 do PDF renderizadas com pdftoppm (Q145: 17 poltronas escuras contadas na figura ampliada).
"""
from base import cl, mc, salvar
from r2013reg_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Firecrawl sem créditos: letras lidas no resultado do WebSearch (21/12/2026) para a página de cada questão no
# Descomplica, todas iguais ao gabarito oficial. Q143: a busca trouxe a conta (40 km), mas não a letra: sem_letra.
# Endereços copiados de docs/status/listas/descomplica_2013_D2.txt (os mesmos apareceram na busca).
registrar("136", "as-torres-puerta-de-europa-sao-duas-torres-inclinadas-uma-contra-a-outra-construidas-numa-avenida/")
registrar("137", "as-notas-de-um-professor-que-participou-de-um-processo-seletivo-em-que-a-banca-avaliadora-era/")
registrar("138", "um-banco-solicitou-aos-seus-clientes-a-criacao-de-uma-senha-pessoal-de-seis-digitos-formada/")
registrar("139", "uma-torneira-nao-foi-fechada-corretamente-e-ficou-pingando-da-meia-noite-as-seis-horas-da-manha/")
registrar("140", "um-comerciante-visita-um-centro-de-vendas-para-fazer-cotacao-de-precos-dos-produtos-que-deseja/")
registrar("141", "em-um-sistema-de-dutos-tres-canos-iguais-de-raio-externo-30-cm-sao-soldados-entre-si/")
registrar("142", "o-indice-de-eficiencia-utilizado-por-um-produtor-de-leite-para-qualificar-suas-vacas-e/")
registrar("143", "secretaria-de-saude-de-um-municipio-avalia-um-programa-que-disponibiliza-para-cada-aluno/", sem_letra=True)
registrar("144", "cidade-de-guarulhos-sp-tem-o-8o-pib-municipal-brasil-alem-maior-aeroporto-da-america/")
registrar("145", "em-um-certo-teatro-poltronas-sao-divididas-em-setores-figura-apresenta-vista-setor-3/")

SEMORIGEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."
NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
VOL = "comprimentos, áreas e volumes"
FIG = "características das figuras geométricas planas e espaciais"
RAZ = "razões e proporções"
ESC = "grandezas, unidades de medida e escalas"
DADOS = "representação e análise de dados"

F = {
    "136": mc(
        "As torres Puerta de Europa, em Madri, são inclinadas **15° com a vertical** e têm **altura de 114 m** (segmento AB na figura). Cada torre é um prisma oblíquo de **base quadrada**. Na foto, A é o canto do topo e B é o pé da torre, na vertical abaixo de A; o lado da base aparece como o afastamento horizontal entre o topo e a base.\n\nUsando **tg 15° ≈ 0,26** e duas casas decimais, qual é a área da base do prédio?",
        "No triângulo retângulo formado pela altura AB (114 m, cateto vertical) e pelo afastamento horizontal (cateto oposto ao ângulo de 15°), o afastamento é o **lado L da base**:\n\nL = 114 · tg 15° = 114 · 0,26 = **29,64 m**.\n\nA base é quadrada, então:\n\nárea = L² = 29,64² ≈ **878,53 m²**, que é **maior que 700 m²**. Resposta **E**.",
        {"A": "29,64 é o lado da base, em metros; quem esquece de elevar ao quadrado compara um comprimento com uma área.",
         "B": SEMORIGEM,
         "C": SEMORIGEM,
         "D": SEMORIGEM},
        "No triângulo com o ângulo de 15° no topo, qual cateto é a altura de 114 m e qual é o lado da base? Que razão trigonométrica liga os dois?",
        recs("136"),
        [cl(MAT, GEO, "trigonometria do ângulo agudo", "Tangente no triângulo retângulo"),
         cl(MAT, GEO, VOL, "Área de base quadrada de prisma oblíquo")],
        prof("136",
             "usar a tangente de um ângulo agudo para obter o lado da base e calcular sua área.",
             "o valor de tg 15° é dado e a base é quadrada.",
             "o aluno precisa identificar na foto que o lado da base é o cateto oposto ao ângulo de 15° e lembrar de elevar ao quadrado; quem para no lado (29,64) marca A.",
             "A H9 pede utilizar conhecimentos geométricos de espaço e forma na seleção de argumentos propostos como solução de problemas do cotidiano: o aluno usa trigonometria e área para avaliar o espaço ocupado pelo prédio."),
        "Peça que os alunos meçam a sombra de um poste e o ângulo do sol com um transferidor improvisado e estimem a altura do poste pela tangente.",
        "Prédios inclinados, como as torres Puerta de Europa, exigem cálculos de estrutura que usam trigonometria para garantir a estabilidade.",
        recsp("136"),
        fontes("136")),
    "137": mc(
        "Um professor recebeu de cada um dos cinco avaliadores duas notas (conhecimentos específicos e pedagógicos). Gráfico:\n\n- Avaliador A: 18 e 16;\n- Avaliador B: 17 e 13;\n- Avaliador C: 14 e 1;\n- Avaliador D: 19 e 14;\n- Avaliador E: 16 e 12.\n\nA média final era a média aritmética das 10 notas. Com um novo critério, descartam-se a maior e a menor nota.\n\nA pergunta: a nova média, em relação à anterior, é quanto maior ou menor?",
        "**Média anterior:** soma das 10 notas = 34 + 30 + 15 + 33 + 28 = 140; média = 140 ÷ 10 = **14**.\n\n**Nova média:** tirando a maior (19) e a menor (1), a soma fica 140 − 20 = 120, com 8 notas; média = 120 ÷ 8 = **15**.\n\nA nova média é **1,00 ponto maior**. Resposta **B**.",
        {"A": SEMORIGEM,
         "C": "É a diferença certa com o sinal trocado: a média subiu de 14 para 15, não desceu.",
         "D": SEMORIGEM,
         "E": "Sai de dividir a nova soma (120) por 10 em vez de 8: 120 ÷ 10 = 12, que daria 2 pontos a menos."},
        "Some as 10 notas e divida por 10. Depois tire a maior e a menor: quantas notas sobram para dividir?",
        recs("137"),
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Média aritmética com descarte de extremos"),
         cl(MAT, EST, DADOS, "Leitura de gráfico de colunas duplas")],
        prof("137",
             "calcular a média aritmética antes e depois de descartar os valores extremos.",
             "as notas estão escritas sobre as colunas do gráfico.",
             "a nota 1 do avaliador C é um valor muito baixo, e o aluno precisa lembrar de dividir a nova soma por 8, e não por 10 (erro que leva a E).",
             "A H27 pede calcular medidas de tendência central ou de dispersão de um conjunto de dados expressos em tabela ou gráfico: o aluno calcula duas médias a partir do gráfico e as compara."),
        "Dê à turma um conjunto de notas com um valor muito baixo e peça que calculem a média com e sem ele, discutindo por que algumas competições descartam as notas extremas.",
        "Algumas competições esportivas com notas de juízes descartam a maior e a menor nota para reduzir o peso de avaliações extremas.",
        recsp("137"),
        fontes("137")),
    "138": mc(
        "Um banco usava senhas de **seis dígitos** só com algarismos de 0 a 9. A nova senha terá seis caracteres, podendo usar as **26 letras** (maiúsculas e minúsculas, consideradas diferentes) e os **10 algarismos**. O **coeficiente de melhora** é a razão entre o novo número de senhas possíveis e o antigo.\n\nQual é o coeficiente de melhora?",
        "**Antes:** cada uma das 6 posições tem 10 opções (algarismos podem se repetir): 10⁶ senhas.\n\n**Depois:** cada posição tem 26 minúsculas + 26 maiúsculas + 10 algarismos = **62** opções: 62⁶ senhas.\n\nCoeficiente = **62⁶ / 10⁶**. Resposta **A**.",
        {"B": "62!/10! conta como se todos os 62 ou todos os 10 símbolos fossem usados numa fila, sem repetição; a senha tem só 6 posições e aceita repetição.",
         "C": "É a razão entre combinações de 62 e de 10 símbolos tomados 6 a 6: ignora a ordem e proíbe repetição, mas numa senha a ordem importa e os símbolos podem repetir.",
         "D": "Faz uma diferença de fatoriais; o coeficiente pedido é uma razão, e os fatoriais não contam senhas de 6 posições.",
         "E": "Calcula quantas senhas a mais existem (diferença), e não a razão pedida."},
        "Quantas opções há para o primeiro caractere da senha nova? E para o segundo? Os caracteres podem se repetir?",
        recs("138"),
        [cl(MAT, NUM, "princípios de contagem", "Princípio multiplicativo com repetição"),
         cl(MAT, NUM, RAZ, "Razão entre números de possibilidades")],
        prof("138",
             "aplicar o princípio multiplicativo com repetição e comparar dois totais por uma razão.",
             "o enunciado define o coeficiente como razão e informa todos os símbolos possíveis.",
             "é preciso contar 26 + 26 + 10 = 62 (maiúsculas distintas de minúsculas) e não confundir com fatoriais ou combinações, que aparecem nas alternativas B e C.",
             "A H2 pede identificar padrões numéricos ou princípios de contagem: o aluno usa o princípio multiplicativo para contar senhas nos dois sistemas."),
        "Peça que os alunos calculem quantas senhas de 4 dígitos existem e quantas de 4 caracteres com letras e números, e quanto tempo levaria testar todas a uma senha por segundo.",
        "Serviços on-line recomendam senhas longas, com letras maiúsculas, minúsculas, números e símbolos, para dificultar a descoberta por tentativa.",
        recsp("138"),
        fontes("138")),
    "139": mc(
        "Uma torneira ficou pingando da **meia-noite às seis horas**, com **uma gota a cada 3 segundos**. Cada gota tem **0,2 mL**.\n\nQual é o valor mais aproximado da água desperdiçada, em litros?",
        "**Tempo:** 6 h = 6 × 3 600 s = 21 600 s.\n\n**Gotas:** 21 600 ÷ 3 = 7 200 gotas.\n\n**Volume:** 7 200 × 0,2 mL = 1 440 mL = **1,44 L ≈ 1,4 L**. Resposta **C**.",
        {"A": "0,2 é o volume de uma gota em mililitros; não é o total.",
         "B": SEMORIGEM,
         "D": "Multiplica os segundos por 3 em vez de dividir: 21 600 × 3 = 64 800 gotas; 64 800 × 0,2 mL = 12 960 mL ≈ 12,9 L.",
         "E": "Multiplica os segundos por 3 e esquece o volume da gota: 64 800 tratado como mililitros dá 64,8 L."},
        "Quantos segundos há em 6 horas? Se cai uma gota a cada 3 segundos, quantas gotas caem?",
        recs("139"),
        [cl(MAT, GEO, ESC, "Conversão de horas em segundos e de mililitros em litros"),
         cl(MAT, NUM, "relações de dependência entre grandezas", "Frequência e volume total")],
        prof("139",
             "resolver um problema de medidas com conversão de unidades de tempo e de volume.",
             "os dados são poucos e as contas são diretas.",
             "há duas conversões (horas em segundos e mL em L) e uma divisão que pode virar multiplicação, erro que leva a D e E.",
             "A H12 pede resolver situação-problema que envolva medidas de grandezas: o aluno converte tempo e volume para calcular o desperdício."),
        "Peça que os alunos meçam em casa quanto tempo leva para uma torneira pingando encher um copo e estimem o desperdício em um mês.",
        "Campanhas de economia de água orientam consertar torneiras pingando, porque o desperdício se acumula ao longo do tempo.",
        recsp("139"),
        fontes("139")),
    "140": mc(
        "Um comerciante aproveita **100%** do que compra de produtos do **tipo A** e só **90%** dos produtos do **tipo B**. Ele quer o menor custo pelo que realmente aproveita. Preço por kg (A; B):\n\n- Arroz: 2,00; 1,70\n- Feijão: 4,50; 4,10\n- Soja: 3,80; 3,50\n- Milho: 6,00; 5,30\n\nQue tipos de arroz, feijão, soja e milho ele deve escolher?",
        "No tipo B, cada kg comprado rende só 0,9 kg aproveitável, então o custo do kg aproveitado é **preço B ÷ 0,9**:\n\n- Arroz: 1,70 ÷ 0,9 ≈ 1,89 < 2,00 → **B**\n- Feijão: 4,10 ÷ 0,9 ≈ 4,56 > 4,50 → **A**\n- Soja: 3,50 ÷ 0,9 ≈ 3,89 > 3,80 → **A**\n- Milho: 5,30 ÷ 0,9 ≈ 5,89 < 6,00 → **B**\n\nSequência B, A, A, B. Resposta **D**.",
        {"A": "Escolhe A em todos; mas no arroz e no milho o tipo B sai mais barato mesmo com a perda de 10%.",
         "B": "Inverte as escolhas do arroz e do feijão: o arroz B (≈ 1,89) é melhor que o A, e o feijão A (4,50) é melhor que o B (≈ 4,56).",
         "C": "Erra os quatro produtos: arroz e milho devem ser B, feijão e soja devem ser A.",
         "E": "Escolhe B em todos olhando só o preço de compra, sem considerar que só 90% do tipo B é aproveitado."},
        "Se você compra 1 kg do tipo B e aproveita só 90%, quanto paga, na verdade, por kg aproveitado?",
        recs("140"),
        [cl(MAT, NUM, "porcentagem e juros", "Custo por quantidade aproveitada"),
         cl(MAT, NUM, RAZ, "Comparação de preços unitários")],
        prof("140",
             "comparar custos levando em conta a perda percentual de um dos produtos.",
             "os preços estão num quadro e a regra de aproveitamento é clara.",
             "quem compara só os preços de compra escolhe B em tudo (alternativa E); é preciso corrigir o preço do tipo B pela perda e fazer quatro comparações.",
             "A H5 pede avaliar propostas de intervenção na realidade utilizando conhecimentos numéricos: o aluno usa porcentagem para decidir a compra mais vantajosa."),
        "Leve embalagens de tamanhos diferentes de um mesmo produto e peça que os alunos calculem o preço por grama para decidir qual compensa.",
        "Comparar o preço por quilo ou por litro, informado nas etiquetas de supermercado, ajuda o consumidor a escolher a embalagem mais vantajosa.",
        recsp("140"),
        fontes("140")),
    "141": mc(
        "Três canos iguais, de **raio externo 30 cm**, são soldados entre si (cada um tocando os outros dois) e colocados dentro de um cano maior, de raio **R**, com uma folga de **10 cm** entre os canos soldados e o cano maior (garantida por espaçadores). Use **√3 ≈ 1,7**.\n\nQual é o valor de R, em centímetros?",
        "Os centros dos três canos formam um **triângulo equilátero de lado 60 cm** (30 + 30). O centro do cano maior é o centro desse triângulo, que fica a 2/3 da altura a partir de cada vértice:\n\naltura = 60·√3/2 = 30√3; distância centro–vértice = (2/3)·30√3 = 20√3 ≈ 20 × 1,7 = **34 cm**.\n\nR = 34 (até o centro de um cano) + 30 (raio do cano) + 10 (folga) = **74 cm**. Resposta **C**.",
        {"A": "Esquece a folga de 10 cm: 34 + 30 = 64.",
         "B": SEMORIGEM,
         "D": "Usa a altura inteira do triângulo (30√3 ≈ 51) em vez de 2/3 dela e esquece a folga: 51 + 30 = 81.",
         "E": "Usa a altura inteira do triângulo (≈ 51) em vez de 2/3 dela: 51 + 30 + 10 = 91."},
        "Ligue os centros dos três canos: que figura aparece, e qual é o lado dela? Onde fica o centro do cano maior nessa figura?",
        recs("141"),
        [cl(MAT, GEO, "circunferências", "Circunferências tangentes e circunscritas"),
         cl(MAT, GEO, "relações métricas nos triângulos", "Altura e centro do triângulo equilátero")],
        prof("141",
             "usar as propriedades do triângulo equilátero para calcular o raio de uma circunferência que envolve três outras.",
             "o valor de √3 é dado e a figura mostra o raio e a folga.",
             "o aluno precisa enxergar o triângulo equilátero dos centros e saber que o centro fica a 2/3 da altura; quem usa a altura toda chega a D ou E.",
             "A H8 pede resolver situação-problema que envolva conhecimentos geométricos de espaço e forma: o aluno combina triângulo equilátero e circunferências para dimensionar o cano."),
        "Peça que os alunos desenhem três moedas iguais encostadas e tracem o triângulo dos centros, medindo a distância do centro do triângulo a cada vértice.",
        "Feixes de cabos e tubulações usam arranjos de círculos encostados, e o tamanho do tubo externo é calculado pela geometria desses arranjos.",
        recsp("141"),
        fontes("141")),
    "142": mc(
        "O **índice de eficiência** de uma vaca é (tempo de lactação, em dias) × (produção média diária, em kg) ÷ (intervalo entre partos, em meses). A vaca é eficiente se o índice for no mínimo 281 kg/mês; entre várias, a mais eficiente é a de maior índice. Dados (dias; kg/dia; meses):\n\n- Malhada: 360; 12,0; 15\n- Mamona: 310; 11,0; 12\n- Maravilha: 260; 14,0; 12\n- Mateira: 310; 13,0; 13\n- Mimosa: 270; 12,0; 11\n\nQual é a vaca mais eficiente?",
        "Índices:\n\n- Malhada: 360 × 12 ÷ 15 = **288**\n- Mamona: 310 × 11 ÷ 12 ≈ **284,2**\n- Maravilha: 260 × 14 ÷ 12 ≈ **303,3**\n- Mateira: 310 × 13 ÷ 13 = **310**\n- Mimosa: 270 × 12 ÷ 11 ≈ **294,5**\n\nO maior é o da **Mateira**. Resposta **D**.",
        {"A": "A Malhada tem o maior tempo de lactação (360 dias), mas também o maior intervalo entre partos; seu índice é 288.",
         "B": "A Mamona tem o menor índice das cinco (≈ 284,2).",
         "C": "A Maravilha tem a maior produção diária (14 kg), mas o menor tempo de lactação; seu índice é ≈ 303,3, menor que 310.",
         "E": "A Mimosa tem o menor intervalo entre partos, mas seu índice (≈ 294,5) é menor que 310."},
        "Calcule o índice das cinco vacas com a mesma fórmula. Qual dá o maior resultado?",
        recs("142"),
        [cl(MAT, EST, DADOS, "Leitura de tabela e cálculo de índice"),
         cl(MAT, NUM, RAZ, "Índice como produto e quociente de grandezas")],
        prof("142",
             "aplicar uma fórmula de índice aos dados de uma tabela e comparar os resultados.",
             "a fórmula é explicada em palavras e a tabela é organizada.",
             "são cinco cálculos com divisões não exatas, e a tabela destaca valores máximos isolados (maior lactação, maior produção) que atraem para A e C.",
             "A H26 pede analisar informações expressas em gráficos ou tabelas como recurso para a construção de argumentos: o aluno usa os dados da tabela para justificar qual vaca é a mais eficiente."),
        "Peça que os alunos montem uma planilha com a fórmula do índice e testem o que acontece quando muda um dos dados de uma vaca.",
        "Índices que combinam várias medidas, como o de eficiência das vacas, são usados na produção agropecuária para comparar animais e lavouras.",
        recsp("142"),
        fontes("142")),
    "143": mc(
        "Um programa dá a cada aluno uma bicicleta para ir e voltar da escola. O aluno que mora mais longe fez sempre o mesmo trajeto, mostrado num quadriculado de **1 cm × 1 cm** em **escala 1 : 25 000**, durante **cinco dias**. Na figura, o caminho da casa à escola tem trechos verticais de 2, 3, 1 e 1 quadrados e trechos horizontais de 3, 2 e 4 quadrados.\n\nQuantos quilômetros o aluno percorreu nessa fase?",
        "**No mapa:** trechos verticais 2 + 3 + 1 + 1 = 7 cm; horizontais 3 + 2 + 4 = 9 cm; total **16 cm**.\n\n**No real:** na escala 1 : 25 000, 1 cm = 25 000 cm = 250 m. Então 16 cm = 4 000 m = **4 km** (só a ida).\n\n**Em cinco dias, ida e volta:** 4 × 2 × 5 = **40 km**. Resposta **E**.",
        {"A": "4 km é só uma ida; faltam a volta e os cinco dias.",
         "B": "8 km é ida e volta em um único dia; faltam os outros quatro dias.",
         "C": "16 é o comprimento do trajeto no mapa, em centímetros, sem aplicar a escala.",
         "D": "20 km considera os cinco dias, mas só a ida (4 × 5); falta a volta."},
        "Conte os quadradinhos do caminho. Quanto vale 1 cm na escala 1 : 25 000? Quantas viagens o aluno fez em cinco dias?",
        recs("143"),
        [cl(MAT, GEO, ESC, "Escala e conversão de cm em km"),
         cl(MAT, GEO, VOL, "Comprimento de trajeto em malha quadriculada")],
        prof("143",
             "usar a escala de um mapa para converter uma distância medida em malha quadriculada em distância real.",
             "o quadriculado permite contar os centímetros do trajeto.",
             "há três etapas (contar, converter a escala, multiplicar por ida e volta e por cinco dias), e cada etapa esquecida leva a uma alternativa errada.",
             "A H11 pede utilizar a noção de escalas na leitura de representação de situação do cotidiano: o aluno lê o mapa e converte a distância com a escala."),
        "Use um mapa do bairro da escola com escala e peça que cada aluno estime a distância de casa até a escola e o total percorrido numa semana.",
        "Aplicativos de mapas calculam distâncias reais a partir de representações em escala, o mesmo princípio usado nesta questão.",
        recsp("143"),
        fontes("143")),
    "144": mc(
        "Gráfico \"Crescimento - Indústria\" (IBGE, 2002-2008): Brasil 30,95%; estado de São Paulo 14,76%; capital São Paulo 3,57%; Guarulhos 60,52%.\n\nA pergunta: qual é a diferença entre o maior e o menor crescimento no polo industrial?",
        "Maior crescimento: Guarulhos, **60,52%**. Menor: capital São Paulo, **3,57%**.\n\nDiferença: 60,52 − 3,57 = **56,95**. Resposta **C**.",
        {"A": "Soma o maior com o do estado de São Paulo em vez de subtrair o menor: 60,52 + 14,76 = 75,28.",
         "B": "Soma o maior e o menor em vez de subtrair: 60,52 + 3,57 = 64,09.",
         "D": "Subtrai o do estado de São Paulo (14,76), que não é o menor: 60,52 − 14,76 = 45,76.",
         "E": SEMORIGEM},
        "Qual é a coluna mais alta e qual é a mais baixa do gráfico? O que significa \"diferença\"?",
        recs("144"),
        [cl(MAT, EST, DADOS, "Leitura de gráfico de colunas"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Subtração de decimais")],
        prof("144",
             "ler os valores extremos de um gráfico de colunas e calcular a diferença entre eles.",
             "os valores estão escritos sobre as colunas.",
             "o aluno precisa identificar que o menor é a capital (3,57%), e não o estado, e fazer a subtração, e não a soma.",
             "A H25 pede resolver problema com dados apresentados em tabelas ou gráficos: o aluno localiza o maior e o menor valor no gráfico e calcula a diferença."),
        "Peça que os alunos construam um gráfico de colunas com dados da própria turma (por exemplo, horas de sono) e calculem a amplitude.",
        "O IBGE divulga periodicamente o PIB dos municípios brasileiros, que permite comparar o tamanho e o crescimento das economias locais.",
        recsp("144"),
        fontes("144")),
    "145": mc(
        "A figura mostra o setor 3 de um teatro, com **7 fileiras de 10 poltronas** (70 no total). As escuras estão reservadas e as claras não foram vendidas. Contando por fileira, de cima para baixo, há 1, 2, 2, 4, 5, 3 e 0 poltronas escuras.\n\nQual é a razão entre as cadeiras reservadas e o total de cadeiras do setor?",
        "Reservadas: 1 + 2 + 2 + 4 + 5 + 3 + 0 = **17**. Total: 7 × 10 = **70**.\n\nRazão reservadas/total = **17/70**. Resposta **A**.",
        {"B": "17/53 compara reservadas com não vendidas (70 − 17 = 53), e não com o total.",
         "C": "53/70 é a razão das cadeiras não vendidas em relação ao total.",
         "D": "53/17 compara não vendidas com reservadas.",
         "E": "70/17 é a razão invertida: total sobre reservadas."},
        "Conte as poltronas escuras e o total de poltronas. Na razão pedida, qual número vai em cima?",
        recs("145"),
        [cl(MAT, NUM, RAZ, "Razão parte/todo"),
         cl(MAT, EST, DADOS, "Contagem em figura")],
        prof("145",
             "escrever a razão parte/todo a partir de uma contagem numa figura.",
             "a figura é organizada em fileiras de 10, o que ajuda a contar o total.",
             "é preciso contar com cuidado as poltronas escuras e não confundir \"total\" com \"não vendidas\" nem inverter a razão.",
             "A H1 pede reconhecer, no contexto social, diferentes significados e representações dos números e operações: o aluno representa a ocupação do setor por uma fração."),
        "Use a planta de assentos de um cinema ou ônibus e peça que os alunos escrevam frações para os lugares ocupados e livres.",
        "Sistemas de venda de ingressos on-line mostram mapas de assentos parecidos com o da questão, com lugares ocupados e livres em cores diferentes.",
        recsp("145"),
        fontes("145")),
}

salvar(PROVA, F)
