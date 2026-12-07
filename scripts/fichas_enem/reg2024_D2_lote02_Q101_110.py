#!/usr/bin/env python3
"""ENEM 2024, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 101 a 110."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2024/enem-dia-2-10-11-2024-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2024"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024/"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2024/segundo-dia/{s}/"
QC = "https://www.qconcursos.com/questoes-do-enem/questoes/{s}"
DS = {
    101: "dentre-os-parametros-acusticos-que-afetam-inteligibilidade-dos-sons-emitidos-em-ambientes",
    102: "utilizando-esse-procedimento-o-sabor-foi-conservado-porque-houve",
    103: "aquecedores-solares-sao-equipamentos-utilizados-para-o-aquecimento-de-agua-pelo-calor-sol",
    104: "nesse-contexto-como-urbanizacao-esta-causando-riscos-saude-humana",
    105: "em-animais-vertebrados-essa-associacao-de-poluentes-sera-preferencialmente-acumulada-no-tecido",
    106: "em-aeroportos-por-razoes-de-seguranca-os-passageiros-devem-ter-suas-bagagens-de-mao-examinadas",
    107: "com-base-em-testes-realizados-em-ratos-concluiu-se-que-os-compostos-nitrosos-sao-substancias",
    108: "o-conjunto-dessas-mudancas-graduais-e-analogo-ao-processo-natural-denominado",
    109: "um-atleta-que-sonha-em-disputar-os-jogos-olimpicos-e-tem-uma-maior-proporcao-de-fibras-brancas-que",
    110: "qual-e-vantagem-dessa-similaridade-para-falsas-corais",
}
for n in range(101, 111):
    novo(f"desc{n}", f"Questão {n}: resolução (Descomplica)", DESC.format(s=DS[n]), "comentario")
for n in (101, 102, 103, 104, 106, 107, 108, 109, 110):
    novo(f"ass{n}", f"Questão {n}: resolução comentada (Plataforma Assaad)", ASS.format(n=n), "comentario")
for n in (102, 107):
    novo(f"pol{n}", f"Questão {n}: resolução (Poliedro Resolve)", POL.format(n=n), "comentario")
novo("qc105", "Questão 105: gabarito comentado (QConcursos)", QC.format(s="5e9337cf-d8"), "comentario")
novo("qc106", "Questão 106: gabarito comentado (QConcursos)", QC.format(s="5e961304-d8"), "comentario")
novo("qc107", "Questão 107: gabarito comentado (QConcursos)", QC.format(s="5e98ee18-d8"), "comentario")

novo("pressao_sonora", "Pressão sonora (nível sonoro em decibéis)", "https://pt.wikipedia.org/wiki/Press%C3%A3o_sonora", "wikipedia")
novo("ruido_amb", "Ruído ambiental", "https://pt.wikipedia.org/wiki/Ru%C3%ADdo_ambiental", "wikipedia")
novo("branqueamento", "Branqueamento (água fervente seguida de água gelada para inativar enzimas)", "https://pt.wikipedia.org/wiki/Branqueamento", "wikipedia")
novo("ativ_enzimatica", "Atividade enzimática (efeito da temperatura e desnaturação)", "https://pt.wikipedia.org/wiki/Atividade_enzim%C3%A1tica", "wikipedia")
novo("termosifao", "Termossifão (circulação natural por convecção)", "https://pt.wikipedia.org/wiki/Termosif%C3%A3o", "wikipedia")
novo("aquec_solar", "Aquecimento solar", "https://pt.wikipedia.org/wiki/Aquecimento_solar", "wikipedia")
novo("conveccao", "Convecção", "https://pt.wikipedia.org/wiki/Convec%C3%A7%C3%A3o", "wikipedia")
novo("propagacao_termica", "Propagação térmica", "https://pt.wikipedia.org/wiki/Propaga%C3%A7%C3%A3o_t%C3%A9rmica", "wikipedia")
novo("raios_x", "Raios X", "https://pt.wikipedia.org/wiki/Raios_X", "wikipedia")
novo("radiografia", "Radiografia", "https://pt.wikipedia.org/wiki/Radiografia", "wikipedia")
novo("nitrito", "Nitrito de sódio (conservante e formação de nitrosaminas)", "https://pt.wikipedia.org/wiki/Nitrito_de_s%C3%B3dio", "wikipedia")
novo("conservantes", "Conservante", "https://pt.wikipedia.org/wiki/Conservantes", "wikipedia")
novo("agrofloresta", "Agrofloresta (sistema agroflorestal)", "https://pt.wikipedia.org/wiki/Agrofloresta", "wikipedia")
novo("tecido_adiposo", "Tecido adiposo", "https://pt.wikipedia.org/wiki/Tecido_adiposo", "wikipedia")
novo("musc_esq", "Tecido muscular estriado esquelético (fibras do tipo I e II)", "https://pt.wikipedia.org/wiki/Musculatura_esquel%C3%A9tica", "wikipedia")
novo("tecido_muscular", "Tecido muscular", "https://pt.wikipedia.org/wiki/Tecido_muscular", "wikipedia")
novo("mim_bates", "Mimetismo batesiano", "https://pt.wikipedia.org/wiki/Mimetismo_batesiano", "wikipedia")
novo("mimetismo", "Mimetismo", "https://pt.wikipedia.org/wiki/Mimetismo", "wikipedia")
novo("antipredatoria", "Adaptação antipredatória", "https://pt.wikipedia.org/wiki/Adapta%C3%A7%C3%A3o_antipredat%C3%B3ria", "wikipedia")

F = {
    "101": mc(
        "O infográfico mostra como o **nível sonoro** da fala de um professor cai com a distância: 60 dB a 1 m, diminuindo até perto de 38 dB a 10 m. O ruído de fundo da sala chega a **45 dB**, e a fala só é compreendida se estiver **5 dB acima** do ruído.\n\nA pergunta: com o ruído no máximo, qual a maior distância em que o aluno ainda entende o professor?",
        "**1. Nível mínimo da fala:** 45 dB (ruído) + 5 dB = **50 dB**.\n\n**2. Ler o gráfico:** procure no eixo vertical 50 dB e veja a distância correspondente na curva. A fala vale cerca de 53 dB a 2 m e cerca de 50 dB a **3 m**; depois disso fica abaixo de 50 dB.\n\nO aluno mais distante que ainda compreende está a cerca de **3,0 m**. Resposta **A**.",
        {"B": "A 4,5 m a curva já está perto de 46 dB, abaixo dos 50 dB necessários. Não encontramos uma conta que leve exatamente a 4,5 m: se o aluno esquecer os +5 dB e procurar 45 dB, a curva chega a esse valor por volta de 5 m, e não em 4,5 m.",
         "C": "A 6,5 m a fala está por volta de 43 a 44 dB, abaixo até do próprio ruído (45 dB). O aluno não entenderia.",
         "D": "A 8 m a fala está perto de 41 dB. Quem subtrai em vez de somar (45 − 5 = 40 dB) chega a cerca de 8,5 m na curva, perto desta alternativa, mas o raciocínio está invertido: a fala precisa estar **acima** do ruído.",
         "E": "A 9,5 m a fala está perto de 39 dB, 6 dB abaixo do ruído. É uma das posições de pior compreensão da sala."},
        "Primeiro descubra o **valor-alvo** (ruído + margem = 50 dB); só depois vá ao gráfico. Ler o gráfico antes de saber o que procurar é a origem da maioria dos erros.",
        [rec("pressao_sonora", "enunciado"), rec("ruido_amb", "dica"), rec("ass101", "analise", "Plataforma Assaad"), rec("desc101", "correta", "Descomplica")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Nível sonoro em decibéis decrescendo com a distância e inteligibilidade da fala"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Ferramentas básicas: gráficos e vetores", "Leitura de gráfico nível sonoro × distância")],
        "**Objetivo:** combinar uma condição numérica (ruído + 5 dB) com a leitura de um gráfico.\n\n**O que facilita:** o gráfico é simples e a conta é uma soma.\n\n**O que dificulta:** a curva é pouco inclinada depois de 4 m, e pequenas imprecisões de leitura parecem levar a B. Também há quem use 45 dB (esquece a margem) ou 40 dB (subtrai a margem). Conferimos a curva ponto a ponto: nenhum desses dois erros cai exatamente numa alternativa.\n\n**Dados do INEP:** H17 (relacionar informações apresentadas em diferentes formas de linguagem e representação usadas nas ciências físicas, químicas ou biológicas, como texto discursivo, gráficos, tabelas, relações matemáticas ou linguagem simbólica); dificuldade mediana (nota 593).",
        "Com um aplicativo de decibelímetro no celular, meça o nível da sua voz em pontos da sala (1 m, 3 m, 6 m, fundo) e o ruído com a turma em silêncio. Os alunos constroem o próprio gráfico e descobrem até onde a voz \"chega\" na sala deles.",
        "A acústica de salas de aula é tema de normas técnicas brasileiras de conforto acústico; ruído excessivo prejudica a aprendizagem e é uma das causas de problemas de voz entre professores.",
        recp("pressao_sonora", "ruido_amb"),
        (ASS.format(n=101), DESC.format(s=DS[101]))),
    "102": mc(
        "Depois de colhido, o milho perde o gosto doce: a **glicose** dos grãos vai sendo transformada em **amido**. Uma agricultora descobriu que mergulhar as espigas em **água fervente** por alguns minutos e depois em **água gelada** conserva o sabor adocicado.\n\nA pergunta: por que esse procedimento funciona?",
        "A transformação de glicose em amido é feita por **enzimas**, que são proteínas. Proteínas expostas a temperatura alta perdem a forma (**desnaturam**) e deixam de funcionar. A fervura inativa essas enzimas; sem elas, a glicose não vira amido e o milho continua doce. A água gelada logo em seguida só interrompe o cozimento. Resposta **A**.\n\nEsse tratamento tem nome na culinária e na indústria de alimentos: **branqueamento**.",
        {"B": "O frio só desacelera as reações. Além disso, \"conversão de nutrientes\" é justamente o que se quer **evitar** (glicose virando amido).",
         "C": "Se as reservas fossem degradadas, o milho perderia nutrientes e sabor. O procedimento conserva a glicose, não a destrói.",
         "D": "A conversão de glicose em amido não depende da entrada de oxigênio. O que a interrompe é a perda de atividade das enzimas.",
         "E": "Mergulhar em água não desidrata os grãos; ao contrário, eles absorvem água."},
        "Sempre que uma transformação química acontece **dentro de um ser vivo** e é interrompida por **calor**, pense em **enzima desnaturada**.",
        [rec("branqueamento", "correta"), rec("ativ_enzimatica", "dica"), rec("ass102", "E", "Plataforma Assaad"), rec("desc102", "analise", "Descomplica"), rec("pol102", "correta", "Poliedro")],
        [cl(BIO, "Moléculas, células e tecidos", "Aspectos bioquímicos das estruturas celulares", "Desnaturação térmica de enzimas que convertem glicose em amido"),
         cl(QUI, "Compostos de Carbono", "Proteínas e enzimas", "Branqueamento de alimentos: inativação de enzimas pelo calor")],
        "**Objetivo:** explicar um procedimento de conservação de alimentos pela ação da temperatura sobre enzimas.\n\n**O que facilita:** o texto diz que a glicose deixou de virar amido, e a fervura é o passo marcante.\n\n**O que dificulta:** a etapa da água gelada chama atenção e leva a B; o termo \"choque térmico\" leva a C.\n\n**Dados do INEP:** H2 (associar a solução de problemas de comunicação, transporte, saúde ou outro, com o correspondente desenvolvimento científico e tecnológico); dificuldade alta (nota 648).",
        "Experimento rápido: cortar uma maçã, mergulhar metade em água fervente por 1 minuto e depois em água gelada; deixar a outra metade crua. A parte crua escurece (enzima ativa), a outra quase não. Ligue ao milho da questão e ao congelamento de legumes em casa.",
        "O branqueamento é etapa padrão antes do congelamento de legumes na indústria e em casa: sem ele, as enzimas continuam agindo e o alimento perde cor e sabor mesmo no freezer.",
        recp("branqueamento", "ativ_enzimatica"),
        (DESC.format(s=DS[102]), ASS.format(n=102), POL.format(n=102))),
    "103": mc(
        "O aquecedor solar tem duas partes: os **coletores** (tubos no telhado, onde o Sol esquenta a água) e o **reservatório** (onde a água quente fica guardada). A figura mostra água fria descendo do reservatório até o coletor e água quente subindo do coletor para o reservatório.\n\nA pergunta: por qual processo o calor vai **do coletor para o reservatório**?",
        "Quem leva o calor de um lugar a outro é a **própria água em movimento**. A água aquecida no coletor fica **menos densa** e sobe para o reservatório; a água fria, mais densa, desce para o coletor e ocupa o lugar dela. Essa circulação de um fluido causada por diferença de temperatura (e, portanto, de densidade) é a **convecção**. Resposta **E**.\n\nEm muitos aquecedores, essa circulação acontece sem bomba nenhuma (sistema de **termossifão**), e por isso o reservatório fica acima dos coletores.",
        {"A": "Difusão é o espalhamento de partículas de uma substância em outra (como uma gota de tinta na água). Não é a forma de transferência de calor descrita.",
         "B": "A **absorção** da radiação acontece nos coletores, que captam a energia do Sol. Mas a pergunta é como o calor viaja do coletor até o reservatório.",
         "C": "Condução é transferência de calor por contato, de partícula em partícula, sem movimento de matéria. Ela ocorre nas paredes dos tubos, mas não leva o calor ao longo do circuito até o reservatório.",
         "D": "A **irradiação** é como a energia do Sol chega aos coletores (atravessando até o vácuo). Do coletor para o reservatório, o calor é levado pela água que circula."},
        "Ligue cada processo a uma pista: **contato** → condução; **fluido se movendo** → convecção; **onda eletromagnética, sem meio** → irradiação. Aqui a pista é \"água quente sobe, água fria desce\".",
        [rec("termosifao", "correta"), rec("conveccao", "correta"), rec("aquec_solar", "enunciado"), rec("propagacao_termica", "dica"), rec("ass103", "D", "Plataforma Assaad"), rec("desc103", "analise", "Descomplica")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Transferência de calor e equilíbrio térmico", "Convecção da água entre coletor solar e reservatório"),
         cl(FIS, "O calor e os fenômenos térmicos", "Aplicações e fenômenos térmicos de uso cotidiano", "Aquecedor solar de água e termossifão")],
        "**Objetivo:** identificar o processo de propagação de calor em cada etapa de um equipamento real.\n\n**O que facilita:** a figura mostra as setas de água fria e água quente circulando.\n\n**O que dificulta:** o equipamento envolve os três processos (irradiação do Sol, condução nos tubos, convecção da água). Quem não presta atenção ao trecho pedido (coletor → reservatório) marca irradiação ou absorção.\n\n**Dados do INEP:** H18 (relacionar propriedades físicas, químicas ou biológicas de produtos, sistemas ou procedimentos tecnológicos às finalidades a que se destinam); dificuldade muito alta (nota 704).",
        "Aqueça água num recipiente transparente com algumas gotas de corante (ou serragem) no fundo: as correntes de convecção ficam visíveis. Depois, peça que os alunos marquem na figura do aquecedor onde ocorre cada processo (irradiação, condução e convecção).",
        "Aquecedores solares de água são comuns em programas habitacionais e reduzem o uso do chuveiro elétrico, um dos aparelhos que mais pesam na conta de luz das famílias.",
        recp("conveccao", "termosifao", "aquec_solar"),
        (DESC.format(s=DS[103]), ASS.format(n=103))),
    "104": mc(
        "O fluxograma liga **urbanização** a **riscos à saúde** em etapas: urbanização → falta de saneamento básico → contaminação da água → **redução da biodiversidade aquática** → riscos para a saúde humana. O contexto são as arboviroses (chikungunya, zika), transmitidas por **mosquitos**.\n\nA pergunta: segundo esse esquema, como a urbanização está trazendo risco à saúde?",
        "Siga a última seta do fluxograma: o risco vem da **perda de biodiversidade aquática**. Os mosquitos vetores passam a fase de larva **na água**. Ali, as larvas são comidas por predadores naturais (peixes, larvas de libélula, outros insetos aquáticos). Com a água contaminada, esses predadores diminuem, mais larvas sobrevivem e a população de mosquitos aumenta, junto com a transmissão das doenças. Resposta **D**.",
        {"A": "Verminoses ligam-se de fato à falta de saneamento, mas o texto trata de doenças transmitidas por **mosquitos**, e o fluxograma passa pela biodiversidade aquática.",
         "B": "Eutrofização pode resultar de esgoto lançado na água, mas não está no fluxograma e não explica, sozinha, o aumento das arboviroses.",
         "C": "Contato com coliformes é risco de doenças de veiculação hídrica (diarreias), não de doenças transmitidas por mosquitos.",
         "E": "É uma ideia razoável sobre ocupação urbana, mas não é o que o fluxograma mostra. O caminho do esquema é **água contaminada → menos espécies aquáticas**, ou seja, mudança na cadeia alimentar, não aproximação entre pessoas e mosquitos."},
        "Em questão com fluxograma, a resposta precisa sair **da última etapa antes do efeito**. Aqui é \"redução da biodiversidade aquática\": pergunte quem, na água, controlava os mosquitos.",
        [rec("aedes", "enunciado"), rec("larvicida", "dica"), rec("ass104", "E", "Plataforma Assaad"), rec("desc104", "analise", "Descomplica")],
        [cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Predação de larvas de mosquito e controle natural de vetores"),
         cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Arboviroses urbanas (zika, chikungunya) e saneamento"),
         cl(BIO, "Ecologia e ciências ambientais", "Noções de saneamento básico", "Falta de saneamento, contaminação da água e perda de biodiversidade")],
        "**Objetivo:** ler um fluxograma de causas e consequências e ligar a perda de biodiversidade ao aumento de vetores.\n\n**O que facilita:** o esquema é curto e a última etapa está explícita.\n\n**O que dificulta:** a alternativa E é o raciocínio que o aluno já traz pronto sobre cidades e mosquitos, sem precisar do esquema. A A e a C aproveitam a ideia de falta de saneamento. É preciso perceber que \"redução da biodiversidade aquática\" significa menos predadores de larvas.\n\n**Dados do INEP:** H12 (avaliar impactos em ambientes naturais decorrentes de atividades sociais ou econômicas, considerando interesses contraditórios); faixa de dificuldade \"impossível\" no item (nota 774).",
        "Desenhe o fluxograma no quadro e peça que os alunos acrescentem uma caixa entre \"redução da biodiversidade aquática\" e \"riscos para a saúde\". A caixa que falta (\"menos predadores de larvas → mais mosquitos\") é a resposta. Depois compare com o uso de peixes que comem larvas no controle biológico.",
        "Dengue, zika e chikungunya seguem em alta no Brasil; além de eliminar criadouros, o controle de vetores inclui estratégias biológicas, como o método Wolbachia, em expansão pelo Ministério da Saúde; o uso de peixes que comem larvas também é estudado e aplicado em escala local.",
        recp("aedes", "larvicida", "dengue"),
        (DESC.format(s=DS[104]), ASS.format(n=104))),
    "105": mc(
        "Os microplásticos grudam em outros poluentes **orgânicos apolares** e persistentes, como resíduos de pesticidas **lipossolúveis** (que se dissolvem em gordura). O texto diz que, quanto mais solúvel o poluente, mais ele se concentra nos tecidos dos animais.\n\nA pergunta: em vertebrados, em qual tecido essa mistura se acumula preferencialmente?",
        "\"Semelhante dissolve semelhante\": substâncias **apolares** e **lipossolúveis** se misturam bem com **gorduras** (lipídios), que também são apolares, e mal com a água. O tecido especializado em armazenar gordura é o **tecido adiposo**. É nele que esses poluentes se acumulam. Resposta **D**.\n\nPor isso animais do topo da cadeia alimentar, que comem muitas presas e têm muita gordura (focas, baleias, aves marinhas), costumam ter concentrações altas desses poluentes.",
        {"A": "O tecido ósseo é rico em sais de cálcio e fosfato. Acumula metais como chumbo e estrôncio, não poluentes apolares lipossolúveis.",
         "B": "O tecido nervoso tem lipídios (bainha de mielina) e pode ser afetado por esses poluentes, mas não é o tecido de **armazenamento** de gordura; o acúmulo preferencial ocorre no adiposo.",
         "C": "O epitelial reveste e protege superfícies. Não é especializado em guardar lipídios.",
         "E": "O sangue é majoritariamente água (plasma). Ele transporta esses poluentes, mas eles se depositam onde há gordura."},
        "Quando o texto disser **apolar** ou **lipossolúvel**, pense em **gordura**: tecido adiposo nos animais.",
        [rec("tecido_adiposo", "correta"), rec("bioacumulacao", "analise"), rec("microplastico", "enunciado"), rec("desc105", "analise", "Descomplica"), rec("qc105", "B", "QConcursos")],
        [cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Microplásticos associados a poluentes orgânicos persistentes"),
         cl(BIO, "Moléculas, células e tecidos", "Principais tecidos animais e vegetais", "Tecido adiposo como reservatório de substâncias lipossolúveis"),
         cl(QUI, "Materiais, suas propriedades e usos", "Polaridade de moléculas", "Afinidade de poluentes apolares por lipídios")],
        "**Objetivo:** relacionar a polaridade de um poluente ao tecido onde ele se acumula.\n\n**O que facilita:** o texto dá as palavras-chave (\"apolares\", \"lipossolúveis\").\n\n**O que dificulta:** o tecido nervoso, rico em lipídios e associado a efeitos tóxicos, é a alternativa mais atraente depois da correta.\n\n**Dados do INEP:** H10 (analisar perturbações ambientais, identificando fontes, transporte e(ou) destino dos poluentes ou prevendo efeitos em sistemas naturais, produtivos ou sociais); dificuldade alta (nota 625).",
        "Misture óleo, água e algumas gotas de corante solúvel em óleo (ou caneta marca-texto dissolvida): o corante fica no óleo. Associe o óleo ao tecido adiposo e a água ao sangue. Depois discuta bioacumulação e biomagnificação ao longo da cadeia alimentar.",
        "Pesquisadores brasileiros já identificaram microplásticos em órgãos humanos, inclusive no cérebro; a preocupação com esses resíduos levou a debates internacionais sobre um tratado global contra a poluição plástica.",
        recp("tecido_adiposo", "bioacumulacao", "microplastico", "magnificacao"),
        (DESC.format(s=DS[105]), QC.format(s="5e9337cf-d8"))),
    "106": mc(
        "No raio X do aeroporto, os passageiros precisam **tirar o notebook** da mochila e passá-lo sozinho pela esteira.\n\nA pergunta: qual explicação física justifica esse pedido?",
        "A imagem do raio X se forma porque materiais diferentes **barram** quantidades diferentes de radiação. Materiais leves (tecido, plástico, papel) deixam os raios X passar; materiais **densos** e com átomos pesados (metais, bateria, placas do computador) **absorvem** muito a radiação e aparecem como manchas escuras na tela.\n\nUm notebook dentro da mala vira uma grande \"sombra\" que **esconde o que está na frente ou atrás dele**. Passando-o separado, o operador consegue ver o conteúdo da mala e o próprio computador. Resposta **D**.",
        {"A": "É o contrário: os raios X **interagem muito** com os metais (são absorvidos), e é justamente isso que forma a sombra na imagem.",
         "B": "Raios X não desmagnetizam o disco rígido, e o procedimento não depende de refração. A preocupação é com a imagem, não com dano ao computador.",
         "C": "A dose de raios X de uma inspeção é muito baixa para aquecer os materiais de forma relevante, e a imagem não se forma por reflexão.",
         "E": "Raios X são ionizantes, mas isso não explica o procedimento, e a imagem também não se forma por difração nos componentes."},
        "Raio X funciona como uma \"sombra\": o que é denso barra a radiação e aparece na imagem. Se algo denso cobre outra coisa, a outra coisa some.",
        [rec("raios_x", "correta"), rec("radiografia", "correta"), rec("ass106", "analise", "Plataforma Assaad"), rec("desc106", "B", "Descomplica"), rec("qc106", "analise", "QConcursos")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Ondas em diferentes meios de propagação", "Absorção de raios X por materiais densos e formação de imagem por contraste"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Formação de imagens", "Imagem de raios X como sombra: objetos densos ocultam o que está atrás")],
        "**Objetivo:** explicar uma prática de segurança pela interação dos raios X com a matéria.\n\n**O que facilita:** a ideia de radiografia como \"sombra\" é conhecida pelos exames de ossos.\n\n**O que dificulta:** as alternativas B, C e E usam termos de óptica (refração, reflexão, difração) e efeitos que soam técnicos; quem tem medo de \"radiação estragar o aparelho\" marca B.\n\n**Dados do INEP:** H19 (avaliar métodos, processos ou procedimentos das ciências naturais que contribuam para diagnosticar ou solucionar problemas de ordem social, econômica ou ambiental); dificuldade alta (nota 667).",
        "Lanterna e sombras: ilumine uma folha de papel com objetos atrás (um lápis, uma moeda, um pedaço de plástico transparente). Os alunos veem que o objeto opaco esconde o que está atrás dele. Compare com uma radiografia de mão, em que o osso aparece porque absorve mais.",
        "Aeroportos no exterior têm instalado tomógrafos de bagagem que geram imagens 3D e dispensam tirar notebooks e líquidos da mala; enquanto o equipamento antigo for usado, a regra continua.",
        recp("raios_x", "radiografia"),
        (DESC.format(s=DS[106]), ASS.format(n=106), QC.format(s="5e961304-d8"))),
    "107": mc(
        "Compostos **nitrosos** podem causar mutações e câncer. Eles se formam quando o **nitrito de sódio** (conservante de carnes) reage com **ácido clorídrico (HCl)**: surge o ácido nitroso, que reage com aminas e forma os compostos nitrosos.\n\nA pergunta: em que órgão esse processo começa?",
        "O processo precisa de **ácido clorídrico**. No corpo, o órgão que produz HCl é o **estômago**: as células da parede gástrica secretam o ácido do suco gástrico. Quando a carne com nitrito chega ao estômago, encontra o HCl e as aminas dos alimentos, e a formação dos compostos nitrosos começa ali. Resposta **E**.",
        {"A": "O rim filtra o sangue e produz urina. Não secreta HCl nem recebe o alimento.",
         "B": "O fígado processa substâncias que já foram absorvidas, mas não produz HCl. A reação com o ácido começa antes, no estômago.",
         "C": "No intestino o meio é neutralizado (o suco pancreático e a bile tornam o meio menos ácido). O HCl vem do estômago.",
         "D": "O pâncreas lança bicarbonato no intestino, que **neutraliza** a acidez. Não produz HCl."},
        "Procure no enunciado o **reagente que o corpo fornece** (aqui, HCl) e pergunte que órgão o produz.",
        [rec("nitrito", "enunciado"), rec("conservantes", "dica"), rec("ass107", "analise", "Plataforma Assaad"), rec("desc107", "D", "Descomplica"), rec("pol107", "correta", "Poliedro"), rec("qc107", "analise", "QConcursos")],
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Digestão: secreção de ácido clorídrico no estômago"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Neoplasias e a influência de fatores ambientais", "Compostos nitrosos formados a partir de nitrito como agentes mutagênicos"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química nos alimentos", "Nitrito de sódio como conservante e formação de nitrosaminas")],
        "**Objetivo:** relacionar uma reação química descrita no texto com a fisiologia do sistema digestório.\n\n**O que facilita:** o HCl é conteúdo clássico de digestão.\n\n**O que dificulta:** o tema \"câncer\" e \"substância tóxica\" puxa o aluno para o fígado (órgão associado a desintoxicação) ou para o intestino (onde ocorre a maior parte da absorção).\n\n**Dados do INEP:** H29 (interpretar experimentos ou técnicas que utilizam seres vivos, analisando implicações para o ambiente, a saúde, a produção de alimentos, matérias primas ou produtos industriais); dificuldade mediana (nota 606).",
        "Peça que os alunos tragam rótulos de embutidos (salsicha, presunto, salame) e procurem o nitrito ou nitrato (INS 250, 251, 252). Discuta por que o conservante é usado (evita bactérias perigosas, como a do botulismo) e o risco do consumo frequente.",
        "A Organização Mundial da Saúde classifica as carnes processadas como cancerígenas para humanos, e os compostos formados a partir de nitritos estão entre os mecanismos discutidos para esse risco.",
        recp("nitrito", "conservantes"),
        (DESC.format(s=DS[107]), ASS.format(n=107), POL.format(n=107), QC.format(s="5e98ee18-d8"))),
    "108": mc(
        "Os **sistemas agroflorestais (SAFs)** recuperam áreas degradadas, como pastos antigos. Primeiro, árvores nativas são plantadas junto com feijão, milho, mandioca e abóbora; depois entram trepadeiras e arbustos. Com o tempo, a comunidade de plantas muda aos poucos e a **diversidade aumenta**.\n\nA pergunta: a que processo natural essas mudanças graduais se assemelham?",
        "Na natureza, uma área nua ou degradada é ocupada primeiro por espécies **pioneiras**, que mudam o ambiente (sombra, matéria orgânica no solo) e abrem espaço para outras espécies. A comunidade vai ficando mais complexa e mais diversa, até chegar a uma comunidade estável (clímax). Esse conjunto de mudanças graduais ao longo do tempo é a **sucessão ecológica**. O SAF imita esse processo de forma planejada. Resposta **B**.",
        {"A": "Rotação de culturas é uma **técnica agrícola**: alternar plantações na mesma área ao longo das safras. Não é um processo natural e não descreve aumento gradual da diversidade.",
         "C": "Coevolução é a evolução recíproca de duas espécies que interagem (como flor e polinizador), ao longo de muitas gerações. Não é a mudança de uma comunidade num terreno.",
         "D": "Adaptação por seleção natural acontece em **populações**, ao longo de gerações. O texto descreve mudanças na **comunidade** em poucos anos.",
         "E": "Convergência adaptativa é quando espécies não aparentadas ficam parecidas por viverem em ambientes semelhantes (como golfinho e tubarão). Não tem relação com o texto."},
        "Mudança **gradual** na **composição de espécies** de um lugar, com **aumento de diversidade** ao longo do tempo = **sucessão ecológica**. Processos evolutivos (seleção, coevolução, convergência) falam de populações e gerações.",
        [rec("sucessao", "correta"), rec("climax", "analise"), rec("agrofloresta", "enunciado"), rec("ass108", "D", "Plataforma Assaad"), rec("desc108", "analise", "Descomplica")],
        [cl(BIO, "Ecologia e ciências ambientais", "A comunidade biológica: teia alimentar, sucessão e comunidade clímax", "Sistemas agroflorestais como sucessão ecológica planejada"),
         cl(BIO, "Ecologia e ciências ambientais", "Conservação e recuperação de ecossistemas", "Recuperação de pastagens degradadas com SAFs")],
        "**Objetivo:** reconhecer a sucessão ecológica num contexto de manejo agrícola.\n\n**O que facilita:** o texto descreve com clareza as etapas e o aumento de diversidade.\n\n**O que dificulta:** a menção a culturas agrícolas pode levar à rotação de culturas (A); os termos evolutivos (C, D, E) atraem quem confunde mudança de comunidade com evolução.\n\n**Dados do INEP:** H4 (avaliar propostas de intervenção no ambiente, considerando a qualidade da vida humana ou medidas de conservação, recuperação ou utilização sustentável da biodiversidade); dificuldade alta (nota 661).",
        "Mostre fotos de uma área de pasto abandonado em diferentes anos (ou de um terreno baldio da cidade). Os alunos listam o que aparece primeiro (capim, ervas), depois (arbustos) e por último (árvores), e comparam com o plano de um SAF.",
        "A Embrapa e cooperativas da Amazônia, como a de Tomé-Açu (PA), são referências em sistemas agroflorestais que combinam renda (cacau, açaí, pimenta) com recuperação florestal.",
        recp("sucessao", "climax", "agrofloresta", "restauracao"),
        (DESC.format(s=DS[108]), ASS.format(n=108))),
    "109": mc(
        "Os músculos esqueléticos têm dois tipos principais de fibras:\n- **vermelhas (lentas):** muitas mitocôndrias e muitos vasos sanguíneos;\n- **brancas (rápidas):** poucas mitocôndrias e menos sangue.\n\nA pergunta: um atleta com **mais fibras brancas** teria vantagem em qual prova olímpica?",
        "Mitocôndria e sangue (oxigênio) servem para a **respiração aeróbica**, que produz energia por muito tempo: é o que as fibras **vermelhas** fazem bem, garantindo resistência.\n\nAs fibras **brancas**, com poucas mitocôndrias, contraem-se **rápido e com força**, usando principalmente vias anaeróbicas, mas **cansam logo**. Servem para esforços **curtos e explosivos**.\n\nEntre as provas, a única de explosão curta é o **salto em altura**. Resposta **B**.",
        {"A": "O triatlo (natação, ciclismo e corrida) dura horas: depende de resistência, ou seja, de fibras vermelhas.",
         "C": "A marcha atlética é prova longa (20 km ou mais), de resistência aeróbica.",
         "D": "A maratona aquática tem 10 km em águas abertas: prova de resistência, típica de fibras vermelhas.",
         "E": "O ciclismo de estrada dura horas e exige resistência aeróbica."},
        "**Muitas mitocôndrias + muito sangue** = energia aeróbica = **resistência** (provas longas). **Poucas mitocôndrias** = força rápida que cansa logo = **explosão** (saltos, arremessos, 100 m).",
        [rec("musc_esq", "correta"), rec("tecido_muscular", "dica"), rec("ass109", "analise", "Plataforma Assaad"), rec("desc109", "correta", "Descomplica")],
        [cl(BIO, "Moléculas, células e tecidos", "Principais tecidos animais e vegetais", "Fibras musculares esqueléticas lentas (vermelhas) e rápidas (brancas)"),
         cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Metabolismo aeróbico × anaeróbico no músculo"),
         cl(BIO, "Qualidade de vida das populações humanas", "Exercícios físicos e vida saudável", "Tipo de fibra muscular e modalidade esportiva")],
        "**Objetivo:** relacionar a estrutura das fibras musculares (mitocôndrias, irrigação) com o tipo de esforço físico.\n\n**O que facilita:** quatro das cinco provas são claramente de longa duração; o salto em altura destoa.\n\n**O que dificulta:** quem associa \"atleta olímpico\" a esforço prolongado, ou confunde qual fibra é rica em mitocôndrias, pode inverter a relação.\n\n**Dados do INEP:** H14 (identificar padrões em fenômenos e processos vitais dos organismos, como manutenção do equilíbrio interno, defesa, relações com o ambiente, sexualidade, entre outros); dificuldade mediana (nota 614).",
        "Compare a carne branca do peito do frango (ave que quase não voa, esforços curtos) com a carne escura da coxa (usada o tempo todo para andar). Pergunte aos alunos qual dos dois músculos tem mais fibras vermelhas e por quê.",
        "Nos Jogos Olímpicos de Paris, em 2024, as provas de salto e de velocidade e as de longa distância (como a maratona aquática no rio Sena) ilustram os dois extremos de exigência muscular.",
        recp("musc_esq", "tecido_muscular"),
        (DESC.format(s=DS[109]), ASS.format(n=109))),
    "110": mc(
        "As **corais-verdadeiras** são peçonhentas; as **falsas-corais** não têm peçonha. As duas têm um padrão de cores muito parecido (anéis vermelhos, pretos e brancos ou amarelos), como mostram as fotos.\n\nA pergunta: que vantagem essa semelhança traz para a **falsa-coral**?",
        "Predadores que encontram uma coral-verdadeira, ou que têm aversão inata ao padrão, passam a **evitar** serpentes com aquelas cores. A falsa-coral, mesmo inofensiva, se aproveita desse \"aviso\": parecida com a perigosa, ela é atacada **menos vezes**. Esse tipo de semelhança, em que uma espécie inofensiva imita uma perigosa, chama-se **mimetismo batesiano**. Resposta **D**.",
        {"A": "As cores vistosas não ajudam a capturar presas; ao contrário, deixam a serpente mais visível. A vantagem é contra predadores.",
         "B": "Parecer com outra espécie não diminui a competição por alimento ou abrigo; se as duas usassem os mesmos recursos, a semelhança não mudaria isso.",
         "C": "Corais-verdadeiras e falsas-corais são de gêneros diferentes e não se cruzam. A semelhança é de aparência, não de parentesco próximo.",
         "E": "A semelhança com **outra** espécie poderia até confundir o encontro de parceiros, e não otimizá-lo."},
        "Quando uma espécie **inofensiva** se parece com uma **perigosa**, a vantagem quase sempre é **escapar de predadores** (mimetismo).",
        [rec("mim_bates", "correta"), rec("mimetismo", "dica"), rec("antipredatoria", "analise"), rec("ass110", "C", "Plataforma Assaad"), rec("desc110", "analise", "Descomplica")],
        [cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Mimetismo batesiano entre falsas-corais e corais-verdadeiras"),
         cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Coloração de advertência e proteção contra predadores")],
        "**Objetivo:** reconhecer o mimetismo como adaptação que reduz a predação.\n\n**O que facilita:** o texto informa qual espécie é perigosa e qual não é.\n\n**O que dificulta:** quase nada; é o item mais fácil do lote.\n\n**Observação:** o texto afirma que a semelhança traz vantagem às duas espécies; a pergunta, porém, se restringe à falsa-coral, o que evita a discussão sobre a vantagem para a verdadeira.\n\n**Dados do INEP:** H28 (associar características adaptativas dos organismos com seu modo de vida ou com seus limites de distribuição em diferentes ambientes, em especial em ambientes brasileiros); dificuldade fácil (nota 507).",
        "Mostre pares de imagens de mimetismo (falsa-coral × coral, mosca-de-flor × vespa, borboleta-vice-rei × monarca) e peça que os alunos descubram qual é o \"modelo\" perigoso e qual é a \"cópia\". Discuta por que, na prática, não se deve diferenciar coral verdadeira de falsa só pelas cores.",
        "O Instituto Butantan e outros centros recomendam tratar qualquer cobra-coral como perigosa: a diferença entre verdadeira e falsa exige exame de especialista, e o soro antielapídico é o tratamento para picadas de coral-verdadeira.",
        recp("mim_bates", "mimetismo", "antipredatoria", "soro_antiofidico"),
        (DESC.format(s=DS[110]), ASS.format(n=110))),
}

if __name__ == "__main__":
    salvar(PROVA, F)
