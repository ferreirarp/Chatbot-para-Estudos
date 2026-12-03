#!/usr/bin/env python3
"""ENEM 2026, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 66 a 75."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2026_regular_D1_CD1"
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
PROD = "Características e transformações das estruturas produtivas"
HCOMP = "História: períodos e historiografia (complemento)"
FCOMP = "Filosofia: períodos e temas (complemento)"
SCOMP = "Sociologia: conceitos e temas (complemento)"
OT = "https://www.otempo.com.br/enem/2026/questao-{n}-dia-1"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2026/primeiro-dia/{s}/"
ASS = "https://plataformaassaad.com.br/?p={p}"
TMH = "https://www.todamateria.com.br/gabarito-comentado-enem-2026-prova-de-ciencias-humanas/"

novo("tm_ch", "Gabarito comentado ENEM 2026: Ciências Humanas (Toda Matéria)", TMH, "comentario")
SLUG = {
    66: "azpilcueta-no-seculo-xvi-e-wovoka-no-seculo-xix-apresentaram-tradicoes-indigenas-da-america-do-sul-e-da-america-do-norte-que-se-assemelham-por",
    67: "o-desafio-da-inclusao-para-os-grupos-etnicos-mencionados-no-texto-ocorre-pela-tensao-entre",
    68: "ao-comparar-as-duas-organizacoes-socioeducativas-brasileiras-do-seculo-xix-o-autor-destaca-oa",
    69: "o-relato-sugere-que-a-suspensao-do-tempo-constitutiva-dos-ressentimentos-experimentados-pelas-vitimas-do-nazismo-cumpre-a-funcao-de",
    72: "a-atividade-laboral-destacada-no-texto-indica-que-a-organizacao-da-vida-ocorre-pela-aplicacao-de-tecnicas-constituidas-em-saberes",
    73: "as-pautas-dos-pensadores-iluministas-mencionadas-no-texto-circularam-por-meio-de",
    74: "a-disposicao-predominante-de-residuos-solidos-urbanos-apresentada-no-texto-e-resultado-da",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
for n in (70, 71, 73, 75):
    novo(f"ot{n}", f"Questão {n}: enunciado e resolução (O Tempo)", OT.format(n=n), "comentario")
for n in (66, 67, 69, 72, 74):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (Plataforma Assaad)", ASS.format(p=85503 + n), "comentario")
novo("tvt_humanas", "ENEM 2026 aborda povos indígenas, feminismo, MST e desigualdades sociais em questões de Humanas (TVT News)", "https://tvtnews.com.br/?p=809452", "artigo")
novo("opovo_lixoes", "Ceará: 99 cidades do estado descartam resíduos em lixões, aponta IBGE (O Povo)", "https://mais.opovo.com.br/jornal/cidades/2026/11/25/ceara-99-cidades-do-estado-descartam-residuos-em-lixoes-aponta-ibge.html", "artigo")

F = {
    "66": mc(
        "Dois relatos de movimentos indígenas. No **Texto 1** (século XVI, Brasil), o jesuíta Azpilcueta descreve um culto: numa casa no meio da praça, os indígenas guardavam uma cabaça com forma de cabeça, chamada Amabozaray (\"pessoa que dança e folga\"), que faria **os velhos voltarem a ser moços**; diziam para não trabalhar, porque os alimentos nasceriam sozinhos e as flechas caçariam por si. No **Texto 2** (século XIX, EUA), Wovoka anuncia que os indígenas devem **dançar** porque o Grande Espírito trará de volta **a caça** e os mortos, e todos serão **jovens outra vez**.\n\nA pergunta: em que essas tradições se parecem?",
        "Nos dois casos, diante da violência da colonização, os indígenas recorrem às **suas próprias crenças e rituais**: dança, uma entidade sagrada do povo, promessa de fartura de caça e de rejuvenescimento. São movimentos que **ressaltam as práticas originárias** como caminho de renovação. Resposta **B**.",
        {"A": "O Texto 1 diz justamente para **não trabalhar** a terra, porque os alimentos nasceriam sozinhos.",
         "C": "Os relatos destacam entidades e rituais indígenas, não a mistura com o cristianismo.",
         "D": "Os movimentos não incorporam ideias dos colonizadores; buscam a volta a um mundo indígena.",
         "E": "Não há intenção de igualar identidades; cada movimento é de um povo e região."},
        "Liste os elementos comuns aos dois textos (dança, caça, juventude, entidade sagrada) e pergunte de onde eles vêm. Se vêm da tradição do povo, a resposta fala de práticas originárias.",
        [rec("ass66", "correta", "Plataforma Assaad"), rec("desc66", "C", "Descomplica")],
        [cl(HIS, DIV, "História dos povos indígenas e a formação sócio-cultural brasileira", "Santidades indígenas no século XVI"),
         cl(HIS, DIV, "A Conquista da América", "Movimentos religiosos indígenas de resistência (Dança dos Espíritos)")],
        "**Objetivo:** comparar movimentos religiosos indígenas de épocas e lugares diferentes.\n\n**O que facilita:** as semelhanças (dança, caça, juventude) são visíveis.\n\n**O que dificulta:** C pode atrair quem sabe que movimentos como as santidades tiveram elementos católicos; mas os trechos destacam o que é indígena.",
        "Monte um quadro com duas colunas (Azpilcueta e Wovoka) e peça que a turma preencha: época, lugar, promessa, ritual, contexto de colonização. Discuta a religião como forma de resistência.",
        "*Enterrem meu coração na curva do rio*, de Dee Brown, fonte do Texto 2, é um clássico sobre a conquista do oeste dos EUA contada do ponto de vista indígena. A Dança dos Espíritos terminou associada ao massacre de Wounded Knee (1890).",
        recp("ass66", "desc66"),
        (ASS.format(p=85569), DESC.format(s=SLUG[66]))),
    "67": mc(
        "O texto, da revista *Pesquisa FAPESP*, informa que as universidades brasileiras nunca receberam tantos estudantes indígenas (a foto mostra as primeiras formaturas do Vestibular Indígena da Unicamp, em 2023). A expansão obrigou as instituições a se organizar, mas gerou tensões. Entre as barreiras: **dificuldade de se sustentar financeiramente**, de acompanhar os estudos, **isolamento** e **preconceito** (uma estudante conta que costuma ser a última escolhida nos grupos e que professores perguntam em público se ela está acompanhando, \"como se eu fosse atrasada por ser indígena\").\n\nA pergunta: a inclusão enfrenta uma tensão entre o quê?",
        "Os estudantes indígenas entram na universidade com **realidades específicas** (origem, cultura, condições financeiras) e enfrentam barreiras para **continuar** estudando. As dificuldades mostram que as políticas para ajudá-los a ficar (moradia, bolsas, acolhimento, combate ao preconceito) **não são suficientes**. A tensão é entre **realidades específicas e insuficiência das políticas de permanência**. Resposta **B**.\n\n*Atenção:* no banco de questões, o texto das alternativas B, C e D aparece deslocado. Na prova, a B é \"realidades específicas e insuficiência das políticas de permanência\".",
        {"A": "O texto não fala em mérito individual nem em problemas com a língua.",
         "C": "Na prova, C fala em diversidade de costumes e neutralidade do conhecimento científico. O texto não discute se a ciência é neutra.",
         "D": "Na prova, D fala em invisibilidade da diversidade de gênero. O tema não aparece.",
         "E": "Mudanças de governo e distribuição de renda não são citadas como causa."},
        "Distinga **acesso** (entrar na universidade) de **permanência** (conseguir ficar e se formar). O texto fala de quem **já entrou** e enfrenta barreiras para continuar.",
        [rec("ass67", "correta", "Plataforma Assaad"), rec("desc67", "analise", "Descomplica"), rec("tvt_humanas", "dica", "TVT News")],
        [cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "Estudantes indígenas no ensino superior e políticas de permanência"),
         cl(SOC, SCOMP, "Relações étnico-raciais", "Preconceito contra estudantes indígenas")],
        "**Objetivo:** identificar a tensão central na inclusão de indígenas no ensino superior.\n\n**O que facilita:** o texto lista barreiras financeiras, acadêmicas e culturais depois do ingresso.\n\n**O que dificulta:** é preciso conhecer o conceito de \"política de permanência\".\n\n**Observação para o banco:** as alternativas B, C e D estão com o texto deslocado (o final de uma aparece no começo da seguinte). A letra B da prova é \"realidades específicas e insuficiência das políticas de permanência\".",
        "Peça que a turma pesquise que políticas de permanência existem numa universidade próxima (moradia, restaurante, bolsas, apoio pedagógico) e discuta quais respondem às barreiras do texto.",
        "O Vestibular Indígena Unicamp-UFSCar tem edições anuais e é aplicado em várias cidades do país. O número de estudantes indígenas nas universidades cresceu com as cotas e os vestibulares específicos.",
        recp("ass67", "tvt_humanas"),
        (ASS.format(p=85570), DESC.format(s=SLUG[67]))),
    "68": mc(
        "O texto trata dos **Gabinetes de Leitura** do século XIX. Formalmente, eram organizações que alugavam ou emprestavam livros, jornais e revistas. Mas, diz o autor, estudar um gabinete **não se resume a estudar uma biblioteca**, que é só uma parte do todo: nos gabinetes havia **debates literários e científicos**, discursos, produção de jornais, estatutos, sócios, saraus, colóquios e até jogos de baralho.\n\nA pergunta: ao comparar as duas organizações (gabinete e biblioteca), o que o autor destaca?",
        "O autor mostra que a biblioteca tem um objetivo mais restrito (guardar e emprestar livros), enquanto o gabinete era um espaço de **sociabilidade e debate público**. As duas instituições têm **objetivos diferentes**. Resposta **A**: **distanciamento de objetivos entre as duas instituições**.",
        {"B": "O texto não fala de agremiações estudantis.",
         "C": "Não há menção a livros proibidos ou subversivos.",
         "D": "O acervo não é descrito como religioso.",
         "E": "É o contrário: o autor diferencia as duas instituições."},
        "Repare na expressão \"**não se resume a**\": ela indica que o autor vai mostrar que uma coisa é **mais** do que a outra, ou seja, diferente.",
        [rec("desc68", "correta", "Descomplica"), rec("tm_ch", "analise", "Toda Matéria")],
        [cl(HIS, ORG, "Grupos sociais em conflito no Brasil imperial e a construção da nação", "Gabinetes de leitura e esfera pública no Império"),
         cl(HIS, HCOMP, "Brasil Império", "Sociabilidade letrada no século XIX")],
        "**Objetivo:** identificar a comparação feita pelo autor entre duas instituições.\n\n**O que facilita:** a frase \"não se resume ao estudo de uma Biblioteca\".\n\n**O que dificulta:** o enunciado fala em \"duas organizações\" sem nomeá-las; o aluno precisa perceber que são o gabinete e a biblioteca.",
        "Pergunte à turma: que lugares hoje funcionam como os gabinetes de leitura (clubes do livro, grêmios, saraus, perfis de leitura nas redes)? Compare com uma biblioteca e discuta a ideia de \"esfera pública\".",
        "O Real Gabinete Português de Leitura, no Rio de Janeiro, fundado no século XIX, é hoje um ponto turístico e ainda funciona como biblioteca.",
        recp("desc68", "tm_ch"),
        (DESC.format(s=SLUG[68]), TMH)),
    "69": mc(
        "Jean Améry, sobrevivente dos campos nazistas, escreve que seus **ressentimentos** existem \"para que o crime se torne realidade moral para o criminoso\", para que ele se veja implicado no que fez. O indivíduo moral exige a **suspensão do tempo**, mantendo o criminoso **atado ao seu crime**. Assim, \"consumada a reversão moral do tempo\", ele poderá se relacionar com a vítima **como um semelhante**.\n\nA pergunta: que função cumpre essa suspensão do tempo?",
        "Améry recusa a ideia de que \"o tempo cura tudo\" e de que o passado deve ser esquecido. Ao manter o crime presente, o ressentimento obriga o criminoso a reconhecer o que fez. Só depois disso pode haver uma relação de igual para igual. O ressentimento não é vingança: é condição para **reconstruir** a relação moral. Resposta **E**: **permitir perspectivas reconstrutivas**.",
        {"A": "É o contrário: a suspensão do tempo impede que as culpas sejam apagadas.",
         "B": "As violações não são anuladas; são mantidas presentes para serem reconhecidas.",
         "C": "O texto não fala em vingança; o objetivo é que o criminoso reconheça o crime.",
         "D": "Ressentimento é uma disposição moral e subjetiva, não \"objetiva\"."},
        "Leia a **última frase**: \"poderá se relacionar com sua vítima como um semelhante\". Ela mostra para que serve todo o processo.",
        [rec("ass69", "correta", "Plataforma Assaad"), rec("desc69", "C", "Descomplica")],
        [cl(FIL, FCOMP, "Ética e moral", "Jean Améry: ressentimento, memória e responsabilidade"),
         cl(FIL, FCOMP, "Filosofia contemporânea", "Reflexão sobre o Holocausto")],
        "**Objetivo:** compreender a função moral do ressentimento na reflexão de Améry.\n\n**O que facilita:** a frase final aponta para a reconciliação.\n\n**O que dificulta:** o senso comum associa ressentimento a vingança (C); o texto propõe outra leitura.",
        "Discuta com a turma: o tempo cura tudo? Esquecer é perdoar? Use exemplos de comissões da verdade (como a sul-africana) e de reparações históricas para discutir memória e reconciliação.",
        "A memória do Holocausto é mantida por museus e datas como o Dia Internacional em Memória das Vítimas do Holocausto (27 de janeiro). No Brasil, o debate sobre memória da ditadura segue o mesmo tema.",
        recp("ass69", "desc69"),
        (ASS.format(p=85572), DESC.format(s=SLUG[69]))),
    "70": mc(
        "A reportagem conta que, desde os anos 1960, o **avanço do mar** destruiu mais de 500 casas em **Atafona** (RJ), e quarteirões inteiros foram para o fundo do oceano. A principal causa da **erosão costeira** é o assoreamento do Rio Paraíba do Sul, cuja foz fica ali, provocado sobretudo pelos **desvios de água para abastecimento doméstico, industrial e agrícola** em São Paulo e no Rio de Janeiro. Com menos água, o rio não leva sedimentos suficientes para barrar o mar.\n\nA pergunta: o processo geomorfológico (erosão costeira) foi intensificado por quê?",
        "A erosão costeira é natural, mas, em Atafona, ela foi acelerada porque o **ser humano** retirou água do rio para cidades, indústrias e agricultura. Ações humanas sobre o ambiente são chamadas de **agentes antrópicos**. Resposta **A**.",
        {"B": "O texto não cita mudanças climáticas como causa.",
         "C": "Chuvas intensas não aparecem; o problema é a falta de água no rio.",
         "D": "Glaciações são processos de milhares de anos, sem relação com o que acontece desde os anos 1960.",
         "E": "Intemperismo é a decomposição das rochas; não é o que o texto descreve."},
        "\"Antrópico\" vem do grego *anthropos* (ser humano). Quando o texto aponta uma ação humana (desvio de água, desmatamento, construção) como causa, a resposta é **agente antrópico**.",
        [rec("ot70", "correta", "O Tempo"), rec("tm_ch", "analise", "Toda Matéria")],
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Erosão costeira em Atafona e desvio de águas do Paraíba do Sul"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Ação antrópica sobre a dinâmica fluvial e costeira")],
        "**Objetivo:** identificar a ação humana como fator que intensifica um processo natural.\n\n**O que facilita:** o texto explicita os desvios de água como causa principal.\n\n**O que dificulta:** B atrai quem associa avanço do mar ao aquecimento global; o texto aponta outra causa.",
        "Mostre fotos de Atafona ao longo dos anos e o mapa da bacia do Paraíba do Sul, com as transposições de água para o Rio e São Paulo. Peça que a turma desenhe o caminho dos sedimentos e explique o que mudou.",
        "A transposição de águas do Paraíba do Sul para o Sistema Cantareira, em São Paulo, foi feita após a crise hídrica de 2014-2015 e mostra como a disputa pela água afeta lugares distantes.",
        recp("ot70", "tm_ch"),
        (OT.format(n=70), TMH)),
    "71": mc(
        "Dois textos sobre edição genética. O **Texto 1** diz que o mesmo conhecimento que permite a terapia gênica para curar doenças permite também alterar características que o casal **considere indesejáveis**: sexo, altura, resistência física, massa muscular. No **Texto 2**, o filósofo Michael Sandel diz que valorizar os filhos é **aceitá-los como são**, não como produtos da nossa vontade; escolhemos amigos, mas **não escolhemos os filhos**; suas qualidades são **imprevisíveis**, e por isso a parentalidade ensina a \"**abertura para o inesperado**\".\n\nA pergunta: que pressuposto sustenta o conflito moral apresentado?",
        "O conflito existe porque, até hoje, **não controlamos** como um filho será: a natureza humana é **imprevisível**. A edição genética promete acabar com essa imprevisibilidade, e Sandel defende que é justamente ela que nos ensina a aceitar o outro. O pressuposto é o **indeterminismo da natureza humana**. Resposta **B**.",
        {"A": "A biotecnologia é o **contexto** que cria o dilema, mas o pressuposto do conflito é a imprevisibilidade que ela ameaça.",
         "C": "Nenhum texto defende que a ciência deve estar acima de tudo; o Texto 2 questiona o uso da ciência.",
         "D": "O interesse da família aparece no Texto 1, mas Sandel o critica; não é o pressuposto comum.",
         "E": "A seleção natural não é discutida."},
        "**Pressuposto** é a ideia que precisa ser verdadeira para que o debate faça sentido. Aqui: se a natureza humana fosse totalmente previsível, não haveria \"abertura para o inesperado\" a defender.",
        [rec("ot71", "correta", "O Tempo"), rec("tm_ch", "analise", "Toda Matéria")],
        [cl(FIL, FCOMP, "Ética e moral", "Bioética: edição genética e a abertura para o inesperado (Sandel)"),
         cl(FIL, FCOMP, "Filosofia da ciência", "Limites éticos da biotecnologia")],
        "**Objetivo:** identificar o pressuposto filosófico de um debate bioético.\n\n**O que facilita:** as expressões \"imprevisíveis\" e \"abertura para o inesperado\" no Texto 2.\n\n**O que dificulta:** A é muito atraente porque a biotecnologia é o tema dos textos; é preciso distinguir contexto de pressuposto.",
        "Faça um debate: \"Se fosse possível, você escolheria características do seu filho?\". Separe razões de saúde e razões estéticas ou de desempenho. Termine com a leitura do trecho de Sandel.",
        "Em 2018, um cientista chinês anunciou ter editado geneticamente embriões humanos, o que provocou condenação internacional e sua prisão. A técnica CRISPR tornou a edição genética mais barata e acessível.",
        recp("ot71", "tm_ch"),
        (OT.format(n=71), TMH)),
    "72": mc(
        "O texto descreve a **pesca artesanal** numa comunidade do Maranhão. A arte da pesca é **passada oralmente** entre gerações e se firmou com a prática e a experiência do cotidiano. Há instrumentos diferentes para **espécies diferentes**: a caçoeira (rede de náilon com cordas), o jiqui (cesto afunilado feito de **varas de coqueiro**) e a tarrafa (rede com chumbos para **prendê-la no fundo**).\n\nA pergunta: em que saberes estão baseadas as técnicas que organizam essa vida?",
        "O conhecimento vem da **experiência com o ambiente**: saber onde e como cada peixe vive, usar materiais da região (coqueiro), adaptar a rede ao fundo do rio ou do mar. É um saber transmitido entre gerações a partir do contato diário com a natureza. Resposta **C**: **saberes alicerçados na interação com a natureza**.",
        {"A": "O texto não fala de trocas com o mercado global.",
         "B": "A pesca é subsistência e base econômica, mas o saber não vem do comércio.",
         "D": "Não há empresas envolvidas na produção desse conhecimento.",
         "E": "O náilon e o chumbo são industriais, mas o **saber** de como usá-los vem da prática local, não da indústria."},
        "Pergunte **de onde vem o conhecimento**: \"repassado de forma oral\", \"com a prática\", instrumentos para \"variadas espécies\". Tudo aponta para a relação com o ambiente.",
        [rec("ass72", "correta", "Plataforma Assaad"), rec("desc72", "E", "Descomplica")],
        [cl(SOC, SCOMP, "Trabalho e sociedade", "Pesca artesanal e saberes tradicionais"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Comunidades tradicionais e conhecimento do ambiente")],
        "**Objetivo:** reconhecer a origem dos saberes tradicionais na interação com a natureza.\n\n**O que facilita:** a descrição dos instrumentos adaptados às espécies e ao ambiente.\n\n**O que dificulta:** E atrai porque o náilon e o chumbo são produtos industriais.",
        "Convide um pescador, agricultor ou artesão da região para contar como aprendeu o ofício. Depois, a turma compara: o que se aprende com a experiência e o que se aprende na escola?",
        "Pescadores artesanais respondem por grande parte do pescado consumido no Brasil. Derramamentos de óleo, como o de 2019 no Nordeste, e a poluição dos rios ameaçam essas comunidades.",
        recp("ass72", "desc72"),
        (ASS.format(p=85575), DESC.format(s=SLUG[72]))),
    "73": mc(
        "O texto (citado num livro sobre a história social da mídia) diz que os pensadores do **Iluminismo** queriam reforma, não revolta, e se viam como **educadores**. \"A mídia foi o instrumento usado.\" Os *philosophes* franceses (Voltaire, Rousseau, Diderot, D'Alembert) se chamavam de \"homens de letras\" e tentaram **difundir amplamente** sua mensagem, dentro e fora da França, para homens e mulheres.\n\nA pergunta: por quais meios circularam as ideias iluministas?",
        "Os iluministas escreveram obras de saber, como a ***Enciclopédia*** organizada por Diderot e D'Alembert, e também textos curtos e baratos, os **panfletos**, para alcançar um público amplo. São os meios de **literatura científica e panfletos populares**. Resposta **D**.",
        {"A": "Sermões e gravuras cristãs eram meios da Igreja, que os iluministas criticavam.",
         "B": "Contos mitológicos e poemas marginais não eram o meio do movimento.",
         "C": "A imprensa oficial era controlada pelo rei e pela censura; as ideias iluministas circulavam muitas vezes fora dela.",
         "E": "Voltaire usou a sátira, mas \"livretos satíricos e canções humorísticas\" não resumem os meios do movimento."},
        "Lembre a obra-símbolo do Iluminismo: a **Enciclopédia** (saber organizado). Junte com a ideia de \"difundir amplamente\" (panfletos).",
        [rec("ot73", "correta", "O Tempo"), rec("desc73", "analise", "Descomplica")],
        [cl(HIS, ORG, "Revoluções sociais e políticas na Europa Moderna", "Iluminismo e circulação de ideias: Enciclopédia e panfletos"),
         cl(HIS, HCOMP, "Idade Moderna", "Os philosophes como \"homens de letras\"")],
        "**Objetivo:** relacionar o Iluminismo aos meios de difusão de ideias.\n\n**O que facilita:** os nomes de Diderot e D'Alembert lembram a Enciclopédia.\n\n**O que dificulta:** E atrai quem conhece as sátiras de Voltaire; C atrai pela palavra \"imprensa\".",
        "Compare a circulação das ideias iluministas com a de ideias nas redes sociais hoje. Peça que a turma crie um \"panfleto iluminista\" sobre um tema atual (liberdade de expressão, tolerância religiosa).",
        "Discussões atuais sobre desinformação e regulação das redes retomam a pergunta iluminista sobre como as ideias circulam e quem controla os meios.",
        recp("ot73", "desc73"),
        (OT.format(n=73), DESC.format(s=SLUG[73]))),
    "74": mc(
        "O texto, do Ipea, informa que, no Brasil, os **aterros sanitários** recebem cerca de **três quartos** dos resíduos sólidos urbanos. Do restante, pouco mais da metade vai para **lixões** a céu aberto (a pior forma) e pouco menos da metade para **aterros controlados**, que também não são uma disposição ambientalmente adequada.\n\nA pergunta: a forma predominante de disposição (o aterro sanitário) é resultado de quê?",
        "O **aterro sanitário** é uma obra de engenharia: o solo é impermeabilizado, o **chorume** (líquido do lixo) é coletado e tratado, os gases são drenados e o lixo é coberto em camadas. Tudo isso para **evitar a contaminação** do solo, da água e do ar. Ou seja, é o uso de **sistemas técnicos para reduzir a contaminação por poluentes**. Resposta **E**.",
        {"A": "A coleta seletiva separa o lixo antes do descarte; o texto fala do destino final.",
         "B": "A reciclagem também não é o tema; e o texto não fala do custo das mercadorias.",
         "C": "Consumo consciente reduz a quantidade de lixo, mas não explica para onde ele vai.",
         "D": "Economia circular reaproveita materiais; o aterro é justamente o destino de quem não foi reaproveitado."},
        "Diferencie **lixão** (lixo jogado sem controle), **aterro controlado** (lixo coberto, mas sem proteção completa) e **aterro sanitário** (estrutura técnica com impermeabilização e tratamento do chorume).",
        [rec("ass74", "correta", "Plataforma Assaad"), rec("desc74", "analise", "Descomplica"), rec("opovo_lixoes", "dica", "O Povo")],
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Disposição final de resíduos sólidos: aterro sanitário, aterro controlado e lixão"),
         cl(GEO, ORG, "Vida urbana", "Saneamento e gestão de resíduos nas cidades")],
        "**Objetivo:** reconhecer o aterro sanitário como solução técnica de disposição de resíduos.\n\n**O que facilita:** o texto contrapõe o aterro sanitário aos lixões.\n\n**O que dificulta:** A, B, C e D falam de boas práticas ambientais (coleta seletiva, reciclagem, consumo consciente), mas nenhuma explica a disposição final.",
        "Peça que a turma descubra para onde vai o lixo da cidade (aterro sanitário, controlado ou lixão). Se possível, visite ou veja vídeos de um aterro sanitário e de uma cooperativa de reciclagem.",
        "A Política Nacional de Resíduos Sólidos (2010) determinou o fim dos lixões, mas o prazo foi adiado várias vezes. Levantamentos recentes do IBGE mostram que muitos municípios ainda descartam lixo em lixões.",
        recp("ass74", "opovo_lixoes"),
        (ASS.format(p=85577), DESC.format(s=SLUG[74]))),
    "75": mc(
        "O texto é de Raymundo Faoro (*Os donos do poder*). Ele explica que um traço marcante do **patrimonialismo** na formação do Estado brasileiro é o poder individual do governante, que **trata a administração pública como assunto pessoal** e usa o poder político como se fosse **propriedade privada** sua.\n\nA pergunta: que consequência têm essas estratégias de manutenção do poder?",
        "Se o governante trata o Estado como coisa sua, as decisões passam a servir aos seus interesses e aos do seu grupo, e não aos da população. O resultado é a **subjugação do interesse coletivo**. Resposta **D**.",
        {"A": "O patrimonialismo concentra o poder; não amplia a participação democrática.",
         "B": "O texto não fala de sistema de governo (parlamentarismo ou presidencialismo).",
         "C": "O modelo econômico exportador não é tema do texto.",
         "E": "Não há menção à crise colonial."},
        "**Patrimonialismo** = confundir o **público** com o **privado**: o governante usa o Estado como se fosse seu patrimônio. A consequência é o interesse coletivo ficar em segundo plano.",
        [rec("ot75", "correta", "O Tempo"), rec("tm_ch", "analise", "Toda Matéria")],
        [cl(SOC, SCOMP, "Poder, Estado e cidadania", "Patrimonialismo segundo Raymundo Faoro"),
         cl(HIS, ORG, "Grupos sociais em conflito no Brasil imperial e a construção da nação", "Formação do Estado brasileiro e confusão entre público e privado")],
        "**Objetivo:** compreender o conceito de patrimonialismo e suas consequências.\n\n**O que facilita:** o texto define o conceito com clareza.\n\n**O que dificulta:** o termo pode ser desconhecido; as alternativas erradas trazem temas da história do Brasil que não estão no texto.",
        "Peça que a turma procure notícias sobre nepotismo, uso de bens públicos para fins pessoais ou cargos distribuídos a aliados. Discuta como esses casos se relacionam com o conceito de Faoro.",
        "O STF proíbe o nepotismo na administração pública (Súmula Vinculante 13). Leis como a de Acesso à Informação e a da Ficha Limpa são tentativas de separar o público do privado.",
        recp("ot75", "tm_ch"),
        (OT.format(n=75), TMH)),
}

salvar(PROVA, F)
