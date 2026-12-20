#!/usr/bin/env python3
"""ENEM 2014, 2ª aplicação, 2º dia (caderno 6): fichas das questões 166 a 175 (Matemática).

Todas as contas (resposta e valores dos distratores) foram conferidas em Python antes de gravar.
"""
from base import cl, mc, salvar
from r2014rea_D2_comum import PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026). Chaves em texto.
registrar("166", "para-fazer-um-piao-brinquedo-muito-apreciado-pelas-criancas-um-artesao-utilizara-o-torno-mecanico/", AS + "27896")
registrar("167", "para-pessoas-que-nao-gostam-de-correr-grandes-riscos-no-mercado-financeiro-aplicacao/", AS + "27899")
# 168: o título da página do Descomplica diz "Questão 167", mas o endereço e o texto são os desta questão.
registrar("168", "uma-pessoa-comprou-um-aquario-em-forma-de-um-paralelepipedo-retangulo-reto-com-40-cm-de-comprimento/", AS + "27902")
registrar("169", "em-2010-cerca-de-324-milhoes-de-passageiros-foram-transportados-entre-os-estados-unidos-e-o-brasil/", AS + "27904")
registrar("170", "o-brasil-desenvolveu-tecnicas-proprias-de-plantio-e-colheita-de-cana-de-acucar-tornando-se-o-maior/", AS + "27907")
# 171: a página do Descomplica apareceu com a letra A, embora a conta dela chegue a 20% (E no gabarito oficial);
# por isso fica só a Assaad, que indica E.
registrar("171", None, AS + "27909")
registrar("172", "um-procedimento-padrao-para-aumentar-capacidade-numero-de-senhas-de-banco-e-acrescentar-mais/", AS + "27912")
# 173: só a página do Descomplica apareceu na busca.
registrar("173", "andre-carlos-e-fabio-estudam-em-uma-mesma-escola-e-desejam-saber-quem-mora-mais-perto-da-escola/")
registrar("174", "alunos-de-um-curso-de-engenharia-desenvolveram-um-robo-anfibio-que-executa-saltos-somente/", AS + "27916")
# 175: o título da página do Descomplica diz "Questão 172", mas o endereço e o texto são os desta questão.
registrar("175", "um-clube-de-futebol-abriu-inscricoes-para-novos-jogadores-inscreveram-se-48-candidatos/", AS + "27919")

SEMORIGEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."
MAT = "Matemática"
NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
AGE = "Conhecimentos algébricos/geométricos"
VOL = "comprimentos, áreas e volumes"

F = {
    "166": mc(
        "Um artesão vai fazer um pião a partir de um cilindro de madeira de **6 cm de diâmetro e 7 cm de altura**. A parte de cima do pião será uma **semiesfera** e a de baixo, um **cone de 4 cm de altura**, com o vértice no centro da base do cilindro. Use **π = 3**; volume da esfera = (4/3)πr³; do cilindro = S·h; do cone = (1/3)·S·h.\n\nA pergunta: quanta madeira será descartada, em cm³?",
        "O raio é 3 cm (metade do diâmetro), e a área da base é S = 3 × 3² = **27 cm²**.\n1) Cilindro: 27 × 7 = **189 cm³**.\n2) Semiesfera: metade de (4/3) × 3 × 3³ = **54 cm³** (a semiesfera tem altura 3 cm, e 3 + 4 = 7 cm, a altura do cilindro).\n3) Cone: (1/3) × 27 × 4 = **36 cm³**.\n4) Pião: 54 + 36 = 90 cm³. Descarte: 189 − 90 = **99 cm³**. Resposta **E**.",
        {"A": "45 cm³ usa a esfera inteira (108 cm³) no lugar da semiesfera: 189 − 108 − 36.",
         "B": SEMORIGEM,
         "C": SEMORIGEM,
         "D": "90 cm³ é o volume do pião, e não o da madeira descartada."},
        "Calcule o volume do cilindro e o do pião (semiesfera + cone). A madeira descartada é a diferença.",
        recs("166"),
        [cl(MAT, GEO, VOL, "Volumes de cilindro, cone e semiesfera")],
        prof("166",
             "calcular o volume descartado a partir dos volumes de cilindro, semiesfera e cone.",
             "todas as fórmulas são dadas e π = 3 simplifica as contas.",
             "são três volumes, e é fácil usar a esfera inteira em vez da semiesfera (A) ou parar no volume do pião (D)."),
        "Peça que a turma modele um pião com massinha a partir de um cilindro e pese a sobra para comparar com o cálculo.",
        "Tornos mecânicos e impressoras 3D trabalham com o mesmo cálculo de volumes para estimar material usado e descartado.",
        recsp("166"),
        fontes("166")),
    "167": mc(
        "Rentabilidade anual da caderneta de poupança (%): 2005: **7,0**; 2006: **4,9**; 2007: **6,4**; 2008: **6,2**; 2009: **7,2**; 2010: **6,8**; 2011: **7,0**.\n\nA pergunta: qual é a mediana dos percentuais?",
        "Em ordem crescente: 4,9; 6,2; 6,4; **6,8**; 7,0; 7,0; 7,2.\nSão 7 valores (número ímpar), e a mediana é o do meio, o **4º**: **6,8**. Resposta **D**.",
        {"A": "6,2 é o 4º valor da tabela na ordem dos anos, sem colocar os dados em ordem crescente.",
         "B": "6,5 é a média dos sete percentuais, e não a mediana.",
         "C": SEMORIGEM,
         "E": "7,0 é a moda (o valor que mais se repete), e não a mediana."},
        "Coloque os valores em ordem crescente. Qual fica exatamente no meio?",
        recs("167"),
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Mediana com número ímpar de dados")],
        prof("167",
             "calcular a mediana de um conjunto de dados de uma tabela.",
             "são só sete valores.",
             "A atrai quem pega o valor do meio da tabela sem ordenar; B e E, quem confunde mediana com média ou moda."),
        "Peça que a turma calcule média, moda e mediana dos mesmos dados e compare os três valores.",
        "A rentabilidade da poupança depende da taxa Selic, e desde 2012 segue uma regra que a liga a essa taxa.",
        recsp("167"),
        fontes("167")),
    "168": mc(
        "Um aquário tem **40 cm × 15 cm × 20 cm** (altura 20 cm). Ele foi enchido até a **metade** da capacidade. Serão colocadas pedrinhas de **50 cm³** cada, que ficarão submersas, até o nível da água ficar a **6 cm do topo**.\n\nA pergunta: quantas pedrinhas devem ser colocadas?",
        "1) Metade da capacidade = água até **10 cm** de altura.\n2) Nível final: 20 − 6 = **14 cm**. A água sobe **4 cm**.\n3) Volume que as pedrinhas ocupam: 40 × 15 × 4 = **2 400 cm³**.\n4) Número de pedrinhas: 2 400 ÷ 50 = **48**. Resposta **A**.",
        {"B": "72 usa os 6 cm (distância até o topo) como se fosse a subida da água: 40 × 15 × 6 ÷ 50.",
         "C": SEMORIGEM,
         "D": "120 corresponde ao volume de água já colocado (metade do aquário, 6 000 cm³) dividido por 50.",
         "E": "168 corresponde ao volume até o nível final de 14 cm (8 400 cm³) dividido por 50, sem descontar a água."},
        "Até que altura estava a água? Até que altura deve chegar? Quanto o nível sobe?",
        recs("168"),
        [cl(MAT, GEO, VOL, "Volume de paralelepípedo e deslocamento de água")],
        prof("168",
             "relacionar a subida do nível da água ao volume dos objetos submersos.",
             "as medidas dão contas inteiras.",
             "é preciso descobrir a altura inicial (10 cm) e a final (14 cm), e B atrai quem usa os 6 cm como subida."),
        "Faça o experimento com um copo graduado e objetos pequenos, medindo quanto o nível sobe.",
        "O mesmo princípio do deslocamento de água é usado para medir o volume de objetos de forma irregular.",
        recsp("168"),
        fontes("168")),
    "169": mc(
        "Em 2010, cerca de **3,24 milhões** de passageiros foram transportados entre os **Estados Unidos** e o Brasil. Gráfico de setores com a distribuição dos passageiros entre o Brasil e os cinco destinos mais procurados: **EUA 35%**, Argentina 30%, **Portugal 16%**, **França 11%**, Chile 8%.\n\nA pergunta: qual é o valor mais próximo do total de passageiros entre o Brasil e os países europeus do gráfico?",
        "1) Os 3,24 milhões correspondem aos **35%** dos EUA. Total: 3 240 000 ÷ 0,35 ≈ **9 257 143** passageiros.\n2) Europeus: Portugal + França = 16% + 11% = **27%**.\n3) 27% do total: 0,27 × 9 257 143 ≈ **2 499 428**. Resposta **D**.",
        {"A": "874 800 é 27% de 3,24 milhões: aplica a porcentagem sobre os passageiros dos EUA, e não sobre o total.",
         "B": "1 018 285 corresponde só à França (11% do total).",
         "C": "1 481 142 corresponde só a Portugal (16% do total).",
         "E": "3 240 000 é o número de passageiros dos Estados Unidos."},
        "Os 3,24 milhões correspondem a qual porcentagem do gráfico? Com isso, descubra o total antes de calcular os europeus.",
        recs("169"),
        [cl(MAT, NUM, "porcentagem e juros", "Descobrir o total a partir de uma parte percentual"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de gráfico de setores")],
        prof("169",
             "calcular o total a partir de uma parte percentual e depois a soma de outros setores.",
             "o gráfico traz os percentuais escritos.",
             "A atrai quem aplica os 27% sobre os 3,24 milhões, que são só a parte dos EUA."),
        "Peça que a turma calcule o número de passageiros de cada destino do gráfico e confira que a soma dá o total.",
        "A Anac divulga anualmente as estatísticas de passageiros por destino no transporte aéreo internacional.",
        recsp("169"),
        fontes("169")),
    "170": mc(
        "Na safra 2010/2011, o Brasil produziu **624 milhões de toneladas** de cana em **8,1 milhões de hectares**. Na safra 1974/1975, a produtividade foi de **47 toneladas por hectare**.\n\nA pergunta: qual foi, aproximadamente, a taxa de crescimento da produtividade entre as duas safras?",
        "1) Produtividade 2010/2011: 624 ÷ 8,1 ≈ **77 t/ha**.\n2) Crescimento: (77 − 47) ÷ 47 ≈ 30 ÷ 47 ≈ **0,64 = 64%**. Resposta **C**.",
        {"A": SEMORIGEM,
         "B": "30 é o aumento em toneladas por hectare (77 − 47), e não a taxa percentual.",
         "D": "77 é a produtividade atual em t/ha, e não a taxa de crescimento.",
         "E": "164% é a razão entre as produtividades (77 ÷ 47 ≈ 1,64), e não o crescimento; faltou descontar os 100% iniciais."},
        "Calcule a produtividade atual (toneladas ÷ hectares). Depois compare com 47: quanto aumentou, em porcentagem?",
        recs("170"),
        [cl(MAT, NUM, "porcentagem e juros", "Taxa de crescimento percentual"),
         cl(MAT, NUM, "razões e proporções", "Produtividade em toneladas por hectare")],
        prof("170",
             "calcular a produtividade e sua taxa de crescimento percentual.",
             "a divisão 624 ÷ 8,1 dá um número próximo de 77.",
             "E atrai quem esquece de descontar os 100% da razão 1,64, e B, quem para na diferença absoluta."),
        "Peça que a turma calcule a taxa de crescimento de outro dado conhecido (preço de um produto, população da cidade) com o mesmo método.",
        "O Brasil segue como maior produtor mundial de cana-de-açúcar, usada para açúcar e etanol.",
        recsp("170"),
        fontes("170")),
    "171": mc(
        "Probabilidade do número de frutos de uma planta: 0 frutos: **0,65**; 1: **0,15**; 2: **0,13**; 3: **0,03**; 4: **0,03**; 5 ou mais: **0,01**.\n\nA pergunta: qual é a probabilidade de a planta ter **pelo menos dois** frutos?",
        "\"Pelo menos dois\" significa 2, 3, 4 ou 5 ou mais frutos:\n0,13 + 0,03 + 0,03 + 0,01 = **0,20 = 20%**.\n(Outra forma: 1 − 0,65 − 0,15 = 0,20.) Resposta **E**.",
        {"A": "3% é a probabilidade de exatamente 3 frutos (ou de exatamente 4).",
         "B": "7% soma só os casos de 3 ou mais frutos (0,03 + 0,03 + 0,01), deixando de fora os 2 frutos.",
         "C": "13% é a probabilidade de exatamente 2 frutos.",
         "D": "16% soma só 2 e 3 frutos (0,13 + 0,03), deixando de fora 4 e 5 ou mais."},
        "Que números de frutos entram em \"pelo menos dois\"? Some as probabilidades deles.",
        recs("171"),
        [cl(MAT, EST, "noções de probabilidade", "Probabilidade de \"pelo menos\" e evento complementar")],
        prof("171",
             "somar probabilidades de eventos que atendem à condição \"pelo menos dois\".",
             "a tabela já traz as probabilidades.",
             "é preciso incluir todos os casos de 2 para cima, e C e D atraem quem esquece alguns."),
        "Peça que a turma resolva também pelo complementar (1 menos 0 e 1 fruto) e confira que o resultado é o mesmo.",
        "Previsões de safra usam probabilidades parecidas para estimar a produção de frutos por planta.",
        recsp("171"),
        fontes("171")),
    "172": mc(
        "Um banco quer acrescentar **dois novos caracteres** à senha, um no início e outro no final. Eles devem ser **vogais**, e o sistema diferencia **maiúsculas de minúsculas**.\n\nA pergunta: por quanto fica multiplicado o número de senhas possíveis?",
        "Há 5 vogais, e cada uma pode ser maiúscula ou minúscula: **10 opções** para cada novo caractere (a, e, i, o, u, A, E, I, O, U).\nPelo princípio multiplicativo, com dois caracteres: 10 × 10 = **100**. O número de senhas fica multiplicado por **100**. Resposta **A**.",
        {"B": SEMORIGEM,
         "C": SEMORIGEM,
         "D": "25 ignora a diferença entre maiúsculas e minúsculas: 5 × 5.",
         "E": "20 soma as possibilidades (10 + 10) em vez de multiplicar."},
        "Quantas opções há para cada novo caractere? Como se combinam as opções de duas posições?",
        recs("172"),
        [cl(MAT, NUM, "princípios de contagem", "Princípio multiplicativo em senhas")],
        prof("172",
             "aplicar o princípio multiplicativo para contar novas combinações de senha.",
             "o número de opções por posição é pequeno e fácil de listar.",
             "D atrai quem esquece as maiúsculas; E, quem soma em vez de multiplicar."),
        "Peça que a turma calcule quantas senhas de 4 dígitos existem e por quanto esse número muda ao acrescentar um dígito.",
        "Senhas mais longas e com tipos variados de caracteres são mais seguras porque multiplicam o número de combinações possíveis.",
        recsp("172"),
        fontes("172")),
    "173": mc(
        "André mora a **cinco vinte avos** (5/20) de um quilômetro da escola. Carlos mora a **seis quartos** (6/4) de um quilômetro. Fábio, a **quatro sextos** (4/6) de um quilômetro.\n\nA pergunta: qual é a ordem dos estudantes da maior para a menor distância até a escola?",
        "Transformando em decimais:\n- André: 5/20 = **0,25 km**;\n- Carlos: 6/4 = **1,5 km**;\n- Fábio: 4/6 ≈ **0,67 km**.\nDa maior para a menor: **Carlos, Fábio, André**. Resposta **D**.",
        {"A": "Coloca André em primeiro, mas ele é o que mora mais perto (0,25 km).",
         "B": "André, Fábio e Carlos é a ordem **crescente** (da menor para a maior distância).",
         "C": "Carlos, André e Fábio coloca André (0,25 km) antes de Fábio (0,67 km).",
         "E": "Fábio, Carlos e André coloca Fábio antes de Carlos, mas 4/6 é menor que 6/4."},
        "Transforme cada fração em número decimal (ou em frações de mesmo denominador) e compare.",
        recs("173"),
        [cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação de frações")],
        prof("173",
             "comparar frações escritas por extenso e ordená-las.",
             "as frações se convertem facilmente em decimais.",
             "B atrai quem ordena em ordem crescente quando a pergunta pede decrescente."),
        "Peça que a turma coloque as três frações numa reta numérica de 0 a 2 km.",
        "Aplicativos de mapa mostram distâncias em quilômetros com decimais, e a leitura de frações ajuda a compará-las.",
        recsp("173"),
        fontes("173")),
    "174": mc(
        "Um robô salta só nas direções norte, sul, leste e oeste. Norte é o sentido em que **y cresce**; leste, o sentido em que **x cresce**. A posição inicial **P** está no ponto **(−1, 1)** do plano cartesiano. Cada salto vale uma unidade. Comandos: **4 norte, 2 leste e 3 sul**.\n\nA pergunta: qual será a posição final do robô?",
        "Partindo de P = (−1, 1):\n- 4 norte: y aumenta 4 → (−1, 5);\n- 2 leste: x aumenta 2 → (1, 5);\n- 3 sul: y diminui 3 → **(1, 2)**. Resposta **C**.",
        {"A": SEMORIGEM,
         "B": SEMORIGEM,
         "D": SEMORIGEM,
         "E": SEMORIGEM},
        "Leia as coordenadas de P no gráfico. Norte e sul mudam qual coordenada? E leste e oeste?",
        recs("174"),
        [cl(MAT, AGE, "plano cartesiano", "Deslocamentos no plano cartesiano")],
        prof("174",
             "aplicar deslocamentos nas direções norte, sul, leste e oeste a partir de um ponto do plano cartesiano.",
             "cada comando muda só uma coordenada.",
             "o aluno precisa ler corretamente as coordenadas de P (que tem x negativo) no gráfico."),
        "Desenhe um plano cartesiano no chão da quadra e peça que alunos executem comandos de \"robô\" para chegar a pontos dados.",
        "Robôs de entrega e aspiradores automáticos se orientam por coordenadas parecidas com as do plano cartesiano.",
        recsp("174"),
        fontes("174")),
    "175": mc(
        "Um clube teve **48 candidatos**. **7/8** têm mais de 14 anos e foram pré-selecionados. Desses, **1/2** tem a estatura mínima e, desses, **2/3** têm bom preparo físico.\n\nA pergunta: quantos candidatos foram selecionados?",
        "Aplicando as frações em sequência:\n1) 7/8 de 48 = **42** pré-selecionados.\n2) 1/2 de 42 = **21** com estatura mínima.\n3) 2/3 de 21 = **14** selecionados. Resposta **B**.",
        {"A": SEMORIGEM,
         "C": SEMORIGEM,
         "D": "32 é 2/3 de 48: aplica só a última fração ao total de candidatos.",
         "E": "42 é o número de pré-selecionados, só a primeira etapa."},
        "Aplique cada fração sobre o resultado da etapa anterior, e não sobre os 48.",
        recs("175"),
        [cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Fração de fração em etapas sucessivas")],
        prof("175",
             "aplicar frações sucessivas sobre resultados de etapas anteriores.",
             "os números se dividem exatamente em cada etapa.",
             "D atrai quem aplica uma fração direto aos 48; E, quem para na primeira etapa."),
        "Peça que a turma calcule a fração total (7/8 × 1/2 × 2/3 = 7/24) e confira que 7/24 de 48 também dá 14.",
        "Processos seletivos com várias etapas, como as peneiras dos clubes, eliminam candidatos em cada fase.",
        recsp("175"),
        fontes("175")),
}

salvar(PROVA, F)
