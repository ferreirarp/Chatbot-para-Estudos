#!/usr/bin/env python3
"""ENEM 2014, 2ª aplicação, 2º dia (caderno 6): fichas das questões 136 a 145 (Matemática).

Todas as contas (resposta e valores dos distratores) foram conferidas em Python antes de gravar.
"""
from base import cl, mc, salvar
from r2014rea_D2_comum import PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026). Chaves em texto.
registrar("136", "em-uma-escola-cinco-atletas-disputam-medalha-de-ouro-em-uma-competicao-de-salto-em-distancia/", AS + "27804")
registrar("137", "figura-e-uma-representacao-tridimensional-da-molecula-hexafluoreto-de-enxofre/", AS + "27807")
registrar("138", "corta-se-um-cubo-abcdefgh-por-um-plano-ortogonal-faces-abcd-e-efgh-que-contem-os-pontos-medios/", AS + "27809")
registrar("139", "apos-encerrar-o-periodo-de-vendas-de-2012-uma-concessionaria-fez-um-levantamento-das-vendas/", AS + "27811")
registrar("140", "uma-loja-decide-premiar-seus-clientes-cada-cliente-recebera-um-dos-seis-possiveis-brindes/", AS + "27813")
registrar("141", "o-ferro-e-um-mineral-fundamental-para-que-celulas-mantenham-seu-bom-funcionamento/", AS + "27833")
registrar("142", "um-estudante-se-cadastrou-numa-rede-social-na-internet-que-exibe-o-indice-de-popularidade-usuario/", AS + "27835")
registrar("143", "uma-fabrica-de-rapadura-vende-seus-produtos-empacotados-em-uma-caixa-com-seguintes-dimensoes/", AS + "27837")
registrar("144", "uma-concessionaria-de-automoveis-revende-atualmente-tres-marcas-de-veiculos-b-e-c/", AS + "27855")
registrar("145", "um-lojista-adquiriu-novas-embalagens-para-presentes-que-serao-distribuidas-aos-seus-clientes/", AS + "27840")

SEMORIGEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."
MAT = "Matemática"
NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
VOL = "comprimentos, áreas e volumes"
FIG = "características das figuras geométricas planas e espaciais"

F = {
    "136": mc(
        "Cinco atletas disputam a medalha de ouro no salto em distância; ela vai para o atleta **mais regular** numa série de três saltos. Quadro (saltos em metros; média; mediana; desvio padrão):\n\n- I: 2,9; 3,4; 3,1 — média 3,1; mediana 3,1; desvio 0,25\n- II: 3,3; 2,8; 3,6 — média 3,2; mediana 3,3; desvio 0,40\n- III: 3,6; 3,3; 3,3 — média 3,4; mediana 3,3; desvio **0,17**\n- IV: 2,3; 3,3; 3,4 — média 3,0; mediana 3,3; desvio 0,60\n- V: 3,7; 3,5; 2,2 — média 3,1; mediana 3,5; desvio 0,81\n\nA pergunta: quem ganhou a medalha de ouro?",
        "**Regularidade** é ter resultados parecidos entre si, com pouca variação. A medida que indica isso é o **desvio padrão**: quanto **menor**, mais regular. O menor desvio é o do atleta **III** (0,17). Resposta **C**.",
        {"A": "O atleta I tem média igual à mediana, mas seu desvio padrão (0,25) é maior que o do III.",
         "B": "O atleta II tem desvio padrão 0,40, maior que o do III.",
         "D": "O atleta IV tem desvio padrão 0,60; seus saltos variam bastante (de 2,3 a 3,4).",
         "E": "O atleta V tem a maior mediana (3,5), mas também o maior desvio padrão (0,81): é o menos regular."},
        "Qual medida do quadro mostra se os saltos ficaram parecidos entre si? Ela deve ser grande ou pequena?",
        recs("136"),
        [cl(MAT, EST, "desvios e variância", "Desvio padrão como medida de regularidade"),
         cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Média e mediana no quadro de saltos")],
        prof("136",
             "usar o desvio padrão para identificar o atleta mais regular.",
             "o quadro já traz o desvio padrão calculado.",
             "E atrai quem escolhe a maior mediana, e o aluno precisa saber que regularidade se mede pela dispersão."),
        "Peça que a turma meça três vezes o tempo de uma tarefa simples, calcule o desvio padrão de cada aluno e veja quem foi mais regular.",
        "O desvio padrão é usado no controle de qualidade de fábricas para verificar se os produtos saem com medidas regulares.",
        recsp("136"),
        fontes("136")),
    "137": mc(
        "A molécula de **hexafluoreto de enxofre** (SF₆) tem forma de octaedro: o enxofre fica no centro, e seis átomos de flúor ficam nos vértices (um em cima, um embaixo e quatro ao redor, no plano do meio). O ângulo entre ligações vizinhas é 90°. Um olho desenhado acima da molécula indica a vista de cima.\n\nA pergunta: qual figura mostra a vista superior da molécula?",
        "Olhando de cima:\n- os **quatro flúor do plano do meio** aparecem em cruz ao redor do enxofre;\n- o **flúor de cima** fica exatamente sobre o enxofre, e aparece **sobreposto** a ele, no centro;\n- o **flúor de baixo** fica escondido embaixo do enxofre.\nA figura com a cruz de quatro átomos e um átomo menor sobre o central é a **B**. Resposta **B**.",
        {"A": "Mostra só o enxofre e os quatro flúor do meio, sem o flúor de cima, que deveria aparecer sobre o centro.",
         "C": "Mostra ligações entre os flúor, que não existem: os flúor só se ligam ao enxofre.",
         "D": "Mostra seis flúor ao redor do enxofre, como se a molécula fosse plana.",
         "E": "Mostra seis flúor ligados entre si numa espécie de prisma, o que não é a vista de cima de um octaedro."},
        "Quantos flúor ficam no plano do meio? E onde ficam os outros dois quando se olha de cima?",
        recs("137"),
        [cl(MAT, GEO, FIG, "Octaedro e vista superior (projeção ortogonal)"),
         cl(MAT, GEO, "posições de retas", "Ligações perpendiculares e sobreposição na projeção")],
        prof("137",
             "identificar a vista superior de um sólido (octaedro) a partir de sua representação em perspectiva.",
             "a figura indica com um olho de onde se observa a molécula.",
             "A atrai quem esquece que o átomo de cima aparece sobreposto ao central na vista superior."),
        "Monte um octaedro com bolinhas de isopor e palitos e peça que a turma desenhe as vistas de cima, de frente e de lado.",
        "O hexafluoreto de enxofre é usado como isolante em equipamentos elétricos de alta tensão e é um gás de efeito estufa muito potente.",
        recsp("137"),
        fontes("137")),
    "138": mc(
        "Um cubo ABCDEFGH é cortado por um plano perpendicular às faces de cima (ABCD) e de baixo (EFGH), que passa pelos **pontos médios I e J** das arestas CD e BC. Retira-se o prisma triangular IJCLKG (o \"canto\" do cubo), e sobra o prisma **ABJIDEFKLH**.\n\nA pergunta: qual figura é a planificação da superfície do prisma que sobrou?",
        "O prisma que sobrou tem:\n- **duas bases iguais em forma de pentágono** (o quadrado de cima e o de baixo, cada um sem o canto triangular);\n- **cinco faces laterais retangulares**: duas do tamanho da face inteira do cubo (AB e AD), duas com metade da largura (BJ e DI) e uma com largura igual à diagonal do corte (IJ), um pouco maior que a metade.\nA planificação correta tem esses cinco retângulos lado a lado, na ordem certa, e os dois pentágonos presos em posições que, ao dobrar, caem como topo e base. É a figura **E**. Resposta **E**.",
        {"A": "Os dois pentágonos estão do mesmo lado (em cima) da faixa de retângulos: ao dobrar, os dois iriam para a mesma base e a outra ficaria aberta.",
         "B": "Os dois pentágonos estão do mesmo lado (embaixo) da faixa: ao dobrar, os dois iriam para a mesma base e a outra ficaria aberta.",
         "C": "Ao dobrar, os lados dos pentágonos não coincidem, na ordem certa, com as larguras dos retângulos (duas faces inteiras, duas de meia largura e a do corte).",
         "D": "Ao dobrar, os lados dos pentágonos não coincidem, na ordem certa, com as larguras dos retângulos (duas faces inteiras, duas de meia largura e a do corte)."},
        "Quantas faces laterais o prisma tem? Quais delas são inteiras, quais são metade e qual é a do corte?",
        recs("138"),
        [cl(MAT, GEO, FIG, "Planificação de prisma de base pentagonal"),
         cl(MAT, GEO, VOL, "Pontos médios e corte de um cubo")],
        prof("138",
             "identificar a planificação de um prisma obtido pelo corte de um cubo.",
             "as bases pentagonais aparecem em todas as alternativas, o que ajuda a reconhecer o sólido.",
             "é preciso imaginar a dobra de cada planificação, comparando larguras e posições das faces."),
        "Dê a cada aluno a planificação recortada e peça que monte o sólido; depois, compare com um cubo de papel cortado no canto.",
        "A visualização de planificações é usada no desenho de embalagens, em que a caixa é impressa plana e depois dobrada.",
        recsp("138"),
        fontes("138")),
    "139": mc(
        "Gráfico das vendas de carros novos de uma concessionária no 2º semestre de 2012: julho **5**, agosto **6**, setembro **14**, outubro **35**, novembro **35**, dezembro **25**. O gerente fixou como meta para janeiro de 2013 vender **20% a mais que a média mensal** do semestre.\n\nA pergunta: qual é a quantidade mínima de carros a vender em janeiro?",
        "1) Total do semestre: 5 + 6 + 14 + 35 + 35 + 25 = **120** carros.\n2) Média mensal: 120 ÷ 6 = **20** carros.\n3) 20% a mais: 20 × 1,2 = **24** carros. Resposta **D**.",
        {"A": SEMORIGEM,
         "B": "20 é a média mensal; faltou acrescentar os 20%.",
         "C": SEMORIGEM,
         "E": "30 é 20% a mais sobre dezembro (25 × 1,2), e não sobre a média do semestre."},
        "Some as vendas dos seis meses e divida por 6. Depois, acrescente 20%.",
        recs("139"),
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Média mensal de vendas"),
         cl(MAT, NUM, "porcentagem e juros", "Aumento de 20% sobre a média")],
        prof("139",
             "calcular a média de dados de um gráfico e aplicar um aumento percentual.",
             "os valores estão escritos sobre as barras.",
             "B e E correspondem a esquecer os 20% ou aplicá-los ao último mês."),
        "Peça que a turma refaça a conta com a mediana em vez da média e discuta qual das duas seria uma meta mais realista.",
        "Metas de vendas baseadas em médias de períodos anteriores são comuns no comércio, que costuma vender mais no fim do ano.",
        recsp("139"),
        fontes("139")),
    "140": mc(
        "Uma loja dá brindes aos clientes conforme a ordem de chegada, em ciclo de seis: **bola, chaveiro, caneta, refrigerante, sorvete, CD**. O 1º cliente ganha bola, o 6º ganha CD, o 7º volta a ganhar bola, e assim por diante.\n\nA pergunta: que brinde recebe o milésimo cliente?",
        "A sequência se repete a cada **6** clientes. Basta ver o **resto** da divisão de 1 000 por 6:\n1 000 = 6 × 166 + **4**.\nDepois de 166 ciclos completos (996 clientes), o 1 000º cliente é o **4º** do ciclo seguinte: **refrigerante**. Resposta **C**.",
        {"A": "Bola corresponde a resto 1 (por exemplo, o 997º cliente).",
         "B": "Caneta corresponde a resto 3 (o 999º cliente); é o erro de contar um a menos.",
         "D": "Sorvete corresponde a resto 5.",
         "E": "CD corresponde a resto 0, ou seja, a um número de clientes múltiplo de 6, e 1 000 não é."},
        "A cada quantos clientes os brindes se repetem? Qual é o resto de 1 000 dividido por esse número?",
        recs("140"),
        [cl(MAT, NUM, "sequências e progressões", "Sequência periódica"),
         cl(MAT, NUM, "divisibilidade", "Resto da divisão por 6")],
        prof("140",
             "usar o resto da divisão para localizar um termo numa sequência periódica.",
             "o ciclo de seis brindes é dado de forma explícita.",
             "o aluno precisa interpretar corretamente o resto (resto 0 corresponde ao último do ciclo)."),
        "Peça que a turma descubra o dia da semana de uma data futura usando o resto da divisão por 7.",
        "Calendários, escalas de plantão e rodízios de carro usam a mesma ideia de sequência periódica.",
        recsp("140"),
        fontes("140")),
    "141": mc(
        "Meninos de 9 a 13 anos devem ingerir **pelo menos 8 mg de ferro** por dia. Tabela (ferro em 100 g): coração de frango 6,5 mg; sardinha em conserva 3,5; amêndoa 3,1; caldo de cana 2,3; lentilha 1,5; batata-doce 1,5; feijão carioca 1,3; filé de frango 0,3. Cada **porção** tem 100 g e cada **copo**, 50 g. Cardápios:\n\n- **1:** 2 porções de feijão carioca, 1 de coração de frango, 1 de amêndoa.\n- **2:** 2 copos de caldo de cana, 1 porção de sardinha, 2 porções de feijão carioca.\n- **3:** 2 porções de lentilha, 3 de filé de frango, 2 de batata-doce.\n\nA pergunta: quais cardápios garantem o mínimo de ferro?",
        "- **Cardápio 1:** 2 × 1,3 + 6,5 + 3,1 = **12,2 mg** (atende).\n- **Cardápio 2:** 2 copos de 50 g = 100 g de caldo de cana → 2,3; mais 3,5 + 2 × 1,3 = **8,4 mg** (atende).\n- **Cardápio 3:** 2 × 1,5 + 3 × 0,3 + 2 × 1,5 = **6,9 mg** (não atende).\nA diretora pode escolher o cardápio **1 ou 2**. Resposta **D**.",
        {"A": "O cardápio 2 também atinge o mínimo (8,4 mg).",
         "B": "O cardápio 1 também atinge o mínimo (12,2 mg).",
         "C": "O cardápio 3 tem só 6,9 mg, abaixo dos 8 mg.",
         "E": "O cardápio 3 não atinge o mínimo."},
        "Calcule o ferro de cada cardápio. Atenção: o copo tem 50 g, metade dos 100 g da tabela.",
        recs("141"),
        [cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Soma de quantidades de ferro com decimais"),
         cl(MAT, NUM, "desigualdades", "Critério \"pelo menos 8 mg\"")],
        prof("141",
             "calcular a quantidade de ferro de cada cardápio e comparar com o mínimo recomendado.",
             "as contas usam números decimais simples.",
             "é preciso lembrar que o copo tem 50 g e conferir os três cardápios."),
        "Peça que a turma monte um cardápio próprio com os alimentos da tabela que atinja pelo menos 8 mg de ferro.",
        "A anemia por falta de ferro segue entre as carências nutricionais mais comuns em crianças no Brasil, e o feijão é uma das principais fontes de ferro na dieta brasileira.",
        recsp("141"),
        fontes("141")),
    "142": mc(
        "Uma rede social mostra o **índice de popularidade**: a razão entre o número de admiradores e o número de visitantes do perfil. O índice de um estudante é **0,3121212...**\n\nA pergunta: que quantidades relativas de admiradores e visitantes esse índice revela?",
        "É preciso transformar a **dízima periódica** em fração. Em 0,3121212..., o \"3\" não se repete e o \"12\" se repete.\n- Fração geratriz: (312 − 3) ÷ 990 = 309 ÷ 990.\n- Simplificando por 3: **103/330**.\nOu seja, **103 admiradores em cada 330 visitantes**. Resposta **A**.",
        {"B": "104/333 = 0,312312..., em que se repete \"312\", e não \"12\".",
         "C": "104/3 333 = 0,0312..., dez vezes menor que o índice.",
         "D": "139/330 = 0,42121..., que não é o índice dado.",
         "E": "1 039/3 330 = 0,312012..., em que se repete \"012\", e não \"12\"."},
        "Qual parte da dízima se repete? Monte a fração geratriz e simplifique.",
        recs("142"),
        [cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Dízima periódica composta e fração geratriz"),
         cl(MAT, NUM, "razões e proporções", "Índice como razão entre admiradores e visitantes")],
        prof("142",
             "converter uma dízima periódica composta em fração e interpretá-la como razão.",
             "basta dividir 103 por 330 na calculadora (ou à mão) para conferir as alternativas.",
             "a fração geratriz de dízima composta é pouco praticada, e B e E imitam o começo da dízima."),
        "Peça que a turma divida, à mão, cada fração das alternativas e veja qual produz exatamente 0,3121212...",
        "Índices de engajamento em redes sociais também são razões, como curtidas divididas por visualizações.",
        recsp("142"),
        fontes("142")),
    "143": mc(
        "Uma fábrica vende rapaduras em caixas de **25 cm × 10 cm × 15 cm**. O lote mínimo é um agrupamento de **125 caixas** (a figura mostra um bloco de 5 × 5 × 5 caixas).\n\nA pergunta: qual é o volume do lote mínimo?",
        "1) Volume de uma caixa: 25 × 10 × 15 = **3 750 cm³**.\n2) Volume do lote: 3 750 × 125 = **468 750 cm³**. Resposta **D**.",
        {"A": "3 750 cm³ é o volume de uma caixa só.",
         "B": "18 750 cm³ é o volume de 5 caixas (uma fileira).",
         "C": "93 750 cm³ é o volume de 25 caixas (uma camada).",
         "E": "2 343 750 cm³ seria o volume de 625 caixas (5 vezes o lote)."},
        "Calcule o volume de uma caixa e multiplique pelo número de caixas do lote.",
        recs("143"),
        [cl(MAT, GEO, VOL, "Volume de paralelepípedo e de um agrupamento de caixas")],
        prof("143",
             "calcular o volume de um agrupamento de caixas em forma de paralelepípedo.",
             "as contas são diretas e o número de caixas é dado.",
             "as alternativas erradas correspondem a volumes de partes do lote (uma caixa, uma fileira, uma camada)."),
        "Peça que a turma calcule as medidas externas do bloco de 5 × 5 × 5 caixas e confira o volume por esse outro caminho.",
        "A rapadura é produzida em engenhos do Nordeste e de Minas Gerais e foi incluída em programas de merenda escolar em alguns estados.",
        recsp("143"),
        fontes("143")),
    "144": mc(
        "Uma concessionária vende as marcas A, B e C, que respondem por **50%, 30% e 20%** da arrecadação. O faturamento médio mensal é **R$ 150 000,00**. Depois de uma campanha, espera-se aumento de **20%, 30% e 10%** na arrecadação de A, B e C.\n\nA pergunta: qual passará a ser o faturamento médio mensal?",
        "1) Parte de cada marca hoje: A = 75 000; B = 45 000; C = 30 000.\n2) Depois do aumento: A = 75 000 × 1,2 = 90 000; B = 45 000 × 1,3 = 58 500; C = 30 000 × 1,1 = 33 000.\n3) Total: 90 000 + 58 500 + 33 000 = **R$ 181 500,00**. Resposta **B**.",
        {"A": "R$ 180 000,00 aplica 20% sobre o total, como se todas as marcas tivessem o aumento de A.",
         "C": SEMORIGEM,
         "D": "R$ 240 000,00 soma os três aumentos (20% + 30% + 10% = 60%) e os aplica ao total.",
         "E": "R$ 257 400,00 aplica os três aumentos em sequência ao total (150 000 × 1,2 × 1,3 × 1,1)."},
        "Calcule primeiro quanto cada marca arrecada hoje. Depois, aplique o aumento de cada uma e some.",
        recs("144"),
        [cl(MAT, NUM, "porcentagem e juros", "Aumentos percentuais diferentes sobre as partes de um total")],
        prof("144",
             "aplicar aumentos percentuais diferentes às partes de um faturamento e somar o resultado.",
             "as porcentagens de cada marca dão valores redondos.",
             "D e E aplicam os aumentos ao total, erro comum com porcentagens."),
        "Peça que a turma calcule o aumento percentual total (21%) e discuta por que ele não é a média simples dos três aumentos.",
        "O mercado de veículos no Brasil oscila com juros e crédito, e as concessionárias acompanham o faturamento por marca.",
        recsp("144"),
        fontes("144")),
    "145": mc(
        "Um lojista recebeu embalagens para montar. A planificação mostra **cinco retângulos** lado a lado e **dois pentágonos**, um em cima e outro embaixo da faixa de retângulos.\n\nA pergunta: depois de montada, quantas arestas tem a embalagem?",
        "A planificação forma um **prisma de base pentagonal**. Arestas:\n- 5 no pentágono de cima;\n- 5 no pentágono de baixo;\n- 5 arestas laterais, ligando as duas bases.\nTotal: 5 + 5 + 5 = **15 arestas**. Resposta **D**.",
        {"A": "10 é o número de vértices do prisma (ou só as arestas das duas bases).",
         "B": SEMORIGEM,
         "C": SEMORIGEM,
         "E": "16 conta as arestas laterais como 6, contando duas vezes a aresta em que a faixa de retângulos se fecha."},
        "Que sólido se forma? Conte as arestas de cada base e as que ligam as bases.",
        recs("145"),
        [cl(MAT, GEO, FIG, "Prisma pentagonal: planificação e número de arestas")],
        prof("145",
             "identificar o prisma pentagonal pela planificação e contar suas arestas.",
             "a planificação é clássica e fácil de reconhecer.",
             "ao contar na planificação, há o risco de contar duas vezes a aresta em que a faixa se fecha."),
        "Peça que a turma confira a relação de Euler (V − A + F = 2) com o prisma pentagonal: 10 − 15 + 7 = 2.",
        "Embalagens de presente em formatos variados são feitas a partir de planificações impressas em papelão.",
        recsp("145"),
        fontes("145")),
}

salvar(PROVA, F)
