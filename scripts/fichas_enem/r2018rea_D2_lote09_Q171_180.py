#!/usr/bin/env python3
"""ENEM 2018, reaplicação/PPL, 2º dia (caderno 19, azul): fichas das questões 171 a 180.

Todas as fichas têm resolução publicada (Plataforma Assaad): a da Q173 veio da sessão original; as
demais, de uma rodada de buscas posterior só para links. As análises mantêm a conferência por dois caminhos.
"""
from base import cl, mc, novo, rec, recp, salvar
from r2018rea_D2_comum import inep

PROVA = "2018_reaplicacao_D2_CD19"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

novo("ass173", "Questão 173 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23961", "comentario")

SEM = ("Há resolução publicada desta questão (ver recursos); além disso, "
       "resolvi duas vezes por caminhos diferentes, ")

# páginas cujo título (ou resumo) identifica a questão do ENEM PPL 2018, caderno azul,
# vistas em resultados de busca na rodada de links
novo("ass171", "Questão 171 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23952", "comentario")
novo("ass172", "Questão 172 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23962", "comentario")
novo("ass174", "Questão 174 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23960", "comentario")
novo("ass175", "Questão 175 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23959", "comentario")
novo("ass176", "Questão 176 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23958", "comentario")
novo("ass177", "Questão 177 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23957", "comentario")
novo("ass178", "Questão 178 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23956", "comentario")
novo("ass179", "Questão 179 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23955", "comentario")
novo("ass180", "Questão 180 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23954", "comentario")

F = {
    "171": mc(
        "Um terreno tem forma de pentágono ABCDE. A diagonal **AD = 50 m** é **paralela** ao lado **BC = 29 m**. A distância de **B** até AD é **8 m** e a distância de **E** até AD é **20 m** (B e C ficam de um lado de AD; E fica do outro).\n\nA pergunta: qual é a área do terreno?",
        "A diagonal AD divide o pentágono em duas partes:\n\n- **Trapézio ABCD** (bases AD = 50 e BC = 29, altura 8): (50 + 29) × 8 ÷ 2 = **316 m²**.\n- **Triângulo ADE** (base AD = 50, altura 20): 50 × 20 ÷ 2 = **500 m²**.\n\nÁrea total = 316 + 500 = **816 m²**. Resposta **C**. (Conferido em Python.)",
        {"A": "658 m² não foi reproduzido por um erro comum testado (esquecer o ÷ 2 em uma das partes, trocar as alturas, usar só a base menor); fica entre a área do triângulo e a área total, sem corresponder a uma decomposição da figura.",
         "B": "700 = 50 × (8 + 20) ÷ 2: tratou a parte de cima como triângulo (ignorando o lado BC), como se o pentágono fosse o quadrilátero ABDE (conferido).",
         "D": "1 132 = 816 + 316: somou o trapézio duas vezes (conferido).",
         "E": "1 632 = 2 × 816: esqueceu de dividir por 2 nas fórmulas do trapézio e do triângulo (conferido)."},
        "Use a diagonal AD para dividir o terreno em um trapézio (com BC) e um triângulo (com E).",
        [rec("ass171", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Área de polígono por decomposição em trapézio e triângulo")],
        "**Objetivo:** calcular a área de um polígono irregular por decomposição.\n\n**O que facilita:** o enunciado já dá a diagonal paralela e as alturas.\n\n**O que dificulta:** reconhecer o trapézio (precisa de BC paralelo a AD) e não esquecer o ÷ 2. B, D e E foram reproduzidos; A não. " + SEM + "por trapézio + triângulo e pela diferença entre o retângulo 50 × 28 e os triângulos que sobram nos cantos (1 400 − 584 = 816).\n\n" + inep(171),
        "Desenhe o terreno em papel quadriculado e compare a área contada nos quadradinhos com a área calculada.",
        "Topógrafos calculam áreas de terrenos irregulares dividindo-os em triângulos e trapézios, técnica que também é usada nos programas de georreferenciamento de imóveis rurais.",
        recp("ass171"),
        ("https://plataformaassaad.com.br/?p=23952",)),
    "172": mc(
        "A Lei da Gravitação diz que **F = G·m₁·m₂/d²**. Cinco satélites de **mesma massa** (A, B, C, D, E) orbitam a Terra em ordem decrescente de distância: **A é o mais distante e E, o mais próximo**.\n\nA pergunta: sobre qual satélite a Terra exerce a maior força?",
        "Com as massas iguais, a força depende só da distância, e é **inversamente proporcional ao quadrado** dela: quanto **menor** d, **maior** F.\n\nO satélite mais próximo é o **E**, que sofre a maior força. Resposta **E**.",
        {"A": "A é o mais **distante**: sofre a **menor** força (d² maior no denominador).",
         "B": "B está mais longe que C, D e E; a força sobre ele é menor que sobre E.",
         "C": "C está numa distância intermediária; não é o mais próximo.",
         "D": "D é o segundo mais próximo; a força sobre ele é menor que sobre E."},
        "d está no denominador da fórmula. O que acontece com F quando d diminui?",
        [rec("ass172", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Grandeza inversamente proporcional ao quadrado de outra"),
         cl(FIS, "A Mecânica e o funcionamento do Universo", "Lei da Gravitação Universal", "Força gravitacional e distância")],
        "**Objetivo:** interpretar a dependência de uma grandeza em relação a outra numa fórmula.\n\n**O que facilita:** as massas são iguais, então só a distância importa.\n\n**O que dificulta:** quase nada; o cuidado é ler que A é o mais distante. " + SEM + "pela fórmula e por um teste numérico (dobrar d divide F por 4).\n\n" + inep(172),
        "Monte uma tabela com d = 1, 2, 3, 4 e calcule F relativa (1, 1/4, 1/9, 1/16) para visualizar o decaimento.",
        "Satélites mais baixos, como a Estação Espacial Internacional (cerca de 400 km de altitude), sentem gravidade quase 90% da que sentimos na superfície; por isso ela precisa de impulsos periódicos para não cair.",
        recp("ass172"),
        ("https://plataformaassaad.com.br/?p=23962",)),
    "173": mc(
        "Numa fábrica, um alarme toca sempre que o ruído **ultrapassa 65 dB**, para os funcionários colocarem protetor. O gráfico da intensidade sonora (I) ao longo do turno mostra a curva cruzando ou tocando a linha de 65 dB nos instantes t₁ a t₇: sobe acima em t₁ e desce em t₂; em t₃ um pico apenas **toca** 65 dB; sobe acima em t₄, desce em t₅; sobe acima em t₆ e desce em t₇.\n\nA pergunta: quantas vezes foi necessário colocar a proteção?",
        "A proteção é necessária cada vez que o ruído **passa de 65 dB** (subindo):\n\n1. em **t₁** (até t₂);\n2. em **t₄** (até t₅);\n3. em **t₆** (até t₇).\n\nEm t₃ o pico só chega a 65 dB, sem ultrapassar. Total: **3 vezes**. Resposta **D**.",
        {"A": "7 é o número de instantes marcados (t₁ a t₇), não o número de vezes em que o limite foi ultrapassado.",
         "B": "6 conta os cruzamentos da linha (subindo e descendo) dos três trechos acima de 65 dB; cada trecho exige uma só colocação.",
         "C": "4 inclui o pico de t₃, que apenas atinge 65 dB; o alarme é para valores **superiores** a 65.",
         "E": "2 conta só os picos que chegam a 95 dB, esquecendo o primeiro trecho acima de 65 (t₁ a t₂)."},
        "Conte os trechos em que a curva fica **acima** da linha de 65 dB.",
        [rec("ass173", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Leitura de gráfico e intervalos acima de um limiar")],
        "**Objetivo:** interpretar um gráfico de função e contar intervalos em que ela supera um valor.\n\n**O que facilita:** os instantes já estão marcados no eixo.\n\n**O que dificulta:** decidir sobre t₃ (o pico só toca 65 dB) e não contar cruzamentos em vez de intervalos.\n\n" + inep(173),
        "Use um aplicativo de decibelímetro no celular para medir o ruído da sala e do pátio e montar um gráfico ao longo do recreio.",
        "A Norma Regulamentadora 15, do Ministério do Trabalho, define limites de exposição a ruído no trabalho e exige protetores auriculares acima deles.",
        recp("ass173"),
        ("https://plataformaassaad.com.br/?p=23961",)),
    "174": mc(
        "A carga máxima do caminhão equivale a **60 sacos de cimento**, ou **90 sacos de cal**, ou **120 latas de areia**. Um cliente pediu **15 sacos de cimento**, **30 sacos de cal** e o máximo possível de latas de areia, completando a carga.\n\nA pergunta: quantas latas de areia podem ser enviadas?",
        "Pense em frações da carga máxima:\n\n- 15 sacos de cimento = 15/60 = **1/4** da carga;\n- 30 sacos de cal = 30/90 = **1/3** da carga;\n- sobra: 1 − 1/4 − 1/3 = **5/12** da carga.\n\nAreia: 5/12 × 120 = **50 latas**. Resposta **C**. (Conferido em Python.)",
        {"A": "30 = 1/4 de 120: calculou a fração ocupada pelo cimento em vez da que sobra (conferido).",
         "B": "40 = 1/3 de 120: calculou a fração ocupada pela cal em vez da que sobra (conferido).",
         "D": "80 = 120 × (1 − 1/3): descontou só a cal e esqueceu o cimento (conferido).",
         "E": "90 = 120 × (1 − 1/4): descontou só o cimento e esqueceu a cal (conferido)."},
        "Transforme cada pedido em fração da carga total (cimento: 15 de 60; cal: 30 de 90) e veja quanto sobra.",
        [rec("ass174", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Frações de uma capacidade total"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Soma e subtração de frações")],
        "**Objetivo:** usar frações para converter quantidades de itens diferentes numa mesma medida (a carga).\n\n**O que facilita:** as frações são simples (1/4 e 1/3).\n\n**O que dificulta:** perceber que não se pode subtrair sacos de latas diretamente; todos os distratores foram reproduzidos como esquecimento de um dos itens ou cálculo da fração errada. " + SEM + "por frações e convertendo tudo em \"latas equivalentes\" (15 sacos de cimento = 30 latas; 30 de cal = 40 latas; 120 − 70 = 50).\n\n" + inep(174),
        "Proponha que os alunos montem a carga com outras combinações e verifiquem se ela fica completa (soma das frações igual a 1).",
        "Transportadoras usam o conceito de \"carga equivalente\" para combinar produtos de pesos e volumes diferentes num mesmo caminhão.",
        recp("ass174"),
        ("https://plataformaassaad.com.br/?p=23960",)),
    "175": mc(
        "Numa \"nuvem de palavras\" de uma página na internet, o **tamanho das letras** indica quantas vezes o assunto foi pesquisado: quanto maior a letra, mais pesquisas. Na figura, **AMOR** tem as maiores letras; em seguida aparecem **BALADAS** e **MÚSICA**; RELIGIÃO, TEATRO e outras vêm menores; MANGÁS, FÉ, PAZ e HQ estão entre as menores.\n\nA pergunta: quais os três assuntos mais pesquisados, em ordem decrescente?",
        "Basta comparar a altura das letras:\n\n1. **AMOR** (as maiores letras da figura);\n2. **BALADAS** (a segunda maior);\n3. **MÚSICA** (um pouco menor que BALADAS).\n\nResposta **E** (AMOR, BALADAS, MÚSICA).",
        {"A": "HQ, FÉ e PAZ estão entre as palavras de letras **menores**: seriam os menos pesquisados.",
         "B": "MANGÁS, FÉ e LIVROS também têm letras pequenas, no canto superior esquerdo.",
         "C": "Começa por MÚSICA, que está no alto da figura; a ordem deve seguir o tamanho, não a posição.",
         "D": "Acerta os três assuntos, mas inverte BALADAS e MÚSICA: as letras de BALADAS são maiores."},
        "Ignore a posição das palavras na figura; compare só o tamanho das letras.",
        [rec("ass175", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de nuvem de palavras (tamanho proporcional à frequência)")],
        "**Objetivo:** interpretar uma representação visual de dados.\n\n**O que facilita:** AMOR se destaca claramente.\n\n**O que dificulta:** comparar BALADAS e MÚSICA, de tamanhos próximos; a armadilha é D. " + SEM + "comparando a altura das letras e a largura ocupada por letra de cada palavra.\n\n" + inep(175),
        "Peça aos alunos que façam uma nuvem de palavras com os temas preferidos da turma (há ferramentas gratuitas online) e discutam se ela mostra bem as diferenças.",
        "Nuvens de palavras são usadas em jornalismo de dados para resumir discursos e redes sociais, mas não mostram números exatos.",
        recp("ass175"),
        ("https://plataformaassaad.com.br/?p=23959",)),
    "176": mc(
        "Um terreno retangular de **90 m × 240 m** foi comprado por **R$ 700 000**. Três projetos:\n- **1:** lotes de 45 m × 10 m, sem ruas, vendidos a R$ 23 000;\n- **2:** lotes de 20 m × 30 m, com ruas de 10 m de largura e 240 m de comprimento entre os lotes, a R$ 35 000;\n- **3:** lotes de 35 m × 20 m, com ruas de 20 m de largura e 240 m de comprimento entre os lotes, a R$ 45 000.\n\nLucro = vendas − R$ 700 000.\n\nA pergunta: qual é o lucro do projeto mais lucrativo?",
        "**Projeto 1:** 90 ÷ 45 = 2 fileiras; 240 ÷ 10 = 24 lotes por fileira → **48 lotes** × 23 000 = 1 104 000 → lucro **404 000**.\n\n**Projeto 2:** ruas de 10 m entre fileiras ao longo dos 240 m. Com lotes de 20 m na largura: 20 + 10 + 20 + 10 + 20 = 80 m → 3 fileiras × (240 ÷ 30 = 8) = **24 lotes** × 35 000 = 840 000 → lucro **140 000**.\n\n**Projeto 3:** 35 + 20 + 35 = 90 m → 2 fileiras × (240 ÷ 20 = 12) = **24 lotes** × 45 000 = 1 080 000 → lucro **380 000**.\n\nO maior lucro é o do projeto 1: **R$ 404 000,00**. Resposta **B**. (Contas conferidas em Python.)",
        {"A": "380 000 é o lucro do projeto 3, menor que o do projeto 1 (conferido).",
         "C": "1 104 000 é a **receita** do projeto 1; faltou descontar os 700 000 do terreno (conferido).",
         "D": "1 120 000 = 32 × 35 000: é a receita do projeto 2 se as fileiras de lotes fossem coladas duas a duas (20 + 20 + 10 + 20 + 20 = 90 m), o que contraria as ruas entre os lotes; e ainda sem descontar o terreno (conferido).",
         "E": "1 460 000 = 48 × 45 000 − 700 000 (conferido aritmeticamente), mas 48 lotes de 35 × 20 m ocupariam 33 600 m², mais que a área do terreno (21 600 m²): é impossível."},
        "Para cada projeto, conte quantos lotes cabem (considerando as ruas), calcule a receita e desconte o preço do terreno.",
        [rec("ass176", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Divisão de terreno retangular em lotes e ruas"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Receita, custo e lucro")],
        "**Objetivo:** organizar lotes e ruas num terreno e comparar lucros.\n\n**O que facilita:** o projeto 1 não tem ruas e é direto.\n\n**O que dificulta:** encaixar ruas e lotes nos 90 m de largura e lembrar de descontar o terreno (C e D são receitas). No projeto 2, colar fileiras sem rua entre elas daria 32 lotes e lucro de 420 000, valor que não está nas alternativas, o que confirma a leitura de ruas entre todas as fileiras. " + SEM + "contando os lotes em cada projeto e conferindo as áreas ocupadas.\n\n" + inep(176),
        "Dê aos alunos uma folha quadriculada representando o terreno e peça que desenhem os três projetos em escala.",
        "A Lei de Parcelamento do Solo Urbano (Lei 6.766/1979) exige áreas mínimas de lote e reserva de espaço para ruas e áreas públicas em loteamentos.",
        recp("ass176"),
        ("https://plataformaassaad.com.br/?p=23958",)),
    "177": mc(
        "Uma torneira de **1/4 de volta** tem um ponto preto na ponta da haste do registro. Para abrir, gira-se a haste **1/4 de volta** no sentido anti-horário; a haste está **paralela ao plano da parede**. As alternativas mostram possíveis projeções na parede: (A) um arco de circunferência de um quarto de volta; (B) um segmento inclinado; (C) dois segmentos em ângulo reto; (D) dois segmentos em ângulo; (E) um segmento horizontal.\n\nA pergunta: qual é a projeção ortogonal, na parede, da trajetória do ponto preto?",
        "A ponta da haste gira em torno do eixo do registro, descrevendo um **arco de circunferência** de 1/4 de volta (90°). Como a haste gira num plano **paralelo à parede**, a projeção ortogonal na parede não deforma a figura: aparece o próprio **arco de um quarto de circunferência**. Resposta **A**.",
        {"B": "Um segmento seria a projeção se o plano do giro fosse **perpendicular** à parede; não é o caso.",
         "C": "Dois segmentos em ângulo reto ligam as posições inicial e final passando por um canto; a ponta da haste não anda em linha reta.",
         "D": "Uma linha quebrada também não corresponde a uma rotação, que é sempre um arco.",
         "E": "Um segmento horizontal seria a projeção de um giro num plano perpendicular à parede (visto de lado); o giro é paralelo à parede."},
        "Que curva a ponta de um ponteiro descreve ao girar? A projeção num plano paralelo a esse giro muda a forma?",
        [rec("ass177", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Projeção ortogonal de trajetória circular"),
         cl(MAT, "Conhecimentos geométricos", "circunferências", "Arco de 90° (1/4 de volta)")],
        "**Objetivo:** visualizar a trajetória de um ponto em rotação e sua projeção ortogonal.\n\n**O que facilita:** o enunciado diz que a haste é paralela à parede.\n\n**O que dificulta:** imaginar a projeção; quem pensa num plano perpendicular escolhe B ou E. " + SEM + "pela trajetória (arco de rotação) e pela propriedade de que figuras em planos paralelos ao plano de projeção mantêm a forma.\n\n" + inep(177),
        "Peça aos alunos que girem uma régua presa por uma ponta sobre uma folha colada na parede e marquem a trajetória da outra ponta.",
        "Torneiras de 1/4 de volta e arejadores estão entre os dispositivos indicados por companhias de saneamento para economizar água.",
        recp("ass177"),
        ("https://plataformaassaad.com.br/?p=23957",)),
    "178": mc(
        "Um torrefador comprou **60 kg** de café cru por **R$ 400,00**. Na torra, perdem-se **10 kg** por saca. Ele vende o café torrado em pacotes de **1 kg** e quer **lucro de 200%** sobre o valor pago, por unidade.\n\nA pergunta: qual deve ser o preço de cada pacote?",
        "**1. Café torrado:** 60 − 10 = **50 kg** = 50 pacotes.\n\n**2. Custo por pacote:** 400 ÷ 50 = **R$ 8,00**.\n\n**3. Lucro de 200%:** lucro = 2 × 8 = R$ 16,00; preço = custo + lucro = 8 + 16 = **R$ 24,00**. Resposta **B**. (Conferido em Python.)",
        {"A": "32 = 4 × 8: somou 300% de lucro ao custo, em vez de 200% (conferido aritmeticamente).",
         "C": "20 = (400 ÷ 60) × 3: ignorou a perda de 10 kg na torra e dividiu o custo por 60 pacotes (conferido).",
         "D": "16 = 2 × 8: é só o **lucro** (200% do custo), ou o preço com lucro de 100%; faltou somar o custo (conferido).",
         "E": "8 é o custo por pacote, sem lucro nenhum (conferido)."},
        "Ache o custo de cada pacote (lembre a perda na torra). Lucro de 200% significa ganhar o dobro do custo **além** do custo.",
        [rec("ass178", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Lucro percentual sobre o custo"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Custo unitário com perda de massa")],
        "**Objetivo:** calcular custo unitário com perda e preço com lucro percentual.\n\n**O que facilita:** os números dão valores inteiros (R$ 8 por kg).\n\n**O que dificulta:** lembrar a perda na torra (C) e interpretar lucro de 200% como preço = 3 × custo (D é a armadilha). Todos os distratores foram reproduzidos. " + SEM + "por custo + lucro e por preço = custo × (1 + 2).\n\n" + inep(178),
        "Use rótulos de café e o preço do café cru (cotação de mercado) para estimar a margem de lucro de um torrefador.",
        "O preço do café arábica no mercado internacional teve altas fortes nos últimos anos por causa de secas em regiões produtoras, o que se refletiu no preço do café torrado no Brasil.",
        recp("ass178"),
        ("https://plataformaassaad.com.br/?p=23956",)),
    "179": mc(
        "Um gráfico mostra o valor da conta (R$) em função dos minutos usados em três planos: **A** começa em R$ 20 e sobe até R$ 100 em 100 min; **B** começa em R$ 35 e sobe até R$ 85 em 100 min; **C** começa em R$ 0 e sobe até R$ 120 em 100 min. As três retas se cruzam em **50 min** (R$ 60). A esposa usa **30 min** por mês e o marido, **90 min**.\n\nA pergunta: qual é o plano mais barato para cada um?",
        "Leis dos planos (lidas no gráfico): A = 20 + 0,8t; B = 35 + 0,5t; C = 1,2t.\n\n- **Esposa (30 min):** A = 44; B = 50; **C = 36** → plano **C**.\n- **Marido (90 min):** A = 92; **B = 80**; C = 108 → plano **B**.\n\nResposta **E**. (Ou: antes de 50 min a reta mais baixa é a de C; depois de 50 min, é a de B.)",
        {"A": "O plano A nunca é o mais barato: antes de 50 min, C é menor; depois, B é menor.",
         "B": "B é o mais barato só acima de 50 min; para 30 min, custa R$ 50 contra R$ 36 do C.",
         "C": "C é o mais barato só abaixo de 50 min; para 90 min, custa R$ 108 contra R$ 80 do B.",
         "D": "Inverte: B para quem usa pouco e C para quem usa muito; é exatamente o contrário."},
        "Em 30 min e em 90 min, qual reta está mais embaixo no gráfico?",
        [rec("ass179", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Comparação de funções afins num gráfico"),
         cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função afim: valor fixo e custo por minuto")],
        "**Objetivo:** comparar funções afins pela leitura do gráfico.\n\n**O que facilita:** o ponto comum em 50 min separa as duas situações.\n\n**O que dificulta:** ler corretamente qual reta está abaixo em cada lado do cruzamento. " + SEM + "lendo as retas no gráfico e calculando os valores pelas leis de formação.\n\n" + inep(179),
        "Peça aos alunos que comparem dois planos reais de celular (pré e pós-pago) e encontrem o consumo a partir do qual um passa a compensar.",
        "A Anatel mantém ferramentas de comparação de planos de telefonia para ajudar o consumidor a escolher.",
        recp("ass179"),
        ("https://plataformaassaad.com.br/?p=23955",)),
    "180": mc(
        "O quadro traz, para seis tipos de vinho, as unidades vendidas e o lucro por unidade:\n- I: 120 un.; R$ 6\n- II: 50; R$ 12\n- III: 71; R$ 10\n- IV: 47; R$ 20\n- V: 70; R$ 5\n- VI: 90; R$ 12\n\nO dono vai repor só os tipos cujo **lucro total** foi **maior que a média** dos lucros totais.\n\nA pergunta: quais tipos ele vai escolher?",
        "**1. Lucro total de cada tipo** (unidades × lucro unitário): I = 720; II = 600; III = 710; IV = 940; V = 350; VI = 1 080.\n\n**2. Média:** (720 + 600 + 710 + 940 + 350 + 1 080) ÷ 6 = 4 400 ÷ 6 ≈ **733,33**.\n\n**3. Acima da média:** **IV (940)** e **VI (1 080)**. Resposta **B**. (Conferido em Python.)",
        {"A": "I e VI são os tipos com quantidade vendida acima da **média de unidades** (74,7); o critério é o lucro total (conferido).",
         "C": "Inclui o I, cujo lucro total (720) fica pouco **abaixo** da média (733,33).",
         "D": "II, IV e VI são os tipos com **lucro por unidade** acima da média dos lucros unitários (R$ 10,83); o critério é o lucro total (conferido).",
         "E": "II, III, IV e VI são os de lucro unitário de pelo menos R$ 10; não corresponde ao critério do enunciado."},
        "Multiplique unidades por lucro unitário, calcule a média desses seis lucros e veja quem fica acima.",
        [rec("ass180", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média aritmética de valores calculados e comparação"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de tabela de vendas")],
        "**Objetivo:** calcular uma grandeza derivada (lucro total), sua média e compará-la.\n\n**O que facilita:** as multiplicações são simples.\n\n**O que dificulta:** o tipo I fica muito perto da média (720 contra 733,33), o que leva a C; usar a média errada (de unidades ou de lucro unitário) leva a A ou D, ambas conferidas. " + SEM + "pela média e pela soma dos desvios em relação a 733,33.\n\n" + inep(180),
        "Monte com a turma a planilha de vendas de uma cantina e decida, pelo mesmo critério, quais produtos manter no cardápio.",
        "Comerciantes usam a análise de lucro por produto (curva ABC) para decidir o que repor e o que retirar do estoque.",
        recp("ass180"),
        ("https://plataformaassaad.com.br/?p=23954",)),
}

salvar(PROVA, F)
