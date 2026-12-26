#!/usr/bin/env python3
"""ENEM 2012, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 151 a 160 (Matemática)."""
from base import cl, mc, salvar
from r2012reg_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 26/12/2026 (endereços da lista docs/status/listas/descomplica_2012_D2.txt).
# Em todas as 10, a frase "A resposta correta da questão N do segundo dia do Enem 2012 ... é a alternativa X"
# traz o número certo da questão e a letra do gabarito oficial.
# Q158: o texto do banco perdeu o começo da pergunta; a frase completa ("O que aconteceria com o nível da água se
# colocássemos no tanque um objeto cujo volume fosse de 2 400 cm³?") foi lida na página do Descomplica.
registrar("151", "o-grafico-mostra-variacao-da-extensao-media-de-gelo-maritimo-em-milhoes-de-quilometros-quadrados/")
registrar("152", "em-exposicoes-de-artes-plasticas-e-usual-que-estatuas-sejam-expostas-sobre-plataformas-giratorias/")
registrar("153", "o-globo-da-morte-e-uma-atracao-muito-usada-em-circos-ele-consiste-em-uma-especie-de-jaula-em-forma/")
registrar("154", "num-projeto-da-parte-eletrica-de-um-edificio-residencial-ser-construido-consta-que-tomadas/")
registrar("155", "uma-pesquisa-realizada-por-estudantes-da-faculdade-de-estatistica-mostra-em-horas-por-dia/")
registrar("156", "certo-vendedor-tem-seu-salario-mensal-calculado-da-seguinte-maneira-ele-ganha-um-valor-fixo/")
registrar("157", "um-maquinista-de-trem-ganha-r-10000-por-viagem-e-pode-viajar-cada-4-dias-ele-ganha-somente/")
registrar("158", "alguns-objetos-durante-sua-fabricacao-necessitam-passar-por-um-processo-de-resfriamento/")
registrar("159", "jorge-quer-instalar-aquecedores-no-seu-salao-de-beleza-para-melhorar-o-conforto-dos-seus-clientes/")
registrar("160", "para-decorar-fachada-de-um-edificio-um-arquiteto-projetou-colocacao-de-vitrais-compostos/")

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
ESC = "grandezas, unidades de medida e escalas"
VOL = "comprimentos, áreas e volumes"
FIG = "características das figuras geométricas planas e espaciais"
RAZ = "razões e proporções"
DEP = "relações de dependência entre grandezas"
DADOS = "representação e análise de dados"
OPER = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
FUNC = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"

F = {
    "151": mc(
        "O texto explica que o gelo do mar funciona como o sistema de resfriamento da Terra: reflete quase toda a luz do Sol. Já o oceano escuro absorve a luz e aquece o Ártico, derretendo mais gelo. O gráfico mostra a extensão média do gelo marítimo do Ártico (em milhões de km²), de junho a setembro, em cinco anos. Todas as curvas descem ao longo do verão; de cima para baixo, estão **1995**, **1998**, **2000**, **2005** e **2007**. A curva de 2007 é a mais baixa: termina perto de 4 milhões de km², enquanto a de 1995 termina perto de 9.\n\nA pergunta: em que ano houve maior aquecimento global?\n\nA) 1995\nB) 1998\nC) 2000\nD) 2005\nE) 2007",
        "Menos gelo significa mais oceano escuro absorvendo calor, ou seja, **mais aquecimento**. No gráfico, a curva com **menor extensão de gelo** em todo o período é a de **2007**. Resposta **E**.",
        {"A": "Em 1995 a extensão de gelo foi a maior: é o ano de menor aquecimento entre os cinco.",
         "B": "A curva de 1998 está acima das de 2000, 2005 e 2007: houve mais gelo.",
         "C": "A curva de 2000 está acima das de 2005 e 2007.",
         "D": "A curva de 2005 é baixa, mas fica acima da de 2007."},
        "Pelo texto, menos gelo indica mais ou menos aquecimento? Qual curva do gráfico fica mais embaixo?",
        recs("151"),
        [cl(MAT, EST, DADOS, "Leitura de gráfico com várias curvas"),
         cl(MAT, ALG, "gráficos e funções", "Comparação de curvas")],
        prof("151",
             "relacionar a menor extensão de gelo ao maior aquecimento e localizá-la no gráfico.",
             "a curva de 2007 está claramente abaixo das outras.",
             "o aluno precisa entender pelo texto que menos gelo significa mais aquecimento; sem isso, pode escolher o ano com mais gelo (A).",
             "A H26 pede analisar informações expressas em gráficos ou tabelas como recurso para a construção de argumentos; aqui o passo decisivo é usar o texto para interpretar o que a altura da curva significa."),
        "Peça que os alunos pesquisem a extensão do gelo do Ártico em anos recentes e acrescentem uma curva ao gráfico.",
        "Em 2012, ano desta prova, o gelo do Ártico atingiu a menor extensão registrada até então por satélite.",
        recsp("151"),
        fontes("151")),
    "152": mc(
        "Estátuas são expostas sobre plataformas giratórias. Por segurança, a base da estátua precisa ficar **inteiramente apoiada** sobre a plataforma. A base é um **quadrado de lado L** e a plataforma é um **círculo de raio R**.\n\nA pergunta: que relação entre R e L garante a segurança?\n\nA) R ≥ L/√2\nB) R ≥ 2L/π\nC) R ≥ L/√π\nD) R ≥ L/2\nE) R ≥ L/(2√2)",
        "O quadrado cabe inteiro no círculo se os seus **quatro cantos** estiverem dentro dele. O caso-limite é o quadrado **inscrito**: a diagonal do quadrado é o diâmetro do círculo.\n\nA diagonal do quadrado mede L√2. Então é preciso 2R ≥ L√2, ou seja, R ≥ L√2/2 = **L/√2**. Resposta **A**.",
        {"B": "Sai de igualar o perímetro do círculo ao do quadrado (2πR = 4L); perímetros iguais não garantem que um caiba no outro.",
         "C": "Sai de igualar as áreas (πR² = L²); áreas iguais não garantem que o quadrado caiba no círculo.",
         "D": "Com R = L/2, o círculo cabe dentro do quadrado, e os cantos do quadrado ficam para fora.",
         "E": "É metade do raio necessário; o quadrado ficaria muito para fora."},
        "Desenhe um quadrado dentro de um círculo, com os cantos tocando a borda. Que segmento do quadrado coincide com o diâmetro?",
        recs("152"),
        [cl(MAT, GEO, "circunferências", "Quadrado inscrito na circunferência"),
         cl(MAT, GEO, "relações métricas nos triângulos", "Diagonal do quadrado")],
        prof("152",
             "relacionar o raio do círculo à diagonal do quadrado inscrito.",
             "um desenho simples resolve a questão.",
             "C e B atraem quem compara áreas ou perímetros; o aluno precisa perceber que o que importa são os cantos do quadrado.",
             "A H9 pede utilizar conhecimentos geométricos de espaço e forma na seleção de argumentos propostos como solução de problemas do cotidiano; aqui o passo decisivo é ver que a diagonal do quadrado limita o raio."),
        "Dê aos alunos um quadrado de papel e compasso, e peça que desenhem o menor círculo em que o quadrado cabe inteiro.",
        "A diagonal de um quadrado mede o lado vezes √2, cerca de 1,41 vez o lado.",
        recsp("152"),
        fontes("152")),
    "153": mc(
        "O globo da morte é uma esfera de aço onde motoqueiros andam por dentro. Na Figura 2, o ponto **A** está no chão e o segmento **AB** passa pelo centro da esfera e é **perpendicular ao chão** (B está no alto). Um foco de luz em **B** aponta para o chão. Um motoqueiro percorre uma circunferência que passa por A e B (uma circunferência \"vertical\").\n\nA pergunta: que figura representa a imagem do trajeto projetada no chão?\n\nA) uma circunferência\nB) um arco de circunferência (metade dela)\nC) uma figura em forma de lente, limitada por dois arcos\nD) uma mancha escura quase circular\nE) um segmento de reta",
        "A circunferência do trajeto está num **plano vertical** que contém o segmento AB. A luz sai de B, que está **nesse mesmo plano**. Todos os raios que passam pelos pontos do trajeto ficam, então, dentro desse plano vertical, e o plano corta o chão numa **reta**. A imagem do trajeto no chão é um **segmento de reta**. Resposta **E**.",
        {"A": "A projeção seria uma circunferência se o trajeto fosse horizontal, paralelo ao chão.",
         "B": "Um arco aparece quando se vê a circunferência de lado, mas a projeção de uma figura plana vertical, a partir de um ponto do seu próprio plano, é uma linha reta.",
         "C": "A forma de lente não é a projeção de uma única circunferência plana.",
         "D": "Uma mancha seria a sombra de um objeto sólido, e não a de um trajeto (uma linha)."},
        "O trajeto e o ponto B estão no mesmo plano vertical? Onde esse plano encontra o chão?",
        recs("153"),
        [cl(MAT, GEO, FIG, "Projeção de figura espacial no plano"),
         cl(MAT, GEO, "posições de retas", "Plano perpendicular ao chão")],
        prof("153",
             "perceber que a projeção do trajeto, feita de um ponto do mesmo plano, é um segmento de reta.",
             "a figura da esfera ajuda a ver o plano vertical do trajeto.",
             "o aluno tende a imaginar uma figura curva (A, B, C); é preciso visualizar o plano que contém o trajeto e a luz.",
             "A H6 pede interpretar a localização e a movimentação de pessoas ou objetos no espaço tridimensional e sua representação no espaço bidimensional; aqui o passo decisivo é ligar a projeção ao plano que contém a fonte de luz."),
        "Use uma lanterna e um aro (como uma argola) em pé sobre a mesa. Ponha a lanterna no alto do aro e mostre a sombra que ele faz na mesa.",
        "A geometria das sombras e projeções é a base da perspectiva no desenho e na pintura.",
        recsp("153"),
        fontes("153")),
    "154": mc(
        "Num projeto de edifício, as tomadas ficariam a **0,20 m** do piso e os interruptores a **1,47 m**. Um cadeirante diz que essas alturas não servem para ele. A figura mostra as alturas de alcance de uma pessoa em cadeira de rodas, para atividades sem esforço: **mínimo 0,40 m**, **confortável entre 0,80 m e 1,00 m**, **1,20 m** e **máximo 1,35 m**.\n\nA pergunta: que proposta de alturas para tomadas e interruptores atende ao cadeirante?\n\nA) 0,20 m e 1,45 m\nB) 0,20 m e 1,40 m\nC) 0,25 m e 1,35 m\nD) 0,25 m e 1,30 m\nE) 0,45 m e 1,20 m",
        "As duas alturas precisam estar **entre o mínimo (0,40 m) e o máximo (1,35 m)** de alcance.\n\n- Tomadas: só a opção E tem altura de pelo menos 0,40 m (**0,45 m**).\n- Interruptores: **1,20 m** está abaixo do máximo.\n\nResposta **E**.",
        {"A": "As tomadas continuam abaixo do mínimo (0,40 m) e os interruptores ficam acima do máximo (1,35 m).",
         "B": "As tomadas ficam abaixo do mínimo e os interruptores acima do máximo.",
         "C": "Os interruptores estão no limite, mas as tomadas (0,25 m) ficam abaixo do mínimo.",
         "D": "Os interruptores servem, mas as tomadas (0,25 m) ficam abaixo do mínimo."},
        "Quais são o menor e o maior alcance na figura? As duas alturas da proposta precisam ficar entre eles.",
        recs("154"),
        [cl(MAT, GEO, ESC, "Comparação de medidas com limites"),
         cl(MAT, NUM, OPER, "Comparação de números decimais")],
        prof("154",
             "verificar quais alturas ficam dentro dos limites de alcance da figura.",
             "basta comparar números decimais com 0,40 e 1,35.",
             "o aluno pode olhar só para os interruptores e esquecer que as tomadas também precisam respeitar o mínimo (C, D).",
             "A H13 pede avaliar o resultado de uma medição na construção de um argumento consistente; aqui o passo decisivo é checar as duas medidas contra os limites."),
        "Peça que os alunos meçam a altura das tomadas e interruptores da escola e avaliem se atendem a um cadeirante.",
        "No Brasil, a norma técnica ABNT NBR 9050 trata da acessibilidade em edificações.",
        recsp("154"),
        fontes("154")),
    "155": mc(
        "Uma pesquisa mostra quantas **horas por dia** jovens de 12 a 18 anos gastam em cada atividade, durante a semana (segunda a sexta) e no fim de semana (sábado e domingo):\n\n| Rotina | Durante a semana | No fim de semana |\n|---|---|---|\n| Assistir à televisão | 3 | 3 |\n| Atividades domésticas | 1 | 1 |\n| Atividades escolares | 5 | 1 |\n| Atividades de lazer | 2 | 4 |\n| Descanso, higiene e alimentação | 10 | 12 |\n| Outras atividades | 3 | 3 |\n\nA pergunta: quantas horas um jovem gasta com atividades escolares na semana inteira (segunda a domingo)?\n\nA) 20\nB) 21\nC) 24\nD) 25\nE) 27",
        "Os valores são **por dia**:\n\n- Segunda a sexta: 5 dias × 5 h = **25 h**.\n- Sábado e domingo: 2 dias × 1 h = **2 h**.\n\nTotal: 25 + 2 = **27 horas**. Resposta **E**.",
        {"A": "Não corresponde à conta 5 × 5 + 2 × 1.",
         "B": "Não corresponde à conta 5 × 5 + 2 × 1.",
         "C": "Não corresponde à conta 5 × 5 + 2 × 1.",
         "D": "Conta só os dias de semana (5 × 5) e esquece o fim de semana."},
        "Os números da tabela são horas por dia ou pela semana toda? Quantos dias tem cada coluna?",
        recs("155"),
        [cl(MAT, EST, DADOS, "Leitura de tabela de dupla entrada"),
         cl(MAT, NUM, OPER, "Multiplicação e soma")],
        prof("155",
             "calcular o total semanal multiplicando as horas diárias pelo número de dias.",
             "a conta é curta e a tabela é clara.",
             "o aluno pode somar só 5 + 1 = 6 ou esquecer o fim de semana (D).",
             "A H25 pede resolver problema com dados apresentados em tabelas ou gráficos; aqui o passo decisivo é notar que os valores são diários."),
        "Peça que cada aluno monte a própria tabela de rotina e calcule quantas horas por semana passa estudando fora da escola.",
        "A Organização Mundial da Saúde recomenda que adolescentes façam em média 60 minutos de atividade física por dia.",
        recsp("155"),
        fontes("155")),
    "156": mc(
        "O salário de um vendedor é um valor fixo de **R$ 750,00** mais uma comissão de **R$ 3,00 por produto**. Se vender mais de 100 produtos, a comissão passa a **R$ 9,00 por produto a partir do 101º**.\n\nA pergunta: que gráfico representa o salário em função do número de produtos vendidos? As alternativas mostram gráficos de 0 a 200 produtos:\n\nA) uma só reta, de 750 até cerca de 1 450;\nB) uma reta que sobe mais rápido até 100 produtos e depois mais devagar;\nC) uma reta horizontal em 750 até 100 produtos, que depois sobe;\nD) uma reta horizontal em 750;\nE) uma reta de 750 até 1 050 (em 100 produtos) que, a partir daí, sobe mais rápido, até 1 950 (em 200 produtos).",
        "- Com 0 produtos: salário = **750**.\n- Até 100 produtos, sobe R$ 3 por produto: em 100, 750 + 300 = **1 050**.\n- Depois, sobe R$ 9 por produto (três vezes mais rápido): em 200, 1 050 + 900 = **1 950**.\n\nO gráfico tem duas partes retas, e a segunda é **mais inclinada**. Resposta **E**.",
        {"A": "Uma reta só ignora a mudança de comissão depois do 100º produto.",
         "B": "Inverte as inclinações: a comissão aumenta depois de 100, então a segunda parte deve ser mais inclinada.",
         "C": "Ignora a comissão de R$ 3,00 nos primeiros 100 produtos.",
         "D": "Mostra só o salário fixo, sem nenhuma comissão."},
        "Calcule o salário para 0, 100 e 200 produtos. Em que trecho o salário cresce mais rápido?",
        recs("156"),
        [cl(MAT, ALG, FUNC, "Função do 1º grau definida por partes"),
         cl(MAT, NUM, DEP, "Salário em função das vendas")],
        prof("156",
             "reconhecer o gráfico de uma função definida em duas partes, com inclinações diferentes.",
             "três valores (0, 100 e 200 produtos) bastam para identificar o gráfico.",
             "B atrai quem só percebe que há mudança; o aluno precisa ver que a segunda parte é mais inclinada.",
             "A H15 pede identificar a relação de dependência entre grandezas; aqui o passo decisivo é traduzir a taxa de cada trecho em inclinação do gráfico."),
        "Peça que os alunos montem uma tabela de salário para 0, 50, 100, 150 e 200 produtos e marquem os pontos no papel quadriculado.",
        "Muitos vendedores no comércio recebem salário com uma parte fixa e uma comissão sobre as vendas.",
        recsp("156"),
        fontes("156")),
    "157": mc(
        "Um maquinista ganha **R$ 100,00 por viagem** e só pode viajar **a cada 4 dias**. Ele estará de **férias de 1º a 10 de junho**, quando não poderá viajar. Sua primeira viagem foi em **1º de janeiro**. O ano tem 365 dias.\n\nA pergunta: para ganhar o máximo, quantas viagens ele precisa fazer?\n\nA) 37\nB) 51\nC) 88\nD) 89\nE) 91",
        "Cada viagem ocupa 4 dias, e nenhuma pode invadir as férias.\n\n- **De 1º de janeiro a 31 de maio**: 31 + 28 + 31 + 30 + 31 = 151 dias. As viagens começam nos dias 1, 5, 9, ... A última que termina antes de 1º de junho começa no dia 145 (dias 145 a 148); a seguinte (dias 149 a 152) entraria nas férias. São 1 + 144 ÷ 4 = **37 viagens**.\n- **De 11 de junho a 31 de dezembro**: 365 − 161 = 204 dias → 204 ÷ 4 = **51 viagens**.\n\nTotal: 37 + 51 = **88 viagens**. Resposta **C**.",
        {"A": "São só as viagens até o fim de maio.",
         "B": "São só as viagens depois das férias.",
         "D": "Conta uma viagem que começaria no fim de maio e entraria nas férias.",
         "E": "Divide o ano inteiro por 4, como se não houvesse férias."},
        "Divida o ano em duas partes: antes e depois das férias. Quantas viagens de 4 dias cabem em cada uma?",
        recs("157"),
        [cl(MAT, NUM, OPER, "Divisão e contagem de períodos"),
         cl(MAT, NUM, "sequências e progressões", "Progressão aritmética de razão 4")],
        prof("157",
             "contar as viagens possíveis antes e depois das férias.",
             "a ideia de separar o ano em dois períodos simplifica a conta.",
             "o aluno precisa contar os dias de cada mês e decidir o que acontece com uma viagem que encostaria nas férias (D).",
             "A H5 pede avaliar propostas de intervenção na realidade utilizando conhecimentos numéricos; aqui o passo decisivo é organizar a contagem respeitando a restrição das férias."),
        "Use um calendário do ano e peça que os alunos marquem as viagens de 4 em 4 dias, conferindo a resposta.",
        "Escalas de trabalho em regime de revezamento são comuns em ferrovias, hospitais e plataformas de petróleo.",
        recsp("157"),
        fontes("157")),
    "158": mc(
        "Uma fábrica usa um tanque para resfriar objetos. A figura mostra um tanque em forma de paralelepípedo de **40 cm** de comprimento, **30 cm** de largura e **25 cm** de altura. A água não chega ao topo: faltam **5 cm**, ou seja, ela está com **20 cm** de altura.\n\nA pergunta: o que aconteceria com o nível da água se fosse colocado no tanque um objeto de volume **2 400 cm³**?\n\nA) O nível subiria 0,2 cm, ficando com 20,2 cm.\nB) O nível subiria 1 cm, ficando com 21 cm.\nC) O nível subiria 2 cm, ficando com 22 cm.\nD) O nível subiria 8 cm, e a água transbordaria.\nE) O nível subiria 20 cm, e a água transbordaria.",
        "O objeto empurra para cima um volume de água igual ao seu. Esse volume ocupa a área da base do tanque:\n\n- Área da base: 40 × 30 = **1 200 cm²**.\n- Subida do nível: 2 400 ÷ 1 200 = **2 cm**.\n\nA água vai de 20 cm para **22 cm**. Como o tanque tem 25 cm, não transborda. Resposta **C**.",
        {"A": "Não corresponde a 2 400 ÷ 1 200; a subida seria 10 vezes maior.",
         "B": "Não corresponde a 2 400 ÷ 1 200; a subida é o dobro.",
         "D": "A subida é de 2 cm; o tanque ainda tem 3 cm livres, então não transborda.",
         "E": "Confunde a altura da água (20 cm) com a subida do nível."},
        "O volume do objeto vira uma \"camada\" de água com a mesma área da base do tanque. Qual é a altura dessa camada?",
        recs("158"),
        [cl(MAT, GEO, VOL, "Volume do paralelepípedo e deslocamento de água"),
         cl(MAT, NUM, OPER, "Divisão de volume pela área")],
        prof("158",
             "calcular a subida do nível dividindo o volume do objeto pela área da base.",
             "as medidas estão todas em centímetros.",
             "o aluno precisa entender que o volume deslocado se espalha pela base do tanque; D e E atraem quem não faz essa divisão.",
             "A H13 pede avaliar o resultado de uma medição na construção de um argumento consistente; aqui o passo decisivo é comparar a nova altura da água com a altura do tanque."),
        "Faça o experimento com um pote retangular, água e uma pedra: meça o nível antes e depois e calcule o volume da pedra.",
        "Esse é o princípio usado por Arquimedes, segundo a tradição, para medir o volume da coroa do rei.",
        recsp("158"),
        fontes("158")),
    "159": mc(
        "Jorge quer instalar aquecedores em seu salão, **uma unidade por ambiente**, gastando o mínimo de gás. **Modelo A**: consome 600 g/h e cobre **35 m²**. **Modelo B**: consome 750 g/h e cobre **45 m²**. O aquecedor deve ficar num ambiente com área **menor** do que sua cobertura.\n\nA planta mostra quatro ambientes. O salão tem **14 m** de altura à esquerda e **9 m** de largura no alto. Ambiente **I**: retângulo de 5 m × 8 m, embaixo à esquerda. Ambiente **II**: retângulo acima do I, com 5 m de largura e altura de 14 − 8 = 6 m. Ambiente **III**: retângulo ao lado do II, com largura 9 − 5 = 4 m e 6 m de altura. Ambiente **IV**: trapézio à direita, com 7 m de largura, lado esquerdo de 6 m e lado direito de 4 m.\n\nA pergunta: quantas unidades de cada tipo serão necessárias?\n\nA) quatro A e nenhuma B\nB) três A e uma B\nC) duas A e duas B\nD) uma A e três B\nE) nenhuma A e quatro B",
        "Calcule a área de cada ambiente:\n\n- I: 5 × 8 = **40 m²**\n- II: 5 × 6 = **30 m²**\n- III: 4 × 6 = **24 m²**\n- IV (trapézio): (6 + 4) ÷ 2 × 7 = **35 m²**\n\nO modelo A gasta menos gás, mas só serve se a área for **menor que 35 m²**: II e III. O ambiente I (40 m²) e o IV (exatamente 35 m², que não é menor que 35) precisam do modelo B. Resultado: **duas A e duas B**. Resposta **C**.",
        {"A": "O ambiente I (40 m²) é maior do que a cobertura do modelo A.",
         "B": "Coloca o modelo A no ambiente IV, mas 35 m² não é menor que 35 m².",
         "D": "Usa o modelo B num ambiente em que o A, mais econômico, serviria.",
         "E": "Gasta mais gás do que o necessário nos ambientes II e III."},
        "Calcule a área de cada ambiente. O modelo A serve para área \"menor que 35\": um ambiente de 35 m² pode usá-lo?",
        recs("159"),
        [cl(MAT, GEO, VOL, "Área de retângulos e trapézio"),
         cl(MAT, ALG, "equações e inequações", "Desigualdade estrita (menor que)")],
        prof("159",
             "calcular as áreas e escolher o aquecedor adequado a cada ambiente.",
             "as áreas são contas simples de retângulo e trapézio.",
             "o aluno precisa encontrar as medidas que faltam (6 m e 4 m) e perceber que 35 m² não é \"menor que 35\" (B).",
             "A H14 pede avaliar proposta de intervenção na realidade utilizando conhecimentos geométricos relacionados a grandezas e medidas; aqui o passo decisivo é combinar o cálculo das áreas com a regra da cobertura."),
        "Peça que os alunos desenhem a planta de casa em papel quadriculado e calculem a área de cada cômodo.",
        "O gás propano é um dos componentes do GLP, o gás de cozinha vendido em botijões.",
        recsp("159"),
        fontes("159")),
    "160": mc(
        "Um vitral é um quadrado de **1 m** de lado. **A, B, C e D** são os pontos médios dos lados (A à esquerda, B no alto, C à direita, D embaixo). Os pontos **P** e **Q** estão no segmento AC, com **AP = QC = 1/4 m**. As regiões claras são ABPD (à esquerda) e BCDQ (à direita), cada uma em forma de seta formada por dois triângulos. O resto é sombreado. O material da parte sombreada custa **R$ 30,00 o m²** e o da parte clara, **R$ 50,00 o m²**.\n\nA pergunta: qual é o custo dos materiais de um vitral?\n\nA) R$ 22,50\nB) R$ 35,00\nC) R$ 40,00\nD) R$ 42,50\nE) R$ 45,00",
        "A parte clara é formada por **quatro triângulos iguais**: APB, APD, CQB e CQD.\n\n- Triângulo APB: base AP = 1/4 m; altura = distância de B até AC = 1/2 m. Área = (1/4 × 1/2) ÷ 2 = **1/16 m²**.\n- Parte clara: 4 × 1/16 = **1/4 m²**.\n- Parte sombreada: 1 − 1/4 = **3/4 m²**.\n\nCusto: 1/4 × 50 + 3/4 × 30 = 12,50 + 22,50 = **R$ 35,00**. Resposta **B**.",
        {"A": "É só o custo da parte sombreada (R$ 22,50); falta somar a parte clara.",
         "C": "Resulta de calcular errado a área clara, por exemplo como metade do quadrado (0,5 × 50 + 0,5 × 30 = 40).",
         "D": "Não corresponde à conta certa (1/4 × 50 + 3/4 × 30 = 35); sai de áreas calculadas de forma errada.",
         "E": "Resulta de trocar os preços das partes: 1/4 × 30 + 3/4 × 50 = 45,00."},
        "Divida a parte clara em triângulos. Qual é a base e a altura do triângulo APB?",
        recs("160"),
        [cl(MAT, GEO, VOL, "Área de triângulos e do quadrado"),
         cl(MAT, NUM, OPER, "Custo por área")],
        prof("160",
             "calcular a área clara por meio de triângulos e o custo total dos materiais.",
             "a figura é simétrica e os quatro triângulos são iguais.",
             "o aluno precisa enxergar os triângulos dentro das regiões claras e não trocar os preços (E).",
             "A H8 pede resolver situação-problema que envolva conhecimentos geométricos de espaço e forma; aqui o passo decisivo é decompor a figura em triângulos de área conhecida."),
        "Desenhe o vitral em papel quadriculado (16 × 16 quadradinhos) e peça que os alunos contem a área clara para conferir o 1/4.",
        "Vitrais coloridos são marca das catedrais góticas europeias, como a de Chartres, na França.",
        recsp("160"),
        fontes("160")),
}

salvar(PROVA, F)
