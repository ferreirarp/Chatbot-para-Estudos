#!/usr/bin/env python3
"""ENEM 2013, 2ª aplicação, 1º dia (caderno 3 branco): fichas das questões 11 a 20 (Ciências Humanas).

Texto conferido nas páginas 5-9 do PDF do INEP (só texto; nenhuma figura nessas questões).
"""
from base import cl, mc, salvar
from r2013rea_D1_comum import FIL, GEO, HIS, PROVA, SOC, fontes, prof, recs, recsp, registrar

# Links vistos nos resultados do WebSearch (21/12/2026; Firecrawl sem créditos). O Descomplica rotula as páginas
# como "caderno cinza", mas texto e numeração de Q11-Q20 batem com o caderno 3 branco.
# Letra vista no resultado: Q12 D, Q13 A, Q16 D, Q17 D, Q19 E (todas iguais ao gabarito). Q11: campo de gabarito
# vazio no trecho; Q14, Q15, Q18 e Q20: só o comentário. Esses cinco: sem_letra (resposta refeita aqui).
registrar("11", "o-papel-da-organizacao-tratado-atlantico-norte-otan-alterou-se-desde-sua-origem-em-1949/",
          sem_letra=True)
registrar("12", "depois-de-dez-anos-de-aparente-imobilidade-77-950-operarios-estavam-em-greve-em-sao-bernardo/")
registrar("13", "fronteira-condicao-antidemocratica-de-existencia-das-democracias-distinguindo-os-cidadaos-dos-estr/")
registrar("14", "o-contrario-de-um-fato-qualquer-e-sempre-possivel-pois-alem-de-jamais-implicar-uma-contradicao/",
          sem_letra=True)
registrar("15", "os-textos-expressam-visao-de-dois-pensadores-copernico-e-darwin-sobre-questao-religiosa-e-su/",
          sem_letra=True)
registrar("16", "e-preciso-ressaltar-que-de-todas-capitanias-brasileiras-minas-era-mais-urbanizada/")
registrar("17", "cessacao-trafico-lancou-sobre-escravidao-uma-sentenca-definitiva-mais-cedo-ou-mais-tarde-est/")
registrar("18", "imagine-uma-festa-sao-centenas-de-pessoas-aparentemente-viajadas-inteligentes-abertas-novas-ami/",
          sem_letra=True)
registrar("19", "substancia-e-um-ser-capaz-de-acao-ela-e-simples-ou-composta/")
registrar("20", "devem-ser-bons-servicais-e-habilidosos-pois-noto-que-repetem-logo-o-que-gente-diz-e-creio-que-dep/",
          sem_letra=True)

ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
CSOC = "Sociologia: conceitos e temas (complemento)"
CHIS = "História: períodos e historiografia (complemento)"
CFIL = "Filosofia: períodos e temas (complemento)"
GEOP = "Geopolítica e conflitos entre os séculos XIX e XX"
POSGF = ("Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos "
         "multilaterais nos séculos XX e XXI")
GLOB = ("A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e "
        "sociais")

F = {
    "11": mc(
        "Texto de J. Bertazzo (2010): a Otan, criada em 1949, é uma aliança militar baseada num tratado de segurança coletiva, com o objetivo de manter a democracia, a paz e a segurança de seus membros. No começo dos anos 1990, por causa dos conflitos nos Bálcãs, a Otan declarou que a instabilidade na Europa Central afetava a segurança dos membros e fez sua primeira operação militar fora do território dos países-membros. Desde então, ampliou sua área de interesse para a África, o Oriente Médio e a Ásia.\n\nQuais são, respectivamente, os objetivos da Otan nos dois períodos descritos?",
        "**Na origem (1949):** a Otan foi criada pelos Estados Unidos e pelos países da Europa Ocidental, no início da Guerra Fria, para **conter a expansão socialista**, liderada pela União Soviética.\n\n**Depois dos anos 1990:** sem o inimigo soviético, a aliança passou a agir **fora do território dos membros** sempre que via uma ameaça à sua segurança (Bálcãs e, depois, outras regiões). Isso corresponde a **ataques preventivos**: agir antes que a instabilidade chegue aos países-membros.\n\nResposta **B**.",
        {"A": "A Otan é uma aliança de defesa coletiva; financiar a indústria bélica não é seu objetivo declarado.",
         "C": "A primeira parte está certa, mas o texto descreve operações militares para proteger a segurança dos membros, não ajuda humanitária.",
         "D": "Os Estados Unidos lideram a Otan desde a criação; a aliança não foi feita para diminuir a influência deles.",
         "E": "A reconstrução da Europa no pós-guerra foi tarefa do Plano Marshall, não da Otan."},
        "Contra quem a Otan foi criada em 1949, no começo da Guerra Fria? Depois dos anos 1990, ela passou a agir onde: dentro ou fora do território dos membros?",
        recs("11"),
        [cl(HIS, ORG, GEOP, "Guerra Fria e alianças militares"),
         cl(GEO, ORG, POSGF, "Otan no pós-Guerra Fria")],
        prof("11",
             "comparar os objetivos da Otan na Guerra Fria e depois dela.",
             "a data de criação (1949) e a menção aos Bálcãs situam bem os dois períodos.",
             "a alternativa C tem a primeira parte certa; o aluno precisa ler a segunda parte com atenção e ver que o texto fala de operações militares."),
        "Peça que os alunos marquem num mapa os países fundadores da Otan e os que entraram depois de 1990, e discutam o que mudou.",
        "A ampliação da Otan para o Leste Europeu segue no centro de tensões entre a aliança e a Rússia.",
        recsp("11"),
        fontes("11")),
    "12": mc(
        "Texto de Maria Helena Moreira Alves (1984): depois de dez anos de aparente imobilidade, 77 950 operários estavam em greve em São Bernardo, Santo André, São Caetano e Diadema (o ABCD), coração industrial do país. Em todas as fábricas, cruzaram os braços em silêncio. Pego de surpresa, o governo militar ficou algum tempo sem ação; os patrões tinham prejuízos a cada dia de greve.\n\nO movimento sindical, no fim dos anos 1970, voltou a se organizar e a fazer greves de grande repercussão. Em que contexto político-institucional essas greves aconteceram?",
        "As greves do ABC (1978-1980) ocorreram durante a **ditadura militar**, que desde 1964, e com mais força depois do AI-5 (1968), **limitava a liberdade dos sindicatos e das organizações populares**: intervinha em sindicatos, proibia greves e reprimia lideranças. A \"imobilidade\" de dez anos citada no texto é resultado dessa repressão. Resposta **D**.",
        {"A": "A negociação coletiva não foi revogada; o problema era a falta de liberdade para os sindicatos agirem.",
         "B": "As greves eram de operários, por salário e liberdade sindical, não de minorias afirmando direitos individuais.",
         "C": "A legislação trabalhista da Era Vargas (CLT) continuou em vigor durante a ditadura.",
         "E": "O texto mostra os empresários prejudicados pela greve, não em conflito com a política industrial do governo."},
        "Que governo havia no Brasil no fim dos anos 1970? Por que os operários ficaram \"dez anos\" sem fazer greves?",
        recs("12"),
        [cl(HIS, CHIS, "Ditadura militar (1964-1985)", "Greves do ABC e o novo sindicalismo"),
         cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Movimento sindical na abertura política")],
        prof("12",
             "relacionar as greves do ABC ao contexto de repressão aos sindicatos na ditadura militar.",
             "o texto cita o \"governo militar\" e os dez anos de imobilidade.",
             "o aluno precisa saber que a CLT seguia valendo (o que elimina C) e que o problema era a restrição à organização sindical."),
        "Mostre fotos das assembleias no estádio de Vila Euclides (São Bernardo, 1979) e peça que os alunos relacionem as greves à abertura política.",
        "O direito de greve e a liberdade sindical estão garantidos na Constituição de 1988, que encerrou o período de restrições da ditadura.",
        recsp("12"),
        fontes("12")),
    "13": mc(
        "Verbete \"Fronteira\" do *Dicionário do século XXI*, de Jacques Attali (2001): a fronteira é condição antidemocrática da existência das democracias, porque distingue cidadãos de estrangeiros; não há democracia sem território. No entanto, as fronteiras perdem o sentido para mercadorias, capitais, pessoas e informações que as atravessam. As nações não podem mais ser definidas por fronteiras rígidas; será preciso construir nações sem fronteiras, com filiação a várias comunidades, voto múltiplo e \"multilealdade\".\n\nAo analisar de forma crítica a relação entre democracia, cidadania e fronteira, o texto apresenta a necessidade de quê?",
        "O autor critica o modelo em que a nação é definida por fronteiras rígidas e propõe **nações sem fronteiras**, com várias filiações e voto múltiplo. Isso é uma mudança profunda na forma de organizar o Estado nacional: a **reestruturação efetiva do Estado-nação**. Resposta **A**.",
        {"B": "O texto não trata de controlar os mercados; ele diz que mercadorias e capitais já atravessam as fronteiras.",
         "C": "Voto censitário (por renda) não é tema do texto; ele propõe voto múltiplo.",
         "D": "O texto propõe \"multilealdade\", o oposto de garantir lealdade a uma só nação.",
         "E": "O texto defende flexibilizar os territórios, não afirmá-los na Constituição."},
        "O autor quer manter as fronteiras como estão ou mudar a forma como as nações se organizam? O que significa \"multilealdade\"?",
        recs("13"),
        [cl(GEO, ORG, POSGF, "Globalização, fronteiras e Estado-nação"),
         cl(SOC, CSOC, "Poder, Estado e cidadania", "Cidadania e nacionalidade")],
        prof("13",
             "identificar a proposta do autor de reestruturar o Estado-nação diante da globalização.",
             "o texto termina com uma proposta clara: nações sem fronteiras, voto múltiplo, multilealdade.",
             "o texto tem frases paradoxais (\"condição antidemocrática das democracias\"); o aluno precisa chegar à proposta final."),
        "Discuta com a turma: um imigrante que vive há anos no Brasil deveria votar aqui? E no país de origem? Relacione com a ideia de voto múltiplo.",
        "A circulação de pessoas entre países e o direito de voto de imigrantes seguem em debate em muitas democracias.",
        recsp("13"),
        fontes("13")),
    "14": mc(
        "Texto de David Hume (*Investigação acerca do entendimento humano*): o contrário de um fato é sempre possível, porque não implica contradição e o espírito o concebe com a mesma clareza. \"O Sol não nascerá amanhã\" é tão inteligível quanto \"o Sol nascerá amanhã\". Não se pode demonstrar sua falsidade de modo absolutamente preciso; se ela fosse demonstrativamente falsa, implicaria contradição, como pensar que 1 + 1 é diferente de 2.\n\nHume se refere a fatos, eventos que acontecem no mundo. Sobre o conhecimento desses eventos, o que Hume considera?",
        "Hume separa dois tipos de conhecimento:\n\n- **Relações de ideias** (como 1 + 1 = 2): o contrário é contraditório, e podem ser **demonstradas** pelo cálculo.\n- **Questões de fato** (como \"o Sol nascerá amanhã\"): o contrário é possível, então não podem ser demonstradas; dependem da experiência e de um **raciocínio** sobre causa e efeito.\n\nAssim, os fatos exigem previsões obtidas por raciocínio, **distinto do conhecimento baseado em cálculo abstrato**. Resposta **E**.",
        {"A": "Hume diz justamente que os fatos podem ser questionados: o contrário de um fato é sempre possível.",
         "B": "Para Hume, os fatos não acontecem de modo necessário e não permitem um saber do tipo matemático.",
         "C": "Os fatos não são incontestáveis; o texto diz que seu contrário é sempre concebível.",
         "D": "O texto não fala em duas modalidades de prova com conclusões iguais."},
        "Por que o texto compara \"o Sol nascerá amanhã\" com \"1 + 1 = 2\"? Qual dos dois pode ser provado só com o pensamento?",
        recs("14"),
        [cl(FIL, CFIL, "Teoria do conhecimento", "Empirismo de Hume: questões de fato e relações de ideias"),
         cl(FIL, CFIL, "Filosofia moderna", "Crítica à causalidade")],
        prof("14",
             "distinguir, em Hume, o conhecimento dos fatos do conhecimento demonstrativo da matemática.",
             "o exemplo do Sol e o de 1 + 1 = 2 mostram com clareza a diferença.",
             "a alternativa E usa vocabulário abstrato; o aluno precisa perceber que \"cálculo abstrato\" se refere ao exemplo matemático do texto."),
        "Peça que os alunos listem afirmações e as classifiquem: podem ser provadas só pensando (como na matemática) ou dependem de observar o mundo?",
        "Previsões feitas com base em dados, como a do tempo, dependem da regularidade observada no passado, o mesmo problema discutido por Hume.",
        recsp("14"),
        fontes("14")),
    "15": mc(
        "**Texto I** (Copérnico, 1543): o heliocentrismo não é \"meu sistema\", mas a Ordem de Deus.\n\n**Texto II** (Darwin, 1859): não vejo motivo para que as ideias de *A origem das espécies* se choquem com as ideias religiosas.\n\nOs textos mostram a visão de Copérnico e de Darwin sobre a religião e sua relação com a ciência, durante a construção e a consolidação da Modernidade. A comparação entre essas visões expressa, respectivamente, o quê?",
        "**Copérnico:** apresenta sua descoberta científica como a própria **ordem de Deus**: ciência e fé aparecem **articuladas**.\n\n**Darwin:** apenas diz que sua teoria não precisa entrar em choque com a religião; ele não apoia a teoria na fé. A ciência aparece como **pensamento independente**.\n\nResposta **A**.",
        {"B": "Copérnico não coloca o poder secular acima do religioso; ele atribui a descoberta a Deus. E Darwin não defende dogmas católicos.",
         "C": "Copérnico não trata a ciência como autônoma (ele a liga a Deus), e Darwin não submete a razão à fé.",
         "D": "Os textos não comparam moral católica e protestante.",
         "E": "Nenhum dos dois defende autonomia do pensamento religioso nem usa a ciência para promover a fé."},
        "Copérnico diz que o heliocentrismo é de quem? Darwin diz que sua teoria vem de Deus, ou só que não há conflito com a religião?",
        recs("15"),
        [cl(FIL, CFIL, "Filosofia da ciência", "Ciência e religião na Modernidade"),
         cl(HIS, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Revolução Científica")],
        prof("15",
             "comparar a relação entre ciência e fé em Copérnico e em Darwin.",
             "os dois textos são curtíssimos e mostram posições distintas.",
             "a diferença é sutil: Darwin não ataca a religião, mas também não a usa como base; o aluno precisa perceber essa independência."),
        "Mostre uma linha do tempo de 1543 a 1859 e peça que os alunos situem outros momentos da relação entre ciência e Igreja, como o julgamento de Galileu.",
        "A relação entre ciência e religião continua em debate, por exemplo em discussões sobre o ensino da evolução em escolas de alguns países.",
        recsp("15"),
        fontes("15")),
    "16": mc(
        "Texto de Eduardo França Paiva (1998): de todas as capitanias brasileiras, Minas era a mais urbanizada. Não havia ali a hegemonia de um ou dois grandes centros; a região era cheia de vilas e arraiais, grandes e pequenos, com muita gente circulando nas ruas.\n\nAs regiões da América portuguesa tiveram lógicas de ocupação diferentes. Uma explicação para a característica da região descrita no texto está em quê?",
        "Em Minas, a atividade principal era a **mineração do ouro**, uma particularidade econômica: riqueza que se escondia e se contrabandeava com pouco esforço. Para cobrar o **quinto** e evitar o contrabando, a Coroa portuguesa reforçou a **fiscalização**: criou vilas, casas de fundição, intendências, registros e tropas. Essas vilas, somadas ao comércio que abastecia as minas, explicam a forte urbanização. Resposta **D**.",
        {"A": "A urbanização de Minas não se explica por apropriação de influências culturais externas.",
         "B": "A Coroa proibia manufaturas na colônia; a urbanização não veio de produção manufatureira.",
         "C": "A presença de irmandades leigas não explica, sozinha, a formação de vilas e arraiais; a hierarquia da Igreja não era o centro da questão.",
         "E": "Minas teve controle mais rígido da metrópole, e não autonomia administrativa."},
        "Que riqueza atraiu gente para Minas no século XVIII? O que a Coroa fez para garantir a cobrança de impostos sobre ela?",
        recs("16"),
        [cl(HIS, CHIS, "Brasil Colônia", "Mineração e urbanização em Minas Gerais"),
         cl(HIS, ORG, "Formação territorial brasileira", "Fiscalização da Coroa nas minas")],
        prof("16",
             "explicar a urbanização de Minas no século XVIII pela fiscalização da Coroa sobre a mineração.",
             "o texto destaca a quantidade de vilas e arraiais, o que remete ao controle administrativo.",
             "o aluno precisa relacionar urbanização a controle fiscal, e não só à riqueza; a alternativa E diz o contrário do que ocorreu."),
        "Compare em sala, num mapa, as vilas criadas em Minas no século XVIII com a ocupação do litoral açucareiro do Nordeste.",
        "As cidades históricas de Minas Gerais, como Ouro Preto, preservam o traçado urbano do período da mineração e são patrimônio cultural.",
        recsp("16"),
        fontes("16")),
    "17": mc(
        "Texto de Emília Viotti da Costa (2010): a cessação do tráfico condenou a escravidão; mais cedo ou mais tarde ela acabaria, já que a natalidade entre os escravizados era muito baixa e a mortalidade, alta. Era preciso melhorar as condições de vida dos escravizados existentes e, ao mesmo tempo, pensar outra solução para a mão de obra.\n\nEm 1850, a Lei Eusébio de Queirós extinguiu o tráfico transatlântico e evidenciou a falta de mão de obra na lavoura. Para os cafeicultores paulistas, qual medida resolveu de fato esse problema?",
        "Os cafeicultores do oeste paulista passaram a trazer **imigrantes europeus**, sobretudo italianos, com apoio do governo (pagamento de passagens, hospedaria de imigrantes). A imigração forneceu a mão de obra livre para as lavouras de café a partir das últimas décadas do século XIX. Resposta **D**.",
        {"A": "Os fazendeiros, influenciados pelo preconceito da época, preferiram os imigrantes aos trabalhadores livres nacionais.",
         "B": "Com o tráfico proibido, buscar novas fontes de cativos era ilegal; o tráfico interno, do Nordeste para o Sudeste, foi só uma solução temporária.",
         "C": "A economia continuava agroexportadora; a industrialização veio depois e não resolvia a falta de braços na lavoura.",
         "E": "A escravização indígena não foi a solução adotada no café do século XIX."},
        "Quem trabalhou nas fazendas de café de São Paulo no fim do século XIX, depois do fim do tráfico? De onde vieram essas pessoas?",
        recs("17"),
        [cl(HIS, ORG, "Políticas de colonização, migração, imigração e emigração no Brasil nos séculos XIX e XX", "Imigração europeia para o café"),
         cl(HIS, CHIS, "Brasil Império", "Fim do tráfico e transição para o trabalho livre")],
        prof("17",
             "relacionar o fim do tráfico ao incentivo à imigração europeia nas lavouras de café.",
             "o enunciado fala dos cafeicultores paulistas, o que remete à imigração italiana.",
             "a alternativa A parece razoável; o aluno precisa saber que os fazendeiros preferiram imigrantes, por preconceito e por interesse."),
        "Peça que os alunos pesquisem a origem de sobrenomes de famílias da região e relacionem com as ondas de imigração.",
        "Os registros de entrada de imigrantes do século XIX e começo do XX são usados por famílias brasileiras para pedir dupla cidadania.",
        recsp("17"),
        fontes("17")),
    "18": mc(
        "Texto da revista Galileu (2013): imagine uma festa com centenas de pessoas interessantes. Você começa uma conversa, mas logo olha para o lado, perde o foco e começa outra; trinta segundos depois, outra pessoa chama sua atenção, e assim por diante. No fim, você não lembra o nome de ninguém. A internet é mais ou menos assim: cheia de coisas legais e informações relevantes, janelas e mais janelas abertas.\n\nRefletindo sobre meios de comunicação e vida social, o texto associa a internet a um padrão de sociabilidade caracterizado por quê?",
        "Na festa do texto, a pessoa conversa com muita gente, mas **não se aprofunda** em nenhuma conversa e não guarda nem os nomes. A internet é comparada a isso: muitas janelas abertas e pouca atenção a cada uma. O padrão é a **superficialidade das interações**. Resposta **C**.",
        {"A": "Na festa a pessoa conversa com muitas pessoas; o problema não é o isolamento, mas a falta de profundidade.",
         "B": "O texto não diz que os internautas ficam mais intelectualizados; diz que perdem o foco.",
         "D": "O texto não fala de compra e venda nas relações.",
         "E": "O texto não trata de gostos iguais para todos, e sim de atenção dispersa."},
        "Na festa, a pessoa fala com pouca ou muita gente? E o que ela lembra dessas conversas no fim?",
        recs("18"),
        [cl(SOC, CSOC, "Indústria cultural e meios de comunicação", "Internet e sociabilidade"),
         cl(GEO, PROD, GLOB, "Tecnologias de comunicação e vida social")],
        prof("18",
             "interpretar a analogia entre uma festa e a internet como crítica à superficialidade das interações.",
             "a analogia é do cotidiano e o texto deixa claro que nada fica guardado.",
             "a alternativa A atrai quem associa internet a isolamento; o texto, porém, mostra muitas interações, só que rasas."),
        "Peça que os alunos contem, por um dia, quantas vezes trocam de aplicativo ou de janela e discutam o efeito disso na atenção.",
        "O tempo de tela e a atenção dispersa nas redes sociais são temas frequentes de pesquisas e de políticas sobre o uso de celulares em escolas.",
        recsp("18"),
        fontes("18")),
    "19": mc(
        "Texto de Leibniz (*Discurso de metafísica e outros textos*): a substância é um ser capaz de ação; pode ser simples ou composta. A substância simples não tem partes; o composto é a reunião de substâncias simples, as **mônadas** (do grego *monas*, unidade). Os corpos são multiplicidades; as substâncias simples (vidas, almas, espíritos) são unidades. É preciso que haja substâncias simples em toda parte, porque sem elas não haveria compostos nem movimento; por isso, toda a natureza está plena de vida.\n\nPara Leibniz, a substância se refere a algo que é o quê?",
        "Segundo o texto, sem as substâncias simples **não haveria os compostos** (tudo o que existe é formado por elas) **nem o movimento** (a substância é \"um ser capaz de ação\"). Logo, a substância é **essencial na estrutura do que existe** e **contribui para o movimento**. Resposta **E**.",
        {"A": "A substância simples não é complexa: ela não tem partes.",
         "B": "O texto destaca a ação e o movimento, não a permanência ou a estabilidade.",
         "C": "Para Leibniz, é a reunião das simples que gera o composto; não é a simples que se desdobra nele.",
         "D": "A substância simples não tem partes; ela não é simples e múltipla ao mesmo tempo."},
        "O texto diz duas coisas que não existiriam sem as substâncias simples. Quais são?",
        recs("19"),
        [cl(FIL, CFIL, "Filosofia moderna", "Leibniz e as mônadas"),
         cl(FIL, CFIL, "Teoria do conhecimento", "Metafísica e conceito de substância")],
        prof("19",
             "identificar no texto de Leibniz o papel da substância simples como base de tudo o que existe e do movimento.",
             "a frase \"sem as simples não haveria as compostas, nem movimento\" responde à pergunta.",
             "as alternativas misturam simples e composto; o aluno precisa ler com atenção a definição do texto."),
        "Use uma analogia com blocos de montar: o que são as peças e o que é a construção? Discuta os limites da comparação com as mônadas.",
        "A pergunta sobre do que tudo é feito continua presente na ciência, por exemplo na física das partículas.",
        recsp("19"),
        fontes("19")),
    "20": mc(
        "Trecho do diário de Cristóvão Colombo sobre os povos que encontrou na América: devem ser bons serviçais e habilidosos, pois repetem logo o que a gente diz, e creio que depressa se fariam cristãos; pareceu-me que não tinham nenhuma religião. Ao partir, levarei seis deles para Vossas Majestades, para que aprendam a falar.\n\nO documento destaca um aspecto cultural relevante da conquista da América. Qual?",
        "Colombo julga os nativos pelos padrões europeus: acha que não têm religião (porque não são cristãos), que precisam \"aprender a falar\" (a língua europeia) e que serviriam como bons serviçais. Ele propõe **convertê-los e educá-los pelos parâmetros ocidentais**, como se fosse uma **cruzada civilizacional**. Resposta **C**.",
        {"A": "Colombo não se mostra deslumbrado; ele avalia os nativos pela utilidade (serviçais) e pela chance de convertê-los.",
         "B": "O trecho não fala de violência militar, mas de conversão e de ensino.",
         "D": "Levar nativos para a Europa e fazê-los serviçais não é caridade; e o trecho é de Colombo, não de um governo.",
         "E": "Colombo não respeita a diversidade dos indígenas; diz que não têm religião e que devem virar cristãos."},
        "O que Colombo pensa da religião e da língua dos nativos? O que ele quer fazer com eles?",
        recs("20"),
        [cl(HIS, DIV, "A Conquista da América", "Visão do europeu sobre os povos nativos"),
         cl(HIS, DIV, "História dos povos indígenas e a formação sócio-cultural brasileira", "Etnocentrismo na conquista")],
        prof("20",
             "reconhecer no relato de Colombo o etnocentrismo e o projeto de conversão e \"civilização\" dos nativos.",
             "o trecho é curto e mostra com clareza o julgamento de Colombo sobre religião e língua.",
             "a palavra \"cruzada\" pode confundir; o aluno precisa entendê-la no sentido de missão de converter e educar."),
        "Peça que os alunos reescrevam o trecho do ponto de vista de um dos nativos levados para a Espanha.",
        "Povos indígenas das Américas seguem reivindicando o respeito às suas línguas e religiões, negadas desde a conquista.",
        recsp("20"),
        fontes("20")),
}

salvar(PROVA, F)
