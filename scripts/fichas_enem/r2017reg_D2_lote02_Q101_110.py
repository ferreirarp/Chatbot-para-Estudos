#!/usr/bin/env python3
"""ENEM 2017, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 101 a 110."""
from base import cl, mc, rec, recp, salvar
from r2017reg_D2_comum import BIO, FIS, QUI, PROVA, ass, chaves, desc, fontes, inep, link

AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"
D = "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/"

# Resoluções vistas nas buscas desta sessão (endereços copiados dos resultados)
desc(101, D + "figura-mostra-como-e-emissao-de-radiacao-eletromagnetica-para-cinco-tipos-de-lampada-haleto-met/")
ass(101, "https://plataformaassaad.com.br/questao-101-caderno-azul-do-enem-2017-dia-2/")
link(101, "ag101", "ENEM 2017: espectro de emissão das lâmpadas (Projeto Agatha)",
     AG + "fisica/ondulatoria-1/12-enem-2017-a-figura-mostra-como-e-a-emissao-de-radiacao-eletromagnetica-para-cinco-tipos-de-lampada-haleto.php")
desc(102, D + "particulas-microscopicas-existentes-na-atmosfera-funcionam-como-nucleos-de-condensacao-de-vapor-de/")
ass(102, "https://plataformaassaad.com.br/?p=16067")
link(102, "ag102", "ENEM 2017: núcleos de condensação e interação íon-dipolo (Projeto Agatha)",
     AG + "quimica/ligacoes-quimicas/02-enem-2017-particulas-microscopicas-existentes-na-atmosfera-funcionam-como-nucleos-de-condensacao-de-vapor-de.php")
desc(103, D + "em-uma-linha-de-transmissao-de-informacoes-por-fibra-optica-quando-um-sinal-diminui-sua-para-valor/")
link(103, "ag103", "ENEM 2017: perda de sinal em fibra óptica (Projeto Agatha)",
     AG + "fisica/ondulatoria-1/15-enem-2017-em-uma-linha-de-transmissao-de-informacoes-por-fibra-optica-quando-um-sinal-diminui-sua-intensidade.php")
desc(104, D + "tecnica-carbono-14-permite-datacao-de-fosseis-pela-medicao-dos-valores-de-emissao-beta-desse/")
ass(104, "https://plataformaassaad.com.br/?p=16069")
link(104, "ag104", "ENEM 2017: datação por carbono-14 (Projeto Agatha)",
     AG + "quimica/radiotividade/01-enem-2017-a-tecnica-do-carbono-14-a-datacao-de-fosseis-pela-mediacao-dos-valores-de-emicao-beta-desse-isotopo.php")
desc(105, D + "figura-mostra-o-funcionamento-de-uma-estacao-hibrida-de-geracao-de-eletricidade-movida-energia-e/")
link(105, "ag105", "ENEM 2017: estação híbrida eólica e biogás (Projeto Agatha)",
     AG + "fisica/energia-e-trabalho/06-enem-2017-a-figura-mostra-o-funcionamento-de-uma-estacao-hibrida-de-geracao-de-eletricidade-movida-a-energia.php")
desc(106, D + "na-idade-media-para-elaborar-preparadas-partir-de-plantas-produtoras-de-oleos-essenciais-cole/")
link(106, "pz106", "ENEM 2017: coleta de plantas e óleos essenciais (Profez)",
     "https://profez.com.br/questoes-enem/2017/biologia/na-idade-media-para-elaborar-preparados-a-partir-de-plantas-produtoras-de-oleos-essenciais-as-2")
desc(107, D + "epilacao-laser-popularmente-conhecida-como-depilacao-laser-consiste-na-aplicacao-de-uma-font/")
ass(107, "https://plataformaassaad.com.br/questao-107-caderno-azul-do-enem-2017-dia-2/")
link(107, "ag107", "ENEM 2017: epilação a laser e absorção da melanina (Projeto Agatha)",
     AG + "fisica/ondulatoria-1/13-enem-2017-a-epilacao-a-laser-popularmente-conhecida-como-depilacao-a-laser-consiste-na-aplicacao-de-uma-fonte.php")
desc(108, D + "o-brinquedo-pula-pula-cama-elastica-e-composto-por-uma-lona-circular-flexivel-horizontal-presa-por-2/")
link(108, "ag108", "ENEM 2017: energia cinética no pula-pula (Projeto Agatha)",
     AG + "fisica/energia-e-trabalho/07-enem-2017-o-brinquedo-pula-pula-cama-elastica-e-composto-por-uma-lona-circular-flexivel-horizontal-presa-por.php")
desc(109, D + "o-fenomeno-da-piracema-subida-rio-e-um-importante-mecanismo-que-influencia-reproducao-de-algu/")
link(109, "bv109", "ENEM 2017: piracema, resolução (Blog do Vestibular)",
     "https://www.blogdovestibular.com/questoes/enem-2017-piracema-resolucao.html")
link(109, "ag109", "ENEM 2017: piracema e barragens (Projeto Agatha)",
     AG + "biologia/ecologia-3/03-enem-2017-o-fenomeno-da-piracema-subida-do-rio-e-um-importante-mecanismo-que-influencia-a-reproducao-de.php")
desc(110, D + "fusivel-e-um-dispositivo-de-protecao-contra-sobrecorrente-em-circuitos-quando-corrente-que-passa/")
ass(110, "https://plataformaassaad.com.br/questao-110-caderno-azul-do-enem-2017-dia-2/")
link(110, "ag110", "ENEM 2017: fusível e tensão máxima do circuito (Projeto Agatha)",
     AG + "fisica/eletricidade-1/19-enem-2017-fusivel-e-um-dispositivo-de-protecao-contra-sobrecorrente-em-circuitos-quando-a-corrente-que-passa.php")

FONTE = "**Fonte:** resoluções publicadas desta questão (ver recursos) concordam com o gabarito oficial; a resposta foi refeita aqui antes de gravar."

F = {
    "101": mc(
        "A figura mostra o **espectro de emissão** de cinco lâmpadas (haleto metálico, tungstênio, mercúrio, xênon e LED), de 200 a 900 nm, dividido em **UV**, **visível** e **IV** (infravermelho), junto com a sensibilidade do olho.\n\nUm arquiteto quer uma lâmpada que **ilumine bem** sem **aquecer** o ambiente.\n\nA pergunta: qual lâmpada escolher?",
        "Iluminar bem = emitir no **visível**, onde o olho é sensível. Não aquecer = emitir pouco no **infravermelho**, a radiação que associamos ao calor.\n\n- Tungstênio: a emissão cresce para o IV (a maior parte da energia vira calor);\n- Xênon: picos fortes entre 800 e 900 nm (IV);\n- Haleto metálico e mercúrio: picos no UV;\n- **LED**: emissão quase toda entre ~400 e ~750 nm, sem UV nem IV relevantes.\n\nResposta **E**.",
        {"A": "O haleto metálico emite no visível, mas tem picos no **ultravioleta** (perto de 350–400 nm), que não iluminam e são energia desperdiçada.",
         "B": "A lâmpada de tungstênio (incandescente) emite a maior parte da energia no **infravermelho**: aquece muito.",
         "C": "O mercúrio tem picos fortes no **ultravioleta** (perto de 360 nm) e emite pouco perto do máximo de sensibilidade do olho.",
         "D": "O xênon tem picos intensos no **infravermelho** (entre 800 e 900 nm): aqueceria o ambiente."},
        "Procure a curva cinza que fica **inteira** dentro da faixa do visível, sem área no IV (calor).",
        [rec("d17_101", "correta", "Descomplica"), rec("ass17_101", "analise", "Plataforma Assaad"), rec("ag101", "B", "Projeto Agatha")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Espectro de emissão: visível × infravermelho"),
         cl(FIS, "O calor e os fenômenos térmicos", "Aplicações e fenômenos térmicos de uso cotidiano", "Infravermelho e aquecimento do ambiente")],
        "**Objetivo:** ler espectros de emissão e associar infravermelho a aquecimento.\n\n**O que facilita:** a faixa colorida embaixo do gráfico marca UV, visível e IV.\n\n**O que dificulta:** ler cinco espectros sobrepostos a curvas pontilhadas de sensibilidade do olho.\n\n" + FONTE + "\n\n" + inep(101),
        "Compare (com cuidado) uma lâmpada incandescente e uma de LED acesas por alguns minutos: aproxime a mão sem tocar e discuta para onde vai a energia.",
        "A troca de incandescentes por LED foi incentivada no Brasil desde a proibição gradual da venda de lâmpadas incandescentes (concluída em 2016).",
        recp(*chaves(101), "obj17"),
        fontes(101)),
    "102": mc(
        "Partículas na atmosfera servem de **núcleos de condensação** para o vapor de água (formando nuvens e chuva). Elas são **sais de amônio** (NH₄X), formados por HX(g) + NH₃(g) → NH₄X(s).\n\nA pergunta: que tipo de interação prende as moléculas de água a esses núcleos?",
        "O NH₄X é um **sal**: formado por **íons** (NH₄⁺ e X⁻). A água é uma molécula **polar** (um **dipolo**: lado do O parcialmente negativo, lado dos H parcialmente positivo).\n\nO polo negativo da água é atraído pelo NH₄⁺ e o polo positivo pelo X⁻: é a interação **íon-dipolo**, a mesma que dissolve o sal de cozinha na água. Resposta **D**.",
        {"A": "A ligação iônica existe **dentro** do sal (entre NH₄⁺ e X⁻); a água não é um íon, então a atração dela com o sal não é ligação iônica.",
         "B": "Dipolo-dipolo é a atração entre duas moléculas **polares** (como entre moléculas de água). Aqui uma das partes é um íon.",
         "C": "Dipolo-dipolo induzido ocorre entre uma molécula polar e uma **apolar**; nem a água nem o sal são apolares.",
         "E": "Ligações covalentes unem átomos **dentro** das moléculas (O–H na água, N–H no amônio); a água não se liga covalentemente ao núcleo de condensação."},
        "Identifique as duas partes: o sal é **iônico** e a água é **polar** (dipolo). Íon + dipolo = interação **íon-dipolo**.",
        [rec("d17_102", "correta", "Descomplica"), rec("ass17_102", "analise", "Plataforma Assaad"), rec("ag102", "B", "Projeto Agatha")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Forças intermoleculares", "Interação íon-dipolo entre sal e água"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química e ambiente", "Núcleos de condensação e formação de nuvens")],
        "**Objetivo:** reconhecer o tipo de interação entre um composto iônico e uma molécula polar.\n\n**O que facilita:** o texto mostra que o produto é um sal (NH₄X).\n\n**O que dificulta:** o contexto atmosférico e a equação podem desviar a atenção para a ligação dentro do sal (A).\n\n" + FONTE + "\n\n" + inep(102),
        "Monte um quadro das interações (iônica, covalente, íon-dipolo, dipolo-dipolo, dipolo induzido, ligação de hidrogênio) com um exemplo do cotidiano para cada uma.",
        "A \"semeadura de nuvens\" com partículas de sal ou iodeto de prata usa o mesmo princípio dos núcleos de condensação para tentar provocar chuva.",
        recp(*chaves(102), "obj17"),
        fontes(102)),
    "103": mc(
        "Numa fibra óptica, o sinal entra com **no máximo 100 dB** e precisa ser retransmitido quando cai **abaixo de 10 dB**. O gráfico mostra a **perda óptica** (dB/km) para cada comprimento de onda; o ponto mais baixo é **1 dB/km**, em 1,5 µm.\n\nA pergunta: qual a **maior distância**, em km, que o sinal percorre sem precisar de retransmissão?",
        "1. Perda máxima tolerada: de 100 dB até 10 dB → **90 dB**.\n2. Para ir o mais longe possível, usa-se o comprimento de onda de **menor perda**: 1 dB/km (em 1,5 µm).\n3. Distância: 90 dB ÷ 1 dB/km = **90 km**.\n\nResposta **D**.",
        {"A": "6 é a **maior** perda do gráfico (6 dB/km, nas pontas), não uma distância.",
         "B": "18 km = 90 ÷ 5: usa o pico de **5 dB/km** (em 1,4 µm), o pior comprimento de onda da região central.",
         "C": "60 km = 90 ÷ 1,5: divide pelo **comprimento de onda** (1,5 µm) em vez de dividir pela perda (1 dB/km).",
         "E": "100 km = 100 ÷ 1: esquece que o sinal não pode cair abaixo de 10 dB; a perda disponível é 90 dB, não 100."},
        "A perda disponível é a diferença entre o máximo e o mínimo de intensidade. Divida pela **menor** perda por km do gráfico.",
        [rec("d17_103", "correta", "Descomplica"), rec("obj17", "analise", "Curso Objetivo"), rec("ag103", "C", "Projeto Agatha")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Ondas em diferentes meios de propagação", "Atenuação do sinal em fibra óptica"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Ferramentas básicas: gráficos e vetores", "Leitura do mínimo de uma curva")],
        "**Objetivo:** combinar uma faixa de tolerância com uma taxa (dB/km) lida no gráfico.\n\n**O que facilita:** o mínimo do gráfico é exatamente 1 dB/km.\n\n**O que dificulta:** perceber que a perda disponível é 90 dB (não 100) e que se deve escolher o melhor comprimento de onda. Os valores de B (90/5), C (90/1,5) e E (100/1) foram conferidos em Python.\n\n" + FONTE + "\n\n" + inep(103),
        "Discuta por que as redes de fibra usam luz infravermelha perto de 1,5 µm, mostrando um gráfico real de atenuação da sílica.",
        "Cabos submarinos de fibra óptica ligam o Brasil a outros continentes; amplificadores ópticos ao longo do cabo fazem o papel da \"retransmissão\" da questão.",
        recp(*chaves(103), "obj17"),
        fontes(103)),
    "104": mc(
        "Na datação por **carbono-14**, um ser vivo emite no máximo **15 emissões beta por minuto e por grama**. Depois da morte, essa atividade cai **pela metade a cada 5 730 anos** (meia-vida).\n\nUm fóssil de **30 g** apresentou **6 750 emissões beta por hora**.\n\nA pergunta: qual a idade do fóssil?",
        "1. Atividade medida por minuto: 6 750 ÷ 60 = **112,5 emissões/min**.\n2. Por grama: 112,5 ÷ 30 = **3,75 emissões/(min·g)**.\n3. Compare com o valor em vida: 15 → 7,5 → **3,75**: caiu pela metade **duas vezes** (2 meias-vidas).\n4. Idade: 2 × 5 730 = **11 460 anos**.\n\nConferência: o ser vivo de 30 g emitiria 15 × 30 × 60 = 27 000 por hora; 27 000 ÷ 6 750 = 4 = 2². Resposta **C**.",
        {"A": "450 é a atividade **em vida** de 30 g por minuto (15 × 30), não uma idade.",
         "B": "1 433 ≈ 5 730 ÷ 4: **divide** a meia-vida pela razão 4 em vez de contar quantas meias-vidas se passaram.",
         "D": "17 190 = 3 × 5 730: corresponderia a uma atividade 8 vezes menor (3 meias-vidas).",
         "E": "27 000 é o número de emissões por hora que o fragmento teria **em vida** (15 × 30 × 60), não uma idade."},
        "Coloque as duas atividades na **mesma unidade** (por minuto e por grama) e conte quantas vezes a atividade caiu pela metade.",
        [rec("d17_104", "correta", "Descomplica"), rec("ass17_104", "analise", "Plataforma Assaad"), rec("ag104", "B", "Projeto Agatha")],
        [cl(QUI, "Transformações Químicas e Energia", "Desintegração radioativa e radioisótopos", "Meia-vida e datação por carbono-14"),
         cl(QUI, "Transformações Químicas e Energia", "Conceitos fundamentais da radioatividade", "Atividade radioativa (emissões beta por tempo e massa)")],
        "**Objetivo:** converter unidades de atividade e aplicar o conceito de meia-vida.\n\n**O que facilita:** a razão entre as atividades dá exatamente 4 (duas meias-vidas).\n\n**O que dificulta:** a mistura de hora com minuto e de massa total com massa por grama. Os valores dos distratores (450, 1 432,5, 17 190 e 27 000) foram conferidos em Python.\n\n" + FONTE + "\n\n" + inep(104),
        "Simule o decaimento com 100 moedas: a cada rodada (uma meia-vida), retire as que caírem coroa e registre quantas sobraram.",
        "A datação por carbono-14 é usada na arqueologia brasileira, por exemplo para datar vestígios humanos como os do sítio de Lagoa Santa (MG).",
        recp(*chaves(104), "obj17"),
        fontes(104)),
    "105": mc(
        "Uma **estação híbrida** usa turbinas eólicas para gerar eletricidade para a rede e para produzir **hidrogênio** (por eletrólise), que é **armazenado**. O hidrogênio é misturado ao **biogás** e queimado numa planta mista que gera **eletricidade e calor**; parte do hidrogênio abastece veículos.\n\nA pergunta: por que a estação continua abastecendo a cidade quando falta vento por pouco tempo?",
        "Quando há vento, parte da eletricidade vira **hidrogênio armazenado** (energia química guardada). Sem vento, a planta mista **queima a mistura de hidrogênio e biogás**, produzindo calor e, a partir dele, **eletricidade** para a rede.\n\nÉ isso que diz a alternativa **B**.",
        {"A": "A eletrólise **consome** eletricidade para produzir hidrogênio; e ela ocorre na unidade de produção de hidrogênio, não na planta mista.",
         "C": "Sem vento, as turbinas desaceleram e param; a inércia não mantém a rotação nem a geração.",
         "D": "A combustão gera **calor**, que depois é convertido em eletricidade; ela não gera eletricidade \"diretamente\". E a energia vai para a rede da cidade, não só para a manutenção da estação.",
         "E": "Nenhuma usina térmica transforma **todo** o calor em eletricidade (2ª lei da termodinâmica); a própria figura mostra o calor que sobra indo para outro destino."},
        "Siga as setas da figura a partir do **hidrogênio armazenado**: para onde ele vai quando o vento falta?",
        [rec("d17_105", "correta", "Descomplica"), rec("obj17", "analise", "Curso Objetivo"), rec("ag105", "E", "Projeto Agatha")],
        [cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência", "Armazenamento de energia e transformações em usina híbrida"),
         cl(QUI, "Energias Químicas no Cotidiano", "Biocombustíveis", "Biogás e hidrogênio como combustíveis")],
        "**Objetivo:** interpretar um esquema de transformações de energia e identificar a forma de armazenamento.\n\n**O que facilita:** a figura mostra todas as setas.\n\n**O que dificulta:** alternativas longas, com erros sutis (\"diretamente\", \"todo o calor\").\n\n" + FONTE + "\n\n" + inep(105),
        "Peça um fluxograma das transformações de energia da estação (cinética do vento → elétrica → química do H₂ → térmica → elétrica) e discuta as perdas em cada etapa.",
        "O \"hidrogênio verde\", produzido por eletrólise com energia eólica ou solar, está em projetos no Nordeste brasileiro, como no complexo do Pecém (CE).",
        recp(*chaves(105), "obj17"),
        fontes(105)),
    "106": mc(
        "Na Idade Média, plantas produtoras de **óleos essenciais** eram colhidas **ao raiar do dia**, por motivos místicos. Hoje se sabe que, para algumas espécies, a coleta nesse horário realmente rende **mais óleo essencial**.\n\nA pergunta: qual a explicação científica?",
        "Óleos essenciais são misturas de substâncias **voláteis** (evaporam com facilidade; é por isso que têm cheiro forte).\n\nAo amanhecer a temperatura é **mais baixa**; ao longo do dia, o sol aquece as folhas e parte dessas substâncias **evapora**. Colher cedo evita essa perda: a explicação se baseia na **volatilização**. Resposta **A**.",
        {"B": "A luz solar não \"polimeriza\" os óleos essenciais; o efeito do sol relevante aqui é o aquecimento, que provoca evaporação.",
         "C": "Óleos essenciais são **apolares** e quase não se dissolvem na água do orvalho.",
         "D": "O O₂ da fotossíntese não é a causa apontada; a perda principal durante o dia é por evaporação.",
         "E": "Os óleos essenciais não são produtos da fotossíntese liberados nesse processo; a fotossíntese produz glicose e O₂."},
        "Óleo essencial = substância **volátil**. O que acontece com algo volátil quando o sol esquenta?",
        [rec("d17_106", "correta", "Descomplica"), rec("pz106", "analise", "Profez"), rec("obj17", "C", "Curso Objetivo")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Propriedades de materiais", "Volatilidade dos óleos essenciais"),
         cl(QUI, "Materiais, suas propriedades e usos", "Mudanças de estado", "Evaporação e temperatura")],
        "**Objetivo:** explicar uma prática tradicional pela volatilidade das substâncias.\n\n**O que facilita:** a palavra \"essencial\" e o cheiro forte desses óleos sugerem volatilidade.\n\n**O que dificulta:** os distratores usam termos científicos (polimerização, fotossíntese, oxidação) que parecem sofisticados.\n\n" + FONTE + "\n\n" + inep(106),
        "Coloque gotas de óleo essencial e de óleo de cozinha em dois papéis, ao sol, e compare depois de meia hora: qual evaporou?",
        "Produtores de plantas aromáticas (como hortelã e lavanda) planejam o horário da colheita e a secagem à sombra para não perder óleo essencial.",
        recp(*chaves(106), "obj17"),
        fontes(106)),
    "107": mc(
        "Na **epilação a laser**, a luz deve ser absorvida pela **melanina** dos pelos, mas **não** pela **oxi-hemoglobina** do sangue nem pela **água** dos tecidos. O gráfico mostra a absorção (%) dessas três substâncias entre 400 e 1 100 nm.\n\nA pergunta: qual o comprimento de onda ideal?",
        "Leia o gráfico nas cinco opções:\n- **700 nm**: a oxi-hemoglobina tem absorção praticamente **zero** (vale da curva), a água **não absorve** (sua curva só começa perto de 900 nm) e a melanina ainda absorve bem (~36%).\n- Nos demais valores, a oxi-hemoglobina ou a água absorvem bastante.\n\nResposta **B**.",
        {"A": "Em 400 nm a melanina absorve muito, mas a **oxi-hemoglobina** também (~46%): o sangue seria aquecido.",
         "C": "Em 1 100 nm a melanina absorve pouco (~23%) e a **água** absorve cerca de 21%: os tecidos seriam aquecidos.",
         "D": "Em 900 nm a oxi-hemoglobina absorve uns 12% e a água começa a absorver: há opção melhor.",
         "E": "Em 500 nm a oxi-hemoglobina absorve cerca de 27–30%: o laser lesaria vasos sanguíneos."},
        "Procure no gráfico o ponto em que as curvas da oxi-hemoglobina e da água estão **em zero** e a da melanina ainda está alta.",
        [rec("d17_107", "correta", "Descomplica"), rec("ass17_107", "analise", "Plataforma Assaad"), rec("ag107", "D", "Projeto Agatha")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Absorção seletiva da luz por comprimento de onda"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Ferramentas básicas: gráficos e vetores", "Leitura simultânea de três curvas")],
        "**Objetivo:** escolher um comprimento de onda a partir de critérios de absorção em um gráfico.\n\n**O que facilita:** em 700 nm a curva da oxi-hemoglobina toca o zero.\n\n**O que dificulta:** as alternativas fora de ordem (400, 700, 1 100, 900, 500) e as três curvas sobrepostas. Os valores lidos acima são aproximados, pela figura da prova.\n\n" + FONTE + "\n\n" + inep(107),
        "Discuta por que a epilação a laser funciona mal em pelos claros (pouca melanina) e exige cuidado em peles escuras (melanina também na pele).",
        "Os lasers de diodo usados em clínicas de estética trabalham na faixa de 800–810 nm, e os de alexandrita em 755 nm, perto do valor da questão.",
        recp(*chaves(107), "obj17"),
        fontes(107)),
    "108": mc(
        "Uma criança pula numa **cama elástica**. A posição de equilíbrio da lona é **h = 0**; acima dela a criança está no ar, e abaixo ela afunda a lona, que age como uma **mola**. Ela oscila entre **hₘᵢₙ** (lona mais afundada) e **hₘₐₓ** (ponto mais alto do salto). Despreze o atrito com o ar.\n\nA pergunta: qual gráfico representa a **energia cinética** (Ec) em função da posição h?",
        "1. Nos extremos (hₘᵢₙ e hₘₐₓ) a criança para por um instante: **Ec = 0** nos dois.\n2. **No ar (h > 0):** só o peso atua. Ec = E − m·g·h, uma função do **1º grau** em h: um **segmento de reta** que cai até zero em hₘₐₓ.\n3. **Na lona (h < 0):** além do peso, há a força elástica, com energia k·h²/2. Ec = E − m·g·h − k·h²/2: uma **parábola** com concavidade para baixo.\n\nO gráfico tem um trecho **curvo** à esquerda de 0 e um trecho **reto** à direita: alternativa **C**.",
        {"A": "Mostra Ec **nula em h = 0** e máxima nos extremos: é o contrário do correto (nos extremos a criança para).",
         "B": "Usa retas dos dois lados: ignora que, na lona, a energia elástica (k·h²/2) torna a relação **quadrática**.",
         "D": "Inverte os trechos: põe a reta na lona e a curva no ar. No ar só há energia potencial gravitacional, que varia **linearmente** com h.",
         "E": "Mostra Ec mínima perto de h = 0 e máxima nos extremos, também invertido (lembra mais o gráfico de uma energia potencial)."},
        "Divida o movimento em duas partes: **no ar** só há peso (relação linear); **na lona** entra a mola (relação quadrática). Nos extremos Ec = 0.",
        [rec("d17_108", "correta", "Descomplica"), rec("ag108", "analise", "Projeto Agatha"), rec("obj17", "B", "Curso Objetivo")],
        [cl(FIS, "Energia, trabalho e potência", "Conservação de energia mecânica e dissipação de energia", "Energia cinética × posição com energia elástica e gravitacional"),
         cl(FIS, "Energia, trabalho e potência", "Conceito de energia potencial e de energia cinética", "Energia potencial elástica (k·x²/2)")],
        "**Objetivo:** usar a conservação da energia mecânica para esboçar Ec(h) com duas formas de energia potencial.\n\n**O que facilita:** Ec = 0 nos extremos elimina A e E.\n\n**O que dificulta:** reconhecer a forma de cada trecho (linear × quadrático). Rigorosamente, o máximo de Ec fica um pouco **abaixo** de h = 0 (onde a força elástica iguala o peso), como sugere a curva da alternativa C.\n\n" + FONTE + "\n\n" + inep(108),
        "Grave em vídeo uma bola quicando num colchão (ou use um simulador de massa-mola) e esboce, quadro a quadro, a velocidade em função da altura.",
        "Camas elásticas e trampolins olímpicos são projetados para transformar energia elástica em gravitacional com pouca perda.",
        recp(*chaves(108), "obj17"),
        fontes(108)),
    "109": mc(
        "A **piracema** é a subida dos peixes pelo rio para se reproduzir; o esforço da subida ativa mecanismos hormonais que preparam a reprodução. **Barragens** interferem nesse processo.\n\nA pergunta: a barragem prejudica a piracema porque reduz o quê?",
        "Na piracema os peixes **nadam rio acima** por longas distâncias; esse percurso é o que desencadeia a preparação para a reprodução. Uma barragem é uma **barreira física**: os peixes não conseguem passar e o trecho que podem percorrer fica menor.\n\nA barragem reduz o **percurso da migração**. Resposta **A**.",
        {"B": "A barragem não reduz diretamente o tempo de vida dos peixes; o problema é a reprodução.",
         "C": "A oferta de alimento pode mudar com o represamento, mas o texto liga a piracema à **subida do rio**, que a barragem bloqueia.",
         "D": "A barragem não muda a **época** (o período) em que os peixes migram; ela encurta o **trajeto**.",
         "E": "A redução do número de espécies pode ser uma **consequência** a longo prazo, mas não é o mecanismo pelo qual a barragem prejudica a piracema."},
        "Pense na barragem como um **muro** no rio: o que ela impede o peixe de fazer?",
        [rec("d17_109", "correta", "Descomplica"), rec("bv109", "E", "Blog do Vestibular"), rec("ag109", "analise", "Projeto Agatha")],
        [cl(BIO, "Ecologia e ciências ambientais", "Exploração e uso de recursos naturais", "Barragens e migração reprodutiva de peixes"),
         cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Piracema")],
        "**Objetivo:** relacionar uma intervenção humana ao prejuízo de um comportamento reprodutivo.\n\n**O que facilita:** a palavra \"subida\" no próprio enunciado.\n\n**O que dificulta:** E descreve uma consequência possível, e D confunde período com percurso.\n\n" + FONTE + "\n\n" + inep(109),
        "Mostre fotos de escadas de peixes (transposição) em hidrelétricas e discuta se elas resolvem o problema.",
        "No período da piracema (em geral de novembro a fevereiro) a pesca é proibida em muitos rios brasileiros (defeso).",
        recp(*chaves(109), "obj17"),
        fontes(109)),
    "110": mc(
        "Um circuito com resistores e um **fusível** (que queima acima de **500 mA**) é ligado a uma fonte de tensão U. Pela figura: entre os nós da esquerda (L) e da direita (R) há dois ramos.\n- Ramo de cima: 60 Ω de L até o vértice de cima; dali, 60 Ω e 30 Ω, em paralelo, até R.\n- Ramo de baixo: de L ao nó de baixo, um resistor de 60 Ω em paralelo com (120 Ω + fusível); do nó de baixo até R, 40 Ω.\n\nA pergunta: qual o **maior U** sem queimar o fusível?",
        "1. O fusível está em série com o resistor de **120 Ω**: corrente máxima 0,5 A → tensão no 120 Ω: 120 × 0,5 = **60 V**.\n2. O resistor de **60 Ω** está em paralelo com esse trecho, também com 60 V: corrente 60 ÷ 60 = **1 A**.\n3. Corrente no ramo de baixo: 0,5 + 1 = **1,5 A**, que passa no **40 Ω**: 40 × 1,5 = **60 V**.\n4. U = 60 + 60 = **120 V**.\n\nConferência: resistência do ramo de baixo = (120 ∥ 60) + 40 = 40 + 40 = 80 Ω; 80 × 1,5 = 120 V. O ramo de cima (60 + 60 ∥ 30 = 80 Ω) está ligado direto à fonte e não muda a tensão. Resposta **D**.",
        {"A": "20 V = 0,5 A × 40 Ω, a resistência **equivalente do circuito todo**: trata a corrente do fusível como se fosse a corrente total da fonte.",
         "B": "40 V = 0,5 A × 80 Ω: usa a corrente do fusível como se fosse a corrente de um ramo inteiro.",
         "C": "60 V é só a tensão no resistor de 120 Ω (e no 60 Ω em paralelo); falta somar a tensão no resistor de 40 Ω.",
         "E": "185 V = 0,5 A × 370 Ω, a **soma de todas as resistências**, como se todas estivessem em série com o fusível."},
        "Comece pelo fusível: ele está em série com o 120 Ω. Ache a tensão ali, depois a corrente no resistor em paralelo, e some as tensões até a fonte.",
        [rec("d17_110", "correta", "Descomplica"), rec("ass17_110", "analise", "Plataforma Assaad"), rec("ag110", "C", "Projeto Agatha")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Associação mista de resistores com fusível"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Lei de Ohm", "Tensão máxima a partir da corrente nominal")],
        "**Objetivo:** analisar um circuito misto a partir de uma corrente conhecida num ramo.\n\n**O que facilita:** o ramo de cima não interfere no fusível.\n\n**O que dificulta:** o desenho em losango esconde quais resistores estão em série e em paralelo. Os valores de todos os distratores foram reproduzidos em Python (A: 0,5 × 40; B: 0,5 × 80; C: 0,5 × 120; E: 0,5 × 370).\n\n" + FONTE + "\n\n" + inep(110),
        "Peça que os alunos redesenhem o circuito \"esticado\" (ramos lado a lado) antes de calcular; depois montem um circuito parecido com resistores e um fusível de baixa corrente.",
        "Fusíveis e disjuntores protegem as instalações elétricas das casas; o disjuntor certo para cada circuito é definido pela norma NBR 5410.",
        recp(*chaves(110), "obj17"),
        fontes(110)),
}

salvar(PROVA, F)
