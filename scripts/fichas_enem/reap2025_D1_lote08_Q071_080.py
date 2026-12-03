#!/usr/bin/env python3
"""ENEM 2025, reaplicação (2ª aplicação/PPL), 1º dia (caderno 1, azul): fichas das questões 71 a 80."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_reaplicacao_D1_CD1"
SOC, HIS, FIL, GEO = "Sociologia", "História", "Filosofia", "Geografia"
FORM = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
HP = "https://hplusmed.com.br/resolve/enem/2025/segunda-aplicacao/questao-{n}/"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2025-ppl/dia-1-questao-{n}"

for n in range(71, 81):
    novo(f"hp{n}", f"Resolução comentada da questão {n} (2ª aplicação)", HP.format(n=n), "comentario")
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2025 PPL)", MEM.format(n=n), "comentario")
novo("abolicionismo", "Abolicionismo no Brasil (inclui a representação de José Bonifácio)", "https://pt.wikipedia.org/wiki/Abolicionismo_no_Brasil", "wikipedia")
novo("constituinte23", "Assembleia Constituinte do Brasil de 1823", "https://pt.wikipedia.org/wiki/Assembleia_Constituinte_do_Brasil_de_1823", "wikipedia")
novo("feminismo_negro", "Feminismo negro", "https://pt.wikipedia.org/wiki/Feminismo_negro", "wikipedia")
novo("ponto_vista", "Teoria do ponto de vista (inclui Patricia Hill Collins)", "https://pt.wikipedia.org/wiki/Teoria_do_ponto_de_vista", "wikipedia")
novo("politico", "Político (diálogo de Platão)", "https://pt.wikipedia.org/wiki/Pol%C3%ADtico_(di%C3%A1logo)", "wikipedia")
novo("republica", "A República (Platão)", "https://pt.wikipedia.org/wiki/A_Rep%C3%BAblica", "wikipedia")
novo("vintem", "Revolta do Vintém (Rio de Janeiro, 1879-1880)", "https://pt.wikipedia.org/wiki/Revolta_do_Vint%C3%A9m_(Rio_de_Janeiro)", "wikipedia")
novo("jornadas13", "Jornadas de Junho (protestos de 2013)", "https://pt.wikipedia.org/wiki/Protestos_no_Brasil_em_2013", "wikipedia")
novo("caxemira", "Conflito na Caxemira", "https://pt.wikipedia.org/wiki/Conflito_na_Caxemira", "wikipedia")
novo("capitania_mg", "Capitania de Minas Gerais", "https://pt.wikipedia.org/wiki/Capitania_das_Minas_Gerais", "wikipedia")
novo("hist_mg", "História de Minas Gerais", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_de_Minas_Gerais", "wikipedia")
novo("inundacao", "Inundação urbana", "https://pt.wikipedia.org/wiki/Inunda%C3%A7%C3%A3o_urbana", "wikipedia")
novo("drenagem_alt", "Sistemas alternativos de drenagem", "https://pt.wikipedia.org/wiki/Sistemas_alternativos_de_drenagem", "wikipedia")
novo("contestado", "Guerra do Contestado", "https://pt.wikipedia.org/wiki/Guerra_do_Contestado", "wikipedia")
novo("cabresto", "Voto de cabresto (coronelismo)", "https://pt.wikipedia.org/wiki/Voto_de_cabresto", "wikipedia")
novo("terras_ind", "Terras indígenas do Brasil", "https://pt.wikipedia.org/wiki/Terra_ind%C3%ADgena", "wikipedia")
novo("desmat_br", "Desmatamento no Brasil", "https://pt.wikipedia.org/wiki/Desmatamento_no_Brasil", "wikipedia")
novo("ig_br", "Indicação geográfica no Brasil", "https://pt.wikipedia.org/wiki/Indica%C3%A7%C3%A3o_geogr%C3%A1fica_(Brasil)", "wikipedia")
novo("queijo_canastra", "Queijo canastra (exemplo de indicação geográfica)", "https://pt.wikipedia.org/wiki/Queijo_canastra", "wikipedia")


def ft(n):
    return (HP.format(n=n), MEM.format(n=n))


F = {
    "71": mc(
        "Trecho de José Murilo de Carvalho. Ele lembra que, na Constituinte de 1823, **José Bonifácio** chamou a **escravidão** de câncer que corroía a vida cívica e impedia a construção da nação. E compara: hoje, **a desigualdade é a escravidão de hoje**, o novo câncer que impede uma sociedade democrática.\n\nA pergunta: comparando os dois períodos, o que o autor entende que esses fenômenos fazem?",
        "Escravidão e desigualdade são comparadas porque têm o mesmo efeito: **deixar uma grande parte da população fora** da cidadania plena, sem acesso aos mesmos direitos, oportunidades e participação. Os dois fenômenos **fomentam a exclusão social**. Resposta **A**.",
        {"B": "O texto não fala de partidos políticos.",
         "C": "\"Subalternidade cultural\" não é o efeito destacado; o autor fala da construção da nação e da democracia.",
         "D": "É o contrário: os dois fenômenos **impedem** a construção de uma identidade coletiva (a nação).",
         "E": "O texto não trata de representação eleitoral."},
        "Quando o autor compara dois fenômenos com a mesma metáfora (\"câncer\"), procure o **efeito comum** que ele atribui aos dois.",
        [rec("abolicionismo", "enunciado"), rec("constituinte23", "dica"), rec("mem71", "analise", "Memorize Vestibular"), rec("hp71", "D", "Hplus Medicina")],
        [cl(HIS, FORM, "A luta pela conquista de direitos pelos cidadãos", "Escravidão e desigualdade como obstáculos à cidadania"),
         cl(SOC, SOCC, "Desigualdade e estratificação social", "Exclusão social e democracia")],
        "**Objetivo:** reconhecer a analogia entre escravidão e desigualdade como formas de exclusão.\n\n**O que facilita:** a metáfora do \"câncer\" e a ideia de que ambos impedem a democracia.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H3 (associar as manifestações culturais do presente aos seus processos históricos); facílima (cerca de 463 pontos).",
        "Peça que os alunos levantem dados atuais de desigualdade (renda, escolaridade, acesso à saúde) por cor/raça no Brasil e discutam se há continuidade com o passado escravista. Ligue com o conceito de cidadania de José Murilo de Carvalho.",
        "O Brasil está entre os países mais desiguais do mundo em distribuição de renda, segundo indicadores internacionais. A redução da desigualdade é tema frequente de propostas de redação.",
        recp("abolicionismo", "constituinte23"),
        ft(71)),
    "72": mc(
        "Texto sobre a representação de heroínas nas **histórias em quadrinhos**. As heroínas **brancas** costumam aparecer como frágeis, submissas, precisando ser salvas por heróis. As **negras** aparecem com força, resistência e \"indelicadeza\", imagens herdadas do período da escravidão. Segundo Patricia Hill Collins, os dois grupos têm sido **estigmatizados** nos quadrinhos.\n\nA pergunta: o que essa representação expressa?",
        "As duas imagens parecem opostas, mas vêm da mesma lógica: a mulher é definida **a partir do olhar masculino** e de papéis fixos. A branca é \"frágil\", para ser salva pelo homem; a negra é \"forte e rude\", negada a ela a delicadeza. Em ambos os casos, são **estereótipos** de um pensamento **machista** (que, no caso das negras, se soma ao racismo). Resposta **D**.",
        {"A": "Não há referência à maternidade nas representações descritas.",
         "B": "O texto não fala de modelos de família.",
         "C": "As representações não são de virtude a ser imitada; são **estigmas**, como diz o texto.",
         "E": "Pensamento pragmático não tem relação com o tema."},
        "A palavra **\"estigmatizadas\"** no fim do texto é a pista: estigma = marca negativa imposta a um grupo, ou seja, **estereótipo**.",
        [rec("feminismo_negro", "correta"), rec("ponto_vista", "dica"), rec("mem72", "analise", "Memorize Vestibular"), rec("hp72", "C", "Hplus Medicina")],
        [cl(SOC, SOCC, "Gênero e sexualidade", "Estereótipos machistas na representação de heroínas"),
         cl(SOC, SOCC, "Relações étnico-raciais", "Raça e gênero: estigmas sobre mulheres negras nos quadrinhos")],
        "**Objetivo:** reconhecer estereótipos de gênero (e de raça) em produtos da cultura de massa.\n\n**O que facilita:** a palavra \"estigmatizadas\".\n\n**O que dificulta:** a alternativa correta fala só de machismo, enquanto o texto também envolve racismo; o estudante precisa perceber que o ponto comum às duas representações é o machismo.\n\n**Dados do INEP:** habilidade H14 (comparar diferentes pontos de vista, presentes em textos analíticos e interpretativos, sobre situação ou fatos de natureza histórico-geográfica); dificuldade mediana (cerca de 633 pontos).",
        "Peça que os alunos analisem personagens femininas de filmes de super-heróis recentes: como são mostradas? Quem salva quem? Há diferença entre personagens brancas e negras? Apresente o conceito de interseccionalidade.",
        "A presença de heroínas negras protagonistas em filmes e séries de grande bilheteria aumentou na última década, o que reacendeu discussões sobre representatividade e estereótipos.",
        recp("feminismo_negro", "ponto_vista"),
        ft(72)),
    "73": mc(
        "Texto sobre o diálogo *O Político*, de Platão. Platão diferencia **plantas** (autônomas, germinam sem comando) e **animais** (governados pelo cosmo). Como, para ele, as almas humanas podem degenerar e reencarnar como animais, os **homens seriam seres políticos que devem ser governados**, submetidos à política e ao demiurgo. As plantas não teriam esse fim.\n\nA pergunta: a natureza serve de modelo para entender o quê?",
        "Platão usa a classificação dos seres vivos para pensar a **política**: assim como os animais precisam ser conduzidos, os homens precisam de **governo**. A natureza serve de **paradigma para pensar a organização da cidade** (a pólis), ou seja, a **constituição da sociedade ateniense**. Resposta **C**.",
        {"A": "O demiurgo é um artesão divino, mas o texto não trata de monoteísmo; os gregos eram politeístas.",
         "B": "A distinção entre plantas e animais é usada como **exemplo**, não como estudo de botânica.",
         "D": "Não há nada sobre técnicas agrícolas.",
         "E": "O texto liga a ordem do cosmo ao governo dos homens; não há dessacralização."},
        "Quando um filósofo grego fala de natureza para chegar a \"seres políticos\" e \"governados\", ele está usando a natureza como **modelo para a pólis**.",
        [rec("politico", "correta"), rec("republica", "dica"), rec("mem73", "analise", "Memorize Vestibular"), rec("hp73", "B", "Hplus Medicina")],
        [cl(FIL, FILC, "Filosofia antiga", "Platão, O Político: natureza como paradigma da ordem política"),
         cl(FIL, FILC, "Filosofia política", "O homem como ser que deve ser governado")],
        "**Objetivo:** identificar o uso da natureza como paradigma para pensar a política em Platão.\n\n**O que facilita:** a expressão \"os homens seriam seres políticos que deveriam ser governados\".\n\n**O que dificulta:** muito. O texto é abstrato e cheio de conceitos (demiurgo, degeneração das almas). B atrai porque o texto fala de plantas e animais. A alternativa correta fala de \"sociedade ateniense\", termo que não aparece no texto.\n\n**Dados do INEP:** habilidade H14; difícil (cerca de 711 pontos).",
        "Compare a metáfora de Platão (o governante como pastor que conduz o rebanho, presente em *O Político*) com outras metáforas políticas (o Estado como corpo, o governante como pai). Discuta o que cada uma diz sobre o papel dos cidadãos.",
        "O uso de metáforas da natureza para justificar hierarquias sociais aparece em vários momentos da história. Identificá-las é um exercício útil de leitura crítica de discursos políticos.",
        recp("politico", "republica"),
        ft(73)),
    "74": mc(
        "Texto da historiadora Sandra Graham sobre a **Revolta do Vintém** (Rio de Janeiro, virada de 1879 para 1880). Comícios contra um **imposto de um vintém sobre as passagens de bonde** acabaram em violência nas ruas e confronto armado com as autoridades. Mesmo curto, o motim marcou a vida política da cidade e do Império.\n\nA pergunta: qual foi a causa do conflito?",
        "O imposto de um vintém (20 réis) era cobrado **sobre a passagem do bonde**, o principal transporte urbano. Ou seja, o protesto foi contra a **elevação do custo dos transportes** para a população. Resposta **D**.",
        {"A": "Não se protestava contra a **manutenção** de uma cobrança antiga, e sim contra um **novo** imposto que aumentava a passagem.",
         "B": "A criminalidade não é citada como causa.",
         "C": "A polícia entrou no conflito depois, ao reprimir; não foi a causa.",
         "E": "Moradia não é mencionada."},
        "Leia com atenção o que foi **criado** ou **aumentado**: um imposto novo sobre a passagem = aumento do custo do transporte.",
        [rec("vintem", "correta"), rec("jornadas13", "dica"), rec("mem74", "analise", "Memorize Vestibular"), rec("hp74", "A", "Hplus Medicina")],
        [cl(HIS, FORM, "Grupos sociais em conflito no Brasil imperial e a construção da nação", "Revolta do Vintém (1880): protesto contra imposto sobre passagens de bonde"),
         cl(HIS, FORM, "Vida urbana", "Custo do transporte urbano e mobilização popular")],
        "**Objetivo:** identificar a causa de uma revolta urbana no Império.\n\n**O que facilita:** o texto diz \"imposto de um vintém sobre as passagens de bondes\".\n\n**O que dificulta:** A pode confundir, pois também fala de tarifas; o detalhe é \"manutenção\" (o problema foi um aumento novo).\n\n**Dados do INEP:** habilidade H15; dificuldade mediana (cerca de 588 pontos).",
        "Compare a Revolta do Vintém com as Jornadas de Junho de 2013, que começaram contra o aumento de 20 centavos na passagem de ônibus. Peça que os alunos listem semelhanças e diferenças.",
        "O custo do transporte público continua sendo tema de protestos e de políticas como a tarifa zero, já adotada em dezenas de cidades brasileiras.",
        recp("vintem", "jornadas13"),
        ft(74)),
    "75": mc(
        "Texto sobre a **Caxemira**: governada ao longo da história por dinastias hindus, budistas, muçulmanas, sikhs, até o domínio britânico. Na saída dos britânicos, foram criados dois países: o **Paquistão, de maioria muçulmana**, e a **Índia, de maioria hindu**. A divisão provocou a fuga de 15 milhões de muçulmanos, hindus e sikhs para lados opostos. A posse da Caxemira é até hoje motivo de conflito.\n\nA pergunta: o conflito se origina em questões ligadas a quê?",
        "A divisão de 1947 foi feita **por religião**: muçulmanos para um lado, hindus para outro. A Caxemira, de maioria muçulmana, ficou em disputa entre os dois países. A origem do conflito está nos **grupos religiosos**. Resposta **A**.",
        {"B": "Recursos minerais não são mencionados.",
         "C": "As castas existem na sociedade indiana, mas o texto organiza a divisão por religião.",
         "D": "Energias renováveis não têm relação com o texto.",
         "E": "O texto não fala de comunidades tribais."},
        "Na partição da Índia britânica (1947), guarde: **Paquistão = maioria muçulmana**; **Índia = maioria hindu**.",
        [rec("caxemira", "correta"), rec("mem75", "analise", "Memorize Vestibular"), rec("hp75", "C", "Hplus Medicina")],
        [cl(GEO, FORM, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Conflito da Caxemira: partição religiosa da Índia britânica"),
         cl(HIS, "Diversidade cultural, conflitos e vida em sociedade", "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Descolonização e divisões religiosas")],
        "**Objetivo:** identificar a origem religiosa do conflito entre Índia e Paquistão.\n\n**O que facilita:** o texto cita as religiões várias vezes.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H7 (identificar os significados histórico-geográficos das relações de poder entre as nações); facílima (cerca de 478 pontos).",
        "Mostre um mapa da Caxemira com as áreas controladas pela Índia, pelo Paquistão e pela China. Discuta por que a disputa é especialmente perigosa (os dois países têm armas nucleares).",
        "A Caxemira voltou ao noticiário em 2025, com um atentado e uma nova escalada militar entre Índia e Paquistão, seguida de cessar-fogo.",
        recp("caxemira"),
        ft(75)),
    "76": mc(
        "Texto do geógrafo Antonio Carlos Robert Moraes: a **descoberta do ouro**, no fim do século XVII, foi fundamental para a formação territorial, porque levou a colonização para o **interior**. E a mineração era uma atividade **urbanizadora**: onde acontecia, criava cidades.\n\nA pergunta: que dinâmica socioespacial favoreceu esse processo?",
        "As cidades mineiras precisavam de **tudo** de fora: comida, gado, ferramentas, tecidos, escravizados. Formou-se uma rede de **caminhos e trocas** ligando Minas ao litoral, ao Sul (tropas de mulas) e ao sertão (gado). Essa **intensificação das relações comerciais** sustentou as vilas e a interiorização. Resposta **A**.",
        {"B": "Rodovias só surgiriam no século XX; no período, havia caminhos de tropas.",
         "C": "Não havia produção industrial diversificada na colônia; ao contrário, a metrópole restringia manufaturas.",
         "D": "Não havia mecanização da agricultura no século XVIII.",
         "E": "Política externa não é o tema."},
        "Elimine os **anacronismos**: rodovias, indústria diversificada e máquinas agrícolas não existiam no Brasil do século XVIII.",
        [rec("capitania_mg", "correta"), rec("hist_mg", "dica"), rec("mem76", "analise", "Memorize Vestibular"), rec("hp76", "B", "Hplus Medicina")],
        [cl(GEO, FORM, "Formação territorial brasileira", "Mineração do ouro, interiorização e urbanização no século XVIII"),
         cl(HIS, HISC, "Brasil Colônia", "Comércio interno e abastecimento das vilas mineiras")],
        "**Objetivo:** relacionar mineração, urbanização e circulação comercial na formação territorial.\n\n**O que facilita:** eliminar as alternativas anacrônicas.\n\n**O que dificulta:** o texto não fala de comércio; é preciso saber que as vilas mineiras dependiam do abastecimento externo.\n\n**Dados do INEP:** habilidade H29; dificuldade mediana (cerca de 633 pontos).",
        "Mostre um mapa dos caminhos do ouro (Caminho Velho, Caminho Novo, ligação com o Sul pelos tropeiros) e peça que os alunos identifiquem cidades que nasceram nesses caminhos.",
        "Cidades do ciclo do ouro, como Ouro Preto e Diamantina, são patrimônio mundial da UNESCO. A Estrada Real, que segue antigos caminhos do ouro, é hoje um roteiro turístico.",
        recp("capitania_mg", "hist_mg"),
        ft(76)),
    "77": mc(
        "Texto da Revista Pesquisa FAPESP sobre o clima no Antropoceno: se o aquecimento global passar de 2 °C, grande parte do Brasil terá **chuvas mais concentradas**. No Sudeste e no Sul, onde vive 60% da população, já aumentaram a chuva média e os **episódios de chuva extrema** desde os anos 1960, e a tendência é piorar.\n\nA pergunta: esse problema exige que o planejamento urbano faça o quê?",
        "Chuvas extremas despejam muita água em pouco tempo. Em cidades com solo impermeabilizado (asfalto, concreto), a água não infiltra e as **galerias pluviais** transbordam, causando enchentes. Por isso, as cidades precisam **reestruturar as redes de drenagem**: ampliar galerias, criar piscinões, áreas verdes e pavimentos permeáveis. Resposta **B**.",
        {"A": "Parques industriais não têm relação com o escoamento da chuva.",
         "C": "Áreas de comércio não resolvem enchentes.",
         "D": "Padronizar o transporte público não lida com o excesso de água.",
         "E": "Flexibilizar a verticalização pode até **aumentar** a impermeabilização; não é solução para chuvas extremas."},
        "Chuva extrema + cidade = **enchente**. A resposta urbana direta é **drenagem** (e solo permeável).",
        [rec("inundacao", "correta"), rec("drenagem_alt", "dica"), rec("mem77", "analise", "Memorize Vestibular"), rec("hp77", "D", "Hplus Medicina")],
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Chuvas extremas e adaptação urbana: drenagem"),
         cl(GEO, NAT, "Situação geral da atmosfera e classificação climática", "Aquecimento global e mudança no regime de chuvas")],
        "**Objetivo:** relacionar mudança climática a medidas de adaptação urbana.\n\n**O que facilita:** a associação direta entre chuva extrema e drenagem.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H28 (relacionar o uso das tecnologias com os impactos socioambientais em diferentes contextos histórico-geográficos); fácil (cerca de 526 pontos).",
        "Peça que os alunos mapeiem pontos de alagamento no bairro e proponham soluções (jardins de chuva, calçadas permeáveis, limpeza de bueiros). Ligue com as enchentes no Rio Grande do Sul em 2024.",
        "As enchentes de 2024 no Rio Grande do Sul e chuvas extremas em outras regiões mostraram a necessidade de adaptar as cidades. O Brasil discute planos de adaptação climática em nível nacional e municipal.",
        recp("inundacao", "drenagem_alt"),
        ft(77)),
    "78": mc(
        "Texto sobre a **Guerra do Contestado** (1912-1916), no Sul do Brasil. Um ditado do movimento, publicado num jornal em 1914, resume seus valores: \"Quem tem, mói, quem não tem, mói também, e no fim todos ficarão iguais\". O texto explica: os rebeldes queriam uma **nova sociedade**, com **bens comunitários** e **igualdade** entre as pessoas.\n\nA pergunta: o movimento foi uma reação a quê?",
        "Se o movimento sonhava com igualdade e bens comuns, reagia a uma situação de **concentração e mando**: na região, **coronéis** (grandes proprietários) e empresas ligadas à ferrovia tomavam terras dos camponeses, que ficavam sem terra e sem voz. O Contestado foi uma reação ao **mandonismo da elite rural**. Resposta **A**.",
        {"B": "A questão central era a posse da terra e o poder dos coronéis, não o produtivismo agrícola.",
         "C": "As tropas do governo vieram **depois**, para reprimir o movimento; não foram a causa.",
         "D": "O movimento valorizava a cultura camponesa; não reagia contra ela.",
         "E": "O Contestado **era** um movimento messiânico (seguidores de monges como João Maria e José Maria). Não reagia ao messianismo; tinha nele sua forma de organização."},
        "Na Primeira República, movimentos como Canudos e Contestado reagiam à **exclusão** e ao **poder dos coronéis**. O messianismo era a **forma** do movimento, não seu alvo.",
        [rec("contestado", "correta"), rec("cabresto", "dica"), rec("mem78", "analise", "Memorize Vestibular"), rec("hp78", "E", "Hplus Medicina")],
        [cl(HIS, HISC, "Brasil República (1889-1930)", "Guerra do Contestado: reação camponesa ao mandonismo dos coronéis"),
         cl(HIS, FORM, "A luta pela conquista de direitos pelos cidadãos", "Ideal igualitário e posse comunitária da terra")],
        "**Objetivo:** identificar a causa social do movimento do Contestado.\n\n**O que facilita:** o ideal igualitário descrito no texto.\n\n**O que dificulta:** E atrai porque o messianismo é uma característica muito associada ao Contestado; o estudante precisa perceber que o movimento não reagia ao messianismo. C confunde causa e consequência.\n\n**Dados do INEP:** habilidade H16 (identificar registros sobre o papel das técnicas e tecnologias na organização do trabalho e/ou da vida social); difícil (cerca de 660 pontos).",
        "Monte um quadro comparativo entre Canudos (BA) e Contestado (SC/PR): região, líderes religiosos, causas, como terminaram. Discuta o conceito de coronelismo e o papel da ferrovia e das madeireiras no caso do Contestado.",
        "Conflitos por terra continuam no Brasil, segundo levantamentos anuais da Comissão Pastoral da Terra. A memória do Contestado é preservada em museus e cemitérios da região.",
        recp("contestado", "cabresto"),
        ft(78)),
    "79": mc(
        "Texto sobre o **Somai** (Sistema de Observação e Monitoramento da Amazônia Indígena): uma plataforma na internet com **dados científicos** sobre mudanças climáticas e ambientais na Amazônia e nas **Terras Indígenas**. O objetivo é **fortalecer lideranças indígenas** nos debates sobre o clima e ajudar em **planos de adaptação**.\n\nA pergunta: qual é o objetivo do sistema?",
        "O sistema dá aos povos indígenas informações para **monitorar e defender seus territórios** diante das mudanças climáticas e ambientais. As Terras Indígenas estão entre as áreas mais preservadas da Amazônia. Fortalecer quem cuida delas é uma forma de **proteger os biomas florestais**. Resposta **B**.",
        {"A": "O sistema não serve para vigiar fronteiras do país.",
         "C": "Não se trata de divulgar práticas culturais, e sim dados ambientais.",
         "D": "O sistema reúne dados científicos; não cria tecnologias locais.",
         "E": "Transpor rios não tem relação com o texto."},
        "Monitoramento ambiental + Terras Indígenas + mudança climática → objetivo de **proteção da floresta**.",
        [rec("terras_ind", "correta"), rec("desmat_br", "dica"), rec("mem79", "analise", "Memorize Vestibular"), rec("hp79", "C", "Hplus Medicina")],
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Monitoramento climático em Terras Indígenas e proteção da Amazônia"),
         cl(SOC, FORM, "A luta pela conquista de direitos pelos cidadãos", "Protagonismo indígena nos debates climáticos")],
        "**Objetivo:** identificar a finalidade de uma ferramenta de monitoramento ambiental voltada a povos indígenas.\n\n**O que facilita:** o texto é direto.\n\n**O que dificulta:** quase nada; C atrai por associação genérica com povos indígenas.\n\n**Dados do INEP:** habilidade H26; facílima (cerca de 503 pontos).",
        "Mostre imagens de satélite de uma Terra Indígena na Amazônia cercada por áreas desmatadas. Discuta por que essas terras funcionam como barreiras ao desmatamento.",
        "Na COP30, realizada em Belém em 2025, povos indígenas reivindicaram maior participação nas decisões e o reconhecimento de seus territórios como política climática.",
        recp("terras_ind", "desmat_br"),
        ft(79)),
    "80": mc(
        "Notícia do IBGE: com a inclusão da farinha de mandioca de Cruzeiro do Sul (AC), do guaraná de Maués (AM), do queijo de Colônia Witmarsum (PR) e do cacau do sul da Bahia, o Mapa das **Indicações Geográficas** do Brasil chegou a 58 certificações. Indicações geográficas são **selos que identificam a origem** de produtos característicos de um lugar.\n\nA pergunta: como esse reconhecimento favorece a produção local?",
        "O selo garante ao consumidor que o produto **vem mesmo daquele lugar** e tem as características ligadas a ele. Isso valoriza o produto, diferencia-o das imitações e pode render preço melhor aos produtores. É a **garantia de autenticidade**. Resposta **B**.",
        {"A": "O selo não fixa preços.",
         "C": "As indicações valorizam a produção **tradicional e local**, não a produção em massa.",
         "D": "Não há incentivo à industrialização; muitos produtos são artesanais.",
         "E": "Transgênicos não têm relação com indicações geográficas."},
        "Indicação geográfica = **selo de origem**. O valor está em provar que o produto é **autêntico** daquela região.",
        [rec("ig_br", "correta"), rec("queijo_canastra", "dica"), rec("mem80", "analise", "Memorize Vestibular"), rec("hp80", "A", "Hplus Medicina")],
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Indicações geográficas e valorização de produtos regionais"),
         cl(GEO, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Diferenciação de produtos locais no mercado")],
        "**Objetivo:** reconhecer a função das indicações geográficas para a produção local.\n\n**O que facilita:** o texto define o selo como identificação de origem.\n\n**O que dificulta:** quase nada; A pode atrair quem pensa em benefício econômico genérico.\n\n**Dados do INEP:** habilidade H5 (identificar as manifestações ou representações da diversidade do patrimônio cultural e artístico em diferentes sociedades); fácil (cerca de 553 pontos).",
        "Peça que os alunos pesquisem se há algum produto com indicação geográfica no seu estado e o que ele tem de especial (clima, solo, modo de fazer). Compare com exemplos estrangeiros famosos (champanhe, queijo parmesão).",
        "O número de indicações geográficas registradas no INPI cresceu muito desde a notícia de 2018 citada na questão. O queijo canastra e a cachaça de Paraty são exemplos conhecidos.",
        recp("ig_br", "queijo_canastra"),
        ft(80)),
}

salvar(PROVA, F)
