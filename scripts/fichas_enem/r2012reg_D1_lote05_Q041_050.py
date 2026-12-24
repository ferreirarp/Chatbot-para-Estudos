#!/usr/bin/env python3
"""ENEM 2012, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 41 a 50
(Q41-45 Ciências Humanas; Q46-50 Ciências da Natureza)."""
from base import cl, mc, salvar
from r2012reg_D1_comum import BIO, FIS, GEO, HIS, PROVA, QUI, SOC, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 24/12/2026 (endereços da lista docs/status/listas/descomplica_2012_D1.txt).
# Em todas as 10, a frase "A resposta correta da questão N do primeiro dia do Enem 2012 (caderno azul) é a alternativa X"
# traz o número certo da questão e a letra do gabarito oficial.
registrar("41", "fugindo-luta-de-classes-nossa-organizacao-sindical-tem-sido-um-instrumento-de-harmonia/")
registrar("42", "o-uso-da-agua-aumenta-de-acordo-com-as-necessidades-da-populacao-no-mundo-porem-diferentemente/")
registrar("43", "a-letra-dessa-cancao-reflete-elementos-identitarios-que-representam-a/")
registrar("44", "proximo-da-igreja-dedicada-sao-goncalo-nos-deparamos-com-uma-impressionante-multidao-que-dancava/")
registrar("45", "na-charge-faz-se-referencia-a-uma-modificacao-produtiva-ocorrida-na-agricultura-uma-contradicao/")
registrar("46", "para-diminuir-o-acumulo-de-lixo-e-o-desperdicio-de-materiais-de-valor-economico/")
registrar("47", "um-dos-problemas-ambientais-vivenciados-pela-agricultura-hoje-em-dia-e-a-compactacao-do-solo/")
registrar("48", "o-milho-transgenico-e-produzido-a-partir-da-manipulacao-do-milho-original/")
registrar("49", "producao-mundial-de-alimentos-poderia-se-reduzir-40-da-atual/")
registrar("50", "os-carrinhos-de-brinquedo-podem-ser-de-varios-tipos-dentre-eles-ha-os-movidos-a-corda/")

AMB = "Os domínios naturais e a relação do ser humano com o ambiente"
PROD = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
CHIS = "História: períodos e historiografia (complemento)"
CSOC = "Sociologia: conceitos e temas (complemento)"
ECO = "Ecologia e ciências ambientais"
MOL = "Moléculas, células e tecidos"
QAMB = "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente"
QCAR = "Compostos de Carbono"
MOV = "O movimento, o equilíbrio e a descoberta de leis físicas"
ENER = "Energia, trabalho e potência"
CGEO = "Geografia: conceitos e população (complemento)"

F = {
    "41": mc(
        "Texto de W. Falcão (*Boletim do Ministério do Trabalho, Indústria e Comércio*, 1941): fugindo à luta de classes, a organização sindical brasileira tem sido um instrumento de harmonia e de cooperação entre o capital e o trabalho; não se limitou a um sindicalismo puramente \"operário\", que levaria à luta contra o \"patrão\", como aconteceu em outros países. O enunciado lembra que o documento é oficial, da época do Estado Novo (1937-1945).\n\nA pergunta: que concepção de organização sindical o documento apresenta?",
        "No Estado Novo, os sindicatos eram controlados pelo Ministério do Trabalho e deviam colaborar com o governo. O texto rejeita a \"luta de classes\" e fala em \"harmonia e cooperação entre o capital e o trabalho\". A ideia é que trabalhadores e patrões cheguem a acordos com a mediação do Estado, em vez de entrar em confronto. A concepção **orienta a busca do consenso entre trabalhadores e patrões**. Resposta **C**.",
        {"A": "O texto propõe evitar a luta de classes, mas nenhuma organização sindical consegue \"eliminar\" todos os conflitos nas fábricas; o documento fala de orientação, não de fim dos conflitos.",
         "B": "O texto não fala em limitar os direitos dos patrões; fala em cooperação entre as duas partes.",
         "D": "O texto não trata de estrangeiros nos sindicatos.",
         "E": "No Estado Novo, o Estado assumiu um papel central nas relações de trabalho; foi nessa época que se criou a CLT."},
        "O texto fala em \"luta\" ou em \"harmonia e cooperação\" entre patrões e trabalhadores?",
        recs("41"),
        [cl(HIS, CHIS, "Era Vargas", "Estado Novo e o sindicalismo oficial"),
         cl(SOC, CSOC, "Trabalho e sociedade", "Corporativismo e conciliação entre capital e trabalho")],
        prof("41",
             "identificar a concepção corporativista de sindicato do Estado Novo, voltada à conciliação entre patrões e trabalhadores.",
             "as palavras \"harmonia\" e \"cooperação\" do texto levam direto a C.",
             "A atrai por exagerar a ideia do texto; o aluno precisa notar a diferença entre buscar consenso e eliminar todo conflito.",
             "A H22 pede analisar as lutas sociais e conquistas obtidas no que se refere às mudanças nas legislações ou nas políticas públicas; aqui o passo decisivo é ver que a política trabalhista de Vargas trouxe direitos, mas também buscou controlar os sindicatos e substituir o conflito pela conciliação sob tutela do Estado."),
        "Compare o texto de 1941 com um trecho de um manifesto operário do início do século XX (anarquista ou comunista). Peça que os alunos digam como cada um vê a relação entre patrão e trabalhador.",
        "A CLT, criada em 1943, durante o Estado Novo, continua sendo a base das leis trabalhistas brasileiras, com mudanças como a reforma trabalhista de 2017.",
        recsp("41"),
        fontes("41")),
    "42": mc(
        "Texto de W. Teixeira e outros (*Decifrando a Terra*): o uso da água cresce com as necessidades da população, mas, ao contrário do que se poderia imaginar, o consumo de água no século XX cresceu duas vezes mais que a população.\n\nA pergunta: que estratégia socioespacial pode ajudar a mudar essa lógica de uso da água?",
        "O problema do texto é que o consumo de água cresce mais rápido que a população: cada pessoa, cada fábrica e cada lavoura usam cada vez mais água. Uma forma de mudar isso é aproveitar a mesma água mais de uma vez: tratar o esgoto ou a água usada e reaproveitá-la na indústria, na irrigação, na limpeza. A estratégia é a **ampliação de sistemas de reutilização hídrica**. Resposta **A**.",
        {"B": "A irrigação por aspersão gasta muita água; expandi-la aumentaria o consumo, e não o reduziria.",
         "C": "Controlar o desmatamento protege nascentes e rios, mas não muda a forma como a água é consumida, que é o problema do texto.",
         "D": "Técnicas tradicionais de produção não garantem, por si, menor consumo de água.",
         "E": "Produtos orgânicos evitam agrotóxicos, mas o cultivo orgânico também usa água; o incentivo não trata do consumo."},
        "Qual alternativa faz a mesma água servir mais de uma vez?",
        recs("42"),
        [cl(GEO, AMB, "As questões ambientais contemporâneas", "Consumo e reúso da água"),
         cl(GEO, AMB, "Origem e evolução do conceito de sustentabilidade", "Gestão sustentável dos recursos hídricos")],
        prof("42",
             "reconhecer o reúso da água como estratégia para conter o crescimento do consumo.",
             "B aumenta o consumo e se elimina logo; A é a única que trata diretamente do uso da água.",
             "C atrai porque proteger florestas também protege a água; o aluno precisa ver que a pergunta é sobre a lógica do consumo, e não sobre a oferta.",
             "A H29 pede reconhecer a função dos recursos naturais na produção do espaço geográfico, relacionando-os com as mudanças provocadas pelas ações humanas; aqui o passo decisivo é ver que o consumo crescente de água é uma escolha da sociedade e pode ser mudado por técnicas como o reúso."),
        "Peça que os alunos listem, em casa, usos de água que poderiam ser feitos com água reaproveitada (por exemplo, a da máquina de lavar para lavar o quintal). Depois discuta o reúso em escala de cidade e de indústria.",
        "A crise hídrica de 2014 e 2015 em São Paulo levou ao debate sobre o reúso de água em cidades e indústrias.",
        recsp("42"),
        fontes("42")),
    "43": mc(
        "Letra de \"A vida de viajante\" (Luiz Gonzaga e Hervê Cordovil, 1953): \"Minha vida é andar / Por esse país / Pra ver se um dia / Descanso feliz / Guardando as recordações / Das terras onde passei / Andando pelos sertões / E dos amigos que lá deixei\".\n\nA pergunta: a letra reflete elementos de identidade que representam o quê?",
        "A canção fala de alguém que passa a vida **andando** pelo país, esperando um dia descansar, e que guarda lembranças das terras e dos amigos que **deixou para trás**. É a vida de quem está sempre se deslocando: a experiência do **migrante**, muito presente na história do Nordeste e na obra de Luiz Gonzaga. Resposta **C**.",
        {"A": "A letra cita os sertões, mas não descreve a natureza; fala do caminho e das lembranças de quem viaja.",
         "B": "A seca não aparece nesse trecho; a letra fala de andar pelo país.",
         "D": "A letra não compara regiões nem fala de desigualdade.",
         "E": "Não há referência a grandes cidades nem a discriminação."},
        "O que a pessoa da canção faz a vida toda? E o que ela guarda das terras por onde passou?",
        recs("43"),
        [cl(HIS, DIV, "Cultura Material e imaterial", "Música popular e identidade nordestina"),
         cl(GEO, CGEO, "População e demografia", "Migrações internas no Brasil")],
        prof("43",
             "identificar na canção de Luiz Gonzaga a experiência do deslocamento vivida pelo migrante.",
             "os versos \"Minha vida é andar\" e \"amigos que lá deixei\" falam diretamente de deslocamento.",
             "B e E atraem quem conhece outras canções de Luiz Gonzaga, como \"Asa Branca\", que falam da seca e da migração forçada; o aluno precisa ficar no trecho dado.",
             "A H11 pede identificar registros de práticas de grupos sociais no tempo e no espaço; aqui o passo decisivo é ler a canção como registro da experiência de muitos nordestinos que passaram a vida migrando pelo país."),
        "Toque a canção para a turma e depois \"Asa Branca\". Peça que os alunos comparem: em qual delas o deslocamento é escolha e em qual é causado pela seca?",
        "O centenário de nascimento de Luiz Gonzaga, o \"Rei do Baião\", nascido em 1912, foi comemorado em 2012, ano desta prova.",
        recsp("43"),
        fontes("43")),
    "44": mc(
        "Relato do viajante francês Le Gentil de la Barbinais sobre uma festa em Salvador, em 1717: perto da igreja de São Gonçalo, uma multidão dançava ao som de violas. Ao ver o vice-rei, cercaram-no e o obrigaram a dançar e pular, algo pouco apropriado para sua idade e posição. Os próprios viajantes tiveram de entrar na dança, e foi curioso ver numa igreja padres, mulheres, frades, cavalheiros e escravos dançando e pulando misturados e gritando \"Viva São Gonçalo do Amarante\".\n\nA pergunta: por que o viajante estranha a festa, que, como outras manifestações religiosas do período colonial, tinha qual característica?",
        "O que espanta o viajante é a **mistura**: na festa, vice-rei, padres, frades, cavalheiros, mulheres e escravos dançam juntos, sem respeitar as posições sociais. Para um europeu, a religião devia ser vivida com hierarquia e solenidade. Mas as festas religiosas coloniais eram momentos em que toda a comunidade participava da devoção ao santo. Elas **afirmavam um sentido comunitário de partilha da devoção**. Resposta **D**.",
        {"A": "A festa, com dança e gritaria dentro da igreja, não seguia a solenidade exigida pela hierarquia católica; por isso o viajante estranha.",
         "B": "O povo obriga o próprio vice-rei a dançar; isso não é submissão à autoridade.",
         "C": "Os padres participam da festa, mas isso não quer dizer que pertencessem às camadas populares.",
         "E": "A festa misturava os grupos por um momento, mas não resolvia os conflitos da escravidão; as relações entre escravos e senhores continuavam desiguais."},
        "Quem estava dançando junto na festa? Por que essa mistura espantaria um europeu daquela época?",
        recs("44"),
        [cl(HIS, DIV, "Cultura Material e imaterial", "Festas religiosas populares no Brasil colonial"),
         cl(HIS, CHIS, "Brasil Colônia", "Religiosidade popular e sociedade colonial")],
        prof("44",
             "reconhecer nas festas religiosas coloniais um sentido comunitário que misturava grupos sociais na devoção.",
             "a lista de participantes (padres, frades, cavalheiros, escravos) mostra a mistura social.",
             "E atrai porque a festa reúne senhores e escravos; o aluno precisa diferenciar a participação conjunta num momento festivo da harmonia nas relações sociais, que não existia.",
             "A H5 pede identificar as manifestações ou representações da diversidade do patrimônio cultural e artístico em diferentes sociedades; aqui o passo decisivo é ver a festa de São Gonçalo como manifestação de uma religiosidade popular própria da colônia, diferente do catolicismo europeu que o viajante conhecia."),
        "Peça que os alunos pesquisem uma festa religiosa popular da própria região (festa junina, folia de reis, festa do padroeiro) e descrevam quem participa e como.",
        "A dança de São Gonçalo ainda é praticada em festas populares de várias regiões do Brasil.",
        recsp("44"),
        fontes("44")),
    "45": mc(
        "Charge de Kayser: duas plantinhas conversam. Uma pergunta: \"Oh, transgênico... dizem que está faltando alimento no mundo. Mas não tinham inventado um tipo de planta que ia acabar com a fome?\". A outra, o transgênico, responde sem graça: \"Ahn... não tô sabendo...\".\n\nA pergunta: que contradição do espaço rural brasileiro, derivada dessa modificação produtiva, a charge sugere?",
        "Os transgênicos foram apresentados como uma tecnologia capaz de produzir mais e acabar com a fome. A produção agrícola de fato cresceu e as **terras cultivadas se expandiram**, mas a fome não acabou. Isso acontece porque grande parte dessa produção é de exportação, feita em grandes propriedades, e porque a fome depende do acesso à renda e à terra, não só da quantidade produzida. A contradição é a **expansão das terras agricultáveis com manutenção das desigualdades sociais**. Resposta **A**.",
        {"B": "A modernização técnica reduziu empregos no campo, mas isso não é o que a charge sugere; a ironia é sobre a fome que continua.",
         "C": "Os transgênicos são ligados à agricultura comercial de grande escala, e não às atividades de subsistência.",
         "D": "A agricultura com transgênicos é, em geral, de monocultura (soja, milho), e não policultora.",
         "E": "O Brasil ampliou, e não reduziu, a exportação de produtos primários como a soja."},
        "O que a primeira planta diz que o transgênico prometia? Essa promessa se cumpriu, segundo a charge?",
        recs("45"),
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Modernização conservadora e transgênicos"),
         cl(SOC, CSOC, "Desigualdade e estratificação social", "Fome e concentração de renda no campo")],
        prof("45",
             "reconhecer a contradição entre o aumento da produção agrícola com novas tecnologias e a permanência da fome e da desigualdade.",
             "a ironia da charge (a promessa de acabar com a fome não se cumpriu) aponta para a desigualdade social.",
             "B descreve uma consequência real da modernização (menos emprego no campo) e atrai; o aluno precisa ligar a resposta à ironia da charge, que é sobre a fome.",
             "A H19 pede reconhecer as transformações técnicas e tecnológicas que determinam as formas de uso e apropriação do espaço rural; aqui o passo decisivo é ver que a nova tecnologia ampliou a área e a produção, mas manteve a estrutura desigual do campo."),
        "Mostre a charge e peça que os alunos respondam: \"se a produção de alimentos aumentou, por que ainda há fome?\". Use as respostas para discutir acesso à renda, à terra e o destino da produção.",
        "O Brasil é um dos maiores produtores mundiais de soja, em grande parte transgênica e destinada à exportação.",
        recsp("45"),
        fontes("45")),
    "46": mc(
        "O texto explica a política dos três erres, adotada internacionalmente para diminuir o lixo, o desperdício de materiais de valor econômico e a exploração de recursos naturais: **Redução**, **Reutilização** e **Reciclagem**.\n\nA pergunta: qual alternativa é um exemplo de reciclagem?",
        "**Reciclar** é transformar o material usado em matéria-prima para um produto novo. **Reutilizar** é usar o mesmo objeto de novo, para a mesma função ou outra, sem desfazê-lo. As latas de alumínio são derretidas e transformadas em **lingotes** (blocos de metal), que viram novas latas ou outras peças: o material é processado e volta ao início da produção. Isso é reciclagem. Resposta **B**.",
        {"A": "A garrafa retornável é lavada e usada de novo sem ser transformada: é reutilização.",
         "C": "O saco plástico é usado de novo, agora para o lixo: é reutilização.",
         "D": "A embalagem limpa é usada de novo para guardar alimentos: é reutilização.",
         "E": "As tiras de PET são cortadas e ganham um novo uso como cerdas, sem que o plástico seja derretido e transformado em matéria-prima: é reaproveitamento (reutilização)."},
        "Em qual alternativa o material é desfeito (derretido) e vira matéria-prima de novo? Nas outras, o objeto só ganha um novo uso?",
        recs("46"),
        [cl(QUI, QAMB, "Mineração e Metalurgia", "Reciclagem do alumínio"),
         cl(BIO, ECO, "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Lixo e a política dos três erres")],
        prof("46",
             "diferenciar reciclagem (transformar o material) de reutilização (usar o objeto de novo).",
             "A, C e D são exemplos claros de reutilização, conhecidos do dia a dia.",
             "E confunde porque o PET é cortado e vira outro objeto; o aluno precisa notar que a reciclagem típica envolve processar o material (derreter, fundir) e que B descreve isso de forma inequívoca.",
             "A H2 pede associar a solução de problemas com o desenvolvimento científico e tecnológico; aqui o passo decisivo é reconhecer a fundição das latas de alumínio como um processo industrial que devolve o material à cadeia produtiva e reduz a extração de minério."),
        "Leve objetos ou fotos (garrafa retornável, lata, saco plástico, vassoura de PET) e peça que os alunos os classifiquem em Redução, Reutilização ou Reciclagem, justificando.",
        "O Brasil recicla quase todas as latas de alumínio para bebidas que consome, com índices acima de 95% nos últimos anos.",
        recsp("46"),
        fontes("46")),
    "47": mc(
        "O texto diz que a compactação do solo, causada pelo tráfego intenso de máquinas cada vez mais pesadas, reduz a produtividade das culturas.\n\nA pergunta: para prevenir a compactação, os pneus dos tratores devem ser substituídos por pneus mais quê?",
        "**Pressão** é a força dividida pela área em que ela se apoia: p = F / A. O peso do trator (a força) não muda com o pneu. Se o pneu for mais **largo**, a área de contato com o solo aumenta, e a mesma força fica distribuída numa área maior: a pressão diminui, e o solo é menos compactado. Resposta **A**.",
        {"B": "Pneus estreitos diminuem a área de contato e, por isso, aumentam a pressão, e não a reduzem.",
         "C": "Pneus largos reduzem a pressão; a alternativa diz o contrário.",
         "D": "Pneus estreitos de fato aumentam a pressão, mas isso pioraria a compactação.",
         "E": "A altura do pneu não muda a área de contato com o solo; o que importa é a largura."},
        "Por que se afunda mais na areia de salto fino do que de chinelo? O que muda entre os dois?",
        recs("47"),
        [cl(FIS, MOV, "Princípios de Pascal, Arquimedes e Stevin: condições de flutuação, relação entre diferença de nível e pressão hidrostática", "Pressão: força por unidade de área"),
         cl(BIO, ECO, "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Compactação do solo na agricultura")],
        prof("47",
             "aplicar a definição de pressão (força por área) a um problema agrícola.",
             "a relação entre área maior e pressão menor é intuitiva para quem já afundou na areia ou na lama.",
             "B e D misturam corretamente parte da relação; o aluno precisa ter certeza de que a pressão é inversamente proporcional à área.",
             "A H19 pede avaliar métodos e procedimentos das ciências naturais que contribuam para solucionar problemas de ordem ambiental ou econômica; aqui o passo decisivo é usar o conceito de pressão para propor uma solução simples para a compactação do solo."),
        "Faça o teste com uma bandeja de areia ou massinha: aperte com a mesma força a ponta de um lápis e a base de um copo. Compare a marca deixada e relacione com p = F / A.",
        "Máquinas agrícolas modernas usam pneus largos, pneus duplos ou esteiras justamente para distribuir o peso e reduzir a compactação do solo.",
        recsp("47"),
        fontes("47")),
    "48": mc(
        "O texto explica que o milho transgênico é produzido pela transferência, para o milho original, de um gene de interesse retirado de um organismo de outra espécie.\n\nA pergunta: a característica de interesse se manifestará em decorrência de quê?",
        "Um gene só produz efeito quando é **expresso**: o DNA é **transcrito** em RNA mensageiro, e esse RNA é **traduzido** nos ribossomos em uma proteína. É a proteína que dá a característica (por exemplo, resistência a uma praga). No milho transgênico, o gene transferido faz parte do **DNA recombinante** (o DNA do milho com o gene novo). A característica aparece pela **tradução do RNA mensageiro sintetizado a partir do DNA recombinante**. Resposta **E**.",
        {"A": "Duplicar o gene só aumenta o número de cópias de DNA; a característica só aparece quando o gene é expresso em proteína.",
         "B": "O RNA que leva a informação para produzir a proteína é o RNA mensageiro; o RNA transportador só carrega aminoácidos.",
         "C": "A proteína nova vem do gene transferido, que está no DNA recombinante; \"DNA não hibridizado\" não descreve o milho transgênico.",
         "D": "A característica nova vem do gene transferido, e não da ativação do DNA original do milho; e o produto direto de um gene é uma proteína, não um carboidrato."},
        "Qual é o caminho de um gene até virar uma característica? DNA, depois qual RNA, depois o quê?",
        recs("48"),
        [cl(BIO, MOL, "Noções sobre células-tronco, clonagem e tecnologia do DNA recombinante", "Transgênicos e DNA recombinante"),
         cl(BIO, MOL, "Noções sobre células-tronco, clonagem e tecnologia do DNA recombinante", "Transcrição e tradução: expressão do gene transferido")],
        prof("48",
             "relacionar a característica de um transgênico à expressão do gene transferido: transcrição em RNA mensageiro e tradução em proteína.",
             "quem conhece a sequência DNA, RNA mensageiro, proteína elimina as outras alternativas.",
             "B confunde RNA mensageiro e RNA transportador; C usa um termo técnico (\"não hibridizado\") que parece correto mas não se aplica.",
             "A H11 pede reconhecer benefícios, limitações e aspectos éticos da biotecnologia, considerando estruturas e processos biológicos envolvidos; aqui o passo decisivo é entender que o transgênico funciona porque o gene de outra espécie é lido pela maquinaria da célula do milho, como qualquer outro gene."),
        "Desenhe no quadro o caminho DNA → RNA mensageiro → proteína → característica e peça que os alunos coloquem, em cada etapa, o que acontece no milho transgênico.",
        "No Brasil, a CTNBio (Comissão Técnica Nacional de Biossegurança) é o órgão que avalia e autoriza o cultivo e a venda de organismos transgênicos.",
        recsp("48"),
        fontes("48")),
    "49": mc(
        "O texto diz que, sem controle de pragas, a produção mundial de alimentos poderia cair para 40% da atual, mas que o uso frequente de agrotóxicos contamina solo, água, ar e alimentos. Biopesticidas, como a piretrina e a coronopilina, são uma alternativa. A figura mostra as fórmulas estruturais das duas substâncias.\n\nA pergunta: que funções orgânicas aparecem ao mesmo tempo nas duas estruturas?",
        "Procure os grupos com oxigênio em cada molécula. Na **piretrina**: há um C=O dentro do anel de cinco carbonos, ligado a dois carbonos (**cetona**), e há um grupo C(=O)–O– ligando as duas partes da molécula (**éster**). Na **coronopilina**: há um C=O no anel de cinco carbonos, entre dois carbonos (**cetona**); um anel com C(=O)–O– (um éster em cadeia fechada, chamado lactona) (**éster**); e um –OH (álcool), que a piretrina não tem. As funções comuns às duas são **cetona e éster**. Resposta **B**.",
        {"A": "Nenhuma das duas tem éter (C–O–C sem carbonila ao lado); o oxigênio ligado a dois carbonos faz parte do grupo éster.",
         "C": "Só a coronopilina tem álcool (–OH); a piretrina não tem.",
         "D": "Nenhuma das duas tem aldeído (C=O na ponta da cadeia, com hidrogênio).",
         "E": "Nenhuma das duas tem éter nem ácido carboxílico (–COOH)."},
        "Em cada molécula, procure: C=O entre dois carbonos (cetona), C=O ao lado de um O ligado a carbono (éster), –OH (álcool). Quais aparecem nas duas?",
        recs("49"),
        [cl(QUI, QCAR, "Principais funções orgânicas", "Reconhecimento de cetona, éster e álcool em fórmulas estruturais"),
         cl(QUI, QAMB, "Química na agricultura e na saúde", "Biopesticidas e agrotóxicos")],
        prof("49",
             "reconhecer as funções orgânicas cetona e éster nas fórmulas estruturais da piretrina e da coronopilina.",
             "as duas moléculas têm grupos C=O bem visíveis nos anéis.",
             "as fórmulas são grandes e o éster da coronopilina está num anel (lactona), o que confunde; o aluno também precisa diferenciar o oxigênio do éster de um éter e notar que o –OH está só em uma das moléculas.",
             "A H24 pede utilizar códigos e nomenclatura da química para caracterizar substâncias; aqui o passo decisivo é ler a fórmula estrutural e identificar, pelo arranjo dos átomos de oxigênio, os grupos funcionais presentes em cada molécula."),
        "Projete as duas fórmulas e peça que os alunos circulem com cores diferentes cada grupo com oxigênio. Depois montem uma tabela de funções presentes em cada molécula e marquem as comuns.",
        "Inseticidas domésticos à base de piretroides, versões sintéticas da piretrina, são comuns no Brasil.",
        recsp("49"),
        fontes("49")),
    "50": mc(
        "O texto descreve um carrinho de brinquedo movido a corda: quando a criança puxa o carrinho para trás, uma mola interna é comprimida; ao ser solto, o carrinho anda enquanto a mola volta à forma inicial.\n\nA pergunta: o mesmo processo de conversão de energia ocorre em quê?",
        "Ao comprimir a mola, a criança armazena **energia potencial elástica**. Quando o carrinho é solto, a mola volta ao normal e essa energia se transforma em **energia cinética** (de movimento). No **estilingue** acontece o mesmo: o elástico esticado guarda energia potencial elástica, que, ao ser solto, vira energia cinética da pedra. Resposta **E**.",
        {"A": "O dínamo transforma energia cinética (de movimento) em energia elétrica.",
         "B": "O freio transforma a energia cinética do carro em calor, pelo atrito.",
         "C": "O motor a combustão transforma energia química do combustível em calor e movimento.",
         "D": "A usina hidrelétrica transforma a energia potencial gravitacional da água em energia cinética e depois em energia elétrica."},
        "Que tipo de energia fica guardada numa mola comprimida ou num elástico esticado? Em que ela se transforma quando eles são soltos?",
        recs("50"),
        [cl(FIS, ENER, "Conceito de energia potencial e de energia cinética", "Energia potencial elástica e energia cinética"),
         cl(FIS, ENER, "Conservação de energia mecânica e dissipação de energia", "Conversões de energia em máquinas e equipamentos")],
        prof("50",
             "identificar a conversão de energia potencial elástica em energia cinética e reconhecê-la no estilingue.",
             "o estilingue é um objeto do cotidiano com elástico, que lembra diretamente a mola.",
             "o aluno precisa saber as conversões de energia de cada alternativa; D atrai porque a hidrelétrica também envolve energia potencial, mas gravitacional, e não elástica.",
             "A H23 pede avaliar possibilidades de geração, uso ou transformação de energia em ambientes específicos; aqui o passo decisivo é identificar o tipo de energia de entrada e de saída em cada equipamento e achar o que repete a conversão do carrinho."),
        "Monte com a turma uma tabela com seis colunas (carrinho, dínamo, freio, motor, hidrelétrica, estilingue) e duas linhas: energia de entrada e energia de saída. Peça que comparem qual coluna é igual à do carrinho.",
        "Brinquedos de corda, estilingues, arcos e trampolins usam o mesmo princípio: armazenar energia potencial elástica e liberá-la como movimento.",
        recsp("50"),
        fontes("50")),
}

salvar(PROVA, F)
