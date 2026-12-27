#!/usr/bin/env python3
"""ENEM 2011, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 41 a 50
(41-45 de Ciências Humanas; 46-50 de Ciências da Natureza)."""
from base import cl, mc, salvar
from r2011reg_D1_comum import BIO, FIS, GEO, HIS, PROVA, QUI, SOC, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 27/12/2026 (endereços da lista docs/status/listas/descomplica_2011_D1.txt).
# Em todas as 10, a frase "A resposta correta da questão N ... é a alternativa X" traz o número certo da questão e a
# letra do gabarito oficial (E A A B A D C E A C).
registrar("41", "consolidacao-regime-democratico-no-brasil-contra-os-extremismos-da-esquerda-e-da-direita-exige/")
registrar("42", "em-meio-turbulencias-vividas-na-primeira-metade-dos-anos-1960-tinha-se-impressao-de-que-ten/")
registrar("43", "imagem-representa-manifestacoes-nas-ruas-da-cidade-rio-de-janeiro-na-primeira-decada-sec/")
registrar("44", "o-organograma-apresenta-os-diversos-atores-que-integram-uma-cadeia-agroindustrial-e-a-intensa/")
registrar("45", "as-migracoes-transnacionais-intensificadas-e-generalizadas-nas-ultimas-decadas-do-seculo-xx/")
registrar("46", "particulas-suspensas-em-um-fluido-apresentam-continua-movimentacao-aleatoria-chamado-movimento/")
registrar("47", "os-personagens-da-figura-estao-representando-uma-situacao-hipotetica-de-cadeia-alimentar/")
registrar("48", "a-producao-de-soro-antiofidico-e-feita-por-meio-da-extracao-da-peconha-de-serpentes/")
registrar("49", "um-paciente-deu-entrada-em-um-pronto-socorro-apresentando-os-seguintes-sintomas/")
registrar("50", "um-dos-problemas-dos-combustiveis-que-contem-carbono/")

PROD = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
CHIS = "História: períodos e historiografia (complemento)"
CSOC = "Sociologia: conceitos e temas (complemento)"
CGEO = "Geografia: conceitos e população (complemento)"
ENER = "Energia, trabalho e potência"
TERM = "O calor e os fenômenos térmicos"
ECO = "Ecologia e ciências ambientais"
IDEN = "Identidade dos seres vivos"
HERED = "Hereditariedade e diversidade da vida"
QENER = "Transformações Químicas e Energia"
QCOT = "Energias Químicas no Cotidiano"

F = {
    "41": mc(
        "Dois documentos. **UDN (1957)**: a consolidação da democracia contra os extremismos de esquerda e de direita exige aprimorar as instituições políticas e fazer reformas corajosas no terreno econômico, financeiro e social. **CGT (1962)**: os trabalhadores devem exigir um governo nacionalista e democrático, com participação dos trabalhadores, para fazer: reforma bancária progressista; **reforma agrária que extinga o latifúndio**; regulamentação da **Lei de Remessas de Lucros**.\n\nA pergunta: para a UDN, as reformas deveriam garantir o livre mercado. Para o CGT, deveriam resultar em quê?",
        "As medidas do CGT mexem com a propriedade: a **reforma agrária** acabaria com o latifúndio, redistribuindo terras, e a **Lei de Remessas de Lucros** limitaria o quanto as empresas estrangeiras poderiam mandar de lucro para fora. Ambas restringem o uso livre da propriedade privada em nome do interesse nacional e social. Resposta **E**.",
        {"A": "O CGT pedia mais ação do Estado (reformas, regulação), e não o fim da intervenção estatal; essa seria uma bandeira próxima do livre mercado.",
         "B": "O manifesto não fala do setor de bens de consumo.",
         "C": "O manifesto trata de bancos, terra e remessas de lucros, e não de controlar o desenvolvimento industrial.",
         "D": "A regulamentação das remessas de lucros limitava o capital estrangeiro, em vez de atraí-lo."},
        "Acabar com o latifúndio e limitar as remessas de lucros: o que essas medidas têm em comum em relação à propriedade?",
        recs("41"),
        [cl(HIS, CHIS, "República populista (1945-1964)", "Reformas de base e disputa política"),
         cl(HIS, ORG, "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX e XX", "Liberais e nacional-reformistas no Brasil")],
        prof("41",
             "comparar os projetos de reforma da UDN e do CGT e identificar o sentido das propostas do CGT.",
             "as medidas do CGT estão listadas no documento.",
             "o aluno precisa ver o que reforma agrária e remessas de lucros têm em comum; A e D combinam com a UDN, e não com o CGT.",
             "A H9 pede comparar o significado histórico-geográfico das organizações políticas e socioeconômicas em escala local, regional ou mundial; aqui o passo decisivo é comparar o sentido de \"reforma\" para duas organizações de projetos opostos."),
        "Divida a turma em dois grupos, UDN e CGT, e peça que cada um defenda o que entende por \"reforma\" e por \"democracia\".",
        "A Lei de Remessas de Lucros foi aprovada em 1962 e regulamentada em 1964, no governo João Goulart.",
        recsp("41"),
        fontes("41")),
    "42": mc(
        "Texto de Leandro Konder (*História das Ideias Socialistas no Brasil*): no início dos anos 1960, parecia que a esquerda se fortalecia na cultura. O Centro Popular de Cultura (CPC) da União Nacional dos Estudantes (UNE) encenava peças que faziam agitação e propaganda pelas reformas de base e satirizavam o \"imperialismo\" e seus \"aliados internos\".\n\nA pergunta: setores da esquerda viam o CPC como forma de conscientizar os trabalhadores. Como os setores conservadores e de direita (UDN, Igreja Católica, grandes empresários) o viam?",
        "Para a direita da época, em plena Guerra Fria, a propaganda pelas reformas de base e contra o \"imperialismo\" era sinal de **comunismo**. Por isso viam o CPC como **mais uma ameaça à democracia**, por difundir a ideologia comunista. Esse medo ajudou a justificar o golpe de 1964, que fechou a UNE e o CPC. Resposta **A**.",
        {"B": "Valorizar a cultura nacional era a visão de quem apoiava o CPC, e não da direita.",
         "C": "A crítica da direita não era sobre quem deveria educar o povo, e sim sobre o conteúdo político das peças.",
         "D": "Incentivar a participação política dos mais pobres era visto pela direita como perigo, e não como serviço.",
         "E": "O CPC não substituía os sindicatos; e a direita não estava preocupada em fortalecer os operários."},
        "Em plena Guerra Fria, o que a direita pensava de quem fazia propaganda contra o \"imperialismo\"?",
        recs("42"),
        [cl(HIS, CHIS, "República populista (1945-1964)", "CPC da UNE e a cultura engajada"),
         cl(HIS, ORG, "Geopolítica e conflitos entre os séculos XIX e XX", "Anticomunismo e Guerra Fria no Brasil")],
        prof("42",
             "reconhecer a visão anticomunista da direita sobre o CPC da UNE nos anos 1960.",
             "o enunciado contrapõe a visão da esquerda à dos conservadores e o texto cita a sátira ao \"imperialismo\".",
             "B e D descrevem a visão da esquerda, e o aluno precisa ficar atento a qual grupo a pergunta se refere.",
             "A H15 pede avaliar criticamente conflitos culturais, sociais, políticos, econômicos ou ambientais ao longo da história; aqui o passo decisivo é ler o conflito em torno do CPC como parte da polarização política que antecedeu 1964."),
        "Peça que os alunos pesquisem uma peça ou canção engajada dos anos 1960 e discutam por que ela incomodava os setores conservadores.",
        "A sede da UNE, na praia do Flamengo, no Rio de Janeiro, foi incendiada no dia do golpe de 1964.",
        recsp("42"),
        fontes("42")),
    "43": mc(
        "Charge da capa da revista *O Malho* (1904) sobre a **Revolta da Vacina**, no Rio de Janeiro: de um lado, um batalhão de vacinadores armados de lancetas gigantes, sob um estandarte de \"vaccina obrigatória\", avança como um exército, comandado por uma figura de bigode; do outro, a população enfrenta os vacinadores com vassouras, panelas e outros objetos, e das janelas jogam coisas na tropa.\n\nA pergunta: considerando o contexto político-social da época, o que essa revolta revela?",
        "Em 1904, o governo de Rodrigues Alves fazia a reforma urbana do Rio (com o prefeito Pereira Passos): cortiços derrubados, moradores pobres expulsos do centro. A **vacinação obrigatória** contra a varíola, comandada por Oswaldo Cruz, foi imposta à força, com agentes entrando nas casas. A revolta mostra a **insatisfação da população com uma modernização autoritária**, que trazia benefícios mas era feita sem diálogo e atingia sobretudo os pobres. Resposta **A**.",
        {"B": "A população se revoltou contra a vacinação; a charge mostra resistência, e não consciência da necessidade da vacina.",
         "C": "A revolta mostra o autoritarismo do governo; ela foi reprimida, com mortes, prisões e deportações.",
         "D": "A charge mostra a vacinação imposta como uma operação militar, e não um planejamento que dialogasse com a população.",
         "E": "A revolta foi contra o governo, e não de apoio a ele."},
        "Na charge, como os vacinadores aparecem: como médicos ou como um exército? O que isso diz sobre a forma como a vacina foi imposta?",
        recs("43"),
        [cl(HIS, CHIS, "Brasil República (1889-1930)", "Revolta da Vacina (1904)"),
         cl(HIS, ORG, "Vida urbana", "Reforma urbana do Rio e exclusão dos pobres")],
        prof("43",
             "relacionar a Revolta da Vacina à modernização autoritária da Primeira República.",
             "a charge mostra o confronto entre o \"exército\" de vacinadores e a população.",
             "B atrai quem pensa na vacina como benefício e esquece o modo como ela foi imposta; o aluno precisa ler a charge e o contexto.",
             "A H16 pede identificar registros sobre o papel das técnicas e tecnologias na organização do trabalho e/ou da vida social; aqui o passo decisivo é ler na charge a reação popular a uma técnica (a vacina) imposta sem diálogo, junto com a reforma da cidade."),
        "Peça que os alunos comparem a Revolta da Vacina com debates recentes sobre vacinação, separando o que é desconfiança da ciência e o que é crítica à forma de agir do governo.",
        "A varíola foi declarada erradicada do mundo pela Organização Mundial da Saúde em 1980, graças à vacinação.",
        recsp("43"),
        fontes("43")),
    "44": mc(
        "Organograma \"Cadeia agroindustrial integrada ao supermercado\" (produção familiar de tomate em São José de Ubá, RJ). No topo, **Bancos/Financiamentos**, ligados por linhas a três caixas abaixo: produção de insumos agrícolas (sementes, agrotóxicos), comercialização de insumos agrícolas e agricultor. Do agricultor, a cadeia segue para o intermediário, o supermercado e o consumidor final.\n\nA pergunta: a disposição dos atores na cadeia agroindustrial demonstra o quê?",
        "Os **bancos e financiamentos** estão no **topo** do organograma e ligados a todos os atores da produção: quem fabrica e quem vende os insumos e o próprio agricultor dependem de crédito. Isso mostra a **importância do setor financeiro** na cadeia agroindustrial. Resposta **B**.",
        {"A": "O agricultor depende dos bancos, dos insumos e dos intermediários: o setor primário não é autônomo.",
         "C": "O organograma liga o agricultor ao supermercado e ao consumidor urbano: campo e cidade estão integrados.",
         "D": "A agricultura depende da indústria de insumos (sementes, agrotóxicos), e não o contrário.",
         "E": "A disposição é hierárquica, com os bancos no topo; não há horizontalidade."},
        "Quem está no topo do organograma? Com quem esse ator está ligado?",
        recs("44"),
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Cadeia agroindustrial e crédito rural"),
         cl(GEO, PROD, "Diferentes formas de organização da produção", "Integração entre setores primário, secundário e terciário")],
        prof("44",
             "interpretar o organograma e identificar o papel central do setor financeiro na cadeia agroindustrial.",
             "a posição dos bancos no topo e ligados a todos se destaca no esquema.",
             "o aluno precisa ler a hierarquia do organograma; D atrai quem pensa que a agricultura comanda a cadeia.",
             "A H6 pede interpretar diferentes representações gráficas e cartográficas dos espaços geográficos; aqui o passo decisivo é ler a posição e as ligações de cada caixa do organograma como relação de dependência."),
        "Peça que os alunos montem o organograma da cadeia de um alimento comum na casa deles, do campo ao prato, indicando quem financia cada etapa.",
        "O Plano Safra, anunciado todo ano pelo governo federal, define as linhas de crédito rural para a agricultura.",
        recsp("44"),
        fontes("44")),
    "45": mc(
        "Texto de Octavio Ianni (*A era do globalismo*): as migrações transnacionais, intensificadas no fim do século XX, expressam aspectos importantes da questão racial, vista também como dilema mundial. Indivíduos, famílias e coletividades se deslocam para lugares próximos e distantes, com mudanças drásticas nas condições de vida e trabalho e nos valores socioculturais, às vezes para culturas e civilizações muito diferentes.\n\nA pergunta: qual é uma razão para as migrações das últimas décadas e qual é uma política migratória atual dos países desenvolvidos?",
        "A principal razão das migrações recentes é **econômica**: as pessoas saem de países pobres em **busca de trabalho** e de melhores condições de vida nos países ricos. Esses países, por sua vez, têm adotado **barreiras contra a imigração**: controle mais rígido das fronteiras, exigência de vistos, muros e deportações. Resposta **A**.",
        {"B": "Os países desenvolvidos têm endurecido as regras, e não aberto as fronteiras aos imigrantes.",
         "C": "Projetos de pesquisa movem poucos migrantes; e não há política geral de proteção dos bens dos imigrantes.",
         "D": "A fronteira agrícola não explica as migrações internacionais; e os países ricos costumam atrair, e não expulsar, imigrantes qualificados.",
         "E": "Conflitos políticos geram refugiados, mas os países ricos não têm respondido com o fortalecimento de políticas sociais para imigrantes, e sim com restrições."},
        "Por que a maioria das pessoas sai do seu país para viver num país rico? E como esses países têm reagido?",
        recs("45"),
        [cl(GEO, CGEO, "População e demografia", "Migrações internacionais e barreiras à imigração"),
         cl(GEO, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Globalização e mobilidade de pessoas")],
        prof("45",
             "identificar a motivação econômica das migrações e a política restritiva dos países ricos.",
             "a combinação \"trabalho + barreiras\" é bem conhecida do noticiário.",
             "B e E trazem medidas generosas que contrariam a política real dos países ricos; o aluno precisa checar as duas partes de cada alternativa.",
             "A H8 pede analisar a ação dos estados nacionais no que se refere à dinâmica dos fluxos populacionais e no enfrentamento de problemas de ordem econômico-social; aqui o passo decisivo é reconhecer as barreiras à imigração como ação dos Estados diante dos fluxos de trabalhadores."),
        "Peça que os alunos pesquisem a história de uma família imigrante (no Brasil ou de brasileiros no exterior) e identifiquem os motivos da saída e os obstáculos para entrar no novo país.",
        "Brasileiros também emigram: os Estados Unidos, Portugal e o Japão estão entre os destinos com mais brasileiros vivendo no exterior.",
        recsp("45"),
        fontes("45")),
    "46": mc(
        "Partículas suspensas num fluido se movem sem parar, de forma aleatória (**movimento browniano**), por causa dos choques das partículas do fluido. Um inventor quis montar palhetas num eixo, que seriam postas em movimento por essa agitação. Como o movimento ocorreria igualmente nos dois sentidos de rotação, ele acrescentou uma **engrenagem com dente assimétrico** (com trava). Assim, em escala muito pequena, o motor poderia fazer trabalho, como puxar um pequeno peso para cima. O esquema mostra a engrenagem com trava, o eixo, uma polia com o peso pendurado e as palhetas.\n\nA pergunta: por que é necessário usar a engrenagem com trava?",
        "Os choques empurram as palhetas ora para um lado, ora para o outro, ao acaso. Em média, um sentido compensa o outro: o eixo só balança e **não sai do lugar** (a tendência é o equilíbrio). A trava deixa o eixo girar **num sentido só** e bloqueia o outro. Assim ela **determina o movimento**, transformando a agitação aleatória numa rotação útil, capaz de levantar o peso. Resposta **D**.",
        {"A": "A trava não serve para segurar o motor no lugar; serve para impedir a rotação num dos sentidos.",
         "B": "A engrenagem não escolhe a velocidade; a agitação é aleatória e a trava só define o sentido.",
         "C": "A trava define o sentido do giro, mas não serve para ler o valor da velocidade.",
         "E": "Os dentes não servem para escolher nem medir o ângulo girado; servem para bloquear o giro num sentido."},
        "Se as palhetas são empurradas igualmente para os dois lados, o que acontece com o eixo em média? O que a trava muda nisso?",
        recs("46"),
        [cl(FIS, TERM, "Leis da Termodinâmica", "Movimento browniano e motor com catraca"),
         cl(FIS, ENER, "Conceituação de trabalho, energia e potência", "Transformar agitação aleatória em trabalho")],
        prof("46",
             "explicar a função da trava como seletora do sentido do movimento num sistema de agitação aleatória.",
             "o próprio texto diz que o movimento ocorreria igualmente nos dois sentidos.",
             "as alternativas usam termos técnicos parecidos (velocidade tangencial, ângulo), e o aluno precisa entender que o problema é a média nula do movimento aleatório.",
             "A H18 pede relacionar propriedades físicas, químicas ou biológicas de produtos, sistemas ou procedimentos tecnológicos às finalidades a que se destinam; aqui o passo decisivo é ligar a assimetria do dente da engrenagem à finalidade de obter rotação num só sentido.",
             extra="Para o professor: a física mostra que, se tudo estiver à mesma temperatura, a própria trava também sofre os choques e o dispositivo não produz trabalho em média (é a \"catraca de Feynman\", ligada à segunda lei da termodinâmica). A questão não entra nesse ponto, mas ele pode enriquecer a discussão com turmas avançadas."),
        "Mostre uma catraca de bicicleta ou uma chave de catraca e peça que os alunos expliquem por que ela gira livre num sentido e trava no outro.",
        "Máquinas moleculares, tema do Prêmio Nobel de Química de 2016, também lidam com o desafio de obter movimento orientado em escala minúscula.",
        recsp("46"),
        fontes("46")),
    "47": mc(
        "Cartum de uma cadeia alimentar hipotética: um homem pré-histórico armado de lança pensa em caçar um animal; atrás dele, um tigre-dentes-de-sabre pensa em comer o homem; no alto de um rochedo, abutres pensam em comer o tigre e o homem. Suponha que, antes, o homem tenha comido frutas e grãos que coletou.\n\nA pergunta: se o tigre comer o homem e depois servir de alimento aos abutres, que níveis tróficos tigre e abutres ocuparão, respectivamente?",
        "Monte a cadeia, de baixo para cima:\n\n- frutas e grãos (plantas): **produtores**;\n- homem, que comeu as plantas: **consumidor primário**;\n- tigre, que come o homem: **consumidor secundário**;\n- abutres, que comem o tigre: **consumidores terciários**.\n\nResposta **C**.",
        {"A": "Produtores fazem fotossíntese; o tigre é um animal e come outro animal.",
         "B": "O tigre comeria o homem, que já é consumidor primário; por isso o tigre é secundário, e não primário.",
         "D": "Os abutres comem o tigre; não são produtores.",
         "E": "Os abutres vêm depois do tigre na cadeia; não podem estar num nível abaixo dele."},
        "Comece pelas frutas e grãos. Quem come quem, nessa ordem?",
        recs("47"),
        [cl(BIO, ECO, "A comunidade biológica: teia alimentar, sucessão e comunidade clímax", "Níveis tróficos numa cadeia alimentar"),
         cl(BIO, ECO, "Fluxo de energia no ecossistema", "Produtores e consumidores")],
        prof("47",
             "identificar os níveis tróficos numa cadeia alimentar a partir de uma situação narrada.",
             "o enunciado dá a sequência completa da cadeia.",
             "o aluno precisa contar a partir do produtor; B atrai quem esquece que o homem comeu plantas antes.",
             "A H8 pede identificar etapas em processos de obtenção, transformação, utilização ou reciclagem de recursos naturais, energéticos ou matérias-primas, considerando processos biológicos; aqui o passo decisivo é seguir a passagem da energia de um nível trófico para o seguinte."),
        "Peça que os alunos montem, com cartões, cadeias alimentares de um ecossistema da região e indiquem o nível trófico de cada ser vivo.",
        "Os urubus, comuns no Brasil, são decompositores importantes: ao comer carcaças, ajudam a evitar a proliferação de doenças.",
        recsp("47"),
        fontes("47")),
    "48": mc(
        "Na produção de **soro antiofídico**, a peçonha (veneno) de serpentes, depois de tratada, é injetada num cavalo. Fazem-se sangrias para medir a concentração de anticorpos produzidos. Quando ela atinge o valor desejado, faz-se a sangria final para obter o soro. As **hemácias são devolvidas ao animal** (técnica chamada **plasmaferese**), para reduzir os efeitos colaterais da sangria.\n\nA pergunta: a plasmaferese é importante porque, com poucas hemácias, o animal poderia apresentar o quê?",
        "As **hemácias** (glóbulos vermelhos) contêm **hemoglobina**, a proteína que leva o **oxigênio** dos pulmões a todo o corpo. Com poucas hemácias (anemia), o transporte de oxigênio fica prejudicado: o animal fica fraco e cansado. Por isso as hemácias são devolvidas. Resposta **E**.",
        {"A": "Febre não é consequência direta da falta de hemácias; ela está ligada a infecções e inflamações.",
         "B": "A defesa do corpo depende dos glóbulos brancos e dos anticorpos, e não das hemácias.",
         "C": "A perda de sangue tende a baixar a pressão arterial, e não a aumentá-la.",
         "D": "Leucemia é um câncer dos glóbulos brancos; não é causada por perda de hemácias."},
        "Qual é a função das hemácias no sangue? O que falta ao corpo se elas diminuem?",
        recs("48"),
        [cl(BIO, IDEN, "Embriologia, anatomia e fisiologia humana", "Hemácias e transporte de oxigênio"),
         cl(BIO, HERED, "Antígenos e anticorpos", "Soro antiofídico e produção de anticorpos")],
        prof("48",
             "relacionar as hemácias ao transporte de oxigênio no sangue.",
             "a função das hemácias é conteúdo muito conhecido.",
             "B atrai quem associa o soro (anticorpos) à imunidade e esquece que a pergunta é sobre as hemácias.",
             "A H14 pede identificar padrões em fenômenos e processos vitais dos organismos, como manutenção do equilíbrio interno e defesa; aqui o passo decisivo é reconhecer a função das hemácias na manutenção do organismo do animal."),
        "Peça que os alunos montem um quadro com os componentes do sangue (hemácias, leucócitos, plaquetas, plasma) e a função de cada um, usando o soro antiofídico como exemplo.",
        "No Brasil, o Instituto Butantan, em São Paulo, é um dos produtores de soros contra venenos de serpentes.",
        recsp("48"),
        fontes("48")),
    "49": mc(
        "Um paciente chega ao pronto-socorro com **cansaço, falta de ar e sangramento nasal**. O hemograma mostra:\n\n- glóbulos vermelhos: normal 4,8 milhões/mm³; paciente, 4 milhões/mm³;\n- glóbulos brancos: normal de 5 000 a 10 000/mm³; paciente, 9 000/mm³;\n- plaquetas: normal de 250 000 a 400 000/mm³; paciente, 200 000/mm³.\n\nA pergunta: relacionando sintomas e hemograma, o que se constata?",
        "Compare cada valor com o normal:\n\n- **plaquetas**: 200 000, **abaixo** do normal. As plaquetas atuam na **coagulação**; com poucas, o sangue demora a coagular, o que explica o **sangramento nasal**;\n- glóbulos vermelhos: 4 milhões, também abaixo do valor de referência. Eles transportam oxigênio, o que ajuda a explicar o cansaço;\n- glóbulos brancos: 9 000, dentro do normal.\n\nA única alternativa que junta sintoma, valor e função corretos é a **A**.",
        {"B": "Os glóbulos brancos estão normais e atuam na defesa, e não na coagulação.",
         "C": "Os glóbulos vermelhos estão baixos, mas sua função é transportar oxigênio, e não a defesa imunológica.",
         "D": "Os glóbulos brancos estão normais e não transportam gases; quem faz isso são os glóbulos vermelhos.",
         "E": "As plaquetas atuam na coagulação, e não no transporte de oxigênio."},
        "Em cada alternativa, confira duas coisas: o componente está mesmo alterado? A função dita está certa?",
        recs("49"),
        [cl(BIO, IDEN, "Embriologia, anatomia e fisiologia humana", "Hemograma: hemácias, leucócitos e plaquetas")],
        prof("49",
             "interpretar um hemograma e relacionar cada componente do sangue à sua função e aos sintomas.",
             "a tabela permite ver logo quais valores estão abaixo do normal.",
             "cada alternativa mistura um sintoma, um componente e uma função, e o aluno precisa conferir os três; C traz um componente realmente alterado com a função errada.",
             "A H17 pede relacionar informações apresentadas em diferentes formas de linguagem e representação usadas nas ciências, como texto discursivo e tabelas; aqui o passo decisivo é cruzar os sintomas do texto com os valores da tabela."),
        "Leve um modelo de hemograma (sem dados pessoais) e peça que os alunos identifiquem os valores fora da referência e as possíveis consequências.",
        "A dengue grave pode causar queda das plaquetas, por isso o hemograma é um exame comum nesses casos.",
        recsp("49"),
        fontes("49")),
    "50": mc(
        "A queima de combustíveis com carbono produz dióxido de carbono (CO₂). O **calor de combustão** (ΔHc°) é a energia liberada na queima completa de 1 mol do combustível. O quadro dá: benzeno, C₆H₆, −3 268 kJ/mol; etanol, C₂H₅OH, −1 368 kJ/mol; glicose, C₆H₁₂O₆, −2 808 kJ/mol; metano, CH₄, −890 kJ/mol; octano, C₈H₁₈, −5 471 kJ/mol.\n\nA pergunta: qual combustível libera **mais CO₂ pela mesma quantidade de energia produzida**? A) Benzeno. B) Metano. C) Glicose. D) Octano. E) Etanol.",
        "Na queima completa, cada átomo de carbono vira uma molécula de CO₂. Então 1 mol de combustível com n carbonos libera n mol de CO₂. Calcule a **energia liberada por mol de CO₂** (divida o calor pelo número de carbonos):\n\n- benzeno: 3 268 ÷ 6 ≈ 545 kJ;\n- etanol: 1 368 ÷ 2 = 684 kJ;\n- glicose: 2 808 ÷ 6 = 468 kJ;\n- metano: 890 ÷ 1 = 890 kJ;\n- octano: 5 471 ÷ 8 ≈ 684 kJ.\n\nA **glicose** dá a **menor energia** para cada mol de CO₂. Logo, para produzir a mesma energia, é ela que libera **mais CO₂**. Resposta **C**.",
        {"A": "O benzeno libera cerca de 545 kJ por mol de CO₂, mais que a glicose; por isso emite menos CO₂ para a mesma energia.",
         "B": "O metano é o que libera mais energia por mol de CO₂ (890 kJ): é o que menos emite CO₂ para a mesma energia.",
         "D": "O octano libera o maior calor por mol de combustível, mas tem 8 carbonos; por mol de CO₂ dá cerca de 684 kJ, mais que a glicose.",
         "E": "O etanol libera 684 kJ por mol de CO₂, mais que a glicose; emite menos CO₂ para a mesma energia."},
        "Não compare só o calor de cada combustível. Quantos CO₂ cada um produz? Divida um número pelo outro.",
        recs("50"),
        [cl(QUI, QENER, "Calor de reação", "Calor de combustão e emissão de CO₂"),
         cl(QUI, QCOT, "Impactos ambientais de combustíveis fosseis", "Escolha de combustíveis e efeito estufa")],
        prof("50",
             "comparar combustíveis pela razão entre energia liberada e CO₂ emitido.",
             "a tabela traz fórmulas e calores, e cada carbono vira um CO₂.",
             "o aluno precisa perceber que a comparação é por energia, e não por mol; D atrai quem escolhe o maior calor de combustão.",
             "A H23 pede avaliar possibilidades de geração, uso ou transformação de energia, considerando implicações ambientais; aqui o passo decisivo é calcular a energia por mol de CO₂ para comparar o impacto de cada combustível."),
        "Peça que os alunos montem uma tabela com a energia por mol de CO₂ de cada combustível e discutam por que o gás natural (metano) é considerado o combustível fóssil menos poluente.",
        "Embora a glicose emita mais CO₂ por energia, o CO₂ dos combustíveis de biomassa vem do carbono que as plantas retiraram do ar ao crescer.",
        recsp("50"),
        fontes("50")),
}

if __name__ == "__main__":
    salvar(PROVA, F)
