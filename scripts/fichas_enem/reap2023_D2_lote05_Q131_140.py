#!/usr/bin/env python3
"""ENEM 2023, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 131 a 140."""
from base import cl, mc, novo, rec, recp, salvar
from reap2023_D2_comum import BIO, FIS, MEM, PROVA, QUI

MAT = "Matemática"
novo("taxa_dados", "Taxa de transferência de dados", "https://pt.wikipedia.org/wiki/Taxa_de_transfer%C3%AAncia_de_dados", "wikipedia")
novo("cintilador", "Cristal cintilador", "https://pt.wikipedia.org/wiki/Cristal_cintilador", "wikipedia")
novo("radiolumin", "Radioluminescência", "https://pt.wikipedia.org/wiki/Radioluminesc%C3%AAncia", "wikipedia")
novo("raios_x", "Raios X", "https://pt.wikipedia.org/wiki/Raios_X", "wikipedia")
novo("inversor", "Inversor (conversão de corrente contínua em alternada)", "https://pt.wikipedia.org/wiki/Inversor", "wikipedia")
novo("fotovoltaica", "Energia solar fotovoltaica", "https://pt.wikipedia.org/wiki/Energia_fotovoltaica", "wikipedia")
novo("sifilis", "Sífilis", "https://pt.wikipedia.org/wiki/S%C3%ADfilis", "wikipedia")
novo("penicilina_benz", "Benzilpenicilina benzatina (tratamento na gestação)", "https://pt.wikipedia.org/wiki/Benzilpenicilina_benzatina", "wikipedia")
novo("balao_meteo", "Balão meteorológico (expansão com a altitude)", "https://pt.wikipedia.org/wiki/Bal%C3%A3o_meteorol%C3%B3gico", "wikipedia")
novo("eq_barometrica", "Equação barométrica (pressão × altitude)", "https://pt.wikipedia.org/wiki/Equa%C3%A7%C3%A3o_barom%C3%A9trica", "wikipedia")
novo("combinacao", "Combinação (matemática)", "https://pt.wikipedia.org/wiki/Combina%C3%A7%C3%A3o_(matem%C3%A1tica)", "wikipedia")
novo("probabilidade", "Probabilidade", "https://pt.wikipedia.org/wiki/Teoria_da_Probabilidade", "wikipedia")
novo("pg", "Progressão geométrica", "https://pt.wikipedia.org/wiki/Progress%C3%A3o_geom%C3%A9trica", "wikipedia")
novo("potencia_dois", "Potência de dois", "https://pt.wikipedia.org/wiki/Pot%C3%AAncia_de_dois", "wikipedia")
novo("escalas", "Escalas curta e longa (trilhão, quatrilhão)", "https://pt.wikipedia.org/wiki/Escalas_curta_e_longa", "wikipedia")
novo("quatrilhao", "1 000 000 000 000 000 (quatrilhão)", "https://pt.wikipedia.org/wiki/1000000000000000", "wikipedia")
novo("infinito", "Infinito", "https://pt.wikipedia.org/wiki/N%C3%BAmeros_infinitos", "wikipedia")
novo("media_arit", "Média aritmética", "https://pt.wikipedia.org/wiki/M%C3%A9dia_aritm%C3%A9tica", "wikipedia")

F = {
    "131": mc(
        "A informação viaja a **2/3 da velocidade da luz**: v = (2/3) × 3 × 10⁸ = **2 × 10⁸ m/s**. No par trançado a taxa é **56 kbps** (56.000 bits por segundo); no 5G, **10 Gbps** (10¹⁰ bits por segundo). O texto também cita as frequências das ondas portadoras (2,5 GHz no 4G e 3,5 GHz no 5G).\n\nA pergunta: qual é o \"comprimento\" de um bit em cada caso?\n\nAlternativas: (A) 3,6 × 10³ e 2,0 × 10⁻²; (B) 3,6 × 10³ e 8,6 × 10⁻²; (C) 3,6 × 10⁻¹ e 2,0 × 10⁻¹; (D) 5,4 × 10⁻¹ e 8,6 × 10⁻²; (E) 5,4 × 10⁻¹ e 3,0 × 10⁻².",
        "Cada bit dura 1/taxa segundos. Nesse tempo, o sinal anda v × (1/taxa). Então o comprimento de um bit é **v ÷ taxa**:\n- **par trançado:** 2 × 10⁸ ÷ 5,6 × 10⁴ ≈ **3,6 × 10³ m** (cerca de 3,6 km);\n- **5G:** 2 × 10⁸ ÷ 10¹⁰ = **2,0 × 10⁻² m** (2 cm).\n\nResposta **A**.\n\nRepare: a frequência da onda portadora (3,5 GHz) não entra na conta; o que importa é a **taxa de bits**.",
        {"B": "8,6 × 10⁻² m é c ÷ 3,5 GHz = 3 × 10⁸ ÷ 3,5 × 10⁹: o comprimento de onda da **portadora** do 5G (usando ainda a velocidade c). A questão pede o comprimento de um **bit**, que depende da taxa de 10 Gbps.",
         "C": "A mantissa 3,6 do primeiro valor coincide com a conta certa, mas a potência de 10 está errada (10⁻¹ em vez de 10³); não identificamos o erro que produz o par 3,6 × 10⁻¹ e 2,0 × 10⁻¹. Um bit no par trançado de 0,36 m exigiria uma taxa de cerca de 5,6 × 10⁸ bps, 10 mil vezes mais que 56 kbps.",
         "D": "8,6 × 10⁻² é o comprimento de onda da portadora (c ÷ 3,5 GHz), não o de um bit. O 5,4 vem de usar c em vez de 2c/3 (3 × 10⁸ ÷ 56.000 ≈ 5,4 × 10³), mas a potência de 10 escrita (10⁻¹) também não confere.",
         "E": "3,0 × 10⁻² sai de usar a velocidade da luz c em vez de 2c/3 (3 × 10⁸ ÷ 10¹⁰). O texto manda usar 2/3 de c. E 5,4 × 10⁻¹ também não confere com nenhuma das contas (com c, seria 5,4 × 10³)."},
        "\"Tamanho de um bit\" = distância que o sinal percorre durante o tempo de um bit = **velocidade ÷ taxa (bits/s)**. Não confunda com o comprimento de onda da portadora (velocidade ÷ frequência).",
        [rec("taxa_dados", "correta"), rec("rad_em", "B"), rec("mem131", "analise", "Memorize Vestibular")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Propagação: relação entre velocidade, frequência e comprimento de onda", "Comprimento de um bit: velocidade ÷ taxa de transmissão"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Notação Científica", "Cálculos com potências de 10 (kbps, Gbps)")],
        "**Objetivo:** adaptar a relação velocidade = comprimento × frequência a um sinal digital.\n\n**O que facilita:** a conta final é uma divisão.\n\n**O que dificulta:** o texto oferece as frequências das portadoras (2,5 e 3,5 GHz) como informação que atrai; B e D usam o comprimento de onda da portadora, e E usa c em vez de 2c/3 (origens conferidas). Para os expoentes de C e D não achamos erro típico.\n\n**Dados do INEP:** H1; dificílima.",
        "Use a analogia de um trem: se passam 10 vagões por segundo e o trem anda a 20 m/s, cada vagão tem 2 m. Bits são os vagões. Depois compare o \"tamanho\" do bit em diferentes tecnologias (discada, 4G, fibra).",
        "O 5G chegou às capitais brasileiras a partir de 2022 usando a faixa de 3,5 GHz, a mesma citada no enunciado.",
        recp("taxa_dados", "rad_em"),
        (MEM.format(n=131),)),
    "132": mc(
        "O olho humano não enxerga raios X. Um **cintilador** é uma placa que **emite luz** quando recebe raios X; assim, a presença do feixe fica visível.\n\nA pergunta: o que a placa precisa fazer para a pessoa enxergar a incidência dos raios X?",
        "O material do cintilador **absorve** a energia dos raios X e a **reemite** como luz de menor energia, na faixa que o olho percebe: a **luz visível**. É um tipo de luminescência. Resposta **C**.",
        {"A": "Refletir os raios X não os torna visíveis: continuariam sendo raios X. Mudar a polarização também não muda a frequência.",
         "B": "Transmitir (deixar passar) os raios X, mesmo com outra polarização, não produz luz visível.",
         "D": "Reemitir no ultravioleta não adianta: o olho humano também não enxerga o UV, como o próprio texto lembra.",
         "E": "O infravermelho também é invisível ao olho humano (o texto cita isso logo no início)."},
        "Para \"ver\" uma radiação invisível, o detector precisa **converter** a energia dela em algo que o olho capta: **luz visível**.",
        [rec("cintilador", "correta"), rec("radiolumin", "dica"), rec("raios_x", "dica"), rec("mem132", "analise", "Memorize Vestibular")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Absorção de raios X e reemissão na faixa visível (cintilação)"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Ondas em diferentes meios de propagação", "Faixas do espectro eletromagnético visíveis e invisíveis ao olho")],
        "**Objetivo:** entender o funcionamento de um detector de radiação pela conversão de energia em luz visível.\n\n**O que facilita:** o texto diz que o olho não vê UV nem IV, o que elimina D e E.\n\n**O que dificulta:** A e B usam o termo \"polarização\", que pode impressionar quem não domina o conceito.\n\n**Dados do INEP:** H1; mediana.",
        "Mostre uma nota de dinheiro ou um marca-texto sob luz negra (UV): as marcas brilham em luz visível. É o mesmo princípio do cintilador, só que com UV no lugar de raios X.",
        "Detectores com cintiladores estão em aparelhos de radiografia digital, tomografia e em equipamentos de segurança de aeroportos.",
        recp("cintilador", "radiolumin", "raios_x"),
        (MEM.format(n=132),)),
    "133": mc(
        "Um sistema solar tem **15 placas de 150 W** captando **8 h por dia**. A energia vai para baterias de **12 V**. Um **inversor** (eficiência de **80%**) transforma 12 V contínua em **120 V alternada**. A empresa usa essa energia ao longo de **12 h por dia**.\n\nA pergunta: quais as correntes na entrada e na saída do inversor?",
        "**1. Energia captada por dia:** 15 × 150 W × 8 h = **18.000 Wh**.\n\n**2. Potência média na entrada do inversor** (energia usada em 12 h): 18.000 ÷ 12 = **1.500 W**.\n\n**3. Corrente de entrada (12 V):** 1.500 ÷ 12 = **125 A**.\n\n**4. Potência de saída (80%):** 0,8 × 1.500 = **1.200 W**.\n\n**5. Corrente de saída (120 V):** 1.200 ÷ 120 = **10 A**.\n\nResposta **C**.",
        {"A": "100 e 8 sai de aplicar os 80% **duas vezes**: já na entrada (1.200 W ÷ 12 V = 100 A) e de novo na saída (960 W ÷ 120 V = 8 A).",
         "B": "100 A sai de aplicar a eficiência **antes** da entrada (1.200 W ÷ 12 V). A perda de 20% acontece dentro do inversor; na entrada ainda entram os 1.500 W.",
         "D": "12,5 A = 1.500 W ÷ 120 V: ignora a eficiência de 80% na saída.",
         "E": "1.500 e 150 saem de dividir a **energia** do dia (18.000 Wh) pelas tensões (18.000 ÷ 12 e 18.000 ÷ 120), sem passar para potência (dividindo pelas 12 h de uso)."},
        "Corrente vem de **potência** (i = P/U), não de energia. Transforme energia em potência dividindo pelo tempo de uso. E a eficiência só reduz o que **sai** do aparelho.",
        [rec("inversor", "correta"), rec("fotovoltaica", "dica"), rec("mem133", "analise", "Memorize Vestibular")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Relações entre grandezas elétricas: tensão, corrente, potência e energia", "Correntes na entrada e na saída de um inversor com 80% de eficiência"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Correntes contínua e alternada", "Inversor: 12 V contínua → 120 V alternada")],
        "**Objetivo:** encadear energia, potência, eficiência e corrente num sistema fotovoltaico.\n\n**O que facilita:** os números redondos.\n\n**O que dificulta:** são muitos dados (8 h de captação, 12 h de uso, duas tensões, eficiência); cada erro de etapa leva a um distrator (origens conferidas acima).\n\n**Dados do INEP:** H2; dificílima.",
        "Peça que os alunos montem um fluxograma do sistema (placas → baterias → inversor → aparelhos) anotando em cada seta a potência e a corrente. Mostre que a corrente de entrada é alta porque a tensão é baixa.",
        "A energia solar fotovoltaica cresceu rapidamente no Brasil em telhados de casas e empresas; inversores são parte obrigatória desses sistemas.",
        recp("inversor", "fotovoltaica"),
        (MEM.format(n=133),)),
    "134": mc(
        "O texto do Ministério da Saúde explica que a **sífilis congênita** acontece quando a bactéria *Treponema pallidum*, presente no **sangue da gestante**, atravessa a **placenta**, principalmente quando a mãe não é tratada ou é tratada de forma inadequada.\n\nA pergunta: uma gestante descobre a infecção no primeiro mês. O que fazer para diminuir a chance de o feto ser infectado?",
        "A transmissão acontece **pelo sangue da mãe**, através da placenta. Se a gestante for tratada **o quanto antes** (o tratamento padrão é com penicilina), a bactéria é eliminada do sangue dela e deixa de haver fonte de contaminação para o feto. Resposta **D**.",
        {"A": "Não existe transplante de placenta. A placenta é um órgão formado na própria gestação.",
         "B": "O tratamento é feito **na gestante**; o medicamento que ela recebe atravessa a placenta, mas não se \"trata o embrião\" separadamente.",
         "C": "Exames sorológicos diagnosticam e acompanham a infecção, mas não a tratam. Ela já sabe que está infectada.",
         "E": "Tratar o bebê depois do nascimento não **evita** a contaminação durante a gestação, que é o que a pergunta pede."},
        "Se a transmissão vem do **sangue da mãe**, a prevenção é **tratar a mãe** cedo.",
        [rec("sifilis", "correta"), rec("penicilina_benz", "dica"), rec("mem134", "analise", "Memorize Vestibular")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Doenças sexualmente transmissíveis", "Sífilis congênita: transmissão transplacentária e tratamento da gestante"),
         cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Pré-natal e prevenção da transmissão vertical")],
        "**Objetivo:** propor a medida preventiva adequada a partir do mecanismo de transmissão.\n\n**O que facilita:** o texto explica que a bactéria passa pelo sangue.\n\n**O que dificulta:** C e E soam como condutas médicas corretas (e são, em outros momentos), mas não respondem ao que se pede. Foi classificada entre as mais difíceis da prova.\n\n**Dados do INEP:** H2; classificada como \"impossível\" (nota 763).",
        "Discuta a importância do pré-natal: testes rápidos de sífilis e HIV são oferecidos no SUS no início da gravidez. Peça que os alunos expliquem por que a pressa importa (quanto mais tempo a bactéria circula, maior o risco ao feto).",
        "A sífilis, incluindo a congênita, voltou a crescer no Brasil na última década, e o Ministério da Saúde mantém campanhas de testagem e tratamento no pré-natal.",
        recp("sifilis", "penicilina_benz"),
        (MEM.format(n=134),)),
    "135": mc(
        "Balões de **hélio** soltos no ar sobem até sumir de vista.\n\nA pergunta: durante a subida, o que **aumenta** no gás dentro do balão?",
        "Quanto mais alto, **menor a pressão atmosférica** ao redor do balão. A borracha é elástica: com menos pressão de fora, o gás de dentro **se expande** até a pressão interna se igualar (aproximadamente) à externa. Resultado: o **volume aumenta**. Resposta **A**.\n\nÉ por isso que balões que sobem muito acabam estourando.",
        {"B": "A pressão do gás acompanha a pressão de fora, que **diminui** com a altitude.",
         "C": "A mesma massa de gás num volume maior tem densidade **menor**.",
         "D": "O ar fica mais frio com a altitude, e a expansão também resfria o gás; a temperatura não aumenta.",
         "E": "A massa molar é uma característica do hélio (4 g/mol) e não muda."},
        "Ao subir: pressão de fora **cai** → gás **expande** → volume **sobe**, densidade **cai**. Massa molar nunca muda.",
        [rec("balao_meteo", "correta"), rec("eq_barometrica", "B"), rec("mem135", "analise", "Memorize Vestibular")],
        [cl(QUI, "Transformações Químicas", "Sistemas Gasosos: Lei dos gases", "Expansão do gás de um balão com a queda de pressão na altitude"),
         cl(FIS, "O calor e os fenômenos térmicos", "Comportamento de Gases ideais", "Pressão, volume e densidade de um gás em ascensão")],
        "**Objetivo:** aplicar a relação entre pressão e volume de gases a uma situação cotidiana.\n\n**O que facilita:** a ideia de que o balão incha ao subir.\n\n**O que dificulta:** a intuição de que \"o gás é empurrado e aumenta a pressão\" leva a B; e quem pensa no Sol ao subir marca D.\n\n**Dados do INEP:** H3; dificílima.",
        "Coloque um balão pouco cheio dentro de uma seringa grande (ou pote com bomba de vácuo) e puxe o êmbolo: o balão incha quando a pressão cai. Relacione com balões meteorológicos, que estouram a grandes altitudes.",
        "Soltar balões de festa no ar é desaconselhado: os restos de borracha e fitas viram lixo que pode ser ingerido por animais.",
        recp("balao_meteo", "eq_barometrica"),
        (MEM.format(n=135),)),
    "136": mc(
        "No estoque há **10 computadores: 3 defeituosos e 7 perfeitos**. Uma empresa compra **5** ao acaso.\n\nA pergunta: qual a probabilidade de ela ter levado **os 3 defeituosos**?",
        "**Total de compras possíveis:** escolher 5 de 10, sem importar a ordem: C(10,5) = **252**.\n\n**Compras com os 3 defeituosos:** os 3 defeituosos entram obrigatoriamente; faltam 2 computadores, escolhidos entre os 7 perfeitos: C(7,2) = **21**.\n\n**Probabilidade:** 21/252 = **1/12**. Resposta **B**.\n\n**Conferindo por outro caminho:** pense que cada computador tem 5/10 de chance de ser levado. Para os três defeituosos estarem todos entre os 5: (5/10) × (4/9) × (3/8) = 60/720 = 1/12. Confere.",
        {"A": "Não encontramos um erro comum que dê 1/72. O valor é 6 vezes menor que a resposta; ele também não é o resultado de sortear os três defeituosos em sequência (3/10 × 2/9 × 1/8 = 1/120).",
         "C": "Não encontramos um erro comum que dê 1/4. O valor é 3 vezes maior que o correto: com 252 compras possíveis, 1/4 corresponderia a 63 compras favoráveis, mas só há 21.",
         "D": "3/10 é apenas a fração de computadores defeituosos no estoque; não é a chance de levar **todos** os três.",
         "E": "3/7 compara defeituosos com perfeitos (3 para 7); não é uma probabilidade do evento pedido."},
        "Probabilidade com escolha sem ordem: **favoráveis ÷ total**, contando os dois com **combinação**. Fixe primeiro o que é obrigatório e escolha o restante.",
        [rec("combinacao", "correta"), rec("probabilidade", "dica"), rec("mem136", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade de levar os 3 defeituosos numa escolha de 5 entre 10"),
         cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Combinações C(10,5) e C(7,2)")],
        "**Objetivo:** calcular probabilidade por contagem com combinações.\n\n**O que facilita:** é um modelo clássico (\"sorteio sem reposição\").\n\n**O que dificulta:** decidir se a ordem importa e perceber que os 3 defeituosos são fixos (só se escolhem os outros 2). D e E são frações \"de olho\". Para A e C não achamos erro típico.\n\n**Dados do INEP:** H28; difícil.",
        "Resolva pelos dois caminhos (combinação e produto de probabilidades) e mostre que dão o mesmo resultado. Depois varie: e se a empresa comprasse 3 computadores? (resposta: 1/120).",
        "Controle de qualidade por amostragem usa exatamente esse raciocínio: a chance de os defeitos aparecerem numa amostra depende do tamanho da amostra.",
        recp("combinacao", "probabilidade"),
        (MEM.format(n=136),)),
    "137": mc(
        "Uma empresa fundada em 2005 teve lucros (em milhares de reais): **3, 5, 9, 17, 33** de 2005 a 2009. O padrão continua por mais 5 anos.\n\nA pergunta: qual o lucro total de 2005 a 2014?",
        "**Descobrindo o padrão:** as diferenças são 2, 4, 8, 16 (dobram). Cada termo é **uma potência de 2 mais 1**: 3 = 2¹ + 1; 5 = 2² + 1; 9 = 2³ + 1; 17 = 2⁴ + 1; 33 = 2⁵ + 1. Ou seja, o lucro do ano n é 2ⁿ + 1 (n = 1 em 2005, ..., n = 10 em 2014).\n\n**Os 10 anos:** 3, 5, 9, 17, 33, 65, 129, 257, 513, 1.025.\n\n**Soma:** (2¹ + 2² + ... + 2¹⁰) + 10 × 1 = (2¹¹ − 2) + 10 = 2.046 + 10 = **2.056**. Resposta **D**.",
        {"A": "120 é a soma de 10 termos crescendo **de 2 em 2** (3, 5, 7, ..., 21), como se fosse uma progressão aritmética. O padrão da tabela não é esse: 9 já não é 7.",
         "B": "134 é o dobro da soma dos 5 primeiros anos (2 × 67), como se os 5 anos seguintes repetissem os primeiros. O padrão é de crescimento.",
         "C": "1.025 é o lucro de **2014** sozinho (2¹⁰ + 1), não o total dos 10 anos.",
         "E": "Não encontramos um erro comum que dê 2.074. O valor fica 18 acima da soma correta; a soma dos 10 termos da sequência dá exatamente 2.056."},
        "Quando as diferenças dobram, teste **potências de 2**. Para somar, use a soma da PG (2¹ + ... + 2ⁿ = 2ⁿ⁺¹ − 2) e some à parte o que é constante.",
        [rec("pg", "correta"), rec("potencia_dois", "dica"), rec("mem137", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Sequência 2ⁿ + 1 e soma de progressão geométrica"),
         cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Crescimento exponencial de lucro anual")],
        "**Objetivo:** reconhecer um padrão exponencial e somar seus termos.\n\n**O que facilita:** com poucos termos, dá para listar os 10 e somar \"na mão\".\n\n**O que dificulta:** o padrão não é uma PG pura (há o +1); quem não percebe pode tentar razão constante e se perder. C atrai quem confunde \"lucro de 2014\" com \"lucro total\".\n\n**Dados do INEP:** H24; mediana.",
        "Peça que os alunos achem o padrão pelas diferenças (2, 4, 8, 16) e depois confirmem escrevendo cada termo como 2ⁿ + 1. Discuta: esse crescimento é realista para uma empresa por muitos anos?",
        "\"Crescimento exponencial\" virou expressão comum em notícias sobre epidemias, investimentos e redes sociais; essa questão ajuda a entender o que ela significa de fato.",
        recp("pg", "potencia_dois"),
        (MEM.format(n=137),)),
    "138": mc(
        "O verso da canção pergunta: **\"Quanto é mil trilhões vezes infinito?\"**. Cinco alunos escreveram expressões: (1) 10⁹ × ∞; (2) 10¹² × ∅; (3) 10¹² × ∞; (4) 10¹⁵ × ∅; (5) 10¹⁵ × ∞.\n\nA pergunta: qual expressão traduz o verso?",
        "**Mil trilhões:** 1 trilhão = 10¹²; mil = 10³. Então 10³ × 10¹² = **10¹⁵** (um quatrilhão).\n\n**Infinito:** o símbolo é **∞**. (O símbolo ∅ representa o **conjunto vazio**, outra coisa.)\n\nA expressão é **10¹⁵ × ∞**: resposta 5. Resposta **E**.",
        {"A": "10⁹ é um **bilhão**. Mil trilhões é muito mais: 10¹⁵.",
         "B": "10¹² é só **um trilhão** (faltou o \"mil\"), e ∅ é o símbolo do conjunto vazio, não do infinito.",
         "C": "Usa o infinito certo, mas 10¹² é um trilhão; faltou multiplicar por mil.",
         "D": "O número está certo (10¹⁵), mas ∅ é o conjunto vazio. Infinito é ∞."},
        "Converta palavra por palavra: **mil** = 10³, **trilhão** = 10¹²; potências de mesma base se multiplicam **somando os expoentes**.",
        [rec("escalas", "correta"), rec("quatrilhao", "correta"), rec("infinito", "B"), rec("mem138", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Mil trilhões = 10¹⁵ e símbolo do infinito"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Notação Científica", "Potências de 10 de nomes de números grandes")],
        "**Objetivo:** traduzir um número escrito por extenso para potência de 10 e reconhecer símbolos matemáticos.\n\n**O que facilita:** as alternativas se dividem em dois critérios independentes (número e símbolo).\n\n**O que dificulta:** \"mil trilhões\" exige multiplicar 10³ × 10¹²; quem lê só \"trilhão\" marca C. E a confusão entre ∞ e ∅.\n\n**Dados do INEP:** H1; mediana.",
        "Faça uma \"escada\" no quadro: mil (10³), milhão (10⁶), bilhão (10⁹), trilhão (10¹²), quatrilhão (10¹⁵). Lembre que em Portugal \"bilião\" é 10¹², o que confunde em notícias internacionais. Aproveite para discutir por que \"número × ∞\" não é um número.",
        "Valores na casa dos trilhões aparecem em notícias de economia (PIB, dívida pública), e os quatrilhões, em astronomia e tecnologia (por exemplo, operações por segundo de supercomputadores).",
        recp("escalas", "quatrilhao", "infinito"),
        (MEM.format(n=138),)),
    "139": mc(
        "Uma câmara resfria um líquido. O **1º visor** mostra quanto a temperatura **cai a cada minuto**. O teste:\n- começa com o líquido a **30 °C** e o visor em **1,4 °C/min**;\n- no fim do minuto 5, o visor é **diminuído em 0,5** (passa a 0,9);\n- no fim do minuto 15, o visor é **aumentado em 0,3** (passa a 1,2);\n- no fim do minuto 25 haverá novo ajuste, para que o líquido chegue a **0 °C no minuto 30**.\n\nA pergunta: que ajuste fazer no visor no minuto 25?",
        "**Minutos 1 a 5** (1,4 por minuto): 30 − 5 × 1,4 = 30 − 7 = **23 °C**.\n\n**Minutos 6 a 15** (0,9 por minuto, 10 minutos): 23 − 9 = **14 °C**.\n\n**Minutos 16 a 25** (1,2 por minuto, 10 minutos): 14 − 12 = **2 °C**.\n\n**Minutos 26 a 30:** faltam 2 °C em 5 minutos → **0,4 °C por minuto**.\n\nO visor está em 1,2 e precisa ir para 0,4: **diminuir 0,8 °C**. Resposta **D**.",
        {"A": "Aumentar 4,0 levaria o visor a 5,2 °C/min: em 5 minutos a temperatura cairia 26 °C, de 2 °C para −24 °C.",
         "B": "Aumentar 3,0 levaria o visor a 4,2 °C/min: a temperatura terminaria em 2 − 21 = −19 °C.",
         "C": "Aumentar 1,0 levaria o visor a 2,2 °C/min: a temperatura terminaria em 2 − 11 = −9 °C.",
         "E": "Diminuir 3,0 levaria o visor a −1,8, ou seja, a câmara passaria a **aquecer** 1,8 °C/min: o líquido terminaria em 2 + 9 = 11 °C."},
        "Organize uma tabela **intervalo | taxa | duração | temperatura no fim**. E leia com cuidado: o visor mostra a **queda por minuto**, não a temperatura.",
        [rec("mem139", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Operações com decimais em etapas de resfriamento"),
         cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Taxa de variação da temperatura por minuto")],
        "**Objetivo:** organizar informações em etapas e fazer operações com decimais.\n\n**O que facilita:** as contas são simples.\n\n**O que dificulta:** o enunciado é longo e tem dois visores; é fácil confundir \"o valor do visor\" com \"a temperatura\" ou errar a duração dos intervalos (5, 10 e 10 minutos). Para os distratores não identificamos erros típicos; a ficha mostra a temperatura final que cada um produziria.\n\n**Dados do INEP:** H18; difícil.",
        "Peça que os alunos façam um gráfico temperatura × tempo com os trechos de inclinações diferentes. A inclinação de cada trecho é o valor do visor; o último trecho tem que terminar em 0 °C.",
        "Câmaras frias com resfriamento controlado são usadas em laboratórios e na conservação de vacinas, que exigem faixas de temperatura bem definidas.",
        recp("mem139"),
        (MEM.format(n=139),)),
    "140": mc(
        "Cinco reservatórios de água recebem uma nota de 0 a 100. I, II, III e IV tiveram **64, 53, 63 e 64**; o V teve **20**. O síndico quer que, após tratar a água do V, a **média dos cinco seja no mínimo 60**.\n\nA pergunta: no mínimo, quantos pontos a nota do reservatório V precisa aumentar?",
        "**Soma necessária:** média 60 com 5 reservatórios → soma de pelo menos 5 × 60 = **300**.\n\n**Soma dos quatro primeiros:** 64 + 53 + 63 + 64 = **244**.\n\n**Nota mínima do V:** 300 − 244 = **56**.\n\n**Aumento:** 56 − 20 = **36 pontos**. Resposta **A**.\n\n**Conferindo:** (244 + 56) ÷ 5 = 300 ÷ 5 = 60. Confere.",
        {"B": "40 pontos levariam o V a 60, como se **cada** reservatório precisasse de 60. Funciona (média 60,8), mas não é o **mínimo**: os outros já estão acima de 60 em média e compensam.",
         "C": "41 pontos (V = 61) também deixam a média acima de 60 (61), mas não são o aumento mínimo. Não identificamos o erro que leva a esse valor.",
         "D": "43 pontos (V = 63) também atendem (média 61,4), mas não são o mínimo. Não identificamos o erro que leva a esse valor.",
         "E": "44 pontos (V = 64) também atendem (média 61,6), mas não são o mínimo. Não identificamos o erro que leva a esse valor."},
        "Média mínima → **soma mínima** (média × quantidade). Subtraia o que já existe e descubra quanto falta.",
        [rec("media_arit", "correta"), rec("mem140", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Valor mínimo para atingir média 60"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Inequação (244 + x) / 5 ≥ 60")],
        "**Objetivo:** usar a definição de média para achar um valor desconhecido.\n\n**O que facilita:** as contas são pequenas.\n\n**O que dificulta:** todas as alternativas maiores também satisfazem a condição; o aluno precisa notar a palavra \"mínima\". B atrai quem acha que o reservatório V sozinho precisa de 60.\n\n**Dados do INEP:** H30; fácil.",
        "Use o exemplo das notas escolares: \"tirei 7, 8 e 5; quanto preciso na 4ª prova para ter média 7?\". Depois resolva a questão como uma inequação.",
        "No Brasil, a qualidade da água para consumo é regulada por norma do Ministério da Saúde, que define parâmetros e limites a serem monitorados pelos responsáveis pelo abastecimento.",
        recp("media_arit"),
        (MEM.format(n=140),)),
}

salvar(PROVA, F)
