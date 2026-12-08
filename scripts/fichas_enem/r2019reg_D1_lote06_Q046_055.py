#!/usr/bin/env python3
"""ENEM 2019, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 46 a 55."""
from base import cl, mc, salvar
from r2019reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar

registrar()
GEO, HIS, SOC, FIL = "Geografia", "História", "Sociologia", "Filosofia"
EST = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
REPR = "Representação espacial"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
GEOC = "Geografia: conceitos e população (complemento)"

F = {
    "46": mc(
        "Texto do jornal *Público*: a \"pegada ecológica gigante\" da humanidade transforma tanto o planeta que especialistas consideram que entramos numa nova época geológica, o **Antropoceno**, termo proposto pelo químico Paul Crutzen (Nobel) em 2000, anunciando o fim do Holoceno (a época dos últimos cerca de 12 mil anos).\n\nA pergunta: essa nova época geológica é concebida a partir da capacidade de influência humana em quais processos?",
        "Os seres humanos não controlam vulcões nem placas tectônicas (forças internas, **endógenas**). Mas alteram fortemente os processos da **superfície**, movidos por água, vento, gelo e seres vivos: erosão, sedimentação, intemperismo, ciclo da água, clima. Esses são os processos **exógenos**. Resposta **B**.",
        {"A": "Erupções vulcânicas são processos internos (endógenos), fora do alcance humano.",
         "C": "O movimento das placas tectônicas é endógeno e independe da ação humana.",
         "D": "Processos magmáticos ocorrem no interior da Terra; o ser humano não os altera.",
         "E": "O metamorfismo de rochas ocorre por calor e pressão em profundidade; também é endógeno."},
        "Separe os processos em **internos** (endógenos: vulcões, tectonismo, magma, metamorfismo) e **externos** (exógenos: erosão, intemperismo). Quatro alternativas são internas; só uma é externa.",
        recs(46),
        [cl(GEO, NAT, "Estrutura interna da terra", "Processos endógenos e exógenos; Antropoceno"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Ser humano como agente geológico")],
        "**Objetivo:** relacionar a ideia de Antropoceno aos processos geológicos que a ação humana modifica.\n\n**O que facilita:** quatro alternativas são do mesmo grupo (endógeno), e uma destoa.\n\n**O que dificulta:** é preciso conhecer os termos endógeno/exógeno."
        + inep(46),
        "Peça que a turma liste ações humanas que mudam a superfície (desmatamento, mineração, barragens, urbanização) e associe cada uma a um processo exógeno (erosão, assoreamento).",
        "Em 2024, a União Internacional de Ciências Geológicas rejeitou a proposta de oficializar o Antropoceno como época geológica, mas o termo segue muito usado no debate ambiental.",
        recsp(46),
        fontes(46)),
    "47": mc(
        "Esquema do IBGE: o **Sol** emite energia que incide sobre floresta, rio, pastagens, rodovia e casas; parte dessa energia é **refletida** e captada por um **satélite** na atmosfera.\n\nA pergunta: a geração de imagens por essa tecnologia (sensoriamento remoto) depende da variação de quê?",
        "Cada superfície reflete uma quantidade diferente da luz que recebe: a água reflete pouco, o asfalto pouco, a vegetação e os telhados de outros modos. Essa fração de energia refletida é o **albedo**. As diferenças de albedo formam a imagem do satélite. Resposta **A**.",
        {"B": "O lençol freático é subterrâneo; o satélite do esquema capta luz refletida pela superfície.",
         "C": "O esquema não envolve magnetismo; envolve luz solar refletida.",
         "D": "A qualidade dos minerais não aparece no esquema; o que importa é quanto cada superfície reflete.",
         "E": "A translação muda as estações, mas não é o que diferencia floresta de rodovia numa imagem."},
        "Siga as setas do esquema: Sol → superfície → satélite. O satélite \"enxerga\" a energia **refletida**. Fração refletida = albedo.",
        recs(47),
        [cl(GEO, REPR, "Projeções cartográficas", "Sensoriamento remoto e imagens de satélite"),
         cl(GEO, NAT, "Situação geral da atmosfera e classificação climática", "Albedo: reflexão da radiação solar por diferentes superfícies")],
        "**Objetivo:** compreender o princípio físico do sensoriamento remoto passivo.\n\n**O que facilita:** o esquema mostra a energia refletida chegando ao satélite.\n\n**O que dificulta:** é preciso conhecer o termo albedo."
        + inep(47),
        "Mostre no Google Earth a mesma área em imagem de satélite e peça que a turma explique por que rios, matas e ruas aparecem com cores e brilhos diferentes.",
        "O monitoramento do desmatamento pelo INPE (sistemas Deter e Prodes) usa imagens de satélite baseadas nesse princípio.",
        recsp(47),
        fontes(47)),
    "48": mc(
        "Texto de Alberto Acosta (*Bem viver*): conta-se que o naturalista **Humboldt**, no século XIX, maravilhado com as riquezas da América do Sul, via seus habitantes como \"mendigos sentados sobre um saco de ouro\", referindo-se às riquezas naturais não exploradas. Assim, ratificou nosso papel de exportadores de natureza, territórios condenados a aproveitar os recursos naturais.\n\nA pergunta: a relação entre ser humano e natureza ressaltada no texto refletia a permanência de qual corrente filosófica?",
        "Na visão de Humboldt, a natureza só tem valor se for **explorada** pelo ser humano. Essa separação entre sujeito (ser humano, razão) e objeto (natureza, recurso a dominar) vem do **racionalismo cartesiano**: Descartes queria tornar os homens \"como que senhores e possuidores da natureza\". Resposta **C**.",
        {"A": "O relativismo aceitaria outras formas de se relacionar com a natureza como igualmente válidas, o oposto da visão de Humboldt.",
         "B": "O materialismo dialético (Marx) analisa a história pelas relações de produção; não é a base da visão de natureza como saco de ouro.",
         "D": "O pluralismo epistemológico também admitiria vários saberes; Humboldt impõe o olhar europeu.",
         "E": "O existencialismo fenomenológico (século XX) trata da existência humana, não da natureza como recurso."},
        "Pergunte: quem via a natureza como **objeto a ser dominado** pela razão humana? Descartes (sujeito x objeto).",
        recs(48),
        [cl(FIL, FILC, "Filosofia moderna", "Racionalismo cartesiano e a natureza como objeto de dominação"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "América Latina como exportadora de natureza (extrativismo)")],
        "**Objetivo:** associar uma visão de natureza a uma corrente filosófica.\n\n**O que facilita:** a ideia de natureza como riqueza a explorar.\n\n**O que dificulta:** os nomes das correntes são técnicos; B pode atrair quem associa exploração a Marx."
        + inep(48),
        "Leia com a turma o trecho do *Discurso do método* sobre tornar-se \"senhores e possuidores da natureza\" e compare com a noção andina de *Bem viver* (sumak kawsay).",
        "As constituições do Equador (2008) e da Bolívia (2009) incorporaram o Bem viver e os direitos da natureza, em contraste com a visão extrativista.",
        recsp(48),
        fontes(48)),
    "49": mc(
        "Texto do Ibama (2014): o órgão investigava o **extermínio de abelhas** por intoxicação com agrotóxicos (inseticidas neonicotinoides) em colmeias de São Paulo e Minas Gerais. O problema é mundial e ameaça os seres vivos, inclusive o ser humano.\n\nA pergunta: qual solução garante a produtividade da agricultura moderna diante desse problema?",
        "O problema é o inseticida que mata as abelhas (polinizadoras essenciais). O **controle biológico** combate as pragas com seus inimigos naturais (predadores, parasitas, fungos), reduzindo o uso de agrotóxicos e mantendo a produção. Resposta **C**.",
        {"A": "Preservar mata ciliar protege rios e solos, mas não resolve o uso de inseticidas nas lavouras.",
         "B": "Adubo químico serve para nutrir o solo; não substitui inseticidas nem protege as abelhas.",
         "D": "A monocultura favorece pragas e aumenta o uso de agrotóxicos; agravaria o problema.",
         "E": "Drenar várzeas não tem relação com a intoxicação das abelhas."},
        "O vilão do texto é o **agrotóxico**. A solução precisa diminuir o inseticida sem perder produção: usar inimigos naturais das pragas.",
        recs(49),
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Agrotóxicos, morte de abelhas e polinização"),
         cl(GEO, EST, "Produção e transformação dos espaços agrários", "Controle biológico de pragas na agricultura")],
        "**Objetivo:** propor solução ambiental compatível com a produtividade agrícola.\n\n**O que facilita:** C é a única alternativa que substitui o agrotóxico.\n\n**O que dificulta:** A parece ambientalmente correta, mas não ataca o problema descrito."
        + inep(49),
        "Peça que a turma pesquise quais alimentos dependem da polinização por abelhas e monte um \"prato sem abelhas\".",
        "A Embrapa amplia o uso de bioinsumos e controle biológico no Brasil; a mortandade de abelhas por agrotóxicos segue sendo notícia em vários estados.",
        recsp(49),
        fontes(49)),
    "50": mc(
        "Texto de Jacques Derrida: a **hospitalidade pura** consiste em acolher quem chega **antes de impor condições**, antes de exigir nome ou documento. Mas também supõe dirigir-se ao outro de modo singular, perguntando seu nome (\"Como você se chama?\"), sem que isso vire \"condição\", inquérito policial, fichamento ou controle de fronteiras.\n\nA pergunta: associado ao contexto migratório atual, o conceito de hospitalidade impõe a necessidade de quê?",
        "Acolher o estrangeiro sem condições, reconhecendo-o como alguém singular, com nome próprio, é aceitar e integrar o **outro** em sua diferença. Isso é a **incorporação da alteridade** (alteridade = condição de ser outro, diferente de mim). Resposta **C**.",
        {"A": "Derrida reconhece o outro como singular; anular a diferença seria o contrário.",
         "B": "\"Cristalizar a biografia\" (fichar, registrar) é o que o autor quer evitar.",
         "D": "O texto valoriza dirigir-se ao outro, perguntar seu nome: comunicação, não supressão.",
         "E": "Verificar de onde a pessoa vem é justamente impor condições antes de acolher."},
        "Alteridade = o reconhecimento do **outro** como diferente. Hospitalidade sem condições = acolher o outro como ele é.",
        recs(50, "E"),
        [cl(FIL, FILC, "Ética e moral", "Hospitalidade incondicional em Derrida e alteridade"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Migrações contemporâneas e acolhimento do estrangeiro")],
        "**Objetivo:** aplicar um conceito filosófico ao contexto das migrações.\n\n**O que facilita:** o texto opõe acolhimento a \"inquérito policial\" e \"controle das fronteiras\".\n\n**O que dificulta:** o vocabulário filosófico e a palavra alteridade. Foi uma questão difícil, segundo os dados do INEP."
        + inep(50),
        "Simule com a turma duas recepções de um aluno novo: uma com perguntas de \"inquérito\" e outra de acolhimento. Discuta a diferença.",
        "Crises migratórias (Venezuela, Síria, Afeganistão, Mediterrâneo) e políticas de fronteira mais duras tornam a ideia de hospitalidade de Derrida muito atual.",
        recsp(50),
        fontes(50)),
    "51": mc(
        "Verbete do *Dicionário de Filosofia* de Abbagnano: em sentido geral, Direito é \"a técnica da **coexistência humana**\", isto é, a técnica para tornar possível a convivência dos homens. Concretiza-se em regras (leis, normas) que têm como objeto o comportamento intersubjetivo, recíproco, dos homens entre si.\n\nA pergunta: o sentido geral e fundamental do Direito refere-se a quê?",
        "\"Técnica da coexistência humana\" e \"comportamento recíproco dos homens entre si\" = **regular o convívio social**. Resposta **B**.",
        {"A": "Os códigos são a forma concreta do Direito, mas o sentido **fundamental** é tornar a convivência possível.",
         "C": "O texto não fala de decisões políticas.",
         "D": "Conflitos econômicos são só um tipo de conflito; o texto fala de convivência em geral.",
         "E": "A autoridade não aparece na definição."},
        "Traduza \"coexistência\": viver junto = convívio.",
        recs(51),
        [cl(FIL, FILC, "Filosofia política", "Direito como técnica da coexistência (Abbagnano)"),
         cl(SOC, SOCC, "Poder, Estado e cidadania", "Normas jurídicas e regulação do convívio social")],
        "**Objetivo:** identificar a definição de Direito no texto.\n\n**O que facilita:** é interpretação direta; foi uma das questões mais fáceis da prova.\n\n**O que dificulta:** A pode atrair quem associa Direito a códigos."
        + inep(51),
        "Peça que a turma crie regras para um espaço comum (o intervalo, um grupo de mensagens) e discuta: para que servem as regras?",
        "Debates sobre regras para o convívio nas redes sociais mostram que novas formas de coexistência exigem novas normas.",
        recsp(51),
        fontes(51)),
    "52": mc(
        "Texto de N. R. Bezerra: os povos nativos já processavam a **mandioca** antes da chegada de portugueses e africanos. Na colonização, a produção de farinha foi aperfeiçoada e ampliada, tornando-se comum em toda a colônia; com o comércio atlântico, a farinha **atravessou os mares e chegou aos mercados africanos** (como Benguela).\n\nA pergunta: considerando a formação do espaço atlântico, esse produto exemplifica o quê?",
        "Um alimento indígena se espalhou pela colônia e depois chegou à África pelas rotas do tráfico atlântico. A farinha mostra a **difusão de hábitos alimentares** entre América, Europa e África. Resposta **A**.",
        {"B": "O texto não fala de festas.",
         "C": "O saber indígena foi apropriado e transformado por outros; o texto não diz que se ampliou como saber dos nativos.",
         "D": "Não há menção a costumes guerreiros.",
         "E": "Não há menção a oferendas religiosas."},
        "Farinha = comida. O texto mostra a comida viajando entre continentes.",
        recs(52),
        [cl(HIS, DIV, "Cultura Material e imaterial", "Mandioca e farinha no comércio atlântico (Rio de Janeiro e Benguela)"),
         cl(HIS, EST, "Economia agro-exportadora brasileira", "Circulação de produtos coloniais no Atlântico Sul")],
        "**Objetivo:** reconhecer a circulação cultural no espaço atlântico.\n\n**O que facilita:** o texto é direto; foi uma das questões mais fáceis da prova.\n\n**O que dificulta:** C pode atrair por mencionar os nativos."
        + inep(52),
        "Peça que a turma pesquise pratos com mandioca na África (funge angolano, gari) e no Brasil e monte um mapa da circulação da mandioca.",
        "A mandioca segue base alimentar de milhões de pessoas na África e na América do Sul; seu cultivo é tema de pesquisas sobre segurança alimentar.",
        recsp(52),
        fontes(52)),
    "53": mc(
        "Notícia da Agência Brasil (2018): o **G4** (Brasil, Alemanha, Índia e Japão) defende a ampliação do Conselho de Segurança da ONU, que, com apenas cinco membros permanentes e dez rotativos, \"não reflete o século 21\". Os quatro se apresentam como aspirantes a membros permanentes.\n\nA pergunta: com base em que característica comum os países justificam sua pretensão?",
        "O Conselho reflete o mundo de 1945. Desde então, Brasil (América do Sul), Alemanha (Europa), Índia (Sul da Ásia) e Japão (Leste Asiático) se tornaram potências de peso em suas regiões. A justificativa comum é o **protagonismo em escala regional**. Resposta **B**.",
        {"A": "Japão e Alemanha não são países de grande extensão territorial.",
         "C": "Brasil, Alemanha e Japão não se destacam por investimentos militares que justifiquem o pedido.",
         "D": "Alemanha, Japão e Brasil não têm armas nucleares; a energia nuclear não é o argumento do grupo.",
         "E": "Japão e Alemanha têm poucos recursos minerais."},
        "Teste cada alternativa nos **quatro** países. A única que vale para todos é a liderança em sua região.",
        recs(53),
        [cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Reforma do Conselho de Segurança da ONU e o G4"),
         cl(GEO, GEOC, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Potências regionais na ordem multipolar")],
        "**Objetivo:** identificar o critério comum de um grupo de países na geopolítica atual.\n\n**O que facilita:** testar cada alternativa nos quatro países elimina rapidamente as erradas.\n\n**O que dificulta:** é preciso conhecer o perfil de cada país."
        + inep(53),
        "Monte com a turma uma tabela com os cinco membros permanentes e os quatro do G4 (população, PIB, região, armas nucleares) e discuta quem \"merece\" uma vaga.",
        "A reforma do Conselho de Segurança voltou ao debate com as guerras na Ucrânia e em Gaza, em que vetos de membros permanentes travaram decisões.",
        recsp(53),
        fontes(53)),
    "54": mc(
        "Trecho de *Capitão Swing*, de Hobsbawm e Rudé, sobre a Inglaterra do século XIX: quase toda noite algum sitiante tinha o celeiro ou a pilha de cereais **incendiados**. Trabalhadores não envolvidos pareciam apoiar: \"deixa queimar, pena que não foi a casa\", \"nós só queríamos algumas batatas\".\n\nA pergunta: a revolta foi uma reação a qual processo socioespacial?",
        "Na Inglaterra, os **cercamentos** (*enclosures*) transformaram as terras comunais, onde camponeses plantavam e criavam animais, em propriedades privadas. Sem terra e com salários baixos, agravados pelas máquinas agrícolas, os trabalhadores rurais se revoltaram (Revolta do Capitão Swing, 1830). A reação foi à **expropriação das terras comunais**. Resposta **B**.",
        {"A": "Ocorreu o contrário: a propriedade privada se **expandiu** com os cercamentos.",
         "C": "Não houve estatização de terras; houve privatização.",
         "D": "A produção agrícola comercial se ampliou, não se reduziu.",
         "E": "A revolta é rural e ligada à terra; a crise dos artesãos está ligada às fábricas (ludismo)."},
        "Inglaterra + campo + séculos XVIII/XIX = **cercamentos** (as terras de uso comum viram propriedade privada).",
        recs(54),
        [cl(HIS, EST, "Revolução Industrial", "Cercamentos e revoltas rurais na Inglaterra (Capitão Swing)"),
         cl(HIS, EST, "Produção e transformação dos espaços agrários", "Expropriação das terras comunais e proletarização do camponês")],
        "**Objetivo:** relacionar uma revolta rural ao processo de cercamentos.\n\n**O que facilita:** quem conhece os cercamentos acha a resposta rápido.\n\n**O que dificulta:** o texto não cita os cercamentos; é preciso contexto histórico. E pode atrair quem confunde com o ludismo."
        + inep(54),
        "Compare os cercamentos ingleses com a concentração fundiária no Brasil e discuta conflitos atuais por terra.",
        "Conflitos no campo entre trabalhadores sem terra, indígenas, quilombolas e grandes proprietários seguem registrados anualmente pela Comissão Pastoral da Terra.",
        recsp(54),
        fontes(54)),
    "55": mc(
        "Trecho de *1822*, de Laurentino Gomes: Maria Quitéria de Jesus, filha de lavradores pobres de Feira de Santana, tinha 30 anos quando a Bahia pegou em armas contra os portugueses. **Apesar da proibição de mulheres nos batalhões**, alistou-se às escondidas: cortou os cabelos, amarrou os seios, vestiu-se de homem e virou o \"Soldado Medeiros\".\n\nA pergunta: por que o caso é emblemático no processo de Independência?",
        "Maria Quitéria só pôde lutar **fingindo ser homem**, porque mulheres eram proibidas nas tropas. O caso mostra uma sociedade com papéis e lugares fixos para cada grupo (gênero, classe): a **rigidez hierárquica da estrutura social**. Resposta **A**.",
        {"B": "É a armadilha: ela entrou no Exército, mas **escondida**; o caso mostra a exclusão das mulheres, não sua inserção nos ofícios militares.",
         "C": "Maria Quitéria era brasileira e lutava **contra** os portugueses.",
         "D": "Ela precisou burlar as regras; não houve flexibilidade do governo.",
         "E": "A metrópole (Portugal) combatia a independência; não era receptiva a ela."},
        "Por que ela precisou se disfarçar? Porque as regras sociais não permitiam mulheres soldados. O caso revela a **rigidez** dessas regras.",
        recs(55, "B"),
        [cl(HIS, ORG, "As lutas pela conquista da independência política das colônias da América", "Guerras de independência na Bahia e Maria Quitéria"),
         cl(HIS, HISC, "Brasil Império", "Papéis de gênero e hierarquia social em 1822")],
        "**Objetivo:** interpretar um caso individual como evidência da estrutura social.\n\n**O que facilita:** o texto destaca a proibição e o disfarce.\n\n**O que dificulta:** B é muito atraente para quem lê só \"mulher no Exército\"."
        + inep(55),
        "Apresente outras mulheres da Independência (Joana Angélica, Maria Felipa) e discuta por que seus nomes são menos conhecidos.",
        "Maria Quitéria foi inscrita no Livro dos Heróis e Heroínas da Pátria; o debate sobre o papel das mulheres nas Forças Armadas continua (a primeira turma de mulheres na Academia Militar das Agulhas Negras entrou em 2018).",
        recsp(55),
        fontes(55)),
}

salvar(PROVA, F)
