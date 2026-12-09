#!/usr/bin/env python3
"""ENEM 2017, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 46 a 55."""
from base import cl, mc, salvar
from r2017reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar

registrar()
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
FOR = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
EST = "Características e transformações das estruturas produtivas"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
HC = "História: períodos e historiografia (complemento)"
FC = "Filosofia: períodos e temas (complemento)"
SC = "Sociologia: conceitos e temas (complemento)"

F = {
    "46": mc(
        "Texto sobre o império africano do Mali no século XIV: Tombuctu era centro de um comércio internacional (sal, escravos, marfim), com grande comércio de livros de história, medicina, astronomia e matemática e muitos estudantes. Um provérbio dizia: \"**O sal vem do norte, o ouro vem do sul**, mas as palavras de Deus e os tesouros da sabedoria vêm de Tombuctu\".\n\nA pergunta: o que explica o dinamismo e a importância histórica dessa cidade naquele período?",
        "O provérbio mostra que mercadorias de várias direções passavam por Tombuctu: sal do Saara (norte), ouro das regiões ao sul. A cidade era um ponto de encontro das rotas de caravanas que cruzavam o deserto. Sua força vinha da **posição relativa nas redes de circulação**. Resposta **C**.",
        {"A": "Tombuctu era o contrário de isolada: ligava o Saara às regiões do sul.",
         "B": "O sal e o ouro vinham de outras regiões; a riqueza vinha de comerciar, não de extrair recursos no local.",
         "D": "No século XIV ainda não existia o tráfico atlântico de escravizados, que começa com a expansão marítima europeia no século XV.",
         "E": "O texto não fala de disputa entre reinos; fala de comércio e saber."},
        "O provérbio cita o norte e o sul. O que isso diz sobre o lugar de Tombuctu no mapa do comércio?",
        recs(46),
        [cl(HIS, DIV, "História cultural dos povos africanos", "Império do Mali e Tombuctu: rotas transaarianas"),
         cl(GEO, EST, "Diferentes formas de organização da produção", "Cidade como nó de redes comerciais")],
        "**Objetivo:** explicar a importância de uma cidade pela sua posição em redes de comércio.\n\n**O que facilita:** o provérbio dá a pista geográfica.\n\n**O que dificulta:** D atrai quem associa África a tráfico de escravizados, sem notar a data (século XIV)."
        + inep(46),
        "Mostre um mapa das rotas transaarianas e peça que a turma localize Tombuctu, as minas de sal do deserto e as regiões de ouro ao sul.",
        "Os manuscritos antigos de Tombuctu, ameaçados durante a ocupação da cidade por grupos armados em 2012, viraram símbolo da defesa do patrimônio africano; a cidade é Patrimônio Mundial da Unesco.",
        recsp(46),
        fontes(46)),
    "47": mc(
        "Texto da revista *Afro-Ásia*: depois da Declaração Universal dos Direitos Humanos (ONU, 1948), a Unesco publicou estudos de cientistas de todo o mundo que **desqualificaram as doutrinas racistas e demonstraram a unidade do gênero humano**. Desde então, a maioria dos cientistas europeus passou a reconhecer o caráter discriminatório da \"pretensa superioridade racial do homem branco\" e a condenar as aberrações cometidas em seu nome.\n\nA pergunta: que acontecimento recente motivou essa posição da Unesco?",
        "As \"aberrações cometidas em nome da superioridade racial\" mais próximas de 1948 foram as do nazismo: a perseguição e o extermínio de judeus, ciganos, eslavos e outros grupos em guetos e campos de concentração, o Holocausto. Resposta **D**.",
        {"A": "O ataque a Pearl Harbor foi um episódio militar da Segunda Guerra, sem relação com doutrinas racistas.",
         "B": "A Guerra Fria opôs blocos políticos e econômicos, não raças.",
         "C": "A morte de soldados em combate é tragédia da guerra, mas não resulta de teorias de superioridade racial.",
         "E": "As bombas atômicas são outro horror da guerra, mas a resposta da Unesco foi contra o racismo científico."},
        "O texto fala de \"superioridade racial\". Que regime, nos anos 1930 e 1940, transformou essa ideia em política de extermínio?",
        recs(47, ("raca_humana", "analise")),
        [cl(HIS, FOR, "Os sistemas totalitários na Europa do século XX", "Holocausto e a reação contra o racismo científico"),
         cl(SOC, SC, "Relações étnico-raciais", "Unesco e a crítica ao conceito biológico de raça")],
        "**Objetivo:** relacionar uma ação internacional do pós-guerra ao seu contexto histórico.\n\n**O que facilita:** as palavras \"doutrinas racistas\" e \"superioridade racial\".\n\n**O que dificulta:** todas as alternativas são fatos reais da Segunda Guerra; é preciso escolher o que tem relação com racismo."
        + inep(47),
        "Leia com a turma o artigo 1º da Declaração Universal dos Direitos Humanos e relacione com os estudos da Unesco sobre raça, que inspiraram pesquisas também no Brasil.",
        "A genética atual confirma a unidade da espécie humana: a variação genética entre populações é pequena e não sustenta a ideia de raças biológicas.",
        recsp(47, "raca_humana"),
        fontes(47)),
    "48": mc(
        "Texto de James Rachels sobre Jeremy Bentham: a moralidade \"não é uma questão de agradar a Deus, muito menos de fidelidade a regras abstratas\"; é \"a tentativa de criar a **maior quantidade de felicidade possível** neste mundo\". Ao decidir o que fazer, devemos perguntar qual conduta promoveria a maior felicidade para todos os afetados.\n\nA pergunta: com que estão em conformidade esses parâmetros de ação?",
        "Para Bentham (utilitarismo), a ação certa é a que, calculadas as consequências, gera mais felicidade para mais gente. É um critério prático, voltado para resultados: uma **racionalidade de caráter pragmático**. Resposta **D**.",
        {"A": "O utilitarismo não é uma ciência positivista; é uma teoria moral baseada nas consequências.",
         "B": "Bentham rejeita justamente a \"fidelidade a regras abstratas\".",
         "C": "Ele afasta a religião como fundamento da moral, mas não propõe transgredir comportamentos religiosos.",
         "E": "Não é seguir as paixões: é calcular racionalmente o que trará mais felicidade."},
        "Bentham pede que a pessoa \"pergunte\" e \"calcule\" qual ação traz mais felicidade. Isso é emoção ou razão? Voltada para princípios ou para resultados?",
        recs(48),
        [cl(FIL, FC, "Ética e moral", "Utilitarismo de Bentham: maior felicidade para o maior número"),
         cl(FIL, FC, "Filosofia moderna", "Ética consequencialista")],
        "**Objetivo:** reconhecer as características da ética utilitarista.\n\n**O que facilita:** o texto é claro sobre o critério (maior felicidade).\n\n**O que dificulta:** \"pragmático\" pode ser palavra pouco conhecida (quer dizer voltado para a prática e para os resultados)."
        + inep(48),
        "Proponha o dilema do bonde (desviar o trem para salvar cinco e matar um?) e peça que a turma responda como Bentham responderia.",
        "Decisões de políticas públicas, como a escolha de quem vacinar primeiro numa pandemia, costumam usar raciocínios utilitaristas (salvar o maior número de vidas).",
        recsp(48),
        fontes(48)),
    "49": mc(
        "Texto de Luiz Roberto Salinas Fortes: \"Fala-se muito nos dias de hoje em direitos do homem\". Foi em 1789 que uma Assembleia Constituinte proclamou em Paris a **Declaração dos Direitos do Homem e do Cidadão**, preparada por uma mudança nas ideias e mentalidades: o **Iluminismo**.\n\nA pergunta: correlacionando os tempos históricos, o texto apresenta uma concepção de pensamento (o Iluminismo) que tem como uma de suas bases o quê?",
        "A Declaração de 1789 afirma que \"os homens nascem e permanecem livres e iguais em direitos\". O Iluminismo defendia que todos são iguais perante a lei, contra os privilégios de nascimento do Antigo Regime. A base é a **universalização do princípio da igualdade civil**. Resposta **E**.",
        {"A": "Alguns iluministas pensaram a educação, mas o texto liga o Iluminismo à Declaração de direitos, não à escola.",
         "B": "O Iluminismo criticou a autoridade da Igreja e defendeu a razão; não atualizou a moral cristã.",
         "C": "O Iluminismo combateu os privilégios aristocráticos.",
         "D": "O Iluminismo valorizou a ciência, mas a Declaração citada trata de direitos, e a ideia central ligada a ela é a igualdade."},
        "Qual é o assunto da Declaração de 1789? Que princípio ela estende a todos os cidadãos?",
        recs(49),
        [cl(HIS, FOR, "Revoluções sociais e políticas na Europa Moderna", "Iluminismo e a Declaração dos Direitos do Homem e do Cidadão"),
         cl(FIL, FC, "Filosofia política", "Igualdade civil como princípio iluminista")],
        "**Objetivo:** relacionar o Iluminismo aos direitos proclamados na Revolução Francesa.\n\n**O que facilita:** o texto liga diretamente Iluminismo e direitos do homem.\n\n**O que dificulta:** D é uma característica verdadeira do Iluminismo, mas não é a que o texto destaca."
        + inep(49),
        "Leia com a turma o artigo 1º da Declaração de 1789 e o artigo 5º da Constituição brasileira de 1988 e compare.",
        "Debates atuais sobre igualdade perante a lei, como o fim de privilégios de foro ou de aposentadorias especiais, retomam a ideia iluminista de igualdade civil.",
        recsp(49),
        fontes(49)),
    "50": mc(
        "Artigo 231 da Constituição de 1988: \"São reconhecidos aos índios sua organização social, costumes, línguas, crenças e tradições, e **os direitos originários sobre as terras que tradicionalmente ocupam**, competindo à União demarcá-las, proteger e fazer respeitar todos os seus bens.\"\n\nA pergunta: a persistência das reivindicações pela aplicação desse artigo se explica pela vinculação histórica fundamental entre o quê?",
        "Para os povos indígenas, a terra não é só um bem econômico: é onde vivem a organização social, a língua, as crenças e as tradições que o próprio artigo reconhece. Sem território, a cultura não sobrevive. Por isso as demarcações seguem sendo reivindicadas: o vínculo é entre **espaço e sobrevivência cultural**. Resposta **C**.",
        {"A": "O artigo protege culturas específicas; não trata de mistura entre etnias.",
         "B": "O artigo reconhece direitos próprios dos povos indígenas (diferença), não apenas a igualdade jurídica geral.",
         "D": "O artigo não fala de educação ambiental nem de progresso.",
         "E": "A terra indígena não é reivindicada para modernização econômica, e sim para garantir o modo de vida."},
        "O artigo junta, numa mesma frase, cultura (costumes, línguas, crenças) e terra. Por que as duas coisas aparecem juntas?",
        recs(50),
        [cl(HIS, DIV, "História dos povos indígenas e a formação sócio-cultural brasileira", "Terras indígenas e direitos originários (art. 231)"),
         cl(SOC, FOR, "A luta pela conquista de direitos pelos cidadãos", "Demarcação de terras e sobrevivência cultural")],
        "**Objetivo:** compreender a relação entre território e cultura nos direitos indígenas.\n\n**O que facilita:** o artigo cita cultura e terra juntas.\n\n**O que dificulta:** B soa como princípio constitucional, mas o artigo trata de direitos específicos."
        + inep(50),
        "Peça que a turma pesquise uma terra indígena do próprio estado: quando foi demarcada, quantas pessoas vivem nela e que conflitos enfrenta.",
        "A tese do marco temporal para demarcação de terras indígenas foi julgada inconstitucional pelo STF em 2023, mas o tema continua em disputa no Congresso.",
        recsp(50),
        fontes(50)),
    "51": mc(
        "Fotografia em cartão de visita (1860): Augusto Gomes Leal, menino branco bem vestido, apoiado no ombro da ama de leite Mônica, mulher negra escravizada, sentada, com vestido escuro e postura séria. O menino se encosta nela, com o braço sobre o braço dela; ela olha para a câmera.\n\nA pergunta: como a fotografia é indício da cultura escravista no Brasil?",
        "A foto mostra proximidade afetiva (o menino encostado em quem o amamentou e criou) e, ao mesmo tempo, hierarquia: ela é escravizada, está ali como parte da \"propriedade\" da família, e o retrato foi feito para os senhores. Expressa a **ambiguidade do trabalho doméstico da ama de leite, com proximidade e subordinação em relação aos senhores**. Resposta **A**.",
        {"B": "A escravizada não está integrada aos valores das classes médias; ela é mantida em posição subordinada.",
         "C": "A roupa é a que os senhores escolheram para a foto; não indica melhores condições de vida dos escravizados.",
         "D": "Amas de leite cuidavam e amamentavam, mas não davam educação letrada às crianças.",
         "E": "A foto não mostra intenção de \"superar a mestiçagem\"; mostra convivência marcada pela hierarquia."},
        "Repare na posição de cada um na foto. O que mostra afeto? O que mostra a diferença de lugar social?",
        recs(51),
        [cl(HIS, HC, "Brasil Império", "Amas de leite e a escravidão doméstica no século XIX"),
         cl(HIS, HC, "Historiografia e fontes históricas", "Fotografia como fonte histórica")],
        "**Objetivo:** interpretar uma fotografia como fonte histórica.\n\n**O que facilita:** a legenda identifica a ama de leite e a data.\n\n**O que dificulta:** C se apoia num detalhe visual (a roupa) e tira uma conclusão errada."
        + inep(51),
        "Mostre outras fotos de amas de leite com crianças brancas do século XIX e peça que a turma discuta quem encomendava essas fotos e por quê.",
        "Estudos sobre o trabalho doméstico no Brasil apontam a herança da escravidão na profissão, ainda exercida majoritariamente por mulheres negras, segundo o IBGE.",
        recsp(51),
        fontes(51)),
    "52": mc(
        "Texto sobre o Entorno do Distrito Federal: como outras aglomerações e regiões metropolitanas do país, tem **um centro dinâmico e desenvolvido**, onde se concentram empregos e serviços, e **uma periferia que concentra a população de baixa renda**, com acesso restrito às atividades produtivas, aos serviços sociais e à infraestrutura básica.\n\nA pergunta: a organização interna desse aglomerado urbano resulta de que processo?",
        "Ricos e serviços no centro; pobres, com pouca infraestrutura, na periferia. A separação dos grupos sociais no espaço da cidade, conforme a renda, é a **segregação socioespacial**. Resposta **D**.",
        {"A": "Expansão vertical é o crescimento com prédios altos; o texto fala de separação entre centro e periferia.",
         "B": "Polarização nacional seria a atração exercida pela cidade sobre o país; o texto descreve a organização **interna** do aglomerado.",
         "C": "Emancipação municipal é a criação de novos municípios; não explica a desigualdade descrita.",
         "E": "O texto não trata de regras de comércio."},
        "O texto divide a cidade em duas partes. O que separa quem mora em cada uma?",
        recs(52),
        [cl(GEO, FOR, "Vida urbana", "Segregação socioespacial no Entorno do DF"),
         cl(SOC, SC, "Desigualdade e estratificação social", "Centro e periferia nas metrópoles")],
        "**Objetivo:** identificar o processo de segregação socioespacial a partir de uma descrição.\n\n**O que facilita:** o texto descreve claramente centro x periferia.\n\n**O que dificulta:** B usa \"polarização\", palavra que lembra \"polo\" e \"centro\"."
        + inep(52),
        "Peça que a turma marque num mapa da cidade onde ficam os empregos, hospitais e universidades e onde moram as famílias de menor renda; depois, calculem o tempo de deslocamento.",
        "O tempo gasto no transporte entre periferia e centro é um dos temas centrais do debate sobre mobilidade urbana nas metrópoles brasileiras.",
        recsp(52),
        fontes(52)),
    "53": mc(
        "Notícia de *O Globo* (2013): México, Colômbia, Peru e Chile criaram em 2012 a **Aliança do Pacífico** e eliminaram, em 2013, as tarifas aduaneiras de 90% dos produtos comercializados entre eles.\n\nA pergunta: que objetivo econômico o acordo teve para os países-membros?",
        "Sem tarifas entre si, os países barateiam insumos e produtos, integram cadeias produtivas e ganham escala para vender juntos ao resto do mundo (a Ásia, do outro lado do Pacífico). O objetivo é **fomentar a competitividade no mercado externo**. Resposta **B**.",
        {"A": "O texto trata de tarifas sobre mercadorias, não de circulação de trabalhadores.",
         "C": "Acordos de livre comércio costumam atrair, não restringir, investimentos de multinacionais.",
         "D": "Não há menção a câmbio nem a subsídios agrícolas.",
         "E": "Zerar tarifas não é o mesmo que reduzir a fiscalização alfandegária."},
        "O que acontece com os preços quando os impostos de importação caem? Isso ajuda a vender mais para quem?",
        recs(53),
        [cl(GEO, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Blocos econômicos: Aliança do Pacífico"),
         cl(GEO, FOR, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Integração regional na América Latina")],
        "**Objetivo:** reconhecer objetivos econômicos de um acordo de livre comércio.\n\n**O que facilita:** a informação da eliminação de tarifas.\n\n**O que dificulta:** A confunde zona de livre comércio com mercado comum (que inclui circulação de pessoas)."
        + inep(53),
        "Compare com a turma a Aliança do Pacífico e o Mercosul: membros, objetivos, grau de integração.",
        "A Aliança do Pacífico mantém negociações com países da Ásia e da Oceania; o acordo Mercosul-União Europeia, negociado por mais de duas décadas, mostra como esses processos podem ser longos.",
        recsp(53),
        fontes(53)),
    "54": mc(
        "Tabela (*Introdução à hidrogeografia*) com a % de chuva retida no local e escoada, por tipo de área: bacias naturais/florestas, **80 a 100% retida** e 0 a 20% escoada; ocupação agrícola, 40 a 60% e 40 a 60%; ocupação residencial, 40 a 50% e 50 a 60%; ocupação urbana pesada, 0 a 10% retida e **90 a 100% escoada**.\n\nA pergunta: as áreas com maior cobertura vegetal têm potencial de intensificar qual processo?",
        "Nas florestas, quase toda a chuva fica no local: a vegetação segura a água e o solo a absorve. Essa água infiltrada desce até os reservatórios subterrâneos. A cobertura vegetal intensifica a **recarga dos aquíferos**. Resposta **E**.",
        {"A": "A erosão laminar é causada pela água que escorre; nas florestas o escoamento é mínimo (0 a 20%).",
         "B": "Intemperismo físico depende de variação de temperatura e não é medido pela tabela.",
         "C": "Enchentes acontecem onde a água escoa muito: nas áreas urbanas (90 a 100% escoada), não nas florestas.",
         "D": "A compactação do solo é causada pela ocupação humana e reduz a infiltração; é o contrário do que a floresta faz."},
        "Para onde vai a água que fica retida no local? Pense no que existe debaixo do solo.",
        recs(54),
        [cl(GEO, DOM, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Cobertura vegetal, infiltração e recarga de aquíferos"),
         cl(GEO, DOM, "As questões ambientais contemporâneas", "Impermeabilização urbana e escoamento superficial")],
        "**Objetivo:** interpretar uma tabela e relacionar infiltração e recarga de aquíferos.\n\n**O que facilita:** os números da floresta são extremos (80 a 100%).\n\n**O que dificulta:** C (enchente) aparece porque a tabela fala de escoamento; o aluno precisa ver que a enchente está ligada às áreas urbanas, não às florestas."
        + inep(54),
        "Faça o experimento: regue duas bandejas de terra, uma com grama ou serragem e outra compactada, e meça quanta água escorre em cada uma.",
        "Cidades brasileiras têm adotado \"jardins de chuva\" e calçadas permeáveis para aumentar a infiltração e reduzir alagamentos.",
        recsp(54),
        fontes(54)),
    "55": mc(
        "Texto de Igo Lepsch sobre solos: o desgaste acelerado ocorre se o agricultor não combater suas causas, como o **empobrecimento químico e a lixiviação** (lavagem vertical de nutrientes pela água que se infiltra) e a retirada de nutrientes pelas colheitas. \"Os nutrientes retirados, quando não repostos, são comumente substituídos por elementos tóxicos, como, por exemplo, **o alumínio**.\"\n\nA pergunta: que consequência essa dinâmica gera para o solo agricultável?",
        "Quando a chuva e as colheitas levam embora os nutrientes básicos (cálcio, magnésio, potássio), sobra espaço para elementos como o alumínio, e o solo fica ácido. A consequência é a **elevação da acidez**. Por isso, no Brasil, é comum corrigir o solo com calcário (calagem). Resposta **A**.",
        {"B": "Salinização acontece sobretudo em áreas secas irrigadas, onde a água evapora e deixa sais; o texto fala de lavagem de nutrientes pela chuva.",
         "C": "Voçorocas são grandes buracos de erosão causados pela água que escorre na superfície; o texto fala de processo químico e vertical.",
         "D": "Remoção da camada superior é erosão (laminar), processo físico; o texto trata de perda química de nutrientes.",
         "E": "Escoamento superficial é água correndo por cima do solo; a lixiviação é a água descendo por dentro dele."},
        "O texto termina citando o alumínio. O que acontece com o solo quando ele perde nutrientes e ganha alumínio?",
        recs(55),
        [cl(GEO, DOM, "As questões ambientais contemporâneas", "Lixiviação, empobrecimento químico e acidificação do solo"),
         cl(GEO, EST, "Produção e transformação dos espaços agrários", "Manejo do solo agrícola: calagem")],
        "**Objetivo:** relacionar lixiviação e perda de nutrientes à acidificação do solo.\n\n**O que facilita:** a menção ao alumínio, elemento tóxico.\n\n**O que dificulta:** as alternativas C, D e E tratam de erosão, tema mais conhecido; é preciso perceber que o texto fala de processo químico."
        + inep(55),
        "Com papel de tornassol ou um kit simples, meça o pH de amostras de solo de lugares diferentes (horta, terreno baldio, jardim) e compare.",
        "A correção da acidez com calcário foi um dos fatores que permitiram a expansão da agricultura no Cerrado, cujos solos naturais são muito ácidos.",
        recsp(55),
        fontes(55)),
}

salvar(PROVA, F)
