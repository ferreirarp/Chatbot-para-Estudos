#!/usr/bin/env python3
"""ENEM 2026, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 76 a 85."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2026_regular_D1_CD1"
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
HCOMP = "História: períodos e historiografia (complemento)"
FCOMP = "Filosofia: períodos e temas (complemento)"
SCOMP = "Sociologia: conceitos e temas (complemento)"
OT = "https://www.otempo.com.br/enem/2026/questao-{n}-dia-1"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2026/primeiro-dia/{s}/"
ASS = "https://plataformaassaad.com.br/?p={p}"
TMH = "https://www.todamateria.com.br/gabarito-comentado-enem-2026-prova-de-ciencias-humanas/"

novo("tm_ch", "Gabarito comentado ENEM 2026: Ciências Humanas (Toda Matéria)", TMH, "comentario")
SLUG = {
    76: "os-cursos-de-formacao-ofertados-pelos-centros-mencionados-no-texto-contribuem-para-a",
    77: "a-reflexao-proposta-por-aristoteles-acerca-das-acoes-voluntarias-ou-involuntarias-mostra-se-fundamental-para-a-sua-etica-porque-infere-a",
    78: "de-acordo-com-o-autor-o-tratamento-dado-aos-sujeitos-mencionados-no-texto-indica-que-os-mosteiros-medievais-eram",
    79: "o-tombamento-do-patrimonio-historico-e-cultural-apresentado-no-texto-e-um-reconhecimento-nacional-para-a",
    80: "para-atenuar-o-problema-social-do-contexto-apresentado-e-necessaria-a-ampliacao-de-politicas-publicas-de",
    81: "considerando-o-momento-historico-da-guerra-do-contestado-1912-1916-qual-e-a-consequencia-da-situacao-descrita-no-texto",
    83: "considerando-o-texto-um-processo-que-proporcionou-as-diferentes-inter-relacoes-entre-o-rural-e-o-urbano-foi-a",
    84: "nos-contextos-socio-historicos-descritos-nos-textos-o-movimento-reivindica-a",
    85: "qual-e-o-aspecto-central-da-reflexao-apresentada-por-gaston-bachelard-acerca-do-mundo-contemporaneo",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
for n in (82, 83):
    novo(f"ot{n}", f"Questão {n}: enunciado e resolução (O Tempo)", OT.format(n=n), "comentario")
for n in (76, 77, 78, 79, 80, 81, 84, 85):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (Plataforma Assaad)", ASS.format(p=85503 + n), "comentario")
novo("vw78", "ENEM 2026 cobra questão sobre mosteiros medievais (Vestibulando Web)", "https://www.vestibulandoweb.com.br/questoes/enem-2026-cobra-questao-sobre-mosteiros-medievais-confira/amp/", "comentario")
novo("midiamax_tiaeva", "Fundadora de quilombo em Campo Grande, Tia Eva vira questão do ENEM (Midiamax)", "https://midiamax.com.br/cotidiano/2026/fundadora-quilombo-campo-grande-tia-eva-vira-questao-prova-enem/", "artigo")
novo("acritica_tiaeva", "Comunidade Tia Eva, primeiro quilombo tombado pelo Iphan (A Crítica)", "https://acritica.net/cultura/comunidade-tia-eva-primeiro-quilombo-tombado-iphan/", "artigo")
novo("feminismo_br", "Feminism in Brazil (Wikipedia em inglês)", "https://en.wikipedia.org/wiki/Feminism_in_Brazil", "wikipedia")

F = {
    "76": mc(
        "O texto descreve os **Centros de Formação e Capacitação Técnica em Agroecologia**, criados pelo **MST** para oferecer cursos técnicos e superiores e funcionar como institutos de educação, pesquisa e extensão para a agroecologia **na reforma agrária**. O objetivo é formar agricultores e extensionistas para difundir a agroecologia em **assentamentos**, em outros estados e até em outros países (Argentina, Paraguai).\n\nA pergunta: para que contribuem esses cursos?",
        "Os cursos preparam pessoas para produzir e organizar a vida nos **assentamentos da reforma agrária**, com outro modelo de agricultura. Fortalecer assentamentos e um modo de produção diferente do latifúndio monocultor contribui para a **transformação da realidade fundiária** (a forma como a terra está distribuída e é usada). Resposta **B**.",
        {"A": "O coronelismo é o poder dos grandes proprietários sobre a população rural; o texto descreve o contrário.",
         "C": "O texto fala de formação técnica, não de crédito rural.",
         "D": "O MST defende a reforma agrária; os cursos não servem para valorizar a propriedade privada.",
         "E": "Os cursos difundem a agroecologia em assentamentos, não ampliam organizações capitalistas."},
        "\"Fundiária\" vem de *fundo* (terra): **realidade fundiária** = como a terra é distribuída. Assentamentos e reforma agrária mexem diretamente nisso.",
        [rec("ass76", "correta", "Plataforma Assaad"), rec("desc76", "analise", "Descomplica")],
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "MST, agroecologia e reforma agrária"),
         cl(SOC, SCOMP, "Movimentos sociais", "Formação técnica em movimentos sociais do campo")],
        "**Objetivo:** relacionar a formação em agroecologia nos assentamentos à transformação da estrutura agrária.\n\n**O que facilita:** o texto cita \"reforma agrária\" e \"assentamentos\".\n\n**O que dificulta:** o termo \"fundiária\" pode ser desconhecido.\n\n**Observação:** a questão foi alvo de críticas de entidades do agronegócio e de um pedido de anulação, segundo a imprensa; o gabarito oficial manteve a letra B.",
        "Mostre dados sobre concentração de terras no Brasil (índice de Gini fundiário) e o mapa dos assentamentos. Peça que a turma compare agroecologia e monocultura: o que se produz, para quem e com que impactos.",
        "A questão gerou debate político depois da prova, com críticas de entidades do agronegócio. O tema da reforma agrária segue presente no Congresso e nas políticas de alimentação.",
        recp("ass76", "desc76"),
        (ASS.format(p=85579), DESC.format(s=SLUG[76]))),
    "77": mc(
        "No trecho da *Ética a Nicômaco*, Aristóteles diz que a virtude diz respeito aos **meios** (às ações) e, por isso, **está em nosso poder**, assim como o vício: se depende de nós agir, também depende de nós não agir. Logo, \"**depende de nós** praticar atos nobres ou vis\" e, portanto, ser virtuosos ou viciosos.\n\nA pergunta: por que a reflexão sobre ações voluntárias é fundamental para a ética de Aristóteles?",
        "Se o ato depende de nós (é **voluntário**), podemos ser **elogiados ou censurados** por ele. Essa ideia é a base da **responsabilidade moral**: quem escolhe responde pelo que escolheu. Resposta **E**: **responsabilidade do agente pelas consequências das escolhas**.",
        {"A": "Aristóteles diz o contrário: a virtude e o vício dependem de nós, não do acaso.",
         "B": "O texto não fala de obedecer a outras pessoas para se livrar da culpa.",
         "C": "O texto trata de ações humanas, não de fenômenos do cosmos.",
         "D": "Os deuses não aparecem; o fundamento é a escolha humana."},
        "Frase-chave: \"**depende de nós**\". Se depende de nós, somos **responsáveis**.",
        [rec("ass77", "correta", "Plataforma Assaad"), rec("desc77", "analise", "Descomplica")],
        [cl(FIL, FCOMP, "Ética e moral", "Aristóteles: ação voluntária e responsabilidade moral"),
         cl(FIL, FCOMP, "Filosofia antiga", "Ética a Nicômaco")],
        "**Objetivo:** reconhecer a relação entre voluntariedade e responsabilidade na ética aristotélica.\n\n**O que facilita:** a repetição de \"depende de nós\".\n\n**O que dificulta:** as alternativas erradas usam termos abstratos (imanência, transcendência), que podem confundir.",
        "Apresente situações (alguém empurrado contra uma vitrine; alguém que quebra a vitrine por raiva; alguém que bebeu e quebrou) e peça que a turma decida quem é responsável e por quê. Relacione com a distinção de Aristóteles.",
        "O direito penal usa ideias semelhantes: distingue crime doloso (com intenção) de culposo e considera se a pessoa podia agir de outro modo.",
        recp("ass77", "desc77"),
        (ASS.format(p=85580), DESC.format(s=SLUG[77]))),
    "78": mc(
        "O historiador Hilário Franco Júnior conta que, depois da vitória do cristianismo (fim do século IV), muitas pessoas quiseram se isolar para a vida religiosa. Vinham de todas as origens, mas, na Idade Média, os mosteiros se tornaram **refúgio sobretudo da nobreza**. Os mais humildes, quando aceitos, ficavam numa **posição inferior**, \"semimonásticos\", como os conversos.\n\nA pergunta: o tratamento dado a essas pessoas indica que os mosteiros eram o quê?",
        "Os mosteiros deveriam ser um lugar fora do \"mundo\", mas dentro deles a **hierarquia social de fora se repetia**: nobres no topo, humildes em posição inferior. Eles eram **reproduções das relações externas**. Resposta **D**.",
        {"A": "O texto não fala de disputas internas entre os monges.",
         "B": "Havia devoção ascética nos mosteiros, mas a pergunta é sobre o que o **tratamento desigual** revela.",
         "C": "Conflitos teológicos não aparecem no texto.",
         "E": "Os templários eram uma ordem militar; o texto fala de mosteiros em geral."},
        "Quando um espaço \"separado\" do mundo tem a mesma hierarquia de fora, ele **reproduz** a sociedade. Procure a palavra que expressa essa repetição.",
        [rec("ass78", "correta", "Plataforma Assaad"), rec("vw78", "analise", "Vestibulando Web"), rec("desc78", "B", "Descomplica")],
        [cl(HIS, HCOMP, "Idade Média", "Mosteiros medievais e hierarquia social"),
         cl(SOC, SCOMP, "Desigualdade e estratificação social", "Sociedade de ordens reproduzida na vida religiosa")],
        "**Objetivo:** reconhecer a reprodução da hierarquia social dentro de instituições religiosas medievais.\n\n**O que facilita:** o contraste entre nobres e humildes no texto.\n\n**O que dificulta:** B descreve algo verdadeiro sobre mosteiros, mas não responde ao comando.",
        "Relembre a sociedade de ordens (os que rezam, os que guerreiam, os que trabalham). Depois, peça que a turma identifique instituições atuais que dizem ser abertas a todos, mas reproduzem desigualdades.",
        "Debates sobre desigualdade dentro de instituições (escolas, igrejas, empresas) retomam a ideia do texto: espaços que se dizem iguais podem repetir hierarquias de fora.",
        recp("ass78", "vw78"),
        (ASS.format(p=85581), DESC.format(s=SLUG[78]))),
    "79": mc(
        "O texto, do g1, apresenta **Tia Eva** (Eva Maria de Jesus), mulher ex-escravizada que, em 1905, fundou em Campo Grande (MS) uma comunidade que virou um dos mais antigos **territórios quilombolas urbanos** do país. Hoje com cerca de 250 famílias descendentes, é o **primeiro quilombo tombado pelo Iphan**, a pedido da própria comunidade.\n\nA pergunta: o tombamento é um reconhecimento nacional para quê?",
        "Um quilombo fundado por uma mulher que saiu da escravidão e manteve sua comunidade por mais de um século é um símbolo da luta da população negra. Tombá-lo é reconhecer oficialmente a **memória social da resistência negra**. Resposta **A**.",
        {"B": "A comunidade é quilombola (negra), não indígena.",
         "C": "O quilombo é urbano, e o tombamento não trata de folclore.",
         "D": "A comunidade é de 1905; o reconhecimento não é pela arquitetura colonial.",
         "E": "O tombamento homenageia a comunidade quilombola, não o movimento abolicionista."},
        "**Quilombo** = símbolo de resistência negra. Patrimônio cultural protege **memórias e modos de vida**, não só prédios bonitos.",
        [rec("ass79", "correta", "Plataforma Assaad"), rec("desc79", "analise", "Descomplica"), rec("midiamax_tiaeva", "dica", "Midiamax")],
        [cl(HIS, DIV, "Cultura Material e imaterial", "Tombamento do quilombo Tia Eva pelo Iphan"),
         cl(SOC, SCOMP, "Relações étnico-raciais", "Memória da resistência negra e patrimônio")],
        "**Objetivo:** compreender o tombamento como reconhecimento de memórias sociais.\n\n**O que facilita:** a história de Tia Eva no texto.\n\n**O que dificulta:** D atrai quem associa tombamento só a construções antigas.",
        "Peça que a turma pesquise se há comunidades quilombolas na sua região e como vivem. Discuta a diferença entre tombar um prédio e reconhecer um território com seus modos de vida.",
        "O tombamento do quilombo Tia Eva foi noticiado como o primeiro com base no artigo 216 da Constituição, que determina o tombamento de documentos e sítios ligados aos antigos quilombos.",
        recp("ass79", "acritica_tiaeva"),
        (ASS.format(p=85582), DESC.format(s=SLUG[79]))),
    "80": mc(
        "O texto, do g1, traz a fala de um pesquisador de agroecologia: a **fome** num país que é grande produtor de alimentos como o Brasil **não é um paradoxo**. Isso porque a produção é voltada para **commodities** (soja, milho, trigo, café), principalmente grãos para **ração animal** e para **exportação**. O cultivo interno é muito voltado para a indústria, não para o consumo humano direto.\n\nA pergunta: que política pública ajudaria a atenuar o problema?",
        "Se o problema é que a grande produção vai para exportação e ração, é preciso fortalecer quem produz **comida para o mercado interno**: a **agricultura familiar**, responsável por grande parte dos alimentos que chegam à mesa (feijão, mandioca, hortaliças). Isso se faz com **crédito financeiro**. Resposta **B**.",
        {"A": "O texto trata da produção de alimentos, não da qualificação de trabalhadores urbanos.",
         "C": "Incentivar o setor agroexportador reforçaria o modelo que o texto aponta como causa do problema.",
         "D": "O problema não é concorrência estrangeira; é para onde a produção é destinada.",
         "E": "Desenvolvimento tecnológico não resolve, por si só, a destinação da produção."},
        "Primeiro identifique a **causa** apontada pelo texto (produção para exportação e ração). Depois escolha a política que **age sobre essa causa**.",
        [rec("ass80", "correta", "Plataforma Assaad"), rec("desc80", "C", "Descomplica")],
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Agronegócio exportador, agricultura familiar e fome"),
         cl(GEO, PROD, "Economia agro-exportadora brasileira", "Commodities e segurança alimentar")],
        "**Objetivo:** propor uma política pública coerente com o problema descrito.\n\n**O que facilita:** o texto explica a causa da aparente contradição.\n\n**O que dificulta:** C atrai quem associa agronegócio à produção de comida em geral.\n\n**Observação:** a questão também foi criticada por entidades do agronegócio depois da prova; o gabarito oficial é B.",
        "Peça que a turma liste o que comeu no dia anterior e pesquise de onde vem cada alimento (agricultura familiar ou agronegócio exportador). Discuta o papel do Pronaf e do Programa de Aquisição de Alimentos.",
        "O Brasil saiu do Mapa da Fome da ONU em 2014, voltou a ele anos depois e, segundo a FAO, saiu novamente em 2025. Programas de compra de alimentos da agricultura familiar para a merenda escolar fazem parte dessas políticas.",
        recp("ass80", "desc80"),
        (ASS.format(p=85583), DESC.format(s=SLUG[80]))),
    "81": mc(
        "O texto é um trecho sobre as atividades da **Brazil Railway Company**, empresa estrangeira que construiu ferrovia no Sul do Brasil. Ela diz que seu programa busca o **rápido desenvolvimento** de uma região \"fértil e por muito tempo abandonada\": baixar tarifas, **introduzir imigrantes**, estabelecer **colônias**, criar indústrias, e assim obter **retribuição ao seu capital**.\n\nA pergunta: considerando a Guerra do Contestado (1912-1916), qual foi a consequência dessa situação?",
        "A região não estava \"abandonada\": nela viviam **posseiros e sertanejos** que ocupavam a terra havia gerações. A ferrovia recebeu terras ao longo dos trilhos, e a empresa expulsou esses moradores para explorar madeira e vender lotes a colonos. A **modernização da economia** veio **prejudicando as comunidades locais**, o que alimentou a revolta do Contestado. Resposta **D**.\n\n*Atenção:* no banco de questões, o texto das alternativas aparece deslocado. Na prova, a D é \"Modernização da economia, prejudicando as comunidades locais\".",
        {"A": "Na prova: desenvolvimento do transporte reduzindo impactos ambientais. A ferrovia veio com exploração de madeira em grande escala, não com redução de impactos.",
         "B": "Na prova: expansão da propriedade familiar acirrando conflitos. É o contrário: os posseiros **perderam** suas terras.",
         "C": "Na prova: investimento em educação tecnológica diminuindo o êxodo rural. Não há relação com o Contestado.",
         "E": "Na prova: promoção da imigração aumentando desigualdades. A imigração fazia parte do plano, mas a consequência central foi a expulsão das comunidades locais."},
        "Desconfie de textos de **empresas** sobre regiões \"abandonadas\": quase sempre havia gente vivendo ali. No Contestado, essa gente era de posseiros e caboclos.",
        [rec("ass81", "correta", "Plataforma Assaad"), rec("desc81", "analise", "Descomplica")],
        [cl(HIS, HCOMP, "Brasil República (1889-1930)", "Guerra do Contestado e a Brazil Railway Company"),
         cl(HIS, ORG, "Políticas de colonização, migração, imigração e emigração no Brasil nos séculos XIX e XX", "Colonização e expulsão de posseiros no Sul")],
        "**Objetivo:** relacionar a ação de uma empresa estrangeira ao conflito do Contestado.\n\n**O que facilita:** saber que o Contestado envolveu a expulsão de posseiros.\n\n**O que dificulta:** E é parcialmente verdadeira; o aluno precisa escolher a consequência central.\n\n**Observação para o banco:** as alternativas estão com o texto deslocado (o final de uma aparece no começo da seguinte). A letra D da prova é \"Modernização da economia, prejudicando as comunidades locais\".",
        "Leia o texto da empresa e peça que a turma reescreva o mesmo trecho do ponto de vista de um posseiro da região. Compare as duas versões e discuta quem narra a história do \"progresso\".",
        "Conflitos entre grandes projetos (ferrovias, hidrelétricas, mineração) e comunidades locais continuam no Brasil, e o Contestado é um exemplo histórico muito citado.",
        recp("ass81", "desc81"),
        (ASS.format(p=85584), DESC.format(s=SLUG[81]))),
    "82": mc(
        "O texto lembra que, durante a ditadura militar, o **Milagre Econômico** (1968-1973) levou o Brasil a crescer mais de 10% ao ano. Mas surgiram sinais de desgaste, e a **década de 1980** ficou conhecida como \"a década perdida\": inflação altíssima, correção monetária diária e queda da atividade industrial.\n\nA pergunta: qual foi uma causa dessa recessão?",
        "O crescimento do Milagre foi financiado em boa parte com **empréstimos estrangeiros**, a juros que subiam conforme o mercado internacional. Com as crises do petróleo (1973 e 1979) e a alta dos juros nos EUA, a **dívida externa** explodiu, o país ficou sem dólares e entrou em crise. Resposta **E**: **ampliação do endividamento externo**.",
        {"A": "As privatizações aconteceram principalmente nos anos 1990, depois da década perdida.",
         "B": "O sistema tributário complexo é um problema antigo, mas não é a causa apontada para essa recessão.",
         "C": "O período militar investiu em grandes obras de infraestrutura; a falta delas não explica a crise.",
         "D": "A falta de mão de obra qualificada não é a causa principal da crise dos anos 1980."},
        "Milagre econômico = crescimento com **dinheiro emprestado**. A conta chegou nos anos 1980: **dívida externa**.",
        [rec("ot82", "correta", "O Tempo"), rec("tm_ch", "analise", "Toda Matéria")],
        [cl(HIS, HCOMP, "Ditadura militar (1964-1985)", "Milagre econômico, dívida externa e década perdida"),
         cl(HIS, PROD, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Crise do modelo de desenvolvimento")],
        "**Objetivo:** identificar a causa da crise econômica dos anos 1980.\n\n**O que facilita:** a relação entre o crescimento do Milagre e o período seguinte.\n\n**O que dificulta:** A atrai quem associa crise a privatização; exige localizar as privatizações nos anos 1990.",
        "Monte com a turma uma linha do tempo econômica: Milagre, crises do petróleo, dívida externa, hiperinflação, planos econômicos e Plano Real. Peça que cada grupo explique uma etapa.",
        "A memória da hiperinflação explica parte da preocupação dos brasileiros com a inflação até hoje e o papel do Banco Central no controle de preços.",
        recp("ot82", "tm_ch"),
        (OT.format(n=82), TMH)),
    "83": mc(
        "O texto, do IBGE, diz que estudos sobre cidade e campo propõem uma nova abordagem: há áreas que **não são só rurais nem só urbanas**. Antes marcadamente rurais, elas foram **incorporando elementos do urbano**, num processo que mistura paisagem, economia, cultura e relações sociais: um **amálgama** das lógicas rural e urbana.\n\nA pergunta: que processo proporcionou essas inter-relações entre rural e urbano?",
        "Elementos urbanos chegaram ao campo em grande parte pela **comunicação**: rádio, TV, telefone celular e internet levam informação, consumo, serviços e hábitos da cidade para áreas rurais, e conectam o produtor rural aos mercados. É a **evolução da tecnologia comunicacional**. Resposta **E**.",
        {"A": "Conurbação é a junção de cidades vizinhas; não explica a mistura entre rural e urbano em áreas rurais.",
         "B": "A degradação ambiental não diminuiu, e não tem relação com o tema.",
         "C": "Terras devolutas são terras públicas sem uso definido; não explicam a interação rural-urbana.",
         "D": "A redução da migração não explica a chegada de elementos urbanos ao campo."},
        "Pense no que **liga** campo e cidade mesmo à distância: transporte e, principalmente, **comunicação** (internet no celular de quem mora no campo).",
        [rec("ot83", "correta", "O Tempo"), rec("desc83", "A", "Descomplica")],
        [cl(GEO, ORG, "Vida urbana", "Interação rural-urbano e novas ruralidades"),
         cl(GEO, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Tecnologias de comunicação no campo")],
        "**Objetivo:** identificar um processo que aproxima o rural e o urbano.\n\n**O que facilita:** a ideia de \"elementos típicos do urbano\" chegando ao rural.\n\n**O que dificulta:** A atrai por tratar de expansão urbana; mas conurbação é fenômeno entre cidades.",
        "Peça que alunos que têm parentes no campo contem como era e como é a vida lá: o que mudou com o celular e a internet? Relacione com o conceito de \"novas ruralidades\".",
        "A expansão da internet no campo, inclusive por satélite, mudou a comercialização da produção, o acesso a serviços bancários e o lazer das populações rurais.",
        recp("ot83", "desc83"),
        (OT.format(n=83), DESC.format(s=SLUG[83]))),
    "84": mc(
        "Dois textos. O **Texto 1** conta que a **Federação Brasileira pelo Progresso Feminino** (FBPF) conduziu o movimento pelo **voto feminino** no Brasil: escrevia nos jornais e pressionava diretamente os parlamentares, com cartas, telegramas, presença no Congresso e reuniões com políticos. O **Texto 2**, do TSE, diz que a luta das mulheres continua: elas são quase **53% do eleitorado**, mas são **minoria nos cargos eletivos**.\n\nA pergunta: o que o movimento de mulheres reivindica nos dois contextos?",
        "No início do século XX, a luta era pelo direito de **votar e ser votada**. Hoje, a luta é para **ocupar os cargos** em que se tomam as decisões. Nos dois casos, o que se reivindica é a **participação na esfera decisória** da política. Resposta **C**.",
        {"A": "O voto e a representação são direitos coletivos, não interesses particulares.",
         "B": "O movimento contesta o discurso patriarcal, não se apropria dele.",
         "D": "Escrever em jornais foi um **meio** de luta, não o objetivo.",
         "E": "Mobilizar a opinião pública também foi um meio; a reivindicação é participar das decisões."},
        "Separe **meios** (jornais, telegramas, pressão) de **fins** (o que se quer conquistar). O comando pergunta o que o movimento **reivindica**.",
        [rec("ass84", "correta", "Plataforma Assaad"), rec("desc84", "E", "Descomplica"), rec("feminismo_br", "dica")],
        [cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Sufrágio feminino e sub-representação política das mulheres"),
         cl(SOC, SCOMP, "Gênero e sexualidade", "Mulheres nos espaços de poder")],
        "**Objetivo:** identificar a reivindicação comum do movimento de mulheres em dois momentos históricos.\n\n**O que facilita:** os dois textos tratam de voto e cargos eletivos.\n\n**O que dificulta:** D e E descrevem os meios de ação da FBPF no Texto 1.",
        "Peça que a turma pesquise quantas mulheres há na Câmara Municipal da cidade, na Assembleia do estado e no Congresso. Compare com a proporção de eleitoras e discuta as causas da diferença.",
        "O voto feminino foi garantido no Código Eleitoral de 1932. Hoje a lei exige que os partidos reservem ao menos 30% das candidaturas para mulheres, mas a proporção de eleitas continua bem abaixo disso.",
        recp("ass84", "feminismo_br"),
        (ASS.format(p=85587), DESC.format(s=SLUG[84]))),
    "85": mc(
        "No trecho de *A poética do espaço*, Gaston Bachelard diz que, em Paris, \"não há casas\": as pessoas vivem em **caixas superpostas**. O quarto é \"um lugar geométrico, um buraco convencional\", localizado pelo **número da rua e do andar**. As casas não têm raízes, \"os elevadores destroem os heroísmos da escada\", e \"as casas não estão mais na natureza\". As relações com a moradia \"se tornam fictícias\".\n\nA pergunta: qual é o aspecto central da reflexão de Bachelard sobre o mundo contemporâneo?",
        "Bachelard critica a cidade moderna organizada de modo **geométrico, numerado e funcional**: moradias empilhadas, iguais, identificadas por números, sem ligação com a terra nem com a imaginação. É a **racionalização dos espaços urbanos**, que torna a relação com a casa artificial. Resposta **B**.",
        {"A": "O elevador aparece como exemplo, mas o texto não fala de tecnologias assistivas (para pessoas com deficiência).",
         "C": "O texto não trata de direitos sociais.",
         "D": "Políticas inclusivas não aparecem.",
         "E": "Normas morais não são o tema; o tema é a experiência do espaço."},
        "Repare no vocabulário de **medida e ordem**: \"geométrico\", \"número da rua\", \"algarismo do andar\", \"caixas\". Ele aponta para a racionalização do espaço.",
        [rec("ass85", "correta", "Plataforma Assaad"), rec("desc85", "A", "Descomplica")],
        [cl(FIL, FCOMP, "Filosofia contemporânea", "Bachelard: a casa e a racionalização do espaço urbano"),
         cl(GEO, ORG, "Vida urbana", "Verticalização e padronização da moradia nas grandes cidades")],
        "**Objetivo:** identificar a crítica central de um texto filosófico sobre a moradia urbana.\n\n**O que facilita:** as imagens de caixas, números e geometria.\n\n**O que dificulta:** A atrai pela menção ao elevador.",
        "Peça que cada aluno descreva a casa onde mora (ou de um avô) e um apartamento de prédio grande. Que lembranças e sentimentos cada uma desperta? Relacione com a crítica de Bachelard.",
        "A verticalização das grandes cidades brasileiras, com prédios cada vez mais altos e apartamentos menores, é tema de debates sobre planos diretores e qualidade de vida urbana.",
        recp("ass85", "desc85"),
        (ASS.format(p=85588), DESC.format(s=SLUG[85]))),
}

salvar(PROVA, F)
