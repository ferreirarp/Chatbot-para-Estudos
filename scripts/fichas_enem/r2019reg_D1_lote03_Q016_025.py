#!/usr/bin/env python3
"""ENEM 2019, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 16 a 25."""
from base import cl, mc, salvar
from r2019reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar

registrar()
LP, ART = "Língua Portuguesa", "Artes"
LIT = "Estudo do texto literário"
REP = "representação literária: natureza, função, organização e estrutura do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
TXT = "Estudo do texto"
FUN = "Funções da linguagem e comunicação (complemento)"
DIG = "Estudo dos gêneros digitais"
ARV = "Produção e recepção de textos artísticos"

F = {
    "16": mc(
        "Crônica \"Ed Mort só vai\", de Luis Fernando Verissimo. O detetive Ed Mort se apresenta (\"Mort. Ed Mort. Detetive particular. Está na plaqueta.\") e descreve o escritório entre um fliperama e uma loja de carimbos, com telefone mudo e cinzeiro. Conta que comprou máscaras para fugir dos credores, viu a máscara do King Kong andando pelo chão porque **as baratas estavam roubando as máscaras**, pisoteou algumas, as outras atacaram a mesa e levaram a agenda (que estava em branco). Seu último caso fora com a balconista *topless* da ótica \"Erótica\".\n\nA pergunta: como o efeito de humor é construído, basicamente?",
        "O humor nasce do **encadeamento de acontecimentos absurdos** contados com naturalidade: baratas que roubam máscaras, atacam a mesa, levam a agenda; o detetive que \"sai ganhando\" porque a agenda estava vazia. É uma **sequenciação narrativa na qual se articulam eventos absurdos**. Resposta **D**.",
        {"A": "As frases curtas descrevem situações, não hábitos do personagem; e não é a segmentação que faz rir, é o absurdo do que acontece.",
         "B": "Não há destaque especial para o verbo nas orações; muitas frases nem têm verbo (\"Mort. Ed Mort.\").",
         "C": "Os períodos curtos são um traço de estilo do texto, mas sozinhos não produzem humor; o que diverte é o conteúdo absurdo da sequência.",
         "E": "A repetição \"Está na plaqueta\" abre e fecha o texto, mas não há predomínio de informações redundantes."},
        "Pergunte: o que faz rir? A forma das frases ou **o que acontece** (baratas ladras de máscaras)?",
        recs(16),
        [cl(LP, LIT, GEN, "Humor pelo absurdo na crônica de Verissimo (Ed Mort)"),
         cl(LP, TXT, "modos de organização da composição textual", "Sequência narrativa na crônica humorística")],
        "**Objetivo:** identificar o recurso que produz humor numa crônica.\n\n**O que facilita:** os eventos são claramente absurdos.\n\n**O que dificulta:** C descreve um traço real do estilo de Ed Mort (frases curtas), o que pode confundir quem não separa estilo de efeito de humor."
        + inep(16),
        "Peça que a turma reescreva o trecho com períodos longos e sem os eventos absurdos (só a descrição do escritório). O texto ainda é engraçado? E o contrário?",
        "Séries e esquetes de humor na internet usam a mesma técnica: tratar com seriedade uma situação absurda.",
        recsp(16),
        fontes(16)),
    "17": mc(
        "Infográfico da revista *Época*, \"Os tipos cheios de si\": o turista em tempo integral (posta fotos de férias o ano todo), o baladeiro vida louca, o bem relacionado de ocasião (foto com famoso), a mãe orgulhosa demais, a única bem-amada (expõe o parceiro), o exibido humilde, o gourmet de aparências (\"É clique no prato\") e o(a) lindo(a) demais para não mostrar (*selfie*).\n\nA pergunta: os comportamentos estimulados pelas redes sociais revelam o quê?",
        "Todos os \"tipos\" têm algo em comum: mostram demais a própria vida (viagens, festas, filhos, namoro, comida, rosto) para chamar atenção. O título já diz: \"cheios de si\". É a **exposição exagerada dos indivíduos**. Resposta **A**.",
        {"B": "O tom do infográfico é irônico, mas os usuários não são retratados como cômicos e ingênuos; são exibidos.",
         "C": "Nenhum dos tipos se engaja em causas sociais; todos falam de si.",
         "D": "Ninguém se esconde atrás de avatar; ao contrário, todos mostram o próprio rosto e a própria vida.",
         "E": "Os tipos não fazem autocrítica; o \"exibido humilde\" só finge modéstia."},
        "Ache o **ponto comum** de todos os quadros. O título (\"cheios de si\") é a pista.",
        recs(17),
        [cl(LP, DIG, "a caracterização dos interlocutores na comunicação tecnológica", "Tipos de usuários das redes sociais e exposição excessiva"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Infográfico com ilustrações e legendas irônicas")],
        "**Objetivo:** depreender a ideia comum a vários elementos de um infográfico.\n\n**O que facilita:** o título e as descrições irônicas.\n\n**O que dificulta:** quase nada; questão facílima."
        + inep(17),
        "Peça que a turma crie um novo \"tipo cheio de si\" no mesmo formato (nome, desenho e legenda irônica).",
        "O debate sobre saúde mental, comparação social e exposição nas redes (incluindo crianças e adolescentes) segue forte; o ECA Digital (Lei 15.211/2025) trouxe regras de proteção a menores na internet.",
        recsp(17),
        fontes(17)),
    "18": mc(
        "Texto de Marcelo Branco: software livre é programa construído de forma colaborativa pela internet por uma comunidade internacional de desenvolvedores (hackers no sentido de \"quem ama programar\"). O **código-fonte é aberto**, e a ideia original pode ser aperfeiçoada e devolvida à comunidade; nos programas convencionais, o código é secreto e pertence à empresa. \"O que está em jogo é o controle da inovação tecnológica\"; software livre é questão de liberdade de expressão.\n\nA pergunta: por que a criação de softwares livres contribui para a produção do conhecimento?",
        "Com o código aberto, qualquer um pode estudar, usar, melhorar e redistribuir o programa. O conhecimento deixa de ser propriedade de uma empresa e circula entre todos. Isso **democratiza o acesso a produtos construídos coletivamente**. Resposta **A**.",
        {"B": "O texto não diz que o software livre torna os sistemas mais complexos.",
         "C": "O texto não fala de qualificação de usuários para usar tecnologias; fala de acesso ao código e colaboração.",
         "D": "É o oposto: o software livre é aberto e transparente; não há menção a coleta de dados confidenciais.",
         "E": "O texto não trata de inserção profissional de hackers; os desenvolvedores são independentes e colaboram voluntariamente."},
        "Palavras-chave do texto: **colaborativa**, **código aberto**, **devolvida à comunidade**. Tudo aponta para acesso coletivo.",
        recs(18),
        [cl(LP, DIG, "a função social das novas tecnologias", "Software livre, código aberto e democratização do conhecimento"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Defesa do software livre como liberdade de expressão")],
        "**Objetivo:** reconhecer a função social de uma tecnologia colaborativa.\n\n**O que facilita:** a oposição entre código aberto e código secreto.\n\n**O que dificulta:** C e E parecem benefícios plausíveis, mas não estão no texto."
        + inep(18),
        "Mostre exemplos de software livre que os alunos usam (Firefox, LibreOffice, Android em parte, Wikipédia como conhecimento colaborativo) e discuta licenças livres.",
        "Modelos de inteligência artificial de pesos abertos reacenderam o debate entre conhecimento aberto e fechado na tecnologia.",
        recsp(18),
        fontes(18)),
    "19": mc(
        "Texto de *O Globo*: mais da metade das mães e um terço dos pais pesquisados discutem a educação dos filhos nas redes. Há um risco, a **exposição parental exagerada** (*oversharing*): uma foto \"engraçadinha\" pode constranger a criança aos 11 ou 12 anos. A exibição vira uma linha do tempo da vida dos filhos sem que eles tenham aprovado, e \"quando a criança cresce, sua privacidade pode já estar violada\".\n\nA pergunta: que impacto do compartilhamento parental excessivo o texto destaca?",
        "O texto termina dizendo que a privacidade da criança \"pode já estar violada\" e que os filhos não participaram da decisão. O impacto é o **desrespeito à intimidade das crianças** cujas imagens são divulgadas. Resposta **E**.",
        {"A": "O texto não fala de como os pais se comunicam com os filhos, e sim do que postam sobre eles.",
         "B": "O foco não é o comportamento dos filhos na internet, mas o dos pais.",
         "C": "Não se fala de distanciamento entre pais e filhos.",
         "D": "A troca de experiências aparece como motivo dos pais, mas o texto destaca o **risco**, não um benefício."},
        "A pergunta pede **impacto** (consequência). Vá para o fim do texto: \"sua privacidade pode já estar violada\".",
        recs(19),
        [cl(LP, DIG, "a caracterização dos interlocutores na comunicação tecnológica", "Exposição de crianças por pais nas redes (sharenting)"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Reportagem sobre riscos do compartilhamento parental")],
        "**Objetivo:** identificar a consequência apontada por uma reportagem.\n\n**O que facilita:** a última frase é explícita.\n\n**O que dificulta:** quase nada; questão facílima."
        + inep(19),
        "Discuta com a turma: alguém já se sentiu constrangido por uma foto antiga postada pela família? Que regras de bom senso os pais poderiam seguir?",
        "O ECA Digital (Lei 15.211/2025) e debates sobre \"adultização\" de crianças nas redes trouxeram o tema da exposição infantil para o centro da agenda.",
        recsp(19),
        fontes(19)),
    "20": mc(
        "Texto sobre o projeto **DataViva**, plataforma que oferece dados oficiais sobre exportações, atividades econômicas, localidades e ocupações de todo o Brasil. Começou analisando a economia mineira e evoluiu para um sistema completo, interativo e didático: em poucos cliques, o usuário conhece produtos exportados, volume de exportações por estado e município, perfil da população, atividades, ocupações formais e média salarial.\n\nA pergunta: entre as novas possibilidades das tecnologias, o que o texto destaca?",
        "A plataforma organiza dados oficiais e os torna fáceis de consultar, para que o usuário conheça a economia de um lugar e tome decisões. Isso é a **obtenção de informações estratégicas**. Resposta **C**.",
        {"A": "Auditoria é fiscalizar contas do governo; o DataViva mostra dados econômicos, não gastos públicos.",
         "B": "Não se trata de fazer propaganda de órgãos públicos.",
         "D": "\"Ambientes coletivos\" seriam espaços de interação entre usuários, o que o texto não menciona.",
         "E": "O texto fala do usuário consultando dados, não da comunicação entre órgãos administrativos."},
        "Releia o que o usuário consegue fazer \"em poucos cliques\": **conhecer** dados de exportação, população, salários. Isso é obter informação.",
        recs(20, "A"),
        [cl(LP, DIG, "a função social das novas tecnologias", "Plataformas de dados abertos (DataViva)"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Divulgação científica sobre ferramenta de dados")],
        "**Objetivo:** reconhecer a função social de uma plataforma de dados.\n\n**O que facilita:** o texto descreve o que o usuário pode consultar.\n\n**O que dificulta:** A e B mencionam o setor público, que aparece porque os dados são oficiais."
        + inep(20),
        "Abra com a turma um portal de dados abertos (IBGE Cidades, por exemplo) e peça que cada um descubra três informações sobre o próprio município.",
        "A Lei de Acesso à Informação (Lei 12.527/2011) e os portais de dados abertos do governo ampliaram o acesso a informações públicas.",
        recsp(20),
        fontes(20)),
    "21": mc(
        "Conto \"Menina\", de Ivan Ângelo (livro *A face horrível*), escrito nos anos 1960. Ana Lúcia (Tita) observa a mãe costurando e a admira (\"A mãe sabia tanto!\"). Tenta não pensar numa palavra, mas não se contém: \"— Mamãe, o que é desquitada?\" Tudo fica suspenso; a mãe para com a tesoura no ar, \"tudo sem solução podendo desabar\", a máquina avança \"desgovernada\" sobre o vestido.\n\nA pergunta: a narrativa põe em evidência uma dramaticidade centrada em quê?",
        "Nos anos 1960, a mulher **desquitada** (separada, antes da lei do divórcio de 1977) sofria forte preconceito. A menina sente que a palavra é proibida, e a pergunta paralisa a mãe. O drama vem de um **estigma social**, visto pelos olhos (e pelas sensações) de uma criança. Resposta **D**.",
        {"A": "O pai não é mencionado; não há como afirmar a ausência paterna como tema.",
         "B": "A mãe **paralisa** (\"parada com a tesoura no ar\"); não há reação intempestiva (brusca, explosiva).",
         "C": "A costura é o cenário, mas o conflito não é entre trabalho doméstico e emancipação.",
         "E": "A menina tem uma dúvida sobre uma palavra, não dúvidas existenciais; e não há percepção de abandono."},
        "Descubra o que significa **desquitada** e por que uma criança teria medo de perguntar isso nos anos 1960.",
        recs(21),
        [cl(LP, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Estigma da mulher desquitada visto pela perspectiva infantil"),
         cl(LP, LIT, REP, "Foco narrativo e fluxo de consciência no conto \"Menina\"")],
        "**Objetivo:** relacionar o conflito do conto ao contexto social de sua produção.\n\n**O que facilita:** o enunciado informa a década (1960), pista para o peso da palavra \"desquitada\".\n\n**O que dificulta:** quem não conhece o termo pode cair em A (pensando em pai ausente) ou E. Foi uma questão difícil, segundo os dados do INEP."
        + inep(21),
        "Explique a diferença entre desquite e divórcio (Lei do Divórcio, 1977) e peça que a turma imagine que outras palavras hoje carregam estigma semelhante.",
        "Desde a Emenda Constitucional 66/2010, o divórcio no Brasil pode ser pedido diretamente, sem separação prévia, o que mostra como a lei mudou junto com os costumes.",
        recsp(21),
        fontes(21)),
    "22": mc(
        "Poema \"Uma ouriça\", de João Cabral de Melo Neto. Se alguém se aproxima \"de longe\" (um estranho), ela se fecha em esfera e se eriça de espinhos, não passiva como o ouriço, nem só defensiva como o gato, mas **agressiva**, capaz de saltar \"para o assalto\". Se quem chega é alguém próximo, ela \"se desouriça\": o \"metal hermético e armado\" volta à \"carne de antes (côncava e propícia)\", e as molas do assalto viram \"molas em espiral (para o abraço)\".\n\nA pergunta: o poema metaforiza que atitude feminina?",
        "A ouriça é **firme e resistente** (tenaz) diante de quem não conhece, mas **se torna branda** e acolhedora com quem lhe é próximo: espinhos viram carne, assalto vira abraço. É a **tenacidade transformada em brandura**. Resposta **A**.",
        {"B": "A ouriça não se isola de todos: com quem é próximo, ela se abre.",
         "C": "Não há inércia: ela é ativa, capaz de salto e de abraço.",
         "D": "A atitude não é irreverente (desrespeitosa) nem cautelosa; é defesa firme e depois entrega.",
         "E": "A desconfiança existe diante do estranho, mas não se \"consuma\" em intolerância: ela se desfaz diante de quem se aproxima."},
        "Note as duas metades do poema: **se fecha / se desouriça**; **assalto / abraço**. A resposta precisa ter os dois polos.",
        recs(22),
        [cl(LP, LIT, GEN, "Metáfora animal e construção formal em João Cabral de Melo Neto"),
         cl(LP, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Geração de 45: rigor formal em A educação pela pedra")],
        "**Objetivo:** interpretar a metáfora central de um poema de João Cabral.\n\n**O que facilita:** a oposição assalto/abraço no último verso.\n\n**O que dificulta:** o vocabulário e as construções incomuns (\"se desouriça\", \"convexo integral de esfera\") exigem leitura atenta."
        + inep(22),
        "Peça que a turma desenhe as duas \"formas\" da ouriça (esfera de espinhos e abraço em espiral) e associe cada palavra do poema a uma delas.",
        "Discussões sobre como as mulheres precisam se proteger de estranhos (assédio em espaços públicos) ajudam a dar atualidade à leitura do poema.",
        recsp(22),
        fontes(22)),
    "23": mc(
        "Cartaz do ACNUR (Agência da ONU para Refugiados) com a Prefeitura de São Paulo e o Metrô: um par de tênis gastos e sujos sobre o chão escuro, e o texto \"VAMOS CALÇAR OS SAPATOS DOS REFUGIADOS **E DAR O PRIMEIRO PASSO** PARA ENTENDER SUA SITUAÇÃO\", com o site ensuszapatos.org.\n\nA pergunta: qual o objetivo do uso da imagem do calçado aliada ao texto verbal?",
        "\"Calçar os sapatos do outro\" é se colocar no lugar dele (empatia), e \"dar o primeiro passo\" é começar a agir. O tênis gasto **simboliza** esse convite: o cartaz chama o público a **aderir à causa dos refugiados**. Resposta **E**.",
        {"A": "O tênis gasto sugere dificuldade, mas o cartaz não critica as condições de vida; convida à empatia.",
         "B": "O calçado gasto lembra a caminhada, mas o objetivo do cartaz é o convite, não informar a extensão da trajetória.",
         "C": "Não há pedido de doações no cartaz.",
         "D": "A carência é sugerida, mas o cartaz não denuncia; ele chama à compreensão e ao engajamento (\"vamos\")."},
        "Repare no verbo \"**vamos**\" (convite) e na expressão \"calçar os sapatos do outro\" (colocar-se no lugar dele).",
        recs(23),
        [cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Cartaz do ACNUR: empatia com refugiados (calçar os sapatos do outro)"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Imagem simbólica aliada a expressão idiomática")],
        "**Objetivo:** relacionar imagem e texto num cartaz de campanha.\n\n**O que facilita:** o convite \"vamos\" e a expressão conhecida.\n\n**O que dificulta:** A, B e D descrevem algo que a imagem sugere; o aluno precisa ir ao **objetivo** do cartaz."
        + inep(23),
        "Peça que a turma traga um objeto que represente a própria história e explique por que o escolheu; depois discuta o que o tênis do cartaz \"conta\".",
        "O Brasil recebeu centenas de milhares de refugiados e migrantes venezuelanos pela Operação Acolhida; o ACNUR divulga relatórios anuais sobre deslocamentos forçados no mundo.",
        recsp(23),
        fontes(23)),
    "24": mc(
        "Trecho de \"Blues da piedade\", de Cazuza: \"Vamos pedir piedade / Senhor, piedade / Pra essa gente careta e covarde / Vamos pedir piedade / Senhor, piedade / Lhes dê grandeza e um pouco de coragem\".\n\nA pergunta: a letra se identifica com o gênero **ladainha** (oração com pedidos repetidos) essencialmente pelo uso de qual sequência textual?",
        "A ladainha é uma reza coletiva com pedidos repetidos. A letra usa o mesmo molde: \"**Vamos** pedir piedade\", \"Senhor, piedade\", \"**Lhes dê** grandeza\". São verbos no imperativo, que convocam o ouvinte a participar e fazem pedidos: sequência **injuntiva**. Resposta **C**.",
        {"A": "A letra não expõe nem explica um tema; ela pede e convoca.",
         "B": "Não há ações encadeadas no tempo, como numa narrativa.",
         "D": "\"Careta e covarde\" caracterizam um grupo, mas a letra não se organiza como descrição; isso não liga a canção à ladainha.",
         "E": "Não há argumentos (teses e justificativas); há pedidos e convocação."},
        "Ladainha = reza com pedidos repetidos. Pedido e convite (\"vamos\", \"dê\") = imperativo = sequência **injuntiva**.",
        recs(24),
        [cl(LP, TXT, "modos de organização da composição textual", "Sequência injuntiva: letra de canção no molde da ladainha"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Intergenericidade: canção que imita oração")],
        "**Objetivo:** identificar a sequência textual que aproxima dois gêneros.\n\n**O que facilita:** os verbos no imperativo são evidentes.\n\n**O que dificulta:** E pode atrair, porque injunção e argumentação ambas buscam ação do leitor; a diferença é que não há argumentos no texto."
        + inep(24),
        "Leia com a turma uma ladainha tradicional (\"Senhor, tende piedade de nós\") e a letra de Cazuza; peça que marquem verbos no imperativo nos dois textos.",
        "Canções que dialogam com outros gêneros (oração, carta, manifesto) seguem comuns na música brasileira e são cobradas no ENEM como intergenericidade.",
        recsp(24),
        fontes(24)),
    "25": mc(
        "Notícia: a Unidos da Tijuca venceu o Carnaval 2012 com enredo em homenagem ao centenário de **Luiz Gonzaga**, o Rei do Baião (\"O dia em que toda a realeza desembarcou na Avenida para coroar o Rei Luiz do Sertão\"), levando a cultura nordestina para a Sapucaí.\n\nA pergunta: o evento cultural relatado marca o quê?",
        "Uma escola de **samba** homenageou o rei do **baião**. No desfile, dois gêneros musicais brasileiros se encontram: o samba-enredo leva para a avenida o universo da música nordestina. É a **inter-relação entre dois gêneros musicais brasileiros**. Resposta **B**.",
        {"A": "Não há disputa entre os gêneros; o samba homenageia o baião.",
         "C": "O enredo fala de \"realeza\" de forma simbólica (o Rei do Baião), não de origens oligárquicas da cultura nordestina.",
         "D": "O baião não é apresentado como gênero esquecido a ser resgatado; a homenagem é ao centenário do artista.",
         "E": "A criatividade é citada, mas o que o evento \"marca\" culturalmente é o encontro entre samba e baião."},
        "Escola de samba (samba) + Rei do Baião (baião) = encontro de dois gêneros.",
        recs(25),
        [cl(ART, ARV, "Música", "Samba-enredo e baião: Unidos da Tijuca homenageia Luiz Gonzaga"),
         cl(ART, ARV, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Diálogo entre culturas regionais no carnaval")],
        "**Objetivo:** reconhecer o diálogo entre manifestações musicais brasileiras.\n\n**O que facilita:** a notícia nomeia escola de samba e Rei do Baião.\n\n**O que dificulta:** E parece correta por falar de samba-enredo e homenagem, mas não aponta o que o evento marca."
        + inep(25),
        "Toque um trecho de \"Asa Branca\" e um samba-enredo; peça que a turma compare instrumentos e ritmo.",
        "Enredos sobre artistas e culturas regionais seguem frequentes no carnaval carioca; o carnaval de escolas de samba é patrimônio cultural do Rio de Janeiro.",
        recsp(25),
        fontes(25)),
}

salvar(PROVA, F)
