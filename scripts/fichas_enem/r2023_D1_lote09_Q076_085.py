#!/usr/bin/env python3
"""ENEM 2023, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 76 a 85."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_reaplicacao_D1_CD1"
FIL, GEO, HIS, SOC = "Filosofia", "Geografia", "História", "Sociologia"
FILC = "Filosofia: períodos e temas (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
GEOC = "Geografia: conceitos e população (complemento)"
HISC = "História: períodos e historiografia (complemento)"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2023-ppl/dia-1-questao-{n}"
NG84 = "https://nogabarito.com.br/questao/enem-2023-d1-ppl-azul-084"
INEP = "https://download.inep.gov.br/enem/provas_e_gabaritos/2023_PV_reaplicacao_PPL_D1_CD1.pdf"

for n in range(76, 86):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2023 PPL)", MEM.format(n=n), "comentario")
novo("ng84", "Questão 84 do ENEM 2023 PPL, com resolução (No Gabarito)", NG84, "comentario")
novo("polis", "Pólis", "https://pt.wikipedia.org/wiki/P%C3%B3lis", "wikipedia")
novo("dem_ateniense", "Democracia ateniense (inclui quem era e quem não era cidadão)", "https://pt.wikipedia.org/wiki/Democracia_ateniense", "wikipedia")
novo("agora", "Ágora", "https://pt.wikipedia.org/wiki/%C3%81gora", "wikipedia")
novo("const88", "Constituição brasileira de 1988", "https://pt.wikipedia.org/wiki/Constitui%C3%A7%C3%A3o_brasileira_de_1988", "wikipedia")
novo("participacao", "Participação social", "https://pt.wikipedia.org/wiki/Participa%C3%A7%C3%A3o_social_(participa%C3%A7%C3%A3o_p%C3%BAblica)", "wikipedia")
novo("constituinte", "Assembleia Nacional Constituinte de 1987", "https://pt.wikipedia.org/wiki/Assembleia_Constituinte_de_1988", "wikipedia")
novo("primavera", "Primavera Árabe", "https://pt.wikipedia.org/wiki/Protestos_no_mundo_%C3%A1rabe_em_2010-2011", "wikipedia")
novo("rev_egipcia", "Revolução Egípcia de 2011", "https://pt.wikipedia.org/wiki/Revolu%C3%A7%C3%A3o_Eg%C3%ADpcia_de_2011", "wikipedia")
novo("golpe_egito", "Golpe de Estado no Egito em 2013", "https://pt.wikipedia.org/wiki/Golpe_de_Estado_no_Egito_em_2013", "wikipedia")
novo("nheengatu", "Língua nheengatu", "https://pt.wikipedia.org/wiki/L%C3%ADngua_nheengatu", "wikipedia")
novo("linguas_gerais", "Línguas gerais", "https://pt.wikipedia.org/wiki/L%C3%ADnguas_gerais", "wikipedia")
novo("pombalino", "Período pombalino", "https://pt.wikipedia.org/wiki/Per%C3%ADodo_pombalino", "wikipedia")
novo("justica_equidade", "Justiça como equidade", "https://pt.wikipedia.org/wiki/Justi%C3%A7a_como_equidade", "wikipedia")
novo("teoria_justica", "Uma Teoria da Justiça (Rawls)", "https://pt.wikipedia.org/wiki/Uma_Teoria_da_Justi%C3%A7a", "wikipedia")
novo("veu", "Véu da ignorância", "https://pt.wikipedia.org/wiki/V%C3%A9u_da_ignor%C3%A2ncia", "wikipedia")
novo("valongo", "Cais do Valongo", "https://pt.wikipedia.org/wiki/Cais_do_Valongo", "wikipedia")
novo("heranca_africana", "Circuito Histórico e Arqueológico de Celebração da Herança Africana", "https://pt.wikipedia.org/wiki/Circuito_Hist%C3%B3rico_e_Arqueol%C3%B3gico_de_Celebra%C3%A7%C3%A3o_da_Heran%C3%A7a_Africana", "wikipedia")
novo("trafico", "Comércio de escravos no Atlântico", "https://pt.wikipedia.org/wiki/Tr%C3%A1fico_de_escravos", "wikipedia")
novo("fanon", "Pele Negra, Máscaras Brancas (Frantz Fanon)", "https://pt.wikipedia.org/wiki/Pele_Negra,_M%C3%A1scaras_Brancas", "wikipedia")
novo("movimento_negro", "Movimento negro no Brasil", "https://pt.wikipedia.org/wiki/Movimento_negro_no_Brasil", "wikipedia")
novo("cheias", "Cheias de Charme (telenovela de 2012)", "https://pt.wikipedia.org/wiki/Empreguetes", "wikipedia")
novo("domestico", "Empregado doméstico (inclui a PEC das Domésticas)", "https://pt.wikipedia.org/wiki/Empregado_dom%C3%A9stico", "wikipedia")
novo("curandeirismo", "Curandeirismo", "https://pt.wikipedia.org/wiki/Curandeirismo", "wikipedia")

F = {
    "76": mc(
        "Texto do historiador Jean-Pierre Vernant sobre a **pólis** grega. Uma característica da pólis é a **plena publicidade** das manifestações mais importantes da vida social: existe um **domínio público** (assuntos de interesse comum, discutidos às claras) oposto aos assuntos privados e aos processos secretos. A cultura grega se formou dando **a um círculo cada vez mais amplo, até o *demos* todo**, o acesso a um mundo antes reservado a uma aristocracia guerreira e sacerdotal.\n\nA pergunta: o surgimento da pólis resultou em quê?",
        "O texto descreve um movimento de **abertura**: o que era restrito a poucos (aristocratas e sacerdotes) passou a ser discutido em público e por um número cada vez maior de pessoas, até o *demos* (o povo). Isso é a **extensão da participação dos cidadãos**. Resposta **A**.",
        {"B": "O texto não fala de enriquecimento das famílias.",
         "C": "É o contrário: o acesso deixa de ser exclusivo de uma aristocracia.",
         "D": "A pólis não supervisiona assuntos monárquicos; ela substitui o poder concentrado por um espaço público.",
         "E": "A participação se ampliou, mas a pólis **não** era igualitária: mulheres, escravizados e estrangeiros (metecos) ficavam fora da cidadania. \"Comunidade igualitária\" exagera o que o texto diz."},
        "Cuidado com alternativas que **exageram** a ideia do texto. \"Círculo sempre mais amplo\" é **ampliação**, não igualdade total.",
        [rec("mem76", "correta", "Memorize Vestibular"), rec("polis", "enunciado"), rec("dem_ateniense", "E")],
        [cl(HIS, ORG, "Cidadania e democracia na Antiguidade", "A pólis e a ampliação do espaço público"),
         cl(HIS, HISC, "Grécia e Roma antigas", "Do poder aristocrático à participação do demos")],
        "**Objetivo:** identificar a mudança política trazida pela pólis grega.\n\n**O que facilita:** o texto descreve a ampliação do acesso \"ao demos todo\".\n\n**O que dificulta:** E parece correta para quem idealiza a democracia grega; é preciso lembrar quem ficava excluído da cidadania.\n\n**Dados do INEP:** habilidade H11 (identificar registros de práticas de grupos sociais no tempo e no espaço); fácil (cerca de 566 pontos). Segundo dados divulgados pela Memorize, cerca de 48% acertaram.",
        "Monte uma \"assembleia ateniense\" em sala: só podem votar os alunos que cumprirem os critérios de cidadania da época (homens adultos, filhos de atenienses). Discuta com a turma quem ficou de fora e compare com a cidadania hoje.",
        "Mecanismos como audiências públicas, conselhos e orçamento participativo retomam a ideia de levar decisões ao espaço público, um debate presente na democracia brasileira.",
        recp("polis", "dem_ateniense", "agora", "mem76"),
        (MEM.format(n=76), INEP)),
    "77": mc(
        "Texto de economistas do FMI: a **migração** é tema de intenso debate político. Ao analisar o impacto econômico nos países que recebem migrantes, constata-se que **a migração aumenta o crescimento econômico e a produtividade**. Nas economias avançadas, os imigrantes **aumentam a produção e a produtividade** no curto e no médio prazo: um aumento de 1 ponto percentual no fluxo de imigrantes (em relação ao total de empregados) aumenta a produção em quase 1%.\n\nA pergunta: em que aspecto os imigrantes contribuem?",
        "Mais trabalhadores, mais produção e mais produtividade: os imigrantes **movimentam o mercado de trabalho** e a economia dos países que os recebem. Resposta **E**.",
        {"A": "O texto trata de efeitos **econômicos**, não culturais.",
         "B": "Religião não é mencionada.",
         "C": "O texto não diz que os imigrantes fazem só serviços manuais; essa é uma ideia preconceituosa que o texto não apoia.",
         "D": "O texto não fala de auxílios do governo; fala de produção e produtividade."},
        "Quando a pergunta diz \"conforme o texto\", fique só com o que o texto fala: aqui, **produção, produtividade, emprego**.",
        [rec("mem77", "correta", "Memorize Vestibular")],
        [cl(GEO, GEOC, "População e demografia", "Imigração e crescimento econômico nas economias avançadas"),
         cl(SOC, SOCC, "Trabalho e sociedade", "Imigrantes e mercado de trabalho")],
        "**Objetivo:** analisar o papel dos fluxos migratórios na economia dos países receptores.\n\n**O que facilita:** o texto é direto.\n\n**O que dificulta:** C reproduz um estereótipo comum sobre imigrantes.\n\n**Dados do INEP:** habilidade H8 (analisar a ação dos estados nacionais no que se refere à dinâmica dos fluxos populacionais); fácil (cerca de 526 pontos). Segundo dados divulgados pela Memorize, cerca de 56% acertaram.",
        "Peça que os alunos pesquisem a história de imigrantes na própria cidade (italianos, japoneses, sírios, venezuelanos, haitianos...) e o que eles trouxeram para a economia local. Depois, discutam por que a migração gera debates políticos mesmo com dados econômicos favoráveis.",
        "O Brasil recebeu nos últimos anos muitos migrantes venezuelanos, acolhidos e interiorizados pela Operação Acolhida. Na Europa e nos Estados Unidos, a imigração está no centro das disputas eleitorais.",
        recp("mem77"),
        (MEM.format(n=77), INEP)),
    "78": mc(
        "Texto sobre o legado dos **movimentos sociais dos anos 1970-80**. Na mudança de regime que culminou com a **Constituição de 1988**, eles foram **os grandes atores**. Os valores democráticos da Carta são **inéditos**: a sociedade de antes de 1964 \"não se reconheceria\" nela. O processo estabeleceu **os fundamentos de uma nova sociedade**, marcada pelo **reconhecimento dos direitos de cidadania**.\n\nA pergunta: que resultado a ação desses atores produziu?",
        "Os movimentos sociais ajudaram a criar uma Constituição com valores **novos**, que mudaram a sociedade a ponto de ela não se reconhecer no passado. Eles produziram uma **transformação da realidade histórica**. Resposta **D**.",
        {"A": "Não há manipulação: o texto fala em conquista de direitos.",
         "B": "O Judiciário não foi subordinado; o texto fala da Constituição e da cidadania.",
         "C": "\"Imposição\" é negativa e não combina com o texto, que valoriza a ação dos movimentos.",
         "E": "Mudar a sociedade não é o mesmo que \"destruir princípios tradicionais\"; o texto fala em **construir** fundamentos novos."},
        "Repare no **tom** do texto: ele é positivo (\"grandes atores\", \"coroamento\", \"nova sociedade\"). Alternativas negativas (manipulação, imposição, destruição) não combinam.",
        [rec("mem78", "correta", "Memorize Vestibular"), rec("const88", "enunciado"), rec("constituinte", "analise")],
        [cl(SOC, SOCC, "Movimentos sociais", "Movimentos sociais e a Constituição de 1988"),
         cl(HIS, HISC, "Redemocratização e Nova República", "Constituinte e ampliação dos direitos de cidadania")],
        "**Objetivo:** reconhecer a atuação dos movimentos sociais na transformação da realidade.\n\n**O que facilita:** o texto é explícito sobre o papel dos movimentos.\n\n**O que dificulta:** E pode atrair quem lê \"a sociedade de antes de 1964 não se reconheceria\" como destruição do passado.\n\n**Dados do INEP:** habilidade H10 (reconhecer a dinâmica da organização dos movimentos sociais e a importância da participação da coletividade na transformação da realidade); fácil (cerca de 526 pontos). Segundo dados divulgados pela Memorize, cerca de 55% acertaram.",
        "Divida a turma em grupos (movimento negro, feminista, indígena, sindical, sanitarista) e peça que cada um encontre na Constituição um artigo ligado às lutas daquele movimento.",
        "A Constituição de 1988, chamada de \"Constituição Cidadã\", incorporou demandas do movimento negro (como a criminalização do racismo), do movimento feminista e dos povos indígenas, e criou instrumentos de participação, como os conselhos de políticas públicas.",
        recp("const88", "constituinte", "participacao", "mem78"),
        (MEM.format(n=78), INEP)),
    "79": mc(
        "Reportagem da BBC sobre a **Primavera Árabe**. Em janeiro de 2011, enquanto o presidente da Tunísia renunciava, ativistas **por democracia** no Egito convocaram protestos **por reformas**, usando a internet e as redes sociais. A população ocupou as ruas pedindo **melhoras econômicas e reformas políticas**; a praça Tahrir (\"Libertação\"), no Cairo, virou o centro do movimento **por democracia**.\n\nA pergunta: o que a revolução popular exigiu?",
        "Pedir **democracia** e **reformas políticas** é pedir liberdade de expressão, de reunião, de voto: **direitos civis** e políticos. Resposta **A**.",
        {"B": "Os manifestantes não pediam controle da religião.",
         "C": "O movimento não era contra a cultura islâmica; era contra governos autoritários.",
         "D": "O texto fala de ativistas por democracia, não de militantes radicais no poder.",
         "E": "É o contrário: os protestos eram **contra** governos autocráticos."},
        "Palavras repetidas no texto são pistas: **democracia** aparece duas vezes, e a praça se chama **Libertação**.",
        [rec("mem79", "correta", "Memorize Vestibular"), rec("primavera", "enunciado"), rec("rev_egipcia", "analise")],
        [cl(HIS, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Primavera Árabe no Egito"),
         cl(SOC, SOCC, "Movimentos sociais", "Redes sociais e mobilização por democracia")],
        "**Objetivo:** analisar movimentos sociais que contribuíram para mudanças nas disputas pelo poder.\n\n**O que facilita:** o texto repete a palavra \"democracia\".\n\n**O que dificulta:** quase nada; B e C refletem estereótipos sobre o mundo árabe.\n\n**Dados do INEP:** habilidade H13 (analisar a atuação dos movimentos sociais que contribuíram para mudanças ou rupturas em processos de disputa pelo poder); facílima (cerca de 513 pontos). Segundo dados divulgados pela Memorize, cerca de 70% acertaram.",
        "Monte uma linha do tempo da Primavera Árabe no Egito: protestos de 2011, queda de Mubarak, eleição de Morsi, golpe de 2013. Discuta por que muitos movimentos democráticos não conseguem consolidar a democracia.",
        "No Egito, a revolução de 2011 derrubou Hosni Mubarak, mas em 2013 um golpe militar retirou do poder o presidente eleito, Mohamed Morsi. O papel das redes sociais em protestos voltou a ser debatido em mobilizações em vários países.",
        recp("primavera", "rev_egipcia", "golpe_egito", "mem79"),
        (MEM.format(n=79), INEP)),
    "80": mc(
        "Reportagem: há uma década, Alter do Chão e Santarém (PA) **resgatam o nheengatu**, ensinando-o em 47 escolas, como a Escola Indígena Borari. O nheengatu (\"língua boa\"), ou **língua geral**, foi criado no século XVI pelos jesuítas a partir do **tupi**, foi a língua mais falada no Brasil e foi **proibido em 1758** por decreto do Marquês de Pombal.\n\nA pergunta: qual é o objetivo de ensinar essa língua?",
        "Ensinar nas escolas uma língua que foi proibida e quase desapareceu é **resgatar e valorizar a tradição cultural** dos povos da região, fortalecendo sua identidade. Resposta **D**.",
        {"A": "O ensino não visa resolver disputas legais; a proibição é do século XVIII.",
         "B": "Não se trata de deixar um dialeto \"mais bonito\"; trata-se de preservar uma língua e uma cultura.",
         "C": "Organizar gramáticas pode até ser necessário, mas o objetivo do ensino é a valorização cultural, não a gramática em si.",
         "E": "Não há relação com autoridades políticas."},
        "\"Resgatar\" uma língua proibida = recuperar a **memória** e a **identidade** de um povo.",
        [rec("mem80", "correta", "Memorize Vestibular"), rec("nheengatu", "enunciado"), rec("pombalino", "analise")],
        [cl(SOC, SOCC, "Cultura, identidade e alteridade", "Ensino do nheengatu em escolas do Pará"),
         cl(HIS, DIV, "História dos povos indígenas e a formação sócio-cultural brasileira", "Língua geral e sua proibição no período pombalino")],
        "**Objetivo:** identificar o sentido de práticas de valorização de línguas indígenas.\n\n**O que facilita:** o verbo \"resgatar\" aparece no texto.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H11 (identificar registros de práticas de grupos sociais no tempo e no espaço); facílima (cerca de 519 pontos). Segundo dados divulgados pela Memorize, cerca de 68% acertaram.",
        "Peça que os alunos pesquisem palavras de origem tupi no português do Brasil (nomes de lugares, plantas, animais). Depois, discuta por que Pombal proibiu a língua geral e impôs o português.",
        "Em 2023, o nheengatu foi reconhecido como língua oficial do Amazonas, ao lado de outras línguas indígenas. A UNESCO considera a língua seriamente ameaçada.",
        recp("nheengatu", "linguas_gerais", "pombalino", "mem80"),
        (MEM.format(n=80), INEP)),
    "81": mc(
        "Texto de John Rawls. Os **valores políticos** regem a vida social e definem os termos da cooperação. Na **teoria da justiça como equidade**, eles aparecem nos princípios de justiça: **liberdade política e civil igual para todos**, **justa igualdade de oportunidades**, reciprocidade econômica e **respeito mútuo entre os cidadãos**.\n\nA pergunta: a que regime político essa teoria é mais adequada?",
        "Liberdades iguais para todos, igualdade de oportunidades e respeito entre cidadãos são **pilares da democracia**. Resposta **E**.",
        {"A": "O fascismo suprime liberdades e direitos individuais.",
         "B": "O totalitarismo controla todos os aspectos da vida e não reconhece liberdade política igual.",
         "C": "No despotismo, um governante age sem limites e sem respeitar direitos dos súditos.",
         "D": "A autocracia concentra o poder numa pessoa ou grupo, sem participação igual dos cidadãos."},
        "Quatro alternativas descrevem regimes **autoritários**; só uma é compatível com **liberdade igual para todos**.",
        [rec("mem81", "correta", "Memorize Vestibular"), rec("justica_equidade", "enunciado"), rec("veu", "dica")],
        [cl(FIL, FILC, "Filosofia política", "Rawls: justiça como equidade e regime democrático"),
         cl(FIL, FILC, "Filosofia contemporânea", "Princípios de liberdade igual e igualdade de oportunidades")],
        "**Objetivo:** analisar a importância dos valores éticos na estruturação política (Rawls).\n\n**O que facilita:** as alternativas erradas são todas regimes autoritários.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H12 (analisar o papel da justiça como instituição na organização das sociedades); facílima (cerca de 478 pontos). Segundo dados divulgados pela Memorize, cerca de 78% acertaram.",
        "Faça o experimento do \"véu da ignorância\": os alunos devem criar regras para uma sociedade sem saber se serão ricos ou pobres, saudáveis ou doentes, de que gênero ou cor. Compare as regras com os princípios de Rawls.",
        "As ideias de Rawls aparecem em debates sobre políticas de igualdade de oportunidades, como cotas e programas de transferência de renda.",
        recp("justica_equidade", "teoria_justica", "veu", "mem81"),
        (MEM.format(n=81), INEP)),
    "82": mc(
        "**Texto I:** foto do **Cais do Valongo**, no Rio de Janeiro. **Texto II:** reportagem: principal porto de entrada de africanos escravizados no Brasil e nas Américas, o cais passou a integrar a lista do **Patrimônio Mundial da UNESCO** em 2017. O Brasil recebeu perto de **quatro milhões** de escravizados em mais de três séculos; pelo Valongo passou **cerca de um milhão**.\n\nA pergunta: ao ser reconhecido pela UNESCO, o sítio se inscreve como o quê?",
        "O Cais do Valongo guarda as marcas físicas da chegada de milhões de africanos escravizados. Reconhecê-lo como patrimônio é preservar a **memória de povos oprimidos** pela escravidão. Resposta **A**.",
        {"B": "Os africanos escravizados não eram \"imigrantes\": foram trazidos à força.",
         "C": "O cais não era um lugar de rituais cristãos; era local de desembarque e comércio de pessoas.",
         "D": "O valor do sítio não está em artefatos arquitetônicos, mas no que ele representa para a memória da escravidão.",
         "E": "Pelo cais chegaram africanos escravizados, não nobres portugueses."},
        "Pergunte: **quem** passou por aquele lugar e **o que** aconteceu ali? Patrimônios ligados à escravidão são \"lugares de memória\" do sofrimento de um povo.",
        [rec("mem82", "correta", "Memorize Vestibular"), rec("valongo", "enunciado"), rec("trafico", "B")],
        [cl(HIS, DIV, "Cultura Material e imaterial", "Cais do Valongo: patrimônio e memória da escravidão"),
         cl(HIS, DIV, "História cultural dos povos africanos", "Tráfico atlântico de africanos escravizados")],
        "**Objetivo:** reconhecer o patrimônio como representação da memória de grupos sociais.\n\n**O que facilita:** as alternativas erradas não combinam com a história do cais.\n\n**O que dificulta:** B pode atrair quem não diferencia migração forçada de imigração.\n\n**Observação sobre o texto:** a reportagem diz que a inscrição na lista da UNESCO ocorreu em 1º de março de 2017; segundo a Wikipédia, o título foi concedido em 9 de julho de 2017, na 41ª sessão do Comitê do Patrimônio Mundial. A diferença não afeta a resposta.\n\n**Dados do INEP:** habilidade H5 (identificar as manifestações ou representações da diversidade do patrimônio cultural e artístico em diferentes sociedades); facílima (cerca de 478 pontos). Segundo dados divulgados pela Memorize, cerca de 77% acertaram.",
        "Faça uma visita virtual ao Circuito da Herança Africana no Rio (Cais do Valongo, Pedra do Sal, Cemitério dos Pretos Novos). Peça que os alunos discutam por que esses lugares ficaram escondidos por tanto tempo.",
        "O Cais do Valongo faz parte do Circuito Histórico e Arqueológico de Celebração da Herança Africana, no Rio de Janeiro. Escavações arqueológicas na região portuária, iniciadas durante as obras de revitalização da zona portuária, revelaram o cais.",
        recp("valongo", "heranca_africana", "trafico", "mem82"),
        (MEM.format(n=82), INEP)),
    "83": mc(
        "Texto de Frantz Fanon (*Pele negra, máscaras brancas*). Nas Antilhas, o jovem negro que repete na escola **\"nossos pais, os gauleses\"** se **identifica com o explorador**, o civilizador, **o branco** que traz \"a verdade aos selvagens\". Ele adota **subjetivamente uma atitude de branco** e toma o herói branco como modelo.\n\nA pergunta: que elemento das relações sociais essa reflexão expõe?",
        "A escola colonial ensina ao jovem negro uma história em que o herói é sempre branco e o \"selvagem\" é o negro. Ele passa a ver a si mesmo pelos olhos do colonizador. Isso mostra um **racismo que está nas estruturas** (escola, cultura, história ensinada) e molda a própria identidade das pessoas: o **racismo estrutural**. Resposta **B**.",
        {"A": "O texto não trata de violência do Estado (polícia, prisões); trata de identidade formada pela educação.",
         "C": "A religião não é o tema.",
         "D": "Desemprego não é mencionado.",
         "E": "A escola aparece, mas o problema não é a falta de acesso à educação, e sim o **conteúdo racista** do que se ensina."},
        "O detalhe \"nossos pais, os gauleses\" é a chave: um jovem negro antilhano aprendendo que seus antepassados seriam os gauleses (franceses brancos). É o racismo ensinado como \"verdade\".",
        [rec("mem83", "correta", "Memorize Vestibular"), rec("fanon", "enunciado")],
        [cl(SOC, SOCC, "Relações étnico-raciais", "Fanon: identificação do jovem negro com o colonizador branco"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Socialização escolar e racismo estrutural")],
        "**Objetivo:** associar uma reflexão sobre socialização a um elemento estrutural das relações sociais.\n\n**O que facilita:** o texto é explícito sobre branco × negro.\n\n**O que dificulta:** E pode atrair porque a escola aparece no texto.\n\n**Dados do INEP:** habilidade H3 (associar as manifestações culturais do presente aos seus processos históricos); nível \"para não zerar\" na escala divulgada (cerca de 453 pontos). Segundo dados divulgados pela Memorize, cerca de 79% acertaram.",
        "Peça que os alunos analisem um livro didático antigo ou recente: quem aparece como herói? Que povos aparecem como \"civilizados\" e \"selvagens\"? Relacione com a Lei 10.639/2003, que tornou obrigatório o ensino de história e cultura afro-brasileira.",
        "Em 2023, a Lei nº 14.532 equiparou a injúria racial ao crime de racismo no Brasil. O conceito de racismo estrutural é muito usado no debate público para explicar desigualdades persistentes.",
        recp("fanon", "movimento_negro", "mem83"),
        (MEM.format(n=83), INEP)),
    "84": mc(
        "Diálogo de uma telenovela de **2012** (*Cheias de Charme*). Numa entrevista, empregadas domésticas e patroas discutem. A patroa Sonia diz: **\"Eu sou de um tempo em que os serviçais sabiam o seu lugar!\"**; a empregada responde: **\"Eu esqueci que a senhora pegou a época da escravidão!\"**. Outra patroa se gaba de dar \"quartinho\", sabão de coco e **\"copo, prato, talher, tudo separado\"**. A empregada reclama que tirar férias, \"como manda a lei\", é um sacrifício.\n\nA pergunta: que pensamento de sociedade o diálogo traduz?",
        "As falas das patroas mostram ideias herdadas da **escravidão**: \"saber o seu lugar\", o quartinho, os talheres **separados** (como se a empregada fosse inferior), a resistência a cumprir direitos como as férias. A própria empregada faz a ligação (\"a época da escravidão\"). O diálogo mostra **elementos do sistema do cativeiro colonial** que permanecem nas relações de trabalho doméstico. Resposta **C**.",
        {"A": "O diálogo não fala de expansão de bens culturais.",
         "B": "A menção a férias \"como manda a lei\" mostra direitos que **não são respeitados**; o diálogo não mostra avanço de contratos formais.",
         "D": "A telenovela é um produto da mídia, mas o diálogo não trata de vendas.",
         "E": "É o oposto: as falas mostram relações **atrasadas**, não modernizadas."},
        "Procure no texto as falas que **naturalizam a hierarquia** (\"saber o seu lugar\", \"tudo separado\"): elas apontam para heranças da escravidão.",
        [rec("ng84", "correta", "No Gabarito"), rec("mem84", "analise", "Memorize Vestibular"), rec("cheias", "enunciado")],
        [cl(SOC, SOCC, "Trabalho e sociedade", "Trabalho doméstico e heranças da escravidão em telenovela"),
         cl(SOC, SOCC, "Desigualdade e estratificação social", "Hierarquia entre patroas e empregadas")],
        "**Objetivo:** comparar pontos de vista sobre o trabalho doméstico e reconhecer permanências históricas.\n\n**O que facilita:** a própria personagem cita a escravidão.\n\n**O que dificulta:** quase nada; E é o oposto do que o texto mostra.\n\n**Dados do INEP:** habilidade H4 (comparar pontos de vista expressos em diferentes fontes sobre determinado aspecto da cultura); facílima (cerca de 506 pontos). Segundo dados divulgados pela Memorize, cerca de 65% acertaram.",
        "Exiba o clipe \"Vida de Empreguete\" e peça que os alunos listem as queixas das personagens. Depois, compare com os direitos garantidos às trabalhadoras domésticas a partir de 2013 e discuta por que eles demoraram tanto a chegar.",
        "Em 2013, a chamada PEC das Domésticas estendeu às trabalhadoras domésticas direitos já garantidos aos demais trabalhadores, como jornada limitada e horas extras. A telenovela é de 2012, quando esse debate estava em curso.",
        recp("cheias", "domestico", "mem84"),
        (NG84, MEM.format(n=84), INEP)),
    "85": mc(
        "Notícia de jornal de **1896**. O chefe de polícia do Rio de Janeiro prendeu o **curandeiro Breves**, depois de várias queixas sobre suas curas \"milagrosas\". Mas a prisão e as medidas \"contra a exploração da boa-fé\" tiveram de parar, porque os **advogados do curandeiro** o defenderam **em nome da liberdade de profissão** e da \"arte sobrenatural de cura com benzeduras e raminhos de alecrim\". O curandeiro continuou sua \"carreira de triunfo\".\n\nA pergunta: em que os pontos de vista da polícia e dos advogados se distanciam?",
        "Os dois lados falam **da mesma atividade** (as curas de Breves), mas a veem de modos opostos: para a **polícia**, é exploração da boa-fé e deve ser reprimida; para os **advogados**, é um ofício protegido pela liberdade de profissão. São **visões díspares sobre o mesmo tipo de ofício**. Resposta **A**.",
        {"B": "Nenhum dos lados elogia a ordem vigente; a polícia quer reprimir, os advogados defendem uma liberdade.",
         "C": "Não há regras sanitárias apresentadas pelos dois lados; a polícia age por queixas e os advogados invocam a liberdade de profissão.",
         "D": "Não há registros certificados: o curandeiro não é médico diplomado.",
         "E": "Não há regulamentos eugênicos no texto."},
        "Quando a questão pede como dois pontos de vista **se distanciam**, procure a alternativa que diga que eles **discordam** sobre a mesma coisa.",
        [rec("mem85", "correta", "Memorize Vestibular"), rec("curandeirismo", "enunciado")],
        [cl(HIS, HISC, "Brasil República (1889-1930)", "Curandeirismo e repressão policial no início da República"),
         cl(HIS, HISC, "Historiografia e fontes históricas", "Jornal como fonte: pontos de vista em conflito")],
        "**Objetivo:** comparar pontos de vista sobre práticas populares de cura num documento histórico.\n\n**O que facilita:** o texto apresenta claramente os dois lados.\n\n**O que dificulta:** o vocabulário do século XIX (\"esculápio\", \"benemérito\") e a ironia do jornalista; C e E usam termos ligados à medicina e à saúde pública da época.\n\n**Dados do INEP:** habilidade H14 (comparar diferentes pontos de vista sobre fatos de natureza histórico-geográfica); fácil (cerca de 572 pontos). Segundo dados divulgados pela Memorize, cerca de 50% acertaram.",
        "Peça que os alunos identifiquem as palavras irônicas do jornalista (\"milagroso esculápio\", \"benemérito\", \"carreira de triunfo\"). Depois, pesquise com a turma benzedeiras e raizeiros da região hoje: como essas práticas são vistas?",
        "O curandeirismo continua previsto como crime no Código Penal brasileiro, e o limite entre saberes tradicionais de cura e exercício ilegal da medicina ainda gera debate.",
        recp("curandeirismo", "mem85"),
        (MEM.format(n=85), INEP)),
}

salvar(PROVA, F)
