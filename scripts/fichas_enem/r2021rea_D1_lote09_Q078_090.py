#!/usr/bin/env python3
"""ENEM 2021, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 78 a 90."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_reaplicacao_D1_CD1"
GEO, HIS, SOC, FIL = "Geografia", "História", "Sociologia", "Filosofia"
EST = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
GEOP = "Geopolítica e conflitos entre os séculos XIX e XX"
K = "https://old.kuadro.com.br/gabarito/enem%20ppl/2021/"


def kq(chave, caminho, desc):
    novo(chave, f"ENEM PPL 2021: {desc}, resolução comentada (Kuadro)", K + caminho, "comentario")
    return K + caminho


u78 = kq("k78", "historia/enem-ppl-2021-a-frica-tem-sido-incessantemente-rec/72477", "usos e abusos da ideia de África")
u79 = kq("k79", "historia/enem-ppl-2021-to-bem-h-muito-pau-brasil-nestas-cap/72478", "Gândavo e o pau-brasil")
u80 = kq("k80", "geografia/enem-ppl-2021-a-agropecuria-uma-das-atividades-hum/72479", "agropecuária no Pampa")
u81 = kq("k81", "historia/enem-ppl-2021-o-processo-formativo-do-estado-desen/72480", "formação do Estado moderno")
u82 = kq("k82", "historia/enem-ppl-2021-ata-geral-da-conferncia-de-bruxelas-/72481", "Conferência de Bruxelas (1890)")
u83 = kq("k83", "geografia/enem-ppl-2021-circulao-geral-das-massas-no-planeta/72482", "circulação geral da atmosfera")
u84 = kq("k84", "geografia/enem-ppl-2021-os-anos-1960-e-incio-dos-1970-foram-/72483", "desertificação no Sahel")
u85 = kq("k85", "filosofia/enem-ppl-2021-queremos-tratar-da-tirania-de-animai/72484", "Peter Singer e o antiespecismo")
u86 = kq("k86", "historia/enem-ppl-2021-juiz-entre-edmund-falei-com-o-seu-se/72485", "diálogo de Defoe sobre senhor e empregador")
u87 = kq("k87", "filosofia/enem-ppl-2021-a-maior-parte-dos-primeiros-filsofos/72486", "Aristóteles e os pré-socráticos")
u88 = kq("k88", "filosofia/enem-ppl-2021-196-se-algum-arranca-o-olho-a-um-out/72487", "Código de Hamurabi")
u89 = kq("k89", "filosofia/enem-ppl-2021-os-verdadeiros-filsofos-tornados-sen/72488", "Platão e o governo dos filósofos")
u90 = kq("k90", "sociologia/enem-ppl-2021-texto-i-nunca-se-soube-tanto-da-vida/72489", "Debord e a sociedade do espetáculo")

F = {
    "78": mc(
        "Texto de Livio Sansone: a **\"África\"** tem sido **incessantemente recriada e desconstruída**; é um ícone **contestado**, \"usado e abusado\" pela intelectualidade e pela cultura de massas, pela elite e pelo discurso popular sobre a nação, pela política conservadora e pela progressista.\n\nA pergunta: as diferentes significações atribuídas à África são consequência de quê?",
        "Se cada grupo (elite, cultura de massa, direita, esquerda) pode \"recriar\" a África do jeito que lhe convém, é porque se conhece pouco da **história real** do continente, de sua diversidade de povos, Estados e culturas. A África vira um **ícone** genérico, moldável. Esse uso livre vem do **desconhecimento histórico do continente**. Resposta **D**.",
        {"A": "A ideia de uma \"identidade folclórica\" é justamente uma das recriações simplificadoras, não a causa delas.",
         "B": "O texto não trata de ciência nem de desenvolvimento da região.",
         "C": "A diversidade de línguas é real, mas o texto não a usa para explicar os usos da imagem da África.",
         "E": "O texto fala de excesso de usos da imagem da África, não de sua invisibilidade."},
        "Quando um lugar vira **símbolo** que cada um usa como quer, pergunte: o que se sabe de fato sobre ele?",
        [rec("k78", "correta", "Kuadro")],
        [cl(HIS, DIV, "História cultural dos povos africanos", "Usos e representações da África no Brasil"),
         cl(SOC, SOCC, "Relações étnico-raciais", "A África como ícone construído pela cultura brasileira")],
        "**Objetivo:** reconhecer a construção de representações sobre a África.\n\n**O que facilita:** pouco; foi uma das questões mais difíceis da prova.\n\n**O que dificulta:** a resposta não está escrita no texto; é preciso inferir que a multiplicidade de \"recriações\" pressupõe um conhecimento histórico frágil. As alternativas A e E usam termos das ciências sociais (folclore, invisibilidade) que parecem sofisticados. O gabarito oficial é D.\n\n**Dados do INEP:** habilidade H3 (associar as manifestações culturais do presente aos seus processos históricos); dificílima (cerca de 780 pontos).",
        "Peça que os alunos escrevam três palavras que associam à África e depois pesquisem um reino africano (Mali, Congo, Axum, Benin). Compare as palavras iniciais com o que encontraram.",
        "A Lei 10.639/2003, que tornou obrigatório o ensino de história e cultura africana e afro-brasileira, completou 20 anos em 2023 com implementação ainda desigual nas escolas.",
        recp("k78"),
        (u78,)),
    "79": mc(
        "Trecho de Pero de Magalhães **Gândavo** (século XVI): há muito **pau-brasil** nas capitanias, e os moradores tiram grande proveito dele. O cronista explica que a árvore é \"produzida da quentura do Sol\": só existe na zona tórrida e é melhor quanto mais perto do Equador; por isso **não há em São Vicente nem ao sul**.\n\nA pergunta: com qual iniciativa do período inicial da colonização o registro se harmoniza?",
        "Nos primeiros anos (1500-1530), Portugal não ocupou o território: instalou **feitorias no litoral** para **extrair pau-brasil** com trabalho indígena (escambo) e levá-lo à Europa. O texto, ao descrever onde está e quanto rende o pau-brasil, combina com essa fase extrativista. Resposta **B**.",
        {"A": "A lavoura monocultora (cana) veio depois, com as capitanias e engenhos; o texto trata da extração de um recurso natural.",
         "C": "O texto não fala de posse da terra nem de disputa com a Espanha.",
         "D": "No início, o trabalho indígena era usado (escambo); não houve substituição nesse momento.",
         "E": "Missões e protestantes não são tema do texto."},
        "Período **pré-colonial** (1500-1530) = **pau-brasil** + **feitorias** + escambo com indígenas.",
        [rec("k79", "correta", "Kuadro")],
        [cl(HIS, HISC, "Brasil Colônia", "Extração do pau-brasil e feitorias litorâneas"),
         cl(HIS, HISC, "Historiografia e fontes históricas", "Crônica de Gândavo como fonte histórica")],
        "**Objetivo:** relacionar uma fonte do século XVI à primeira fase da colonização.\n\n**O que facilita:** o tema do pau-brasil.\n\n**O que dificulta:** A (monocultura) é a etapa seguinte e pode confundir quem não distingue as fases.\n\n**Dados do INEP:** habilidade H8 (analisar a ação dos estados nacionais no que se refere à dinâmica dos fluxos populacionais e no enfrentamento de problemas de ordem econômico-social); fácil (cerca de 591 pontos).",
        "Discuta a explicação \"científica\" de Gândavo (o Sol produz o pau-brasil) e compare com o que sabemos hoje sobre a distribuição da Mata Atlântica. É um bom exemplo de como ler fontes históricas criticamente.",
        "O pau-brasil está ameaçado de extinção, e o controle sobre o comércio de sua madeira, muito usada em arcos de violino, segue em discussão em fóruns internacionais.",
        recp("k79"),
        (u79,)),
    "80": mc(
        "Texto do IBGE: a **agropecuária** é uma das atividades que mais alteram o ambiente e reduzem a biodiversidade. Dos seis biomas brasileiros, o que mais sofre essa pressão é o **Pampa**, com **71% da área** ocupada por estabelecimentos agropecuários.\n\nA pergunta: que impacto ambiental vem ocorrendo no Sul do Brasil pelos excessos dessa atividade?",
        "No sudoeste do Rio Grande do Sul (Alegrete e arredores), os solos são **arenosos e frágeis**. O pisoteio do gado, o excesso de rebanho e as lavouras (soja, arroz) removem a cobertura de gramíneas, e a chuva e o vento formam **areais**. É a **arenização** dos solos. Resposta **B**.",
        {"A": "Lavouras e pastagens reduzem a biodiversidade, mas \"uniformização da cobertura vegetal\" não é o impacto característico citado para a região; o processo típico do Pampa é a formação de areais.",
         "C": "A atividade agropecuária não altera a incidência solar, que depende da latitude e da época do ano.",
         "D": "A eutrofização pode ocorrer em várias regiões com fertilizantes, mas não é o impacto típico associado ao Pampa.",
         "E": "Queimadas controladas não são o problema característico do Pampa, e \"ampliação\" delas não é impacto descrito."},
        "Sudoeste do RS + solo arenoso + gado e lavoura = **arenização** (não confunda com desertificação, que depende de clima seco).",
        [rec("k80", "correta", "Kuadro")],
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Arenização no Pampa gaúcho"),
         cl(GEO, NAT, "Os grandes domínios da vegetação no Brasil e no mundo", "Pampa: bioma mais ocupado pela agropecuária")],
        "**Objetivo:** reconhecer um impacto ambiental regional típico do Pampa.\n\n**O que facilita:** pouco; foi a questão mais difícil da prova (cerca de 800 pontos).\n\n**O que dificulta:** \"arenização\" é termo específico, pouco ensinado. A (uniformização da vegetação) e D (eutrofização) são impactos agrícolas gerais e parecem razoáveis; o aluno precisa conhecer o caso dos areais do sudoeste gaúcho.\n\n**Dados do INEP:** habilidade H30 (avaliar as relações entre preservação e degradação da vida no planeta nas diferentes escalas); dificílima (cerca de 800 pontos).",
        "Mostre fotos dos areais de Alegrete e explique a diferença entre arenização (clima úmido, solo arenoso) e desertificação (clima semiárido). Compare com o caso de Gilbués (PI).",
        "O Pampa é o bioma com menor proporção de áreas protegidas no Brasil e perdeu grande parte da vegetação nativa para a soja e a silvicultura nas últimas décadas.",
        recp("k80"),
        (u80,)),
    "81": mc(
        "Texto de W. Gonçalves: o Estado moderno se formou por dois movimentos simultâneos: **fragmentação** (príncipes contra o poder universal do **papa**) e **centralização** (príncipes contra **chefes rivais**, com poder político e militar). Resultaram daí: **exército** e burocracia permanentes, padronização de **tributos**, direito codificado e mercado unificado.\n\nA pergunta: o êxito de alguns príncipes em quê foi causa dessa institucionalização?",
        "Vencer os chefes rivais e criar um **exército permanente** significa que só o príncipe passa a poder usar a força armada legalmente no território. É o **monopólio do uso legítimo da força** (definição de Estado de Max Weber). Resposta **A**.",
        {"B": "Os príncipes lutaram contra o poder universal do papa; não reforçaram o clero.",
         "C": "A disputa era política e militar com chefes rivais, não cultural com a nobreza.",
         "D": "A centralização **padronizou** tributos, leis e mercado; não respeitou a diversidade local.",
         "E": "O texto não fala de lideranças carismáticas."},
        "**Estado moderno** (Weber) = quem tem o **monopólio da violência legítima** num território.",
        [rec("k81", "correta", "Kuadro")],
        [cl(HIS, ORG, "Revoluções sociais e políticas na Europa Moderna", "Formação do Estado moderno e centralização do poder"),
         cl(SOC, SOCC, "Poder, Estado e cidadania", "Monopólio do uso legítimo da força (Weber)")],
        "**Objetivo:** identificar o elemento central da formação do Estado moderno.\n\n**O que facilita:** \"exército permanente\" no texto.\n\n**O que dificulta:** a expressão \"monopolizar o uso legítimo da força\" exige conhecer a definição weberiana; C e E usam termos sociológicos plausíveis.\n\n**Dados do INEP:** habilidade H8 (analisar a ação dos estados nacionais no que se refere à dinâmica dos fluxos populacionais e no enfrentamento de problemas de ordem econômico-social); difícil (cerca de 677 pontos).",
        "Discuta exemplos atuais de lugares onde o Estado **não** tem o monopólio da força (áreas dominadas por milícias ou facções) e o que isso significa para a cidadania.",
        "O controle de territórios por milícias e facções em cidades brasileiras é um desafio direto ao monopólio estatal do uso da força.",
        recp("k81"),
        (u81,)),
    "82": mc(
        "**Ata Geral da Conferência de Bruxelas** (1890): as potências declaram que os meios mais eficazes para **combater a escravatura** no interior da África são: **1º)** organizar serviços administrativos, judiciais, religiosos e militares nos territórios **sob soberania ou protetorado das \"nações civilizadas\"**; **2º)** estabelecer no interior **estações fortemente ocupadas**, para ação \"protetora ou repressiva\".\n\nA pergunta: o argumento civilizatório buscava legitimar o quê?",
        "Com o pretexto de combater a escravidão, as potências justificavam **ocupar militarmente e administrar** o interior africano. Essa **submissão dos territórios** permitia **mudar as relações de produção** locais, integrando a África à economia capitalista europeia (plantações, mineração, trabalho assalariado ou forçado). Resposta **B**.",
        {"A": "As potências não criavam Estados nacionais africanos; criavam colônias e protetorados.",
         "C": "A colonização **ampliava** a expansão capitalista, não a bloqueava.",
         "D": "O texto fala de proteção contra a \"caçada ao homem\", mas o objetivo era ocupar, não encerrar guerras civis.",
         "E": "O discurso de \"nações civilizadas\" nega a alteridade africana; não busca preservar práticas tribais."},
        "Discurso **civilizatório** = justificativa para **dominar**. Pergunte: o que as potências ganhavam ao ocupar o interior?",
        [rec("k82", "correta", "Kuadro")],
        [cl(HIS, ORG, GEOP, "Imperialismo na África e o discurso civilizatório"),
         cl(HIS, HISC, "Historiografia e fontes históricas", "Leitura crítica de documento diplomático")],
        "**Objetivo:** reconhecer o discurso civilizatório como justificativa do imperialismo.\n\n**O que facilita:** a expressão \"nações civilizadas\" e \"estações fortemente ocupadas\".\n\n**O que dificulta:** a resposta usa linguagem abstrata (\"alterar as relações de produção\"), e o aluno pode tomar o discurso antiescravista ao pé da letra (D).\n\n**Dados do INEP:** habilidade H9 (comparar o significado histórico-geográfico das organizações políticas e socioeconômicas em escala local, regional ou mundial); dificílima (cerca de 737 pontos).",
        "Leia o documento com a turma e peça que sublinhem as ações propostas (ocupar, organizar, reprimir). Depois discuta: essas ações combatem a escravidão ou dominam território?",
        "Debates sobre devolução de objetos saqueados na colonização e pedidos de reparação de países africanos às ex-metrópoles mostram que o legado do imperialismo segue em pauta.",
        recp("k82"),
        (u82,)),
    "83": mc(
        "Figura **\"Circulação geral das massas no planeta\"**: o globo com setas de vento. Sobre o **Equador**, a **ZCIT** (Zona de Convergência Intertropical) marcada com **B** (baixa pressão); nos trópicos, **A** (altas subtropicais); os **alísios** de nordeste e de sudeste soprando em direção ao Equador; ventos de oeste nas latitudes médias; frentes polares com B; e as **células de Hadley** indicadas na lateral.\n\nA pergunta: a imagem ilustra um agente natural caracterizado por quê?",
        "No Equador, o ar muito aquecido **sobe**, deixando a superfície com **baixa pressão** (B na ZCIT). Para lá convergem os alísios, vindos das altas pressões subtropicais. A figura mostra a **formação de baixa pressão na linha do Equador**. Resposta **B**.",
        {"A": "A figura mostra a circulação geral, não inversões sazonais de fluxos nas zonas temperadas (as monções, por exemplo, não estão representadas).",
         "C": "Áreas ciclonais (baixa pressão) recebem ar, mas a figura não mostra \"brisas geladas\" se expandindo.",
         "D": "As frentes polares aparecem nas altas latitudes dos dois hemisférios, sem movimento constante em direção ao Polo Sul.",
         "E": "Nas regiões **anticiclonais** (alta pressão) o ar **desce**, não sobe; o ar aquecido sobe nas baixas pressões."},
        "Ar **quente sobe** → baixa pressão (B, ciclonal). Ar **frio desce** → alta pressão (A, anticiclonal). No Equador: B.",
        [rec("k83", "correta", "Kuadro")],
        [cl(GEO, NAT, "Situação geral da atmosfera e classificação climática", "Circulação geral da atmosfera e ZCIT"),
         cl(GEO, NAT, "Situação geral da atmosfera e classificação climática", "Células de Hadley, alísios e centros de pressão")],
        "**Objetivo:** interpretar um esquema da circulação atmosférica global.\n\n**O que facilita:** as letras B sobre o Equador.\n\n**O que dificulta:** foi uma das questões mais difíceis da prova. A figura é carregada de informações, e E inverte a relação entre aquecimento e pressão, erro conceitual comum.\n\n**Dados do INEP:** habilidade H6 (interpretar diferentes representações gráficas e cartográficas dos espaços geográficos); dificílima (cerca de 751 pontos).",
        "Faça o experimento da vela ou do balão de ar quente para mostrar que o ar aquecido sobe. Depois, desenhe no quadro uma célula de Hadley e localize nela a ZCIT, os alísios e as altas subtropicais.",
        "A posição da ZCIT ao longo do ano define a estação chuvosa do Nordeste brasileiro e é monitorada para prever secas no semiárido.",
        recp("k83"),
        (u83,)),
    "84": mc(
        "Texto de F. Mendonça: nos anos 1960 e início dos 1970, os povos do **Sahel** (borda sul do Saara) sofreram com uma **seca acentuada**. Sem descartar as causas naturais, o texto destaca que o **aumento da população e de seus rebanhos** pressionou fortemente o **frágil ecossistema**, o que resultou na **expansão do deserto**.\n\nA pergunta: o problema socioambiental resultou da interação entre quais elementos?",
        "O texto junta dois lados: o **natural** (ecossistema frágil, seca, paisagem semiárida) e o **humano** (mais pessoas e rebanhos ocupando a região). A desertificação veio da interação entre **paisagem e ocupação territorial**. Resposta **C**.",
        {"A": "Não há referência a relevo nem a mineração.",
         "B": "Turismo não aparece no texto.",
         "D": "O texto não fala de preservação nem de mercado consumidor.",
         "E": "O problema não é industrial; é de pastoreio e ocupação em ambiente frágil."},
        "Desertificação = **meio frágil** + **pressão humana** (gado, desmatamento, ocupação).",
        [rec("k84", "correta", "Kuadro")],
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Desertificação no Sahel"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Pressão populacional e pastoreio em ecossistemas frágeis")],
        "**Objetivo:** reconhecer a desertificação como resultado de fatores naturais e humanos.\n\n**O que facilita:** o texto cita seca e aumento de rebanhos.\n\n**O que dificulta:** a resposta usa termos amplos (paisagem, ocupação territorial) que precisam ser associados aos elementos do texto.\n\n**Dados do INEP:** habilidade H26 (identificar em fontes diversas o processo de ocupação dos meios físicos e as relações da vida humana com a paisagem); dificuldade mediana (cerca de 610 pontos).",
        "Compare o Sahel com o semiárido brasileiro: mostre os núcleos de desertificação do Nordeste (Gilbués, Seridó, Cabrobó) e discuta medidas de combate (manejo do gado, cisternas, reflorestamento).",
        "A Grande Muralha Verde, projeto africano de reflorestar uma faixa do Sahel de costa a costa, segue em andamento, e o semiárido brasileiro registrou em 2023 a primeira área classificada como árida.",
        recp("k84"),
        (u84,)),
    "85": mc(
        "Trecho de **Peter Singer** (*Libertação animal*): queremos tratar da **tirania de animais humanos sobre animais não humanos**. Ela causa dor e sofrimento comparáveis aos de séculos de violência de brancos sobre negros, e combatê-la é tão importante quanto outras lutas morais e sociais.\n\nA pergunta: que corrente da ética contemporânea o trecho representa?",
        "Singer compara a discriminação dos animais com o racismo: assim como é injusto discriminar pela cor, seria injusto discriminar pela **espécie** (o que ele chama de **especismo**). A corrente que combate isso é o **antiespecismo**, que defende igual consideração dos interesses (como não sofrer) de todas as espécies sencientes. Resposta **C**.",
        {"A": "Singer não propõe uma visão \"superior\" da natureza; fala de igualdade de consideração entre espécies.",
         "B": "Bioética trata de dilemas da vida e da medicina; não é o nome da corrente que critica a discriminação por espécie.",
         "D": "O existencialismo (Sartre) trata da liberdade e da subjetividade humanas, não dos animais.",
         "E": "Singer não é relativista: afirma que a tirania sobre os animais é moralmente errada."},
        "Racismo = discriminar pela raça; **especismo** = discriminar pela espécie. Quem combate o especismo é **antiespecista**.",
        [rec("k85", "correta", "Kuadro")],
        [cl(FIL, FILC, "Ética e moral", "Peter Singer e o antiespecismo"),
         cl(FIL, FILC, "Filosofia contemporânea", "Ética animal e o argumento da analogia com o racismo")],
        "**Objetivo:** identificar uma corrente da ética contemporânea pelo argumento central.\n\n**O que facilita:** a comparação entre animais e humanos.\n\n**O que dificulta:** B (bioética) é um campo próximo e mais conhecido.\n\n**Dados do INEP:** habilidade H23 (analisar a importância dos valores éticos na estruturação política das sociedades); difícil (cerca de 684 pontos).",
        "Organize um debate: é justo usar animais em pesquisas, na alimentação, em rodeios? Cada grupo defende uma posição com argumentos éticos (utilitarismo de Singer, tradição cultural, direitos).",
        "A proibição de testes de cosméticos em animais no Brasil (resolução de 2023) e o crescimento do vegetarianismo trazem o tema de Singer ao cotidiano.",
        recp("k85"),
        (u85,)),
    "86": mc(
        "Diálogo de Daniel Defoe (1724), citado por E. P. Thompson. O **juiz** diz: \"Falei com o seu **senhor**\". **Edmund** responde: \"Não com o meu senhor, Vossa Excelência, **espero ser o meu próprio senhor**\". O juiz corrige: \"Com o seu **empregador**, o fabricante de roupas. Serve?\". Edmund: \"Sim, **qualquer coisa que não seja senhor**\".\n\nA pergunta: que alteração nas relações sociais na Inglaterra o diálogo registra?",
        "Edmund recusa a palavra **senhor** (de \"senhor e servo\", relação de dependência pessoal) e aceita **empregador** (relação contratual entre pessoas livres). O diálogo registra a **superação do caráter servil** nas relações de trabalho, com o avanço do trabalho assalariado. Resposta **B**.",
        {"A": "O diálogo não fala de condições de trabalho na fábrica.",
         "C": "Os conflitos hierárquicos não acabaram; a própria discussão sobre a palavra mostra tensão.",
         "D": "O trabalho livre e assalariado é ideal **burguês** em expansão, não em abrandamento.",
         "E": "O juiz continua sendo \"Vossa Excelência\"; as distinções sociais não desapareceram."},
        "A disputa é sobre **uma palavra**: senhor (servidão) x empregador (contrato). O que muda é o **tipo de relação**.",
        [rec("k86", "correta", "Kuadro")],
        [cl(HIS, EST, "Revolução Industrial", "Do senhor ao empregador: trabalho assalariado na Inglaterra do século XVIII"),
         cl(SOC, SOCC, "Trabalho e sociedade", "Fim da dependência servil e relações contratuais")],
        "**Objetivo:** reconhecer mudanças nas relações de trabalho pela linguagem de uma fonte.\n\n**O que facilita:** a recusa explícita de Edmund.\n\n**O que dificulta:** E exagera (desaparecimento das distinções) e C também; é preciso perceber que só a relação servil foi questionada.\n\n**Dados do INEP:** habilidade H1 (interpretar historicamente e/ou geograficamente fontes documentais acerca de aspectos da cultura); fácil (cerca de 595 pontos).",
        "Discuta palavras usadas hoje nas relações de trabalho (\"patrão\", \"colaborador\", \"parceiro\" em aplicativos). O que cada uma revela ou esconde sobre a relação?",
        "Plataformas de aplicativo chamam motoristas de \"parceiros\", e a Justiça discute se há ou não vínculo empregatício, mostrando que as palavras seguem em disputa.",
        recp("k86"),
        (u86,)),
    "87": mc(
        "Trecho da *Metafísica* de **Aristóteles**: a maior parte dos **primeiros filósofos** considerava como únicos princípios das coisas os de **natureza material**: aquilo de que todos os seres são constituídos, de onde são gerados e em que por fim se dissolvem; deve haver uma natureza (ou mais de uma) **de onde as outras coisas se engendram, continuando ela a mesma**.\n\nA pergunta: que preocupação dos pré-socráticos o texto salienta?",
        "Os pré-socráticos (Tales, Anaxímenes, Heráclito...) buscavam a ***arché***: o princípio que **permanece** enquanto as coisas **nascem, mudam e se dissolvem**. A preocupação era explicar a **mudança no ser** das coisas: a **mutação ontológica dos entes**. Resposta **A**.",
        {"B": "Estética e condutas não são o tema; os pré-socráticos investigavam a natureza (*physis*).",
         "C": "Ascese (disciplina espiritual) não aparece.",
         "D": "A sistematização crítica do conhecimento é preocupação de filósofos posteriores (como o próprio Aristóteles e, mais tarde, Kant).",
         "E": "O texto trata de princípios materiais, não de espiritualidade."},
        "Pré-socráticos = **physis** e **arché**: o que permanece por trás da mudança das coisas. \"Ontológico\" = relativo ao ser.",
        [rec("k87", "correta", "Kuadro")],
        [cl(FIL, FILC, "Filosofia antiga", "Pré-socráticos e a busca da arché"),
         cl(FIL, FILC, "Filosofia antiga", "Permanência e mudança no ser")],
        "**Objetivo:** reconhecer o problema central da filosofia pré-socrática.\n\n**O que facilita:** o texto fala de geração e dissolução.\n\n**O que dificulta:** o vocabulário das alternativas (ontológica, ascese, entes) é técnico; quem não conhece \"ontologia\" tende a descartar A.\n\n**Dados do INEP:** habilidade H1 (interpretar historicamente e/ou geograficamente fontes documentais acerca de aspectos da cultura); difícil (cerca de 708 pontos).",
        "Monte com a turma uma tabela dos pré-socráticos e suas *arché* (água, ar, fogo, átomos, números). Pergunte: e hoje, qual seria a \"arché\" da ciência?",
        "A física de partículas, com a busca por componentes fundamentais da matéria, continua de certo modo a pergunta dos pré-socráticos.",
        recp("k87"),
        (u87,)),
    "88": mc(
        "Artigos do **Código de Hamurabi**: **196º** se alguém arranca o olho de outro, terá o olho arrancado; **197º** se quebra o osso de outro, terá o osso quebrado; **198º** se arranca o olho de um **liberto**, pagará uma mina; **199º** se arranca o olho ou quebra o osso de um **escravo alheio**, pagará metade de seu preço.\n\nA pergunta: que característica desse código da Antiguidade Oriental o trecho explicita?",
        "Cada artigo define **qual foi o dano** (olho, osso) e **contra quem** (homem livre, liberto, escravo), e a pena muda conforme esses elementos. É a **caracterização do objeto do delito para definir a pena**. Resposta **B**.",
        {"A": "O trecho não discute direito natural nem vontade divina.",
         "C": "Não há participação da coletividade na criação das normas; o código é do rei.",
         "D": "As penas são fixas e detalhadas, o que **limita** o arbítrio dos juízes.",
         "E": "O trecho não trata de processo nem de direito de defesa."},
        "Compare os artigos: o que muda de um para outro? O **tipo de dano** e a **vítima**. E a pena acompanha.",
        [rec("k88", "correta", "Kuadro")],
        [cl(HIS, HISC, "Pré-história e Antiguidade oriental", "Código de Hamurabi: pena conforme o delito e a vítima"),
         cl(HIS, HISC, "Historiografia e fontes históricas", "Leitura de código legal antigo como fonte")],
        "**Objetivo:** identificar características de um código legal antigo.\n\n**O que facilita:** os artigos são curtos e comparáveis.\n\n**O que dificulta:** as alternativas usam linguagem jurídica abstrata.\n\n**Dados do INEP:** habilidade H12 (analisar o papel da justiça como instituição na organização das sociedades); fácil (cerca de 533 pontos).",
        "Peça que os alunos comparem o Código de Hamurabi com o Código Penal brasileiro: a pena depende de quem é a vítima? O que mudou com a ideia de igualdade perante a lei?",
        "O princípio de igualdade perante a lei, ausente no código antigo, é base das Constituições atuais; mesmo assim, estudos mostram penas diferentes para grupos sociais distintos no Brasil.",
        recp("k88"),
        (u88,)),
    "89": mc(
        "Trecho de *A República*, de **Platão**: os **verdadeiros filósofos**, tornados senhores da cidade, **desprezam as honras de hoje**, julgando-as indignas, e têm em alta conta a **retidão**; considerando a **justiça** muito importante, **põem-se a serviço dela** e assim administram a cidade.\n\nA pergunta: a perspectiva é aristocrática porque o poder é legitimado por quê?",
        "\"Aristocracia\", em grego, é o **governo dos melhores** (*aristoi*), e para Platão os melhores são os filósofos, que conhecem o Bem e praticam a justiça e a retidão. O poder é legitimado pela **prática da virtude**, não por riqueza, sangue ou votos. Resposta **A**.",
        {"B": "Platão não fala de acordo da elite; o filósofo governa por conhecer o Bem.",
         "C": "A decisão da maioria é o princípio da democracia, que Platão criticava.",
         "D": "Riqueza é a base da oligarquia, outro regime criticado por Platão.",
         "E": "Pertencimento de sangue é o sentido moderno de aristocracia (nobreza hereditária), não o platônico."},
        "Em Platão, **aristocracia** = governo dos **melhores em virtude** (os filósofos), não dos nobres de nascimento.",
        [rec("k89", "correta", "Kuadro")],
        [cl(FIL, FILC, "Filosofia antiga", "Platão e o filósofo-rei"),
         cl(FIL, FILC, "Filosofia política", "Virtude e justiça como fundamento do poder")],
        "**Objetivo:** compreender o sentido platônico de aristocracia.\n\n**O que facilita:** o texto fala em retidão e justiça.\n\n**O que dificulta:** E usa o sentido moderno de \"aristocracia\" (nobreza de sangue), que confunde quem não conhece a etimologia.\n\n**Dados do INEP:** habilidade H3 (associar as manifestações culturais do presente aos seus processos históricos); dificuldade mediana (cerca de 622 pontos).",
        "Apresente a alegoria da caverna e pergunte: por que o filósofo, que saiu da caverna, deveria governar? Depois, debata as críticas a essa ideia (quem decide quem é o \"melhor\"?).",
        "Debates sobre \"governo de técnicos\" (tecnocracia) versus decisões pelo voto popular retomam a tensão entre a proposta platônica e a democracia.",
        recp("k89"),
        (u89,)),
    "90": mc(
        "**Texto I** (BBC): nunca se soube tanto da vida e da aparência dos outros, graças às **imagens compartilhadas**. Uma comissão britânica constatou que **meninas de até cinco anos** já se preocupam com peso e aparência, e as **cirurgias plásticas** cresceram cerca de 20% desde 2008. **Texto II** (Guy Debord, *A sociedade do espetáculo*): a vida nas sociedades modernas se anuncia como **imensa acumulação de espetáculos**; **tudo o que era diretamente vivido se esvai na fumaça da representação**.\n\nA pergunta: o que os textos realçam sobre a centralidade das imagens?",
        "Os dois textos mostram a **imagem tomando o lugar da vida real**: a aparência nas fotos passa a valer mais que o vivido (Texto I), e \"o que era vivido se esvai na representação\" (Texto II). A experiência vira mercadoria de exibição: é a **fetichização da experiência vivida**. Resposta **B**.",
        {"A": "Os textos não falam de enfraquecimento de laços afetivos.",
         "C": "O aumento de cirurgias plásticas aparece, mas os textos não falam de monopólio de um mercado.",
         "D": "O problema é a **padronização** do corpo pela pressão das imagens, não a diferenciação de modelos.",
         "E": "Os textos não falam de personalização da intimidade; falam de substituição do vivido pela imagem."},
        "Debord: a **imagem** (espetáculo) vale mais que a **vivência**. \"Fetiche\" = valor exagerado dado a algo que passa a dominar as pessoas.",
        [rec("k90", "correta", "Kuadro")],
        [cl(SOC, SOCC, "Indústria cultural e meios de comunicação", "Sociedade do espetáculo (Debord) e redes sociais"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Pressão estética e imagem corporal na era digital")],
        "**Objetivo:** relacionar o conceito de sociedade do espetáculo à cultura das imagens nas redes.\n\n**O que facilita:** o Texto II é explícito (\"fumaça da representação\").\n\n**O que dificulta:** o termo \"fetichização\" é técnico; D atrai quem pensa só nos padrões corporais do Texto I.\n\n**Dados do INEP:** habilidade H4 (comparar pontos de vista expressos em diferentes fontes sobre determinado aspecto da cultura); difícil (cerca de 677 pontos).",
        "Peça que os alunos comparem uma foto de rede social com a cena real (bastidores). Discuta: por que a versão editada parece mais \"real\" que a vida?",
        "Filtros de beleza, a pressão estética sobre adolescentes e o aumento de procedimentos estéticos entre jovens estão entre as preocupações de pesquisas sobre redes sociais e saúde mental.",
        recp("k90"),
        (u90,)),
}

salvar(PROVA, F)
