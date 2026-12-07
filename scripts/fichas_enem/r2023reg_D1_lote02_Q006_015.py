#!/usr/bin/env python3
"""ENEM 2023, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 6 a 15."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_regular_D1_CD1"
LP, EF = "Língua Portuguesa", "Educação Física"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
PSOC = "produção literária e processo social"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
MACRO = ("Estudo dos aspectos linguísticos em diferentes textos", "organização da macroestrutura semântica e a articulação entre ideias e proposições (relações lógico- semânticas)")
DIG = "Estudo dos gêneros digitais"
TXT = "Estudo do texto"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2023/enem-dia-1-prova-azul-05-11-2023-dia-1-azul/questao-{n}-geral-dia-1-azul-enem-2023"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2023/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2023/1dia/enem2023_1dia.pdf"

novo("obj", "Resolução comentada do 1º dia do ENEM 2023 (Curso Objetivo, PDF)", OBJ, "comentario")
SLUG = {
    6: "sessao-comite-olimpico-internacional-col-aprovou-uma-mudanca-historica-e-inedita-no-lema",
    7: "nesse-texto-os-recursos-expressivos-usados-pela-narradora",
    8: "o-texto-de-agualusa-tematiza-o-preconceito-em-relacao-ao-portugues-brasileiro-com-base-no-trecho-ci",
    9: "propagacao-sistematica-de-informacoes-e-um-fenomeno-recorrente-na-historia-e-no-desenvolvimento-da",
    10: "de-acordo-com-o-texto-analise-de-caracteristicas-da-linguagem-empregada-por-perfis-automatizados",
    11: "considerando-os-procedimentos-argumentativos-utilizados-infere-se-que-o-objetivo-desse-texto-e",
    13: "perante-o-outro-o-eu-lirico-revela-na-forca-das-memorias-evocadas",
    14: "nesse-trecho-conto-o-gosto-dos-moradores-povoado-por-ouvir-novela-de-radio-recontada-por",
    15: "perda-dos-registros-linguisticos-no-incendio-museu-nacional-tem-impacto-potencializado-uma-vez",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
for n in range(6, 16):
    novo(f"pol{n}", f"Questão {n}, caderno azul: gabarito e resolução (Poliedro)", POL.format(n=n), "comentario")
novo("lema", "Lema Olímpico", "https://pt.wikipedia.org/wiki/Lema_Ol%C3%ADmpico", "wikipedia")
novo("coi", "Comitê Olímpico Internacional", "https://pt.wikipedia.org/wiki/Comit%C3%AA_Ol%C3%ADmpico_Internacional", "wikipedia")
novo("escr_afro", "Escritores afro-brasileiros (categoria da Wikipédia)", "https://pt.wikipedia.org/wiki/Categoria:Escritores_afro-brasileiros", "wikipedia")
novo("preconceito_ling", "Preconceito linguístico", "https://pt.wikipedia.org/wiki/Preconceito_lingu%C3%ADstico", "wikipedia")
novo("bagno", "Marcos Bagno", "https://pt.wikipedia.org/wiki/Marcos_Bagno", "wikipedia")
novo("noticia_falsa", "Notícia falsa", "https://pt.wikipedia.org/wiki/Not%C3%ADcia_falsa", "wikipedia")
novo("desinformacao", "Desinformação", "https://pt.wikipedia.org/wiki/Desinforma%C3%A7%C3%A3o", "wikipedia")
novo("milicia_digital", "Milícia digital (robôs e perfis falsos coordenados)", "https://pt.wikipedia.org/wiki/Mil%C3%ADcia_digital", "wikipedia")
novo("pl2630", "Projeto de Lei 2630/2020 (PL das Fake News)", "https://pt.wikipedia.org/wiki/Projeto_de_Lei_2630/2020", "wikipedia")
novo("maio_amarelo", "Maio Amarelo", "https://pt.wikipedia.org/wiki/Maio_Amarelo", "wikipedia")
novo("campanha", "Campanha de conscientização", "https://pt.wikipedia.org/wiki/Campanha_de_conscientiza%C3%A7%C3%A3o", "wikipedia")
novo("romance_epist", "Romance epistolar (inclui a Crônica da casa assassinada)", "https://pt.wikipedia.org/wiki/Romance_epistolar", "wikipedia")
novo("lgbt_lit", "Literatura LGBT do Brasil (cita Timóteo, da Crônica da casa assassinada)", "https://pt.wikipedia.org/wiki/Literatura_LGBT_do_Brasil", "wikipedia")
novo("corpo_baile", "Corpo de Baile, de Guimarães Rosa", "https://pt.wikipedia.org/wiki/Corpo_de_Baile", "wikipedia")
novo("noites_sertao", "Noites do Sertão (livro)", "https://pt.wikipedia.org/wiki/Noites_do_Sert%C3%A3o_(livro)", "wikipedia")
novo("incendio_mn", "Incêndio no Museu Nacional do Rio de Janeiro", "https://pt.wikipedia.org/wiki/Inc%C3%AAndio_no_Museu_Nacional_do_Rio_de_Janeiro", "wikipedia")


def fontes(n):
    f = []
    if n in SLUG:
        f.append(DESC.format(s=SLUG[n]))
    return tuple(f) + (POL.format(n=n), OBJ)


F = {
    "6": mc(
        "A notícia conta que o Comitê Olímpico Internacional (COI) aprovou, por unanimidade, a **primeira mudança** no lema olímpico criado em 1894: ao \"mais rápido, mais alto, mais forte\" foi acrescentada a palavra **\"juntos\"**, para **ressaltar a solidariedade**.\n\nA pergunta: qual foi o objetivo da alteração?",
        "O próprio texto dá o motivo: a palavra \"juntos\" entrou \"para ressaltar a **solidariedade**\". Solidariedade é agir em conjunto, cooperar. A mudança **associa o lema à cooperatividade**. Resposta **D**.",
        {"A": "Não houve \"unificação\" de dois lemas. O lema antigo foi mantido e recebeu uma palavra a mais.",
         "B": "O COI aprovou a mudança, mas o objetivo não era aproximar o lema do comitê. O lema já é do COI.",
         "C": "O lema original já expressava valores do esporte (excelência). O que a mudança acrescenta é a ideia de cooperação, não uma \"junção\" com princípios esportivos.",
         "E": "Os eventos atléticos não são citados como motivo da mudança."},
        "Quando o texto diz **para que** algo foi feito (\"para ressaltar...\"), a resposta está ali. Depois, procure a alternativa que diz o mesmo com outras palavras (solidariedade = cooperatividade).",
        [rec("lema", "correta"), rec("desc6", "analise", "Descomplica"), rec("pol6", "C", "Poliedro")],
        [cl(EF, "Estudo das práticas corporais", "o esporte", "Lema olímpico: inclusão da palavra juntos (solidariedade)"),
         cl(LP, TXT, LEIT, "Notícia esportiva: finalidade de uma mudança")],
        "**Objetivo:** identificar a finalidade de uma mudança relatada numa notícia sobre o esporte.\n\n**O que facilita:** o texto explicita o motivo (\"para ressaltar a solidariedade\").\n\n**O que dificulta:** é preciso perceber que solidariedade e cooperatividade são sinônimos no contexto; C usa vocabulário parecido com o do texto (\"valores do esporte\").\n\n**Dados do INEP:** habilidade H9 de Linguagens; dificuldade fácil (nota equivalente 555).",
        "Compare o lema antigo e o novo e discuta com a turma: o esporte de alto rendimento valoriza mais a competição ou a cooperação? Peça exemplos de atitudes solidárias em competições (atletas que ajudam adversários, pódios divididos).",
        "Em latim, o lema passou a ser *Citius, Altius, Fortius – Communiter*. A mudança foi aprovada às vésperas dos Jogos de Tóquio, adiados pela pandemia de covid-19, num momento em que a ideia de enfrentar dificuldades em conjunto estava em evidência.",
        recp("lema", "coi"),
        fontes(6)),
    "7": mc(
        "No conto \"Mais iluminada que outras\", de Jarid Arraes, a narradora descreve o próprio corpo: seios, coxas, sobrancelhas preenchidas com maquiagem barata, e um corpo \"**faminto, dentado, cruel, capaz e violento**\", \"animal da caatinga\", \"engolidora de espadas e espinhos\". Depois lembra que o Ceará aboliu a escravidão antes do resto do país e que os corpos trazidos escravizados \"foram buscar outros incômodos\".\n\nA pergunta: o que revelam os recursos expressivos usados pela narradora?",
        "A narradora fala de si como um **corpo de mulher** marcado por dureza (\"engolidora de espadas e espinhos\") e liga esse corpo à história dos **corpos negros escravizados**. Mesmo livres, eles foram \"ser incomodados\". O texto mostra como a **violência de raça e de gênero** entra na forma como ela constrói a própria identidade. Resposta **A**.",
        {"B": "A narradora repete \"dizem e eu ouvi, mas depois também li\": ela confirma a informação, não a contesta. O que o texto mostra é que, mesmo depois da abolição, os corpos continuaram \"incomodados\".",
         "C": "A maquiagem barata aparece, mas o corpo é descrito como \"faminto, dentado, cruel\", \"animal\". É o oposto de um padrão de beleza.",
         "D": "Não há sonho nem busca espiritual. A linguagem é concreta, corporal.",
         "E": "\"Animal da caatinga\" compara o corpo da narradora ao sertão, mas a paisagem não \"imita\" os corpos escravizados. A ligação com a escravidão é histórica, feita no 2º parágrafo."},
        "Em textos literários sobre identidade, observe **como** a pessoa descreve o próprio corpo (adjetivos, comparações) e **com que história** ela o liga.",
        [rec("escr_afro", "correta"), rec("desc7", "analise", "Descomplica"), rec("obj", "B", "Curso Objetivo")],
        [cl(LP, LIT, PSOC, "Corpo, raça e gênero na prosa de Jarid Arraes"),
         cl(LP, LIT, GEN, "Recursos expressivos: adjetivação e metáfora na autodescrição")],
        "**Objetivo:** relacionar recursos expressivos (adjetivos, metáforas) ao tema da identidade marcada por violências.\n\n**O que facilita:** a força dos adjetivos (\"faminto, cruel, violento\") e a menção à escravidão.\n\n**O que dificulta:** o texto não diz \"racismo\" nem \"machismo\"; o aluno precisa inferir a partir das imagens. A alternativa B pode atrair quem lê a repetição \"dizem e eu ouvi\" como dúvida.\n\n**Dados do INEP:** habilidade H17 de Linguagens; dificuldade difícil (nota equivalente 624).",
        "Leia o conto e peça que os alunos sublinhem as palavras que descrevem o corpo. Depois, pergunte: que imagem de mulher esses adjetivos constroem? Compare com a imagem de mulher em anúncios de cosméticos.",
        "Jarid Arraes, escritora cearense, ganhou projeção com cordéis sobre heroínas negras brasileiras. O livro *Redemoinho em dia quente* recebeu prêmios literários, entre eles o Prêmio APCA na categoria contos e crônicas.",
        recp("escr_afro", "obj"),
        fontes(7)),
    "8": mc(
        "O escritor angolano José Eduardo Agualusa comenta uma antologia de poetas imigrantes em Portugal. Poetas brasileiros reclamam do **desdém** com que muitos portugueses tratam o português do Brasil. Uma poeta escreve: \"Aqui em Portugal eles dizem [...] que nosso português é **errado**, que nós não falamos português\".\n\nA pergunta: segundo o trecho citado, a que se deve esse preconceito?",
        "Dizer que o português brasileiro é \"errado\" pressupõe que existe um português **certo**, ideal, e que ele seria o de Portugal. É a crença numa **língua ideal** que alguns falantes lusitanos acham que é a deles. Resposta **C**.\n\nPara a linguística, isso é **preconceito linguístico**: toda língua varia, e as variedades de Brasil, Portugal, Angola etc. são igualmente legítimas.",
        {"A": "O livro foi publicado em Lisboa; o texto não fala em dificuldade de a literatura brasileira circular lá fora.",
         "B": "Escolaridade não aparece no texto. A crítica é a todo o português brasileiro, não a quem estudou mais ou menos.",
         "D": "O intercâmbio entre os países não causa o preconceito; o texto descreve justamente a falta de acolhimento.",
         "E": "A distância explica por que as variedades são diferentes, mas não por que uma é vista como \"errada\". O preconceito nasce do julgamento, não da distância."},
        "Quando alguém diz que o jeito de falar do outro é \"errado\", pergunte: errado em relação a quê? A resposta mostra qual variedade está sendo tratada como modelo.",
        [rec("preconceito_ling", "correta"), rec("bagno", "dica"), rec("desc8", "analise", "Descomplica")],
        [cl(LP, ASP, CTX, "Variação geográfica: preconceito contra o português brasileiro"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Citação de poeta como argumento numa crônica")],
        "**Objetivo:** reconhecer o preconceito linguístico e sua origem na ideia de uma língua \"pura\".\n\n**O que facilita:** a palavra \"errado\" na citação.\n\n**O que dificulta:** E (distância territorial) explica a variação e pode parecer explicar o preconceito.\n\n**Dados do INEP:** habilidade H27 de Linguagens; dificuldade fácil (nota equivalente 556).",
        "Mostre a mesma frase dita no Brasil, em Portugal e em Angola (ex.: ônibus/autocarro/machimbombo). Discuta: qual é a \"certa\"? Use o caso para apresentar o conceito de norma-padrão e de variedade linguística.",
        "Brasileiros são o maior grupo de imigrantes em Portugal, e relatos de xenofobia e de preconceito contra o sotaque brasileiro aparecem com frequência na imprensa dos dois países.",
        recp("preconceito_ling", "bagno"),
        fontes(8)),
    "9": mc(
        "O texto mostra que na **Idade Média** as notícias corriam com eficácia surpreendente: um cavalo percorria 30 km por dia; **ordens mendicantes, jograis, peregrinos e vagabundos** levavam informações a grandes distâncias; as cidades tinham **correios** e **selos** para lacrar mensagens. \"**Graças a tudo isso**, a circulação de boatos era intensa.\"\n\nA pergunta: segundo o texto, a eficácia dessa propagação está relacionada a quê?",
        "A expressão \"**graças a tudo isso**\" resume o que veio antes: cavalos, religiosos, artistas, viajantes, correios e selos. Ou seja, a eficácia vinha da **soma de muitos meios diferentes** disponíveis naquela época. Resposta **E**.",
        {"A": "É a armadilha. A velocidade aparece (30 km por dia, tempo que \"podia se acelerar\"), mas é só **um** dos fatores. \"Graças a tudo isso\" retoma a lista inteira, não só o cavalo.",
         "B": "Letramento não é citado. Aliás, jograis e peregrinos espalhavam notícias **oralmente**.",
         "C": "Censura não aparece. Os selos serviam para tentar garantir que a mensagem era verdadeira, não para censurar.",
         "D": "A nobreza não é citada como fonte. Os mensageiros eram religiosos, artistas e andarilhos."},
        "Expressões como \"graças a tudo isso\", \"por tudo isso\", \"esses fatores\" **retomam** o que veio antes. Volte e veja **tudo** o que elas resumem.",
        [rec("noticia_falsa", "correta"), rec("obj", "A", "Curso Objetivo"), rec("desc9", "analise", "Descomplica")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Circulação de notícias e boatos antes da internet"),
         cl(LP, MACRO[0], MACRO[1], "Retomada resumitiva: graças a tudo isso")],
        "**Objetivo:** identificar a relação de causa construída por uma expressão que resume vários elementos.\n\n**O que facilita:** o texto lista os meios de forma clara.\n\n**O que dificulta:** o dado numérico do cavalo chama a atenção e puxa para A. Quem não percebe que \"graças a tudo isso\" retoma a lista inteira erra. Isso explica a classificação de dificuldade.\n\n**Dados do INEP:** habilidade H30 de Linguagens; dificuldade dificílima (nota equivalente 673).",
        "Monte com a turma uma linha do tempo dos meios de circulação de notícias (mensageiros, imprensa, rádio, TV, internet, aplicativos de mensagem). Discuta: o que mudou e o que continua igual na propagação de boatos?",
        "O debate sobre desinformação nas redes sociais ganhou força no Brasil, com propostas de regulação das plataformas como o Projeto de Lei 2630/2020. O texto da questão lembra que boatos com objetivos políticos são muito mais antigos que a internet.",
        recp("noticia_falsa", "desinformacao"),
        fontes(9)),
    "10": mc(
        "A reportagem da BBC explica que as contas falsas nas redes evoluíram dos **robôs** (*bots*) para os **\"ciborgues\" ou \"trolls\"**, contas controladas por pessoas com ajuda de automação. Pesquisadores começam a notar **padrões**: as postagens se concentram em **horário de trabalho** (porque administrar perfis falsos é a profissão de alguém) e as mensagens têm **pobreza de vocabulário** (\"faltava criatividade\").\n\nA pergunta: para que contribui a análise da linguagem desses perfis?",
        "Os pesquisadores observam a linguagem (vocabulário pobre, repetição) e os horários para **reconhecer** perfis falsos. Esses perfis espalham informações falsas em discussões políticas. Logo, a análise ajuda a **identificar padrões de disseminação de informações inverídicas**. Resposta **E**.",
        {"A": "O texto não fala em controlar profissionais de TI. Quem administra perfis falsos não é tratado como profissional de TI.",
         "B": "Os \"trolls\" já existem e são o **problema**. A análise serve para detectá-los, não para desenvolvê-los.",
         "C": "O horário de trabalho é uma **pista** para identificar os perfis. A análise não muda os turnos de ninguém.",
         "D": "Regulamentação não é mencionada. O texto trata de detecção."},
        "Pergunte **quem faz** a análise e **com que objetivo**. Aqui são pesquisadores tentando descobrir perfis falsos.",
        [rec("milicia_digital", "correta"), rec("desinformacao", "analise"), rec("desc10", "B", "Descomplica")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Detecção de perfis falsos pela análise da linguagem"),
         cl(LP, DIG, "a caracterização dos interlocutores na comunicação tecnológica", "Bots, ciborgues e trolls nas redes sociais")],
        "**Objetivo:** reconhecer a finalidade de uma análise descrita numa reportagem sobre tecnologia.\n\n**O que facilita:** o texto apresenta os padrões como \"pistas\".\n\n**O que dificulta:** detalhes como \"horários de trabalho\" e \"trolls\" aparecem nas alternativas C e B, atraindo quem reconhece palavras do texto sem entender a relação.\n\n**Dados do INEP:** habilidade H29 de Linguagens; dificuldade fácil (nota equivalente 537).",
        "Mostre à turma postagens reais de perfis suspeitos (sem identificar pessoas) e peça que apliquem as \"pistas\" do texto: horários, vocabulário repetido, foto genérica, poucas interações reais.",
        "Redes de perfis automatizados e coordenados foram identificadas em eleições no Brasil e em outros países. Estudos acadêmicos e da imprensa usam justamente padrões de horário e de linguagem para detectar essas redes.",
        recp("milicia_digital", "pl2630"),
        fontes(10)),
    "11": mc(
        "O texto fala do **Maio Amarelo**: amarelo é a cor das advertências, e no trânsito elas \"têm sido fatais\". Cita a estimativa de 2,4 milhões de mortes no trânsito em 2030, lista atitudes que levam à violência (pressa, sensação de invencibilidade, falta de civilidade, impunidade, falta de compaixão) e termina defendendo **atenção pela vida**: menos pressa, mais respeito, solidariedade.\n\nA pergunta: considerando os procedimentos argumentativos, qual o objetivo do texto?",
        "Os dados e a lista de atitudes servem a um fim: convencer o leitor a **mudar o comportamento**. O último parágrafo deixa isso claro: \"menos pressa, mais civilidade [...]\", \"um caminho mais seguro\". O texto quer **sensibilizar o público para a importância de uma direção responsável**. Resposta **D**.",
        {"A": "O texto enumera circunstâncias, mas como **meio** de argumentar, não como fim. E diz que elas \"não raro concorrem\" para a violência; não as apresenta como causas determinantes.",
         "B": "A cor amarela como convenção mundial aparece só na abertura. O foco é o comportamento de quem dirige.",
         "C": "Há um único dado numérico. Ele reforça o alerta, mas o texto não é uma divulgação de estatísticas.",
         "E": "O texto cita também impunidade, falta de civilidade e de limites. Não reduz o problema às emoções."},
        "Em textos de campanha, o **último parágrafo** costuma revelar o objetivo (o que o autor quer que o leitor faça). Dados e listas são ferramentas para chegar lá.",
        [rec("maio_amarelo", "correta"), rec("campanha", "A"), rec("desc11", "analise", "Descomplica")],
        [cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Texto de campanha de trânsito: objetivo de sensibilizar"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Enumeração e dado estatístico como estratégias argumentativas")],
        "**Objetivo:** identificar o propósito de um texto argumentativo a partir das estratégias usadas.\n\n**O que facilita:** o apelo final é explícito.\n\n**O que dificulta:** pouco; A e C descrevem estratégias do texto, não seu objetivo.\n\n**Dados do INEP:** habilidade H23 de Linguagens; dificuldade facílima (nota equivalente 448).",
        "Divida a turma em grupos e peça que cada um transforme o texto em outro gênero de campanha (cartaz, post, vídeo curto), mantendo o objetivo de sensibilizar. Compare as estratégias escolhidas.",
        "O Movimento Maio Amarelo foi criado no Brasil em 2014 pelo Observatório Nacional de Segurança Viária, inspirado na Década de Ações para a Segurança no Trânsito da ONU (2011-2020). Cada ano tem um lema próprio.",
        recp("maio_amarelo", "campanha"),
        fontes(11)),
    "12": mc(
        "O trecho é do romance *Crônica da casa assassinada*, de Lúcio Cardoso (anos 1950), contado por várias vozes. Aqui, uma empregada da casa descreve **Timóteo**, da família Meneses: gordo e suado, com um **vestido de franjas e lantejoulas** que foi da mãe, o corpete tão justo que a carne \"rebentava\" pela costura, abanando-se com um leque de sândalo numa \"enjoativa onda de perfume\", com algo parecido com um turbante e o rosto pintado.\n\nA pergunta: em que se observa a renovação da ficção urbana nos anos 1950?",
        "A descrição é feita de **impressões dos sentidos**: o que a narradora vê (franjas, lantejoulas, carne apertada), sente pelo olfato (perfume enjoativo) e o que percebe do gesto (abanar-se, mover-se lento). Ela registra a cena como ela a **impressionou**, focando o **fetiche** de Timóteo pelas roupas da mãe. É uma **descrição impressionista do fetiche do personagem**. Resposta **C**.",
        {"A": "As palavras são precisas e concretas (corpete, costura, leque de sândalo). Não há jogo de sentidos duplos.",
         "B": "A narradora estranha os costumes (\"bizarrice\"), mas não faz crítica social às relações de classe com os patrões.",
         "D": "A voz que narra é clara: alguém da casa, em 1ª pessoa, que se aproxima e observa (\"ao me aproximar, verifiquei\"). O \"não sei direito\" sobre o chapéu é um detalhe da observação, não um foco impreciso.",
         "E": "O romance tem mistério, mas **esse trecho** se concentra na aparência de Timóteo, não nas relações entre os familiares."},
        "Descrição **impressionista** = feita pelas sensações de quem observa (cores, cheiros, texturas). Procure no trecho palavras ligadas aos sentidos.",
        [rec("romance_epist", "D"), rec("lgbt_lit", "correta"), rec("obj", "analise", "Curso Objetivo")],
        [cl(LP, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Crônica da casa assassinada: prosa intimista dos anos 1950"),
         cl(LP, LIT, GEN, "Descrição impressionista de personagem pela voz de uma testemunha")],
        "**Objetivo:** reconhecer um procedimento de construção da prosa (descrição sensorial) e relacioná-lo ao contexto literário.\n\n**O que facilita:** o trecho é quase todo descrição, cheio de detalhes sensoriais.\n\n**O que dificulta:** o termo \"impressionista\" exige repertório; quem não o conhece pode se prender a D (\"não sei direito\") ou a E (mistério, que é marca do romance).\n\n**Dados do INEP:** habilidade H15 de Linguagens; dificuldade mediana (nota equivalente 589).",
        "Peça que os alunos montem uma tabela com os cinco sentidos e encaixem cada detalhe do trecho. Depois, que descrevam uma pessoa (ou personagem de série) do mesmo modo, só por impressões sensoriais.",
        "O romance, publicado no fim dos anos 1950, foi adaptado para o cinema (*A Casa Assassinada*, 1971) e para o teatro. Timóteo é citado em estudos sobre a representação de personagens LGBT na literatura brasileira.",
        recp("romance_epist", "lgbt_lit"),
        fontes(12)),
    "13": mc(
        "No poema \"Girassol da madrugada\", de Mário de Andrade, o eu lírico sente o **dedo curioso** da pessoa amada percorrer seu rosto, com os **sulcos e sombras** \"por onde a vida passou\". Fala de silêncio e de \"círculos vagarosos na lagoa\". Lembra **quatro amores eternos**: a moça donzela, um amor tumultuado (\"eclipse, boi que fala, cataclisma\"), a rica senhora e o quarto: \"**O quarto és tu... E eu afinal me repousei dos meus cuidados**\".\n\nA pergunta: diante do outro, o que o eu lírico revela pela força das memórias?",
        "O eu lírico passou por amores intensos, e agora, com o rosto marcado pelo tempo, encontra no quarto amor **descanso**: \"afinal me repousei\". O toque lento, o silêncio, os círculos vagarosos na água: tudo é calma. É uma **serenidade** construída pela experiência (\"sedimentada\") e pela **entrega tranquila** ao amor. Resposta **C**.",
        {"A": "Os sulcos do rosto aparecem, mas o dedo do outro os percorre com carinho. Não há vergonha; há aceitação.",
         "B": "Não há indecisão: \"O quarto és tu\". O eu lírico já escolheu.",
         "D": "As memórias dos amores antigos não trazem frustração nem vontade de voltar. Levam ao repouso no presente.",
         "E": "Os amores são chamados de \"eternos\" e o fim fala em repouso. Nada de prazer passageiro."},
        "Em poemas de amor, observe o **ritmo das imagens**: imagens lentas e silenciosas (toque lento, círculos vagarosos) costumam indicar calma; imagens de choque (eclipse, cataclisma) indicam turbulência. Veja qual delas o poema associa ao presente.",
        [rec("desc13", "correta", "Descomplica"), rec("obj", "A", "Curso Objetivo"), rec("pol13", "analise", "Poliedro")],
        [cl(LP, LIT, GEN, "Lirismo amoroso maduro em Mário de Andrade"),
         cl(LP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Imagens de calma e memória dos amores passados")],
        "**Objetivo:** interpretar o estado de espírito do eu lírico a partir de imagens e da organização do poema.\n\n**O que facilita:** o último verso (\"afinal me repousei\").\n\n**O que dificulta:** o vocabulário das alternativas é abstrato (\"sedimentada\", \"entrega pacífica ao desejo\"); o verso das marcas no rosto pode levar a A.\n\n**Dados do INEP:** habilidade H16 de Linguagens; dificuldade mediana (nota equivalente 587).",
        "Peça que os alunos dividam o poema em dois blocos (o presente com o ser amado / a lista dos amores passados) e escolham uma cor para cada um. A comparação mostra como o passado agitado faz o presente parecer calmo.",
        "Mário de Andrade, um dos líderes da Semana de Arte Moderna de 1922, também escreveu uma poesia mais intimista na fase final da obra. O centenário da Semana, em 2022, trouxe nova atenção à sua produção.",
        recp("desc13", "obj"),
        fontes(13)),
    "14": mc(
        "No conto \"Dão-Lalalão\", de Guimarães Rosa, os moradores do povoado do Ão vão à casa de Soropita para ouvir **de novo** o capítulo da novela de rádio. Eles **já tinham ouvido tudo** na véspera, no rádio de pilhas de um comprador de galinhas, mas queriam ouvir outra vez. Soropita reconta **\"com prazer de demorar\"**, \"enchendo a sala com o poder de outros altos personagens\", e toma a atenção de todos.\n\nA pergunta: por que os moradores gostam de ouvir a novela recontada por Soropita?",
        "A história eles já conheciam. O que os atrai é **o jeito de Soropita contar**: com prazer, devagar, dando vida aos personagens, prendendo a atenção da sala. É o **jeito singular de falar aos ouvintes**. Resposta **D**.",
        {"A": "O rádio do comprador foi o meio da véspera. Na sala, quem \"toca\" a novela é Soropita, de viva voz.",
         "B": "A frase \"a estória é estável de boa\" é do Zuz e elogia a novela, mas não explica por que preferem ouvi-la recontada **por Soropita**.",
         "C": "O texto diz o contrário: \"Ouvir já tinham ouvido tudo\".",
         "E": "Querer ouvir \"por confirmação\" não indica que não entenderam. E o gosto vem do prazer da narração, não de dúvida."},
        "Quando a pergunta é **por que gostam de ouvir X contado por Y**, o foco está em **Y**, no contador, e não na história em si.",
        [rec("noites_sertao", "correta"), rec("corpo_baile", "analise"), rec("desc14", "C", "Descomplica")],
        [cl(LP, LIT, GEN, "O contador de histórias em Guimarães Rosa"),
         cl(LP, LIT, "relações entre literatura, outras artes e outros saberes", "Novela de rádio e tradição oral no sertão")],
        "**Objetivo:** compreender a valorização da narração oral num conto que retrata o sertão.\n\n**O que facilita:** o último parágrafo descreve o modo de Soropita contar.\n\n**O que dificulta:** a linguagem de Rosa (\"acompridada\", \"taca e não rende\") e a frase do Zuz (\"estável de boa\") atraem para B. A alternativa C exige atenção à informação de que todos já tinham ouvido a novela.\n\n**Dados do INEP:** habilidade H29 de Linguagens; dificuldade difícil (nota equivalente 631).",
        "Faça a experiência na sala: um aluno lê uma notícia ou conto curto de modo neutro; outro o reconta com ênfase, pausas e vozes. A turma compara o efeito. Relacione com contadores de causos, *podcasts* e narrações esportivas.",
        "O conto faz parte de *Corpo de Baile* (1956), depois dividido em três volumes; \"Dão-Lalalão\" está em *Noites do Sertão*. A cena da novela de rádio lembra o papel do rádio no interior do Brasil na época.",
        recp("noites_sertao", "corpo_baile"),
        fontes(14)),
    "15": mc(
        "A reportagem trata do **incêndio do Museu Nacional** (Rio de Janeiro, setembro de 2018). Além de fósseis e peças raras, o acervo guardava **gravações de conversas, cantos e rituais de dezenas de povos indígenas**, muitas não digitalizadas, algumas de **línguas já extintas**, sem falantes vivos. Uma linguista diz que terá de refazer viagens de campo, \"mas não dá para recuperar a fala de nativos já falecidos\".\n\nA pergunta: por que essa perda tem impacto potencializado?",
        "Parte do que se perdeu **não pode ser refeito**: as línguas já extintas só existiam naquelas gravações, e os falantes mais velhos já morreram. Essas línguas e cantos fazem parte da **memória e da identidade nacionais**. O dano é **irreparável**. Resposta **B**.",
        {"A": "A linguista vai refazer parte das pesquisas, mas isso não explica o \"impacto potencializado\". O que agrava a perda é justamente o que **não** pode ser refeito.",
         "C": "Exagero. A própria pesquisadora diz que fará novas viagens de campo. Novas pesquisas continuam possíveis.",
         "D": "As culturas indígenas continuam vivas. O que se perdeu foram registros, alguns de línguas que **já** estavam extintas.",
         "E": "Os Tikuna são o maior grupo indígena da Amazônia brasileira e sua língua tem falantes vivos. A pesquisadora pode voltar a estudá-la."},
        "Cuidado com alternativas que **exageram** o texto (\"impossibilita\", \"inviabiliza\", \"extinção da cultura\"). A resposta costuma ser a mais fiel ao que o texto realmente diz.",
        [rec("incendio_mn", "correta"), rec("desc15", "C", "Descomplica"), rec("obj", "analise", "Curso Objetivo")],
        [cl(LP, TXT, LEIT, "Reportagem sobre a perda de registros de línguas indígenas"),
         cl(LP, ASP, CTX, "Patrimônio linguístico e línguas indígenas extintas")],
        "**Objetivo:** reconhecer a importância de registros linguísticos como patrimônio cultural.\n\n**O que facilita:** a fala da linguista resume o problema.\n\n**O que dificulta:** quase nada; as erradas exageram ou distorcem o texto.\n\n**Dados do INEP:** habilidade H30 de Linguagens; dificuldade facílima (nota equivalente 493).",
        "Pergunte à turma quais línguas indígenas eles conhecem e quantas acham que existem no Brasil. Apresente dados do IBGE e discuta o que se perde quando uma língua desaparece (nomes de plantas, histórias, modos de pensar).",
        "Segundo o verbete da Wikipédia sobre o incêndio, cerca de 18,5 milhões dos 20 milhões de itens do acervo foram destruídos. O museu passa por reconstrução. A ONU declarou 2022-2032 a Década Internacional das Línguas Indígenas.",
        recp("incendio_mn"),
        fontes(15)),
}

salvar(PROVA, F)
