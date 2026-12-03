#!/usr/bin/env python3
"""ENEM 2025, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 111 a 120."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2025/enem-dia-2-16-11-2025-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2025"
DES = "https://descomplica.com.br/gabarito-enem/questoes/2025/segundo-dia/{s}/"
APR = "https://aprovatotal.com.br/?p={p}"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2025/2dia/enem2025_2dia.pdf"
W = "https://pt.wikipedia.org/wiki/"

novo("objetivo_d2", "Resolução comentada do 2º dia do ENEM 2025 (Curso Objetivo, PDF)", OBJ, "comentario")
for n in (113, 115, 118):
    novo(f"pol{n}", f"Resolução da questão {n} (caderno azul, Poliedro)", POL.format(n=n), "comentario")
D = {
    111: "dar-destino-sustentavel-sobras-conforme-apresentado-na-etapa-4-ajuda-evitar",
    112: "esse-alimento-contribui-para-diminuir-carencia-associada-qual-doenca",
    115: "o-frasco-contendo-canfora-apresenta-formula-molecular",
    116: "selecao-adaptativa-nesses-ambientes-favorece-ocorrencia-de-especies",
}
for n, s in D.items():
    novo(f"des{n}", f"Questão {n} comentada (Descomplica)", DES.format(s=s), "comentario")
novo("des117", "Questão 117 comentada (Descomplica)", "https://descomplica.com.br/gabarito-enem/questoes/?p=15003", "comentario")
A = {113: 61290, 114: 61291, 118: 61370, 119: 61371}
for n, p in A.items():
    novo(f"apr{n}", f"Questão {n} resolvida, com correspondência entre cadernos (Aprova Total)", APR.format(p=p), "comentario")
novo("assaad114", "Questão da Mônica e das taças resolvida (Plataforma Assaad; nº 105 no caderno amarelo)", "https://plataformaassaad.com.br/questao-105-caderno-amarelo-enem-2025-dia-2/", "comentario")
novo("assaad120", "Questão do sensor de barreira resolvida (Plataforma Assaad; nº 118 no caderno amarelo)", "https://plataformaassaad.com.br/questao-118-caderno-amarelo-enem-2025-dia-2/", "comentario")
novo("mem117", "Resolução passo a passo da questão 117 (caderno azul)", "https://www.memorizevestibular.com/blog/questoes/enem-2025/dia-2-questao-117", "comentario")
novo("biodigestor", "Biodigestor anaeróbico", W + "Biodigestor_anaer%C3%B3bico", "wikipedia")
novo("biofertilizante", "Biofertilizante", W + "Biofertilizante", "wikipedia")
novo("biogas", "Biogás", W + "Biog%C3%A1s", "wikipedia")
novo("arroz_dourado", "Arroz-dourado", W + "Arroz-dourado", "wikipedia")
novo("cegueira_noturna", "Nictalopia (cegueira noturna)", W + "Cegueira_noturna", "wikipedia")
novo("def_vit_a", "Deficiência de vitamina A", W + "Defici%C3%AAncia_de_vitamina_A", "wikipedia")
novo("avitaminose", "Avitaminose", W + "Avitaminose", "wikipedia")
novo("osciloscopio", "Osciloscópio (tubo de raios catódicos com deflexão elétrica)", W + "Oscilosc%C3%B3pio", "wikipedia")
novo("crookes", "Tubo de Crookes", W + "Tubo_de_Crookes", "wikipedia")
novo("ressonancia", "Ressonância", W + "Resson%C3%A2ncia", "wikipedia")
novo("freq_ressonancia", "Frequência de ressonância", W + "Frequ%C3%AAncia_de_resson%C3%A2ncia", "wikipedia")
novo("canfora", "Cânfora", W + "C%C3%A2nfora", "wikipedia")
novo("endemismo", "Endemismo", W + "Esp%C3%A9cie_end%C3%AAmica", "wikipedia")
novo("hotspot", "Hotspot de biodiversidade", W + "Hotspot_de_biodiversidade", "wikipedia")
novo("le_chatelier", "Princípio de Le Châtelier", W + "Princ%C3%ADpio_de_Le_Ch%C3%A2telier", "wikipedia")
novo("equilibrio_quimico", "Equilíbrio químico", W + "Equil%C3%ADbrio_qu%C3%ADmico", "wikipedia")
novo("pressao", "Pressão", W + "Press%C3%A3o", "wikipedia")
novo("fem", "Força eletromotriz", W + "For%C3%A7a_eletromotriz", "wikipedia")
novo("gerador_tensao", "Gerador de tensão", W + "Gerador_de_tens%C3%A3o", "wikipedia")
novo("circuito_serie", "Circuito em série", W + "Liga%C3%A7%C3%A3o_s%C3%A9rie", "wikipedia")
novo("mru", "Movimento retilíneo uniforme", W + "Movimento_retil%C3%ADneo_uniforme", "wikipedia")
novo("rapidez", "Rapidez (velocidade escalar média)", W + "Rapidez", "wikipedia")

F = {
    "111": mc(
        "O esquema mostra um **biodigestor** em quatro etapas:\n1. esterco de gado e porcos e restos de comida são misturados com água;\n2. dentro do biodigestor, **bactérias** decompõem os resíduos e produzem gás metano e adubo;\n3. o **metano** é encanado para um gerador ou aquecedor;\n4. as **sobras** servem como **fertilizante**.\n\nA pergunta: usar as sobras como fertilizante (etapa 4) ajuda a evitar qual problema?",
        "Esterco e restos de comida são ricos em **nutrientes** (nitrogênio, fósforo). Se forem jogados em rios e lagos, esses nutrientes fazem **algas** se multiplicarem demais. As algas cobrem a superfície, bloqueiam a luz, morrem, e a decomposição delas consome o **oxigênio** da água: peixes morrem. Isso é a **eutrofização**. Usando as sobras no solo, os nutrientes vão para as plantas, e não para a água. Resposta **B**.",
        {"A": "Bioacumulação é o acúmulo de substâncias **não degradáveis** (metais pesados, alguns agrotóxicos). Esterco e restos de comida são biodegradáveis.",
         "C": "A camada de ozônio é destruída principalmente por CFCs; adubo orgânico não tem relação com isso.",
         "D": "Inversão térmica é um fenômeno atmosférico ligado ao relevo e ao clima; não depende do destino de resíduos.",
         "E": "Chuva ácida vem de óxidos de enxofre e nitrogênio lançados no ar, principalmente pela queima de combustíveis fósseis."},
        "Resíduo orgânico + corpo d'água = **excesso de nutrientes** = eutrofização. Guarde a sequência: nutrientes → algas → decomposição → falta de O₂.",
        [rec("eutrofizacao", "correta"), rec("biofertilizante", "dica"), rec("biodigestor", "analise"), rec("des111", "A", "Descomplica"), rec("objetivo_d2", "E", "Curso Objetivo")],
        [cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Eutrofização evitada pelo uso do biofertilizante"),
         cl(BIO, "Ecologia e ciências ambientais", "Tecnologias ambientais", "Biodigestor: biogás e biofertilizante a partir de dejetos")],
        "**Objetivo:** relacionar o destino adequado de resíduos orgânicos à prevenção de um impacto ambiental.\n\n**O que facilita:** o esquema mostra que as sobras viram fertilizante, ou seja, são ricas em nutrientes.\n\n**O que dificulta:** é preciso imaginar o cenário contrário (o que aconteceria sem a etapa 4); as alternativas trazem vários problemas ambientais conhecidos, e quem não faz essa inversão se perde.\n\n**Dados do INEP:** habilidade H9; difícil.",
        "Peça que os grupos desenhem o \"caminho do esterco\" em duas versões: com biodigestor e sem biodigestor (jogado no rio). Em cada etapa, anotem o que acontece com o nitrogênio, o carbono e o oxigênio da água.",
        "Biodigestores são usados em granjas de suínos e em projetos de agricultura familiar no semiárido. Além de evitar poluição, o biogás substitui o gás de cozinha e a lenha, e o metano queimado polui menos o clima do que o metano liberado direto no ar.",
        recp("biodigestor", "biofertilizante", "biogas", "eutrofizacao"),
        (DES.format(s=D[111]), OBJ)),
    "112": mc(
        "O **arroz dourado** é um arroz modificado por engenharia genética para produzir **betacaroteno**, substância que o corpo transforma em **vitamina A**. Ele foi criado para combater a doença causada pela falta dessa vitamina.\n\nA pergunta: que doença é essa?",
        "A vitamina A é necessária para formar os **pigmentos visuais** da retina, que permitem enxergar com pouca luz. Sem ela, um dos primeiros sinais é a dificuldade de ver no escuro: a **cegueira noturna** (nictalopia). Em casos graves, a falta de vitamina A pode levar à cegueira permanente. Resposta **D**.",
        {"A": "Hemofilia é uma doença **genética** de coagulação do sangue; não tem relação com vitaminas da dieta.",
         "B": "Escorbuto vem da falta de **vitamina C** (sangramento de gengivas, feridas que não cicatrizam).",
         "C": "Raquitismo vem da falta de **vitamina D** (e cálcio), afetando os ossos de crianças.",
         "E": "Anemia perniciosa está ligada à falta de **vitamina B12** (ou à dificuldade de absorvê-la)."},
        "Monte uma tabela rápida: **A → visão** (cegueira noturna); **B12 → sangue** (anemia perniciosa); **C → gengivas** (escorbuto); **D → ossos** (raquitismo).",
        [rec("cegueira_noturna", "correta"), rec("arroz_dourado", "dica"), rec("def_vit_a", "analise"), rec("avitaminose", "B"), rec("des112", "C", "Descomplica")],
        [cl(BIO, "Moléculas, células e tecidos", "Aplicações de biotecnologia na produção de alimentos, fármacos e componentes biológicos", "Arroz dourado: transgênico rico em betacaroteno"),
         cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Avitaminoses: falta de vitamina A e cegueira noturna")],
        "**Objetivo:** associar a deficiência de vitamina A à doença correspondente.\n\n**O que facilita:** as alternativas são todas doenças \"clássicas\" de avitaminose (menos a hemofilia).\n\n**O que dificulta:** é preciso ter decorado a relação vitamina–doença; o texto não dá pista sobre a visão.\n\n**Dados do INEP:** H19; difícil.",
        "Faça um jogo de cartas com a turma: vitaminas de um lado, doenças e alimentos-fonte do outro. Depois discuta o arroz dourado: é melhor modificar um alimento ou variar a dieta? Quais são os argumentos de cada lado?",
        "O arroz dourado foi aprovado para cultivo nas Filipinas em 2021, mas sofreu contestações na Justiça daquele país. O caso é um bom exemplo de debate entre segurança alimentar, biotecnologia e regulação de transgênicos.",
        recp("arroz_dourado", "def_vit_a", "cegueira_noturna"),
        (DES.format(s=D[112]), OBJ)),
    "113": mc(
        "O desenho mostra um **tubo de imagem** (como o das TVs antigas): o filamento A solta elétrons, que são acelerados até a tela. No caminho, passam pela região **B**, entre duas placas, onde há um **campo elétrico**. Na Figura 2, o elétron (carga negativa) entra **para a direita**, e as linhas do campo elétrico apontam **para cima**.\n\nA pergunta: em qual ponto da tela o feixe vai bater (1 em cima, 2 embaixo, 3 e 4 nos lados, 5 no centro)?",
        "A força elétrica numa carga é F = q·E.\n- Carga **positiva**: força no **mesmo sentido** do campo.\n- Carga **negativa** (elétron): força no sentido **contrário** ao campo.\n\nO campo aponta para cima, então o elétron é empurrado **para baixo**. Ele continua indo para a direita, mas desviado para baixo, e atinge o ponto **2**. Resposta **B**.",
        {"A": "O ponto 1 (em cima) seria atingido por uma carga **positiva**, ou se o campo apontasse para baixo.",
         "C": "Para desviar para os lados (3 ou 4), o campo teria de ser horizontal, perpendicular ao desenho das placas de cima e de baixo.",
         "D": "Mesmo erro do item C: as placas de B são horizontais, então o desvio só pode ser para cima ou para baixo.",
         "E": "O ponto 5 (centro) seria atingido se **não houvesse** campo na região B. Mas há campo, e o elétron tem carga."},
        "Para elétron, **inverta a seta do campo**: a força aponta para o lado oposto. Desenhe isso antes de olhar as alternativas.",
        [rec("osciloscopio", "correta"), rec("crookes", "dica"), rec("pol113", "analise", "Poliedro"), rec("apr113", "A", "Aprova Total")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Campo elétrico e potencial elétrico", "Força elétrica sobre o elétron: sentido oposto ao do campo"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Linhas de campo", "Leitura das linhas de campo entre placas paralelas")],
        "**Objetivo:** determinar o sentido da força elétrica sobre uma carga negativa num campo uniforme.\n\n**O que facilita:** a conta não é necessária; basta o sentido.\n\n**O que dificulta:** relacionar a Figura 2 (vista de lado) com os pontos da tela da Figura 1, e lembrar que o elétron vai contra o campo. Foi uma das mais difíceis da prova.\n\n**Dados do INEP:** H20; dificílima.",
        "Desenhe na lousa o mesmo campo e peça que metade da turma \"lance\" um próton e a outra metade um elétron: cada grupo aponta o ponto da tela atingido. Depois, mostre que nos tubos de TV havia dois pares de placas (ou bobinas), um para cima/baixo e outro para os lados.",
        "As TVs de tubo saíram de linha, mas o princípio do desvio de elétrons por campos continua em uso em microscópios eletrônicos e em aceleradores de partículas, como o Sirius, em Campinas.",
        recp("osciloscopio", "crookes"),
        (POL.format(n=113), APR.format(p=61290))),
    "114": mc(
        "Na tirinha, a **Mônica** grita e as **taças de cristal se quebram**. O texto avisa que isso não acontece por causa da **intensidade** (do volume) da voz, ao contrário do que a tirinha sugere, mas por outra característica do som.\n\nA pergunta: qual fenômeno quebra as taças e qual característica da voz está envolvida?",
        "Toda taça tem uma **frequência natural** de vibração (é o som que ela faz quando você bate com a colher). Se a voz tiver **exatamente essa frequência**, a taça recebe energia a cada vibração e passa a vibrar cada vez mais forte, até trincar. Esse fenômeno é a **ressonância**, e a característica da voz que importa é a **frequência** (a altura do som: grave ou agudo). Resposta **B**.",
        {"A": "Reflexão é o som batendo e voltando (eco); não transfere energia acumulada para a taça.",
         "C": "Interferência é a soma de ondas que se encontram; e a velocidade do som no ar é praticamente a mesma para qualquer voz.",
         "D": "Acerta o fenômeno, mas timbre é o que diferencia a voz da Mônica da do Cebolinha cantando a mesma nota. Para a ressonância, o que importa é a frequência.",
         "E": "Amplitude está ligada à intensidade (volume), justamente o que o texto diz **não** ser a causa."},
        "**Ressonância** sempre vem acompanhada de **frequência igual** à frequência natural do objeto. Altura do som = frequência; volume = amplitude; timbre = \"assinatura\" da voz.",
        [rec("ressonancia", "correta"), rec("freq_ressonancia", "dica"), rec("assaad114", "D", "Plataforma Assaad"), rec("apr114", "analise", "Aprova Total")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Ressonância: quebra de taça pela voz"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Período, frequência, ciclo", "Qualidades do som: altura (frequência), intensidade e timbre")],
        "**Objetivo:** identificar a ressonância e a grandeza da onda que a provoca.\n\n**O que facilita:** o texto já descarta a intensidade.\n\n**O que dificulta:** D (ressonância e timbre) é uma armadilha forte para quem confunde as qualidades do som.\n\n**Dados do INEP:** H1; dificuldade mediana.",
        "Passe o dedo molhado na borda de uma taça para ela \"cantar\" e mostre que a nota depende de quanta água há dentro. Depois mostre vídeos (há vários de cientistas) de taças quebrando com som na frequência certa. Complete com um quadro das três qualidades do som.",
        "A ressonância também é um problema de engenharia: pontes e prédios são projetados para que ventos, passos ou terremotos não coincidam com suas frequências naturais. O caso da ponte de Tacoma (EUA, 1940) é o exemplo mais citado em livros.",
        recp("ressonancia", "freq_ressonancia"),
        ("https://plataformaassaad.com.br/questao-105-caderno-amarelo-enem-2025-dia-2/", APR.format(p=61291))),
    "115": mc(
        "O professor mostra a molécula do **borneol**, um **álcool secundário**, e explica que, ao ser **oxidado**, ele vira **cânfora**, uma **cetona**. Os frascos estão identificados só pela fórmula molecular.\n\nA pergunta: qual é a fórmula da cânfora?",
        "**1. Fórmula do borneol:** contando na figura, há 10 carbonos (7 no esqueleto com duas pontes + 3 metilas) e um grupo OH. Ele é **C₁₀H₁₈O**.\n\n**2. O que a oxidação faz:** um álcool secundário vira cetona perdendo **2 hidrogênios** (o H do OH e o H do carbono que tem o OH): C–OH vira C=O.\n\n**3. Cânfora:** C₁₀H₁₈O − 2 H = **C₁₀H₁₆O**. Resposta **C**.",
        {"A": "C₉H₁₆O tem um carbono a menos. A oxidação de álcool a cetona não retira carbono.",
         "B": "C₉H₁₇O tem número ímpar de hidrogênios e um carbono a menos; não é uma molécula estável comum.",
         "D": "C₁₀H₁₆O₂ ganharia um oxigênio, como se tivesse virado ácido. Cetona continua com **um** oxigênio.",
         "E": "C₁₀H₁₈O₂ manteria todos os hidrogênios e ainda ganharia oxigênio; não corresponde à transformação em cetona."},
        "Álcool secundário → cetona: **mesmos C e O, 2 H a menos**. Não é preciso desenhar a cânfora; basta ajustar a fórmula do borneol.",
        [rec("canfora", "correta"), rec("pol115", "analise", "Poliedro"), rec("des115", "D", "Descomplica")],
        [cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Oxidação de álcool secundário a cetona (borneol → cânfora)"),
         cl(QUI, "Representação das transformações químicas", "Fórmulas químicas", "Fórmula molecular a partir de fórmula estrutural")],
        "**Objetivo:** prever a fórmula molecular do produto de uma oxidação orgânica.\n\n**O que facilita:** as alternativas diferem bastante entre si.\n\n**O que dificulta:** contar átomos numa estrutura tridimensional com pontes e lembrar que a oxidação de álcool secundário tira 2 H (não acrescenta O).\n\n**Dados do INEP:** H24; difícil.",
        "Treine a contagem de hidrogênios em fórmulas de traço: cada vértice é um carbono e completa 4 ligações com H. Depois mostre a sequência de oxidação: álcool primário → aldeído → ácido; álcool secundário → cetona; álcool terciário não oxida facilmente.",
        "O artigo citado no enunciado propõe oxidar o borneol com **água sanitária**, um reagente barato e menos tóxico que os tradicionais. É um exemplo de **química verde**, que busca reações com menos resíduos perigosos.",
        recp("canfora"),
        (POL.format(n=115), DES.format(s=D[115]))),
    "116": mc(
        "As **cangas** são ambientes formados sobre rochas ricas em **ferro**: até 90% de óxidos de ferro, solos **muito ácidos, rasos e pouco férteis**, e superfície que chega a quase **70 °C**. Mesmo assim, abrigam muitas espécies com **distribuição restrita**.\n\nA pergunta: a seleção natural nesses ambientes favorece que tipo de espécie?",
        "Em condições tão extremas e particulares, só sobrevivem organismos com **adaptações muito específicas**. Como as cangas ficam isoladas umas das outras (são \"ilhas de ferro\"), essas espécies evoluem ali e **só existem ali**. Espécies que vivem apenas numa região são chamadas **endêmicas**. O próprio texto dá a pista: \"distribuição restrita\". Resposta **C**.",
        {"A": "Exóticas são espécies **trazidas de fora**. O texto fala de seleção adaptativa no próprio ambiente.",
         "B": "Migratórias se deslocam por grandes distâncias, o oposto de \"distribuição restrita\".",
         "D": "\"Dominante\" descreve o papel de uma espécie na comunidade (a mais abundante), não onde ela ocorre.",
         "E": "Generalistas toleram muitos tipos de ambiente. Ambientes extremos favorecem **especialistas**."},
        "Ambiente **extremo e isolado** + \"distribuição restrita\" = espécies **endêmicas** (especialistas que só existem ali).",
        [rec("endemismo", "correta"), rec("hotspot", "dica"), rec("des116", "analise", "Descomplica"), rec("objetivo_d2", "E", "Curso Objetivo")],
        [cl(BIO, "Origem e evolução da vida", "A teoria evolutiva de Charles Darwin", "Seleção natural em ambiente extremo favorece especialistas"),
         cl(BIO, "Ecologia e ciências ambientais", "Biogeografia", "Endemismo nas cangas ferruginosas")],
        "**Objetivo:** relacionar condições ambientais extremas e isoladas ao surgimento de espécies endêmicas.\n\n**O que facilita:** a expressão \"distribuição restrita\" no texto.\n\n**O que dificulta:** o conceito de endemismo pode ser confundido com o de espécie dominante ou exótica; o vocabulário de ecologia pesa.\n\n**Dados do INEP:** H28; difícil.",
        "Mostre um mapa das cangas de Carajás (PA) e do Quadrilátero Ferrífero (MG) sobre o mapa da mineração de ferro. Pergunte: o que acontece com uma espécie endêmica se a única canga onde ela vive vira mina? Discuta compensação ambiental.",
        "As cangas estão justamente sobre grandes jazidas de ferro. Por isso, a conservação de plantas endêmicas dessas áreas é um ponto de conflito no licenciamento de minas em Minas Gerais e no Pará.",
        recp("endemismo", "hotspot"),
        (DES.format(s=D[116]), OBJ)),
    "117": mc(
        "Para obter titânio puro, o minério com TiO₂ reage com cloro:\n\nTiO₂ (s) + 2 Cl₂ (g) ⇌ TiCl₄ (g) + O₂ (g)   ΔH = +175 kJ/mol\n\nA pergunta: depois do equilíbrio, como favorecer a formação de **TiCl₄**?",
        "Use o **princípio de Le Châtelier**: o equilíbrio se desloca para \"compensar\" a mudança feita.\n- **Aumentar Cl₂** (um reagente): o sistema consome o excesso reagindo mais, e forma **mais TiCl₄**. ✔\n\nConfira as outras mudanças:\n- pressão total: há **2 mols de gás** de cada lado (2 Cl₂ → TiCl₄ + O₂), então a pressão não desloca;\n- temperatura: a reação direta é **endotérmica** (ΔH > 0); **diminuir** a temperatura favorece o lado inverso;\n- O₂ é produto: aumentá-lo desloca para a **esquerda**;\n- TiO₂ é **sólido**: sua quantidade não entra na constante de equilíbrio.\n\nResposta **D**.",
        {"A": "Os dois lados têm 2 mols de gás; mudar a pressão total não favorece nenhum sentido.",
         "B": "Com ΔH positivo, a reação direta absorve calor. Esfriar favorece a reação **inversa**; o certo seria aquecer.",
         "C": "O₂ é **produto**. Aumentá-lo desloca o equilíbrio para os reagentes, diminuindo o TiCl₄.",
         "E": "Sólidos não alteram o equilíbrio: a \"concentração\" de um sólido é constante."},
        "Antes de aplicar Le Châtelier, faça três checagens: **estado físico** (sólido não conta), **mols de gás** de cada lado (para pressão) e **sinal do ΔH** (para temperatura).",
        [rec("le_chatelier", "correta"), rec("equilibrio_quimico", "E"), rec("mem117", "analise", "Memorize Vestibular"), rec("des117", "A", "Descomplica")],
        [cl(QUI, "Transformação Química e Equilíbrio", "Fatores que alteram o sistema em equilíbrio", "Le Châtelier: concentração, pressão, temperatura e sólidos na cloração do TiO₂"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Mineração e Metalurgia", "Cloração do minério de titânio")],
        "**Objetivo:** prever o deslocamento de um equilíbrio heterogêneo sob diferentes perturbações.\n\n**O que facilita:** é um tema clássico, com alternativas que testam cada fator.\n\n**O que dificulta:** três detalhes simultâneos: o TiO₂ é sólido, o número de mols gasosos é igual nos dois lados e a reação é endotérmica. Quem esquece qualquer um deles erra (A, B ou E). Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H21; dificílima.",
        "Monte uma tabela com cinco linhas (as alternativas) e três colunas: \"o que muda\", \"para onde desloca\", \"por quê\". Os alunos preenchem em dupla. Depois troquem a reação por outra com número diferente de mols gasosos (como a síntese da amônia) e repitam.",
        "O dióxido de titânio é o pigmento branco mais usado em tintas, papéis e protetores solares. O titânio metálico é usado em próteses e implantes dentários por ser leve, resistente e bem tolerado pelo corpo.",
        recp("le_chatelier", "equilibrio_quimico"),
        ("https://www.memorizevestibular.com/blog/questoes/enem-2025/dia-2-questao-117", "https://descomplica.com.br/gabarito-enem/questoes/?p=15003")),
    "118": mc(
        "A laje de um depósito tem **50 m²** e aguenta pressão de até **10⁴ Pa**. O produto a ser empilhado tem densidade de **1 250 kg/m³**; use g = 10 m/s².\n\nA pergunta: qual a altura máxima da pilha?",
        "A pressão que uma pilha uniforme faz na base depende só da **densidade**, da **gravidade** e da **altura**, como numa coluna de líquido: p = d · g · h.\n\n10⁴ = 1 250 × 10 × h → h = 10 000 ÷ 12 500 = **0,80 m**. Resposta **C**.\n\nPor que a área não entra? Uma pilha com o dobro da área pesa o dobro, mas espalha o peso no dobro da área: a pressão fica igual.",
        {"A": "0,16 m sai de dividir 10⁴ por 1 250 × 50: usa a **área** no lugar da gravidade. A área não entra no cálculo da pressão da pilha.",
         "B": "0,50 m não sai da relação p = d·g·h com esses dados; confira as contas substituindo os valores na fórmula.",
         "D": "1,60 m é o dobro do correto; acontece quando se esquece um fator na divisão.",
         "E": "8,00 m é dez vezes o correto: resultado de esquecer a gravidade (g = 10) no cálculo."},
        "Pilha, coluna de líquido ou de areia: **p = d·g·h**. A área da base só importa para saber o peso total, não a pressão.",
        [rec("pressao", "correta"), rec("pol118", "analise", "Poliedro"), rec("apr118", "dica", "Aprova Total")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Princípios de Pascal, Arquimedes e Stevin: condições de flutuação, relação entre diferença de nível e pressão hidrostática", "Pressão de uma coluna: p = d·g·h aplicada a uma pilha de produto"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Sistema Internacional de Unidades", "Pascal, densidade em kg/m³")],
        "**Objetivo:** calcular a altura máxima de uma coluna a partir da pressão suportada e da densidade.\n\n**O que facilita:** os números são redondos.\n\n**O que dificulta:** a área de 50 m² é um dado que não precisa ser usado; muitos alunos tentam encaixá-lo nas contas. Também é preciso perceber que p = d·g·h vale para sólidos empilhados, não só para líquidos.\n\n**Dados do INEP:** H18; dificílima.",
        "Mostre dois blocos iguais lado a lado e um sobre o outro: qual pressiona mais o chão? Depois derive p = d·g·h a partir de p = F/A, com F = m·g e m = d·V = d·A·h, cancelando a área com a turma.",
        "Normas de construção limitam a carga das lajes por metro quadrado. Empilhar estoques acima do previsto é causa de rachaduras e desabamentos em depósitos e mezaninos.",
        recp("pressao"),
        (POL.format(n=118), APR.format(p=61370))),
    "119": mc(
        "Uma bomba-d'água funciona com **100 V** (aceita de 95 V a 105 V). O eletrotécnico vai usar placas solares iguais. Cada placa:\n- funciona com **34 V** e **7,5 A**;\n- tem **40 V** em circuito aberto (essa é a força eletromotriz, ε).\n\nA placa é um gerador **não ideal** (tem resistência interna r). Ele usa o **menor número de placas** possível e desenha todas como um único gerador.\n\nA pergunta: qual diagrama mostra esse gerador equivalente?",
        "**1. Resistência interna de uma placa:** U = ε − r·i → 34 = 40 − r·7,5 → r = 6 ÷ 7,5 = **0,8 Ω**.\n\n**2. Quantas placas?** Em funcionamento, cada placa dá 34 V. Ligadas em **série**, as tensões somam: 2 placas = 68 V (pouco); **3 placas = 102 V** (dentro de 95–105 V). São 3 placas.\n\n**3. Gerador equivalente (3 em série):** ε = 3 × 40 = **120 V**; r = 3 × 0,8 = **2,4 Ω**.\n\nO diagrama mostra a **força eletromotriz** (tensão em aberto) e a resistência interna: **120 V e 2,4 Ω**. Resposta **B**.",
        {"A": "136 V e 3,2 Ω correspondem a **4** placas (4 × 34 = 136 V em funcionamento), que passariam de 105 V e não é o menor número.",
         "C": "5,3 Ω vem de calcular r = 40 ÷ 7,5, tratando a fem inteira como queda interna. A resistência certa usa só a diferença 40 − 34.",
         "D": "102 V é a tensão **nos terminais** com a bomba funcionando, não a força eletromotriz. O diagrama de gerador não ideal traz a fem (120 V).",
         "E": "Junta os dois erros: usa a tensão de funcionamento como fem e a resistência calculada de forma errada."},
        "Gerador real: **U = ε − r·i**. Em série, **fem e resistências somam**. No símbolo do gerador vai a **fem**, não a tensão de trabalho.",
        [rec("fem", "correta"), rec("gerador_tensao", "dica"), rec("circuito_serie", "A"), rec("apr119", "analise", "Aprova Total")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Associação de geradores não ideais em série"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Relações entre grandezas elétricas: tensão, corrente, potência e energia", "Equação do gerador U = ε − r·i")],
        "**Objetivo:** modelar placas fotovoltaicas como geradores reais e associá-las em série para atender uma carga.\n\n**O que facilita:** os números fecham bem (r = 0,8 Ω; 3 placas = 102 V).\n\n**O que dificulta:** são várias etapas, e a última exige distinguir **fem** de **tensão nos terminais**: D (102 V) é muito tentadora. Pelos dados divulgados pelo INEP, ficou entre as mais difíceis da prova.\n\n**Dados do INEP:** H2; nível \"impossível\" (o mais alto da escala do INEP).",
        "Leve uma pilha usada e um multímetro: meça a tensão em aberto e depois com uma lâmpada ligada. A diferença mostra a resistência interna na prática. Em seguida, monte associações em série de pilhas e compare a soma das tensões.",
        "Sistemas fotovoltaicos isolados (fora da rede) são usados para bombear água em comunidades rurais do semiárido. Saber dimensionar quantas placas ligar em série é parte do trabalho dos técnicos em energia solar, profissão que cresceu muito no Brasil.",
        recp("fem", "gerador_tensao", "circuito_serie"),
        (APR.format(p=61371),)),
    "120": mc(
        "Um alarme tem um **feixe** de diâmetro **d = 15 cm** entre transmissor e receptor. O **tempo de resposta** é o tempo que o corpo do invasor leva para **atravessar o feixe completamente**. A parte mais fina do corpo (de perfil) tem **20 cm**. A figura mostra cinco movimentos possíveis, de **0,5 m/s** (subindo o muro) a **5,0 m/s** (correndo).\n\nA pergunta: qual o menor tempo de resposta que garante detectar um invasor?",
        "**1. Distância percorrida para atravessar o feixe inteiro:** a frente do corpo entra no feixe e só sai quando as costas passam pelo outro lado: 15 cm + 20 cm = **35 cm = 0,35 m**.\n\n**2. Pior caso:** o invasor **mais rápido** (5,0 m/s) passa no menor tempo. Se o alarme detecta esse, detecta todos.\n\n**3. Tempo:** t = 0,35 ÷ 5,0 = 0,07 s = **70 ms**. Resposta **B**.",
        {"A": "30 ms vem de usar só o diâmetro do feixe (0,15 m ÷ 5 m/s), esquecendo a espessura do corpo.",
         "C": "300 ms vem de usar só o feixe (0,15 m) com a velocidade **mais lenta** (0,5 m/s).",
         "D": "400 ms usa só a espessura do corpo (0,20 m) com a velocidade mais lenta.",
         "E": "700 ms usa a distância certa (0,35 m), mas a velocidade mais **lenta**. Um alarme ajustado assim não perceberia quem passa correndo."},
        "Para um objeto **atravessar completamente** uma região, ele percorre **o tamanho da região + o próprio tamanho**. E para \"garantir\" a detecção, pense no **caso mais rápido**.",
        [rec("mru", "correta"), rec("rapidez", "dica"), rec("assaad120", "analise", "Plataforma Assaad")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Grandezas fundamentais da mecânica: tempo, espaço, velocidade e aceleração", "Tempo de travessia: (tamanho do feixe + tamanho do corpo) ÷ velocidade"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Casos especiais de movimentos e suas regularidades observáveis", "Movimento uniforme e escolha do pior caso")],
        "**Objetivo:** calcular um intervalo de tempo em movimento uniforme considerando o comprimento do corpo e escolher o caso crítico.\n\n**O que facilita:** a conta final é simples.\n\n**O que dificulta:** dois raciocínios pouco usuais: somar o tamanho do corpo ao do feixe (como no problema do trem atravessando a ponte) e perceber que o tempo **mínimo** vem da velocidade **máxima**. Segundo o INEP, foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H6; nível \"impossível\" (o mais alto da escala do INEP).",
        "Faça a analogia com o trem que atravessa uma ponte: o trem precisa percorrer ponte + o próprio comprimento. Depois proponha que os alunos cronometrem colegas passando por uma faixa de papel no chão em ritmos diferentes.",
        "Sensores de barreira infravermelha são usados em portões automáticos, elevadores e esteiras industriais. Ajustar o tempo de resposta é um equilíbrio entre não deixar passar nada e não disparar com folhas, insetos ou chuva.",
        recp("mru", "rapidez"),
        ("https://plataformaassaad.com.br/questao-118-caderno-amarelo-enem-2025-dia-2/",)),
}

salvar(PROVA, F)
