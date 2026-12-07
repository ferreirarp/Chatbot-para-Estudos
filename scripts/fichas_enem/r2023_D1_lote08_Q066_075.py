#!/usr/bin/env python3
"""ENEM 2023, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 66 a 75."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_reaplicacao_D1_CD1"
FIL, GEO, HIS, SOC = "Filosofia", "Geografia", "História", "Sociologia"
FILC = "Filosofia: períodos e temas (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
EST = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
GLOB = "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2023-ppl/dia-1-questao-{n}"
NG = "https://nogabarito.com.br/questao/enem-2023-d1-ppl-azul-0{n}"
INEP = "https://download.inep.gov.br/enem/provas_e_gabaritos/2023_PV_reaplicacao_PPL_D1_CD1.pdf"

for n in range(66, 76):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2023 PPL)", MEM.format(n=n), "comentario")
for n in (67, 68, 69):
    novo(f"ng{n}", f"Questão {n} do ENEM 2023 PPL, com resolução (No Gabarito)", NG.format(n=n), "comentario")
novo("empirismo", "Empirismo (inclui Hume, hábito e causalidade)", "https://pt.wikipedia.org/wiki/Empirismo", "wikipedia")
novo("inducao", "Problema da indução", "https://pt.wikipedia.org/wiki/Problema_da_indu%C3%A7%C3%A3o", "wikipedia")
novo("sociedade_rede", "Sociedade em rede", "https://pt.wikipedia.org/wiki/Sociedade_em_Rede", "wikipedia")
novo("decreto3199", "Decreto-Lei 3.199/1941 (o esporte no Estado Novo)", "https://pt.wikipedia.org/wiki/Decreto-Lei_Federal_do_Brasil_3199_de_1941", "wikipedia")
novo("estado_novo", "Estado Novo (Brasil)", "https://pt.wikipedia.org/wiki/Ditadura_Vargas", "wikipedia")
novo("identidade_nacional", "Identidade nacional", "https://pt.wikipedia.org/wiki/Identidade_nacional", "wikipedia")
novo("gripe_esp", "Gripe espanhola (inclui a chegada ao Brasil e o Carnaval de 1919)", "https://pt.wikipedia.org/wiki/Gripe_espanhola", "wikipedia")
novo("demerara", "Demerara (navio que trouxe a gripe ao Brasil)", "https://pt.wikipedia.org/wiki/Demerara_(navio)", "wikipedia")
novo("vieira", "António Vieira", "https://pt.wikipedia.org/wiki/Padre_Ant%C3%B4nio_Vieira", "wikipedia")
novo("inquisicao_pt", "Inquisição portuguesa", "https://pt.wikipedia.org/wiki/Inquisi%C3%A7%C3%A3o_portuguesa", "wikipedia")
novo("jesuitas_br", "Companhia de Jesus no Brasil", "https://pt.wikipedia.org/wiki/Companhia_de_Jesus_no_Brasil", "wikipedia")
novo("micro_historia", "Micro-história", "https://pt.wikipedia.org/wiki/Micro-hist%C3%B3ria", "wikipedia")
novo("historia_baixo", "História vista de baixo", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_vista_de_baixo", "wikipedia")
novo("clima_equatorial", "Clima equatorial", "https://pt.wikipedia.org/wiki/Clima_equatorial", "wikipedia")
novo("zcit", "Zona de convergência intertropical", "https://pt.wikipedia.org/wiki/Zona_de_converg%C3%AAncia_intertropical", "wikipedia")
novo("agro_hist", "História da agricultura no Brasil (inclui a Embrapa e o Cerrado)", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_da_agricultura_no_Brasil", "wikipedia")
novo("embrapa", "Empresa Brasileira de Pesquisa Agropecuária (Embrapa)", "https://pt.wikipedia.org/wiki/Empresa_Brasileira_de_Pesquisa_Agropecu%C3%A1ria", "wikipedia")
novo("rev_verde", "Revolução verde", "https://pt.wikipedia.org/wiki/Revolu%C3%A7%C3%A3o_verde", "wikipedia")
novo("projecao", "Projeção cartográfica (tangente e secante)", "https://pt.wikipedia.org/wiki/Proje%C3%A7%C3%A3o_cartogr%C3%A1fica", "wikipedia")
novo("proj_cil", "Projeção cilíndrica", "https://pt.wikipedia.org/wiki/Proje%C3%A7%C3%A3o_cil%C3%ADndrica", "wikipedia")
novo("mercator", "Projeção de Mercator", "https://pt.wikipedia.org/wiki/Proje%C3%A7%C3%A3o_de_Mercator", "wikipedia")

F = {
    "66": mc(
        "Texto de David Hume. Imagine alguém trazido de repente ao mundo, com a razão mais poderosa possível. Essa pessoa **veria um acontecimento seguir outro**, mas **não conseguiria descobrir nada além disso**: no início, **não seria capaz de chegar à ideia de causa e efeito por nenhum raciocínio**.\n\nA pergunta: segundo Hume, de onde vem nossa capacidade de estabelecer relações de causa e efeito?",
        "Para Hume, a razão sozinha não mostra que A **causa** B; a experiência só mostra que B **costuma vir depois** de A. Depois de ver isso **muitas vezes**, a mente se acostuma e passa a esperar B sempre que vê A. A ideia de causa nasce do **hábito**, formado pela **repetição** da experiência. Resposta **B**.",
        {"A": "Juízos universais construídos antes da experiência são uma ideia que lembra Kant (que, aliás, escreveu a partir dos problemas de Hume), não o empirismo de Hume.",
         "C": "O relato de outras pessoas não explica como cada um forma a ideia de causa; para Hume, ela vem da própria experiência repetida.",
         "D": "Intuição por atividade mental pura é uma posição **racionalista**; o texto diz justamente que a razão sozinha não chega à causalidade.",
         "E": "Reminiscência de vidas passadas é a teoria de **Platão** sobre o conhecimento."},
        "Associe autor e palavra-chave: **Platão → reminiscência**; **Descartes → razão/intuição**; **Hume → hábito/costume**; **Kant → juízos a priori**.",
        [rec("mem66", "correta", "Memorize Vestibular"), rec("empirismo", "enunciado"), rec("inducao", "analise")],
        [cl(FIL, FILC, "Filosofia moderna", "Hume: a causalidade nasce do hábito"),
         cl(FIL, FILC, "Teoria do conhecimento", "Empirismo e o problema da indução")],
        "**Objetivo:** reconhecer a explicação empirista de Hume para a ideia de causa.\n\n**O que facilita:** cada alternativa remete a uma corrente filosófica diferente.\n\n**O que dificulta:** o texto não diz a resposta; ele mostra só o que a razão **não** consegue. O aluno precisa conhecer a teoria do hábito em Hume.\n\n**Dados do INEP:** habilidade H3 (associar as manifestações culturais do presente aos seus processos históricos); dificílima (cerca de 732 pontos). Segundo dados divulgados pela Memorize, só cerca de 34% acertaram.",
        "Faça uma experiência simples: bata palmas antes de acender a luz várias vezes. Depois, bata palmas sem acender: os alunos vão \"esperar\" a luz. Discuta: eles **viram** uma causa ou só se acostumaram com a sequência?",
        "Sistemas de inteligência artificial aprendem padrões a partir de enormes quantidades de exemplos repetidos, o que reacende a discussão de Hume: aprender com repetição é o mesmo que entender a causa?",
        recp("empirismo", "inducao", "mem66"),
        (MEM.format(n=66), INEP)),
    "67": mc(
        "Texto acadêmico sobre a **juventude rural**. As tecnologias da informação e comunicação (TICs) no campo **potencializam a comunicação e facilitam as trocas de experiências**, sobretudo entre os jovens, que veem nelas a chance de ir **além de seus espaços geográfico e social** e **pertencer a diferentes redes**, com partilha de interesses e sentimentos de pertencimento.\n\nA pergunta: que aspecto as TICs favorecem no espaço rural?",
        "Comunicar-se mais, trocar experiências, pertencer a redes e grupos: tudo isso é **ampliar a sociabilidade**, ou seja, as relações sociais dos jovens. Resposta **A**.",
        {"B": "As TICs não redistribuem a terra; a questão fundiária não aparece no texto.",
         "C": "Direitos trabalhistas não são mencionados.",
         "D": "A paisagem não muda com a comunicação digital; o texto trata de relações sociais.",
         "E": "Os jovens ampliam seus espaços **virtualmente**, sem precisar sair do lugar; o texto não fala de migração."},
        "Palavras como \"comunicação\", \"trocas\", \"redes\" e \"pertencimento\" apontam para **relações sociais**, ou seja, sociabilidade.",
        [rec("ng67", "correta", "No Gabarito"), rec("mem67", "analise", "Memorize Vestibular"), rec("sociedade_rede", "dica")],
        [cl(GEO, EST, GLOB, "TICs e juventude rural"),
         cl(SOC, SOCC, "Ciência, tecnologia e sociedade", "Sociabilidade em rede no campo")],
        "**Objetivo:** reconhecer transformações sociais trazidas pelas tecnologias ao espaço rural.\n\n**O que facilita:** o vocabulário do texto aponta para sociabilidade.\n\n**O que dificulta:** E pode atrair quem lê \"sair para além de seus espaços\" como migração física.\n\n**Dados do INEP:** habilidade H19 (reconhecer as transformações técnicas e tecnológicas que determinam as formas de uso e apropriação dos espaços rural e urbano); facílima (cerca de 482 pontos). Segundo dados divulgados pela Memorize, cerca de 62% acertaram.",
        "Peça que os alunos (ou parentes) que vivem ou viveram no campo contem como a internet mudou a vida ali: comunicação, venda de produtos, estudos. Compare com a vida sem internet.",
        "Pesquisas como a TIC Domicílios, do Cetic.br, mostram que o acesso à internet ainda é menor nas áreas rurais do que nas cidades, o que mantém o debate sobre inclusão digital no campo.",
        recp("sociedade_rede", "mem67"),
        (NG.format(n=67), MEM.format(n=67), INEP)),
    "68": mc(
        "Texto de historiador sobre o **esporte nos governos de Vargas (Brasil) e Perón (Argentina)**. Nesses governos, o esporte passou a ser visto como elemento importante **na relação entre o regime e a sociedade**, e não apenas por causa da popularidade, que já existia. O autor sugere a **influência de Mussolini e Hitler**, que usaram o esporte como **propaganda política**.\n\nA pergunta: com que objetivo o esporte foi explorado nesses regimes?",
        "Os regimes usaram o esporte (sobretudo o futebol) como propaganda para **unir a população em torno da ideia de nação**: torcer pela seleção vira torcer pelo país, e o governo se apresenta como representante desse país. No Brasil, um decreto de 1941 tratou o esporte como instrumento de educação cívica e de **identidade nacional**. O objetivo foi a **construção de identidades nacionais**. Resposta **A**.",
        {"B": "Vargas e Perón eram governos autoritários (o Estado Novo foi uma ditadura), e a propaganda os fortalecia. Mas o texto pede o **objetivo do uso do esporte**: ligar o regime à sociedade pela ideia de nação. \"Reprodução de poderes autocráticos\" descreve o regime, não o modo como o esporte foi usado. É o distrator mais forte.",
         "C": "Festividades cívicas podiam envolver esporte, mas eram meio, não o objetivo.",
         "D": "A saúde dos cidadãos aparece em políticas de educação física, mas o texto destaca a **propaganda política**, não a saúde.",
         "E": "Os regimes **exaltavam** símbolos pátrios; não os contestavam."},
        "Quando o texto fala de **propaganda** ligada a **esporte** e **nação**, pense em **identidade nacional**: o regime quer que torcer pelo time seja o mesmo que amar a pátria (e o governo).",
        [rec("ng68", "correta", "No Gabarito"), rec("mem68", "analise", "Memorize Vestibular"), rec("decreto3199", "B")],
        [cl(HIS, HISC, "Era Vargas", "Esporte e identidade nacional nos governos Vargas e Perón"),
         cl(HIS, ORG, "Os sistemas totalitários na Europa do século XX", "Influência do fascismo no uso político do esporte")],
        "**Objetivo:** comparar o uso político do esporte em governos latino-americanos.\n\n**O que facilita:** a ideia de propaganda política está explícita.\n\n**O que dificulta:** B é muito próxima, porque os regimes eram autoritários e inspirados em ditaduras europeias. A diferença está em perceber que o esporte era usado para **criar sentimento nacional**, e isso é o que a alternativa A descreve. A diferença entre A e B é sutil.\n\n**Dados do INEP:** habilidade H9 (comparar o significado histórico-geográfico das organizações políticas e socioeconômicas em escala local, regional ou mundial); dificuldade mediana (cerca de 626 pontos). Segundo dados divulgados pela Memorize e pelo No Gabarito, cerca de 46% acertaram.",
        "Mostre fotos da inauguração do Pacaembu (1940) e de desfiles cívicos do Estado Novo. Peça que os alunos identifiquem os símbolos nacionais usados. Depois, discutam usos políticos do futebol em Copas do Mundo mais recentes.",
        "O Estádio do Pacaembu, em São Paulo, foi inaugurado em 1940 com a presença de Vargas. O uso da camisa da seleção como símbolo político voltou ao debate público brasileiro nos últimos anos.",
        recp("decreto3199", "estado_novo", "identidade_nacional", "mem68"),
        (NG.format(n=68), MEM.format(n=68), INEP)),
    "69": mc(
        "Versos pré-carnavalescos de **1919**, no Rio de Janeiro: **\"Quem não morreu na Espanhola / quem dela pôde escapar / não dê mais tratos à bola / toca a rir, toca a brincar\"**. Os versos falam do prazer, do Zé Pereira e do reinado do Rei Momo.\n\nA pergunta: como os versos mencionam a pandemia (a gripe espanhola)?",
        "\"Quem **não morreu** na Espanhola\" mostra que a gripe **matou** muita gente na capital (o Rio era a capital do país). O verso convida quem sobreviveu a festejar. A pandemia é mencionada como aquela que **provocou o passamento** (a morte) **de habitantes da capital**. Resposta **D**.",
        {"A": "Motins populares contra medidas sanitárias lembram a **Revolta da Vacina** (1904), contra a vacinação obrigatória da varíola, não a gripe de 1918.",
         "B": "Não há nada nos versos sobre praias destruídas.",
         "C": "Também remete à Revolta da Vacina; os versos não falam de revolta.",
         "E": "Os versos não citam isolamento; falam de quem morreu e de quem sobreviveu."},
        "\"Passamento\" é uma palavra antiga para **morte** (\"passar desta para melhor\"). Se não souber o sentido, pense no verso \"Quem **não morreu**\".",
        [rec("ng69", "correta", "No Gabarito"), rec("mem69", "analise", "Memorize Vestibular"), rec("gripe_esp", "enunciado")],
        [cl(HIS, HISC, "Brasil República (1889-1930)", "Gripe espanhola e o Carnaval de 1919 no Rio"),
         cl(HIS, HISC, "Historiografia e fontes históricas", "Versos carnavalescos como fonte histórica")],
        "**Objetivo:** interpretar uma fonte histórica (versos de Carnaval) sobre a gripe espanhola.\n\n**O que facilita:** o primeiro verso fala diretamente em morte.\n\n**O que dificulta:** a palavra \"passamento\" é pouco conhecida, e A e C remetem à Revolta da Vacina, outro episódio sanitário muito estudado. Foi uma das questões com menor índice de acerto da prova.\n\n**Dados do INEP:** habilidade H1 (interpretar historicamente e/ou geograficamente fontes documentais acerca de aspectos da cultura); dificílima (cerca de 775 pontos). Segundo dados divulgados pela Memorize, só cerca de 16% acertaram.",
        "Compare a gripe espanhola (1918-1919) com a covid-19: como cada sociedade reagiu, o que aconteceu com o Carnaval depois de cada pandemia. Apresente também a Revolta da Vacina (1904) para que os alunos não confundam os episódios.",
        "A gripe espanhola chegou ao Brasil em 1918 a bordo do navio *Demerara* e matou dezenas de milhares de pessoas, entre elas o presidente eleito Rodrigues Alves. Em 2022, a escola de samba Unidos da Viradouro levou à avenida um enredo sobre o Carnaval de 1919.",
        recp("gripe_esp", "demerara", "mem69"),
        (NG.format(n=69), MEM.format(n=69), INEP)),
    "70": mc(
        "Texto do historiador Ronaldo Vainfas. O padre Antônio Vieira enfrentou a **Inquisição** portuguesa. A **Companhia de Jesus** (jesuítas) e a Inquisição \"nunca foram muito amigas\": os jesuítas tinham uma estratégia missionária baseada na **adaptação do catolicismo à cultura dos povos missionados**, enquanto a Inquisição era obcecada pela **pureza da fé, sem mistura**.\n\nA pergunta: no contexto da colonização da América, que exemplo desse desacordo pode ser dado?",
        "Os jesuítas, para catequizar, aproximavam a fé cristã da cultura indígena: aprendiam as línguas nativas e usavam termos e figuras indígenas para explicar o Deus cristão. Para a Inquisição, essa **mistura** era perigosa. O exemplo é a **ressignificação dos panteões indígenas pela propaganda cristã**. Resposta **C**.",
        {"A": "Comércio ultramarino não tem relação com a disputa sobre pureza da fé.",
         "B": "Nem jesuítas nem a Inquisição condenaram a escravização de africanos nesse período; o próprio Vieira a aceitava.",
         "D": "Fundar núcleos de catequese era a ação dos jesuítas, mas o que gerava conflito com a Inquisição era o **método** de adaptação cultural, não a existência dos aldeamentos.",
         "E": "A incorporação de indígenas às forças militares não é o ponto de conflito religioso citado."},
        "O texto opõe **adaptação** (jesuítas) e **pureza** (Inquisição). Procure a alternativa que mostra uma **mistura** de culturas religiosas.",
        [rec("mem70", "correta", "Memorize Vestibular"), rec("jesuitas_br", "enunciado"), rec("inquisicao_pt", "analise"), rec("vieira", "B")],
        [cl(HIS, HISC, "Brasil Colônia", "Jesuítas × Inquisição: adaptação cultural e pureza da fé"),
         cl(HIS, DIV, "A Conquista da América", "Catequese e ressignificação de crenças indígenas")],
        "**Objetivo:** comparar pontos de vista de instituições religiosas na colonização.\n\n**O que facilita:** o texto define bem a diferença entre as duas instituições.\n\n**O que dificulta:** a alternativa certa usa linguagem abstrata (\"ressignificação dos panteões\"); D descreve uma atividade jesuíta real, mas não o conflito.\n\n**Dados do INEP:** habilidade H14 (comparar diferentes pontos de vista sobre fatos de natureza histórico-geográfica); difícil (cerca de 687 pontos). Segundo dados divulgados pela Memorize, cerca de 41% acertaram.",
        "Leia trechos de autos de José de Anchieta escritos em tupi e português e peça que os alunos identifiquem misturas entre elementos cristãos e indígenas. Depois, discutam: por que isso incomodaria a Inquisição?",
        "Vieira foi preso pela Inquisição entre 1665 e 1667 e lutou contra a perseguição aos cristãos-novos. O debate sobre sincretismo religioso continua presente no Brasil, em temas como intolerância religiosa contra religiões de matriz africana.",
        recp("vieira", "inquisicao_pt", "jesuitas_br", "mem70"),
        (MEM.format(n=70), INEP)),
    "71": mc(
        "Dois textos sobre **Páscoa Vieira**, mulher escravizada do século XVII. **Texto I:** nasceu em Angola em 1658, filha de cativos, foi batizada e casada com outro cativo (Aleixo); em 1695 foi vendida para Salvador, onde se uniu a outro cativo, Pedro, e por isso foi **denunciada à Inquisição** de Lisboa. **Texto II:** Páscoa falava quimbundo e português, conhecia profundamente o catolicismo; morava em Salvador, mas **seu destino foi decidido em Lisboa**, pelo tribunal que a condenou.\n\nA pergunta: qual a relevância de estudar essas relações de poder?",
        "Páscoa não foi uma rainha, uma líder ou uma figura famosa: foi uma mulher escravizada comum. Graças aos documentos da Inquisição, historiadores puderam reconstruir sua vida, mostrando como o poder de Lisboa alcançava pessoas em Angola e no Brasil. O estudo serve para **retirar a personagem do anonimato**, dando nome e história a alguém que a história tradicional ignorava. Resposta **D**.",
        {"A": "Páscoa não foi uma líder; sua importância está em ser uma pessoa comum.",
         "B": "Ela era **cativa** (escravizada), não liberta.",
         "C": "Ela conhecia profundamente o catolicismo; não era pagã. E o estudo não pretende \"denunciar\" seu caráter.",
         "E": "O caso mostra o contrário de inclusão: Páscoa foi vendida, denunciada e condenada."},
        "Estudos sobre **pessoas comuns** (micro-história, \"história vista de baixo\") servem para dar **voz e nome** a quem foi esquecido.",
        [rec("mem71", "correta", "Memorize Vestibular"), rec("micro_historia", "dica"), rec("historia_baixo", "analise")],
        [cl(HIS, HISC, "Historiografia e fontes históricas", "Micro-história: a trajetória de Páscoa Vieira"),
         cl(HIS, DIV, "História cultural dos povos africanos", "Escravidão atlântica entre Angola, Bahia e Lisboa")],
        "**Objetivo:** reconhecer a contribuição de estudos biográficos de pessoas comuns para a História.\n\n**O que facilita:** B, C e E são contrariadas pelos textos.\n\n**O que dificulta:** é preciso conhecer a ideia historiográfica de dar visibilidade a sujeitos anônimos; A atrai quem imagina que toda personagem estudada é \"importante\".\n\n**Dados do INEP:** habilidade H7 (identificar os significados histórico-geográficos das relações de poder entre as nações); difícil (cerca de 690 pontos). Segundo dados divulgados pela Memorize, só cerca de 23% acertaram.",
        "Peça que os alunos pesquisem uma pessoa comum da história local (um trabalhador, uma parteira, uma liderança comunitária) em documentos, jornais antigos ou entrevistas e escrevam sua biografia curta. Discuta que fontes permitem recuperar vidas anônimas.",
        "Documentos de tribunais, cartórios e igrejas vêm sendo digitalizados e usados por pesquisadores para reconstruir histórias de pessoas escravizadas, como no livro sobre Páscoa Vieira, publicado no Brasil em 2020.",
        recp("micro_historia", "historia_baixo", "mem71"),
        (MEM.format(n=71), INEP)),
    "72": mc(
        "Reportagem sobre **Belém (PA)**: moradores dizem que **sempre sabem que vai chover, mas não sabem quando**; a chuva pode cair a qualquer hora e atrasa tudo. Brincam que só existem duas estações: **a que chove pouco e a que chove muito**.\n\nA pergunta: que fator geográfico favorece esse clima?",
        "Belém fica **muito perto da Linha do Equador** (baixa latitude). Ali, o Sol incide forte o ano todo, o ar quente e úmido sobe e forma nuvens de **chuva convectiva**, as pancadas frequentes. É o **clima equatorial**: quente e chuvoso o ano inteiro. O fator é a **baixa latitude**. Resposta **A**.",
        {"B": "Belém fica em área baixa, próxima ao nível do mar; altitude elevada tornaria o clima mais frio.",
         "C": "É o contrário: a insolação é **forte** perto do Equador, e é ela que aquece o ar e gera as chuvas.",
         "D": "Belém está perto do oceano e da foz de grandes rios; a continentalidade (distância do mar) não se aplica.",
         "E": "Refletividade alta (albedo) faria a superfície absorver **menos** calor, o que não explica o calor e as chuvas."},
        "Clima quente e chuvoso o ano todo, sem estações definidas = **clima equatorial** = **baixa latitude**.",
        [rec("mem72", "correta", "Memorize Vestibular"), rec("clima_equatorial", "correta"), rec("zcit", "analise")],
        [cl(GEO, DOM, "Situação geral da atmosfera e classificação climática", "Clima equatorial de Belém e a baixa latitude")],
        "**Objetivo:** relacionar um fator climático (latitude) às condições do tempo descritas.\n\n**O que facilita:** Belém é conhecida pelas chuvas diárias.\n\n**O que dificulta:** o texto não cita nenhum fator climático; o aluno precisa saber localizar Belém e ligar o regime de chuvas à latitude. C (\"fraca insolação\") pode atrair quem associa chuva a pouco Sol.\n\n**Dados do INEP:** habilidade H26 (identificar em fontes diversas o processo de ocupação dos meios físicos e as relações da vida humana com a paisagem); difícil (cerca de 694 pontos). Segundo dados divulgados pela Memorize, só cerca de 32% acertaram.",
        "Compare climogramas de Belém, Porto Alegre e Brasília. Peça que os alunos identifiquem a amplitude térmica e a distribuição das chuvas em cada cidade e relacionem com a latitude e a altitude.",
        "Belém sediou a COP30 em 2025. O clima quente e chuvoso da cidade fez parte do planejamento da conferência e chamou a atenção da imprensa internacional.",
        recp("clima_equatorial", "zcit", "mem72"),
        (MEM.format(n=72), INEP)),
    "73": mc(
        "Mapa da **expansão da fronteira agrícola do Brasil** por décadas: em **1970**, Sul, Sudeste e litoral do Nordeste; em **1980**, Centro-Oeste (MT, MS, GO) e Rondônia; em **1990**, oeste da Bahia e partes de MG e TO; em **2000**, Maranhão, Piauí, Tocantins, Pará e Roraima.\n\nA pergunta: o que viabilizou essa dinâmica espacial?",
        "A agricultura avançou sobre o **Cerrado**, cujos solos eram considerados pobres e ácidos. Isso foi possível com **mecanização** (máquinas para preparar o solo, plantar e colher em áreas planas e extensas), correção do solo e variedades de soja adaptadas ao clima tropical, desenvolvidas pela pesquisa (Embrapa). A expansão foi viabilizada pela **mecanização do setor primário**. Resposta **B**.",
        {"A": "A expansão criou novas cidades e fortaleceu a rede urbana do interior; não dependeu de uma fragmentação da rede urbana.",
         "C": "Reservas ecológicas **limitam** a expansão agrícola; não a viabilizam.",
         "D": "A expansão foi impulsionada pelo crescimento da demanda (interna e sobretudo externa), não pela estagnação do mercado.",
         "E": "O mapa trata de agricultura; a concentração de fábricas é um processo industrial."},
        "Fronteira agrícola que avança sobre grandes áreas planas em pouco tempo = **máquinas**, adubação e pesquisa agropecuária.",
        [rec("mem73", "correta", "Memorize Vestibular"), rec("agro_hist", "analise"), rec("embrapa", "dica")],
        [cl(GEO, EST, "Produção e transformação dos espaços agrários", "Expansão da fronteira agrícola de 1970 a 2000"),
         cl(GEO, EST, "Diferentes formas de organização da produção", "Mecanização e pesquisa agropecuária no Cerrado")],
        "**Objetivo:** relacionar a expansão espacial da agricultura às transformações técnicas.\n\n**O que facilita:** B é a única alternativa ligada à tecnologia no campo.\n\n**O que dificulta:** o mapa tem muitas informações; o aluno precisa perceber que o avanço ocorre sobre o Cerrado e a borda da Amazônia.\n\n**Dados do INEP:** habilidade H17 (analisar fatores que explicam o impacto das novas tecnologias no processo de territorialização da produção); dificuldade mediana (cerca de 640 pontos). Segundo dados divulgados pela Memorize, cerca de 38% acertaram.",
        "Peça que os alunos sobreponham o mapa da questão a um mapa dos biomas brasileiros. Que biomas foram ocupados em cada década? Discuta os ganhos econômicos e os custos ambientais.",
        "A fronteira agrícola continua avançando no Matopiba e na Amazônia, e o desmatamento do Cerrado ganhou destaque nas discussões ambientais dos últimos anos.",
        recp("agro_hist", "embrapa", "rev_verde", "mem73"),
        (MEM.format(n=73), INEP)),
    "74": mc(
        "Texto de cartografia: é impossível fazer um mapa sem distorções, mas a escala é preservada nas **linhas de distorção nula**, que são as linhas onde a superfície de projeção **toca (tangência) ou corta (secância)** a Terra. As alternativas mostram cinco desenhos, com a linha de contato em destaque:\n- **A:** cilindro **tangente** ao globo na **Linha do Equador**;\n- **B:** cilindro **secante**, com duas linhas de contato em latitudes médias;\n- **C:** cone tangente num paralelo de latitude média;\n- **D:** cone secante em dois paralelos;\n- **E:** plano tocando o polo.\n\nA pergunta: qual projeção representa com menor distorção uma região perto do Equador?",
        "A menor distorção acontece **sobre a linha de contato** e cresce à medida que nos afastamos dela. Para uma região perto do Equador, a melhor escolha é a projeção cuja linha de distorção nula **é o próprio Equador**: o **cilindro tangente na Linha do Equador**. Resposta **A**.",
        {"B": "No cilindro secante, as linhas de distorção nula ficam **afastadas** do Equador (nas latitudes onde o cilindro corta o globo). No próprio Equador já há distorção.",
         "C": "O cone tangente preserva a escala num paralelo de latitude média, longe do Equador.",
         "D": "O cone secante também tem suas linhas de contato em latitudes médias.",
         "E": "O plano tocando o polo preserva a escala só no ponto de contato (o polo), o mais longe possível do Equador."},
        "Regra prática: **Equador → cilindro**; **latitudes médias → cone**; **polos → plano**. E a distorção é menor **sobre a linha de contato**.",
        [rec("mem74", "correta", "Memorize Vestibular"), rec("projecao", "enunciado"), rec("proj_cil", "B")],
        [cl(GEO, "Representação espacial", "Projeções cartográficas", "Linha de distorção nula: cilindro tangente no Equador")],
        "**Objetivo:** interpretar representações de projeções cartográficas e escolher a mais adequada a uma região.\n\n**O que facilita:** A é a única figura com a linha de contato no Equador.\n\n**O que dificulta:** B (cilindro secante) também é cilíndrica e tem **duas** linhas sem distorção, o que pode parecer \"melhor\"; mas nenhuma delas está no Equador.\n\n**Dados do INEP:** habilidade H6 (interpretar diferentes representações gráficas e cartográficas dos espaços geográficos); dificuldade mediana (cerca de 595 pontos). Segundo dados divulgados pela Memorize, cerca de 53% acertaram.",
        "Use uma laranja ou uma bola: enrole uma folha de papel em volta dela como cilindro, cone e plano, e marque onde o papel encosta. Mostre que só ali o desenho fica \"sem esticar\".",
        "A projeção de Mercator (cilíndrica) aumenta muito as áreas perto dos polos: no mapa, a Groenlândia parece ter tamanho parecido com o da África, que é muitas vezes maior. Isso alimenta debates sobre qual mapa usar nas escolas.",
        recp("projecao", "proj_cil", "mercator", "mem74"),
        (MEM.format(n=74), INEP)),
    "75": mc(
        "Texto de revista de história da saúde. A presença do **Estado brasileiro na Amazônia** se deve em grande parte aos **serviços de saúde pública** e ao **combate às endemias rurais** (malária, leishmaniose, doença de Chagas, febre amarela, esquistossomose...), que mobilizaram gerações de cientistas e sanitaristas. O texto compara com a **gripe espanhola**, que atingiu Belém num momento de saúde frágil, após o ciclo da borracha, com poucos médicos e mais mortes nas periferias.\n\nA pergunta: com que ações o Estado se fez presente na Amazônia?",
        "O Estado chegou à Amazônia levando **serviços de saúde pública**: combate a doenças, médicos, sanitaristas. Saúde é um **direito fundamental**; ao oferecer esses serviços, o Estado buscava **garantir direitos fundamentais aos cidadãos** da região. Resposta **D**.",
        {"A": "O texto fala de saúde, não de formação técnica.",
         "B": "Não há menção a proteção militar.",
         "C": "As ações de saúde atendiam à população em geral; o texto não fala em impor padrões higienistas aos indígenas especificamente.",
         "E": "O texto não trata de impedir a entrada de estrangeiros."},
        "Leia o começo do texto: \"a interiorização da presença do Estado... se deve aos **serviços de saúde pública**\". Saúde pública = direito do cidadão.",
        [rec("mem75", "correta", "Memorize Vestibular"), rec("gripe_esp", "analise")],
        [cl(HIS, HISC, "Brasil República (1889-1930)", "Saúde pública na Amazônia e a gripe espanhola em Belém"),
         cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Saúde como direito e presença do Estado")],
        "**Objetivo:** analisar a ação do Estado no enfrentamento de problemas sociais na Amazônia.\n\n**O que facilita:** o texto é explícito sobre os serviços de saúde.\n\n**O que dificulta:** a alternativa certa usa um termo jurídico mais amplo (\"direitos fundamentais\") do que o texto (\"saúde pública\"); C usa a palavra \"higienistas\", que lembra saúde.\n\n**Dados do INEP:** habilidade H8 (analisar a ação dos estados nacionais quanto à dinâmica dos fluxos populacionais e ao enfrentamento de problemas econômico-sociais); fácil (cerca de 554 pontos). Segundo dados divulgados pela Memorize, cerca de 46% acertaram.",
        "Peça que os alunos comparem a gripe espanhola em Belém (1918) e a covid-19 em Manaus (2020-2021): chegada da doença pelos rios, falta de médicos, impacto nas periferias. Que papel o Estado teve em cada caso?",
        "A crise de falta de oxigênio em Manaus, em janeiro de 2021, mostrou de novo as dificuldades de levar serviços de saúde ao interior da Amazônia, tema do texto da questão.",
        recp("gripe_esp", "mem75"),
        (MEM.format(n=75), INEP)),
}

salvar(PROVA, F)
