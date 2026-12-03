#!/usr/bin/env python3
"""ENEM 2025, aplicação especial de Belém (COP 30), 2º dia (caderno 7, azul): fichas das questões 171 a 180."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_belem_D2_CD7"
MAT = "Matemática"
NUM, GEO, EST, ALG = "Conhecimentos numéricos", "Conhecimentos geométricos", "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2025-belem/dia-2-questao-{n}"

for n in range(171, 181):
    novo(f"mem{n}", f"Resolução da questão {n} do ENEM 2025 Belém (caderno azul)", MEM.format(n=n), "comentario")
W = "https://pt.wikipedia.org/wiki/"
novo("retas_paralelas", "Retas paralelas", W + "Retas_paralelas", "wikipedia")
novo("transversal", "Transversal", W + "Transversal", "wikipedia")
novo("media_arit", "Média aritmética", W + "M%C3%A9dia_aritm%C3%A9tica", "wikipedia")
novo("media_pond", "Média aritmética ponderada", W + "M%C3%A9dia_aritm%C3%A9tica_ponderada", "wikipedia")
novo("funcao_afim", "Função afim", W + "Fun%C3%A7%C3%A3o_afim", "wikipedia")
novo("trapezio", "Trapézio (geometria)", W + "Trap%C3%A9zio_(geometria)", "wikipedia")
novo("rotacao", "Rotação (matemática)", W + "Rota%C3%A7%C3%A3o_(matem%C3%A1tica)", "wikipedia")

F = {
    "171": mc(
        "Uma escada em zigue-zague liga dois pisos **paralelos**. Na planta, o primeiro lance faz **32°** com o piso inferior; no ponto de virada da direita, o ângulo entre os lances é **67°**; no ponto de virada da esquerda, **65°**. O ângulo **x** fica no encontro do último lance com o piso superior, do lado de baixo.\n\nA pergunta: quanto vale x?",
        "Acompanhe a **inclinação** de cada lance em relação à horizontal (todos os pisos e patamares são paralelos):\n\n**1. Primeiro lance:** sobe para a direita com **32°** em relação à horizontal.\n\n**2. Segundo lance:** no vértice da direita, o ângulo entre os lances é 67°. O segundo lance volta para a esquerda subindo com inclinação de 67° − 32° = **35°** com a horizontal.\n\n**3. Terceiro lance:** no vértice da esquerda, o ângulo é 65°. O terceiro lance sobe para a direita com inclinação de 65° − 35° = **30°**.\n\n**4. Ângulo x:** é o ângulo entre o último lance (30° com a horizontal) e o piso superior, medido do lado de baixo: x = 180° − 30° = **150°**. Resposta **E**.\n\n(Regra útil: em zigue-zague entre paralelas, o ângulo de cada \"bico\" é a soma das inclinações dos dois segmentos que o formam.)",
        {"A": "146°30' não sai das relações entre paralelas; os ângulos da figura são inteiros e o resultado também.",
         "B": "147° corresponde a 180° − 33°, com erro na inclinação do último lance.",
         "C": "147°30' também não decorre dos dados; aparece com médias ou divisões indevidas entre os ângulos.",
         "D": "148° corresponde a 180° − 32°, como se o último lance tivesse a mesma inclinação do primeiro."},
        "Desenhe uma reta horizontal (paralela aos pisos) em cada vértice do zigue-zague e use **ângulos alternos internos**: o ângulo do bico se divide em duas inclinações.",
        [rec("retas_paralelas", "correta"), rec("transversal", "dica"), rec("mem171", "analise", "Memorize Vestibular")],
        [cl(MAT, GEO, "posições de retas", "Ângulos entre paralelas cortadas por segmentos em zigue-zague"),
         cl(MAT, GEO, "ângulos", "Ângulos alternos internos e suplementares")],
        "**Objetivo:** usar propriedades de retas paralelas para calcular um ângulo num zigue-zague.\n\n**O que facilita:** os pisos paralelos permitem traçar horizontais auxiliares.\n\n**O que dificulta:** é preciso traçar retas auxiliares em cada vértice e acompanhar as inclinações; as alternativas com minutos (146°30', 147°30') confundem quem não confia no próprio resultado.\n\n**Dados do INEP:** habilidade H8; difícil.",
        "Peça que os alunos reproduzam a figura com régua e transferidor, traçando as horizontais auxiliares em cada vértice. Depois generalizem: com ângulos a, b, c dados, qual é x?",
        "Normas de acessibilidade e segurança definem inclinações máximas para escadas e rampas; o cálculo de ângulos é parte do projeto de qualquer construção.",
        recp("retas_paralelas", "transversal")),
    "172": mc(
        "Um restaurante registrou, de segunda a sexta, o número de **mesas ocupadas** em cinco intervalos de uma hora. Há **3 garçons**, e cada um atende **no máximo 24 mesas por hora**. O gerente vai contratar garçons extras **só nos dias** em que os 3 não deram conta em algum intervalo.\n\nA pergunta: qual é o número mínimo de garçons extras em cada dia?",
        "**1. Capacidade atual:** 3 × 24 = **72 mesas por hora**.\n\n**2. Pico de cada dia** (maior valor da coluna) e garçons necessários (pico ÷ 24, arredondando para cima):\n- **Segunda:** 124 → 124 ÷ 24 ≈ 5,2 → **6** garçons → **+3**;\n- **Terça:** 110 → ≈ 4,6 → **5** → **+2**;\n- **Quarta:** 35 → cabe nos 72 → **0**;\n- **Quinta:** 56 → cabe → **0**;\n- **Sexta:** 105 → ≈ 4,4 → **5** → **+2**.\n\nResultado: **3 na segunda, 2 na terça e 2 na sexta**. Resposta **E**.",
        {"A": "A alternativa traz 5 na segunda, 4 na terça, 1 na quarta, 2 na quinta e 4 na sexta: são aproximadamente os garçons **totais** de cada dia (pico ÷ 24, arredondado para baixo), sem descontar os 3 que já existem. Quarta e quinta nem precisam de reforço.",
         "B": "A alternativa traz 2 na segunda, 2 na terça, 1 na quinta e 2 na sexta: a quinta não precisa de reforço (pico de 56 < 72), e 2 extras na segunda não bastam.",
         "C": "Com só 1 extra por dia (4 garçons = 96 mesas), não se atende o pico de 124 na segunda nem o de 110 na terça e o de 105 na sexta.",
         "D": "Com 2 extras na segunda (5 garçons = 120 mesas), o pico de 124 mesas não é atendido; são necessários 3."},
        "Em problemas de \"quantos são necessários\", divida e **arredonde para cima**. E responda o que se pede: os **novos** garçons, não o total.",
        [rec("mem172", "analise", "Memorize Vestibular")],
        [cl(MAT, EST, "representação e análise de dados", "Leitura de tabela e identificação do pico diário"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Divisão com arredondamento para cima")],
        "**Objetivo:** usar dados de uma tabela para dimensionar uma equipe.\n\n**O que facilita:** a tabela é clara e basta olhar o maior valor de cada coluna.\n\n**O que dificulta:** usar o **pico** (e não o total ou a média do dia), arredondar para cima e descontar os 3 garçons existentes.\n\n**Dados do INEP:** habilidade H26; dificuldade mediana.\n\n**Observação:** no banco de questões, o texto das alternativas A, B e C ficou deslocado (parte de A aparece em B, e assim por diante). As alternativas foram lidas como: A) 5 na segunda, 4 na terça, 1 na quarta, 2 na quinta e 4 na sexta; B) 2 na segunda, 2 na terça, 1 na quinta e 2 na sexta; C) 1 na segunda, 1 na terça e 1 na sexta. O gabarito (E) não é afetado.",
        "Peça que os alunos refaçam o cálculo usando o **total do dia** em vez do pico e discutam por que isso daria uma resposta errada (as mesas não chegam todas na mesma hora).",
        "Restaurantes e serviços de atendimento usam dados de horários de pico para montar escalas de trabalho; o mesmo raciocínio vale para caixas de supermercado e atendentes de hospital.",
        recp("mem172")),
    "173": mc(
        "Uma equipe tinha **média de altura 1,66 m**. Entraram **dois** estudantes, com **1,75 m** e **1,85 m**, e a média passou a **1,67 m**.\n\nA pergunta: quantos estudantes tem a **nova** equipe?",
        "Seja **n** o número inicial de estudantes.\n\n**1. Soma inicial das alturas:** 1,66n.\n\n**2. Nova soma:** 1,66n + 1,75 + 1,85 = 1,66n + 3,60.\n\n**3. Nova média:** (1,66n + 3,60) ÷ (n + 2) = 1,67\n1,66n + 3,60 = 1,67n + 3,34\n0,26 = 0,01n → **n = 26**.\n\n**4. Nova equipe:** 26 + 2 = **28** estudantes. Resposta **D**.",
        {"A": "14 não satisfaz a equação: com 12 iniciais, a média subiria mais que 0,01 m.",
         "B": "16 também não satisfaz a equação das médias.",
         "C": "26 é o número **inicial** de estudantes; a pergunta é sobre a equipe nova, com os dois que entraram.",
         "E": "30 passa do valor correto; não satisfaz a equação."},
        "Média → pense em **soma**: soma = média × quantidade. Monte a equação com as somas antes e depois.",
        [rec("media_arit", "correta"), rec("mem173", "analise", "Memorize Vestibular")],
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Nova média após inclusão de elementos"),
         cl(MAT, ALG, "equações e inequações", "Equação do 1º grau a partir de médias")],
        "**Objetivo:** usar a relação entre média, soma e quantidade para descobrir o número de elementos.\n\n**O que facilita:** a equação é de 1º grau.\n\n**O que dificulta:** trabalhar com decimais e responder a equipe **nova** (28), e não a inicial (26), que está nas alternativas.\n\n**Dados do INEP:** habilidade H28; difícil.",
        "Faça a pergunta inversa: se um aluno de 1,90 m entra numa turma de 30 com média 1,65 m, quanto a média sobe? Discuta por que um valor muito diferente da média afeta mais uma turma pequena.",
        "Médias de altura e de outras medidas são usadas em ergonomia para dimensionar carteiras, bancadas e equipamentos esportivos.",
        recp("media_arit")),
    "174": mc(
        "Uma pessoa quer montar um armário de **exatamente 150 cm** colocando peças lado a lado. As larguras disponíveis são **25, 35, 40, 60 e 75 cm**. Ela quer usar **pelo menos dois tipos diferentes** de peça e a **menor quantidade** possível de peças.\n\nA pergunta: quantas peças ela vai comprar?",
        "**Com 2 peças:** as somas que dão 150 seriam 75 + 75 (mesmo tipo, não pode) ou combinações como 60 + 90, 40 + 110, 35 + 115, 25 + 125, que não existem. Não dá.\n\n**Com 3 peças:** 75 + 40 + 35 = **150** ✔, com tipos diferentes.\n\nA menor quantidade é **3 peças**. Resposta **B**.",
        {"A": "Com 2 peças, só 75 + 75 dá 150, mas são do mesmo tipo, o que a regra proíbe.",
         "C": "4 peças são possíveis (por exemplo, 25 + 25 + 40 + 60), mas não é o mínimo.",
         "D": "5 peças também funcionam, mas não é o mínimo.",
         "E": "6 peças de 25 cm dariam 150, mas seriam de um só tipo; e não é o mínimo."},
        "Para achar o **mínimo**, teste da menor quantidade para a maior e pare na primeira que funciona, conferindo **todas** as condições.",
        [rec("mem174", "analise", "Memorize Vestibular")],
        [cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Decomposição de 150 em somas de larguras dadas"),
         cl(MAT, NUM, "princípios de contagem", "Busca sistemática de combinações com restrição")],
        "**Objetivo:** encontrar, por tentativa organizada, a menor combinação que satisfaz várias condições.\n\n**O que facilita:** poucos valores para testar.\n\n**O que dificulta:** a condição \"pelo menos dois tipos\" elimina 75 + 75, o que pega quem marca A sem reler o enunciado.\n\n**Dados do INEP:** habilidade H13; dificuldade mediana.",
        "Dê a mesma lista de larguras e peça outros comprimentos (100 cm, 200 cm). Discuta estratégias de busca: começar pela peça maior, listar somas de duas peças etc.",
        "Móveis modulares são vendidos em larguras padronizadas justamente para permitir combinações; planejar a montagem é um problema de soma com restrições.",
        recp("mem174")),
    "175": mc(
        "Uma piscina de **100 m³** começou a ser enchida às 0 h, com volume **V(t) = 20 + 5t** (m³, t em horas). Às **10 h**, abriu-se um **segundo registro**, que funcionou junto com o primeiro para que a piscina enchesse **4 horas antes** do previsto.\n\nA pergunta: qual é a vazão do novo registro?",
        "**1. Tempo previsto inicialmente:** 20 + 5t = 100 → 5t = 80 → **t = 16 h**.\n\n**2. Novo tempo:** 16 − 4 = **12 h**.\n\n**3. Volume às 10 h:** V(10) = 20 + 50 = **70 m³**. Faltam **30 m³** para encher em 12 − 10 = **2 h**.\n\n**4. Vazão total necessária:** 30 ÷ 2 = **15 m³/h**. O primeiro registro dá 5 m³/h, então o novo dá 15 − 5 = **10 m³/h**. Resposta **C**.",
        {"A": "5 m³/h seria igual ao primeiro: a vazão total seria 10 m³/h e os 30 m³ levariam 3 h, encerrando às 13 h.",
         "B": "9 m³/h não fecha a conta: a vazão total seria 14 m³/h.",
         "D": "15 m³/h é a vazão **total** necessária (dos dois registros juntos), não a do novo.",
         "E": "35 m³/h é muito maior que o necessário; a piscina encheria bem antes das 12 h."},
        "Na função V(t) = 20 + 5t, o **5** é a vazão (m³ por hora) e o **20** é o volume que já havia. Separe o que cada registro contribui.",
        [rec("funcao_afim", "correta"), rec("mem175", "analise", "Memorize Vestibular")],
        [cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função afim de enchimento: coeficiente angular como vazão"),
         cl(MAT, ALG, "equações e inequações", "Tempo de enchimento e vazão adicional")],
        "**Objetivo:** interpretar os coeficientes de uma função afim e calcular uma vazão adicional.\n\n**O que facilita:** a função é dada.\n\n**O que dificulta:** várias etapas (tempo inicial, novo tempo, volume já existente, vazão total, vazão do novo registro); a alternativa D (vazão total) é a armadilha principal.\n\n**Dados do INEP:** habilidade H23; difícil.",
        "Faça o gráfico de V(t) com o primeiro registro e depois com os dois a partir das 10 h: a reta muda de inclinação. Peça que os alunos leiam a vazão como inclinação em cada trecho.",
        "Problemas de vazão aparecem no abastecimento de caixas-d'água e reservatórios; em períodos de racionamento, saber quanto tempo leva para encher é essencial.",
        recp("funcao_afim")),
    "176": mc(
        "O gráfico mostra as vendas (em milhares) de janeiro a junho: 400, 550, **500 (março)**, **600 (abril)**, **700 (maio)** e 600 (junho, mês com falta de matéria-prima). A gerência estimou que, sem esse problema, as vendas continuariam crescendo **linearmente**, no mesmo ritmo de **março a maio**.\n\nA pergunta: qual era a estimativa para **julho**?",
        "**1. Ritmo de março a maio:** 500 → 600 → 700: aumento de **100 mil por mês**.\n\n**2. Mantendo o ritmo:** junho = 800; **julho = 900** mil unidades. Resposta **E**.",
        {"A": "500 é o valor de março.",
         "B": "600 é o valor real de junho, afetado pela falta de matéria-prima.",
         "C": "700 é o valor de maio.",
         "D": "800 é a estimativa para **junho**; julho é um mês depois."},
        "Crescimento linear = **mesmo aumento a cada período**. Conte quantos meses separam o último dado confiável do mês pedido.",
        [rec("funcao_afim", "correta"), rec("mem176", "analise", "Memorize Vestibular")],
        [cl(MAT, ALG, "gráficos e funções", "Extrapolação linear a partir de um gráfico"),
         cl(MAT, NUM, "sequências e progressões", "Progressão aritmética de razão 100")],
        "**Objetivo:** identificar um padrão linear num gráfico e extrapolá-lo.\n\n**O que facilita:** o trecho de março a maio está destacado em outra cor.\n\n**O que dificulta:** lembrar que a estimativa ignora a queda de junho e contar **dois** meses depois de maio (D é o valor de junho).\n\n**Dados do INEP:** habilidade H24; dificuldade mediana.",
        "Discuta os limites da extrapolação: é razoável supor que as vendas cresçam 100 mil por mês até dezembro? Peça que os alunos calculem e avaliem o resultado.",
        "Empresas fazem projeções de vendas e de estoque com base em tendências; problemas de abastecimento de matéria-prima, como os vistos na pandemia, mostram como essas projeções podem falhar.",
        recp("funcao_afim")),
    "177": mc(
        "O dono de um terreno em declive vai construir **dois muros iguais**, cada um com **40 m** de comprimento, **2,5 m** de altura numa ponta e **2 m** na outra (a figura mostra um trapézio retângulo). Os pedreiros orçaram as áreas: I = 160 m², II = 200 m², III = 180 m², IV = 90 m², V = 169 m².\n\nA pergunta: qual pedreiro apresentou a área que permite construir os muros com o menor custo?",
        "Cada muro é um **trapézio** com bases 2,5 m e 2 m e altura (comprimento) 40 m:\n\nÁrea de um muro = (2,5 + 2) ÷ 2 × 40 = 2,25 × 40 = **90 m²**.\n\nDois muros: 2 × 90 = **180 m²**.\n\nO pedreiro III orçou exatamente essa área. Os orçamentos menores não dão conta da obra; os maiores cobram por área a mais. Resposta **C**.",
        {"A": "160 m² = 2 × 2 × 40: usa a altura menor nos dois muros; falta área para construir.",
         "B": "200 m² = 2 × 2,5 × 40: usa a altura maior; cobra por área que não existe.",
         "D": "90 m² é a área de **um** muro só; o proprietário vai construir dois.",
         "E": "169 m² é menor que os 180 m² necessários; não seria possível fazer a obra com essa área."},
        "Muro com alturas diferentes nas pontas = **trapézio**: área = (base maior + base menor) ÷ 2 × altura. E confira quantas peças são.",
        [rec("trapezio", "correta"), rec("mem177", "analise", "Memorize Vestibular")],
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Área de trapézio retângulo (muro em terreno inclinado)"),
         cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Reconhecimento do trapézio na figura")],
        "**Objetivo:** calcular a área de um trapézio e avaliar orçamentos.\n\n**O que facilita:** a fórmula do trapézio é conhecida.\n\n**O que dificulta:** reconhecer o trapézio \"deitado\" (as bases são as alturas de 2 m e 2,5 m), lembrar que são **dois** muros e interpretar \"menor custo\" como a área **correta** mínima, e não o menor número da lista (IV, que é só um muro). O INEP classificou a questão como dificílima.\n\n**Dados do INEP:** habilidade H13; dificílima.",
        "Peça que os alunos recortem o trapézio em papel e o transformem num retângulo de mesma área (cortando o triângulo e girando), mostrando que a área é a média das alturas × comprimento.",
        "Orçamentos de obras são cobrados por metro quadrado; conferir a área ajuda a evitar cobranças a mais ou orçamentos que não cobrem o serviço.",
        recp("trapezio")),
    "178": mc(
        "Num concurso, a nota final é **NF = 0,4·F1 + 0,1·F2 + 0,5·F3**. É preciso nota mínima 6,0 em cada fase. Em caso de **empate**, ganha quem tem **maior F1**.\n- Candidato 1: F1 = 7, F2 = 7, F3 = 10.\n- Candidato 2: F1 = 8, F2 = 8, F3 = ?\n\nA pergunta: qual é a menor nota F3 para o candidato 2 ficar em primeiro?",
        "**1. Nota do candidato 1:** 0,4·7 + 0,1·7 + 0,5·10 = 2,8 + 0,7 + 5,0 = **8,5**.\n\n**2. Nota do candidato 2:** 0,4·8 + 0,1·8 + 0,5·F3 = 3,2 + 0,8 + 0,5·F3 = **4,0 + 0,5·F3**.\n\n**3. Empatar já basta**, porque no desempate o candidato 2 vence (F1 = 8 > 7):\n4,0 + 0,5·F3 ≥ 8,5 → 0,5·F3 ≥ 4,5 → **F3 ≥ 9,0**.\n\nResposta **D**.",
        {"A": "Com F3 = 2, a NF seria 5,0; além disso, ele seria desclassificado por ter nota abaixo de 6.",
         "B": "Com F3 = 4, a NF seria 6,0 e ele seria desclassificado.",
         "C": "6,0 é só o mínimo para **não ser desclassificado**; daria NF = 7,0, abaixo de 8,5.",
         "E": "9,5 faria o candidato 2 passar à frente, mas não é o **mínimo**: com 9,0 ele empata e vence pelo critério de desempate."},
        "Leia o **critério de desempate**: às vezes empatar já basta para ficar em primeiro.",
        [rec("media_pond", "correta"), rec("mem178", "analise", "Memorize Vestibular")],
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Média ponderada com critério de desempate"),
         cl(MAT, ALG, "equações e inequações", "Inequação para a nota mínima")],
        "**Objetivo:** usar média ponderada e uma inequação, considerando regras de desempate.\n\n**O que facilita:** a fórmula é dada.\n\n**O que dificulta:** perceber que o empate é suficiente por causa do desempate (quem ignora marca E, 9,5).\n\n**Dados do INEP:** habilidade H23; dificuldade mediana.",
        "Use os critérios reais de um processo seletivo (vestibular da região, concurso) e peça que os alunos simulem situações de empate e de nota mínima.",
        "Concursos públicos e o próprio Sisu usam médias ponderadas e critérios de desempate; entender a fórmula ajuda o candidato a decidir onde concentrar o estudo.",
        recp("media_pond")),
    "179": mc(
        "O gráfico mostra as vendas diárias, em 7 dias, de duas equipes:\n- **Profissional:** 20, 15, 25, 30, 50, 35, 60;\n- **Iniciante:** 10, 20, 15, 20, 15, 25, 40.\n\nO gerente pesquisou os dias em que a Profissional vendeu **pelo menos o dobro** da Iniciante.\n\nA pergunta: nesses dias, quantas unidades a Profissional vendeu **a mais** que a Iniciante, no total?",
        "Compare cada dia com o dobro da Iniciante:\n- Dia 1: 20 ≥ 2·10 = 20 ✔ (igual ao dobro vale) → diferença **10**;\n- Dia 2: 15 < 40 ✘;\n- Dia 3: 25 < 30 ✘;\n- Dia 4: 30 < 40 ✘;\n- Dia 5: 50 ≥ 30 ✔ → diferença **35**;\n- Dia 6: 35 < 50 ✘;\n- Dia 7: 60 < 80 ✘.\n\nTotal: 10 + 35 = **45**. Resposta **D**.",
        {"A": "10 é só a diferença do dia 1; faltou o dia 5.",
         "B": "20 não corresponde aos dias pesquisados.",
         "C": "35 é só a diferença do dia 5; quem esquece que \"pelo menos o dobro\" inclui o **igual** deixa o dia 1 de fora.",
         "E": "90 é o dobro da resposta correta; a pergunta é a **diferença** entre as equipes nos dias pesquisados."},
        "\"Pelo menos o dobro\" = **maior ou igual** ao dobro. Depois de achar os dias, responda exatamente o que se pede (a diferença).",
        [rec("mem179", "analise", "Memorize Vestibular")],
        [cl(MAT, EST, "representação e análise de dados", "Leitura de gráfico de linhas e comparação dia a dia"),
         cl(MAT, NUM, "razões e proporções", "Condição \"pelo menos o dobro\"")],
        "**Objetivo:** ler valores num gráfico de duas séries e aplicar uma condição de comparação.\n\n**O que facilita:** os pontos estão sobre a grade.\n\n**O que dificulta:** incluir o caso de igualdade (dia 1) e responder a diferença, e não a quantidade vendida.\n\n**Dados do INEP:** habilidade H25; dificuldade mediana.",
        "Peça que os alunos montem uma tabela a partir do gráfico com as colunas \"Profissional\", \"Iniciante\", \"dobro da Iniciante\" e \"atende?\". Transformar gráfico em tabela reduz erros de leitura.",
        "Painéis de desempenho de vendas comparam equipes e metas diariamente; ler bem esses gráficos é uma habilidade pedida em muitas profissões.",
        recp("mem179")),
    "180": mc(
        "Um robô anda sempre em frente, no sentido da seta, numa sala com obstáculos coloridos nas paredes. Ao tocar um obstáculo:\n- **cinza** → gira 90° no sentido **horário**;\n- **alaranjado** → gira 90° no sentido **anti-horário**;\n- **azul** → gira **180°**.\n\nA pergunta: em quantos obstáculos ele toca até sair pela saída da direita?",
        "Simulando o caminho a partir da seta (que aponta para cima):\n1. sobe e toca o **alaranjado** do teto → vira para a esquerda;\n2. toca o **alaranjado** da parede esquerda → vira para baixo;\n3. toca o **alaranjado** de baixo → vira para a direita;\n4. toca o **alaranjado** da parede da direita → vira para cima;\n5. toca o **azul** do teto → volta para baixo;\n6. desce e toca o **cinza** do chão → vira para a esquerda;\n7. toca o **azul** da parede da esquerda → volta para a direita;\n8. toca o **alaranjado** da parede da direita, embaixo → vira para cima;\n9. sobe e toca o **alaranjado** de cima → vira para a esquerda;\n10. toca o **alaranjado** da parede → vira para baixo;\n11. toca o **alaranjado** horizontal → vira para a direita e sai pela **saída**.\n\nTotal: **11** obstáculos. Resposta **A**.",
        {"B": "8 aparece quando se interrompe a contagem antes do fim ou quando alguma rotação é feita para o lado errado, o que leva a outro caminho.",
         "C": "7 conta só parte do caminho.",
         "D": "6 também para no meio do percurso.",
         "E": "1 supõe que o robô sai logo após o primeiro toque; ele precisa dar várias voltas pela sala."},
        "Em problemas de algoritmo, **simule passo a passo** e anote cada toque. Cuidado com horário × anti-horário: imagine-se no lugar do robô, olhando para onde ele anda.",
        [rec("rotacao", "dica"), rec("mem180", "analise", "Memorize Vestibular")],
        [cl(MAT, GEO, "ângulos", "Rotações de 90° e 180° nos sentidos horário e anti-horário"),
         cl(MAT, "Conhecimentos algébricos/geométricos", "plano cartesiano", "Trajetória numa malha quadriculada")],
        "**Objetivo:** seguir um algoritmo com regras de rotação numa malha.\n\n**O que facilita:** as regras são simples.\n\n**O que dificulta:** o caminho é longo e um único erro de sentido (horário × anti-horário) muda todo o resto. É preciso paciência e organização.\n\n**Dados do INEP:** habilidade H6; difícil.\n\n**Observação:** a contagem foi feita simulando o percurso na figura, e o resultado coincide com o gabarito oficial.",
        "Desenhe a sala no chão da quadra com fita e cartões coloridos e peça que um aluno faça o papel do robô, enquanto os outros dão os comandos. Depois proponham mudanças nas cores e vejam se o robô ainda sai.",
        "Robôs aspiradores e robôs de armazéns seguem regras parecidas ao encontrar obstáculos; a lógica de programação começa com problemas como este.",
        recp("rotacao")),
}

salvar(PROVA, F)
