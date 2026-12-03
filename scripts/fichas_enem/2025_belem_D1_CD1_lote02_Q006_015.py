#!/usr/bin/env python3
"""ENEM 2025, aplicação especial de Belém, 1º dia (caderno 1, azul): questões 6 a 15."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_belem_D1_CD1"
LP = "Língua Portuguesa"
TXT = "Estudo do texto"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
FUNC = "Funções da linguagem e comunicação (complemento)"
INEP = "https://download.inep.gov.br/enem/provas_e_gabaritos/2025_PV_impresso_D3_CD1.pdf"
MEMO = "https://www.memorizevestibular.com/blog/questoes/enem-2025-belem/dia-1-questao-{n}"
HPM = "https://hplusmed.com.br/resolve/enem/2025/belem/questao-{n}/"
HPM_IDX = "https://hplusmed.com.br/resolve/enem/2025/belem/"
MEMO_IDX = "https://www.memorizevestibular.com/blog/questoes/enem-2025-belem"
PFN_CAT = "https://profinho.com.br/blog/category/resolucao-de-questoes-enem/"

novo("inep_prova", "Caderno de questões do 1º dia, aplicação de Belém (INEP, PDF)", INEP, "apostila")
novo("hpm_idx", "Aplicação de Belém resolvida: gabarito e lista de questões", HPM_IDX, "comentario")
novo("memo_idx", "ENEM 2025 Belém: questões resolvidas, prova e gabarito", MEMO_IDX, "comentario")
novo("pfn_cat", "Questões do ENEM resolvidas: Linguagens e Humanas (índice)", PFN_CAT, "comentario")
for n in (6, 7, 11, 12):
    novo(f"memo{n}", f"Questão {n}: resolução passo a passo", MEMO.format(n=n), "comentario")
for n in (11, 12, 13):
    novo(f"hpm{n}", f"Questão {n} resolvida e comentada", HPM.format(n=n), "comentario")
novo("pfn11", "Questão 11: povos originários (comentário)", "https://profinho.com.br/blog/questao/linguagens/enem-2025-para/dia-1-questao-11", "comentario")
novo("cronica", "Crônica (gênero)", "https://pt.wikipedia.org/wiki/Cr%C3%B4nica_(g%C3%AAnero)", "wikipedia")
novo("genero_textual", "Gênero textual", "https://pt.wikipedia.org/wiki/G%C3%AAnero_textual", "wikipedia")
novo("tipo_textual", "Tipo textual (narrativo, descritivo, argumentativo...)", "https://pt.wikipedia.org/wiki/Tipo_textual", "wikipedia")
novo("operadores", "Operadores argumentativos", "https://pt.wikipedia.org/wiki/Operadores_argumentativos", "wikipedia")
novo("dialetologia", "Dialetologia (variação diafásica, diatópica e diastrática)", "https://pt.wikipedia.org/wiki/Dialetologia", "wikipedia")
novo("amerindios", "Povos ameríndios", "https://pt.wikipedia.org/wiki/Povos_amer%C3%ADndios", "wikipedia")
novo("lit_indigena", "Literatura indígena brasileira (categoria com autoras e autores)", "https://pt.wikipedia.org/wiki/Categoria:Literatura_ind%C3%ADgena_brasileira", "wikipedia")
novo("racismo_fut", "Racismo no futebol", "https://pt.wikipedia.org/wiki/Racismo_no_futebol", "wikipedia")
novo("racismo_br", "Racismo no Brasil", "https://pt.wikipedia.org/wiki/Racismo_no_Brasil", "wikipedia")
novo("polio", "Poliomielite", "https://pt.wikipedia.org/wiki/Poliomielite", "wikipedia")
novo("poliovirus", "Poliovírus", "https://pt.wikipedia.org/wiki/Poliov%C3%ADrus", "wikipedia")
novo("antivacina", "Movimento antivacina", "https://pt.wikipedia.org/wiki/Movimento_antivacina", "wikipedia")
novo("ruy", "Ruy Barbosa", "https://pt.wikipedia.org/wiki/Ruy_Barbosa_de_Oliveira", "wikipedia")
novo("ia_gen", "Inteligência artificial generativa", "https://pt.wikipedia.org/wiki/Intelig%C3%AAncia_artificial_generativa", "wikipedia")

USO = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
CRONICA = ("As questões 6 a 10 usam a mesma crônica, \"Saudades da secretária eletrônica\", de Antonio Prata. "
           "O narrador conta episódios do pai (o \"velho pai\"), que se perde entre WhatsApp, SMS, e-mail e redes sociais, esquece ideias e "
           "propõe \"cinco anos sem inventarem nada\". O narrador concorda e amplia a reflexão: cita Marx para dizer que o jeito como vivemos "
           "molda o jeito como pensamos.")

F = {
    "6": mc(
        CRONICA + "\n\nA pergunta: como a crônica mostra os impactos do desenvolvimento tecnológico na vida das pessoas?",
        "O fio que liga o texto inteiro é o **incômodo com o excesso**: o pai \"tá de saco cheio dessas coisas\", reclama dos muitos canais de mensagem, culpa a enxurrada de informação pelo esquecimento e propõe parar de inventar novidades. O narrador concorda e ironiza as atualizações sem fim. O impacto aparece como **descontentamento com o excesso de recursos digitais**. Resposta **E**.",
        {"A": "O esquecimento do pai aparece, mas como **efeito** do excesso de informação, não como prova de que a memória humana seja limitada por natureza.",
         "B": "Pai e filho conversam com humor e concordam entre si. Não há conflito familiar.",
         "C": "A troca constante de versões é criticada, mas é um exemplo dentro de algo maior: a sensação de sobrecarga.",
         "D": "A idade do pai é tratada com ironia (\"velho pai\" é um apelido); o narrador, mais jovem, sente o mesmo incômodo. O texto não fala de preconceito por idade."},
        "Em crônica, procure **o sentimento que se repete** do começo ao fim. Aqui: cansaço e irritação com \"essas coisas\".",
        [rec("memo6", "correta", "Memorize Vestibular"), rec("cronica", "enunciado"), rec("hpm_idx", "analise", "Hplusmed")],
        [cl(LP, TXT, "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Tema da crônica: excesso de recursos digitais"),
         cl(LP, "Estudo dos gêneros digitais", "a função social das novas tecnologias", "Sobrecarga de canais de comunicação e de informação")],
        "**Objetivo:** identificar como o texto representa os efeitos da tecnologia no cotidiano.\n\n**O que facilita:** o incômodo é repetido várias vezes, com expressões bem marcadas.\n\n**O que dificulta:** cada distrator pega um elemento real do texto (memória, troca de aparelhos, idade do pai) e o apresenta como o centro; só E resume o conjunto. O texto é longo e exige leitura atenta.\n\n**Dados do INEP:** habilidade H28; classificada no nível mais alto da escala de dificuldade (\"impossível\").",
        "Peça que a turma conte quantos aplicativos de mensagem usa e quantas notificações recebe por dia. Depois, em grupos, escrevam uma \"proposta do velho pai\" para a escola: que regra de uso da tecnologia faria sentido?",
        "A discussão sobre excesso de telas e sobrecarga de informação ganhou força com a restrição ao uso de celulares nas escolas brasileiras a partir de 2025.",
        recp("cronica", "memo6"),
        (MEMO.format(n=6), HPM_IDX, INEP)),
    "7": mc(
        CRONICA + "\n\nA pergunta: que característica do gênero crônica fica evidente nesse texto?",
        "A crônica parte de **cenas do cotidiano** (o pedido de x-salada de madrugada, a mensagem perdida) para chegar a uma **reflexão** sobre um tema atual: o excesso de tecnologia na vida contemporânea. O narrador comenta, opina, cita Marx e ironiza as atualizações de aplicativos. Isso é marca típica da crônica: **reflexão sobre um tema da vida contemporânea**. Resposta **D**.",
        {"A": "Há só um núcleo: o narrador e o pai. Vários núcleos narrativos são mais típicos de romances.",
         "B": "O texto cita vários episódios e generaliza a partir deles; não se prende a um único acontecimento flagrado.",
         "C": "Não existe um enredo com conflito a ser resolvido (começo, clímax, desfecho), como num conto.",
         "E": "O texto avança devagar, por comentários e reflexões; não há passagem rápida do tempo conduzindo uma narrativa."},
        "Crônica × conto: o conto organiza um **enredo**; a crônica usa o cotidiano como ponto de partida para **comentar** a vida.",
        [rec("cronica", "correta"), rec("genero_textual", "C"), rec("memo7", "analise", "Memorize Vestibular")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Crônica: reflexão sobre tema da vida contemporânea a partir do cotidiano")],
        "**Objetivo:** reconhecer as características do gênero crônica.\n\n**O que facilita:** o texto é claramente reflexivo e opinativo.\n\n**O que dificulta:** A, C e E descrevem características de gêneros narrativos (conto, romance), que podem confundir quem associa crônica só a \"historinha\".\n\n**Dados do INEP:** habilidade H1; nível mediano.",
        "Leve duas crônicas curtas (uma mais narrativa, outra mais reflexiva) e um conto. Peça que os alunos digam o que cada texto quer: contar uma história ou comentar o mundo?",
        "Antonio Prata publica crônicas em jornal, o suporte tradicional do gênero no Brasil, onde a crônica se firmou desde o século XIX.",
        recp("cronica", "genero_textual"),
        (MEMO.format(n=7), HPM_IDX, INEP)),
    "8": mc(
        CRONICA + "\n\nO narrador diz que o pai está \"injuriado com o **furdunço global** que estamos vivendo\". A pergunta: que estratégia o autor usa para mostrar que vivemos esse furdunço (essa bagunça)?",
        "O \"furdunço\" não é demonstrado com dados nem com especialistas, mas com **casos concretos do pai**: ele pede comida de madrugada porque não usa aplicativos, manda uma mensagem e não sabe mais por qual canal, esquece a própria ideia, se irrita com tantas plataformas. Esses relatos de dificuldade são a prova, bem-humorada, da confusão atual. Resposta **B**.",
        {"A": "Há menção a vários aplicativos e à \"secretária eletrônica\", mas o texto não se organiza comparando tecnologias entre si.",
         "C": "A lembrança da faculdade (Marx) aparece depois, para explicar **por que** a tecnologia molda o pensamento, não para provar o furdunço.",
         "D": "Não há pergunta retórica sobre Marx. As perguntas retóricas do texto são sobre o Adobe Reader e sobre o ar poluído.",
         "E": "Zuckerberg é citado com ironia, como possível \"vilão\", não como autoridade que confirma a tese."},
        "Para achar a estratégia argumentativa, pergunte: **o que o autor usa como prova?** Aqui, as histórias do pai.",
        [rec("tipo_textual", "correta"), rec("operadores", "dica"), rec("hpm_idx", "analise", "Hplusmed")],
        [cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Argumentação por exemplos (relatos do cotidiano)")],
        "**Objetivo:** identificar a estratégia argumentativa que sustenta uma tese numa crônica.\n\n**O que facilita:** os episódios do pai ocupam boa parte do texto.\n\n**O que dificulta:** o termo \"furdunço global\" aparece no meio do texto, e C e E pegam elementos reais (Marx, Zuckerberg) que parecem \"argumentos de autoridade\".\n\n**Dados do INEP:** habilidade H24; nível \"dificílima\". Não foram encontradas resoluções comentadas desta questão; o gabarito B aparece no índice da aplicação publicado pela Hplusmed. A resolução acima é própria.",
        "Monte um quadro com tipos de argumento (exemplo, dado, autoridade, comparação, causa-consequência). Peça que os alunos localizem na crônica um trecho para cada tipo, se houver, e discutam qual sustenta a ideia do \"furdunço\".",
        "Pesquisas sobre uso de telas e sobrecarga de notificações são frequentes no noticiário; o texto mostra que a crônica pode tratar do mesmo tema com humor, sem números.",
        recp("tipo_textual", "operadores"),
        (HPM_IDX, PFN_CAT, INEP)),
    "9": mc(
        CRONICA + "\n\nA pergunta: qual trecho reproduz uma **marca da oralidade** comum na fala de muitos brasileiros?",
        "Em \"e te escrevi **pra** não esquecer\", a preposição *para* aparece reduzida a **pra**, como a maioria dos brasileiros fala no dia a dia. Resposta **B**.\n\nRepare que as outras alternativas fazem o contrário: usam construções típicas da **escrita formal**, pouco comuns na fala.",
        {"A": "\"Eu **o** chamo\" usa o pronome oblíquo *o*, típico da escrita formal; na fala, é mais comum \"eu chamo ele\".",
         "C": "\"A razão **de ele** ... estarmos\" evita a contração \"dele\" antes de verbo no infinitivo, como manda a norma escrita. É uma marca de formalidade.",
         "D": "\"Minorá-lo\" (diminuí-lo) junta palavra rara e pronome em ênclise: duas marcas de registro formal.",
         "E": "\"Assistir **a** todas as séries\" segue a regência formal do verbo assistir (no sentido de ver). Na fala, é comum dizer \"assistir as séries\"."},
        "Em questões de oralidade, \"traduza\" cada trecho para o jeito como você falaria. O trecho que **não muda** é o que já está na fala.",
        [rec("dialetologia", "correta"), rec("pfn_cat", "analise", "Profinho")],
        [cl(LP, "Estudo dos aspectos linguísticos da língua portuguesa", USO, "Redução de para em pra como marca de oralidade"),
         cl(LP, "Gramática da língua portuguesa (complemento)", "Concordância, regência e colocação", "Formas formais: pronome oblíquo, ênclise, regência de assistir, de ele + infinitivo")],
        "**Objetivo:** reconhecer marcas de oralidade num texto escrito.\n\n**O que facilita:** \"pra\" é uma marca muito conhecida.\n\n**O que dificulta:** o aluno precisa perceber que as demais alternativas são justamente marcas da norma formal (ênclise, regência, \"de ele\"), e não confundir \"te escrevi\" com erro.\n\n**Dados do INEP:** habilidade H25; nível \"dificílima\". Não foram encontradas resoluções comentadas desta questão; um índice do Profinho a descreve como \"oralidade e redução de para em pra\". A resolução acima é própria.",
        "Peça que os alunos reescrevam as cinco alternativas no registro da fala e depois no registro mais formal possível. Discuta por que um cronista mistura os dois registros no mesmo texto.",
        "A crônica de jornal costuma misturar registros (\"tá de saco cheio\" ao lado de \"minorá-lo\") para criar proximidade com o leitor; é um recurso estilístico, não um descuido.",
        recp("dialetologia"),
        (PFN_CAT, HPM_IDX, INEP)),
    "10": mc(
        CRONICA + "\n\nA pergunta: em qual trecho aparece uma **sequência argumentativa** (um trecho em que o autor defende um ponto de vista)?",
        "Em \"A hipótese é absurda, **mas** não mais que o furdunço global que estamos vivendo\", o autor **avalia** uma ideia (chama de absurda) e, com o \"mas\", faz uma comparação que **sustenta sua opinião**: o mundo atual é tão confuso que até a hipótese absurda parece possível. Há juízo de valor e articulação de ideias para convencer: é argumentação. Resposta **D**.",
        {"A": "O trecho **descreve** o jeito do pai de usar o apelido, com uma comparação visual (o cachimbo). É sequência descritiva.",
         "B": "Diz como o pai se sente; é uma informação sobre o personagem, sem defesa de tese.",
         "C": "Conta o que o pai fez (\"começou a reclamar\"). É sequência narrativa.",
         "E": "Relata uma lembrança da faculdade. É narrativa; a argumentação vem nas frases seguintes."},
        "Sequência argumentativa = **opinião + justificativa**. Procure avaliações (\"absurda\") e conectivos que ligam ideias (\"mas\", \"porque\").",
        [rec("tipo_textual", "correta"), rec("operadores", "dica"), rec("hpm_idx", "analise", "Hplusmed")],
        [cl(LP, TXT, "modos de organização da composição textual", "Identificação da sequência argumentativa numa crônica"),
         cl(LP, ARG, "organização e progressão textual", "Conectivo adversativo e juízo de valor")],
        "**Objetivo:** distinguir sequências textuais (narrativa, descritiva, argumentativa) dentro de um gênero.\n\n**O que facilita:** o \"mas\" e o adjetivo avaliativo em D chamam atenção.\n\n**O que dificulta:** B tem um tom de opinião (\"de saco cheio\"), mas é o sentimento do personagem, não um argumento do autor.\n\n**Dados do INEP:** habilidade H18; nível difícil. Não foram encontradas resoluções comentadas desta questão; o gabarito D aparece no índice da aplicação publicado pela Hplusmed. A resolução acima é própria.",
        "Dê aos alunos a crônica recortada em frases e peça que separem em três montes: contar, descrever, argumentar. Depois mostre que um mesmo gênero mistura sequências.",
        "Saber reconhecer sequências textuais ajuda na redação do ENEM, que exige um texto predominantemente dissertativo-argumentativo.",
        recp("tipo_textual", "operadores"),
        (HPM_IDX, MEMO_IDX, INEP)),
    "11": mc(
        "Dois textos sobre povos originários:\n- **Texto I:** peça de campanha com o rosto de uma anciã indígena e as frases \"Sei de onde eu vim\" e \"Terra demarcada, vida garantida\".\n- **Texto II:** poema de Márcia Kambeba, \"Índio eu não sou\". A voz do poema rejeita o nome \"índio\", lembra que ele nasceu de um erro de Colombo e termina dizendo: sou Kambeba, sou Tembé, sou Guarani, sou Tikuna...\n\nA pergunta: em que os dois textos se aproximam?",
        "Os dois **afirmam com orgulho quem esses povos são**. No texto I, \"Sei de onde eu vim\" mostra consciência da origem. No texto II, a lista \"Sou Kambeba, sou Tembé...\" troca o rótulo genérico pelos nomes de cada povo. Nos dois casos, a identidade é **valorizada e afirmada**. Resposta **A**.",
        {"B": "Nenhum dos textos descreve rituais, costumes ou a formação cultural desses povos em detalhes.",
         "C": "O texto I pede demarcação, o que sugere que os direitos **ainda não** estão garantidos. Nenhum dos dois comemora avanços.",
         "D": "A demarcação aparece **só no texto I**. O poema não fala de terras.",
         "E": "A crítica ao nome \"índio\" está **só no texto II**. A campanha não discute como os povos são chamados."},
        "Em questões que comparam dois textos, a resposta precisa valer para **os dois**. Teste cada alternativa no texto I e no texto II.",
        [rec("memo11", "correta", "Memorize Vestibular"), rec("hpm11", "D", "Hplusmed"), rec("pfn11", "analise", "Profinho"), rec("amerindios", "E"), rec("lit_indigena", "enunciado")],
        [cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Afirmação da identidade indígena em campanha e poema"),
         cl(LP, FUNC, "Intertextualidade", "Comparação entre textos de gêneros diferentes sobre povos originários")],
        "**Objetivo:** comparar textos de gêneros diferentes e identificar o ponto comum.\n\n**O que facilita:** os dois textos são curtos e a afirmação de identidade é explícita.\n\n**O que dificulta:** D e E são verdadeiras para **um** dos textos; quem não confere os dois cai nelas.\n\n**Dados do INEP:** habilidade H22; nível mediano.",
        "Leia o poema completo de Márcia Kambeba e peça que os alunos pesquisem os povos citados (onde vivem, que língua falam). Discuta a preferência pelos termos \"indígena\" e \"povos originários\" em vez de \"índio\".",
        "A demarcação de terras indígenas segue em debate no Brasil, inclusive com a discussão sobre o chamado marco temporal. A aplicação desta prova em Belém coincidiu com a COP30, em que povos indígenas tiveram grande presença.",
        recp("amerindios", "lit_indigena", "memo11"),
        (MEMO.format(n=11), HPM.format(n=11), "https://profinho.com.br/blog/questao/linguagens/enem-2025-para/dia-1-questao-11", INEP)),
    "12": mc(
        "O texto, uma reportagem, parte do caso do jogador Vinícius Júnior para falar do racismo no futebol brasileiro. Segundo o Observatório da Discriminação Racial no Futebol, os casos registrados subiram de 64 (2021) para 90 (2022). O texto explica a alta: os atletas passaram a entender que racismo é crime e que precisa ser **denunciado**, em vez de \"morrer em campo\".\n\nA pergunta: que medida o texto aponta para combater o racismo no futebol de forma efetiva?",
        "O aumento dos números não significa só que o racismo cresceu: significa que os casos **deixaram de ser escondidos**. A medida apontada é **tornar públicas as ofensas, denunciando-as**, o que corresponde a **expor as práticas discriminatórias**. Resposta **D**.",
        {"A": "O caso Vinícius Júnior teve repercussão mundial, mas o texto não propõe internacionalizar o debate como solução.",
         "B": "A mudança de atitude descrita é **denunciar**, o que acontece fora do jogo, não mudar comportamentos durante a partida.",
         "C": "O texto diz que racismo **já é crime**. Não pede leis mais duras.",
         "E": "Clubes e federações não são citados como solução; a ênfase está na atitude dos atletas."},
        "Quando a pergunta pede \"a medida apontada no texto\", procure o trecho que **explica** o fenômeno. Aqui, é a frase sobre denunciar.",
        [rec("memo12", "correta", "Memorize Vestibular"), rec("hpm12", "C", "Hplusmed"), rec("racismo_fut", "enunciado"), rec("racismo_br", "analise")],
        [cl("Educação Física", "Estudo das práticas corporais", "o esporte", "Racismo no futebol e a importância da denúncia"),
         cl(LP, TXT, "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Leitura de reportagem: identificação da medida proposta")],
        "**Objetivo:** identificar a proposta de enfrentamento do racismo apresentada num texto jornalístico sobre esporte.\n\n**O que facilita:** a fala do diretor do Observatório deixa explícita a ideia de denunciar.\n\n**O que dificulta:** C atrai quem associa combate ao racismo a leis mais duras, sem perceber que o texto já diz que é crime.\n\n**Dados do INEP:** habilidade H9; nível fácil.",
        "Discuta com a turma: o aumento de casos registrados é notícia boa ou ruim? Use a pergunta para mostrar a diferença entre aumento de um problema e aumento de notificações. Depois, pesquise os canais de denúncia de racismo existentes.",
        "Em 2023, a Lei nº 14.532 equiparou a injúria racial ao crime de racismo. Casos de racismo contra jogadores brasileiros no exterior e no país continuam gerando punições a clubes e torcedores.",
        recp("racismo_fut", "racismo_br"),
        (MEMO.format(n=12), HPM.format(n=12), PFN_CAT, INEP)),
    "13": mc(
        "O texto é um **manifesto** lançado na Feira do Livro de Frankfurt de 2023. Os signatários defendem a importância da \"leitura de alto nível\", a leitura atenta e profunda, especialmente de textos longos como livros. Eles **pedem** reconhecimento, educação e promoção da leitura e alertam que \"o futuro da leitura afeta o futuro das nossas sociedades\", chamando a atenção de quem faz políticas públicas.\n\nA pergunta: que caráter, típico do gênero manifesto, o texto apresenta?",
        "Um manifesto é um texto público em que um grupo **reivindica** algo e **chama a sociedade** para uma causa. Aqui, os signatários \"pedem\" reconhecimento e ações e **alertam** sobre o papel da leitura para o futuro. Isso é o caráter **reivindicatório**. Resposta **E**.",
        {"A": "O texto não combate a leitura digital. Fala da \"era digital\" como contexto e defende um tipo de leitura, sem atacar telas.",
         "B": "O manifesto fala da leitura e da sociedade de forma coletiva; não descreve um leitor ideal nem tem tom pessoal.",
         "C": "O texto não defende o livro **impresso** e usa argumentos racionais, não apelo emocional.",
         "D": "Ele pede medidas, mas não as define como regras obrigatórias. Pedir é diferente de normatizar."},
        "Verbos como **pedir, exigir, reivindicar** e um destinatário com poder de decisão (formuladores de políticas) são pistas do caráter reivindicatório.",
        [rec("hpm13", "correta", "Hplusmed"), rec("genero_textual", "dica")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Manifesto: caráter reivindicatório"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Defesa da leitura aprofundada na era digital")],
        "**Objetivo:** reconhecer a finalidade do gênero manifesto.\n\n**O que facilita:** o verbo \"pedimos\" aparece duas vezes.\n\n**O que dificulta:** cada alternativa traz um adjetivo possível para textos argumentativos (persuasivo, normativo); o aluno precisa conferir a segunda parte de cada uma no texto.\n\n**Dados do INEP:** habilidade H1; nível fácil.",
        "Proponha que a turma escreva um manifesto curto sobre um tema da escola (biblioteca, uso do celular), com destinatário definido e pedidos claros. Compare depois com o texto da questão.",
        "Avaliações internacionais como o Pisa e pesquisas como a Retratos da Leitura no Brasil acompanham o desempenho e os hábitos de leitura; o tema da leitura longa diante das telas segue em debate.",
        recp("hpm13", "genero_textual"),
        (HPM.format(n=13), HPM_IDX, INEP)),
    "14": mc(
        "A peça de campanha da Organização Pan-Americana da Saúde conta, em quadrinhos com desenhos simples, a história da **paralisia infantil (poliomielite)**. Ela começa com **\"Era uma vez\"**: a doença atingia muitas crianças; a vacinação em massa acabou com ela nas Américas; as pessoas relaxaram e pararam de vacinar; mas o poliovírus não desapareceu.\n\nA pergunta: com que intenção a peça usa características de um gênero do universo infantil?",
        "\"Era uma vez\" é a abertura típica dos **contos de fadas**. A campanha usa essa forma, conhecida e próxima das famílias, para contar uma história que **não terminou**: o vírus ainda existe e pode voltar se as crianças não forem vacinadas. O objetivo é **alertar para a necessidade de vacinar contra a pólio** as crianças, faixa etária de risco. Resposta **C**.",
        {"A": "As imagens ajudam, mas a peça não fala sobre propaganda nem sobre o papel das imagens; ela usa as imagens para alertar sobre a vacina.",
         "B": "A peça conta a **história** da doença (vitória e risco de volta), não as causas históricas dela.",
         "D": "O objetivo não é aumentar o número de propagandas do governo, e sim aumentar a vacinação.",
         "E": "A peça critica o relaxamento das **pessoas** com a vacinação, não a falta de engajamento das campanhas."},
        "Quando um texto imita outro gênero (conto, receita, bula), pergunte: **para quê?** O gênero emprestado é um meio; a finalidade é a do texto real.",
        [rec("polio", "correta"), rec("antivacina", "E"), rec("poliovirus", "dica"), rec("hpm_idx", "analise", "Hplusmed")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Campanha de saúde que imita o conto de fadas (Era uma vez)"),
         cl(LP, FUNC, "Intertextualidade", "Intergenericidade: forma de conto infantil a serviço de um alerta")],
        "**Objetivo:** reconhecer o uso de um gênero dentro de outro (intergenericidade) e a finalidade da campanha.\n\n**O que facilita:** o alerta é direto e aparece em destaque.\n\n**O que dificulta:** quase nada; os distratores fogem do tema da vacinação.\n\n**Dados do INEP:** habilidade H2; nível \"para não zerar\", o mais fácil da escala. Não foram encontradas resoluções comentadas desta questão; o gabarito C aparece no índice da aplicação publicado pela Hplusmed.",
        "Peça que os alunos escolham outra doença evitável por vacina (sarampo, por exemplo) e criem uma peça de campanha imitando outro gênero infantil: fábula, cantiga, gibi. Discuta o efeito de cada escolha.",
        "A queda da cobertura vacinal infantil no Brasil acendeu alertas sobre a volta de doenças controladas, como pólio e sarampo. A vacinação contra a pólio segue no calendário infantil do SUS.",
        recp("polio", "poliovirus", "antivacina"),
        (HPM_IDX, PFN_CAT, INEP)),
    "15": mc(
        "A tirinha de Laerte tem dois quadros:\n- à esquerda, um senhor de bigode (que lembra Ruy Barbosa) escreve **à mão**, cercado de livros, papéis e com ar de esforço;\n- à direita, um homem diante de um notebook digita para uma IA: \"Tópico: Ruy Barbosa / 100 anos; Demanda: discurso; Tom: exaltação\".\n\nA pergunta: por que a tirinha critica o uso da inteligência artificial para produzir o discurso?",
        "O contraste é entre **dois jeitos de produzir um discurso**: antes, pesquisa, leitura e escrita trabalhosas; agora, um pedido de três linhas para a máquina. A ironia é que o homenageado, famoso como orador e escritor, é celebrado com um texto que **ninguém escreveu de fato**. A crítica é à **diminuição do trabalho criativo** humano. Resposta **A**.",
        {"B": "A IA é, ela mesma, uma ferramenta de consulta; a tirinha não fala de falta de fontes.",
         "C": "Nada obriga o homem a usar o computador; e a crítica não é ao suporte digital, mas a quem deixa de criar.",
         "D": "O gênero continua o mesmo (um discurso de exaltação). O que muda é quem o escreve.",
         "E": "A tirinha não diz que o texto da IA será mais simples. O problema é a ausência de esforço autoral."},
        "Em tirinhas de \"antes × agora\", compare **o que cada personagem está fazendo**. A crítica está na diferença de esforço.",
        [rec("ia_gen", "correta"), rec("ruy", "enunciado"), rec("hpm_idx", "analise", "Hplusmed")],
        [cl(LP, "Estudo dos gêneros digitais", "a função social das novas tecnologias", "Inteligência artificial na produção de textos e o trabalho criativo"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Tirinha comparativa (antes × agora) com crítica")],
        "**Objetivo:** interpretar a crítica construída pelo contraste entre dois quadros.\n\n**O que facilita:** o contraste visual (pilhas de livros × notebook) é forte.\n\n**O que dificulta:** reconhecer Ruy Barbosa no quadro da esquerda ajuda a perceber a ironia, mas não é indispensável.\n\n**Dados do INEP:** habilidade H29; nível mediano. Não foram encontradas resoluções comentadas desta questão; o gabarito A aparece no índice da aplicação publicado pela Hplusmed. A resolução acima é própria.",
        "Peça que a turma gere com uma IA um parágrafo sobre um tema e depois escreva o próprio. Comparem: o que o texto da IA tem e o que falta (experiência, opinião, estilo)? Discuta regras de uso de IA em trabalhos escolares.",
        "O uso de IA generativa na escola e na produção de textos é tema de normas recentes de escolas, universidades e órgãos de educação. Ruy Barbosa morreu em 1923; o centenário de sua morte foi lembrado em 2023.",
        recp("ia_gen", "ruy"),
        (HPM_IDX, INEP)),
}

salvar(PROVA, F)
