#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 81 a 90 (Ciências da Natureza).

Resoluções publicadas registradas em r2016reg_D1_comum.py. Q83, Q84, Q87, Q88 e Q90, que antes ficaram sem resolução específica, ganharam link na 2ª rodada de buscas (registrado no comum). Conta da Q82 conferida em Python.
Q85, Q86 e Q89 foram escritas a partir das figuras.
"""
from base import cl, mc, salvar
from r2016reg_D1_comum import BIO, FIS, QUI, PROVA, fontes, inep, nota, recs, recsp

F = {
    "81": mc(
        "A **lipofilia** mede a afinidade de uma substância por ambientes **apolares** e é importante no planejamento de fármacos. Figura: esqueleto de esteroide com um grupo X: **X = OH** (testosterona), **X = H** (composto 1) e **X = CH₃** (composto 2).\n\nA pergunta: em relação à testosterona, as lipofilias dos compostos 1 e 2 são, respectivamente, como?",
        "O grupo **–OH** é polar (faz ligações de hidrogênio com a água) e **diminui** a afinidade por meios apolares. Trocar o OH por **H** ou por **CH₃** (grupos apolares) deixa a molécula **mais apolar**, isto é, **mais lipofílica**. Os dois compostos têm lipofilia **maior** que a da testosterona. Resposta **D**.",
        {"A": "Inverte o efeito: tirar o OH polar aumenta a lipofilia.",
         "B": "O composto 1 também perde o OH; sua lipofilia aumenta, não diminui.",
         "C": "O CH₃ é apolar; o composto 2 é mais lipofílico, não menos.",
         "E": "Nenhum dos compostos mantém o OH; ambos mudam em relação à testosterona."},
        "OH é polar ou apolar? Se você o retira e põe um H ou um CH₃, a molécula fica mais \"parecida com gordura\" ou menos?",
        recs(81),
        [cl(QUI, "Materiais, suas propriedades e usos", "Polaridade de moléculas", "Lipofilia e grupos polares em fármacos"),
         cl(QUI, "Materiais, suas propriedades e usos", "Relação entre estruturas, propriedade e aplicação das substâncias", "Coeficiente de partição de esteroides")],
        "**Objetivo:** relacionar grupos funcionais à polaridade e à lipofilia.\n\n**O que facilita:** os três compostos só diferem no grupo X.\n\n**O que dificulta:** a figura grande do esteroide assusta, mas só o X importa."
        + nota(81) + inep(81),
        "Mostre que a testosterona e outros hormônios esteroides atravessam a membrana celular (lipídica) com facilidade, ao contrário de hormônios proteicos.",
        "Anabolizantes sintéticos derivados da testosterona são modificados justamente para mudar a absorção e a duração no corpo, e seu uso sem prescrição traz riscos à saúde.",
        recsp(81),
        fontes(81)),
    "82": mc(
        "Associação de polias atribuída a Arquimedes: uma polia fixa e várias **móveis**. Ele teria movido sozinho um navio na areia. Dados: massa do navio **3 000 kg**, coeficiente de atrito estático **0,8**, força de Arquimedes **400 N** (horizontal), fios e polias ideais, g = 10 m/s², praia horizontal. A figura mostra o arranjo em que **cada polia móvel dobra a força** transmitida.\n\nA pergunta: qual o número mínimo de polias móveis?",
        "**1) Força para vencer o atrito estático:** F_at = μ·m·g = 0,8 × 3 000 × 10 = **24 000 N**.\n\n**2) Cada polia móvel dobra a força:** com n polias, a força no navio é 400 × 2ⁿ.\n\n- n = 5: 400 × 32 = 12 800 N (não basta);\n- n = 6: 400 × 64 = **25 600 N** (basta).\n\nMínimo: **6 polias móveis**. Resposta **B**.",
        {"A": "3 sai de esquecer o g: 0,8 × 3 000 = 2 400, e 400 × 2³ = 3 200 já passaria disso. Com g, o atrito é 24 000 N, e 3 polias dão só 3 200 N.",
         "C": "7 sai de usar o **peso** do navio (30 000 N) no lugar da força de atrito: 400 × 2ⁿ ≥ 30 000 exige n = 7.",
         "D": "Com 8 polias a força seria 102 400 N: funciona, mas não é o mínimo; não identificamos erro comum que leve exatamente a 8.",
         "E": "Com 10 polias também funciona, mas não é o mínimo; não identificamos erro comum que leve a 10."},
        "Calcule a força de atrito (μ·m·g). Depois dobre 400 N quantas vezes forem necessárias até passar dela.",
        recs(82),
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Força de atrito, força peso, força normal de contato e tração", "Polias móveis e vantagem mecânica"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Condições de equilíbrio estático de ponto material e de corpos rígidos", "Atrito estático máximo")],
        "**Objetivo:** combinar atrito estático e vantagem mecânica de polias.\n\n**O que facilita:** a conta de potências de 2.\n\n**O que dificulta:** usar o atrito (μ·m·g) e não o peso. Quem usa o peso chega a 7 polias e marca **C**."
        + nota(82) + inep(82),
        "Monte um arranjo com polias de varal e um dinamômetro (ou balança de mão) para mostrar a força caindo pela metade a cada polia móvel.",
        "Guindastes e talhas usam associações de polias para erguer cargas pesadas com motores menores.",
        recsp(82),
        fontes(82)),
    "83": mc(
        "O Brasil tem enorme diversidade de espécies e ecossistemas. A variabilidade aumenta por causa da **permuta genética** (*crossing-over*), que troca segmentos entre **cromátides não irmãs** na **meiose**.\n\nA pergunta: essa troca de segmentos é determinante em quê?",
        "No *crossing-over*, cromossomos homólogos trocam pedaços. Assim, cada gameta recebe **combinações novas** de alelos, diferentes das que os pais herdaram. Isso é a **recombinação genética na formação dos gametas**. Resposta **C**.",
        {"A": "O *crossing-over* não torna os indivíduos mais férteis.",
         "B": "Características adquiridas durante a vida não são transmitidas (ideia lamarckista).",
         "D": "Mutações somáticas ocorrem em células do corpo e não passam para os filhos; a meiose forma gametas.",
         "E": "O número de cromossomos não muda com o *crossing-over*; só a composição de alelos."},
        "Em que tipo de célula termina a meiose? O que muda nos cromossomos quando eles trocam pedaços?",
        recs(83),
        [cl(BIO, "Moléculas, células e tecidos", "Divisão celular", "Crossing-over na meiose"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Aspectos genéticos da formação e manutenção da diversidade biológica", "Recombinação genética e variabilidade")],
        "**Objetivo:** relacionar *crossing-over* e variabilidade genética.\n\n**O que facilita:** o enunciado já fala em meiose e troca de segmentos.\n\n**O que dificulta:** D usa \"mutações\", que também geram variabilidade, mas são outra coisa."
        + nota(83, "pelo processo: o crossing-over ocorre na prófase I da meiose e gera novas combinações de alelos nos gametas, isto é, recombinação",
               "eliminação: A não tem relação, B é lamarckismo, D trata de células somáticas e E de mudança do número de cromossomos; nenhuma descreve a troca entre homólogos")
        + inep(83),
        "Use dois pares de cordões coloridos para simular cromátides que trocam pedaços e mostre as quatro combinações de gametas resultantes.",
        "Mapas genéticos de plantas cultivadas, usados no melhoramento de soja e milho, são construídos a partir da frequência de recombinação.",
        recsp(83),
        fontes(83)),
    "84": mc(
        "Duas bandejas de mesma massa, uma de **plástico** e outra de **alumínio**, ficam horas sobre a mesa. Os alunos, pelo tato, dizem que a de alumínio está mais fria. Depois o professor põe um cubo de gelo em cada bandeja (ambas em equilíbrio térmico com o ambiente) e pergunta em qual o gelo derrete mais rápido.\n\nA pergunta: qual é a resposta correta?",
        "As bandejas estão na **mesma temperatura** (a do ambiente). O alumínio parece mais frio ao toque porque **conduz calor muito melhor**: tira calor da mão mais depressa. Pelo mesmo motivo, ele **leva calor do ambiente até o gelo** mais depressa. O gelo derrete **mais rápido na bandeja de alumínio**, por sua **maior condutividade térmica**. Resposta **A**.",
        {"B": "As bandejas estão à mesma temperatura; a sensação de frio não indica temperatura diferente.",
         "C": "A capacidade térmica não é o fator principal aqui; o que manda é a rapidez com que o calor chega ao gelo (condutividade).",
         "D": "O alumínio derrete mais rápido, mas a justificativa está errada: o fator é a condutividade, não o calor específico.",
         "E": "A taxa de transferência de calor é diferente porque as condutividades são diferentes."},
        "Por que um piso de cerâmica parece mais frio que um tapete, se estão no mesmo quarto?",
        recs(84),
        [cl(FIS, "O calor e os fenômenos térmicos", "Condução do calor", "Condutividade térmica x sensação térmica"),
         cl(FIS, "O calor e os fenômenos térmicos", "Transferência de calor e equilíbrio térmico", "Corpos em equilíbrio térmico com o ambiente")],
        "**Objetivo:** distinguir temperatura de sensação térmica e reconhecer o papel da condutividade.\n\n**O que facilita:** o texto diz que as bandejas estão em equilíbrio com o ambiente.\n\n**O que dificulta:** D acerta o resultado com a justificativa errada; B parte da percepção dos alunos."
        + nota(84, "pela condução: na mesma temperatura, o material de maior condutividade transfere calor mais depressa, ao gelo e à mão",
               "pela experiência descrita: a sensação de \"mais frio\" do alumínio já mostra que ele troca calor mais rápido com a mão; logo também troca mais rápido com o gelo, e a única alternativa com essa justificativa é A")
        + inep(84),
        "Faça o experimento: gelo sobre uma panela de alumínio e sobre uma tábua de plástico, cronometrando o derretimento.",
        "Dissipadores de calor de computadores e celulares usam alumínio ou cobre justamente pela alta condutividade térmica.",
        recsp(84),
        fontes(84)),
    "85": mc(
        "Tensoativos têm uma **parte iônica** (polar), que interage com substâncias polares, e uma **parte lipofílica** (apolar), que interage com as apolares. Fórmula: longa cadeia de CH₂ terminada em COO⁻; na representação, a cadeia é uma linha ondulada (cauda) e o COO⁻ é uma bola preta (cabeça). Ao adicionar o tensoativo **sobre a água**, as moléculas formam um arranjo ordenado.\n\nAlternativas (béqueres): A) bolas pretas no nível da água com as caudas para baixo, dentro da água; B) bolas pretas acima da água com as caudas para baixo, no ar; C) bolas pretas **no nível da água** com as caudas **para cima, fora da água**; D) camada no fundo do béquer; E) bolas pretas abaixo do nível da água com as caudas para cima, submersas.",
        "A **cabeça polar** fica em contato com a **água** (polar), e a **cauda apolar** fica fora dela, voltada para o **ar**. Forma-se uma camada na superfície com as cabeças na água e as caudas para cima. Resposta **C**.",
        {"A": "As caudas apolares ficariam dentro da água, o que é desfavorável.",
         "B": "As cabeças polares ficariam no ar, longe da água.",
         "D": "O tensoativo não afunda formando camada no fundo; ele se organiza na superfície.",
         "E": "As cabeças e as caudas estariam todas submersas, sem contato com o ar na superfície."},
        "A cabeça (bola preta) é polar. Onde ela quer ficar: na água ou no ar? E a cauda?",
        recs(85),
        [cl(QUI, "Compostos de Carbono", "Óleos e gorduras, sabões e detergentes sintéticos", "Tensoativo na superfície da água: monocamada"),
         cl(QUI, "Materiais, suas propriedades e usos", "Polaridade de moléculas", "Moléculas anfifílicas")],
        "**Objetivo:** prever a organização de moléculas anfifílicas na interface água-ar.\n\n**O que facilita:** a representação esquemática da molécula.\n\n**O que dificulta:** A e E são parecidas com C, e é preciso olhar com cuidado onde estão as caudas."
        + nota(85) + inep(85),
        "Coloque pimenta-do-reino moída sobre a água e toque com um palito com detergente: a pimenta \"foge\", mostrando a camada de tensoativo se espalhando.",
        "Detergentes em rios formam espumas que dificultam a oxigenação da água, e por isso a legislação exige tensoativos biodegradáveis.",
        recsp(85),
        fontes(85)),
    "86": mc(
        "Experimento: sem o prato giratório, uma travessa com camada grossa de manteiga é aquecida no micro-ondas por alguns segundos. Aparecem **três pontos de manteiga derretida** alinhados. A figura mostra parte da **onda estacionária** dentro do forno, com cinco posições: **I, III e V** nos pontos de amplitude máxima (as curvas cheia e tracejada se afastam ao máximo) e **II e IV** nos pontos onde as curvas se cruzam (amplitude zero).\n\nA pergunta: que posições correspondem a dois pontos consecutivos de manteiga derretida?",
        "Numa onda estacionária, os **nós** (II e IV) não vibram, e os **ventres** (I, III e V) vibram com amplitude máxima: é ali que a energia das micro-ondas é maior e a manteiga derrete. Dois ventres **consecutivos** são **I e III** (separados por meio comprimento de onda). Resposta **A**.",
        {"B": "I e V são ventres, mas não consecutivos: entre eles está o III.",
         "C": "II é nó: lá a manteiga não derrete.",
         "D": "II e IV são nós consecutivos: os pontos que **não** derretem.",
         "E": "II é nó e V é ventre; não são dois pontos de derretimento."},
        "Na figura, onde a onda tem amplitude máxima e onde ela não se mexe? Onde a energia aquece mais?",
        recs(86),
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Ondas estacionárias: nós e ventres"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Propagação: relação entre velocidade, frequência e comprimento de onda", "Medida da velocidade da luz com micro-ondas e manteiga")],
        "**Objetivo:** identificar ventres de uma onda estacionária.\n\n**O que facilita:** a figura mostra claramente onde as curvas se cruzam.\n\n**O que dificulta:** a palavra \"consecutivos\" elimina B; e quem confunde nó com ventre marca **D**. Foi uma das questões mais difíceis da prova, segundo os dados do INEP."
        + nota(86) + inep(86),
        "Faça o experimento real e meça a distância entre dois pontos derretidos (meio comprimento de onda); com a frequência do forno (2,45 GHz), calcule a velocidade da luz.",
        "Os fornos de micro-ondas domésticos operam em torno de 2,45 GHz, a mesma faixa usada por muitos roteadores Wi-Fi.",
        recsp(86),
        fontes(86)),
    "87": mc(
        "Diabetes *mellitus* está ligado à insulina; o diabetes ***insipidus*** não. Ele é um distúrbio na produção ou ação do **hormônio antidiurético (ADH)**, secretado pela neuro-hipófise para controlar a **reabsorção de água** pelos túbulos renais.\n\nA pergunta: qual é um sintoma clássico do diabetes insipidus?",
        "Sem ADH funcionando, os rins **não reabsorvem água**: a pessoa urina grandes volumes de urina diluída e perde água continuamente, o que leva à **desidratação** (e muita sede). Resposta **E**.",
        {"A": "Glicose alta no sangue é sintoma do diabetes **mellitus**.",
         "B": "Com perda de água, o volume de sangue tende a cair, e a pressão não aumenta.",
         "C": "A perda de água leva a perda de massa, não a ganho.",
         "D": "O ADH não tem relação com a produção de hemácias."},
        "Se o hormônio que \"segura\" a água nos rins falha, o que acontece com a água do corpo?",
        recs(87),
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "ADH e reabsorção de água nos rins"),
         cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Diabetes insipidus x mellitus")],
        "**Objetivo:** relacionar a função de um hormônio ao sintoma da sua falta.\n\n**O que facilita:** o texto explica a função do ADH.\n\n**O que dificulta:** A atrai quem associa \"diabetes\" a açúcar no sangue."
        + nota(87, "pela fisiologia: sem ADH, menos água é reabsorvida, a urina aumenta e o corpo perde água (desidratação)",
               "eliminação: A é do diabetes mellitus; B, C e D seriam efeitos contrários ou sem relação com a perda de água; sobra E")
        + inep(87),
        "Explique por que o álcool aumenta a vontade de urinar (inibe o ADH) e relacione à ressaca e à desidratação.",
        "Por causa da confusão de nomes, associações médicas internacionais propuseram em 2022 rebatizar o diabetes insipidus como \"deficiência\" ou \"resistência\" à arginina-vasopressina.",
        recsp(87),
        fontes(87)),
    "88": mc(
        "**Magneto-hipertermia**: nanopartículas magnéticas são fagocitadas por células de um tumor, e um **campo magnético alternado** externo agita essas nanopartículas, aquecendo as células.\n\nA pergunta: por que a temperatura sobe?",
        "O campo alternado muda de sentido muitas vezes por segundo; as nanopartículas magnéticas tentam se alinhar com ele e **giram**, ora num sentido, ora no outro. Esse movimento contra o meio ao redor dissipa energia como **calor por atrito**, aquecendo a célula. Resposta **B**.",
        {"A": "O texto diz que o aquecimento vem da agitação das nanopartículas, não de um campo absorvido pelo tumor.",
         "C": "As células do corpo não são magnéticas; a interação magnética é entre o campo e as nanopartículas.",
         "D": "Campo magnético não é calor; ele faz as partículas se moverem, e o movimento é que gera calor.",
         "E": "Num campo **alternado** não há aceleração num único sentido; o sentido se inverte o tempo todo."},
        "O que um campo que troca de sentido o tempo todo faz com um pequeno ímã? E o que o movimento gera?",
        recs(88),
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Campo magnético", "Magneto-hipertermia: nanopartículas em campo alternado"),
         cl(FIS, "Energia, trabalho e potência", "Forças conservativas e dissipativas", "Dissipação de energia por atrito em calor")],
        "**Objetivo:** explicar uma tecnologia médica com conceitos de magnetismo e energia.\n\n**O que facilita:** o texto fala em \"agitação\" das nanopartículas.\n\n**O que dificulta:** D soa correta para quem pensa que o campo \"leva\" calor."
        + nota(88, "pela física: o campo alternado faz as nanopartículas magnéticas girarem para acompanhar a inversão do campo, e o atrito com o meio dissipa energia como calor",
               "pelo texto: o aquecimento vem da \"agitação das nanopartículas\"; A, C e D atribuem o calor a outra causa e E contradiz o campo alternado; sobra B")
        + inep(88),
        "Relacione com o forno de indução (cooktop), em que um campo magnético alternado aquece a panela.",
        "A hipertermia magnética já é usada em alguns países em tratamentos experimentais de tumores cerebrais, associada a outras terapias.",
        recsp(88),
        fontes(88)),
    "89": mc(
        "O aquecimento por micro-ondas depende da interação com o **dipolo elétrico** da molécula. Gráfico: temperatura (°C) x tempo (s) para água, metanol, etanol, propanol e **n-hexano** sob micro-ondas. Todos começam perto de 28-30 °C; o propanol chega a cerca de 85 °C em 40 s, o etanol a cerca de 75 °C, o metanol a cerca de 64 °C e a água a cerca de 49 °C; o **n-hexano** fica praticamente em 30 °C o tempo todo.\n\nA pergunta: qual solvente tem taxa média de aquecimento mais próxima de zero entre 0 e 40 s?",
        "Taxa média = variação de temperatura ÷ tempo. A curva do **n-hexano** é praticamente horizontal: quase não esquenta. Faz sentido: o hexano (CH₃CH₂CH₂CH₂CH₂CH₃) é **apolar**, sem dipolo para interagir com as micro-ondas. Resposta **E**.",
        {"A": "A água sobe de cerca de 29 °C para cerca de 49 °C em 40 s: a taxa é de cerca de 0,5 °C/s, não zero.",
         "B": "O metanol sobe cerca de 35 °C em 40 s.",
         "C": "O etanol sobe cerca de 45 °C em 40 s.",
         "D": "O propanol é o que mais esquenta no intervalo."},
        "Procure a curva mais \"deitada\" do gráfico. Que molécula é essa, e ela tem dipolo?",
        recs(89),
        [cl(QUI, "Materiais, suas propriedades e usos", "Polaridade de moléculas", "Aquecimento por micro-ondas e dipolo elétrico"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Ferramentas básicas: gráficos e vetores", "Taxa média a partir de gráfico")],
        "**Objetivo:** ler um gráfico e calcular (ou estimar) uma taxa média.\n\n**O que facilita:** a curva do hexano é visivelmente plana.\n\n**O que dificulta:** quase nada; A atrai quem acha que a água, por ser comum, esquenta pouco."
        + nota(89) + inep(89),
        "Peça que a turma calcule a taxa média de cada solvente entre 0 e 40 s lendo o gráfico, e ordene pela polaridade.",
        "Laboratórios usam reatores de micro-ondas para acelerar sínteses químicas, escolhendo solventes polares que absorvem bem a radiação.",
        recsp(89),
        fontes(89)),
    "90": mc(
        "Apesar da grande diversidade biológica, a comunidade científica aceita a hipótese de uma **origem comum** da vida na Terra. Uma evidência é a existência de **processos biológicos comuns a todos os seres vivos** atuais.\n\nA pergunta: qual é um exemplo desse processo?",
        "Todos os seres vivos (bactérias, arqueias, fungos, plantas, animais) fazem **síntese proteica**: usam DNA/RNA, o mesmo código genético e ribossomos para fabricar proteínas. Isso indica um ancestral comum. Resposta **E**.",
        {"A": "Desenvolvimento embrionário só existe em organismos pluricelulares (animais e plantas), não em bactérias.",
         "B": "Muitos seres se reproduzem só assexuadamente (bactérias, por exemplo).",
         "C": "Muitos seres são anaeróbios e não fazem respiração aeróbica.",
         "D": "Excreção urinária é própria de alguns animais."},
        "Pense numa bactéria e num ser humano. Qual desses processos os dois fazem?",
        recs(90),
        [cl(BIO, "Moléculas, células e tecidos", "Síntese proteica", "Código genético universal como evidência de ancestralidade comum"),
         cl(BIO, "Origem e evolução da vida", "Hipóteses sobre a origem do Universo, da Terra e dos seres vivos", "Origem única da vida")],
        "**Objetivo:** reconhecer processos universais como evidência evolutiva.\n\n**O que facilita:** lembrar que bactérias também fazem proteínas.\n\n**O que dificulta:** C atrai quem esquece os anaeróbios."
        + nota(90, "pela universalidade: todos os seres vivos traduzem RNA em proteínas com o mesmo código genético",
               "eliminação: A, B, C e D faltam em algum grupo (unicelulares, assexuados, anaeróbios, não animais); sobra E")
        + inep(90),
        "Mostre a tabela do código genético e explique que o mesmo códon codifica o mesmo aminoácido em bactérias e humanos, o que permite a insulina humana ser produzida por bactérias.",
        "A produção de insulina humana em bactérias transgênicas só é possível porque o código genético é praticamente universal.",
        recsp(90),
        fontes(90)),
}

salvar(PROVA, F)
