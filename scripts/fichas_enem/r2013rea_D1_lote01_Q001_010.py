#!/usr/bin/env python3
"""ENEM 2013, 2ª aplicação, 1º dia (caderno 3 branco): fichas das questões 1 a 10 (Ciências Humanas).

Texto e figuras conferidos nas páginas 2-4 do PDF do INEP (Q4: foto das torres do World Trade Center;
Q9: gráficos de 2005, em forma de pirâmide, e de 2010, em forma de losango).
"""
from base import cl, mc, salvar
from r2013rea_D1_comum import FIL, GEO, HIS, PROVA, SOC, fontes, prof, recs, recsp, registrar

# Links vistos nos resultados do WebSearch (21/12/2026; Firecrawl sem créditos). O Descomplica rotula estas páginas
# como "caderno cinza" da 2ª aplicação, mas o texto e a numeração de Q1-Q10 batem com o caderno 3 branco.
# Letra vista no resultado: Q1 C, Q2 C, Q3 A, Q4 D, Q10 C. Q5-Q9: a busca trouxe o comentário ou o texto da
# alternativa, mas não a letra: sem_letra (resposta refeita aqui).
registrar("1", "ao-longo-das-tres-ultimas-decadas-houve-uma-explosao-de-movimentos-sociais-pelo-mundo/")
registrar("2", "inglaterra-deve-governar-o-mundo-porque-e-melhor-o-poder-deve-ser-usado/")
registrar("3", "embora-o-aspecto-mais-obvio-da-guerra-fria-fosse-o-confronto-militar-e-cada-vez-mais-frenetica-cor/")
registrar("4", "os-eventos-ocorridos-no-dia-11-de-setembro-de-2001-geraram-mudancas-sociais-nos-estados-unidos-que/")
registrar("5", "hobbes-realiza-o-esforco-supremo-de-atribuir-ao-contrato-uma-soberania-absoluta-e-indivisivel/",
          sem_letra=True)
registrar("6", "6332/", sem_letra=True)
registrar("7", "6333/", sem_letra=True)
registrar("8", "outro-lado-atlantico-coisa-e-bem-diferente-classe-media-europeia-nao-esta-acostumada-com/",
          sem_letra=True)
registrar("9", "mudanca-na-distribuicao-das-classes-de-2005-2010-implicou-uma-expressiva-alteracao-no-formato/",
          sem_letra=True)
registrar("10", "ninguem-vive-sem-ocupar-espaco-sem-respirar-sem-alimentar-se-sem-ter-um-teto-para-abrigar-se-e-n/")

ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
AMB = "Os domínios naturais e a relação do ser humano com o ambiente"
CSOC = "Sociologia: conceitos e temas (complemento)"
CHIS = "História: períodos e historiografia (complemento)"
CFIL = "Filosofia: períodos e temas (complemento)"
LIB = "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX e XX"
GEOP = "Geopolítica e conflitos entre os séculos XIX e XX"
POSGF = ("Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos "
         "multilaterais nos séculos XX e XXI")

F = {
    "1": mc(
        "Texto do sociólogo Anthony Giddens (2005): nas três últimas décadas houve uma explosão de movimentos sociais pelo mundo, dos movimentos por direitos civis e feministas dos anos 1960 e 1970 aos antinucleares e ecológicos dos anos 1980 e à campanha pelos direitos homossexuais dos anos 1990. Esse conjunto costuma ser chamado de **novos movimentos sociais**.\n\nQual é uma explicação para a expansão desses novos movimentos sociais nas últimas três décadas?",
        "Os novos movimentos sociais (feministas, ecológicos, LGBT, antinucleares) cresceram em parte porque as **organizações tradicionais de representação** (**partidos e sindicatos**) passaram a ser vistas como incapazes de levar essas pautas adiante. Elas se organizavam em torno de classe e trabalho, e não de identidade, ambiente ou direitos civis. Com a **crise dessas organizações**, as pessoas buscaram outras formas de participação. Resposta **C**.",
        {"A": "As redes de comunicação, como a internet, se expandiram no período e ajudaram a organizar movimentos; não eram frágeis.",
         "B": "Se os direitos sociais estivessem garantidos, haveria menos motivo para mobilização; e as pautas dos novos movimentos vão além de educação e previdência.",
         "D": "Os novos movimentos atuam dentro das democracias, com eleições e parlamentos funcionando; o texto não fala em instabilidade dessas instituições.",
         "E": "O crescimento das grandes empresas não explica, sozinho, o surgimento de movimentos feministas, de direitos civis ou de direitos homossexuais."},
        "Os movimentos citados (feminista, ecológico, direitos civis) não se organizam pelo trabalho. Que organizações tradicionais representavam as pessoas antes, e por que elas não davam conta dessas pautas?",
        recs("1"),
        [cl(SOC, CSOC, "Movimentos sociais", "Novos movimentos sociais"),
         cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "Crise da representação política tradicional")],
        prof("1",
             "explicar o surgimento dos novos movimentos sociais pela crise das formas tradicionais de representação.",
             "o texto lista movimentos ligados a identidade, ambiente e direitos civis, diferentes das lutas sindicais.",
             "o aluno precisa relacionar a expansão dos movimentos a uma causa política que o texto não diz; as alternativas A e D descrevem o contrário do que ocorreu."),
        "Peça que os alunos listem movimentos sociais atuais e classifiquem cada um como ligado a classe e trabalho ou a identidade, ambiente e direitos civis.",
        "Movimentos ligados a gênero, ambiente e direitos civis seguem atuando no Brasil e no mundo, muitas vezes fora de partidos e sindicatos.",
        recsp("1"),
        fontes("1")),
    "2": mc(
        "Texto de Edward Said (*Cultura e imperialismo*, 1995): resume o discurso de que a Inglaterra deve governar o mundo porque é a melhor; de que seus concorrentes não são dignos; de que suas colônias devem crescer ligadas a ela; e de que os ingleses dominam porque têm o poder (industrial, tecnológico, militar, moral) e os outros são inferiores.\n\nO texto reproduz argumentos usados pelas potências europeias para dominar regiões da África e da Ásia a partir de 1870. Esses argumentos apresentavam as ações imperialistas como parte de quê?",
        "O discurso do texto apresenta os europeus como **superiores** e os povos dominados como **inferiores**. Daí vinha a justificativa de que os europeus teriam o dever de levar a \"civilização\" (sua técnica, sua moral, sua cultura) aos outros povos. Essa ideia, usada para encobrir a exploração econômica, ficou conhecida como **missão civilizatória** (o \"fardo do homem branco\"). Resposta **C**.",
        {"A": "Cruzada religiosa é uma guerra por motivo de fé, como as da Idade Média; o texto fala de superioridade industrial, militar e moral, não de religião.",
         "B": "A catequese, ligada à colonização dos séculos XVI e XVII, não é o argumento do texto, que se apoia na suposta superioridade do colonizador.",
         "D": "A expansão comercial ultramarina corresponde às Grandes Navegações (séculos XV e XVI), não ao imperialismo de 1870.",
         "E": "Multiculturalismo valoriza a diversidade de culturas; o texto faz o oposto, ao chamar os outros povos de inferiores."},
        "O texto diz que uns são superiores e outros inferiores. Que \"dever\" os europeus diziam ter em relação aos povos que consideravam inferiores?",
        recs("2"),
        [cl(HIS, ORG, GEOP, "Imperialismo e partilha da África e da Ásia"),
         cl(HIS, CHIS, "Idade Moderna", "Neocolonialismo do século XIX")],
        prof("2",
             "reconhecer no discurso de superioridade europeia a justificativa da missão civilizatória.",
             "o texto deixa clara a oposição \"nós, superiores\" e \"elas, inferiores\".",
             "as alternativas A, B e D descrevem formas de expansão de outros períodos; o aluno precisa situar o imperialismo de 1870."),
        "Mostre charges do fim do século XIX sobre a partilha da África e peça que os alunos identifiquem como os europeus representavam a si mesmos e aos africanos.",
        "Debates sobre a devolução de obras levadas da África e da Ásia por potências coloniais aparecem com frequência em museus europeus.",
        recsp("2"),
        fontes("2")),
    "3": mc(
        "Texto de Eric Hobsbawm (*Era dos extremos*, 1999): embora o aspecto mais óbvio da Guerra Fria fosse o confronto militar e a corrida armamentista, esse não foi seu grande impacto; as armas nucleares nunca foram usadas, e as consequências políticas foram muito mais evidentes.\n\nO conflito entre as superpotências teve sua expressão mais marcante em quê?",
        "A Guerra Fria opôs **Estados Unidos** (capitalismo) e **União Soviética** (socialismo). A principal consequência política foi a divisão do mundo em **dois blocos** de influência, cada um em torno de uma superpotência: a **ordem bipolar**. Resposta **A**.",
        {"B": "A integração regional (como a União Europeia ampliada e o Mercosul) se acelerou sobretudo depois do fim da Guerra Fria.",
         "C": "Durante a Guerra Fria, as superpotências apoiaram regimes autoritários aliados, como as ditaduras na América Latina e no Leste Europeu.",
         "D": "O fundamentalismo islâmico ganhou destaque em outro contexto e não foi a expressão principal da disputa entre as superpotências.",
         "E": "Movimentos nacionalistas, como os de independência na África e na Ásia, ganharam força durante a Guerra Fria."},
        "Quais eram as duas superpotências da Guerra Fria? O que aconteceu com os outros países em relação a elas?",
        recs("3"),
        [cl(HIS, ORG, GEOP, "Guerra Fria e ordem bipolar"),
         cl(GEO, ORG, POSGF, "Ordem mundial bipolar")],
        prof("3",
             "identificar a bipolaridade como a principal consequência política da Guerra Fria.",
             "o texto descarta o confronto militar e aponta para as consequências políticas.",
             "as alternativas C e E trazem fatos que ocorreram no período ao contrário do que dizem; o aluno precisa conhecer o contexto."),
        "Peça que os alunos pintem num mapa-múndi os países alinhados a cada bloco na década de 1960 e discutam os países que tentaram ficar de fora.",
        "O fim da ordem bipolar, com a dissolução da União Soviética em 1991, é usado até hoje como marco para estudar a ordem mundial atual.",
        recsp("3"),
        fontes("3")),
    "4": mc(
        "Foto de 2001 (AP Wide World Photos): as torres do World Trade Center, em Nova York, soltando fumaça, com um avião se aproximando.\n\nOs eventos de 11 de setembro de 2001 geraram mudanças sociais nos Estados Unidos. Que mudanças foram essas?",
        "Os atentados de 11 de setembro foram assumidos pela **Al-Qaeda**, grupo terrorista que se dizia islâmico. Nos Estados Unidos, cresceu a desconfiança contra pessoas de **origem árabe** e de **religião muçulmana**, com casos de agressão, vigilância e discriminação, mesmo contra quem não tinha qualquer ligação com o terrorismo. Resposta **D**.",
        {"A": "Depois dos atentados, os Estados Unidos ampliaram a presença no exterior (guerras no Afeganistão e no Iraque), o oposto do isolacionismo.",
         "B": "O patriotismo cresceu depois dos atentados, com bandeiras nas ruas e apoio ao governo.",
         "C": "A xenofobia e a tensão entre Ocidente e mundo islâmico aumentaram, não diminuíram.",
         "E": "A popularidade do presidente George W. Bush subiu logo depois dos atentados."},
        "Quem assumiu os atentados? Como isso afetou a forma como parte dos norte-americanos passou a ver os imigrantes árabes e os muçulmanos?",
        recs("4"),
        [cl(HIS, ORG, POSGF, "Terrorismo e o 11 de setembro"),
         cl(SOC, CSOC, "Relações étnico-raciais", "Xenofobia e preconceito religioso")],
        prof("4",
             "relacionar os atentados de 11 de setembro ao aumento do preconceito contra árabes e muçulmanos nos Estados Unidos.",
             "a foto é conhecida e as alternativas A, B, C e E dizem o contrário do que ocorreu.",
             "o aluno precisa conhecer as reações da sociedade norte-americana após os atentados."),
        "Proponha uma discussão sobre generalização: por que culpar todo um grupo pelo ato de alguns é uma forma de preconceito?",
        "Os atentados de 11 de setembro de 2001, citados na questão, marcaram o início da chamada \"guerra ao terror\" dos Estados Unidos.",
        recsp("4"),
        fontes("4")),
    "5": mc(
        "Texto de J. J. Chevallier sobre Thomas Hobbes: Hobbes atribui ao contrato uma soberania absoluta e indivisível. Por um único ato, os homens se constituem em sociedade política e se submetem a um soberano. O contrato não é feito com o soberano, mas entre os próprios homens: entre si, eles renunciam, em favor do soberano, a todo direito e toda liberdade nocivos à paz.\n\nA proposta de organização da sociedade apresentada no texto está fundamentada em quê?",
        "No contrato de Hobbes, cada pessoa **abre mão** de direitos e liberdades (seus **interesses individuais**) para evitar a guerra de todos contra todos. É esse acordo entre os próprios homens que dá **legitimidade** ao poder do soberano. Resposta **B**: abdicação dos interesses individuais e legitimidade do governo.",
        {"A": "A obediência ao soberano é consequência do contrato, não seu fundamento; o fundamento é a renúncia feita pelos próprios homens.",
         "C": "Hobbes não fala em representatividade do monarca, nem em alterar direitos civis; os homens renunciam a direitos em favor do soberano.",
         "D": "Hobbes defende um poder absoluto, não um poder democrático.",
         "E": "Não há parlamento nem mobilização popular no modelo de Hobbes; o poder fica todo com o soberano."},
        "Segundo o texto, o que os homens fazem entre si para criar a sociedade política? E o que isso dá ao soberano?",
        recs("5"),
        [cl(FIL, CFIL, "Filosofia política", "Contratualismo de Hobbes"),
         cl(FIL, ORG, "Cidadania e democracia na Antiguidade", "Estado e direitos do cidadão a partir da Idade Moderna")],
        prof("5",
             "identificar a renúncia aos direitos individuais como fundamento da legitimidade do soberano em Hobbes.",
             "o texto diz claramente que os homens renunciam, entre si, a direitos e liberdades.",
             "a alternativa A parece certa por falar em soberano, mas inverte causa e consequência; D e E atribuem a Hobbes ideias democráticas."),
        "Compare em sala os contratos de Hobbes, Locke e Rousseau numa tabela: o que cada pessoa entrega e o que recebe em troca.",
        "A discussão entre segurança e liberdade individual, central em Hobbes, aparece em debates atuais sobre vigilância e uso de dados pessoais.",
        recsp("5"),
        fontes("5")),
    "6": mc(
        "Texto de Gelson Fonseca Jr. (2010): a concepção multilateral de justiça tem dois pilares. O primeiro é a ideia de que a relação entre Estados se baseia na **igualdade jurídica**; o segundo, a de que a Carta da ONU deveria promover os direitos humanos e o progresso social. Do primeiro pilar vêm as normas de **não intervenção**, de **respeito à integridade territorial** e de **não ingerência**.\n\nNessa concepção, o cumprimento dessas normas é a condição indispensável para efetivar qual aspecto político?",
        "Não intervenção, respeito ao território e não ingerência significam que **nenhum Estado pode mandar nos assuntos internos de outro**. Isso garante que cada país decida por si mesmo dentro do seu território: a **soberania nacional**. Resposta **C**.",
        {"A": "Voto censitário (votar conforme a renda) é regra eleitoral interna, sem relação com as normas entre Estados.",
         "B": "Sufrágio universal também é regra interna de cada país; as normas do texto tratam da relação entre países.",
         "D": "Nacionalismo separatista ameaça a integridade territorial, que as normas do texto querem proteger.",
         "E": "Presidencialismo é uma forma de governo interna; as normas do texto valem para qualquer forma de governo."},
        "Não intervenção e respeito ao território protegem o quê de cada país? Quem decide os assuntos internos de um país quando essas normas são cumpridas?",
        recs("6"),
        [cl(GEO, ORG, POSGF, "Organismos multilaterais e soberania"),
         cl(SOC, CSOC, "Poder, Estado e cidadania", "Soberania do Estado")],
        prof("6",
             "relacionar as normas de não intervenção e de integridade territorial à soberania nacional.",
             "as normas listadas no texto são a própria definição de soberania nas relações entre Estados.",
             "as alternativas A, B e E tratam de organização política interna; o aluno precisa perceber que o texto fala da relação entre países."),
        "Peça que os alunos procurem na Carta da ONU os artigos sobre igualdade soberana dos Estados e não intervenção e discutam um caso em que foram invocados.",
        "Conflitos recentes entre países são discutidos na ONU com base nos princípios de soberania e de integridade territorial.",
        recsp("6"),
        fontes("6")),
    "7": mc(
        "**Texto I** (Leo Huberman): o aparecimento da máquina a vapor foi o nascimento do sistema fabril em grande escala, com enorme aumento na produção e nos lucros; eram forças abrindo um novo mundo.\n\n**Texto II** (Miriam Moreira Leite): os edifícios das fábricas se adaptavam mal à concentração de mão de obra, reunida para longos dias de trabalho em situação árdua e insalubre; o trabalho nas fábricas destruiu o sistema doméstico de produção, e homens, mulheres e crianças deixavam suas casas para trabalhar em fábricas.\n\nQuais são, respectivamente, as estratégias dos textos para abordar o impacto da Revolução Industrial?",
        "**Texto I:** destaca a máquina a vapor, o sistema fabril e o aumento da produção: **acentua as inovações tecnológicas**.\n\n**Texto II:** fala das condições nas fábricas, da jornada longa, do fim do trabalho em casa e do trabalho de mulheres e crianças: **prioriza as mudanças no mundo do trabalho**.\n\nResposta **B**.",
        {"A": "O Texto II não se detém no trabalho doméstico; ele mostra a destruição desse sistema e se concentra no trabalho fabril.",
         "C": "O Texto I não debate consequências sociais; ele exalta a técnica e a produção. E o Texto II critica, não valoriza, a nova organização do trabalho.",
         "D": "O Texto I fala de produção e lucros, não de ganhos sociais; o Texto II trata de perdas no trabalho, não de perdas culturais.",
         "E": "O Texto II mostra grandes transformações sociais, e o Texto I não critica os avanços tecnológicos."},
        "Sublinhe as palavras principais de cada texto. O Texto I fala mais de máquinas ou de pessoas? E o Texto II?",
        recs("7"),
        [cl(HIS, PROD, "Revolução Industrial", "Sistema fabril e máquina a vapor"),
         cl(SOC, CSOC, "Trabalho e sociedade", "Condições de trabalho nas fábricas")],
        prof("7",
             "comparar o foco de dois textos sobre a Revolução Industrial: técnica no primeiro e trabalho no segundo.",
             "os dois textos são curtos e têm focos bem diferentes.",
             "as alternativas combinam uma descrição certa de um texto com uma errada do outro; o aluno precisa conferir as duas partes."),
        "Peça que os alunos escrevam um terceiro texto sobre a Revolução Industrial com outro foco (por exemplo, o crescimento das cidades) e comparem com os dois da questão.",
        "Mudanças tecnológicas no trabalho, como a automação e os aplicativos, reacendem debates parecidos com os da Revolução Industrial.",
        recsp("7"),
        fontes("7")),
    "8": mc(
        "Texto de Augusto Setti (revista Época, 2013): do outro lado do Atlântico a coisa é bem diferente; a classe média europeia não está acostumada com a moleza: lava a roupa no tanque, cozinha, vai à padaria buscar o próprio pão e abastece o carro com as próprias mãos.\n\nA diferença entre esses costumes e os da classe média brasileira é consequência de quê, no Brasil?",
        "Na Europa, o trabalho doméstico e de serviços é caro, então a classe média faz as próprias tarefas. No Brasil, há **mão de obra barata** (empregadas domésticas, frentistas, entregadores) e uma **herança patriarcal** e escravista em que ser servido é sinal de status. Por isso a classe média brasileira costuma delegar essas tarefas. Resposta **D**.",
        {"A": "A automação das fábricas não explica por que a classe média brasileira não lava a própria roupa ou não abastece o próprio carro.",
         "B": "A concessão de direitos sociais encarece a mão de obra; o costume do texto se explica pela mão de obra barata.",
         "C": "A abertura do mercado e a modernização não explicam o hábito de ser servido em casa e nos serviços.",
         "E": "A estabilidade econômica e a industrialização não explicam a disponibilidade de trabalhadores para serviços domésticos."},
        "Por que um europeu de classe média enche o próprio tanque de gasolina e um brasileiro, em geral, não? Pense no custo de contratar alguém e na história do trabalho doméstico no Brasil.",
        recs("8"),
        [cl(SOC, CSOC, "Desigualdade e estratificação social", "Trabalho doméstico e herança patriarcal"),
         cl(SOC, CSOC, "Trabalho e sociedade", "Mão de obra barata nos serviços")],
        prof("8",
             "explicar diferenças de hábitos da classe média pela oferta de mão de obra barata e pela herança patriarcal no Brasil.",
             "o texto descreve tarefas domésticas e de serviços, o que aponta para o trabalho doméstico.",
             "o aluno precisa ligar um hábito do dia a dia a uma explicação histórica e social; as outras alternativas falam de economia e indústria."),
        "Peça que os alunos pesquisem a história do trabalho doméstico no Brasil, da escravidão à legislação recente.",
        "A divisão do trabalho doméstico e os direitos de quem trabalha em casas de família seguem em debate no Brasil.",
        recsp("8"),
        fontes("8")),
    "9": mc(
        "Gráfico \"Classes sociais no Brasil (2005-2010)\" (Cetelem-Ipsos): em **2005** o desenho é uma **pirâmide**, com as classes AB (26,4 milhões, 15%) no topo, a classe C (62,7 milhões, 34%) no meio e as classes DE (92,9 milhões, 51%) na base mais larga; população de 182 milhões. Em **2010** o desenho vira um **losango**: AB 42,2 milhões (22%), C 101,7 milhões (53%), a parte mais larga, e DE 47,9 milhões (25%); população de 192 milhões.\n\nA mudança no formato do gráfico está associada a qual processo?",
        "Entre 2005 e 2010, as classes DE passaram de 51% para 25%, e a classe C, de 34% para 53%. Milhões de pessoas subiram de renda e passaram a **consumir mais** (eletrodomésticos, carros, serviços). Esse aumento do consumo das famílias dentro do país é a **expansão do mercado interno**. Resposta **A**.",
        {"B": "O gráfico mostra a base diminuindo e o meio crescendo: a renda ficou menos concentrada, não mais.",
         "C": "Uma crise prolongada derrubaria a renda; o gráfico mostra o contrário, com a classe C crescendo.",
         "D": "A população cresceu pouco (de 182 para 192 milhões); a mudança de formato vem da mudança de renda, não do crescimento demográfico.",
         "E": "A queda das classes DE indica que as políticas de distribuição de renda tiveram efeito, não que fracassaram."},
        "Compare as porcentagens de 2005 e 2010. Que grupo cresceu mais? O que essas pessoas passaram a fazer com a renda maior?",
        recs("9"),
        [cl(GEO, PROD, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Ascensão da classe C e mercado interno"),
         cl(SOC, CSOC, "Desigualdade e estratificação social", "Leitura de gráfico de estratificação social")],
        prof("9",
             "ler a mudança no formato do gráfico (pirâmide para losango) e associá-la à expansão do mercado interno.",
             "os números mostram com clareza a queda das classes DE e o crescimento da classe C.",
             "o aluno precisa passar da leitura do gráfico para uma consequência econômica; D atrai quem olha só para a população total."),
        "Peça que os alunos desenhem os dois gráficos em papel quadriculado usando as porcentagens e comparem os formatos.",
        "A distribuição de renda no Brasil é acompanhada por pesquisas do IBGE, que mostram como as faixas de renda mudam ao longo dos anos.",
        recsp("9"),
        fontes("9")),
    "10": mc(
        "Texto de Arlete Moysés Rodrigues (2006): ninguém vive sem ocupar espaço, respirar, se alimentar e ter um teto e, na Modernidade, sem o que se incorporou à vida cotidiana (luz, telefone, televisão, rádio, refrigeração dos alimentos). A humanidade não vive sem ocupar espaço e sem usar cada vez mais intensamente as riquezas naturais, que são apropriadas privadamente.\n\nO texto defende que duas mudanças provocadas pela ação humana na Modernidade são quais?",
        "O texto cita **novas tecnologias** incorporadas ao cotidiano e à produção (luz, telefone, refrigeração) e o uso **cada vez mais intenso** das riquezas naturais, o que **acelera os problemas ambientais**. Resposta **C**: incorporação de novas tecnologias no processo produtivo e aceleração dos problemas ambientais.",
        {"A": "O texto fala em escala da humanidade, não em problemas ambientais restritos à escala local.",
         "B": "O texto diz que as riquezas naturais são apropriadas privadamente, não usadas de forma pública.",
         "D": "O texto não trata do uso de mão de obra nas unidades produtivas.",
         "E": "O texto aponta uso cada vez mais intenso dos recursos, não desaceleração da produção."},
        "Que objetos da Modernidade o texto lista? E o que ele diz sobre o uso das riquezas naturais: está aumentando ou diminuindo?",
        recs("10"),
        [cl(GEO, AMB, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Tecnologia e apropriação dos recursos naturais"),
         cl(GEO, AMB, "As questões ambientais contemporâneas", "Intensificação dos problemas ambientais")],
        prof("10",
             "identificar no texto a relação entre novas tecnologias e intensificação do uso dos recursos naturais.",
             "o texto traz exemplos concretos de tecnologias e diz que o uso dos recursos é cada vez mais intenso.",
             "as alternativas B e E contradizem detalhes do texto (apropriação privada, uso crescente); é preciso ler com atenção."),
        "Peça que os alunos listem os aparelhos que usam num dia e pesquisem de que recursos naturais cada um depende.",
        "O aumento do consumo de energia e de recursos naturais está no centro dos debates sobre mudanças climáticas.",
        recsp("10"),
        fontes("10")),
}

salvar(PROVA, F)
