#!/usr/bin/env python3
"""ENEM 2013, 2ª aplicação, 1º dia (caderno 3 branco): fichas das questões 21 a 30 (Ciências Humanas).

Texto e figuras conferidos nas páginas 9-12 do PDF do INEP (Q22: dois mapas dos Bálcãs, um com a Iugoslávia
unificada e outro com Eslovênia, Croácia, Bósnia, Sérvia, Montenegro, Kosovo e Macedônia).
"""
from base import cl, mc, salvar
from r2013rea_D1_comum import FIL, GEO, HIS, PROVA, SOC, fontes, prof, recs, recsp, registrar

# Links vistos nos resultados do WebSearch (21/12/2026; Firecrawl sem créditos). Descomplica: "caderno cinza", com
# texto e numeração iguais aos do caderno 3 branco.
# Letra vista no resultado: Q22 D, Q23 D, Q26 A, Q27 C, Q28 B (todas iguais ao gabarito). Q21, Q24, Q29, Q30: só o
# comentário; Q25: campo de gabarito vazio no trecho. Esses cinco: sem_letra (resposta refeita aqui).
registrar("21", "os-textos-expressam-duas-visoes-sobre-forma-como-os-individuos-se-organizam-socialmente/",
          sem_letra=True)
registrar("22", "nos-mapas-esta-representada-regiao-dos-balcas-em-dois-momentos-seculo-xx-uma-causa-para-mu/")
registrar("23", "foi-lento-o-processo-de-transferencia-da-populacao-para-cidades-pois-durante-seculos-o-brasil-fo/")
registrar("24", "o-antropologo-americano-marius-barbeau-escreveu-o-seguinte-sempre-que-se-cante-uma-crianca-uma-ca/",
          sem_letra=True)
registrar("25", "o-poema-escrito-em-2001-contribui-para-construcao-de-uma-determinada-memoria-sobre-o-movimento-d/",
          sem_letra=True)
registrar("26", "sou-um-partidario-da-comuna-de-paris-que-por-ter-sido-massacrada/")
registrar("27", "com-um-longo-historico-de-desencontros-o-desenvolvimento-economico-e-o-meio-ambiente-andam-turra/")
registrar("28", "o-geoturismo-e-um-segmento-turistico-recente-que-busca-priorizar-os-aspectos-naturais-negligenciados/")
registrar("29", "ha-cinco-anos-plantacoes-de-algodao-de-burkina-faso-maiores-da-africa-ocidental-vem-sendo/",
          sem_letra=True)
registrar("30", "tendo-em-vista-transformacoes-socioeconomicas-da-europa-ocidental-durante-baixa-idade-media-o/",
          sem_letra=True)

ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
AMB = "Os domínios naturais e a relação do ser humano com o ambiente"
CSOC = "Sociologia: conceitos e temas (complemento)"
CHIS = "História: períodos e historiografia (complemento)"
CFIL = "Filosofia: períodos e temas (complemento)"
CGEO = "Geografia: conceitos e população (complemento)"
LIB = "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX e XX"
POSGF = ("Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos "
         "multilaterais nos séculos XX e XXI")
GLOB = ("A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e "
        "sociais")

F = {
    "21": mc(
        "**Texto I** (John Locke, *Segundo tratado sobre o governo*): não é sem razão que o ser humano procura se juntar em sociedade com outros, para a conservação mútua da vida, da liberdade e dos bens, aquilo que Locke chama de **propriedade**.\n\n**Texto II** (Friedrich Engels): para que as **classes** com interesses econômicos em conflito não destruam a si mesmas e a sociedade numa luta estéril, surge a necessidade de um poder que, na aparência, esteja acima da sociedade, que atenue o conflito e o mantenha dentro da ordem.\n\nOs textos expressam duas visões sobre a forma como os indivíduos se organizam socialmente. Elas apontam, respectivamente, para quais concepções?",
        "**Locke:** as pessoas se unem para proteger **vida, liberdade e propriedade**. É a base do pensamento **liberal**.\n\n**Engels:** a sociedade é marcada por **classes em conflito**, e o Estado surge para conter essa luta. É uma visão **conflituosa**, ligada à ideia de **luta de classes**.\n\nResposta **A**.",
        {"B": "Engels não descreve uma sociedade consensual; ele fala de classes com interesses em conflito.",
         "C": "Locke não fala de filantropia, e Engels não vê objetivos comuns unindo as classes.",
         "D": "Locke fala de uma união voluntária (\"de boa vontade\"), não compulsória; e Engels fala de classes, não de indivíduos lutando cada um por si.",
         "E": "Engels não fala de estado de natureza; esse conceito é usado pelos contratualistas, como o próprio Locke."},
        "Que palavras de Locke mostram o que as pessoas querem proteger ao viver em sociedade? E que palavra de Engels mostra como ele vê a relação entre as classes?",
        recs("21"),
        [cl(FIL, ORG, LIB, "Liberalismo de Locke e crítica marxista"),
         cl(SOC, CSOC, "Teoria sociológica clássica", "Luta de classes e Estado em Engels")],
        prof("21",
             "identificar a concepção liberal em Locke e a concepção conflituosa, de luta de classes, em Engels.",
             "Locke cita liberdade e propriedade; Engels cita classes em conflito.",
             "as alternativas usam rótulos parecidos; o aluno precisa conferir as duas metades de cada uma."),
        "Monte com a turma um quadro comparando Locke e Marx/Engels: origem da sociedade, papel do Estado e visão sobre a propriedade.",
        "O papel do Estado na economia e na redução das desigualdades segue dividindo correntes liberais e críticas.",
        recsp("21"),
        fontes("21")),
    "22": mc(
        "Dois mapas da região dos Bálcãs no século XX (Estadão). No primeiro, a **Iugoslávia** aparece como um só país, junto ao Mar Adriático e à Albânia. No segundo, o mesmo território está dividido em **Eslovênia, Croácia, Bósnia (com a Federação Croata e a República Sérvia), Sérvia, Montenegro, Kosovo e Macedônia**.\n\nQual foi uma causa para a mudança geopolítica representada?",
        "A Iugoslávia reunia povos de **etnias e religiões diferentes** (sérvios ortodoxos, croatas católicos, bósnios muçulmanos, albaneses do Kosovo e outros). Com o fim do socialismo e a morte do líder Tito, essas **tensões étnicas** cresceram e levaram a guerras e à separação do país, nos anos 1990, em vários Estados. Resposta **D**.",
        {"A": "O euro não tem relação com a fragmentação da Iugoslávia; a maioria desses países nem usava a moeda.",
         "B": "A Iugoslávia de Tito não fazia parte do bloco soviético e não dependia do apoio econômico da União Soviética.",
         "C": "A Otan interveio nos conflitos já em andamento (Bósnia, Kosovo); a intervenção não foi a causa da fragmentação.",
         "E": "Não se formou um Estado islâmico unificado; o mapa mostra vários Estados novos."},
        "Compare os dois mapas: quantos países havia antes e quantos depois? Que diferenças entre os povos da região podem explicar a separação?",
        recs("22"),
        [cl(GEO, ORG, POSGF, "Fragmentação da Iugoslávia"),
         cl(HIS, ORG, POSGF, "Conflitos étnicos nos Bálcãs")],
        prof("22",
             "relacionar a fragmentação da Iugoslávia às tensões étnicas e religiosas da região.",
             "os mapas mostram com clareza um país que vira vários.",
             "as alternativas B e C trazem fatos do contexto (fim da União Soviética, Otan) que podem confundir quem não conhece a história da Iugoslávia."),
        "Peça que os alunos pesquisem a religião e a língua predominantes em cada país do segundo mapa e as relacionem às fronteiras.",
        "Na região dos Bálcãs, fronteiras e reconhecimentos de independência ainda geram discussões entre os países.",
        recsp("22"),
        fontes("22")),
    "23": mc(
        "Texto de Ângela Maria Endlich (2006): foi lento o processo de transferência da população para as cidades, pois durante séculos o Brasil foi um país agrário. Foi necessário mais de um século (do XVIII ao XIX) para que a urbanização brasileira atingisse a maturidade, e mais um século para que assumisse as características atuais.\n\nA dinâmica populacional descrita indica qual processo?",
        "O texto descreve a **transferência da população do campo para as cidades** ao longo do tempo, até o país deixar de ser agrário. Esse deslocamento do campo para a cidade se chama **êxodo rural**. Resposta **D**.",
        {"A": "Migração intrarregional é o deslocamento dentro de uma mesma região, seja para o campo ou para a cidade; o texto fala especificamente da saída do campo.",
         "B": "Migração pendular é a ida e volta diária entre a cidade onde se mora e a cidade onde se trabalha.",
         "C": "Transumância é o deslocamento sazonal, de ida e volta, como o de pastores com o gado.",
         "E": "Nomadismo é a ausência de moradia fixa, o oposto de fixar-se nas cidades."},
        "De onde para onde a população se deslocou, segundo o texto? Qual é o nome desse movimento?",
        recs("23"),
        [cl(GEO, CGEO, "População e demografia", "Êxodo rural e tipos de migração"),
         cl(GEO, PROD, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Urbanização brasileira")],
        prof("23",
             "nomear como êxodo rural a transferência da população do campo para a cidade.",
             "o texto descreve com clareza a saída do campo e a urbanização.",
             "o aluno precisa diferenciar os tipos de migração listados nas alternativas."),
        "Peça que os alunos perguntem aos avós ou a pessoas mais velhas da família onde nasceram (campo ou cidade) e montem um gráfico da turma.",
        "Os censos do IBGE mostram que a grande maioria da população brasileira vive hoje em áreas urbanas.",
        recsp("23"),
        fontes("23")),
    "24": mc(
        "Texto de F. L. Utley (em *O que é folclore*, de Carlos Rodrigues Brandão), citando o antropólogo Marius Barbeau: sempre que se cante uma cantiga de ninar a uma criança, se use uma canção, uma adivinha, uma parlenda, uma rima, ou se contem ditos, provérbios, fábulas e contos populares, veremos o folclore em ação, **vivo e mutável**, sempre pronto a **assimilar novos elementos**.\n\nO texto trata da construção da identidade cultural e reconhece que o folclore, mesmo associado à preservação das raízes e da memória dos grupos sociais, faz o quê?",
        "O texto diz que o folclore está \"**vivo e mutável**\" e \"pronto a **assimilar novos elementos**\". Ou seja, mesmo preservando raízes, ele **muda e é reinterpretado** pelas pessoas que o praticam. Resposta **A**.",
        {"B": "O texto cita cantigas, parlendas e contos, transmitidos principalmente de forma oral, não escrita.",
         "C": "As práticas do texto acontecem no quarto das crianças e na escola, não segundo os padrões da indústria cultural.",
         "D": "O texto fala de práticas populares do cotidiano, não de obras de arte eruditas.",
         "E": "O texto destaca que o folclore muda, mas não diz que ele expressa anseios futuros dos grupos."},
        "Que duas palavras o texto usa para descrever o folclore em ação? O que elas dizem sobre a capacidade do folclore de mudar?",
        recs("24"),
        [cl(SOC, DIV, "Cultura Material e imaterial", "Folclore e cultura popular"),
         cl(SOC, CSOC, "Cultura, identidade e alteridade", "Identidade cultural e transformação")],
        prof("24",
             "reconhecer o folclore como prática viva, sujeita a mudanças e reinterpretações.",
             "o texto diz literalmente que o folclore é \"vivo e mutável\".",
             "a ideia comum de folclore como algo fixo e antigo pode levar o aluno a desconfiar da alternativa A."),
        "Peça que os alunos comparem versões de uma mesma parlenda ou cantiga conhecidas por diferentes pessoas da turma ou da família.",
        "Festas populares e brincadeiras tradicionais se renovam com novos elementos, como músicas e danças que circulam pela internet.",
        recsp("24"),
        fontes("24")),
    "25": mc(
        "Trecho do poema \"Antônio Conselheiro\", de Marcus Accioly (2001): \"Eu mesmo me apresento: sou Antônio: / sou Antônio Vicente Mendes Maciel / (provim da batalha de Deus versus demônio / Com a *res publica* marca de Caim). / [...] Sou natural de Quixeramobim, / O Antônio Conselheiro deste chão / Que vai ser mar e o mar vai ser sertão.\"\n\nO poema contribui para construir uma memória sobre o movimento de Canudos ao retratar seu líder como quê?",
        "No poema, Conselheiro diz vir da \"batalha de Deus versus demônio\" e associa a ***res publica*** (a **República**) à \"**marca de Caim**\", o personagem bíblico que matou o irmão. Ele aparece, portanto, como **crítico do regime político recém-proclamado** (a República, de 1889). Resposta **A**.",
        {"B": "O poema não trata da abolição da escravidão.",
         "C": "Canudos acolhia sertanejos pobres; o poema não apresenta Conselheiro contra a distribuição de terras.",
         "D": "O poema não fala de autonomia dos municípios.",
         "E": "Conselheiro era um líder religioso popular, em atrito com a hierarquia da Igreja; o poema não o apresenta como porta-voz do catolicismo oficial."},
        "O que significa *res publica*? A que personagem bíblico o poema associa esse regime?",
        recs("25"),
        [cl(HIS, CHIS, "Brasil República (1889-1930)", "Canudos e Antônio Conselheiro"),
         cl(HIS, CHIS, "Historiografia e fontes históricas", "Construção da memória histórica")],
        prof("25",
             "identificar no poema a imagem de Conselheiro como crítico da República recém-proclamada.",
             "a expressão \"res publica marca de Caim\" aponta para a crítica à República.",
             "o aluno precisa entender a expressão latina e a referência bíblica a Caim."),
        "Compare o poema com trechos de *Os sertões*, de Euclides da Cunha, e discuta como cada texto constrói a imagem de Conselheiro.",
        "A Guerra de Canudos segue estudada como exemplo de conflito entre o Estado republicano e populações pobres do sertão.",
        recsp("25"),
        fontes("25")),
    "26": mc(
        "Texto de Mikhail Bakunin: sou partidário da Comuna de Paris, que, por ter sido massacrada pelos carrascos da reação **monárquica e clerical**, tornou-se ainda mais viva no coração do proletariado da Europa; sou seu partidário sobretudo porque ela foi uma negação audaciosa do Estado.\n\nA Comuna de Paris despertou a reação dos setores sociais mencionados no texto (monarquistas e clero). Por quê?",
        "A Comuna de Paris (1871) foi um governo dos trabalhadores parisienses que funcionou por cerca de dois meses. Seus representantes eram **eleitos e podiam ser destituídos** pelo povo a qualquer momento, numa forma de **participação política direta**. Isso ameaçava o poder dos monarquistas e da Igreja, que apoiaram a repressão. Resposta **A**.",
        {"B": "O sufrágio universal masculino já existia na França antes da Comuna; não foi ela que o consagrou.",
         "C": "A Europa do século XIX não vivia um período de estabilidade política; a França tinha acabado de perder a guerra para a Prússia.",
         "D": "A Comuna reuniu correntes diversas (anarquistas, socialistas, republicanos) e foi derrotada; não foi uma vitória marxista.",
         "E": "A Comuna contestou o Estado e a ordem burguesa, não retomou o liberalismo."},
        "Bakunin elogia a Comuna por negar o Estado. Como o povo de Paris governou a cidade durante a Comuna?",
        recs("26"),
        [cl(HIS, ORG, LIB, "Comuna de Paris e anarquismo"),
         cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Participação política direta")],
        prof("26",
             "relacionar a reação de monarquistas e do clero à participação política direta instituída pela Comuna de Paris.",
             "o texto destaca a \"negação do Estado\", o que aponta para o governo direto do povo.",
             "a alternativa D atrai quem associa todo movimento operário ao marxismo; o texto é de um anarquista."),
        "Peça que os alunos comparem a democracia direta da Comuna com a democracia representativa atual.",
        "Experiências de participação direta, como orçamentos participativos e consultas públicas, seguem em debate nas democracias atuais.",
        recsp("26"),
        fontes("26")),
    "27": mc(
        "Texto da revista Carta na Escola (2009): com um longo histórico de desencontros, desenvolvimento econômico e meio ambiente andam \"às turras\" no país; o noticiário dá a impressão de que as diferenças são irreconciliáveis, e talvez sejam.\n\nNo início do século XXI, qual é um exemplo dos desencontros entre natureza e economia?",
        "A **expansão da fronteira agrícola** em direção à Amazônia, para abrir áreas de **plantio de soja**, gera renda e exportações, mas provoca **desmatamento**. É um exemplo claro do conflito entre crescimento econômico e conservação ambiental no início do século XXI. Resposta **C**.",
        {"A": "Replantar a Mata Atlântica é recuperar o ambiente, um encontro, e não um desencontro, entre natureza e economia.",
         "B": "A Transamazônica foi aberta nos anos 1970; a alternativa descreve uma obra que não corresponde ao que ocorre no início do século XXI.",
         "D": "A Mata de Araucárias foi reduzida sobretudo pela extração de madeira e pela agricultura, não pela urbanização em todas as regiões.",
         "E": "A alternativa é contraditória: latifúndios que destroem o Pantanal não cumprem a função social da terra, que inclui a preservação ambiental."},
        "Que atividade econômica avançou sobre a floresta amazônica no início do século XXI?",
        recs("27"),
        [cl(GEO, AMB, "As questões ambientais contemporâneas", "Avanço da soja sobre a Amazônia"),
         cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Expansão da fronteira agrícola")],
        prof("27",
             "identificar a expansão da soja na Amazônia como exemplo do conflito entre economia e ambiente.",
             "a alternativa C é o exemplo mais conhecido e atual entre as opções.",
             "as alternativas B, D e E têm erros de detalhe (época, causa, contradição) que exigem leitura cuidadosa."),
        "Mostre mapas da expansão da soja no Brasil em diferentes anos e peça que os alunos comparem com mapas de desmatamento.",
        "O avanço do desmatamento na Amazônia é acompanhado por monitoramento e aparece com frequência no noticiário.",
        recsp("27"),
        fontes("27")),
    "28": mc(
        "Texto de L. C. M. Bento e S. C. Rodrigues (2010): o **geoturismo** é um segmento recente que valoriza aspectos naturais deixados de lado pelo ecoturismo, como a geologia e a geomorfologia (cavernas, sítios paleontológicos, maciços rochosos, quedas d'água), com informações sobre a origem e a formação dos lugares visitados.\n\nHoje, no Brasil, usar pequenas propriedades rurais para essa prática é indicado como método que faz o quê?",
        "Para atrair turistas, o dono da terra precisa **manter preservados** as cachoeiras, as cavernas e a vegetação ao redor. Em troca, ele recebe dinheiro com a visitação. O geoturismo **associa a conservação do bioma a ganhos financeiros** para o proprietário. Resposta **B**.",
        {"A": "O geoturismo não é exploração de minérios; ele valoriza as formações rochosas para visitação.",
         "C": "O geoturismo é uma forma de gerar renda no campo, não de promover a migração da população rural.",
         "D": "O texto não fala de cultivos sombreados nem de proibir o uso das matas.",
         "E": "O geoturismo é uma atividade de turismo, não de produção agrícola de culturas comerciais."},
        "Por que um proprietário rural com uma cachoeira na terra teria interesse em preservá-la? Como ele ganharia dinheiro com isso?",
        recs("28"),
        [cl(GEO, AMB, "Origem e evolução do conceito de sustentabilidade", "Geoturismo e conservação"),
         cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Atividades não agrícolas no espaço rural")],
        prof("28",
             "relacionar o geoturismo em pequenas propriedades à conciliação entre conservação e renda.",
             "o texto descreve atrativos naturais que só têm valor turístico se preservados.",
             "o aluno precisa inferir o interesse econômico do proprietário, que o texto não menciona."),
        "Peça que os alunos pesquisem atrativos naturais da região (cachoeiras, cavernas, formações rochosas) e proponham um roteiro de geoturismo.",
        "Projetos de turismo em áreas naturais buscam unir preservação e geração de renda no campo.",
        recsp("28"),
        fontes("28")),
    "29": mc(
        "Texto de F. Gérard (Le Monde Diplomatique, 2009): há cinco anos as plantações de algodão de Burkina Faso, as maiores da África Ocidental, vêm sendo contaminadas por organismos geneticamente modificados (OGMs). O país parece ser só o ponto de partida para a expansão dessa tecnologia, que traz enormes benefícios às empresas.\n\nO lucro das empresas que produzem os OGMs tende a ser maximizado por meio de quê?",
        "As sementes transgênicas são criadas e **patenteadas** pelas empresas de biotecnologia. Quem planta, vende ou reproduz essas sementes precisa pagar **royalties** (uma taxa pelo uso da invenção) ao dono da patente. Assim, a **propriedade intelectual** garante às empresas lucro contínuo sobre sementes e insumos. Resposta **A**.",
        {"B": "As grandes empresas de sementes concentram a pesquisa e a produção em poucos países; não produzem em cada país consumidor.",
         "C": "Os transgênicos são vendidos em escala, com produtos padronizados; a alternativa diz o contrário.",
         "D": "Os transgênicos são usados principalmente em grandes cultivos de exportação, como algodão e soja, e não para o abastecimento interno.",
         "E": "O lucro vem da venda e das taxas de uso, não de publicidade no combate à fome."},
        "Quem é o dono de uma semente transgênica? O que o agricultor precisa pagar para usá-la?",
        recs("29"),
        [cl(GEO, PROD, GLOB, "Biotecnologia, patentes e royalties"),
         cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Transgênicos na agricultura")],
        prof("29",
             "relacionar o lucro das empresas de transgênicos à propriedade intelectual e aos royalties.",
             "a alternativa A explica o mecanismo de lucro com clareza.",
             "o aluno precisa conhecer o conceito de patente e de royalties, que o texto não menciona."),
        "Organize um debate com argumentos a favor e contra os transgênicos, incluindo a questão das patentes sobre sementes.",
        "O uso de sementes transgênicas e o pagamento de royalties seguem em debate entre agricultores, empresas e governos.",
        recsp("29"),
        fontes("29")),
    "30": mc(
        "\"Queixume das operárias da seda\", de Chrétien de Troyes (citado por Le Goff): sempre tecemos panos de seda e nem por isso vestiremos melhor; nunca ganharemos o bastante para ter comida melhor; estamos em grande miséria, mas com nossos salários enriquece aquele para quem trabalhamos; ficamos acordadas grande parte das noites; **ameaçam-nos de nos moer de pancada** quando descansamos, e assim não nos atrevemos a repousar.\n\nConsiderando as transformações socioeconômicas da Europa Ocidental na Baixa Idade Média, que situação o texto apresenta?",
        "Com o renascimento comercial da Baixa Idade Média, cresceu a produção artesanal nas cidades, como a de tecidos de seda. O texto mostra operárias que trabalham noite e dia e são **ameaçadas de apanhar** se descansarem. Isso é o **uso da coerção** (da força) no **trabalho artesanal**. Resposta **A**.",
        {"B": "O texto não fala de saída do campo para a cidade.",
         "C": "As operárias recebem salário, mas o texto não diz que o assalariamento desorganizou o trabalho; ele denuncia exploração e violência.",
         "D": "O texto mostra controle rígido dos patrões sobre as operárias, não um enfraquecimento dos laços.",
         "E": "As operárias dizem que o salário mal dá para viver e que enriquece o patrão; não há ganho para elas."},
        "O que acontece com as operárias quando tentam descansar? Que palavra descreve essa forma de obrigar alguém a trabalhar?",
        recs("30"),
        [cl(HIS, CHIS, "Idade Média", "Renascimento comercial e trabalho artesanal"),
         cl(HIS, PROD, "Diferentes formas de organização da produção", "Coerção no trabalho")],
        prof("30",
             "identificar a coerção no trabalho artesanal da Baixa Idade Média.",
             "o verso sobre as ameaças de pancada indica a resposta.",
             "o texto também fala de salário, o que pode levar o aluno às alternativas C e E."),
        "Peça que os alunos comparem o \"Queixume\" com relatos de trabalhadores de fábricas da Revolução Industrial.",
        "A fiscalização de oficinas de costura com jornadas exaustivas segue presente no combate ao trabalho análogo à escravidão.",
        recsp("30"),
        fontes("30")),
}

salvar(PROVA, F)
