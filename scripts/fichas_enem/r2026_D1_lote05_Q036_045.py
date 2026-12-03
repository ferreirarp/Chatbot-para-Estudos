#!/usr/bin/env python3
"""ENEM 2026, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 36 a 45."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2026_regular_D1_CD1"
LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
REC_LING = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
DIG = "Estudo dos gêneros digitais"
FUN = "Funções da linguagem e comunicação (complemento)"
OT = "https://www.otempo.com.br/enem/2026/questao-{n}-dia-1"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2026/primeiro-dia/{s}/"
ASS = "https://plataformaassaad.com.br/?p={p}"
TM = "https://www.todamateria.com.br/linguagens-enem-2026-as-questoes-resolvidas-comentadas/"

novo("tm_lc", "ENEM 2026: questões de Linguagens resolvidas e comentadas (Toda Matéria)", TM, "comentario")
SLUG = {
    36: "a-postagem-veiculada-pelas-redes-sociais-de-um-orgao-governamental-tem-como-objetivo-combater-um-problema-social-ao",
    37: "palhacinhos-na-gangorra-1957-e-futebol-1935-sao-obras-de-portinari-que-tem-em-comum-a-representacao",
    41: "nesse-texto-uma-reflexao-sobre-a-possibilidade-de-mudanca-no-papel-da-televisao-baseia-se-na",
    42: "de-acordo-com-esse-texto-a-participacao-das-mulheres-nos-primeiros-jogos-olimpicos-da-era-moderna-revela-barreiras-de-natureza",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
for n in (38, 39, 40, 43, 44, 45):
    novo(f"ot{n}", f"Questão {n}: enunciado e resolução (O Tempo)", OT.format(n=n), "comentario")
for n, p in ((36, 85539), (37, 85540), (41, 85544)):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (Plataforma Assaad)", ASS.format(p=p), "comentario")
novo("anafora", "Anáfora (figura de linguagem)", "https://pt.wikipedia.org/wiki/An%C3%A1fora", "wikipedia")

F = {
    "36": mc(
        "A postagem é do Ministério dos Direitos Humanos e da Cidadania (MDHC). Em letras grandes: \"**ELIMINE expressões capacitistas do seu vocabulário**\". Depois, exemplos: \"se fazer de surdo\", \"parece que é cego\", \"dar uma de João sem braço\", \"deu mancada\". E fecha: \"Essas são só algumas expressões. Tá com dúvida? Pesquise! Seja consciente e enfrente o capacitismo\".\n\nA pergunta: como a postagem combate um problema social?",
        "**Capacitismo** é o preconceito contra pessoas com deficiência. As expressões listadas usam uma deficiência (surdez, cegueira, falta de um braço, mancar) como sinônimo de algo negativo: fingir, ser desatento, ser preguiçoso, errar. A postagem **alerta sobre falas pejorativas relativas a deficiências** e pede que sejam abandonadas. Resposta **B**.",
        {"A": "A postagem não ensina como se referir a pessoas com deficiência; mostra expressões que devem sair do vocabulário.",
         "C": "Não há orientações sobre como conversar com pessoas com deficiência.",
         "D": "A postagem não propõe debate: usa ordens (\"Elimine\", \"Pesquise\", \"Seja consciente\").",
         "E": "O texto não explica de onde vêm essas expressões nem a origem do capacitismo."},
        "Observe o **verbo principal** de uma campanha: aqui, \"Elimine\". Ele mostra que o objetivo é chamar a atenção para um uso de linguagem que deve ser evitado.",
        [rec("ass36", "correta", "Plataforma Assaad"), rec("desc36", "D", "Descomplica")],
        [cl(LP, "Estudo dos aspectos linguísticos da língua portuguesa", REC_LING, "Expressões capacitistas e seleção lexical"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Postagem de campanha governamental contra o capacitismo")],
        "**Objetivo:** reconhecer a finalidade de uma campanha que trata de preconceito na linguagem.\n\n**O que facilita:** o título \"Elimine expressões capacitistas\".\n\n**O que dificulta:** A e C também falam de linguagem e deficiência, mas descrevem ações que a postagem não faz.",
        "Peça que a turma explique o sentido de cada expressão da postagem e encontre outra forma de dizer a mesma coisa sem usar a deficiência como ofensa. Depois, procurem outras expressões do dia a dia com o mesmo problema.",
        "A Lei Brasileira de Inclusão (Lei 13.146/2015) prevê punição para a discriminação de pessoas com deficiência. Campanhas contra o capacitismo nas redes sociais têm se multiplicado.",
        recp("ass36", "desc36"),
        (ASS.format(p=85539), DESC.format(s=SLUG[36]))),
    "37": mc(
        "Duas pinturas de Candido Portinari. Em ***Palhacinhos na gangorra*** (1957), dois meninos vestidos de palhaço brincam numa gangorra improvisada (uma tábua sobre um toco), ao ar livre, com pipas no chão. Em ***Futebol*** (1935), meninos jogam bola num campo de terra.\n\nA pergunta: o que as duas obras têm em comum?",
        "As duas telas mostram **brincadeiras de crianças** feitas com pouco (tábua, bola, pipa), em espaços abertos, com movimento e alegria. Portinari volta com frequência às lembranças da infância no interior paulista. O ponto comum é a representação **de vivências infantojuvenis marcadas por liberdade e simplicidade**. Resposta **A**.\n\n*Atenção:* no banco de questões, o texto das alternativas A, B e C aparece deslocado. Na prova, a A é \"de vivências infantojuvenis marcadas por liberdade e simplicidade\".",
        {"B": "Na prova, B fala em estéticas ligadas ao impressionismo. As obras são modernistas e figurativas, sem relação com esse movimento.",
         "C": "Na prova, C fala em padronização da fisionomia das crianças. Os rostos não são o foco; o que se repete é a brincadeira.",
         "D": "As duas obras são figurativas; não há conflito com o abstracionismo.",
         "E": "A paisagem é só o cenário; em *Palhacinhos*, o fundo é bem genérico."},
        "Ao comparar duas imagens, pergunte: **o que as pessoas estão fazendo** nas duas? Aqui, crianças brincando ao ar livre.",
        [rec("ass37", "correta", "Plataforma Assaad"), rec("desc37", "E", "Descomplica")],
        [cl(ART, "Produção e recepção de textos artísticos", "Artes Visuais", "Portinari: brincadeiras de infância em Palhacinhos na gangorra e Futebol"),
         cl(EF, "Estudo das práticas corporais", "as brincadeiras", "Brincadeiras populares representadas na pintura")],
        "**Objetivo:** comparar duas obras e identificar o tema comum.\n\n**O que facilita:** as duas telas mostram crianças brincando.\n\n**O que dificulta:** E atrai por causa do campo e do céu nas duas telas.\n\n**Observação para o banco:** as alternativas A, B e C estão com o texto deslocado (o final de uma aparece no começo da seguinte). A letra A da prova é \"de vivências infantojuvenis marcadas por liberdade e simplicidade\".",
        "Peça que os alunos entrevistem pais ou avós sobre as brincadeiras da infância deles e comparem com as telas de Portinari. Depois, discutam como a infância e o brincar mudaram.",
        "O Projeto Portinari reúne o catálogo da obra do pintor e é a fonte das imagens da questão. O direito ao brincar está previsto no Estatuto da Criança e do Adolescente.",
        recp("ass37", "desc37"),
        (ASS.format(p=85540), DESC.format(s=SLUG[37]))),
    "38": mc(
        "O texto começa com \"Você já pensou num mundo sem linguagem?\" e segue com várias perguntas: é possível trocar caça por frutos sem linguagem? Quem entende linguagem como fala e escrita dirá \"sim\"; quem a entende como qualquer forma de comunicação dirá \"não\". Depois pergunta por que privilegiamos alguns sentidos da palavra (\"Preferência arbitrária? Intuição?\") e termina: \"seria esta [...] uma questão de tudo ou nada?\".\n\nA pergunta: que intenção a sequência de perguntas sugere?",
        "As perguntas não são dúvidas da autora: são um jeito de **fazer o leitor pensar**. Elas mostram que há **respostas diferentes** (\"sim\" e \"não\") conforme o que se entende por linguagem, e deixam o problema em aberto. A intenção é **incitar a reflexão sobre o tema, levantando divergências entre opiniões**. Resposta **B**.",
        {"A": "O texto **termina com outra pergunta**; as respostas não são reveladas no trecho.",
         "C": "As perguntas são retóricas: a autora as usa para guiar o leitor, não porque está em dúvida.",
         "D": "O texto não discorre sobre as funções da linguagem.",
         "E": "O texto não fala do valor das perguntas para o diálogo; fala de linguagem e comunicação."},
        "**Pergunta retórica** é aquela que o autor faz sem esperar resposta, para provocar o leitor. Em textos expositivos, ela costuma servir para abrir uma discussão.",
        [rec("ot38", "correta", "O Tempo"), rec("tm_lc", "analise", "Toda Matéria")],
        [cl(LP, ARG, "organização e progressão textual", "Perguntas retóricas para provocar reflexão"),
         cl(LP, FUN, "Elementos da comunicação", "Linguagem e comunicação: conceitos em debate")],
        "**Objetivo:** reconhecer a função de perguntas retóricas num texto expositivo-argumentativo.\n\n**O que facilita:** o texto apresenta explicitamente os dois lados (\"sim\" e \"não\").\n\n**O que dificulta:** C atrai quem lê as perguntas como dúvida real da autora.",
        "Peça que a turma responda, sem consultar nada, à primeira pergunta do texto. Separe as respostas \"sim\" e \"não\" no quadro e discuta o que cada grupo entendeu por linguagem. A turma vive a divergência que o texto descreve.",
        "Pesquisas sobre comunicação animal e sobre inteligência artificial reacendem a pergunta: o que conta como linguagem? É um bom gancho para discutir a diferença entre comunicar e usar uma língua.",
        recp("ot38", "tm_lc"),
        (OT.format(n=38), TM)),
    "39": mc(
        "O cartaz é do programa RodoVida, do Ministério dos Transportes. Mostra um pai colocando o filho na cadeirinha do carro e um homem sorrindo com um **velocímetro** gigante, com o ponteiro baixo. Os textos dizem: \"**Desacelerar é cuidar das crianças**\", \"Transporte com segurança\" e \"**DESACELERE. Seu bem maior é a vida**\".\n\nA pergunta: o que a associação entre palavras e imagens busca?",
        "O verbo que se repete é **desacelerar**, e a imagem central é um velocímetro com velocidade baixa. A criança na cadeirinha mostra **quem** se protege ao dirigir devagar. Tudo aponta para **conscientizar sobre limites de velocidade**. Resposta **A**.",
        {"B": "A cadeirinha aparece, mas o cartaz não explica regras de transporte de crianças; o pedido é \"desacelere\".",
         "C": "Não se fala de estresse no trânsito.",
         "D": "A cadeirinha é um equipamento de proteção, mas o foco verbal e visual (velocímetro) é a velocidade.",
         "E": "Uma campanha não **estabelece** velocidades; isso é papel da lei e da sinalização."},
        "Em cartazes, procure a **palavra repetida** e a **imagem central**. Aqui: \"desacelerar\" + velocímetro.",
        [rec("ot39", "correta", "O Tempo"), rec("tm_lc", "D", "Toda Matéria")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Cartaz de campanha de trânsito"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Velocímetro e imperativo desacelere")],
        "**Objetivo:** relacionar linguagem verbal e não verbal para identificar a finalidade de um cartaz.\n\n**O que facilita:** o imperativo \"Desacelere\" e o velocímetro.\n\n**O que dificulta:** B e D aproveitam a imagem da cadeirinha, que chama atenção mas é secundária.",
        "Leve cartazes de outras campanhas de trânsito e peça que a turma identifique, em cada um, a mensagem principal e os recursos visuais. Depois, criem um cartaz para um problema de trânsito da cidade.",
        "O excesso de velocidade está entre as principais causas de mortes no trânsito no Brasil. A ONU estabeleceu a Década de Ação pela Segurança no Trânsito 2021-2030, com meta de reduzir mortes pela metade.",
        recp("ot39", "tm_lc"),
        (OT.format(n=39), TM)),
    "40": mc(
        "A reportagem, do g1, diz que a inteligência artificial é cada vez mais usada para escrever textos, o que preocupa no meio acadêmico, onde originalidade é essencial. Por isso, crescem os **detectores de textos gerados por IA**. Eles analisam **estrutura de frases, escolha de palavras e elementos de estilo**, usando algoritmos treinados com grandes conjuntos de dados para **reconhecer padrões típicos** de textos feitos por IA. Mas a precisão varia.\n\nA pergunta: essa tecnologia se caracteriza por reconhecer o quê?",
        "O texto diz literalmente: os detectores são treinados \"para reconhecer **padrões** típicos de textos produzidos por IA\", olhando estrutura, vocabulário e estilo. Ou seja, reconhecem **padrões de escrita**. Resposta **B**.",
        {"A": "O texto não fala em erros de grafia.",
         "C": "Os detectores procuram marcas de texto **de máquina**, não de originalidade.",
         "D": "Adequação linguística (formal ou informal para a situação) não é citada.",
         "E": "Jargões acadêmicos não são mencionados; o meio acadêmico é só o contexto do problema."},
        "Questão de **localização de informação**: a resposta está quase com as mesmas palavras no texto (\"reconhecer padrões\").",
        [rec("ot40", "correta", "O Tempo"), rec("tm_lc", "analise", "Toda Matéria")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Detectores de textos gerados por inteligência artificial"),
         cl(LP, "Estudo do texto", "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Localização de informação em reportagem")],
        "**Objetivo:** localizar uma informação explícita num texto informativo.\n\n**O que facilita:** a palavra \"padrões\" está no texto.\n\n**O que dificulta:** quase nada; C pode atrair quem associa originalidade ao tema.",
        "Peça que a turma escreva um parágrafo e compare com um parágrafo gerado por IA sobre o mesmo tema. Que diferenças de estilo aparecem? Discuta também os limites desses detectores, que podem errar.",
        "Universidades e escolas discutem regras para o uso de IA em trabalhos. Como o próprio texto avisa, detectores podem falhar, e casos de estudantes acusados injustamente já foram noticiados.",
        recp("ot40", "tm_lc"),
        (OT.format(n=40), TM)),
    "41": mc(
        "No trecho de *21 lições para o século 21*, Yuval Harari lembra que *televisão* quer dizer \"ver de longe\". Mas, \"logo\", ela nos permitirá **sermos vistos** de longe, como previu George Orwell em *1984*. As plataformas de streaming, donas do algoritmo, **conhecerão nossa personalidade e como manipular nossas emoções**, e poderão escolher filmes para nós e até **tomar por nós** decisões importantes: o que estudar, onde trabalhar, com quem casar.\n\nA pergunta: em que se baseia a reflexão sobre a mudança no papel da televisão?",
        "A virada está no \"**Mas**\": a TV deixa de ser algo que **nós** usamos para ver e passa a ser algo que **nos observa** e coleta dados. Com eles, as plataformas podem manipular emoções e decidir por nós. A reflexão se baseia na **aplicação de uma tecnologia para influenciar as pessoas**. Resposta **C**.",
        {"A": "O texto não fala em conectar pessoas; fala em observá-las e influenciá-las.",
         "B": "Tarantino aparece como exemplo de filmes vistos, não há comparação entre TV e cinema.",
         "D": "O texto não trata da variedade de plataformas, e sim do poder delas sobre o usuário.",
         "E": "\"O que estudar\" aparece como decisão que o algoritmo poderia tomar por nós, não como oferta de formação."},
        "Fique atento a conjunções como **\"mas\"**: elas costumam marcar a virada do argumento. Aqui, de \"ver de longe\" para \"ser visto e manipulado\".",
        [rec("ass41", "correta", "Plataforma Assaad"), rec("desc41", "analise", "Descomplica")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Algoritmos, coleta de dados e manipulação"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Argumentação a partir da etimologia e da referência a Orwell")],
        "**Objetivo:** identificar o fundamento de uma reflexão sobre tecnologia.\n\n**O que facilita:** o texto diz explicitamente \"como manipular nossas emoções\" e \"tomar por nós as decisões\".\n\n**O que dificulta:** A pode atrair quem associa tecnologia digital a conexão; B atrai pela menção a filmes.",
        "Peça que cada aluno abra a tela inicial de uma plataforma que usa e anote o que é recomendado. Discuta: por que essas recomendações? Que dados a plataforma tem sobre você? Relacione com o \"Grande Irmão\" de *1984*.",
        "A Lei Geral de Proteção de Dados (LGPD), em vigor desde 2020, regula o uso de dados pessoais no Brasil. O debate sobre algoritmos e manipulação também aparece na regulação das redes sociais.",
        recp("ass41", "desc41"),
        (ASS.format(p=85544), DESC.format(s=SLUG[41]))),
    "42": mc(
        "O texto conta que, nos primeiros Jogos Olímpicos modernos (Atenas, 1896), o idealizador achava que os jogos eram \"coisa de homens\" **por motivos culturais**. Em Paris (1900), as mulheres participaram pela primeira vez, mas só no tênis e no golfe, considerados \"bonitos\" e sem contato físico, e **não ganhavam as coroas**: eram participantes extraoficiais. Só aos poucos outras modalidades foram liberadas; em 1917, Alice Milliat criou uma federação feminina; e, depois do sucesso de público em 1936, as mulheres passaram a ser oficialmente atletas olímpicas.\n\nA pergunta: de que natureza eram as barreiras à participação feminina?",
        "As barreiras vinham de **ideias da sociedade da época**: a visão de que esporte era coisa de homem, de que mulher só devia praticar modalidades \"bonitas\", sem contato. E elas mudaram **com o tempo**, por pressão e luta. São barreiras de natureza **sócio-histórica**. Resposta **D**.",
        {"A": "Havia regras do comitê olímpico, mas o texto mostra que elas vinham de \"motivos culturais\"; a raiz não era uma lei.",
         "B": "As restrições não se baseavam em limites físicos reais, e sim em preconceitos sobre o que era próprio para mulheres.",
         "C": "O texto não fala de questões emocionais.",
         "E": "Não se trata de falta de técnica ou de profissionalização; as mulheres eram impedidas de competir."},
        "Quando o texto diz \"por motivos culturais\" e mostra mudanças ao longo dos anos, a barreira é **social e histórica**.",
        [rec("desc42", "correta", "Descomplica"), rec("tm_lc", "A", "Toda Matéria")],
        [cl(EF, "Estudo das práticas corporais", "o esporte", "Mulheres nos Jogos Olímpicos: barreiras culturais"),
         cl(EF, "Estudo das práticas corporais", "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Preconceito de gênero no esporte")],
        "**Objetivo:** reconhecer a natureza sociocultural das barreiras de gênero no esporte.\n\n**O que facilita:** a expressão \"por motivos culturais, antropológicos\".\n\n**O que dificulta:** A atrai porque o comitê \"permitia\" ou não a participação; B atrai pela ideia de esportes sem contato físico.",
        "Monte com a turma uma linha do tempo da participação feminina nas Olimpíadas, de 1896 a Paris 2024. Discuta o que mudou e o que ainda falta (salários, patrocínio, cobertura da mídia).",
        "Os Jogos de Paris 2024 foram os primeiros com o mesmo número de vagas para homens e mulheres. No Brasil, o futebol feminino chegou a ser proibido por lei entre 1941 e 1979.",
        recp("desc42", "tm_lc"),
        (DESC.format(s=SLUG[42]), TM)),
    "43": mc(
        "O **Texto 1** é de *Os da minha rua*, do escritor angolano Ondjaki: o narrador lembra manhãs frias, o casaco azul e conta que \"**Matabichávamos** devagar\". O **Texto 2**, do site Ciberdúvidas, explica que \"pequeno-almoço\" se usa em Portugal, \"café da manhã\" no Brasil e \"**mata-bicho**\" em Angola, e que o verbo \"tomar o mata-bicho\" tem duas grafias registradas: *mata-bichar* e *matabichar*.\n\nA pergunta: o que marca a variedade angolana do português nos dois textos?",
        "Os dois textos têm em comum uma **palavra própria de Angola**: *matabichar* (tomar o café da manhã). No Texto 1 ela aparece em uso; no Texto 2 ela é explicada. O que marca a variedade angolana é o **emprego de vocábulo específico**. Resposta **E**.",
        {"A": "*Matabichar* não é uma palavra recém-criada: já está registrada em vocabulários e no dicionário Houaiss.",
         "B": "A palavra é usada no sentido próprio (tomar a primeira refeição), não figurado.",
         "C": "As frases do Texto 1 seguem a sintaxe comum do português; a marca está no vocabulário.",
         "D": "O Texto 2 mostra justamente que há **duas grafias** registradas; não há um padrão ortográfico único em questão."},
        "Variação regional entre países lusófonos aparece muito no **vocabulário**: cada país tem nomes próprios para coisas do dia a dia (ônibus/autocarro, café da manhã/pequeno-almoço/mata-bicho).",
        [rec("ot43", "correta", "O Tempo"), rec("tm_lc", "analise", "Toda Matéria")],
        [cl(LP, "Estudo dos aspectos linguísticos da língua portuguesa", REC_LING, "Variedade angolana do português: matabichar"),
         cl(LP, "Gramática da língua portuguesa (complemento)", "Semântica e sentido das palavras", "Léxico próprio de diferentes países lusófonos")],
        "**Objetivo:** reconhecer a variação lexical entre variedades nacionais do português.\n\n**O que facilita:** o Texto 2 explica diretamente a palavra.\n\n**O que dificulta:** A atrai quem acha a palavra estranha e a toma por invenção; D atrai pela discussão de grafia no Texto 2.",
        "Monte com a turma uma tabela \"Brasil × Portugal × Angola × Moçambique\" para palavras do cotidiano (café da manhã, ônibus, celular, geladeira). Use dicionários on-line e o Ciberdúvidas como fonte.",
        "O português é língua oficial em nove países. Ondjaki é um dos escritores angolanos mais lidos no Brasil, e a literatura africana de língua portuguesa é tema previsto no currículo escolar.",
        recp("ot43", "tm_lc"),
        (OT.format(n=43), TM)),
    "44": mc(
        "O texto, do Jornal da USP, comenta os desafios das mulheres na ciência. Lembra que a ciência já foi fechada em si mesma e que a distribuição do \"capital científico\" **nunca foi igual entre os gêneros**: as mulheres foram excluídas da educação formal por muito tempo. Depois diz que a ONU criou o **Dia Internacional das Mulheres e Meninas na Ciência** (11 de fevereiro), como meta de desenvolvimento sustentável, para incentivar a participação igualitária, \"**mas, ainda assim, apenas 30%** das estudantes\" que entram na universidade escolhem carreiras de STEM.\n\nA pergunta: que elemento a autora destaca para comprovar a desigualdade de gênero na pesquisa?",
        "A prova da tese vem no último parágrafo: mesmo com uma **meta da ONU** e um dia dedicado ao tema, **só 30%** das universitárias escolhem STEM. A existência da meta mostra que o problema é reconhecido internacionalmente, e o \"mas, ainda assim\" mostra que ele persiste. A autora destaca a **apresentação de meta da ONU para o desenvolvimento sustentável**. Resposta **D**.",
        {"A": "Bourdieu é citado para falar da ciência fechada em si mesma, não da desigualdade de gênero.",
         "B": "O texto não diz que as meninas desconhecem as carreiras de STEM.",
         "C": "A circulação restrita das pesquisas é contexto histórico sobre a ciência em geral, não prova de desigualdade entre gêneros.",
         "E": "O texto não fala de falta de oferta de cursos tecnológicos nas universidades."},
        "Para achar a **comprovação** de uma tese, procure o trecho com dado ou fato concreto. Aqui: a meta da ONU seguida do \"mas, ainda assim, apenas 30%\".",
        [rec("ot44", "correta", "O Tempo"), rec("tm_lc", "analise", "Toda Matéria")],
        [cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Desigualdade de gênero na ciência: tese e comprovação"),
         cl(LP, ARG, "organização e progressão textual", "Uso de dados e de referência institucional como prova")],
        "**Objetivo:** identificar o elemento usado para sustentar uma tese.\n\n**O que facilita:** o conectivo \"mas, ainda assim\" destaca o dado final.\n\n**O que dificulta:** A atrai porque citar um sociólogo parece argumento de autoridade, mas ele não fala de gênero.",
        "Peça que a turma pesquise três cientistas brasileiras (por exemplo, nas áreas de saúde, física e computação) e apresente suas contribuições. Discuta por que meninas escolhem menos carreiras de exatas.",
        "Pesquisadoras brasileiras tiveram papel de destaque recente, como no sequenciamento rápido do coronavírus no início da pandemia. Programas como o \"Meninas nas Ciências\" tentam aumentar a presença feminina em STEM.",
        recp("ot44", "tm_lc"),
        (OT.format(n=44), TM)),
    "45": mc(
        "Na charge de Reinaldo Figueiredo (revista *piauí*), um homem cumprimenta um robô: \"E aí? Tudo bem?\". O robô responde com outra pergunta: \"**A minha resposta será usada no treinamento de alguma inteligência artificial?**\"\n\nA pergunta: como a charge ironiza o comportamento humano?",
        "Normalmente, são as **pessoas** que desconfiam de que suas conversas e dados serão usados para treinar IAs. Na charge, os papéis se invertem: é a **máquina** que, diante de uma pergunta banal, se preocupa com o uso de seus dados. A ironia está em **expor a preocupação da máquina com o uso de dados**, e assim mostrar a desconfiança que tomou conta das nossas interações. Resposta **E**.",
        {"A": "O robô não defende o treinamento de máquinas; ele desconfia dele.",
         "B": "A charge não diminui a pergunta do homem; ela é apenas um cumprimento comum.",
         "C": "Não há sugestão de capacitar uma inteligência artificial.",
         "D": "A charge apresenta um diálogo, mas isso é a descrição da cena, não o modo como ela ironiza."},
        "Em charges, procure a **inversão** ou o **exagero**: aqui, o robô tem a reação que esperaríamos de um ser humano.",
        [rec("ot45", "correta", "O Tempo"), rec("tm_lc", "analise", "Toda Matéria")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Charge sobre uso de dados para treinar inteligência artificial"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Ironia por inversão de papéis entre homem e máquina")],
        "**Objetivo:** interpretar o efeito irônico de uma charge.\n\n**O que facilita:** a resposta inesperada do robô.\n\n**O que dificulta:** D descreve a charge sem interpretá-la; quem não percebe a inversão de papéis pode escolhê-la.",
        "Peça que a turma leia os termos de uso de um aplicativo que usa e procure se os dados podem ser usados para treinar IA. Depois, criem charges que invertam papéis entre pessoas e máquinas.",
        "Empresas de tecnologia passaram a usar conversas e publicações de usuários para treinar modelos de IA, e órgãos de proteção de dados, como a ANPD no Brasil, já discutiram limites para essa prática.",
        recp("ot45", "tm_lc"),
        (OT.format(n=45), TM)),
}

salvar(PROVA, F)
