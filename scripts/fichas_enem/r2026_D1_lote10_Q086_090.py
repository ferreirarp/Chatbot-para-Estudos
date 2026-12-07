#!/usr/bin/env python3
"""ENEM 2026, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 86 a 90."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2026_regular_D1_CD1"
HIS, GEO, SOC = "História", "Geografia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
PROD = "Características e transformações das estruturas produtivas"
HCOMP = "História: períodos e historiografia (complemento)"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2026/primeiro-dia/{s}/"
ASS = "https://plataformaassaad.com.br/?p={p}"
TMH = "https://www.todamateria.com.br/gabarito-comentado-enem-2026-prova-de-ciencias-humanas/"

novo("tm_ch", "Gabarito comentado ENEM 2026: Ciências Humanas (Toda Matéria)", TMH, "comentario")
SLUG = {
    86: "a-analise-do-grafico-indica-que-a-ocorrencia-de-reservas-de-terras-raras-tem-potencial-para",
    87: "embora-tenha-enfrentado-a-resistencia-dos-portugueses-o-trabalho-apontado-no-texto-atendeu-aos-interesses-colonialistas-ao",
    88: "no-contexto-apresentado-a-tecnica-utilizada-evita-qual-impacto-ambiental-no-solo",
    89: "de-acordo-com-o-texto-o-espaco-descrito-configura-se-como-uma-expressao-de-resistencia-a",
    90: "qual-aspecto-cartografico-torna-o-mapa-apresentado-uma-referencia-para-outras-redes-de-metro",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
for n in (86, 87, 88, 90):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (Plataforma Assaad)", ASS.format(p=85503 + n), "comentario")
novo("senado_terras", "O futuro e o presente nas terras raras (Agência Senado)", "https://www12.senado.leg.br/noticias/infomaterias/2026/06/o-futuro-e-o-presente-nas-terras-raras", "artigo")
novo("beck", "Harry Beck (Wikipedia em inglês)", "https://en.wikipedia.org/wiki/Harry_Beck", "wikipedia")

F = {
    "86": mc(
        "O gráfico, da revista *Pesquisa FAPESP*, mostra **reservas** (barras) e **produção** (círculos) de **terras-raras** em 2024. A China tem as maiores reservas (44 milhões de t) e a maior produção (270 mil t). O **Brasil** tem a **segunda maior reserva** (21 milhões de t), mas produz quase nada (20 t). Depois vêm Índia, Austrália, Rússia e Vietnã; os EUA têm reserva pequena (1,9) e produção alta (45 mil t).\n\nA pergunta: que potencial a ocorrência dessas reservas indica?",
        "Terras-raras são minerais essenciais para eletrônicos, ímãs de motores elétricos, turbinas eólicas e equipamentos militares. As maiores reservas estão em **países emergentes** (China, Brasil, Índia, Rússia, Vietnã). Ter esse recurso estratégico dá a esses países **poder de negociação** no cenário internacional. A ocorrência das reservas pode **favorecer a soberania geopolítica de nações emergentes**. Resposta **E**.",
        {"A": "O gráfico não trata de padronizar a extração, e terras-raras não são recursos energéticos em si.",
         "B": "Ter reservas não democratiza o conhecimento científico.",
         "C": "É o contrário: as reservas estão principalmente **fora** dos países centrais.",
         "D": "O gráfico mostra países, não blocos regionais, e não fala de descentralizar a indústria."},
        "Compare as barras (reservas) com a lista de países: **quem tem o recurso?** Recurso estratégico concentrado em certos países = poder geopolítico para eles.",
        [rec("ass86", "correta", "Plataforma Assaad"), rec("desc86", "C", "Descomplica"), rec("senado_terras", "dica", "Agência Senado")],
        [cl(GEO, ORG, "Geopolítica e conflitos entre os séculos XIX e XX", "Terras-raras como recurso estratégico de países emergentes"),
         cl(GEO, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Minerais críticos e cadeia de produção tecnológica")],
        "**Objetivo:** interpretar um gráfico e relacionar recursos minerais a poder geopolítico.\n\n**O que facilita:** a posição do Brasil e de outros emergentes no topo das reservas.\n\n**O que dificulta:** C atrai quem associa tecnologia a países ricos, sem olhar quem tem as reservas no gráfico.",
        "Peça que a turma liste objetos do dia a dia que usam terras-raras (celular, fone, carro elétrico) e localize num mapa os países com reservas. Discuta: por que o Brasil, com tanta reserva, produz tão pouco?",
        "As terras-raras entraram no centro das disputas comerciais entre China e Estados Unidos. No Brasil, o governo e o Congresso discutem uma estratégia nacional para explorar e processar esses minerais no país.",
        recp("ass86", "senado_terras"),
        (ASS.format(p=85589), DESC.format(s=SLUG[86]))),
    "87": mc(
        "O texto descreve os **guaranis** nas **reduções** (missões jesuíticas) da região do Rio da Prata. Ali, sua cultura se misturou à hispano-colonial. Eles passaram a fazer **agricultura em campos de cultivo** (e não mais horticultura nas matas), a lidar com o **gado** e a morar em **habitações fixas**, deixando a vida semissedentária.\n\nA pergunta: embora tenha enfrentado a resistência dos portugueses, como esse trabalho atendeu aos interesses colonialistas?",
        "Nas reduções, os guaranis foram **fixados** num lugar e **treinados** em agricultura e pecuária no modelo europeu. Isso transformou populações indígenas em **mão de obra organizada**, que produzia alimentos, gado e erva-mate para a economia colonial da região. O trabalho serviu para **disponibilizar força produtiva para a economia local**. Resposta **A**.",
        {"B": "As reduções fixavam indígenas em aldeamentos; não criavam posseiros que desbravassem o interior.",
         "C": "Os guaranis eram catequizados; não havia liberdade de crença nas reduções.",
         "D": "O texto fala do trabalho indígena, não do tráfico de pessoas escravizadas trazidas de fora.",
         "E": "Não há menção a feiras de produtos da metrópole."},
        "Repare nas mudanças descritas: **fixação** + **agricultura** + **gado**. Tudo isso transforma o modo de vida indígena em trabalho útil para a colônia.",
        [rec("ass87", "correta", "Plataforma Assaad"), rec("desc87", "C", "Descomplica")],
        [cl(HIS, DIV, "História dos povos indígenas e a formação sócio-cultural brasileira", "Reduções jesuíticas e trabalho guarani"),
         cl(HIS, HCOMP, "Brasil Colônia", "Missões no Rio da Prata e economia colonial")],
        "**Objetivo:** relacionar a organização do trabalho nas reduções aos interesses coloniais.\n\n**O que facilita:** a descrição das novas atividades produtivas dos guaranis.\n\n**O que dificulta:** \"resistência dos portugueses\" pode confundir: os bandeirantes atacavam as missões para capturar indígenas, mas a pergunta é sobre como as reduções serviram à colonização.",
        "Mostre o mapa dos Sete Povos das Missões e imagens das ruínas de São Miguel (RS). Discuta o duplo papel das reduções: proteção contra os bandeirantes e, ao mesmo tempo, transformação do modo de vida guarani.",
        "As ruínas de São Miguel das Missões, no Rio Grande do Sul, são Patrimônio Mundial da Unesco. Os guaranis seguem lutando pela demarcação de terras no Sul e no Mato Grosso do Sul.",
        recp("ass87", "desc87"),
        (ASS.format(p=85590), DESC.format(s=SLUG[87]))),
    "88": mc(
        "O texto, do Comitê da Bacia do São Francisco, conta que produtores de frutas do **Vale do São Francisco** mudaram a forma de irrigar. Segundo um pesquisador da Embrapa, o **gotejamento** aplica a água na **quantidade exata**, evitando desperdício e **problemas para o solo**. Já a irrigação por aspersão e por sulco usa **muita água**, o que pode causar degradação, contaminação e assoreamento.\n\nA pergunta: que impacto ambiental no solo a técnica evita?",
        "O Vale do São Francisco fica numa região **semiárida**, com muito calor e evaporação. Quando se irriga com água demais, ela evapora e os **sais** dissolvidos ficam acumulados na superfície do solo, que se torna improdutivo. Aplicando só a água necessária, o gotejamento evita a **salinização**. Resposta **C**.",
        {"A": "Savanização é a transformação de florestas em vegetação de savana, ligada a desmatamento e clima, não à irrigação.",
         "B": "Arenização é a formação de areais, típica do Sul do país (como no sudoeste gaúcho), não do Vale do São Francisco.",
         "D": "A compactação vem do pisoteio do gado e do tráfego de máquinas pesadas, não do excesso de água.",
         "E": "Impermeabilização do solo é causada pelo asfalto e pelas construções nas cidades."},
        "**Semiárido + irrigação em excesso = salinização.** A água evapora e o sal fica.",
        [rec("ass88", "correta", "Plataforma Assaad"), rec("desc88", "analise", "Descomplica")],
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Salinização do solo e irrigação por gotejamento"),
         cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Fruticultura irrigada no Vale do São Francisco")],
        "**Objetivo:** identificar o impacto ambiental evitado pela irrigação localizada no semiárido.\n\n**O que facilita:** a ênfase no excesso de água.\n\n**O que dificulta:** o texto não cita a palavra \"sal\"; o aluno precisa saber que a salinização é o principal risco da irrigação em clima semiárido.",
        "Faça uma demonstração: dissolva sal em água, coloque num prato e deixe evaporar ao sol. Mostre a crosta de sal e relacione com o que acontece num solo irrigado em excesso no semiárido.",
        "O polo Petrolina-Juazeiro é um dos maiores exportadores de frutas do Brasil, como manga e uva. A questão foi criticada por uma associação do agronegócio, e o Inep respondeu que os dados vieram do comitê da bacia e da Embrapa.",
        recp("ass88", "desc88"),
        (ASS.format(p=85591), DESC.format(s=SLUG[88]))),
    "89": mc(
        "O texto é do **Dossiê de Registro da Feira de Campina Grande** (Iphan). Diz que a grande feira é \"o lugar de todos\", com o que é material e imaterial, atravessando gerações. \"A feira tem de tudo. É livre, imprevisível, espraiada **a céu aberto**. É a **recusa ao confinamento em espaços edificados cartesianos, envidraçados e fechados em si mesmos**.\" É um rito que se faz e desfaz todo dia, um \"labirinto de gentes, bichos, coisas e ideias\".\n\nA pergunta: o espaço descrito é uma expressão de resistência a quê?",
        "Os \"espaços edificados cartesianos, envidraçados e fechados\" lembram shoppings e supermercados, que tornam as cidades parecidas entre si. A feira, aberta, diversa e imprevisível, resiste a esse modelo padronizado. É resistência à **homogeneização da dinâmica urbana**. Resposta **A**.",
        {"B": "O trânsito de veículos não é mencionado.",
         "C": "A feira **é** um costume tradicional; ela resiste ao que ameaça a tradição, não à sua manutenção.",
         "D": "Não se fala de demolição de monumentos.",
         "E": "A feira vende produtos, inclusive artesanais; não resiste a essa venda."},
        "Identifique o **oposto** do que o texto elogia. A feira é aberta e diversa; o oposto são espaços fechados e padronizados, ou seja, a homogeneização.",
        [rec("desc89", "correta", "Descomplica"), rec("tm_ch", "analise", "Toda Matéria")],
        [cl(HIS, DIV, "Cultura Material e imaterial", "Feira de Campina Grande como patrimônio imaterial"),
         cl(GEO, ORG, "Vida urbana", "Feiras livres e resistência à padronização dos espaços urbanos")],
        "**Objetivo:** interpretar a feira como espaço de resistência cultural na cidade.\n\n**O que facilita:** a frase sobre a \"recusa ao confinamento em espaços edificados\".\n\n**O que dificulta:** C confunde: a feira é tradição, e a resistência é a favor dela.",
        "Organize uma visita (ou um levantamento com fotos) a uma feira livre da cidade e a um supermercado. Peça que a turma compare: quem vende, o que se vende, como as pessoas se relacionam. Discuta o que se perde quando uma feira acaba.",
        "A Feira de Campina Grande foi registrada pelo Iphan como patrimônio cultural imaterial do Brasil. Feiras livres de várias cidades disputam espaço com redes de supermercados e com o comércio on-line.",
        recp("desc89", "tm_ch"),
        (DESC.format(s=SLUG[89]), TMH)),
    "90": mc(
        "O **Texto 1** é um mapa esquemático de uma rede de metrô. O **Texto 2** explica que ele se baseia no mapa do metrô de Londres desenhado por **Harry Beck em 1931**. No início houve resistência, porque o desenho é **abstrato** e não corresponde ao traçado real da rede, mas hoje ele é o esquema-base de quase todos os metrôs do mundo. O mapa busca **legibilidade**, com **linhas coloridas** que se cruzam em ângulos de **45 e 90 graus**.\n\nA pergunta: que aspecto cartográfico torna esse mapa uma referência?",
        "O que se espalhou pelo mundo foi um **jeito de representar**: cores para cada linha, ângulos de 45° e 90°, estações marcadas da mesma forma, distâncias simplificadas. Qualquer pessoa entende o metrô de outra cidade porque a **linguagem visual é a mesma**. É a **homogeneização da linguagem** cartográfica. Resposta **E**.",
        {"A": "O título não é o que torna o mapa uma referência.",
         "B": "É o contrário: o mapa de Beck **abandona a escala** real para ganhar legibilidade.",
         "C": "A orientação (norte para cima) não é o que o texto destaca.",
         "D": "Mapas esquemáticos de metrô não usam coordenadas geográficas."},
        "Mapa **esquemático** troca a precisão (escala, distâncias reais) pela **clareza**. O que ele padroniza são símbolos, cores e formas: a linguagem.",
        [rec("ass90", "correta", "Plataforma Assaad"), rec("desc90", "B", "Descomplica"), rec("beck", "dica")],
        [cl(GEO, "Representação espacial", "Projeções cartográficas", "Mapa esquemático do metrô de Londres (Harry Beck)"),
         cl(GEO, "Geografia: conceitos e população (complemento)", "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Linguagem cartográfica e legibilidade")],
        "**Objetivo:** reconhecer a padronização da linguagem cartográfica em mapas esquemáticos.\n\n**O que facilita:** o texto cita linhas coloridas e ângulos padronizados.\n\n**O que dificulta:** B atrai quem associa mapa a escala; o mapa de Beck justamente não respeita a escala.",
        "Peça que a turma desenhe um mapa esquemático das linhas de ônibus que usa (ou do caminho de casa à escola) no estilo de Beck: só cores, retas e ângulos de 45° e 90°. Depois, compare com o mapa real e discuta o que se ganha e o que se perde.",
        "O estilo de Beck é usado em metrôs de São Paulo, Rio de Janeiro e de muitas outras cidades, e inspira também mapas de linhas de ônibus e de trens.",
        recp("ass90", "beck"),
        (ASS.format(p=85593), DESC.format(s=SLUG[90]))),
}

salvar(PROVA, F)
