#!/usr/bin/env python3
"""ENEM 2009, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 71 a 80 (Ciências Humanas).
Modelo de Humanas do lote 5 (tópicos com topico("CH", ...)); 2009 não tem habilidade do INEP no banco.
Figuras vistas antes de escrever: Q73 (mapa do PIB por habitante em 2004), Q77 (mapa das vítimas de conflitos no
campo, 1985-1996, CPT) e Q78 (gráfico da área ocupada pelos imóveis rurais por região)."""
from base import cl, mc, salvar
from r2009reg_D1_comum import GEO, HIS, PROVA, SOC, fontes, prof, recs, recsp, registrar, topico

# Endereços tirados do índice da prova no Descomplica (aberto por curl em 01/01/2027) e páginas abertas uma a uma: a
# frase "A resposta correta da questão N ... é a alternativa X" confere com o gabarito do banco nas 10 questões.
for _k, _f in (("71", "alem-dos-inumeros-eletrodomesticos-e-bens-eletronicos-o-automovel-produzido-pela-industria-fordista/"),
               ("72", "populacoes-inteiras-nas-cidades-e-na-zona-rural-dispoem-da-parafernalia-digital-global-como-fonte/"),
               ("73", "a-partir-do-mapa-apresentado-e-possivel-inferir-que-nas-ultimas-decadas-do-seculo-xx-registraram/"),
               ("74", "no-periodo-750-338-c-grecia-antiga-era-composta-por-cidades-estado-como-por-exemplo-atenas/"),
               ("75", "o-movimento-migratorio-no-brasil-e-significativo-principalmente-em-funcao-do-volume-de-pessoas-que/"),
               ("76", "apesar-do-aumento-da-producao-no-campo-e-da-integracao-entre-a-industria-e-a-agricultura/"),
               ("77", "a-luta-pela-terra-no-brasil-e-marcada-por-diversos-aspectos-que-chamam-a-atencao/"),
               ("78", "o-grafico-mostra-o-percentual-de-areas-ocupadas-segundo-o-tipo-de-propriedade-rural-no-brasil/"),
               ("79", "entre-2004-e-2008-pelo-menos-8-mil-brasileiros-foram-libertados-de-fazendas-onde-trabalhavam-como-s/"),
               ("80", "o-homem-construiu-sua-historia-por-meio-do-constante-processo-de-ocupacao-e-transformacao-do-espaco/")):
    registrar(_k, _f)

# Conteúdos de Ciências Humanas (exatamente como em data/enem/taxonomia.json)
CHIS = "História: períodos e historiografia (complemento)"
PROD = "Características e transformações das estruturas produtivas"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
SOCIO = "Sociologia: conceitos e temas (complemento)"
GPOP = "Geografia: conceitos e população (complemento)"

# Fontes das atualidades com data, número ou nome de programa (vistas em resultado de busca, 01/01/2027)
F_UPANO = "https://archaeology.org/news/2024/01/16/240116-amazonia-city-network/"
F_FOME = "https://www.fao.org/brasil/news/detail/Brasil-voltou-a-sair-do-Mapa-da-Fome/pt"
F_CARAJAS = "https://www.amnesty.org/en/latest/news/2016/04/the-eldorado-dos-carajas-massacre-20-years-of-impunity-and-violence-in-brazil/"
F_LISTA = "https://agenciabrasil.ebc.com.br/direitos-humanos/noticia/2025-10/lista-suja-do-trabalho-escravo-e-atualizada-e-tem-159-empregadores"
F_MATOPIBA = "https://jornal.usp.br/?p=931718"
F_OLEO = "https://exame.com/brasil/como-oleo-no-nordeste-se-transformou-em-desastre-ambiental-inedito-no-pais/"


def TH(prefixo):
    return topico("CH", prefixo)


F = {
    "71": mc(
        "Texto da urbanista Ermínia Maricato: além dos eletrodomésticos e eletrônicos, o automóvel produzido pela indústria fordista mudou, a partir dos anos 1950, o modo de vida dos consumidores, a habitação e as cidades; com a massificação do consumo, mudaram radicalmente os valores, a cultura e todo o ambiente construído.\n\nA pergunta: uma consequência das inovações tecnológicas das últimas décadas foi o surgimento das chamadas cidades globais. Como elas se caracterizam?",
        "As **cidades globais** (como Nova York, Londres, Tóquio e, num nível menor, São Paulo) concentram sedes de grandes empresas, bancos, bolsas de valores e serviços avançados, e comandam fluxos de capital e de informação em escala mundial. Elas foram **diretamente impactadas pela internacionalização da economia** (a globalização), acelerada a partir do fim dos anos 1970 com as novas tecnologias de comunicação. Resposta **D**.",
        {"A": "As cidades globais têm níveis de influência diferentes: há uma hierarquia entre elas.",
         "B": "As cidades globais costumam ter forte desigualdade e segregação, e não laços mais fortes de solidariedade.",
         "C": "Nas cidades globais, a polarização social e a segregação urbana tendem a aumentar, e não a diminuir.",
         "E": "As cidades globais estão ligadas à globalização econômica do fim do século XX, e não à colonização do século XIX."},
        "O que aconteceu com a economia mundial a partir dos anos 1970 e 1980 que fez algumas cidades comandarem fluxos de todo o planeta?",
        recs("71"),
        [cl(GEO, PROD, TH("A globalização e as novas tecnologias"), "Cidades globais e internacionalização da economia"),
         cl(GEO, ORG, TH("Vida urbana"), "Transformações urbanas e consumo de massa")],
        prof("71",
             "caracterizar as cidades globais como resultado da internacionalização da economia.",
             "A, B e C trazem afirmações idealizadas sobre as cidades globais, contrárias ao que se estuda sobre desigualdade urbana.",
             "o texto-base fala do fordismo e do automóvel, e a pergunta muda de foco para as cidades globais, o que exige conhecimento prévio."),
        "Peça que os alunos listem o que a cidade de São Paulo concentra (sedes de empresas, bolsa, aeroportos internacionais) e discutam se ela pode ser considerada uma cidade global.",
        "O trabalho remoto e os serviços digitais mudaram a procura por escritórios nos centros das grandes cidades, e várias prefeituras discutem transformar prédios comerciais vazios em moradias.",
        recsp("71"),
        fontes("71")),
    "72": mc(
        "Texto de Brigagão e Rodrigues: populações inteiras, nas cidades e no campo, usam a \"parafernália digital global\" como fonte de educação e cultura. A convivência dessa cultura eletrônica com as formas tradicionais e orais é um desafio: o contato com valores de outras sociedades pode inspirar apreço, mas também distorções e ressentimentos. Além da educação letrada tradicional, é preciso criar estratégias de \"alfabetização eletrônica\". Um novo modelo de educação.\n\nA pergunta: com base no texto, o que se depreende sobre os impactos culturais da difusão das tecnologias de informação?",
        "O texto diz duas coisas: as tecnologias de informação chegam às cidades e ao campo e **põem em contato culturas diferentes**; e, por isso, é preciso **repensar a educação**, criando uma \"alfabetização eletrônica\" ao lado da educação tradicional. Resposta **A**.",
        {"B": "O texto diz que o contato com outras culturas pode gerar distorções e ressentimentos, mas não fala de um grupo que se apropria de valores alheios para benefício próprio.",
         "C": "O texto não diz que as formas tradicionais de educação ficam obsoletas; diz que a cultura tradicional ainda é necessária.",
         "D": "O texto diz o contrário: as populações usam essas tecnologias como fonte de educação e cultura.",
         "E": "O texto afirma que a tecnologia chega também à zona rural e participa da sua formação cultural."},
        "Procure no texto as duas ideias principais: o que a tecnologia provoca e o que ela exige da educação.",
        recs("72"),
        [cl(SOC, SOCIO, TH("Indústria cultural"), "Tecnologias de informação e contato entre culturas"),
         cl(GEO, PROD, TH("A globalização e as novas tecnologias"), "Globalização e educação")],
        prof("72",
             "interpretar o texto sobre os impactos culturais das tecnologias de informação e a necessidade de repensar a educação.",
             "a alternativa A retoma quase literalmente as duas ideias centrais do texto.",
             "B e C deformam partes do texto (ressentimentos, cultura tradicional), e o aluno precisa comparar com atenção."),
        "Peça que os alunos discutam como aprendem fora da escola (vídeos, redes sociais, jogos) e o que a escola deveria ensinar para que usem essas fontes com senso crítico.",
        "A desinformação espalhada pelas redes sociais levou escolas e governos a incluir a educação midiática, que ensina a checar fontes e a reconhecer conteúdo falso, nos currículos.",
        recsp("72"),
        fontes("72")),
    "73": mc(
        "Mapa do Brasil com o PIB por habitante de cada estado em 2004, em cinco faixas de valor (de cerca de 4 000 a 13 000), com a média nacional marcada em 9 730.\n\nA pergunta: nas últimas décadas do século XX, a distribuição das atividades econômicas e da população no território mudou, com reflexos no PIB por habitante. O que é correto afirmar?",
        "Nas últimas décadas do século XX, a **fronteira econômica avançou sobre o Norte e o Centro-Oeste**: expansão da agropecuária (soja, gado), mineração, instalação de indústrias (como na Zona Franca de Manaus) e crescimento do comércio e dos serviços nas novas cidades. Esse avanço introduziu **novas atividades nos setores primário, secundário e terciário**. Resposta **D**.",
        {"A": "O próprio mapa mostra grandes diferenças de PIB por habitante entre os estados: as desigualdades regionais não desapareceram.",
         "B": "As migrações para o Norte e o Centro-Oeste acompanharam o crescimento econômico dessas regiões; não foram a causa de prejuízo ao seu desenvolvimento.",
         "C": "Houve alguma desconcentração industrial, mas o Sudeste continuou sendo a região com o maior PIB industrial.",
         "E": "O Nordeste também cresceu e recebeu indústrias; não viveu uma retração econômica contrária ao restante do país."},
        "O mapa mostra que as desigualdades acabaram? Que regiões passaram por grandes mudanças econômicas nas últimas décadas?",
        recs("73"),
        [cl(GEO, PROD, TH("Produção e transformação dos espaços agrários"), "Expansão da fronteira agrícola no Centro-Oeste e no Norte"),
         cl(GEO, PROD, TH("A industrialização brasileira"), "Desconcentração industrial e desigualdades regionais")],
        prof("73",
             "relacionar o avanço da fronteira econômica no Norte e no Centro-Oeste à diversificação das atividades econômicas.",
             "o mapa, com faixas muito diferentes de PIB por habitante, descarta de imediato a alternativa A.",
             "C exige saber que a desconcentração industrial não tirou do Sudeste a liderança; o mapa não traz o PIB industrial."),
        "Peça que os alunos comparem o mapa de 2004 com dados mais recentes do IBGE sobre o PIB dos estados e discutam quais regiões ganharam ou perderam participação.",
        "O avanço do agronegócio no Centro-Oeste e no chamado Matopiba, região de cerrado entre Maranhão, Tocantins, Piauí e Bahia, continua mudando a economia e a paisagem dessas áreas.",
        recsp("73"),
        fontes("73") + (F_MATOPIBA,)),
    "74": mc(
        "Dois textos. 1) Entre 750 e 338 a.C., a Grécia antiga era formada por cidades-Estado, como Atenas, Esparta e Tebas, independentes umas das outras, mas com traços culturais comuns, como a língua grega; Delfos era um centro religioso frequentado por habitantes de todas elas. 2) Entre 1200 e 1600 d.C., na região onde hoje está o Parque Nacional do Xingu, havia quinze cidades cercadas por muros de madeira, com até 2 500 habitantes cada, ligadas por estradas a centros cerimoniais com grandes praças e cercadas por roças, pomares e tanques para criar tartarugas; aparentemente, epidemias dizimaram boa parte da população.\n\nA pergunta: apesar das diferenças, em que as duas civilizações se parecem?",
        "Os dois textos descrevem **várias cidades independentes entre si**, mas ligadas por elementos comuns (na Grécia, a língua e o santuário de Delfos; no Xingu, as estradas e os centros cerimoniais). A semelhança é que **as duas civilizações tinham cidades autônomas**. Resposta **C**.",
        {"A": "Só o texto sobre o Xingu fala em epidemias; o texto sobre a Grécia não trata disso.",
         "B": "O texto não diz que o Xingu desenvolveu a democracia; e a democracia grega é associada a Atenas, e não a Tebas.",
         "D": "O texto não informa a língua falada nas cidades do Xingu.",
         "E": "O texto não fala de arte nem de filosofia em nenhuma das duas civilizações."},
        "O que o texto diz sobre a relação entre Atenas, Esparta e Tebas? Algo parecido aparece na descrição do Xingu?",
        recs("74"),
        [cl(HIS, CHIS, TH("Grécia e Roma"), "As cidades-Estado gregas"),
         cl(HIS, DIV, TH("História dos povos indígenas"), "Sociedades complexas da Amazônia antes da colonização")],
        prof("74",
             "comparar as cidades-Estado gregas e as cidades pré-coloniais do Xingu quanto à autonomia política.",
             "a palavra \"independentes\" no primeiro texto e a descrição de várias cidades no segundo levam à alternativa C.",
             "as alternativas erradas atribuem aos dois povos informações que só um dos textos traz, ou nenhum, e o aluno precisa conferir cada uma."),
        "Use o texto do Xingu para discutir com a turma a ideia de que a Amazônia era um \"vazio\" antes da chegada dos europeus e o que a arqueologia tem mostrado sobre isso.",
        "Em 2024, pesquisadores publicaram na revista *Science* a descoberta, feita com imagens de laser (lidar), de uma rede de cidades antigas ligadas por estradas no vale do Upano, na Amazônia equatoriana.",
        recsp("74"),
        fontes("74") + (F_UPANO,)),
    "75": mc(
        "Texto com dados do IBGE sobre migração: nos anos 1980, muitos nordestinos foram para o Sudeste, e o fluxo cresceu 7,6% nos anos 1990. Entre os nordestinos que chegam ao Sudeste, 48,6% fazem trabalhos manuais não qualificados, 18,5% são trabalhadores manuais qualificados e 13,5% estão em áreas que não exigem formação profissional. Esses migrantes têm condição de vida e escolaridade acima das de seus conterrâneos e abaixo das dos moradores estáveis do Sudeste.\n\nA pergunta: com base no texto, o que se depreende?",
        "A chegada de um grande número de migrantes, muitos com trabalho pouco qualificado e baixa renda, às grandes cidades do Sudeste aumenta a população urbana mais depressa do que a oferta de moradia, transporte e serviços. Isso contribui para o **inchaço urbano**: crescimento de favelas e periferias, desemprego e subemprego. Resposta **C**.",
        {"A": "O texto não fala de ações de governo que tenham desencadeado a migração.",
         "B": "O texto não fala de programas dos governos estaduais para qualificar os migrantes.",
         "D": "Os dados mostram que a maioria dos migrantes faz trabalhos manuais não qualificados, em geral mal pagos; não houve valorização do trabalho manual.",
         "E": "O texto não apresenta a falta de qualificação como positiva; ela costuma significar salários baixos e empregos instáveis."},
        "Se muitas pessoas chegam às grandes cidades com empregos de baixa renda, o que acontece com a moradia e os serviços urbanos?",
        recs("75"),
        [cl(GEO, GPOP, TH("População e demografia"), "Migração Nordeste-Sudeste"),
         cl(GEO, ORG, TH("Vida urbana"), "Inchaço urbano")],
        prof("75",
             "relacionar a migração Nordeste-Sudeste e as condições de trabalho dos migrantes ao inchaço urbano.",
             "as alternativas A, B e E trazem informações que o texto não apresenta.",
             "C exige conhecer o conceito de inchaço urbano, que não aparece no texto; D distorce os dados sobre o trabalho manual."),
        "Peça que os alunos entrevistem familiares ou vizinhos que migraram de outra região e comparem os motivos da mudança com os dados do texto.",
        "Nas últimas décadas, o IBGE registrou também a migração de retorno: parte dos nordestinos que viviam no Sudeste voltou para os seus estados de origem.",
        recsp("75"),
        fontes("75")),
    "76": mc(
        "Apesar do aumento da produção no campo e da integração entre indústria e agricultura, parte da população da América do Sul ainda sofre com a subalimentação, o que gera conflitos pela posse da terra, que muitas vezes chegam a provocar mortes.\n\nA pergunta: qual é um dos fatores que explicam a subalimentação na América do Sul?",
        "Em vários países da América do Sul, grande parte das terras está nas mãos de poucos proprietários, muitas vezes em **latifúndios improdutivos** ou voltados à exportação. Essa **estrutura agrária concentrada**, herdada da colonização, deixa muitas famílias sem terra para plantar e sem renda para comprar alimentos. Resposta **C**.",
        {"A": "A agricultura sul-americana é muito inserida no comércio mundial: países como Brasil e Argentina estão entre os grandes exportadores de alimentos.",
         "B": "Não falta mão de obra no campo: a mecanização e a concentração de terras expulsaram trabalhadores rurais.",
         "D": "Os conflitos no campo são consequência da concentração de terras, e não a causa da baixa produção; a produção agrícola cresceu.",
         "E": "A agricultura mecanizada está voltada em grande parte à exportação; e a mecanização não causa subalimentação por abastecer o mercado interno."},
        "O texto diz que a produção aumentou, mas a fome continua. Então o problema é produzir pouco ou como a terra e a renda estão distribuídas?",
        recs("76"),
        [cl(GEO, PROD, TH("Produção e transformação dos espaços agrários"), "Concentração fundiária e fome na América do Sul")],
        prof("76",
             "relacionar a subalimentação na América do Sul à estrutura agrária concentrada.",
             "o texto já informa que a produção cresceu, o que descarta explicações ligadas à falta de produção ou de trabalhadores.",
             "D inverte causa e consequência, e exige que o aluno perceba que os conflitos resultam da disputa pela terra."),
        "Peça que os alunos comparem a produção de alimentos e o número de pessoas com fome num país da região e discutam por que os dois dados podem crescer ao mesmo tempo.",
        "Em julho de 2025, um relatório da FAO, agência da ONU para a alimentação, mostrou que o Brasil voltou a sair do Mapa da Fome.",
        recsp("76"),
        fontes("76") + (F_FOME,)),
    "77": mc(
        "A luta pela terra no Brasil tem aspectos positivos (a persistência dos movimentos camponeses) e negativos (a violência). Os movimentos pela reforma agrária se articularam sobretudo entre 1985 e 1996. Um mapa da Comissão Pastoral da Terra mostra, por círculos de tamanho proporcional, o número de pessoas assassinadas em conflitos no campo entre 1985 e 1996, em todo o país.\n\nA pergunta: com base no mapa, o que é correto afirmar?",
        "No mapa, a maior concentração de círculos grandes está no **sudeste do Pará, no norte do atual Tocantins e no oeste do Maranhão**, região conhecida como **Bico do Papagaio**, na confluência dos rios Araguaia e Tocantins. É uma área de expansão da fronteira agrícola, com forte disputa entre posseiros, grileiros e fazendeiros. Resposta **B**.",
        {"A": "A região das antigas Missões Jesuíticas, no noroeste do Rio Grande do Sul, tem poucos círculos, e pequenos, no mapa.",
         "C": "O oeste baiano tem círculos menores e mais espaçados do que o Bico do Papagaio.",
         "D": "O norte do Mato Grosso tem alguns círculos, mas bem menos do que o Bico do Papagaio.",
         "E": "A Zona da Mata mineira não tem concentração de círculos grandes no mapa."},
        "Procure no mapa onde estão reunidos os maiores círculos. Em que estados fica essa área?",
        recs("77"),
        [cl(GEO, PROD, TH("Produção e transformação dos espaços agrários"), "Conflitos pela terra e expansão da fronteira agrícola"),
         cl(GEO, ORG, TH("A luta pela conquista de direitos"), "Movimentos pela reforma agrária")],
        prof("77",
             "ler um mapa de símbolos proporcionais e localizar a região com mais mortes em conflitos no campo.",
             "a concentração de círculos grandes no sudeste do Pará, no norte do Tocantins e no oeste do Maranhão chama a atenção logo na leitura do mapa.",
             "o aluno precisa saber onde ficam o Bico do Papagaio e as outras regiões citadas, que não estão nomeadas no mapa."),
        "Projete o mapa e peça que os alunos localizem cada região citada nas alternativas, comparando o tamanho e a quantidade de círculos em cada uma.",
        "O massacre de Eldorado dos Carajás, no sul do Pará, em 17 de abril de 1996, quando 19 sem-terra foram mortos pela polícia, é lembrado todos os anos pelos movimentos pela reforma agrária.",
        recsp("77"),
        fontes("77") + (F_CARAJAS,)),
    "78": mc(
        "Gráfico com o percentual da área ocupada pelos imóveis rurais em 2006, por tipo (minifúndio, imóvel improdutivo e imóvel produtivo), no Brasil e em cada região. Os valores de área ocupada por imóveis improdutivos são: Brasil 63,8%; Norte 82,6%; Nordeste 69,7%; Sudeste 48,4%; Sul 38,3%; Centro-Oeste 63,5%. Os de imóveis produtivos: Brasil 28,7%; Norte 12,1%; Nordeste 16,0%; Sudeste 42,6%; Sul 47,2%; Centro-Oeste 34,5%. Os de minifúndios: Brasil 7,5%; Norte 5,3%; Nordeste 14,3%; Sudeste 9,0%; Sul 14,5%; Centro-Oeste 2,0%.\n\nA pergunta: o que se conclui sobre a distribuição das áreas rurais no Brasil?",
        "No Brasil como um todo, os imóveis improdutivos ocupam **63,8%** da área, mais do que os produtivos e os minifúndios juntos. Eles também são a maior fatia em **quatro das cinco regiões** (Norte, Nordeste, Sudeste e Centro-Oeste); só no Sul os produtivos (47,2%) superam os improdutivos (38,3%). Resposta **A**.",
        {"B": "\"Improdutivo\" indica que a terra não está sendo usada de forma produtiva, e não que o solo seja pouco fértil.",
         "C": "Produtivos mais minifúndios somam 28,7% + 7,5% = 36,2%, bem menos que os 63,8% dos improdutivos; os valores não se igualam.",
         "D": "A região Norte tem o menor percentual de imóveis produtivos (12,1%), e não o segundo menor.",
         "E": "O Centro-Oeste tem, de fato, o menor percentual de minifúndios (2,0%), mas isso não inviabiliza a reforma agrária: a grande área de imóveis improdutivos (63,5%) é justamente o que permite desapropriações."},
        "Compare, no Brasil e em cada região, a barra dos imóveis improdutivos com as outras duas. Em quantas regiões ela é a maior?",
        recs("78"),
        [cl(GEO, PROD, TH("Produção e transformação dos espaços agrários"), "Estrutura fundiária e imóveis improdutivos no Brasil")],
        prof("78",
             "ler um gráfico de barras sobre a estrutura fundiária e comparar os valores por região.",
             "os valores estão na tabela do gráfico, o que permite conferir cada alternativa com números.",
             "D e E misturam uma leitura do gráfico com uma explicação que ele não sustenta; C exige somar duas colunas."),
        "Peça que os alunos montem, a partir da tabela, um ranking das regiões pelo percentual de imóveis improdutivos e relacionem com a localização dos conflitos no campo.",
        "A Constituição prevê a desapropriação, para fins de reforma agrária, de imóveis rurais que não cumprem a sua função social, e o tema continua a gerar disputas entre movimentos sociais e proprietários.",
        recsp("78"),
        fontes("78")),
    "79": mc(
        "Entre 2004 e 2008, pelo menos 8 mil brasileiros foram libertados de fazendas onde trabalhavam em condições análogas à escravidão. O governo criou uma lista com os nomes dos fazendeiros flagrados. No Norte, no Nordeste e no Centro-Oeste, onde o poder público é mais fraco, bloquear o financiamento agrícola desses fazendeiros tem sido a principal arma, mas faltam informações por causa das distâncias e da intimidação dos proprietários. ONGs e grupos como a Pastoral da Terra acionam as autoridades e dão aulas sobre direitos sociais e trabalhistas.\n\nA pergunta: por que o papel dos grupos de defesa dos direitos humanos tem sido fundamental nesses lugares?",
        "O texto diz que esses grupos **acionam as autoridades públicas** e **dão aulas sobre direitos** aos trabalhadores. Ou seja, eles **encaminham denúncias** (ao Ministério Público e a outros órgãos) e promovem a **conscientização dos trabalhadores**. Resposta **D**.",
        {"A": "Os grupos não negociam salários com os fazendeiros; eles denunciam o trabalho escravo às autoridades.",
         "B": "O texto não fala da defesa de consumidores em armazéns e mercados.",
         "C": "O texto diz que os grupos acionam as autoridades, e não que as substituem.",
         "E": "As aulas citadas no texto são sobre direitos sociais e trabalhistas, para os trabalhadores, e não para servidores públicos."},
        "Releia a última frase do texto. O que esses grupos fazem?",
        recs("79"),
        [cl(GEO, ORG, TH("A luta pela conquista de direitos"), "Combate ao trabalho análogo à escravidão"),
         cl(SOC, SOCIO, TH("Trabalho e sociedade"), "Trabalho escravo contemporâneo e direitos humanos")],
        prof("79",
             "identificar a atuação dos grupos de defesa dos direitos humanos no combate ao trabalho escravo contemporâneo.",
             "a resposta está quase literal na última frase do texto.",
             "C e E usam palavras do texto (autoridades, aulas) com sentidos diferentes, o que exige leitura atenta."),
        "Discuta com a turma o que caracteriza hoje o trabalho análogo à escravidão (jornada exaustiva, condições degradantes, dívida com o patrão) e como uma denúncia pode ser feita.",
        "O Ministério do Trabalho continua a atualizar, duas vezes por ano, o cadastro de empregadores flagrados com trabalho análogo à escravidão, conhecido como \"lista suja\".",
        recsp("79"),
        fontes("79") + (F_LISTA,)),
    "80": mc(
        "O ser humano construiu a sua história ocupando e transformando constantemente o espaço natural; o que variou, nos diversos momentos, foi a intensidade dessa exploração.\n\nA pergunta: que consequência pode ser atribuída à crescente intensificação da exploração dos recursos naturais, facilitada pelo desenvolvimento tecnológico?",
        "Quanto mais intensa e tecnológica a exploração, maiores os riscos e os impactos. Um exemplo são os **desastres ambientais de grandes proporções**, como os **derramamentos de óleo** de navios petroleiros ou de plataformas, que atingem mares, praias e manguezais. Resposta **B**.",
        {"A": "O comércio entre países e regiões aumentou com o desenvolvimento tecnológico, e nenhum país se tornou autossuficiente.",
         "C": "As desigualdades econômicas não foram eliminadas; em muitos casos, aumentaram.",
         "D": "Não existem \"biomas improdutivos\": todos os biomas têm valor ecológico, e a maior parte do desmatamento abre espaço para a agropecuária, e não para centros industriais.",
         "E": "O crescimento vegetativo é mais alto nos países menos desenvolvidos; nos mais desenvolvidos ele é baixo."},
        "Procure a alternativa que mostra um efeito negativo, sobre a natureza, de explorar recursos com muita intensidade.",
        recs("80"),
        [cl(GEO, NAT, TH("As questões ambientais"), "Desastres ambientais ligados à exploração de recursos"),
         cl(GEO, NAT, TH("Relação homem-natureza"), "Intensificação da exploração dos recursos naturais")],
        prof("80",
             "relacionar a intensificação da exploração dos recursos naturais à ocorrência de grandes desastres ambientais.",
             "as alternativas A, C e E contradizem fatos conhecidos sobre comércio, desigualdade e população.",
             "D usa a expressão \"biomas improdutivos\", que pode passar despercebida como erro conceitual."),
        "Peça que os alunos pesquisem um desastre ambiental recente no Brasil e identifiquem qual atividade econômica estava envolvida e quais foram as consequências.",
        "Em 2019, manchas de óleo de origem não esclarecida atingiram praias, manguezais e estuários do litoral do Nordeste, no maior desastre do tipo na costa brasileira.",
        recsp("80"),
        fontes("80") + (F_OLEO,)),
}

if __name__ == "__main__":
    salvar(PROVA, F)
