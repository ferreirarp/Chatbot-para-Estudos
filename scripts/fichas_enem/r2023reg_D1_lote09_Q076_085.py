#!/usr/bin/env python3
"""ENEM 2023, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 76 a 85."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_regular_D1_CD1"
GEO, HIS, FIL, SOC = "Geografia", "História", "Filosofia", "Sociologia"
GEOC = "Geografia: conceitos e população (complemento)"
HISC = "História: períodos e historiografia (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2023/enem-dia-1-prova-azul-05-11-2023-dia-1-azul/questao-{n}-geral-dia-1-azul-enem-2023"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2023/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2023/1dia/enem2023_1dia.pdf"

novo("obj", "Resolução comentada do 1º dia do ENEM 2023 (Curso Objetivo, PDF)", OBJ, "comentario")
SLUG = {
    76: "qual-fator-foi-determinante-para-mudanca-indicador-apresentado-no-grafico",
    77: "escrito-em-1828-o-texto-expressa-seguinte-ideia-de-origem-iluminista",
    78: "pratica-agricola-destacada-no-texto-apresenta-como-vantagem-no-espaco-urbano",
    79: "postura-determinista-adotada-pelo-personagem-gerineldo-contrasta-com-ideia-existencialista-conti",
    80: "os-sindicatos-rurais-foram-tratados-da-forma-descrita-no-texto-porque-o-governo-pretendia-utiliza-lo",
    81: "o-texto-apresenta-uma-relacao-de-calculo-politico-economico-que-caracteriza-o-poder-punitivo-por",
    82: "conforme-o-texto-correspondencias-trocadas-entre-imigrantes-no-brasil-com-os-seus-paises-de-proc",
    83: "partir-da-ocupacao-desordenada-exporta-no-texto-o-que-impede-recuperacao-recurso-natural",
    84: "no-contexto-descrito-mudancas-mencionadas-proporcionavam-mulheres-oa",
    85: "no-contexto-acordo-citado-os-dois-grupos-economicos-europeus-defendem-respectivamente",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
for n in range(76, 86):
    novo(f"pol{n}", f"Questão {n}, caderno azul: gabarito e resolução (Poliedro)", POL.format(n=n), "comentario")
novo("fecundidade", "Taxa de fecundidade", "https://pt.wikipedia.org/wiki/Taxa_de_fecundidade", "wikipedia")
novo("demografia_br", "Demografia do Brasil", "https://pt.wikipedia.org/wiki/Demografia_do_Brasil", "wikipedia")
novo("iluminismo", "Iluminismo", "https://pt.wikipedia.org/wiki/Iluminismo", "wikipedia")
novo("agric_urbana", "Agricultura urbana", "https://pt.wikipedia.org/wiki/Horta_urbana", "wikipedia")
novo("cidades_sem_fome", "Organização Cidades sem Fome (hortas em terrenos ociosos)", "https://pt.wikipedia.org/wiki/Organiza%C3%A7%C3%A3o_Cidades_sem_Fome", "wikipedia")
novo("ser_nada", "O Ser e o Nada, de Sartre", "https://pt.wikipedia.org/wiki/O_Ser_e_o_Nada", "wikipedia")
novo("existencialismo", "Existencialismo", "https://pt.wikipedia.org/wiki/Existencial", "wikipedia")
novo("ligas", "Ligas camponesas", "https://pt.wikipedia.org/wiki/Ligas_camponesas", "wikipedia")
novo("ditadura2", "Ditadura militar brasileira", "https://pt.wikipedia.org/wiki/Ditadura_militar_do_Brasil", "wikipedia")
novo("vigiar_punir", "Vigiar e Punir, de Michel Foucault", "https://pt.wikipedia.org/wiki/Vigiar_e_Punir", "wikipedia")
novo("imig_port", "Imigração portuguesa no Brasil", "https://pt.wikipedia.org/wiki/Imigra%C3%A7%C3%A3o_portuguesa_no_Brasil", "wikipedia")
novo("torna_viagem", "Brasileiros de torna-viagem (emigrantes que voltaram a Portugal)", "https://pt.wikipedia.org/wiki/Brasileiros_de_torna-viagem", "wikipedia")
novo("erosao_solo", "Erosão do solo", "https://pt.wikipedia.org/wiki/Eros%C3%A3o_do_solo", "wikipedia")
novo("fert_solo", "Fertilidade do solo", "https://pt.wikipedia.org/wiki/Fertilidade_do_solo", "wikipedia")
novo("div_sexual", "Divisão sexual do trabalho", "https://pt.wikipedia.org/wiki/Divis%C3%A3o_sexual_do_trabalho", "wikipedia")
novo("dupla_jornada", "Dupla jornada", "https://pt.wikipedia.org/wiki/Dupla_jornada", "wikipedia")
novo("mercosul_ue", "Acordo de Associação Mercosul-União Europeia", "https://pt.wikipedia.org/wiki/Acordo_de_Associa%C3%A7%C3%A3o_Mercosul-Uni%C3%A3o_Europeia", "wikipedia")
novo("pac", "Política Agrícola Comum da União Europeia", "https://pt.wikipedia.org/wiki/Pol%C3%ADtica_Agr%C3%ADcola_Comum", "wikipedia")


def fontes(n):
    return (DESC.format(s=SLUG[n]), POL.format(n=n), OBJ)


F = {
    "76": mc(
        "O gráfico mostra a **taxa de fecundidade no Brasil** (filhos por mulher) com dados do IBGE: **6,3 em 1960**, 5,8 em 1970, 4,1 em 1980, 2,8 em 1990, 2,4 em 2000, 1,8 em 2010 e **1,5 em 2020**, com projeção estável em 1,5 até 2050. Destaque: \"De 1960 a 2020, número de filhos baixa de 6,3 para 1,5\".\n\nA pergunta: que fator foi determinante para essa mudança?",
        "Com a urbanização e a industrialização, as mulheres entraram em massa no **mercado de trabalho**. Trabalhar fora, estudar mais e ter acesso a métodos contraceptivos levaram as famílias a ter **menos filhos**. O fator determinante é a **participação feminina no mercado de trabalho**. Resposta **D**.",
        {"A": "O aborto continua restrito por lei no Brasil (permitido só em poucos casos). Não houve flexibilização que explique a queda.",
         "B": "O envelhecimento da população é **consequência** da queda da fecundidade, não sua causa.",
         "C": "Mais gravidez precoce aumentaria a fecundidade, não a reduziria.",
         "E": "A licença-maternidade foi **ampliada** com a Constituição de 1988 (120 dias). E menos benefício não explicaria a queda contínua desde 1960."},
        "Cuidado com **causa × consequência**: o envelhecimento resulta da queda de nascimentos. Pergunte sempre: isso vem antes ou depois do fenômeno do gráfico?",
        [rec("fecundidade", "correta"), rec("demografia_br", "B"), rec("desc76", "analise", "Descomplica")],
        [cl(GEO, GEOC, "População e demografia", "Queda da taxa de fecundidade no Brasil (1960-2020)"),
         cl(SOC, SOCC, "Gênero e sexualidade", "Trabalho feminino e decisões reprodutivas")],
        "**Objetivo:** identificar a causa de uma mudança demográfica representada em gráfico.\n\n**O que facilita:** a queda é visível e contínua.\n\n**O que dificulta:** B (envelhecimento) é um fenômeno real e relacionado, mas é efeito, não causa.\n\n**Dados do INEP:** habilidade H6 de Ciências Humanas; dificuldade fácil (nota equivalente 551).",
        "Peça que os alunos perguntem quantos irmãos tinham seus avós e seus pais e comparem com a própria família. Construa um gráfico da turma e relacione com o do IBGE.",
        "O Censo 2022 confirmou o envelhecimento acelerado da população brasileira, efeito direto da queda da fecundidade. A taxa está abaixo do nível de reposição (2,1 filhos por mulher), o que levanta debates sobre previdência e mercado de trabalho.",
        recp("fecundidade", "demografia_br"),
        fontes(76)),
    "77": mc(
        "O texto, escrito em **1828**, critica Portugal: a Europa já se beneficiava havia muito tempo da **vacina contra a varíola** (\"bexigas\"), mas o governo português **nunca se lembrou de trazê-la ao Brasil**, onde ela faria falta tanto pela população quanto pela \"mortandade contínua de escravos\". \"**Mais ocupado de seu ouro que de seus habitantes**\", Portugal esperou que o Brasil resolvesse o problema sozinho.\n\nA pergunta: que ideia de origem iluminista o texto expressa?",
        "O autor cobra do governo a obrigação de cuidar da **vida e da saúde** da população, usando o conhecimento disponível (a vacina). Para o pensamento iluminista, o governo existe para garantir o bem-estar e os direitos dos governados, entre eles a vida. É a ideia de que **a responsabilidade dos governantes assegura a saúde dos povos**. Resposta **E**.",
        {"A": "\"Leis observáveis regem o mundo material\" é uma ideia da Revolução Científica (como em Newton). O texto não trata de leis da natureza, e sim da omissão do governo.",
         "B": "O texto critica a monarquia portuguesa por omissão; não defende que o monarca racional promova a justiça.",
         "C": "O texto não discute liberdade nem direito natural à liberdade.",
         "D": "\"A produção da terra gera riqueza\" é a ideia dos fisiocratas. O texto menciona o ouro, mas para criticar Portugal por priorizar riqueza em vez de pessoas."},
        "Para cada alternativa \"iluminista\", pergunte: **o texto fala disso?** Aqui o texto fala de um governo que **deveria** cuidar da saúde e não cuidou.",
        [rec("iluminismo", "correta"), rec("vacina_variola", "analise"), rec("desc77", "B", "Descomplica")],
        [cl(HIS, HISC, "Brasil Império", "Crítica à omissão portuguesa na vacinação contra a varíola"),
         cl(FIL, FILC, "Filosofia moderna", "Iluminismo: dever do governo com o bem-estar dos governados")],
        "**Objetivo:** identificar uma ideia iluminista num documento do início do Império.\n\n**O que facilita:** a crítica ao governo que \"se ocupa mais do ouro que dos habitantes\".\n\n**O que dificulta:** todas as alternativas trazem ideias de fato ligadas ao Iluminismo ou à época; o aluno precisa escolher a que está **no texto**. D (fisiocracia) atrai pela menção ao ouro.\n\n**Dados do INEP:** habilidade H8 de Ciências Humanas; dificuldade difícil (nota equivalente 677).",
        "Monte com a turma um quadro com as ideias das alternativas e associe cada uma a um pensador ou corrente (Newton, déspotas esclarecidos, Locke, fisiocratas). Depois releia o texto e veja qual delas aparece. Relacione com a Revolta da Vacina (1904).",
        "A varíola foi a primeira doença erradicada do planeta, em 1980, graças à vacinação em massa. O debate sobre o dever do Estado de garantir vacinas reapareceu na pandemia de covid-19.",
        recp("iluminismo", "vacina_variola", "variola"),
        fontes(77)),
    "78": mc(
        "O texto trata da **agricultura urbana** no Rio de Janeiro, que cresce há vinte anos: às vezes resgata costumes antigos, mas cada vez mais envolve moradores urbanos **sem nenhuma ligação com o campo**. O plantio dá acesso à **alimentação**, cria uma nova relação com o que se come, **encurta a cadeia produtiva** e aproxima produtores e consumidores, que se confundem.\n\nA pergunta: que vantagem essa prática traz para o espaço urbano?",
        "Para plantar na cidade é preciso usar **espaços disponíveis**: terrenos baldios, lajes, quintais, áreas abandonadas. A agricultura urbana transforma esses lugares sem uso em hortas produtivas. A vantagem é a **ocupação de lugares ociosos**. Resposta **A**.",
        {"B": "Hortas não adensam (enchem de construções) o centro; ao contrário, criam áreas verdes.",
         "C": "O texto fala de aproximar produtor e consumidor locais, não de vender para o exterior.",
         "D": "Nada no texto fala de agrotóxicos; a agricultura urbana costuma usar menos insumos químicos.",
         "E": "Não há mecanização; são hortas pequenas, cultivadas pelos moradores."},
        "Quando a pergunta é sobre a vantagem **no espaço urbano**, pense em **onde** a prática acontece. Para plantar na cidade, é preciso aproveitar espaços que estavam sem uso.",
        [rec("agric_urbana", "correta"), rec("cidades_sem_fome", "analise"), rec("desc78", "B", "Descomplica")],
        [cl(GEO, ORG, "Vida urbana", "Agricultura urbana em favelas do Rio de Janeiro"),
         cl(GEO, NAT, "Origem e evolução do conceito de sustentabilidade", "Encurtamento da cadeia produtiva de alimentos")],
        "**Objetivo:** reconhecer funções da agricultura urbana no espaço da cidade.\n\n**O que facilita:** as erradas são incompatíveis com hortas urbanas.\n\n**O que dificulta:** o texto não diz \"ociosos\" com essa palavra; é preciso inferir que plantar na cidade exige aproveitar espaços vazios.\n\n**Dados do INEP:** habilidade H27 de Ciências Humanas; dificuldade mediana (nota equivalente 636).",
        "Faça um mapeamento com a turma de terrenos vazios perto da escola e discuta se poderiam virar hortas comunitárias. Se possível, comece uma horta na escola.",
        "Várias cidades brasileiras, como São Paulo e Curitiba, têm programas de hortas comunitárias em terrenos públicos ou abandonados, que também ajudam a combater a insegurança alimentar.",
        recp("agric_urbana", "cidades_sem_fome"),
        fontes(78)),
    "79": mc(
        "- **Texto I** (García Márquez): **Gerineldo** dorme tranquilo porque \"**já sabe tudo o que lhe pode acontecer**\": fez um \"inventário de possibilidades\" de todos os objetos, conhece o coeficiente de dilatação das janelas e marcou no termômetro o ponto em que os vidros vão quebrar. Sabe que tudo foi previsto, \"menos o que nunca já aconteceu\".\n- **Texto II** (Sartre): a situação é a facticidade, a contingência do mundo, do nascimento, do lugar; mas o sujeito pode **elucidar as coisas \"pela sua própria superação\"**, e é \"**a minha liberdade sem limites** que faz com que haja para mim uma facticidade\".\n\nA pergunta: por que a postura determinista de Gerineldo contrasta com o existencialismo de Sartre?",
        "Gerineldo acredita que tudo já está **determinado** e previsto; nada novo pode acontecer. Para Sartre, o ser humano é **livre** e pode **ultrapassar** sua situação (transcender o que está dado). A postura de Gerineldo **nega a possibilidade de transcendência**. Resposta **B**.",
        {"A": "O inconsciente é um conceito da psicanálise. Nem Gerineldo nem o trecho de Sartre tratam dele.",
         "C": "\"Conhecimento difuso\" não tem relação com os textos. Gerineldo, aliás, tem conhecimento minucioso.",
         "D": "A fugacidade (brevidade) da vida não é o tema. Gerineldo vive tranquilo, não pensa na morte iminente.",
         "E": "Evolução biológica não aparece em nenhum dos textos."},
        "**Determinismo** = tudo já está definido. **Existencialismo** (Sartre) = o ser humano é livre e se faz pelas escolhas, podendo superar a situação. Viu \"superação\" em Sartre, pense em **transcendência**.",
        [rec("ser_nada", "correta"), rec("existencialismo", "analise"), rec("desc79", "A", "Descomplica")],
        [cl(FIL, FILC, "Filosofia contemporânea", "Determinismo × liberdade e transcendência em Sartre"),
         cl(FIL, FILC, "Ética e moral", "Liberdade e responsabilidade no existencialismo")],
        "**Objetivo:** contrastar uma postura determinista com a noção sartriana de liberdade.\n\n**O que facilita:** o personagem é claramente determinista (\"já sabe tudo\").\n\n**O que dificulta:** o trecho de Sartre é difícil (\"facticidade\", \"contingência\") e a palavra \"transcendência\" não aparece nele; o aluno precisa ligar \"superação\" a transcendência. Isso explica a dificuldade alta.\n\n**Dados do INEP:** habilidade H11 de Ciências Humanas; dificuldade dificílima (nota equivalente 723).",
        "Proponha uma discussão: \"Meu futuro já está escrito?\" Divida a turma entre deterministas e existencialistas. Use exemplos de vida (escolha de profissão, condições sociais) e a frase de Sartre \"o homem está condenado a ser livre\".",
        "O debate entre determinismo e liberdade aparece hoje em discussões sobre algoritmos que \"preveem\" comportamentos e sobre o peso das condições sociais nas trajetórias de vida.",
        recp("ser_nada", "existencialismo"),
        fontes(79)),
    "80": mc(
        "O texto afirma que o **golpe de 1964** foi implacável contra o que restava das **Ligas Camponesas**. Com os **sindicatos rurais**, porém, a atitude foi **ambígua**: por meio de acordos com os **Estados Unidos**, criaram-se centros sindicais e **cursos de liderança com princípios conservadores**, dados por membros da Igreja Católica.\n\nA pergunta: por que o governo tratou os sindicatos rurais desse modo?",
        "As Ligas, que lutavam pela reforma agrária, foram destruídas. Os sindicatos foram mantidos, mas **sob controle**: formados com ideias conservadoras, alinhados aos EUA na Guerra Fria. O objetivo era usar os sindicatos para **controlar as tensões políticas** no campo, esvaziando a luta pela terra. Resposta **A**.",
        {"B": "O texto não fala de leis trabalhistas.",
         "C": "O \"programa populista\" era o do governo derrubado em 1964 (João Goulart). A ditadura não o divulgaria.",
         "D": "A regularização da terra não aparece no texto; o objetivo dos cursos conservadores era político.",
         "E": "Não há relação com oferta de mão de obra."},
        "Repare no contraste do texto: **destruir** os movimentos combativos (Ligas) e **domesticar** os sindicatos (cursos conservadores). Os dois caminhos servem ao mesmo fim: controle político.",
        [rec("ligas", "correta"), rec("ditadura2", "analise"), rec("desc80", "D", "Descomplica")],
        [cl(HIS, HISC, "Ditadura militar (1964-1985)", "Repressão às Ligas Camponesas e controle dos sindicatos rurais"),
         cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Movimentos rurais e luta pela terra")],
        "**Objetivo:** compreender a estratégia da ditadura em relação aos movimentos rurais.\n\n**O que facilita:** a palavra \"conservadores\" e o contraste com as Ligas.\n\n**O que dificulta:** é preciso conhecer as Ligas Camponesas e o contexto da Guerra Fria; D atrai quem pensa no Estatuto da Terra (1964).\n\n**Dados do INEP:** habilidade H22 de Ciências Humanas; dificuldade difícil (nota equivalente 659).",
        "Compare as Ligas Camponesas (anos 1950-60), os sindicatos rurais sob a ditadura e o MST (a partir de 1984). Discuta o que mudou e o que permaneceu na luta pela terra no Brasil.",
        "A concentração fundiária e os conflitos no campo continuam entre os grandes temas do Brasil. Relatórios anuais da Comissão Pastoral da Terra registram centenas de conflitos por terra.",
        recp("ligas", "ditadura2"),
        fontes(80)),
    "81": mc(
        "Foucault, em *Vigiar e punir*, afirma que na sociedade capitalista as ilegalidades foram **divididas por classe**: às **classes populares**, a **ilegalidade dos bens** (roubo), julgada nos **tribunais comuns, com castigos**; à **burguesia**, a **ilegalidade dos direitos** (fraudes, evasão fiscal), tratada em **jurisdições especiais, com acordos e multas atenuadas**.\n\nA pergunta: que cálculo político-econômico caracteriza o poder punitivo?",
        "Para Foucault, o sistema penal não serve para acabar com todos os crimes, e sim para **administrar** as ilegalidades de modo diferente: punir duramente umas e tolerar outras. O poder punitivo se caracteriza pela **gestão das ilicitudes pelo sistema judicial**. Resposta **A**.",
        {"B": "É o oposto: o texto mostra punições **diferentes** conforme a classe; nada de modelo equânime (igual para todos).",
         "C": "As ilegalidades da burguesia recebem multas atenuadas. Não há busca de suprimir todo crime com pena severa.",
         "D": "Os privilégios existem, mas não para promover justiça social; eles reforçam a desigualdade.",
         "E": "A divisão é por **classe econômica**, não por hierarquia cultural. E o texto fala de gerir ilegalidades, não de repartir vantagens."},
        "Foucault: o sistema penal **gere** (administra) as ilegalidades de forma diferenciada, em vez de eliminá-las. A palavra-chave é **gestão**.",
        [rec("vigiar_punir", "correta"), rec("desc81", "B", "Descomplica"), rec("obj", "analise", "Curso Objetivo")],
        [cl(FIL, FILC, "Filosofia contemporânea", "Foucault: gestão diferencial das ilegalidades"),
         cl(SOC, SOCC, "Poder, Estado e cidadania", "Sistema penal e desigualdade de classe")],
        "**Objetivo:** compreender a análise foucaultiana do poder punitivo.\n\n**O que facilita:** o texto descreve claramente os dois circuitos judiciais.\n\n**O que dificulta:** a alternativa correta usa uma palavra que não está no texto (\"gestão\"); as outras parecem críticas sociais plausíveis (D, E). Isso explica a dificuldade alta.\n\n**Dados do INEP:** habilidade H12 de Ciências Humanas; dificuldade dificílima (nota equivalente 769).",
        "Peça que a turma compare notícias sobre penas aplicadas a um furto e a uma grande fraude fiscal. Discuta se a análise de Foucault, de 1975, ainda se aplica ao Brasil de hoje.",
        "O perfil da população carcerária brasileira, com predomínio de jovens, negros e pobres presos por crimes contra o patrimônio e tráfico, é frequentemente analisado à luz das ideias de Foucault.",
        recp("vigiar_punir"),
        fontes(81)),
    "82": mc(
        "O texto trata das **cartas de imigrantes portugueses** (1890-1930). Os navios a vapor levavam a mala postal com notícias de filhos, pais, noivos; anunciavam nascimentos, casamentos e mortes; enviavam fotos, conselhos, pedidos de dinheiro e cartas de chamada. \"Essa literatura epistolar possibilitava a **transmissão e reconstrução das tradições**.\"\n\nA pergunta: as cartas eram um dispositivo que possibilitava o quê?",
        "As cartas iam e vinham: notícias, costumes, valores e afetos circulavam **nos dois sentidos**, entre a terra natal e o Brasil, e as tradições eram transmitidas e **reconstruídas** nesse vaivém. É a **circularidade cultural entre a sociedade de partida e a de acolhimento**. Resposta **B**.",
        {"A": "O texto não fala de disputa entre estrangeiros e brasileiros.",
         "C": "As cartas eram trocas pessoais e afetivas, não um controle doutrinário.",
         "D": "Não há fiscalização do Estado sobre os fluxos migratórios no texto.",
         "E": "Não se fala de monitorar trabalhadores; as cartas eram entre familiares."},
        "Cartas **pessoais** entre famílias = troca de afetos e culturas. Alternativas que falam em **controle, fiscalização, monitoramento** não combinam com esse tipo de texto.",
        [rec("imig_port", "correta"), rec("torna_viagem", "analise"), rec("desc82", "C", "Descomplica")],
        [cl(HIS, ORG, "Políticas de colonização, migração, imigração e emigração no Brasil nos séculos XIX e XX", "Cartas de imigrantes portugueses e circularidade cultural"),
         cl(HIS, HISC, "Brasil República (1889-1930)", "Imigração portuguesa na Primeira República")],
        "**Objetivo:** reconhecer as cartas de imigrantes como meio de troca cultural.\n\n**O que facilita:** a frase final sobre \"transmissão e reconstrução das tradições\".\n\n**O que dificulta:** o termo \"circularidade cultural\" pode ser desconhecido.\n\n**Dados do INEP:** habilidade H16 de Ciências Humanas; dificuldade fácil (nota equivalente 558).",
        "Peça que os alunos tragam mensagens, áudios ou fotos trocados com parentes distantes e comparem com as cartas de imigrantes. O que mudou com a tecnologia? O que continua (saudade, notícias, pedidos de ajuda)?",
        "Hoje o fluxo se inverteu: muitos brasileiros emigram para Portugal e mantêm contato com as famílias por aplicativos de mensagem, que cumprem o papel das antigas cartas.",
        recp("imig_port", "torna_viagem"),
        fontes(82)),
    "83": mc(
        "O texto explica que a **degradação do solo** quase sempre começa pelo **desmatamento**, seguido de ocupação desordenada: corte de encostas para casas e estradas, **queimadas**, mineração, **irrigação excessiva**, crescimento das cidades, **superpastoreio**, despejo de resíduos sem tratamento. Assim os solos ficam degradados, e a recuperação pode ser \"**difícil, ou quase impossível**\".\n\nA pergunta: o que impede a recuperação do recurso natural?",
        "Todas essas atividades retiram a cobertura vegetal, expõem o solo à erosão, queimam a matéria orgânica, compactam a terra e trazem contaminantes. O resultado é a perda dos nutrientes e da matéria orgânica: a **diminuição da fertilidade**. Sem fertilidade, a vegetação não volta e o solo não se recupera. Resposta **C**.",
        {"A": "Aumentar a biomassa (vegetação, matéria orgânica) **ajudaria** a recuperar o solo.",
         "B": "A irrigação excessiva **aumenta** a salinização. Reduzir a salinização seria bom para o solo.",
         "D": "Mais microfauna (minhocas, microrganismos) melhora o solo; o problema é a perda dela.",
         "E": "\"Decomposição do substrato\" não descreve o efeito da degradação e não aparece no texto."},
        "Quando a pergunta é sobre o que **impede** a recuperação, elimine as alternativas que descrevem processos **benéficos** (mais biomassa, mais microfauna, menos sal).",
        [rec("fert_solo", "correta"), rec("erosao_solo", "analise"), rec("desc83", "B", "Descomplica")],
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Degradação dos solos e perda de fertilidade"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Desmatamento, queimadas e superpastoreio")],
        "**Objetivo:** identificar a consequência da degradação que impede a recuperação do solo.\n\n**O que facilita:** três alternativas descrevem processos positivos.\n\n**O que dificulta:** B exige saber que irrigação excessiva **aumenta** a salinização.\n\n**Dados do INEP:** habilidade H28 de Ciências Humanas; dificuldade fácil (nota equivalente 529).",
        "Faça um experimento simples: dois vasos com terra, um coberto com folhas e outro descoberto, regados com o mesmo volume de água. Compare a água que escorre e a terra que se perde. Relacione com a erosão e a perda de fertilidade.",
        "A degradação de pastagens é um dos maiores problemas do campo brasileiro, e programas de recuperação de pastagens degradadas fazem parte das estratégias de redução de emissões do país.",
        recp("fert_solo", "erosao_solo"),
        fontes(83)),
    "84": mc(
        "O texto conta que, a partir dos anos 1930, discutiu-se no Brasil a **racionalização do trabalho doméstico**. Com a medicina sanitária e a chegada do **gás e da eletricidade**, a **cozinha** foi reorganizada para **simplificar as tarefas**, economizar movimentos e baratear equipamentos. A ideia era criar um novo tipo de habitação que **induzisse um novo comportamento social**.\n\nA pergunta: o que essas mudanças proporcionavam às mulheres?",
        "Se as tarefas da cozinha ficam mais simples e rápidas (fogão a gás em vez de lenha, cozinha organizada), sobra **tempo**. As mulheres, responsáveis pelo trabalho doméstico na época, ganhavam tempo para outras atividades, como o convívio social. Resposta **D**: **ampliação dos momentos de socialização**.",
        {"A": "O texto não fala de quem controla o dinheiro da família.",
         "B": "A religião não aparece no texto.",
         "C": "Representação política (voto, cargos) não é tratada no texto.",
         "E": "A racionalização tornava o trabalho doméstico mais eficiente; não afastava as mulheres de atividades especializadas."},
        "Simplificar tarefas = **ganhar tempo**. Quando a pergunta é sobre o que a mudança \"proporcionava\", pense no que sobra quando o trabalho diminui.",
        [rec("div_sexual", "correta"), rec("dupla_jornada", "analise"), rec("desc84", "A", "Descomplica"), rec("obj", "analise", "Curso Objetivo")],
        [cl(HIS, PROD, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Racionalização da cozinha e do trabalho doméstico"),
         cl(SOC, SOCC, "Gênero e sexualidade", "Trabalho doméstico feminino e novas tecnologias")],
        "**Objetivo:** relacionar mudanças tecnológicas no espaço doméstico à vida das mulheres.\n\n**O que facilita:** a ideia de \"simplificação das tarefas\".\n\n**O que dificulta:** o texto não fala diretamente de socialização; é preciso inferir que tarefas mais rápidas liberam tempo. As outras alternativas também não têm apoio direto, o que deixa o aluno inseguro.\n\n**Observação:** o Curso Objetivo, em sua resolução, faz uma ressalva crítica: essa condição mantinha a sobrecarga do trabalho feminino. Vale discutir isso em sala.\n\n**Dados do INEP:** habilidade H3 de Ciências Humanas; dificuldade difícil (nota equivalente 692).",
        "Peça que os alunos entrevistem avós sobre como era cozinhar antes do fogão a gás e da geladeira. Discuta: as tecnologias domésticas libertaram as mulheres ou mantiveram o trabalho doméstico como tarefa feminina?",
        "Pesquisas do IBGE mostram que as mulheres ainda dedicam quase o dobro de horas semanais aos afazeres domésticos e ao cuidado de pessoas em comparação com os homens, mesmo com todos os eletrodomésticos disponíveis.",
        recp("div_sexual", "dupla_jornada"),
        fontes(84)),
    "85": mc(
        "O texto trata do acordo comercial entre **Mercosul e União Europeia**. Os **produtores rurais europeus** se opõem: na Europa as **regras de produção são mais rígidas** e encarecem o processo, e eles não conseguiriam competir com o preço da carne brasileira. Já o **setor industrial europeu** apoia o acordo, porque a **redução de tarifas** daria maior acesso ao mercado sul-americano (por exemplo, para os carros).\n\nA pergunta: o que os dois grupos defendem, respectivamente?",
        "Os agricultores querem **manter as proteções**: barreiras sanitárias e fitossanitárias (regras sobre como os alimentos são produzidos) que dificultam a entrada de produtos do Mercosul. Os industriais querem **comércio livre**, sem tarifas. Resposta **D**: **manutenção das barreiras fitossanitárias e livre circulação de mercadorias**.",
        {"A": "Migração e sindicatos não aparecem no texto.",
         "B": "Leis trabalhistas não são citadas; e os industriais querem **exportar** manufaturados, não importá-los.",
         "C": "O texto não fala de proteger florestas europeias nem de transferência de tecnologia.",
         "E": "A remoção de barreiras é o que querem os **industriais**, não os agricultores. A ordem está trocada, e não há nada sobre salários."},
        "Em \"respectivamente\", confira a ordem: 1º grupo citado (agricultores) e 2º grupo (indústria). Agricultores europeus = **proteção**; indústria = **abertura**.",
        [rec("mercosul_ue", "correta"), rec("pac", "analise"), rec("desc85", "E", "Descomplica")],
        [cl(GEO, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Acordo Mercosul-União Europeia: protecionismo agrícola × livre comércio industrial"),
         cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Blocos econômicos e interesses setoriais")],
        "**Objetivo:** identificar os interesses de diferentes setores num acordo comercial.\n\n**O que facilita:** o texto apresenta claramente as posições dos dois grupos.\n\n**O que dificulta:** o termo \"barreiras fitossanitárias\" pode ser desconhecido; E inverte a ordem.\n\n**Dados do INEP:** habilidade H14 de Ciências Humanas; dificuldade mediana (nota equivalente 619).",
        "Simule uma negociação: grupos representando agricultores europeus, indústria europeia, agronegócio brasileiro e indústria brasileira. Cada grupo defende seus interesses e a turma vê como se chega (ou não) a um acordo.",
        "Negociado por mais de duas décadas, o acordo Mercosul-UE enfrentou forte resistência de agricultores europeus, sobretudo na França. Segundo a Wikipédia, ele foi assinado em janeiro de 2026, mas sua ratificação ainda enfrenta etapas no Parlamento e na Justiça europeus.",
        recp("mercosul_ue", "pac"),
        fontes(85)),
}

salvar(PROVA, F)
