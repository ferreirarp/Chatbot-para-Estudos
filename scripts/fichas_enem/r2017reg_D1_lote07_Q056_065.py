#!/usr/bin/env python3
"""ENEM 2017, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 56 a 65."""
from base import cl, mc, salvar
from r2017reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar

registrar()
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
FOR = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
EST = "Características e transformações das estruturas produtivas"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
FC = "Filosofia: períodos e temas (complemento)"
SC = "Sociologia: conceitos e temas (complemento)"
LIB = "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX e XX"

F = {
    "56": mc(
        "Texto de Paulo Fleury sobre logística de exportação: minério de ferro, petróleo e soja são produtos a granel, de baixo valor agregado e grandes volumes, e precisam de infraestrutura de grande porte e custo baixo. No caso da soja, a infraestrutura \"deixa muito a desejar\", com **enormes filas de navios, caminhões e trens**, que ficam ociosos, encarecem o frete, reduzem o lucro do exportador e ameaçam a competitividade.\n\nA pergunta: no início do século XXI, que ação resolveria os problemas logísticos da soja apontados no texto?",
        "As filas de navios, caminhões e trens mostram que os portos não dão conta do volume. Mais lugares para os navios atracarem e carregarem reduziriam a espera: a **construção de terminais atracadouros**. Resposta **B**.",
        {"A": "Isentar impostos baratearia o transporte, mas não acabaria com as filas, que são causadas pela falta de estrutura.",
         "C": "Ter mais compradores não resolve o gargalo físico de escoamento.",
         "D": "O texto não aponta falta de trabalhadores; aponta falta de infraestrutura.",
         "E": "Policiamento de rodovias não reduz filas nos portos."},
        "Onde estão as filas descritas no texto? O que falta nesse lugar?",
        recs(56),
        [cl(GEO, EST, "Economia agro-exportadora brasileira", "Logística de exportação da soja: gargalos portuários"),
         cl(GEO, EST, "Diferentes formas de organização da produção", "Infraestrutura de transporte e competitividade")],
        "**Objetivo:** propor solução para um problema de infraestrutura descrito num texto.\n\n**O que facilita:** a imagem das filas de navios.\n\n**O que dificulta:** A também reduz custos, mas não ataca a causa apontada."
        + inep(56),
        "Peça que a turma localize num mapa os principais portos por onde sai a soja brasileira e trace as rotas desde as áreas produtoras do Centro-Oeste.",
        "Nos últimos anos, portos do chamado Arco Norte (como os do Pará e do Amazonas) ganharam importância no escoamento de grãos do Centro-Oeste.",
        recsp(56),
        fontes(56)),
    "57": mc(
        "Texto de Gustavo Rio: a diversidade de atividades do setor terciário reforça a tendência de **desindustrialização** de muitos países desenvolvidos, **sem que estes percam o comando da economia**. Isso implica uma nova divisão internacional do trabalho, não mais apoiada na separação clara entre setores econômicos.\n\nA pergunta: que resultado tem esse fenômeno?",
        "Os países ricos tiram as fábricas de seu território (levando-as para lugares de mão de obra mais barata), mas mantêm a pesquisa, o projeto, as marcas, as patentes e as finanças, que são serviços. É assim que conservam o comando: pela **consolidação do domínio tecnológico**. Resposta **D**.",
        {"A": "O setor secundário não está saturado; ele foi transferido para outros países.",
         "B": "A transferência de fábricas para onde a mão de obra é mais barata costuma pressionar os direitos trabalhistas para baixo, não ampliá-los.",
         "C": "Bipolarização foi a marca da Guerra Fria (EUA x URSS); o texto fala de economia global atual.",
         "E": "Os países desenvolvidos não passam a exportar produtos primários; exportam serviços e tecnologia."},
        "Se os países ricos não fabricam tanto quanto antes, como continuam mandando na economia? O que eles mantêm em casa?",
        recs(57),
        [cl(GEO, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Desindustrialização e nova divisão internacional do trabalho"),
         cl(GEO, EST, "Diferentes formas de organização da produção", "Terciarização e controle tecnológico dos países centrais")],
        "**Objetivo:** compreender como os países centrais mantêm o comando da economia com a desindustrialização.\n\n**O que facilita:** o texto diz que eles não perdem o comando.\n\n**O que dificulta:** A parece lógica (\"desindustrializar porque o setor saturou\"), mas o texto não diz isso."
        + inep(57),
        "Peça que a turma examine a etiqueta de um celular ou tênis: onde foi projetado e onde foi fabricado? Quem fica com a maior parte do lucro?",
        "Disputas entre EUA e China por semicondutores e inteligência artificial mostram como o domínio tecnológico virou centro da competição entre potências.",
        recsp(57),
        fontes(57)),
    "58": mc(
        "Texto de Anthony Giddens: muitos países têm populações **multiétnicas**; alguns ficaram assim ao longo de séculos, outros mais rápido, por políticas de incentivo à migração ou por legados coloniais e imperiais.\n\nA pergunta: do ponto de vista das democracias contemporâneas, o que esse modelo de sociedade exige, ao mesmo tempo?",
        "Numa democracia com vários grupos étnicos, todos precisam ter os mesmos direitos (igualdade) e, ao mesmo tempo, poder manter suas culturas (diferença). A exigência é **universalização de direitos e respeito à diversidade**. Resposta **B**.",
        {"A": "Rejeitar o hibridismo (a mistura) contraria a realidade multiétnica e os princípios democráticos.",
         "C": "Segregar territórios fere a igualdade de direitos e a convivência.",
         "D": "Impor um único idioma desrespeita a diversidade.",
         "E": "Reprimir particularismos é próprio de regimes autoritários, não de democracias."},
        "Das cinco alternativas, só uma não propõe excluir, padronizar ou reprimir. Qual?",
        recs(58),
        [cl(SOC, SC, "Cultura, identidade e alteridade", "Sociedades multiétnicas e democracia"),
         cl(SOC, FOR, "A luta pela conquista de direitos pelos cidadãos", "Igualdade de direitos e respeito à diversidade")],
        "**Objetivo:** reconhecer as exigências democráticas numa sociedade multiétnica.\n\n**O que facilita:** as outras alternativas têm palavras claramente autoritárias (rejeição, segregação, repressão).\n\n**O que dificulta:** D mistura algo aceitável (políticas de compensação) com algo autoritário (homogeneizar o idioma)."
        + inep(58),
        "Peça que a turma pesquise como diferentes países lidam com várias línguas oficiais (Suíça, Canadá, Bolívia) e compare com o Brasil.",
        "O aumento da migração internacional mantém o debate sobre integração de imigrantes e respeito às suas culturas em muitos países, inclusive no Brasil.",
        recsp(58),
        fontes(58)),
    "59": mc(
        "Figura 1: climograma com temperaturas médias abaixo de 0 °C de novembro a março (perto de -10 °C em janeiro e fevereiro) e cerca de 18 °C em julho; chuvas o ano todo, com máximo no verão (cerca de 90 mm em julho) e mínimo no fim do inverno (cerca de 30 mm em março). Figura 2: mapa-múndi com Moscou, Barcelona, Mumbai, Cidade do Cabo e Sydney.\n\nA pergunta: o climograma representa o clima típico de qual cidade?",
        "Inverno muito frio, com médias abaixo de zero, verão ameno no meio do ano (junho a agosto) e grande amplitude térmica: é um clima de alta latitude do Hemisfério Norte. Entre as opções, só **Moscou (Rússia), influenciada pela localização em alta latitude**. Resposta **E**.",
        {"A": "Cidade do Cabo fica no Hemisfério Sul (o mês mais quente seria por volta de janeiro) e não tem médias negativas.",
         "B": "Sydney também é do Hemisfério Sul e tem clima ameno, sem temperaturas médias abaixo de zero.",
         "C": "Mumbai é quente o ano todo e tem chuvas de monção de centenas de milímetros por mês; o gráfico não passa de cerca de 90 mm.",
         "D": "Barcelona tem inverno ameno (médias bem acima de 0 °C) e verão seco; o gráfico mostra o oposto."},
        "Olhe primeiro a linha da temperatura: em que meses ela fica abaixo de zero? Isso é inverno em qual hemisfério?",
        recs(59),
        [cl(GEO, DOM, "Situação geral da atmosfera e classificação climática", "Leitura de climograma: clima continental de alta latitude"),
         cl(GEO, DOM, "Situação geral da atmosfera e classificação climática", "Fatores do clima: latitude e hemisférios")],
        "**Objetivo:** ler um climograma e relacioná-lo à localização da cidade.\n\n**O que facilita:** temperaturas negativas eliminam quase todas as opções.\n\n**O que dificulta:** é preciso lembrar que as estações se invertem entre os hemisférios."
        + inep(59),
        "Peça que a turma monte o climograma da própria cidade com dados do Inmet e compare com o de Moscou.",
        "Ondas de calor no verão europeu e russo, cada vez mais frequentes, são associadas às mudanças climáticas.",
        recsp(59),
        fontes(59)),
    "60": mc(
        "Texto de Amartya Sen (*Desenvolvimento como liberdade*): o desenvolvimento pode ser visto como **expansão das liberdades reais** das pessoas. Isso contrasta com visões restritas, que o identificam com crescimento do PNB ou com industrialização. O crescimento do PNB pode ser importante como **meio**, mas as liberdades dependem também de serviços de educação e saúde e dos **direitos civis**.\n\nA pergunta: a concepção de desenvolvimento do texto se fundamenta no vínculo entre o quê?",
        "Sen junta duas coisas: o crescimento econômico (meio) e os direitos e serviços que garantem liberdade às pessoas (educação, saúde, direitos civis). O vínculo é entre **garantia da cidadania e ascensão econômica**. Resposta **D**.",
        {"A": "Indústria e mercado financeiro são justamente as visões restritas que Sen critica.",
         "B": "O texto não fala de assistencialismo nem de controle de preços.",
         "C": "Renda média e impostos são indicadores econômicos; Sen diz que isso não basta.",
         "E": "Ajustes econômicos e incentivos fiscais ficam no campo econômico, sem a dimensão dos direitos."},
        "O texto cita o PNB (economia) e, depois, educação, saúde e direitos civis. Qual alternativa junta esses dois lados?",
        recs(60),
        [cl(SOC, SC, "Poder, Estado e cidadania", "Amartya Sen: desenvolvimento como liberdade"),
         cl(SOC, FOR, "A luta pela conquista de direitos pelos cidadãos", "Desenvolvimento além do PIB")],
        "**Objetivo:** reconhecer uma concepção ampla de desenvolvimento.\n\n**O que facilita:** o texto contrapõe com clareza as duas visões.\n\n**O que dificulta:** \"ascensão econômica\" pode fazer o aluno achar que D é visão restrita; mas ela vem junto com cidadania."
        + inep(60),
        "Compare com a turma o ranking de países pelo PIB e pelo IDH (que foi criado com a participação de Amartya Sen) e discuta as diferenças.",
        "O Índice de Desenvolvimento Humano (IDH), publicado pelo Pnud, usa renda, educação e saúde, seguindo a ideia de Sen de que desenvolvimento não é só PIB.",
        recsp(60),
        fontes(60)),
    "61": mc(
        "Texto de Eric Hobsbawm: \"A primeira Guerra do Golfo, genuinamente apoiada pelas Nações Unidas e pela comunidade internacional, assim como a reação imediata ao Onze de Setembro, demonstravam a **força da posição dos Estados Unidos na era pós-soviética**.\"\n\nA pergunta: que aspecto explica essa força?",
        "Na Guerra do Golfo (1991) e na invasão do Afeganistão (2001), os EUA mobilizaram rapidamente tropas e armas em lugares distantes, graças à rede de bases militares que mantêm no mundo inteiro. A força se explica pelo **poder de suas bases militares espalhadas ao redor do mundo**. Resposta **A**.",
        {"B": "A Rússia não se alinhou aos EUA; manteve-se como rival, ainda que enfraquecida.",
         "C": "Os EUA não exerceram expansão territorial sobre Cuba nesse período.",
         "D": "O Kuwait foi aliado na Guerra do Golfo, mas o Irã é adversário dos EUA desde 1979.",
         "E": "A China nunca fez parte da Otan."},
        "O que os EUA precisaram ter para responder tão rápido a crises no Oriente Médio e na Ásia Central?",
        recs(61),
        [cl(HIS, FOR, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Hegemonia militar dos EUA após a Guerra Fria"),
         cl(GEO, FOR, "Geopolítica e conflitos entre os séculos XIX e XX", "Guerra do Golfo e reação ao 11 de Setembro")],
        "**Objetivo:** explicar a hegemonia norte-americana no mundo pós-Guerra Fria.\n\n**O que facilita:** as alternativas B, C, D e E têm erros factuais claros.\n\n**O que dificulta:** D mistura um aliado real (Kuwait) com um adversário (Irã)."
        + inep(61),
        "Mostre um mapa das bases militares dos EUA no mundo e peça que a turma relacione sua localização com conflitos recentes.",
        "A presença militar norte-americana em várias regiões segue no centro de debates sobre conflitos no Oriente Médio e na Ásia.",
        recsp(61),
        fontes(61)),
    "62": mc(
        "Texto de Maurice Crouzet: o **New Deal** visava restabelecer o equilíbrio entre custo de produção e preço, entre cidade e campo, entre preços agrícolas e industriais; reativar o mercado interno \"pelo **controle de preços e da produção**, pela revalorização dos salários e do poder aquisitivo das massas [...] e pela **regulamentação** das condições de emprego\".\n\nA pergunta: tendo em vista o entreguerras, o que essas medidas objetivavam?",
        "Depois da crise de 1929, o governo de Roosevelt passou a controlar preços e produção, valorizar salários e regular o trabalho, para fazer a economia voltar a girar. Era o Estado agindo diretamente para **recompor os mecanismos de acumulação econômica por meio da intervenção estatal**. Resposta **E**.",
        {"A": "O New Deal fez o contrário: aumentou a regulação dos bancos e da bolsa depois do crash de 1929.",
         "B": "A tributação regressiva pesa mais sobre os pobres; o New Deal queria aumentar o poder de compra das massas.",
         "C": "A ideia era reativar o consumo e o investimento, não conter o crédito.",
         "D": "O texto não trata de automação; a negociação com sindicatos aparece como direito dos trabalhadores, não para cortar custos."},
        "Quem faz as ações descritas (controlar preços, regular empregos)? O mercado sozinho ou o governo?",
        recs(62),
        [cl(HIS, FOR, LIB, "New Deal: intervenção estatal após a crise de 1929"),
         cl(HIS, EST, "Diferentes formas de organização da produção", "Keynesianismo e recuperação do mercado interno")],
        "**Objetivo:** reconhecer o caráter intervencionista do New Deal.\n\n**O que facilita:** o texto lista ações típicas do Estado.\n\n**O que dificulta:** as alternativas usam termos técnicos de economia (tributação regressiva, contenção creditícia)."
        + inep(62),
        "Peça que a turma compare as medidas do New Deal com as tomadas por governos durante a pandemia de covid-19 (auxílios, crédito, gastos públicos).",
        "Em crises recentes, como a de 2008 e a da pandemia, vários governos voltaram a usar a intervenção estatal para sustentar a economia.",
        recsp(62),
        fontes(62)),
    "63": mc(
        "Trecho do *Manifesto futurista*, de Marinetti: \"E venham, então, os alegres incendiários de dedos carbonizados! Vamos! **Ateiem fogo às estantes das bibliotecas!** Desviem o curso dos canais, para **inundar os museus!** Empunhem as picaretas, os machados, os martelos e **deitem abaixo sem piedade as cidades veneradas!**\"\n\nA pergunta: que princípio do Futurismo, comum a várias correntes das três primeiras décadas do século XX, aparece no texto?",
        "Queimar bibliotecas, inundar museus, derrubar cidades antigas: o manifesto quer destruir o passado para abrir espaço ao novo (velocidade, máquinas, cidade moderna). O princípio é: **a modernidade é a superação decisiva da história**. Resposta **C**.",
        {"A": "O texto diz o contrário: a tradição deve ser destruída.",
         "B": "Bibliotecas e museus guardam a memória coletiva, e o manifesto manda destruí-los.",
         "D": "O texto não fala de economia; essa ideia é do marxismo.",
         "E": "A memória é vista como peso a ser eliminado, não como elemento de identidade."},
        "O que guardam bibliotecas, museus e cidades antigas? Por que alguém quereria destruí-los?",
        recs(63),
        [cl(HIS, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Futurismo: ruptura com o passado"),
         cl(HIS, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Vanguardas europeias do início do século XX")],
        "**Objetivo:** identificar o princípio de ruptura com o passado nas vanguardas.\n\n**O que facilita:** o tom agressivo contra bibliotecas e museus.\n\n**O que dificulta:** quase nada; as alternativas A, B e E dizem o contrário do texto."
        + inep(63),
        "Leia outros trechos do *Manifesto futurista* (exaltação da velocidade, do automóvel e da guerra) e discuta a ligação posterior de Marinetti com o fascismo italiano.",
        "Debates sobre derrubar ou manter monumentos e estátuas do passado mostram que a relação com a memória continua gerando conflito.",
        recsp(63),
        fontes(63)),
    "64": mc(
        "Texto de John Rawls (*Uma teoria da justiça*): uma sociedade é uma associação de pessoas que reconhecem certas regras de conduta como obrigatórias. Ela é **bem ordenada** quando, além de promover o bem de seus membros, é regulada por uma **concepção pública de justiça**: \"todos aceitam, e sabem que os outros aceitam, o mesmo princípio de justiça\".\n\nA pergunta: essa visão do século XX remete a qual aspecto do pensamento moderno?",
        "Para Rawls, as regras da sociedade valem porque pessoas livres as aceitam de comum acordo; ninguém as impõe de cima. Essa ideia de indivíduos livres e autônomos que pactuam princípios comuns vem do pensamento liberal moderno (Locke, Kant): **a relação entre liberdade e autonomia do Liberalismo**. Resposta **A**.",
        {"B": "A separação entre poder e moral é associada a Maquiavel; Rawls faz o oposto, pondo a justiça no centro da ordem social.",
         "C": "No Absolutismo (Hobbes), os cidadãos entregam o poder a um soberano; em Rawls, os princípios são aceitos por todos e valem para todos, sem soberano absoluto.",
         "D": "Rawls não fala de governo autocrata (que governa sozinho); fala de regras aceitas publicamente.",
         "E": "A contraposição entre bondade natural e vida selvagem lembra Rousseau e não aparece no texto."},
        "Em Rawls, quem decide as regras de justiça? Elas são impostas por alguém ou aceitas livremente por todos?",
        recs(64),
        [cl(FIL, FC, "Filosofia política", "Rawls e a concepção pública de justiça"),
         cl(FIL, FOR, LIB, "Herança liberal: liberdade, autonomia e contrato")],
        "**Objetivo:** relacionar um filósofo contemporâneo à tradição liberal moderna.\n\n**O que facilita:** a ideia de regras aceitas por todos.\n\n**O que dificulta:** C também fala em \"convenção\" e atrai quem lembra que Rawls é contratualista; a diferença é que não há soberano absoluto."
        + inep(64),
        "Proponha o exercício do \"véu da ignorância\" de Rawls: a turma cria regras para a escola sem saber que papel cada um terá nela.",
        "O conceito de justiça como equidade de Rawls aparece em debates sobre cotas, impostos progressivos e políticas sociais.",
        recsp(64),
        fontes(64)),
    "65": mc(
        "Texto de Hegel sobre Demócrito: a representação de Demócrito se parece com a de Anaxágoras, porque \"um infinitamente múltiplo é a origem\"; mas nele os princípios fundamentais são tais que, por concentração, formam aquilo que aparece como figura (por exemplo, \"partículas de carne e de ouro\").\n\nA pergunta: para Demócrito, o \"princípio constitutivo das coisas\" estava representado pelo quê?",
        "Demócrito (com Leucipo) criou o atomismo: tudo é formado por partículas indivisíveis e infinitas em número, os átomos, que se juntam no vazio e formam os corpos. O princípio é o **átomo, que explica o surgimento dos entes**. Resposta **E**.",
        {"A": "O número como princípio é ideia de Pitágoras, e não fundamenta a criação de deuses.",
         "B": "O devir (tudo flui, tudo muda) é a tese de Heráclito.",
         "C": "A água como origem de tudo é a tese de Tales de Mileto.",
         "D": "A imobilidade do ser é a tese de Parmênides."},
        "\"Infinitamente múltiplo\", \"partículas\", \"concentração\". Que pré-socrático explicou tudo por partículas minúsculas?",
        recs(65),
        [cl(FIL, FC, "Filosofia antiga", "Demócrito e o atomismo"),
         cl(FIL, FC, "Filosofia antiga", "Pré-socráticos e a busca da arché")],
        "**Objetivo:** associar cada pré-socrático ao seu princípio (arché).\n\n**O que facilita:** a palavra \"partículas\" no texto.\n\n**O que dificulta:** o texto de Hegel é difícil; o aluno precisa saber de antemão a tese de Demócrito."
        + inep(65),
        "Monte com a turma uma tabela dos pré-socráticos e suas respostas para \"do que tudo é feito?\" (Tales, Anaxímenes, Heráclito, Parmênides, Pitágoras, Demócrito).",
        "O nome \"átomo\" (do grego, \"indivisível\") vem de Demócrito; a química moderna mostrou que o átomo é divisível, mas manteve a palavra.",
        recsp(65),
        fontes(65)),
}

salvar(PROVA, F)
