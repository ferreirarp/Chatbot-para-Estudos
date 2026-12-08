#!/usr/bin/env python3
"""ENEM 2021, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 56 a 65."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_reaplicacao_D1_CD1"
GEO, HIS, SOC = "Geografia", "História", "Sociologia"
EST = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
REP = "Representação espacial"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
GEOC = "Geografia: conceitos e população (complemento)"
AGR = "Produção e transformação dos espaços agrários"
K = "https://old.kuadro.com.br/gabarito/enem%20ppl/2021/"


def kq(chave, caminho, desc):
    novo(chave, f"ENEM PPL 2021: {desc}, resolução comentada (Kuadro)", K + caminho, "comentario")
    return K + caminho


u56 = kq("k56", "geografia/enem-ppl-2021-a-enorme-fenda-que-pode-separar-o-ch/72441", "a fenda no Chifre da África")
u57 = kq("k57", "geografia/enem-ppl-2021-os-agrotxicos-esto-entre-os-principa/72442", "agrotóxicos e controle biológico")
u58 = kq("k58", "geografia/enem-ppl-2021-no-infogrfico-a-interferncia-antrpic/72443", "infográfico da interferência humana na natureza urbana")
u59 = kq("k59", "geografia/enem-ppl-2021-em-regies-antes-consideradas-perifri/72444", "agroindústria no Centro-Oeste")
u60 = kq("k60", "geografia/enem-ppl-2021-a-partir-da-dcada-de-1990-parte-sign/72445", "agricultura científica globalizada")
u61 = kq("k61", "historia/enem-ppl-2021-anncio-tu-s-a-luz-dos-historiadores-/72459", "o anúncio no século XIX")
u62 = kq("k62", "historia/enem-ppl-2021-alguns-escravos-morreram-em-consequn/72460", "violência do tráfico negreiro")
u63 = kq("k63", "historia/enem-ppl-2021-no-imprio-do-brasil-apesar-do-apego-/72461", "ideias liberais na formação do Estado imperial")
u64 = kq("k64", "geografia/enem-ppl-2021-o-google-earth-permite-obter-imagens/72463", "Google Earth e segurança nacional")
u65 = kq("k65", "geografia/enem-ppl-2021-uma-consequncia-socioeconmica-para-o/72464", "fuga de cérebros no Caribe")

F = {
    "56": mc(
        "Reportagem da BBC: **\"A enorme fenda que pode separar o Chifre da África do resto do continente\"**. No Quênia, a terra **começou a se abrir**; a rachadura no chão da casa de Eliud Njoroge não parou de crescer, e várias famílias foram retiradas.\n\nA pergunta: a que se deve o fenômeno?",
        "O leste da África está sobre o **Vale do Rift**, onde a **placa Africana está se separando** em duas (Núbia e Somali). Esse **movimento divergente de placas tectônicas** abre fendas na superfície e, em milhões de anos, pode separar o Chifre da África do continente. Resposta **A**.",
        {"B": "Fatores climáticos (chuva, temperatura) não abrem fendas que separam continentes; no máximo, chuvas fortes podem expor fendas já existentes.",
         "C": "Desmatamento causa erosão, não a separação de partes de um continente.",
         "D": "Intemperismo é o desgaste das rochas na superfície; atua lentamente e não abre fendas continentais.",
         "E": "Assoreamento é o acúmulo de sedimentos em rios e lagos, sem relação com rachaduras no terreno."},
        "\"Separar parte de um **continente**\" = processo da **estrutura interna da Terra**: tectônica de placas.",
        [rec("k56", "correta", "Kuadro")],
        [cl(GEO, NAT, "Estrutura interna da terra", "Tectônica de placas: o Rift do leste africano"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Riscos geológicos para populações")],
        "**Objetivo:** associar um fenômeno de superfície à dinâmica interna da Terra.\n\n**O que facilita:** o título fala em separar parte do continente.\n\n**O que dificulta:** quase nada; questão facílima.\n\n**Dados do INEP:** habilidade H27 (analisar de maneira crítica as interações da sociedade com o meio físico); facílima (cerca de 470 pontos).",
        "Mostre num mapa os limites de placas e o Vale do Rift. Compare com a separação entre América do Sul e África, que começou de forma parecida há cerca de 130 milhões de anos.",
        "Pesquisas sobre o Rift africano seguem medindo o afastamento das placas, e o Quênia aproveita o calor interno da região para gerar energia geotérmica.",
        recp("k56"),
        (u56,)),
    "57": mc(
        "Texto do IBGE: os **agrotóxicos** são instrumentos centrais do modelo agrícola brasileiro, voltado a ganhos de produtividade. Acumulam-se no **solo** e nos seres vivos, chegam às **águas** superficiais e subterrâneas, e o uso intensivo está ligado a **danos à saúde** de consumidores e trabalhadores, à contaminação de alimentos e à degradação ambiental.\n\nA pergunta: que ação pode atenuar esses problemas?",
        "Os problemas nascem do **uso intensivo de agrotóxicos**. A ação que ataca a causa é **reduzir esse uso**, e o **controle biológico** (usar inimigos naturais das pragas, como joaninhas, vespas e fungos) permite proteger lavouras com menos veneno. Resposta **C**.",
        {"A": "Energias limpas reduzem emissões, mas não mudam o uso de agrotóxicos.",
         "B": "Fiscalizar fontes de água ajuda a **detectar** a contaminação, mas não reduz o uso de agrotóxicos nem protege solo, trabalhadores e alimentos.",
         "D": "Cooperativas organizam produtores, mas podem continuar usando agrotóxicos.",
         "E": "Parques naturais protegem áreas de vegetação, não as lavouras onde os agrotóxicos são aplicados."},
        "Escolha a ação que ataca a **causa** do problema (o uso de agrotóxicos), não só uma consequência.",
        [rec("k57", "correta", "Kuadro")],
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Agrotóxicos e controle biológico de pragas"),
         cl(GEO, EST, AGR, "Modelo agrícola produtivista e seus impactos")],
        "**Objetivo:** propor intervenção coerente para um problema socioambiental.\n\n**O que facilita:** o controle biológico é a única alternativa que substitui o agrotóxico.\n\n**O que dificulta:** B parece adequada porque o texto fala de contaminação da água.\n\n**Dados do INEP:** habilidade H28 (relacionar o uso das tecnologias com os impactos socioambientais em diferentes contextos histórico-geográficos); fácil (cerca de 570 pontos).",
        "Integre com Biologia: mostre exemplos de controle biológico usados no Brasil (vespinhas contra a broca da cana, fungos contra cigarrinhas). Discuta vantagens e limites.",
        "O Brasil está entre os maiores consumidores de agrotóxicos do mundo; a Lei 14.785/2023 mudou as regras de registro desses produtos e reacendeu o debate, enquanto o uso de bioinsumos cresce no campo.",
        recp("k57"),
        (u57,)),
    "58": mc(
        "Infográfico (Sukopp) com um corte do terreno indo de **florestas** a **lixões e entulho**, **escavações**, **área de baixa densidade** e o **assentamento** urbano (com chaminés). Abaixo, faixas indicam os efeitos sobre: **clima** (ar poluído em toda a extensão; **ar aquecido**, menor umidade e menor circulação do ar na área urbana), **solos e água** (eutrofização, **solo impermeabilizado** na área urbana, lençol freático rebaixado), **relevo** (elevado, rebaixado, nivelado) e **vegetação** (plantada, danificada, destruída).\n\nA pergunta: no infográfico, como é marcada a interferência humana nos elementos da natureza?",
        "Na faixa do clima, o **\"ar aquecido\"** aparece justamente na área urbana e industrial (o assentamento com chaminés). É a **elevação da temperatura na área industrial**, a ilha de calor urbana. Resposta **A**.",
        {"B": "Na faixa do relevo, a área de florestas **não** tem alteração marcada; as mudanças começam nos lixões.",
         "C": "O ar poluído aparece em **toda** a extensão, sem concentração nos lixões; e o infográfico fala de lixões, não de aterro sanitário.",
         "D": "O solo impermeabilizado está marcado no assentamento (área densa), não na área pouco povoada.",
         "E": "Nenhuma vegetação é intocada: na floresta ela aparece como \"plantada\", e no resto como danificada ou destruída."},
        "Leia o infográfico como uma **tabela**: para cada alternativa, ache a faixa (clima, solo, relevo, vegetação) e veja **em qual trecho** o efeito aparece.",
        [rec("k58", "correta", "Kuadro")],
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Ilha de calor e impactos ambientais urbanos"),
         cl(GEO, NAT, "Situação geral da atmosfera e classificação climática", "Alterações do clima local pela urbanização")],
        "**Objetivo:** ler infográfico que cruza áreas de uso do solo e efeitos ambientais.\n\n**O que facilita:** \"ar aquecido\" está escrito na faixa do clima.\n\n**O que dificulta:** é preciso conferir em que trecho cada seta começa e termina; C e D usam efeitos que existem no infográfico, mas em lugares diferentes.\n\n**Dados do INEP:** habilidade H29 (reconhecer a função dos recursos naturais na produção do espaço geográfico, relacionando-os com as mudanças provocadas pelas ações humanas); difícil (cerca de 671 pontos).",
        "Peça que os alunos meçam (ou consultem dados de) temperatura em pontos diferentes da cidade (praça arborizada, avenida asfaltada) e comparem com o infográfico.",
        "Ondas de calor cada vez mais frequentes tornam as ilhas de calor urbanas um problema de saúde pública, e cidades investem em arborização e telhados verdes.",
        recp("k58"),
        (u58,)),
    "59": mc(
        "Texto de J. A. Bernardes sobre o **complexo da soja**: em regiões antes periféricas, como o **Centro-Oeste**, a técnica permitiu atividades com **alto nível de capital, tecnologia e organização**, gerando **descentralização seletiva**: o comando continua concentrado, mas a rede de atividades produtivas modernas se expande pelo território.\n\nA pergunta: que processo do espaço rural explica essa ocupação produtiva do Centro-Oeste?",
        "Capital, tecnologia, organização e soja apontam para o **agronegócio**: grandes propriedades mecanizadas ligadas a indústrias de insumos, processamento e exportação. É o **desenvolvimento do setor agroindustrial**. Resposta **E**.",
        {"A": "Sistemas extensivos usam pouca tecnologia e capital por área; o texto fala do oposto.",
         "B": "Cultivo itinerante (roça de toco) é prática tradicional de baixa tecnologia.",
         "C": "A expansão da soja no Cerrado não se deu por práticas ecológicas; ao contrário, causou grande desmatamento.",
         "D": "O agronegócio da soja no Centro-Oeste é baseado em grandes empresas, não no trabalho familiar."},
        "\"Alto nível de capital, tecnologia e organização\" + soja = **agronegócio/agroindústria**.",
        [rec("k59", "correta", "Kuadro")],
        [cl(GEO, EST, AGR, "Expansão da agroindústria da soja no Centro-Oeste"),
         cl(GEO, EST, "Diferentes formas de organização da produção", "Descentralização seletiva da produção moderna")],
        "**Objetivo:** reconhecer o agronegócio como motor da ocupação do Centro-Oeste.\n\n**O que facilita:** o título da obra citada (\"complexo da soja\").\n\n**O que dificulta:** A (sistemas extensivos) pode confundir quem associa \"grande área\" a \"extensivo\".\n\n**Dados do INEP:** habilidade H19 (reconhecer as transformações técnicas e tecnológicas que determinam as várias formas de uso e apropriação dos espaços rural e urbano); fácil (cerca de 554 pontos).",
        "Mostre a evolução da área de soja no mapa do Brasil desde 1970 e discuta com a turma: quem ganha e quem perde com essa expansão (produtores, povos do Cerrado, cidades do agronegócio)?",
        "O Brasil é o maior produtor e exportador de soja do mundo, e o avanço sobre o Cerrado e a região do Matopiba segue em debate.",
        recp("k59"),
        (u59,)),
    "60": mc(
        "Texto de S. Frederico: desde os anos 1990, parte da agricultura brasileira passou por grandes mudanças, com **novas tecnologias de informação**, **menor intervenção do Estado** e **maior poder das empresas mundiais** de insumos e comércio agrícola. É a **agricultura científica e globalizada**.\n\nA pergunta: que efeito essas transformações tiveram no campo brasileiro?",
        "Uma agricultura guiada por empresas globais e pela tecnologia se especializa nas culturas mais lucrativas para exportação (soja, milho, cana, algodão), em grandes áreas. O efeito é o **fortalecimento de atividades monocultoras**. Resposta **E**.",
        {"A": "O modelo descrito usa intensamente insumos químicos; o cultivo orgânico não passou a predominar.",
         "B": "O modelo exportador foi **reforçado**, não superado: o Brasil se tornou grande exportador de commodities.",
         "C": "A agricultura científica substitui saberes tradicionais por pacotes tecnológicos; não os valoriza.",
         "D": "Os conflitos no campo não diminuíram com a expansão do agronegócio."},
        "\"Empresas mundiais de insumos e comércio\" = produção para o **mercado externo** em larga escala = **monocultura**.",
        [rec("k60", "correta", "Kuadro")],
        [cl(GEO, EST, AGR, "Agricultura científica globalizada e monocultura"),
         cl(GEO, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Papel das corporações globais no campo")],
        "**Objetivo:** reconhecer efeitos da modernização globalizada da agricultura.\n\n**O que facilita:** o vínculo entre globalização e commodities é bem conhecido.\n\n**O que dificulta:** B pode atrair quem acha que \"globalização\" significa diversificar a economia.\n\n**Dados do INEP:** habilidade H19 (reconhecer as transformações técnicas e tecnológicas que determinam as várias formas de uso e apropriação dos espaços rural e urbano); dificuldade mediana (cerca de 638 pontos).",
        "Compare a lista dos principais produtos de exportação do Brasil em 1990 e hoje. Discuta a diferença entre agricultura familiar (alimentos do mercado interno) e agronegócio (commodities).",
        "Agricultura de precisão com drones, satélites e inteligência artificial amplia a \"agricultura científica\", enquanto o debate sobre concentração de terras e uso de agrotóxicos continua.",
        recp("k60"),
        (u60,)),
    "61": mc(
        "Trecho do *Novo Correio das Modas* (1854): \"Ó anúncio! Tu és a luz dos historiadores futuros. O anúncio é hoje em dia **o rei das opiniões**. O anúncio **faz uma reputação**. Um homem que não materializou seu nome num anúncio não é digno de figurar na lista de eleitores [...]. O anúncio, esse **agente do industrialismo**, triunfa até onde outrora reinava a inspiração.\"\n\nA pergunta: ao tratar da importância do anúncio no século XIX, o que o texto destaca?",
        "O texto mostra o anúncio formando opiniões, criando reputações, decidindo quem é \"digno\" socialmente, e o chama de \"agente do industrialismo\". Ou seja, a **publicidade ganhava papel crescente como agente de transformação social** numa sociedade que se industrializava. Resposta **B**.",
        {"A": "O texto não fala de estilo literário (realismo) nem de escrita rebuscada.",
         "C": "O anúncio não aparece como instrumento político de manutenção da ordem, e sim como força que muda valores.",
         "D": "O texto não fala de padronização de valores éticos da elite.",
         "E": "O texto não trata de vender bens necessários; destaca o poder do anúncio sobre reputação e opinião."},
        "Repare nos verbos e títulos dados ao anúncio: \"rei das opiniões\", \"faz uma reputação\", \"agente do industrialismo\". É **poder social**.",
        [rec("k61", "correta", "Kuadro")],
        [cl(HIS, HISC, "Brasil Império", "Imprensa e publicidade no Segundo Reinado"),
         cl(SOC, SOCC, "Indústria cultural e meios de comunicação", "A publicidade como agente de transformação social")],
        "**Objetivo:** interpretar fonte histórica sobre a publicidade no século XIX.\n\n**O que facilita:** a expressão \"agente do industrialismo\".\n\n**O que dificulta:** E parece natural para quem pensa em propaganda hoje (vender produtos), mas o texto fala de reputação e opinião.\n\n**Dados do INEP:** habilidade H21 (identificar o papel dos meios de comunicação na construção da vida social); fácil (cerca de 591 pontos).",
        "Compare o texto de 1854 com o papel dos influenciadores digitais hoje: quem não aparece nas redes \"não existe\"? Peça que os alunos reescrevam o texto trocando \"anúncio\" por \"rede social\".",
        "O poder de influenciadores e da publicidade nas redes sociais levou à criação de regras sobre publicidade infantil e sobre a identificação de conteúdo pago.",
        recp("k61"),
        (u61,)),
    "62": mc(
        "Texto de Robert Conrad (*Tumbeiros*): escravizados morriam pela **violência da captura na África**, nas **jornadas até os portos** do Atlântico e do Índico, na **espera pelo embarque**, mais ainda **no mar**, nos mercados brasileiros e durante o **ajustamento ao sistema escravista** no Brasil.\n\nA pergunta: de que derivam essas formas de violência ligadas ao tráfico negreiro no Brasil colonial?",
        "O tráfico de africanos fazia parte do **expansionismo ultramarino** europeu: Portugal montou rotas e entrepostos na África, levou cativos através do oceano e usou seu trabalho nas colônias americanas. A intensificação dessa expansão e do comércio atlântico gerou toda a cadeia de violência descrita. Resposta **A**.",
        {"B": "O texto trata de africanos escravizados; a exploração do trabalho indígena é outro tema.",
         "C": "Os jesuítas não foram suprimidos nesse contexto como causa do tráfico; e o tráfico não dependia disso.",
         "D": "O tráfico se baseava justamente em contratos comerciais; não houve extinção deles.",
         "E": "O tráfico cresceu com a expansão da economia colonial, não com uma contração ibérica."},
        "A cadeia de violência começa na África e passa pelo **oceano**: pense no projeto que ligou três continentes, a **expansão marítima europeia**.",
        [rec("k62", "correta", "Kuadro")],
        [cl(HIS, DIV, "História cultural dos povos africanos", "Tráfico atlântico de escravizados e suas violências"),
         cl(HIS, HISC, "Brasil Colônia", "Expansão ultramarina e escravidão africana")],
        "**Objetivo:** relacionar o tráfico negreiro ao expansionismo europeu.\n\n**O que facilita:** os outros distratores não têm base no texto.\n\n**O que dificulta:** é preciso fazer a ligação com o contexto (Grandes Navegações), que o texto não cita.\n\n**Dados do INEP:** habilidade H11 (identificar registros de práticas de grupos sociais no tempo e no espaço); fácil (cerca de 568 pontos).",
        "Use o banco de dados Slave Voyages para mostrar o número de africanos trazidos ao Brasil e a mortalidade nas viagens. Discuta o significado da palavra \"tumbeiro\".",
        "O Cais do Valongo, no Rio de Janeiro, principal porto de desembarque de africanos escravizados nas Américas, é Patrimônio Mundial da UNESCO desde 2017.",
        recp("k62"),
        (u62,)),
    "63": mc(
        "Texto de Lúcia Bastos Neves: no **Império do Brasil**, apesar do apego a ideias do Antigo Regime, novas ideias e práticas políticas **converteram a Coroa em Estado**, levaram a política dos palácios para a **praça pública**, obrigaram o império a ser regido por uma **Constituição** (ainda que outorgada) e por uma **divisão de poderes** que respeitasse a participação dos **cidadãos**.\n\nA pergunta: que princípios prevaleceram na formação do Estado brasileiro, segundo o texto?",
        "Constituição, divisão de poderes, cidadania, política pública em vez de palaciana: são ideias do **Iluminismo** e do liberalismo político (Locke, Montesquieu, Rousseau). Resposta **A**.",
        {"B": "O Império foi **centralizado** (províncias com pouca autonomia); o federalismo só se imporia com a República.",
         "C": "O Brasil se manteve monarquia; os princípios republicanos não prevaleceram.",
         "D": "O voto era censitário e restrito; não havia princípios democráticos plenos.",
         "E": "O Estado imperial manteve a escravidão até 1888; o abolicionismo não orientou sua formação."},
        "**Constituição + divisão de poderes + cidadão** = vocabulário do **Iluminismo** (Montesquieu: três poderes).",
        [rec("k63", "correta", "Kuadro")],
        [cl(HIS, ORG, "Grupos sociais em conflito no Brasil imperial e a construção da nação", "Ideias iluministas e liberais na formação do Estado imperial"),
         cl(HIS, HISC, "Brasil Império", "Constituição de 1824 e divisão de poderes")],
        "**Objetivo:** identificar a matriz ideológica das instituições do Império.\n\n**O que facilita:** as palavras Constituição e divisão de poderes.\n\n**O que dificulta:** D (democráticos) atrai quem associa Constituição a democracia; mas o voto era censitário e havia o Poder Moderador.\n\n**Dados do INEP:** habilidade H24 (relacionar cidadania e democracia na organização das sociedades); difícil (cerca de 718 pontos).",
        "Compare a Constituição de 1824 com as ideias de Montesquieu: quantos poderes ela criou? O que era o Poder Moderador? Discuta a mistura de liberalismo e Antigo Regime.",
        "A Constituição de 1824 completou 200 anos em 2024, data lembrada em debates sobre as origens das instituições brasileiras.",
        recp("k63"),
        (u63,)),
    "64": mc(
        "Reportagem do *Estadão*: o **Google Earth** permite ver imagens aéreas detalhadas, de terraços de casas à falha de San Andreas. A Organização Australiana para a Ciência Nuclear pediu ao Google que **censurasse as imagens** de suas instalações, como já foi feito com a **Casa Branca**; o diretor disse se preocupar com até onde essa tecnologia pode ir.\n\nA pergunta: por que alguns países restringem o acesso a essas informações?",
        "Imagens detalhadas de instalações nucleares, sedes de governo e bases militares podem ser usadas para planejar **ataques**. Os países restringem essas imagens porque **temem ficar expostos a potenciais inimigos**, com seus pontos militares e civis à mostra. Resposta **D**.",
        {"A": "O texto não fala de bases de dados patenteadas nem de direitos econômicos de empresas.",
         "B": "A preocupação citada é com a segurança de instalações, não com a exploração de riquezas por multinacionais.",
         "C": "Não há referência a dados econômicos ou negociações aduaneiras.",
         "E": "A instalação nuclear australiana é citada, mas a preocupação é de segurança física, e a Casa Branca (não nuclear) mostra que o motivo é mais amplo; o texto não fala de sanções da ONU."},
        "Casa Branca + instalação nuclear: o que eles têm em comum? São **alvos estratégicos**. Pense em segurança.",
        [rec("k64", "correta", "Kuadro")],
        [cl(GEO, REP, "Projeções cartográficas", "Imagens de satélite, geotecnologias e segurança nacional"),
         cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Geopolítica da informação geográfica")],
        "**Objetivo:** relacionar geotecnologias a questões de segurança e soberania.\n\n**O que facilita:** os exemplos (Casa Branca, instalação nuclear).\n\n**O que dificulta:** E usa a palavra \"nuclear\", que aparece no texto.\n\n**Dados do INEP:** habilidade H16 (identificar registros sobre o papel das técnicas e tecnologias na organização do trabalho e/ou da vida social); facílima (cerca de 495 pontos).",
        "Abra o Google Earth na sala e mostre áreas borradas (bases militares). Discuta: quais informações sobre a escola ou a cidade deveriam ser públicas e quais não?",
        "Imagens de satélite abertas e drones foram decisivas em guerras recentes (como na Ucrânia), mostrando como a informação geográfica virou arma.",
        recp("k64"),
        (u64,)),
    "65": mc(
        "Gráfico **\"Porcentagem de formados que trabalham fora do país de origem\"**: **Guiana 89%**, **Granada 85,1%**, **Jamaica 85,1%**, **Haiti 83,6%**.\n\nA pergunta: que consequência socioeconômica essa situação traz para esses países?",
        "O gráfico mostra a **fuga de cérebros**: a maior parte das pessoas com curso superior emigra. O país investe na formação e perde justamente quem poderia pesquisar, inovar e dirigir empresas e serviços. A consequência é a **restrição do avanço tecnológico**. Resposta **E**.",
        {"A": "A saída de profissionais qualificados não reduz o emprego informal no país de origem.",
         "B": "A emigração costuma **trazer** divisas, pelas remessas dos emigrantes às famílias; não causa evasão.",
         "C": "Sem mão de obra qualificada, os custos tendem a **subir** (é preciso importar serviços e técnicos), não a cair.",
         "D": "A saída dos mais escolarizados tende a manter as desigualdades, não a flexibilizar a estrutura social."},
        "**Fuga de cérebros** = saída de profissionais qualificados. Pense no que o país perde: conhecimento, pesquisa, inovação.",
        [rec("k65", "correta", "Kuadro")],
        [cl(GEO, GEOC, "População e demografia", "Fuga de cérebros em países caribenhos"),
         cl(GEO, ORG, "Políticas de colonização, migração, imigração e emigração no Brasil nos séculos XIX e XX", "Emigração qualificada e desenvolvimento")],
        "**Objetivo:** interpretar dados de emigração qualificada e suas consequências.\n\n**O que facilita:** os percentuais muito altos chamam atenção.\n\n**O que dificulta:** B parece lógica (\"dinheiro saindo\"), mas as remessas fazem o efeito contrário.\n\n**Dados do INEP:** habilidade H17 (analisar fatores que explicam o impacto das novas tecnologias no processo de territorialização da produção); dificuldade mediana (cerca de 607 pontos).",
        "Pergunte se alguém conhece brasileiros formados que foram trabalhar no exterior e por quê. Discuta políticas para atrair de volta pesquisadores.",
        "A saída de pesquisadores e profissionais de saúde brasileiros para o exterior, tema conhecido como \"fuga de cérebros\", voltou ao noticiário com cortes em bolsas de pesquisa.",
        recp("k65"),
        (u65,)),
}

salvar(PROVA, F)
