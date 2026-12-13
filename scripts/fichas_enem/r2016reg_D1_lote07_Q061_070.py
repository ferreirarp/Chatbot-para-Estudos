#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 61 a 70 (Ciências da Natureza).

Resoluções publicadas registradas em r2016reg_D1_comum.py. Q62, Q65, Q67, Q68 e Q69, que antes ficaram sem resolução específica, ganharam link na 2ª rodada de buscas (registrado no comum). Contas da Q64, Q66 e Q68 conferidas em Python.
"""
from base import cl, mc, salvar
from r2016reg_D1_comum import BIO, FIS, QUI, PROVA, fontes, inep, nota, recs, recsp

ECO = "Ecologia e ciências ambientais"

F = {
    "61": mc(
        "Experimento num costão rochoso: uma área coberta com **tela** (peixes sem acesso) e outra **sem tela** (peixes com acesso livre), depois de 15 dias. Densidade (indivíduos/m²) e tamanho médio (cm), com tela → sem tela: **alga** 100 → 110 e 15 → 18 cm; **craca** 300 → 150 e 2 → 1,5 cm; **mexilhão** 380 → 200 e 3 → 6 cm; **ascídia** 55 → 58 e 4 → 3,8 cm.\n\nA pergunta: o que o pesquisador concluiu corretamente?",
        "Compare cada espécie com e sem peixes:\n\n- **Mexilhão:** com peixes, a densidade cai quase à metade (380 → 200) e o tamanho médio **dobra** (3 → 6 cm). Se sobram os grandes, os peixes comeram os **pequenos**.\n- **Craca:** a densidade cai, mas o tamanho médio também cai (2 → 1,5): os peixes comeram as **maiores**.\n- **Alga e ascídia:** quase não mudam.\n\nResposta **C**: os peixes controlam a densidade dos **mexilhões, predando especialmente animais pequenos**.",
        {"A": "A densidade das algas quase não muda (100 → 110); não há controle nem estímulo relevante.",
         "B": "Os peixes controlam as cracas, mas o tamanho médio diminuiu sem tela: eles comem as **maiores**, não as pequenas.",
         "D": "Algas e ascídias praticamente não mudam; não são as quatro espécies.",
         "E": "A densidade das ascídias não diminui com os peixes (55 → 58)."},
        "Se a média de tamanho de um grupo aumenta depois que alguns indivíduos são retirados, quais foram retirados: os grandes ou os pequenos?",
        recs(61),
        [cl(BIO, ECO, "Interações entre os seres vivos", "Predação seletiva por tamanho"),
         cl(BIO, ECO, "Dinâmica de populações", "Controle de espécies exóticas por predadores"),
         cl(BIO, "Origem e evolução da vida", "A biologia como ciência: história, métodos, técnicas e experimentação", "Experimento com área controle (tela)")],
        "**Objetivo:** interpretar uma tabela experimental com duas variáveis (densidade e tamanho).\n\n**O que facilita:** o mexilhão tem a mudança mais forte nos dois dados.\n\n**O que dificulta:** B é tentadora porque as cracas também diminuem; é preciso olhar o tamanho para ver que a predação foi nas maiores."
        + nota(61) + inep(61),
        "Peça que a turma refaça o raciocínio com uma \"população\" de alunos de alturas diferentes: retire os mais baixos e calcule a nova média.",
        "Espécies exóticas como o coral-sol se espalham pelo litoral brasileiro, e pesquisadores estudam predadores nativos como forma de controle.",
        recsp(61),
        fontes(61)),
    "62": mc(
        "Numa cadeia alimentar com **fitoplâncton, zooplâncton, moluscos, crustáceos e peixes**, o carbono passa da forma **inorgânica** (CO₂) para a forma **orgânica** (matéria dos seres vivos).\n\nA pergunta: em qual grupo ocorre essa transição?",
        "Quem transforma CO₂ (inorgânico) em glicose (orgânico) é quem faz **fotossíntese**: os produtores. Na cadeia, os produtores são o **fitoplâncton** (algas microscópicas). Os demais apenas comem matéria orgânica pronta. Resposta **A**.",
        {"B": "O zooplâncton é consumidor: come o fitoplâncton, já recebe carbono orgânico.",
         "C": "Moluscos são consumidores; não fazem fotossíntese.",
         "D": "Crustáceos são consumidores.",
         "E": "Peixes são consumidores; liberam CO₂ na respiração (o caminho inverso)."},
        "Quem, nessa cadeia, faz fotossíntese?",
        recs(62),
        [cl(BIO, ECO, "Ciclos biogeoquímicos", "Ciclo do carbono: fixação pelos produtores"),
         cl(BIO, ECO, "A comunidade biológica: teia alimentar, sucessão e comunidade clímax", "Fitoplâncton como produtor")],
        "**Objetivo:** reconhecer os produtores como responsáveis pela fixação do carbono.\n\n**O que facilita:** \"fito\" quer dizer planta.\n\n**O que dificulta:** B pode confundir quem não distingue fitoplâncton de zooplâncton."
        + nota(62, "pelo processo: a passagem de CO₂ a matéria orgânica é a fotossíntese, feita pelos produtores",
               "pela posição na cadeia: o fitoplâncton é o primeiro elo (base da cadeia), e todos os outros grupos são consumidores que recebem carbono já orgânico")
        + inep(62),
        "Mostre uma amostra de água de lago ao microscópio (ou imagens) e diferencie fitoplâncton e zooplâncton.",
        "Estima-se que o fitoplâncton marinho responda por cerca de metade da fotossíntese do planeta, o que torna o aquecimento dos oceanos uma ameaça também para o ciclo do carbono.",
        recsp(62),
        fontes(62)),
    "63": mc(
        "Um carro com velocidade constante precisa frear bruscamente. O movimento até parar tem duas etapas: (1) do instante em que o motorista vê o problema até acionar os freios (tempo de reação); (2) enquanto os freios agem com **desaceleração constante**.\n\nA pergunta: qual gráfico representa a **velocidade em função da distância** percorrida?\n\nAlternativas (gráficos): A) reta descendente desde o início; B) trecho horizontal seguido de **reta** descendente; C) curva descendente desde o início; D) trecho horizontal seguido de **curva** descendente, cada vez mais inclinada até v = 0; E) curva que sobe e depois desce.",
        "**Etapa 1:** sem frear, a velocidade não muda: trecho **horizontal**.\n\n**Etapa 2:** com desaceleração constante, pela equação de Torricelli, v² = v₀² − 2·a·d. A velocidade **não** cai em linha reta com a distância: v = √(v₀² − 2ad), uma curva que cai devagar no começo e cada vez mais rápido no final.\n\nGráfico: horizontal + curva descendente. Resposta **D**.",
        {"A": "Não tem o trecho de velocidade constante (tempo de reação) e usa reta.",
         "B": "Tem o trecho horizontal, mas a queda seria reta: isso vale para v × **tempo**, não v × distância.",
         "C": "Ignora a etapa de reação, em que a velocidade é constante.",
         "E": "A velocidade não aumenta em nenhum momento."},
        "Cuidado: o eixo horizontal é **distância**, não tempo. Que equação liga velocidade e distância no movimento com aceleração constante?",
        recs(63),
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Descrições do movimento e sua interpretação: quantificação do movimento e sua descrição matemática e gráfica", "Gráfico v × d na frenagem (Torricelli)"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Casos especiais de movimentos e suas regularidades observáveis", "Tempo de reação e distância de parada")],
        "**Objetivo:** construir um gráfico v × d a partir de MU seguido de MUV.\n\n**O que facilita:** a etapa de reação (trecho horizontal) elimina A, C e E.\n\n**O que dificulta:** é a armadilha principal: quem pensa no gráfico v × t marca **B**. Foi uma das questões mais difíceis da prova, segundo os dados do INEP."
        + nota(63) + inep(63),
        "Peça que a turma calcule v para várias distâncias com v₀ = 20 m/s e a = 5 m/s² e desenhe os pontos; a curva aparece sozinha.",
        "Campanhas de trânsito usam a distância de parada para mostrar o risco de usar o celular ao volante, que aumenta o tempo de reação.",
        recsp(63),
        fontes(63)),
    "64": mc(
        "Biocélulas microbiológicas: bactérias oxidam acetato e liberam elétrons para um eletrodo, gerando corrente. Semirreações de redução: 2 CO₂ + 7 H⁺ + 8 e⁻ → CH₃COO⁻ + 2 H₂O, **E°' = −0,3 V**; O₂ + 4 H⁺ + 4 e⁻ → 2 H₂O, **E°' = +0,8 V**.\n\nA pergunta: quantas biocélulas de acetato, no mínimo, ligadas em série, dão **4,4 V**?",
        "**1) ddp de uma célula:** quem tem maior potencial de redução (O₂, +0,8 V) é o cátodo; o acetato se oxida no ânodo. ΔE = E(cátodo) − E(ânodo) = 0,8 − (−0,3) = **1,1 V**.\n\n**2) Em série, as tensões somam:** 4,4 ÷ 1,1 = **4 células**. Resposta **B**.",
        {"A": "3 células dariam 3 × 1,1 = 3,3 V, menos que 4,4 V.",
         "C": "6 sai de 4,4 ÷ 0,8 = 5,5 → 6: usa só o potencial do oxigênio como se fosse a ddp da célula.",
         "D": "9 sai de 4,4 ÷ 0,5 = 8,8 → 9: faz 0,8 − 0,3, esquecendo que o potencial do acetato é negativo.",
         "E": "15 sai de 4,4 ÷ 0,3 ≈ 14,7 → 15: usa só o potencial do acetato."},
        "Calcule primeiro a ddp de UMA célula: maior potencial menos menor potencial (atenção ao sinal negativo).",
        recs(64),
        [cl(QUI, "Transformações Químicas e Energia", "Pilha", "Biocélula a combustível: ddp e associação em série"),
         cl(QUI, "Transformações Químicas e Energia", "Potenciais padrão de redução", "Cálculo de ΔE com potencial negativo")],
        "**Objetivo:** calcular a ddp de uma pilha e associar células em série.\n\n**O que facilita:** a conta final é uma divisão exata.\n\n**O que dificulta:** o sinal de −0,3 V. Quem faz 0,8 − 0,3 = 0,5 V chega a 8,8 e marca **D** (9)."
        + nota(64) + inep(64),
        "Monte pilhas de limão em série e meça a tensão com multímetro para mostrar que as ddps se somam.",
        "Células a combustível microbianas são pesquisadas para gerar energia a partir de esgoto, tratando a água ao mesmo tempo.",
        recsp(64),
        fontes(64)),
    "65": mc(
        "A formação de coágulos em veias e artérias causa doenças como varizes, infarto e AVC. A prevenção e o tratamento usam drogas **anticoagulantes**, e a indústria pesquisa **toxinas animais** com essa propriedade.\n\nA pergunta: considerando as adaptações aos hábitos alimentares, que animais são adequados para essa pesquisa?",
        "Animais que se alimentam de **sangue** precisam impedir que ele coagule enquanto se alimentam; por isso sua saliva tem substâncias **anticoagulantes**. Os **mosquitos hematófagos** são o exemplo da lista. Resposta **E**.",
        {"A": "Moluscos fitófagos comem plantas; não precisam de anticoagulante.",
         "B": "Moscas saprófagas comem matéria em decomposição.",
         "C": "Pássaros carnívoros engolem as presas; não sugam sangue.",
         "D": "Morcegos frugívoros comem frutos (os que têm anticoagulante são os hematófagos, não os frugívoros)."},
        "Qual desses animais precisa manter o sangue líquido enquanto se alimenta?",
        recs(65),
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Hematofagia e anticoagulantes na saliva"),
         cl(BIO, "Moléculas, células e tecidos", "Aplicações de biotecnologia na produção de alimentos, fármacos e componentes biológicos", "Toxinas animais como fonte de fármacos")],
        "**Objetivo:** relacionar hábito alimentar a uma adaptação bioquímica.\n\n**O que facilita:** a palavra \"hematófagos\" (hemato = sangue).\n\n**O que dificulta:** D atrai quem lembra que existem morcegos com anticoagulante, mas são os vampiros (hematófagos), não os frugívoros."
        + nota(65, "pela adaptação: quem se alimenta de sangue precisa evitar a coagulação, então produz anticoagulantes na saliva",
               "eliminação: A, B, C e D se alimentam de plantas, matéria morta, presas inteiras ou frutos, sem contato prolongado com sangue líquido; sobra E")
        + inep(65),
        "Conte como o captopril, remédio para pressão, foi desenvolvido a partir do veneno da jararaca, pesquisado no Brasil.",
        "O Instituto Butantan pesquisa moléculas da saliva de carrapatos com ação anticoagulante, seguindo a mesma lógica da questão.",
        recsp(65),
        fontes(65)),
    "66": mc(
        "Cronômetro com engrenagens: um motor de **18 RPM** gira o eixo da engrenagem A. Dentes: **A = 24, B = 72, C = 36, D = 108**. Pela figura, A engrena em B; B e C estão no mesmo eixo; C engrena em D; o ponteiro está no eixo de D.\n\nA pergunta: qual é a frequência do ponteiro, em RPM?",
        "**Engrenagens em contato** têm a mesma velocidade na borda: f × dentes é igual nas duas. **Mesmo eixo**: mesma frequência.\n\n1) A → B: 18 × 24 = f_B × 72 → **f_B = 6 RPM**.\n2) B e C no mesmo eixo: **f_C = 6 RPM**.\n3) C → D: 6 × 36 = f_D × 108 → **f_D = 2 RPM**.\n\nO ponteiro gira com D: **2 RPM**. Resposta **B**.",
        {"A": "Não identificamos erro comum que dê 1 RPM; o valor é metade do correto.",
         "C": "4 RPM = 18 × 24 ÷ 108: liga A diretamente a D, ignorando B e C.",
         "D": "81 RPM = 18 × 108 ÷ 24: liga A a D e ainda inverte a proporção.",
         "E": "162 RPM = 18 × (72/24) × (108/36): inverte as duas proporções, como se a engrenagem maior girasse mais rápido."},
        "Engrenagem grande movida por uma pequena gira mais rápido ou mais devagar? Quantas vezes, se tem o triplo de dentes?",
        recs(66),
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Casos especiais de movimentos e suas regularidades observáveis", "Transmissão de movimento circular por engrenagens"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Grandezas fundamentais da mecânica: tempo, espaço, velocidade e aceleração", "Frequência e velocidade linear na borda")],
        "**Objetivo:** aplicar as regras de transmissão por contato e por eixo.\n\n**O que facilita:** as razões são exatas (3 e 3).\n\n**O que dificulta:** inverter a proporção. Quem acha que a engrenagem maior gira mais rápido chega a **E** (162)."
        + nota(66) + inep(66),
        "Use as marchas de uma bicicleta: conte os dentes da coroa e da catraca e calcule quantas voltas a roda dá por pedalada.",
        "Relógios mecânicos, câmbios de carro e de bicicleta usam a mesma ideia de redução por engrenagens.",
        recsp(66),
        fontes(66)),
    "67": mc(
        "Platão, *Timeu*: a água, ao congelar, parece pedra ou terra; ao derreter e dispersar vira bafo e ar; o ar queimado vira fogo; o fogo se contrai e volta a ser ar; o ar comprimido vira nuvem, névoa e água; a água vira terra e pedra, num ciclo. Para a ciência moderna, os \"quatro elementos\" correspondem às fases sólida, líquida, gasosa e plasma, e as transições são efeitos de transformações microscópicas.\n\nA pergunta: excetuando o plasma, essas transformações microscópicas estão associadas a quê?",
        "Mudanças de estado físico (fusão, vaporização, condensação, solidificação) **não mudam as moléculas**: a água continua H₂O. Muda só a **organização e a distância** entre as partículas (mais organizadas no sólido, mais livres no gás). Resposta **D**: **mudança na estrutura espacial formada pelos constituintes**.",
        {"A": "Trocar átomos entre moléculas seria reação química, e mudança de estado é fenômeno físico.",
         "B": "Transmutação nuclear muda o elemento químico; não ocorre ao derreter gelo.",
         "C": "Prótons definem o elemento; redistribuí-los também mudaria os elementos.",
         "E": "A proporção de isótopos não muda nas mudanças de estado (salvo variações mínimas, irrelevantes aqui)."},
        "Quando o gelo derrete, a água deixa de ser H₂O? O que muda, então?",
        recs(67),
        [cl(QUI, "Materiais, suas propriedades e usos", "Mudanças de estado", "Modelo corpuscular das mudanças de estado"),
         cl(QUI, "Transformações Químicas", "Modelo corpuscular da matéria", "Fenômeno físico x químico")],
        "**Objetivo:** explicar mudanças de estado com o modelo de partículas.\n\n**O que facilita:** saber que mudança de estado não é reação química.\n\n**O que dificulta:** o texto filosófico longo pode distrair do que se pergunta."
        + nota(67, "pelo modelo de partículas: na mudança de estado as moléculas são as mesmas; muda o arranjo e a distância entre elas",
               "eliminação: A é reação química, B e C mudam o elemento, E muda a composição isotópica; nenhuma ocorre ao congelar ou evaporar água; sobra D")
        + inep(67),
        "Simule com a turma os três estados: alunos parados em fila (sólido), andando juntos (líquido) e espalhados correndo (gás).",
        "A ideia dos quatro elementos de Empédocles e Platão ainda aparece em signos e jogos, um bom gancho para discutir ciência e tradição.",
        recsp(67),
        fontes(67)),
    "68": mc(
        "Para cada litro de etanol produzido, geram-se cerca de **18 L de vinhaça**, usada na irrigação da cana. A vinhaça tem, em média, N = 357 mg/L, **P = 60 mg/L** e K = 2 034 mg/L.\n\nA pergunta: na produção de **27 000 L de etanol**, a quantidade total de **fósforo** na vinhaça, em kg, é mais próxima de quanto?",
        "**1) Volume de vinhaça:** 27 000 × 18 = 486 000 L.\n\n**2) Massa de fósforo:** 486 000 L × 60 mg/L = 29 160 000 mg.\n\n**3) Em kg:** 29 160 000 mg = 29 160 g = **29,16 kg ≈ 29 kg**. Resposta **B**.",
        {"A": "1,62 kg (mais perto de 1) = 27 000 × 60 mg: esquece de multiplicar pelos 18 L de vinhaça por litro de etanol.",
         "C": "60 é a concentração (mg/L), não a massa total.",
         "D": "≈ 173,5 kg: usa a concentração de **nitrogênio** (357 mg/L) em vez da de fósforo.",
         "E": "≈ 988,5 kg: usa a concentração de **potássio** (2 034 mg/L)."},
        "Primeiro descubra quantos litros de vinhaça são gerados. Depois multiplique pela concentração de P e converta mg em kg.",
        recs(68),
        [cl(QUI, "Água", "Concentração das soluções", "Concentração em mg/L e massa total de soluto"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química na agricultura e na saúde", "Vinhaça como fertilizante (fertirrigação)")],
        "**Objetivo:** usar concentração (mg/L) e proporção para calcular massa.\n\n**O que facilita:** contas diretas.\n\n**O que dificulta:** escolher o nutriente certo e converter mg em kg. Quem esquece o fator 18 chega a 1,62 kg e marca **A**."
        + nota(68, "em sequência: 27 000 × 18 = 486 000 L de vinhaça; × 60 mg/L = 29 160 000 mg = 29,16 kg",
               "por proporção: cada litro de etanol gera 18 × 60 = 1 080 mg = 1,08 g de fósforo; 27 000 × 1,08 g = 29 160 g ≈ 29 kg")
        + inep(68),
        "Discuta os benefícios (adubo, reaproveitamento) e riscos (contaminação do lençol freático) da vinhaça, citados no título do artigo-fonte.",
        "A vinhaça também é usada hoje para produzir biogás e biometano em usinas de cana, além da fertirrigação.",
        recsp(68),
        fontes(68)),
    "69": mc(
        "Estudo em campos de trigo (Nature Climate Change, 2014): níveis elevados de CO₂ na atmosfera **prejudicam a absorção de nitrato** pelas plantas. Assim, a qualidade nutricional dos alimentos pode cair com o aumento do CO₂ previsto para as próximas décadas.\n\nA pergunta: a qualidade do grão de trigo será alterada primariamente pela redução de quê?",
        "O **nitrato** é a principal fonte de **nitrogênio** para a planta. O nitrogênio é usado sobretudo para fazer **aminoácidos**, que formam as **proteínas**. Menos nitrato absorvido → menos proteínas no grão. Resposta **E**.",
        {"A": "Amido é carboidrato (C, H, O): não tem nitrogênio; com mais CO₂ a fotossíntese até pode aumentar.",
         "B": "Frutose também é carboidrato, sem nitrogênio.",
         "C": "Lipídeos (gorduras) são formados basicamente de C, H e O.",
         "D": "Celulose é carboidrato estrutural, sem nitrogênio."},
        "Que elemento o nitrato fornece à planta? Que tipo de molécula precisa desse elemento?",
        recs(69),
        [cl(BIO, ECO, "Ciclos biogeoquímicos", "Nitrato, nitrogênio e síntese de proteínas nas plantas"),
         cl(BIO, ECO, "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Aumento de CO₂ e qualidade nutricional dos alimentos")],
        "**Objetivo:** relacionar nutriente mineral à composição das biomoléculas.\n\n**O que facilita:** lembrar que proteína é a biomolécula com nitrogênio.\n\n**O que dificulta:** A atrai porque o trigo é rico em amido."
        + nota(69, "pela composição química: das opções, só as proteínas contêm nitrogênio, que vem do nitrato",
               "eliminação: amido, frutose, lipídeos e celulose são feitos de C, H e O e não dependem de nitrato; sobra E")
        + inep(69),
        "Monte uma tabela com os elementos de cada biomolécula (carboidratos, lipídeos, proteínas, ácidos nucleicos) e destaque onde entra o N.",
        "Estudos recentes confirmam que culturas como arroz e trigo cultivadas com mais CO₂ tendem a ter menos proteína, ferro e zinco.",
        recsp(69),
        fontes(69)),
    "70": mc(
        "Pesquisadores recuperaram DNA de ossos de **mamute** encontrados na Sibéria, com idade de cerca de 28 mil anos confirmada pela técnica do **carbono-14**.\n\nA pergunta: essa técnica de datação só é possível devido a quê?",
        "Enquanto vive, o organismo troca carbono com o ambiente e mantém a mesma proporção C-14/C-12 da atmosfera, que é **conhecida**. Ao morrer, para de repor carbono; o C-14 decai (meia-vida de cerca de 5 730 anos) e o C-12 não. Medindo quanto a proporção caiu, calcula-se o tempo desde a morte. Tudo depende de saber a **proporção atmosférica ao longo dos anos**. Resposta **A**.",
        {"B": "O C-12 é estável; não se decompõe.",
         "C": "Depois da morte não há fixação de carbono; o C-14 só diminui.",
         "D": "O C-12 não é emitido pelos tecidos; ele permanece.",
         "E": "O C-12 não se transforma em C-14; é o C-14 que decai (em nitrogênio-14)."},
        "O que acontece com o C-14 e com o C-12 depois que o organismo morre? Para comparar, você precisa conhecer qual proporção inicial?",
        recs(70),
        [cl(QUI, "Transformações Químicas e Energia", "Desintegração radioativa e radioisótopos", "Datação por carbono-14"),
         cl(BIO, "Origem e evolução da vida", "A biologia como ciência: história, métodos, técnicas e experimentação", "Datação de fósseis")],
        "**Objetivo:** entender o princípio da datação radiométrica.\n\n**O que facilita:** saber que o C-12 é estável (elimina B, D e E).\n\n**O que dificulta:** entre A e C, é preciso saber que após a morte não há incorporação. Foi uma das questões mais difíceis da prova, segundo os dados do INEP."
        + nota(70) + inep(70),
        "Simule o decaimento com moedas: a cada rodada, retire as que caírem \"cara\"; mostre que a quantidade cai pela metade a cada rodada (meia-vida).",
        "Curvas de calibração do carbono-14 são atualizadas periodicamente pela comunidade científica, porque a proporção atmosférica variou ao longo do tempo.",
        recsp(70),
        fontes(70)),
}

salvar(PROVA, F)
