#!/usr/bin/env python3
"""ENEM 2017, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 56 a 65 (Ciências Humanas).

Todas as questões deste lote têm resolução publicada do Descomplica (endereços vistos em busca, em
r2017rea_D1_comum.py). As que antes não tinham link mantêm a conferência por dois caminhos (regra 8)
registrada na análise do professor.
"""
from base import cl, mc, rec, recp, salvar
from r2017rea_D1_comum import (DIV, EST, FIL, FILC, GEO, GEOC, HIS, HISC, NAT, ORG, PROVA, SOC, SOCC, dc, inep)

IND = "dc17r_indice"
R8D = ("\n\n**Resolução publicada localizada** (Descomplica, nos recursos); conferência por dois caminhos (regra 8): ")
d56, v56 = dc("56", "racismo institucional e ações afirmativas")
d58, v58 = dc("58", "Fanon e os salões de beleza étnicos")
d60, v60 = dc("60", "Braudel e a difusão do garfo individual")
d57, v57 = dc("57", "fronteira agrícola no semiárido nordestino")
d59, v59 = dc("59", "o novo rural brasileiro")
d61, v61 = dc("61", "bloco-diagrama com sulcos e ravinas")
d62, v62 = dc("62", "Ignacy Sachs e as políticas compensatórias")
d63, v63 = dc("63", "movimentos LGBT")
d64, v64 = dc("64", "Walter Benjamin, crítica e propaganda")
d65, v65 = dc("65", "Milton Santos e a infraestrutura do território")

F = {
    "56": mc(
        "Texto de Anthony Giddens (*Sociologia*): \"O **racismo institucional** é a negação coletiva de uma organização em prestar serviços adequados para pessoas por causa de sua cor, cultura ou origem étnica. Pode estar associado a formas de preconceito inconsciente, desconsideração e reforço de estereótipos que colocam algumas pessoas em situações de desvantagem.\" O enunciado acrescenta que esse argumento questiona a ideia de universalidade e justifica políticas antirracismo.\n\nA pergunta: no Brasil, que política é exemplo disso?",
        "Se as instituições tratam grupos de forma desigual, tratar todos \"igualmente\" mantém a desvantagem. As **ações afirmativas** (como as cotas raciais nas universidades e concursos) dão tratamento diferenciado para corrigir essa desigualdade. Resposta **C**.",
        {"A": "Reformar o Código Penal não é política específica de combate ao racismo institucional.",
         "B": "Elevar a renda mínima é política social universal, sem recorte racial.",
         "D": "A legislação eleitoral não trata de serviços prestados por organizações.",
         "E": "Censura aos meios de comunicação seria contrária à liberdade de expressão e não é política antirracista."},
        "Se a regra \"igual para todos\" mantém a desvantagem, que tipo de política trata de forma diferente para igualar?",
        [rec(d56, "correta", "Descomplica")],
        [cl(SOC, SOCC, "Relações étnico-raciais", "Racismo institucional e ações afirmativas"),
         cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "Cotas raciais no Brasil")],
        "**Objetivo:** relacionar o conceito de racismo institucional a uma política pública.\n\n**O que facilita:** \"ações afirmativas\" é o nome clássico dessas políticas.\n\n**O que dificulta:** B é política de inclusão, mas sem recorte racial.\n\n" + inep("H25"),
        "Peça aos alunos que pesquisem a Lei de Cotas (Lei 12.711/2012) e os resultados da sua avaliação.",
        "A Lei de Cotas foi revista e renovada em 2023, mantendo a reserva de vagas para pretos, pardos, indígenas e quilombolas.",
        recp(d56, IND),
        (v56,)),
    "57": mc(
        "Texto da Abrasco: a **fronteira agrícola chega ao semiárido nordestino** com empresas transnacionais e nacionais que, aproveitando o fácil acesso a terra e água, se voltam para a **fruticultura irrigada** e o **cultivo de camarões**. O modelo do **agro-hidronegócio** usa extensas áreas, com desmatamento e perda de biodiversidade.\n\nA pergunta: que consequência essa inovação técnica trouxe para a região?",
        "Frutas irrigadas (como as do polo Petrolina-Juazeiro) e camarão são produzidos principalmente para **exportação**, por empresas ligadas ao mercado mundial. A consequência foi a **intensificação da participação da região no mercado global**. Resposta **A**.",
        {"B": "O modelo concentra terras em grandes áreas; não redistribui.",
         "C": "O texto fala em desmatamento e comprometimento da biodiversidade.",
         "D": "O agronegócio irrigado usa insumos químicos; não é cultivo orgânico.",
         "E": "O modelo é empresarial e de grande escala, não de agricultura familiar."},
        "Empresas transnacionais, frutas e camarão: para onde vai essa produção?",
        [rec(d57, "correta", "Descomplica")],
        [cl(GEO, EST, "Produção e transformação dos espaços agrários", "Fruticultura irrigada e carcinicultura no semiárido"),
         cl(GEO, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Inserção do semiárido no mercado global")],
        "**Objetivo:** relacionar modernização agrícola e globalização.\n\n**O que facilita:** as alternativas B a E contradizem o texto.\n\n**O que dificulta:** o texto é crítico ao modelo, e o aluno pode estranhar uma resposta que parece \"positiva\".\n\n" + inep("H28") + R8D + "(1) pelo texto: empresas transnacionais e produtos tipicamente exportados (frutas, camarão) indicam integração ao mercado mundial; (2) por eliminação: o texto fala em extensas áreas e desmatamento, o que contradiz redistribuição (B), biodiversidade (C), orgânicos (D) e agricultura familiar (E). Os dois caminhos dão A.",
        "Mostre no mapa o polo Petrolina-Juazeiro e pesquise para quais países vão as frutas produzidas ali.",
        "O Vale do São Francisco é hoje um dos maiores exportadores de manga e uva do país, ao mesmo tempo em que enfrenta disputas pelo uso da água.",
        recp(d57, IND),
        (v57,)),
    "58": mc(
        "**Texto I**: em *Pele negra, máscaras brancas* (1952), **Frantz Fanon** disse que \"para o negro, há somente um destino\" e que esse destino é branco: as aspirações de muitos povos colonizados foram formadas pelo pensamento colonial. **Texto II** (Nilma Lino Gomes): os **salões de beleza \"étnicos\"**, ao se apresentarem como **divulgadores de uma autoimagem positiva do negro** numa sociedade racista, se colocam no cerne de uma luta política e ideológica.\n\nA pergunta: no Brasil, o desdobramento dessa mudança na construção identitária revela o quê?",
        "O texto I mostra o negro levado a desejar ser branco; o texto II mostra o movimento oposto: valorizar o cabelo crespo e a estética negra. A mudança revela a **valorização de traços culturais** (e físicos) negros. Resposta **A**.",
        {"B": "Salões de beleza não praticam resistência violenta.",
         "C": "O texto diz que os salões não são entidades militantes; não há organização partidária.",
         "D": "A afirmação da autoimagem fortalece, não enfraquece, os vínculos comunitários.",
         "E": "É o contrário: os salões contestam a submissão ao padrão branco."},
        "O que muda do texto I (destino branco) para o texto II (autoimagem positiva do negro)?",
        [rec(d58, "correta", "Descomplica")],
        [cl(SOC, SOCC, "Relações étnico-raciais", "Estética negra e afirmação identitária"),
         cl(SOC, DIV, "História cultural dos povos africanos", "Fanon e a crítica ao pensamento colonial")],
        "**Objetivo:** relacionar crítica ao colonialismo e afirmação da identidade negra.\n\n**O que facilita:** a expressão \"autoimagem positiva\".\n\n**O que dificulta:** C pode atrair quem lê \"luta política\" ao pé da letra.\n\n" + inep("H14"),
        "Discuta com a turma a transição capilar e o movimento de valorização do cabelo crespo nas redes sociais.",
        "A Marcha do Orgulho Crespo, no Brasil, e leis contra a discriminação por cabelo, como o CROWN Act em estados dos EUA, mostram a força desse movimento.",
        recp(d58, IND),
        (v58,)),
    "59": mc(
        "Texto de José Graziano da Silva (\"O novo rural brasileiro\"): está cada vez mais difícil separar rural e urbano. O rural só pode ser entendido como **um continuum do urbano**; e **as cidades não podem mais ser identificadas apenas com a indústria, nem os campos com a agricultura e a pecuária**.\n\nA pergunta: de que resultam essas articulações espaciais?",
        "O campo hoje tem agroindústrias, turismo rural, serviços; a cidade abriga sedes de empresas do agronegócio, pesquisa, comércio de insumos. Isso acontece porque os lugares estão **integrados nas mesmas cadeias produtivas** (do insumo à agroindústria e ao varejo). Resposta **C**.",
        {"A": "O texto não fala em aumento de riqueza nas propriedades.",
         "B": "O texto diz que o campo não é só agricultura; não fala em mais empregos nas áreas cultiváveis (a mecanização, aliás, reduz esses empregos).",
         "D": "Não há menção à redução das desigualdades.",
         "E": "Crises financeiras não aparecem no texto."},
        "Por que hoje é difícil dizer onde termina a cidade e começa o campo? O que liga um ao outro?",
        [rec(d59, "correta", "Descomplica")],
        [cl(GEO, EST, "Produção e transformação dos espaços agrários", "O novo rural brasileiro: continuum rural-urbano"),
         cl(GEO, GEOC, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Relação campo-cidade")],
        "**Objetivo:** explicar a integração campo-cidade.\n\n**O que facilita:** a ideia de \"continuum\".\n\n**O que dificulta:** A e B parecem consequências plausíveis, mas não são a causa da integração.\n\n" + inep("H19") + R8D + "(1) pela causa: se campo e cidade deixam de ter funções exclusivas (indústria/agricultura), é porque participam das mesmas cadeias produtivas (agroindústria, serviços); (2) por eliminação: nenhuma das outras alternativas (riqueza, empregos, desigualdade, crises) é mencionada no texto como fator. Os dois caminhos dão C.",
        "Peça aos alunos que sigam o caminho de um produto (o leite, o café) do campo até o supermercado e listem as atividades urbanas envolvidas.",
        "O crescimento das cidades do agronegócio no Centro-Oeste, como Sorriso (MT), mostra a fusão entre economia rural e urbana.",
        recp(d59, IND),
        (v59,)),
    "60": mc(
        "Texto de **Fernand Braudel** (*Civilização material*): o garfo grande de dois dentes, usado para servir carnes aos convidados, é antigo, mas não o **garfo individual**. Este data do **século XVI**, difundiu-se a partir de Veneza e da Itália, mas **com lentidão**; o uso só se generalizou por volta de 1750.\n\nA pergunta: na transição para a modernidade, a que se relaciona o uso do garfo individual?",
        "O garfo individual faz parte do chamado **processo civilizador** (Norbert Elias): novas regras de etiqueta à mesa, que separam o corpo do alimento e distinguem grupos sociais. Seu uso se relaciona à **construção de hábitos sociais**. Resposta **A**.",
        {"B": "Na época, a difusão do garfo não se ligava a medidas sanitárias oficiais; era etiqueta.",
         "C": "O texto não fala de mais refeições em família.",
         "D": "O garfo surge na Itália renascentista, mas o texto destaca a lenta difusão de um costume, não a valorização da cultura do Renascimento.",
         "E": "Não há relação com laicização do comportamento."},
        "Se o garfo levou dois séculos para se espalhar, ele é uma tecnologia ou um costume que precisou ser aprendido?",
        [rec(d60, "correta", "Descomplica")],
        [cl(HIS, DIV, "Cultura Material e imaterial", "O garfo individual e o processo civilizador"),
         cl(HIS, HISC, "Idade Moderna", "História do cotidiano: Braudel")],
        "**Objetivo:** relacionar cultura material e mudança de hábitos.\n\n**O que facilita:** a lentidão da difusão indica costume.\n\n**O que dificulta:** D (Renascimento) aproveita a menção a Veneza e ao século XVI.\n\n" + inep("H3"),
        "Peça aos alunos que pesquisem regras de etiqueta antigas e atuais e discutam quem as define e por quê.",
        "Debates sobre comer com as mãos em restaurantes de culinárias africanas e asiáticas mostram que as \"boas maneiras\" variam entre culturas.",
        recp(d60, IND),
        (v60,)),
    "61": mc(
        "Bloco-diagrama (Suertegaray, *Terra: feições ilustradas*): uma **elevação** com encostas profundamente **entalhadas por sulcos e ravinas**, que descem em direção a um **vale estreito por onde corre um rio**, à direita do bloco; o material desgastado escorre pelas encostas até o vale.\n\nA pergunta: os processos erosivos mostrados decorrem de quê?",
        "Os sulcos que descem das encostas e o vale escavado na lateral do bloco mostram o trabalho da água corrente, que escava e transporta o material. A erosão decorre da **ação de cursos de água**. Resposta **E**.",
        {"A": "A resistência das rochas influencia a erosão, mas não é o agente que a provoca.",
         "B": "Instabilidade do terreno (movimentos de massa, tectonismo) não é o que o desenho mostra; os sulcos são de escoamento.",
         "C": "O desenho não mostra perfil de solo nem sua profundidade.",
         "D": "Não há construções, estradas ou plantações no desenho: não há intervenção humana."},
        "Olhe para as linhas que descem das encostas e para o vale à direita. O que escava esse tipo de forma?",
        [rec(d61, "correta", "Descomplica")],
        [cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Erosão fluvial e pluvial em bloco-diagrama")],
        "**Objetivo:** interpretar um bloco-diagrama e reconhecer o agente erosivo.\n\n**O que facilita:** o rio e os sulcos estão desenhados.\n\n**O que dificulta:** o desenho é em preto e branco e exige atenção; B e D usam termos comuns em questões de erosão.\n\n" + inep("H26") + R8D + "(1) pela forma: sulcos convergindo para um vale em V com um canal no fundo são marcas de escoamento de água; (2) por eliminação: não há elementos humanos (D), nem perfil de solo (C), e a resistência geológica (A) e a instabilidade (B) são condições, não o agente desenhado. Os dois caminhos dão E.",
        "Faça com a turma uma maquete de areia e regue-a com um regador para ver a formação de sulcos e ravinas.",
        "Voçorocas em áreas de pastagem degradada, no Centro-Oeste e no Sudeste, mostram a força da erosão causada pela água.",
        recp(d61, IND),
        (v61,)),
    "62": mc(
        "Texto de Ignacy Sachs (*Inclusão social pelo trabalho decente*): \"Enquanto persistirem as grandes diferenças sociais e os níveis de exclusão que conhecemos hoje no Brasil, **as políticas sociais compensatórias serão indispensáveis**.\"\n\nA pergunta: as ações referidas são legitimadas por qual concepção de política pública?",
        "Políticas compensatórias (como transferência de renda) existem para reduzir a desigualdade de partida entre as pessoas. São legitimadas por uma concepção **centrada na regulação de oportunidades**: o Estado atua para equilibrar as chances de quem está em desvantagem. Resposta **E**.",
        {"A": "Clientelismo (troca de favores por apoio político) é um desvio, não uma concepção que legitime as políticas.",
         "B": "A liberdade de iniciativa (visão liberal) defende menos intervenção do Estado, o contrário de políticas compensatórias.",
         "C": "Relações de parentesco são privadas; não fundamentam política pública.",
         "D": "Políticas públicas são do Estado, não de organizações religiosas."},
        "\"Compensar\" o quê? Pense na diferença de chances entre ricos e pobres.",
        [rec(d62, "correta", "Descomplica")],
        [cl(SOC, SOCC, "Desigualdade e estratificação social", "Políticas sociais compensatórias"),
         cl(SOC, SOCC, "Poder, Estado e cidadania", "O Estado e a igualdade de oportunidades")],
        "**Objetivo:** reconhecer o fundamento das políticas compensatórias.\n\n**O que facilita:** as alternativas A, C e D não são concepções de política pública.\n\n**O que dificulta:** B exige saber que a visão liberal é contrária à intervenção.\n\n" + inep("H25") + R8D + "(1) pelo texto: as políticas são necessárias \"enquanto persistirem\" as desigualdades, ou seja, servem para equilibrar oportunidades; (2) por eliminação: clientelismo, parentesco e religião (A, C, D) não são fundamentos de política pública estatal, e a liberdade de iniciativa (B) recusa a intervenção compensatória. Os dois caminhos dão E.",
        "Discuta com a turma o Bolsa Família e o Pé-de-Meia: quem recebe, quais as condições e o que se pretende mudar.",
        "O programa Pé-de-Meia, criado em 2024, paga incentivo a estudantes de baixa renda do ensino médio para reduzir a evasão escolar.",
        recp(d62, IND),
        (v62,)),
    "63": mc(
        "Texto de Júlio Simões: no Brasil e em outros países, os **movimentos LGBT** desafiam a condenação e a perseguição social contra desejos e comportamentos sexuais \"anticonvencionais\", associados a vergonha, pecado, doença. Falar do movimento LGBT é chamar a atenção para a sexualidade como **fonte de estigmas, intolerância e opressão**.\n\nA pergunta: o movimento social abordado se justifica pela defesa de que direito?",
        "O movimento luta contra o estigma e pelo reconhecimento de que as pessoas possam viver e expressar quem são sem perseguição: o **direito de afirmação identitária**. Resposta **E**.",
        {"A": "Organização sindical é pauta do movimento operário.",
         "B": "Participação partidária não é o fundamento do movimento descrito.",
         "C": "O texto critica a visão religiosa do \"pecado\"; o movimento não luta por manifestação religiosa.",
         "D": "Formação profissional não aparece no texto."},
        "Contra o que o movimento luta: vergonha, pecado, doença. O que ele quer afirmar?",
        [rec(d63, "correta", "Descomplica")],
        [cl(SOC, SOCC, "Gênero e sexualidade", "Movimento LGBT e afirmação identitária"),
         cl(SOC, SOCC, "Movimentos sociais", "Novos movimentos sociais e identidade")],
        "**Objetivo:** identificar a pauta de um movimento social identitário.\n\n**O que facilita:** as outras alternativas não têm relação com o texto.\n\n**O que dificulta:** quase nada.\n\n" + inep("H10") + R8D + "(1) pelo texto: o movimento combate estigmas ligados à sexualidade, o que é luta por reconhecimento da identidade; (2) por eliminação: sindicato, partido, religião e formação profissional (A a D) são pautas de outros movimentos. Os dois caminhos dão E.",
        "Apresente aos alunos o conceito de \"novos movimentos sociais\" (feminista, negro, LGBT, ambiental) e compare com o movimento operário.",
        "Em 2019 o STF equiparou a homofobia e a transfobia ao crime de racismo, uma conquista do movimento LGBT.",
        recp(d63, IND),
        (v63,)),
    "64": mc(
        "Texto de **Walter Benjamin** (*Rua de mão única*): \"A crítica é uma questão de **distância certa**.\" O olhar mercantil, a **propaganda**, \"arrasa o espaço livre da contemplação e **aproxima tanto as coisas**, coloca-as tão debaixo do nariz\" quanto o automóvel que sai da tela de cinema e cresce em nossa direção. Assim como o cinema não oferece uma observação crítica completa, mas só sua \"**espetacular, rígida e repentina proximidade**\", a propaganda transporta as coisas para o primeiro plano.\n\nA pergunta: por que, segundo Benjamin, a propaganda dificulta a análise crítica?",
        "A crítica precisa de distância; a propaganda apresenta as coisas tão próximas e espetaculares que não sobra espaço para pensar. Essa proximidade é uma **ilusão** produzida pela imagem (como o carro que \"sai\" da tela). A causa é o **caráter ilusório das imagens**. Resposta **A**.",
        {"B": "O texto não fala de evolução constante da tecnologia.",
         "C": "O texto não trata de acontecimentos passageiros, mas do modo como as coisas são mostradas.",
         "D": "A propaganda não oferece \"conteúdo objetivo\"; ela é espetacular.",
         "E": "Para Benjamin, a propaganda não emancipa; ela impede a contemplação crítica."},
        "O carro que \"sai\" da tela do cinema está mesmo vindo em nossa direção? O que isso diz sobre a imagem da propaganda?",
        [rec(d64, "correta", "Descomplica")],
        [cl(FIL, FILC, "Filosofia contemporânea", "Walter Benjamin: propaganda e perda da distância crítica"),
         cl(FIL, FILC, "Estética", "Imagem, cinema e crítica")],
        "**Objetivo:** interpretar um trecho de filosofia contemporânea sobre a cultura de massa.\n\n**O que facilita:** a comparação com o cinema.\n\n**O que dificulta:** o texto é denso e metafórico; a palavra \"ilusório\" não aparece, é preciso inferi-la.\n\n" + inep("H21") + R8D + "(1) pelo argumento: crítica exige distância, e a propaganda cria uma proximidade \"espetacular\" e artificial (o carro que sai da tela), ou seja, ilusória; (2) por eliminação: o texto não fala de tecnologia em evolução (B), de efemeridade (C), e nega objetividade (D) e emancipação (E). Os dois caminhos dão A.",
        "Mostre propagandas em close (comida, carros) e discuta com a turma o que a imagem esconde ao aproximar tanto o produto.",
        "Filtros, vídeos curtos e publicidade de influenciadores levam ao extremo a \"proximidade espetacular\" de que fala Benjamin.",
        recp(d64, IND),
        (v64,)),
    "65": mc(
        "Texto de Milton Santos e María Laura Silveira (*O Brasil: território e sociedade*): investimentos em infraestrutura preparam o território para a economia global, com pontos de **tecnologia de ponta**, como a **agricultura de precisão**. Nos pomares paulistas, começou a ser usada uma **máquina norte-americana capaz de colher cem pés de laranja por hora**, controlada por computadores.\n\nA pergunta: qual a consequência socioambiental dessa tecnologia no Brasil?",
        "Máquinas caras e de alta tecnologia só estão ao alcance de grandes empresas. Elas produzem mais barato e mais rápido, e o pequeno produtor, sem capital, não consegue competir. A consequência é a **redução da competitividade do pequeno produtor**. Resposta **D**.",
        {"A": "A agricultura de precisão intensifica a produção; não diminui o uso do solo.",
         "B": "O texto fala de colheita mecanizada, não de irrigação ou uso de aquíferos.",
         "C": "A máquina de colheita não tem relação direta com o cultivo orgânico.",
         "E": "A laranja paulista é monocultura de exportação; a tecnologia fortalece esse modelo, que não é policultor."},
        "Quem pode comprar uma máquina importada, controlada por computador? E quem fica para trás?",
        [rec(d65, "correta", "Descomplica")],
        [cl(GEO, EST, "Produção e transformação dos espaços agrários", "Agricultura de precisão e concentração produtiva"),
         cl(GEO, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Meio técnico-científico-informacional")],
        "**Objetivo:** relacionar modernização técnica e desigualdade no campo.\n\n**O que facilita:** a máquina cara e importada.\n\n**O que dificulta:** \"socioambiental\" pode puxar para alternativas ambientais (A, B, C).\n\n" + inep("H19") + R8D + "(1) pela lógica econômica: tecnologia cara reduz custo de quem pode comprá-la e aumenta a distância para quem não pode, o pequeno produtor; (2) por eliminação: a colheita mecanizada não diminui o uso do solo (A), não envolve aquíferos (B) nem orgânicos (C), e reforça a monocultura, não a policultura (E). Os dois caminhos dão D.",
        "Peça aos alunos que pesquisem o conceito de meio técnico-científico-informacional, de Milton Santos, e deem exemplos na sua região.",
        "Drones, sensores e inteligência artificial no campo ampliam a agricultura de precisão, mas o custo ainda exclui muitos agricultores familiares.",
        recp(d65, IND),
        (v65,)),
}

salvar(PROVA, F)
