#!/usr/bin/env python3
"""ENEM 2025, aplicação especial de Belém, 1º dia (caderno 1, azul): questões 36 a 45."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_belem_D1_CD1"
LP = "Língua Portuguesa"
ART = "Artes"
PRA = "Produção e recepção de textos artísticos"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
LIT = "Estudo do texto literário"
FUNC = "Funções da linguagem e comunicação (complemento)"
USO = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
ASSOC = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
INEP = "https://download.inep.gov.br/enem/provas_e_gabaritos/2025_PV_impresso_D3_CD1.pdf"
MEMO = "https://www.memorizevestibular.com/blog/questoes/enem-2025-belem/dia-1-questao-{n}"
HPM = "https://hplusmed.com.br/resolve/enem/2025/belem/questao-{n}/"
PFN = "https://profinho.com.br/blog/questao/linguagens/enem-2025-para/dia-1-questao-{n}"
HPM_IDX = "https://hplusmed.com.br/resolve/enem/2025/belem/"
PFN_CAT = "https://profinho.com.br/blog/category/resolucao-de-questoes-enem/"

novo("hpm_idx", "Aplicação de Belém resolvida: gabarito e lista de questões", HPM_IDX, "comentario")
novo("pfn_cat", "Questões do ENEM resolvidas: Linguagens e Humanas (índice)", PFN_CAT, "comentario")
for n in (38, 39, 40, 41, 42):
    novo(f"memo{n}", f"Questão {n}: resolução passo a passo", MEMO.format(n=n), "comentario")
for n in (39, 41, 42, 44):
    novo(f"hpm{n}", f"Questão {n} resolvida e comentada", HPM.format(n=n), "comentario")
novo("pfn41", "Questão 41: os questionamentos da autora (comentário)", PFN.format(n=41), "comentario")
novo("enb39", "Comentário da questão sobre \"adjudicar\"", "https://enembulando.com.br/questoes/adjudicar-filme-de-claudinho", "comentario")
novo("saraiva", "Livraria Saraiva (inclui a recuperação judicial de 2018)", "https://pt.wikipedia.org/wiki/Editora_Saraiva", "wikipedia")
novo("livraria", "Livraria", "https://pt.wikipedia.org/wiki/Livraria", "wikipedia")
novo("dep_cocaina", "Dependência de cocaína", "https://pt.wikipedia.org/wiki/Depend%C3%AAncia_de_coca%C3%ADna", "wikipedia")
novo("cocaina", "Cocaína", "https://pt.wikipedia.org/wiki/Coca%C3%ADna", "wikipedia")
novo("economia_atencao", "Economia da atenção (inclui capitalismo de vigilância)", "https://pt.wikipedia.org/wiki/Economia_da_aten%C3%A7%C3%A3o", "wikipedia")
novo("buchecha", "Buchecha (da dupla Claudinho & Buchecha)", "https://pt.wikipedia.org/wiki/Buchecha", "wikipedia")
novo("lit_indigena", "Literatura indígena brasileira (categoria com autoras e autores)", "https://pt.wikipedia.org/wiki/Categoria:Literatura_ind%C3%ADgena_brasileira", "wikipedia")
novo("linguas_br", "Línguas do Brasil", "https://pt.wikipedia.org/wiki/L%C3%ADnguas_do_Brasil", "wikipedia")
novo("clarice", "Clarice Lispector (obras, incluindo A descoberta do mundo)", "https://pt.wikipedia.org/wiki/Lista_de_obras_de_Clarice_Lispector", "wikipedia")
novo("funcoes", "Funções da linguagem", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%B5es_da_linguagem", "wikipedia")
novo("saint_lazare", "Atrás da Gare Saint-Lazare (a fotografia)", "https://pt.wikipedia.org/wiki/Atr%C3%A1s_da_Gare_Saint-Lazare", "wikipedia")
novo("foto_rua", "Fotografia de rua", "https://pt.wikipedia.org/wiki/Fotografia_de_rua", "wikipedia")
novo("voldemort", "Lord Voldemort", "https://pt.wikipedia.org/wiki/Lord_Voldemort", "wikipedia")
novo("margs", "Museu de Arte do Rio Grande do Sul (acervo de artistas gaúchos)", "https://pt.wikipedia.org/wiki/Museu_de_Arte_do_Rio_Grande_do_Sul_Ado_Malagoli", "wikipedia")
novo("kaapor_sinais", "Língua de sinais ka'apor brasileira", "https://pt.wikipedia.org/wiki/L%C3%ADngua_de_sinais_kaapor_brasileira", "wikipedia")
novo("lingua_sinais", "Língua de sinais", "https://pt.wikipedia.org/wiki/Linguagem_gestual", "wikipedia")

F = {
    "36": mc(
        "O texto é uma **carta aberta** de um editor, publicada em 2018 no blog de uma editora. Ele descreve a crise do livro no Brasil: editoras lançando menos títulos e demitindo, duas grandes livrarias em recuperação judicial, lojas fechadas, editoras sem receber 40% ou mais do que deviam receber. Conta que, pela primeira vez em 32 anos, **teve de demitir seis funcionários** e que esse foi um dos piores momentos da sua vida. Por fim, pede que editores, livreiros e autores escrevam \"cartas de amor aos livros\".\n\nA pergunta: que recurso o autor usa para sensibilizar o público?",
        "Para tocar o leitor, o autor não fica só nos números do mercado: ele conta **a própria experiência**, a dor de demitir pessoas que trabalhavam com ele havia anos. O relato pessoal dá rosto à crise e prepara o pedido final. Resposta **B**.",
        {"A": "O \"40%\" é um dado do mercado, mas não vem de pesquisa estatística e não é o que dá o tom emotivo do apelo.",
         "C": "O autor diz justamente que **não quer julgar** erros de terceiros.",
         "D": "O texto descreve as **consequências** da crise das livrarias, não enumera as causas.",
         "E": "As redes sociais aparecem como **sugestão** de meio para as cartas, não como exemplo de algo que já deu certo."},
        "\"Sensibilizar\" pede um recurso que mexa com a emoção. Procure o trecho mais **pessoal** do texto.",
        [rec("saraiva", "enunciado"), rec("livraria", "dica"), rec("hpm_idx", "analise", "Hplusmed")],
        [cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Relato pessoal como estratégia de sensibilização numa carta aberta"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Carta aberta ao público do livro")],
        "**Objetivo:** identificar a estratégia argumentativa usada para comover o leitor.\n\n**O que facilita:** o trecho sobre as demissões está em primeira pessoa e se destaca.\n\n**O que dificulta:** A atrai por causa do número \"40%\".\n\n**Dados do INEP:** habilidade H23; nível mediano. Não foram encontradas resoluções comentadas desta questão; o gabarito B aparece no índice da aplicação publicado pela Hplusmed. A resolução acima é própria.",
        "Peça que os alunos escrevam uma \"carta de amor\" a um livro que marcou sua vida, usando um relato pessoal para convencer um colega a lê-lo.",
        "A crise das grandes livrarias brasileiras culminou na falência da Saraiva, declarada em 2023, depois de anos em recuperação judicial.",
        recp("saraiva", "livraria"),
        (HPM_IDX, INEP)),
    "37": mc(
        "A reportagem apresenta a **Calixcoca**, vacina terapêutica criada por pesquisadores da UFMG para ajudar no tratamento da dependência de cocaína. O texto cita o psiquiatra responsável: a dependência é um problema complexo; a vacina não é \"mágica\", complementa o tratamento. E explica como ela age: estimula o organismo a produzir **anticorpos contra a droga**, que se ligam à cocaína e impedem que ela chegue ao cérebro e ative o circuito de recompensa, o que ajuda a evitar recaídas.\n\nA pergunta: que estratégia o texto usa para destacar a inovação?",
        "O que torna a vacina **nova** é o jeito como funciona: usa as defesas do próprio corpo contra a droga. O texto dedica boa parte do espaço a **descrever essa ação no organismo** do dependente: anticorpos, bloqueio da chegada ao cérebro, interrupção das recaídas. Resposta **E**.",
        {"A": "Identificar perfis de pacientes é um objetivo **futuro** dos estudos, citado no fim.",
         "B": "As vulnerabilidades sociais aparecem só de passagem, na fala sobre a complexidade do vício.",
         "C": "O texto diz que a molécula é sintética e produzida em escala de pesquisa, mas não detalha os procedimentos da pesquisa.",
         "D": "A fala sobre \"diferentes abordagens terapêuticas\" contextualiza o problema; não é o que destaca a inovação."},
        "Para achar o que o texto **destaca**, veja onde ele gasta mais linhas explicando.",
        [rec("dep_cocaina", "correta"), rec("cocaina", "D"), rec("hpm_idx", "analise", "Hplusmed")],
        [cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Divulgação científica: descrição do mecanismo de uma vacina terapêutica"),
         cl(LP, "Estudo do texto", "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Reportagem de divulgação científica")],
        "**Objetivo:** reconhecer a estratégia de uma reportagem de divulgação científica para destacar uma inovação.\n\n**O que facilita:** a explicação do funcionamento ocupa o segundo parágrafo inteiro.\n\n**O que dificulta:** todas as alternativas citam elementos reais do texto; é preciso perceber qual é o foco.\n\n**Dados do INEP:** habilidade H24; nível fácil. Não foram encontradas resoluções comentadas desta questão; o gabarito E aparece no índice da aplicação publicado pela Hplusmed. A resolução acima é própria.",
        "Integre com Biologia: peça que os alunos expliquem com desenho como um anticorpo \"segura\" uma molécula. Depois discuta por que o pesquisador insiste que a vacina não é \"mágica\".",
        "A Calixcoca segue em fase de estudos clínicos. Pesquisas desse tipo dependem de financiamento público às universidades.",
        recp("dep_cocaina", "cocaina"),
        (HPM_IDX, INEP)),
    "38": mc(
        "O texto é um post em carrossel de uma página do Instagram. Ele diz que jovens de **19 a 25 anos** são a única faixa etária que tem **reduzido o uso** das grandes redes sociais, por uma postura mais crítica sobre a **exploração de seus dados**. E aponta o futuro: aplicativos descentralizados, controle sobre quem acessa ou lucra com os dados pessoais e **redes menores e nichadas**, mais íntimas, com acesso direto a pessoas reais.\n\nA pergunta: como o texto caracteriza as tendências atuais desses jovens na internet?",
        "Duas ideias se somam: os jovens querem **saber e controlar** o que é feito com seus dados (transparência) e preferem redes menores, em que se conectam com pessoas por **afinidade**, de forma mais íntima. Resposta **C**.",
        {"A": "O texto não fala em ganhar dinheiro ou engajamento; fala em afastamento das grandes plataformas.",
         "B": "A crítica é à exploração dos **dados**, não diretamente aos lucros das empresas.",
         "D": "As redes nichadas são uma alternativa em alta, mas o texto não diz que surgem novos aplicativos o tempo todo.",
         "E": "Os jovens não pedem que as grandes plataformas se modernizem; eles estão **saindo** delas."},
        "Em carrosséis, leia todos os quadros: o primeiro traz a pergunta, os seguintes trazem as respostas.",
        [rec("memo38", "correta", "Memorize Vestibular"), rec("economia_atencao", "B")],
        [cl(LP, "Estudo dos gêneros digitais", "a função social das novas tecnologias", "Jovens, dados pessoais e redes nichadas"),
         cl(LP, "Estudo dos gêneros digitais", "a caracterização dos interlocutores na comunicação tecnológica", "Post em carrossel de rede social")],
        "**Objetivo:** identificar informações centrais num texto multimodal de rede social.\n\n**O que facilita:** a última imagem resume as tendências.\n\n**O que dificulta:** B e D pegam ideias vizinhas às do texto (crítica às plataformas, novas redes).\n\n**Dados do INEP:** habilidade H30; nível mediano.",
        "Faça uma enquete na turma: quais redes vocês usam mais e menos do que há dois anos? Por quê? Compare com o texto e discuta o que são redes \"descentralizadas\".",
        "A Lei Geral de Proteção de Dados (LGPD) garante ao cidadão direitos sobre seus dados pessoais, como saber quem os usa e pedir sua exclusão.",
        recp("memo38", "economia_atencao"),
        (MEMO.format(n=38), INEP)),
    "39": mc(
        "O texto, do site cultura.uol.com.br, comenta o filme **Nosso sonho**, sobre a dupla Claudinho e Buchecha. Muitos fãs tinham dúvida sobre a palavra **\"adjudicar\"**, que aparece na letra da música que dá nome ao filme. Segundo o dicionário, adjudicar é \"conceder a posse de algo por **decisão judicial** ou administrativa\". No filme, os produtores da gravadora acham que a palavra foi inventada, e Claudinho mostra um dicionário para provar que ela existe.\n\nA pergunta: por que a palavra causou estranhamento?",
        "\"Adjudicar\" é uma palavra do **vocabulário jurídico**, formal, pouco usada no dia a dia. Ela apareceu numa **canção popular** (funk melody), gênero em que se espera linguagem informal e cotidiana. O choque entre o registro da palavra e o gênero da música causou a estranheza. Resposta **C**.",
        {"A": "A dupla não usava palavras rebuscadas como estratégia de valorização; o caso de \"adjudicar\" chamou atenção justamente por ser excepcional.",
         "B": "Não é regionalismo carioca: é um termo do Direito, registrado no dicionário.",
         "D": "A palavra não está em desuso; continua sendo usada no meio jurídico.",
         "E": "É o contrário de uma gíria: os próprios produtores acharam que ela não existia."},
        "Estranhamento com palavras costuma vir de **desencontro de registro**: palavra formal em contexto informal, ou o contrário.",
        [rec("hpm39", "correta", "Hplusmed"), rec("memo39", "analise", "Memorize Vestibular"), rec("enb39", "dica", "Enembulando"), rec("buchecha", "enunciado")],
        [cl(LP, "Estudo dos aspectos linguísticos da língua portuguesa", USO, "Termo jurídico em canção popular: registro e estranhamento"),
         cl(LP, "Gramática da língua portuguesa (complemento)", "Semântica e sentido das palavras", "Sentido de adjudicar")],
        "**Objetivo:** relacionar seleção lexical, registro e gênero.\n\n**O que facilita:** o texto traz a definição de dicionário com a palavra \"judicial\".\n\n**O que dificulta:** D (palavra em desuso) atrai quem só sabe que a palavra é rara.\n\n**Dados do INEP:** habilidade H26; nível fácil.",
        "Toque o trecho da música e peça que os alunos expliquem o verso com outras palavras. Depois façam uma lista de termos técnicos (jurídicos, médicos, de games) que aparecem em músicas populares.",
        "A cinebiografia Nosso sonho foi lançada em 2023 e apresentou a dupla a uma nova geração de fãs.",
        recp("buchecha", "hpm39"),
        (HPM.format(n=39), MEMO.format(n=39), "https://enembulando.com.br/questoes/adjudicar-filme-de-claudinho", INEP)),
    "40": mc(
        "O texto, de uma revista da USP, fala da **literatura indígena brasileira** nas escolas. Ela é ligada à tradição oral, combina várias linguagens (multimodal) e traz outras formas de ver a realidade, o que exige do leitor um \"reposicionamento cultural\". O texto lembra que são muitas literaturas, em português e em línguas originárias, e que essa produção **foi vista como inexistente por séculos**, por causa de uma tradição literária ocidental que não reconhecia culturas orais.\n\nA pergunta: por que levar a literatura indígena para a escola é importante para a preservação da memória nacional?",
        "Ao ler literatura indígena, o estudante entra em contato com **outras culturas, vozes e modos de ver o mundo** que fazem parte da história do Brasil e foram ignorados por muito tempo. Isso amplia a memória nacional e ajuda a **compreender a cultura dos povos originários**. Resposta **C**.",
        {"A": "O texto cita línguas originárias, mas o foco é a leitura literária e a compreensão cultural, não o ensino de línguas.",
         "B": "O texto fala de crianças e jovens em geral, não apenas de estudantes indígenas.",
         "D": "A leitura multimodal é uma característica dessa literatura, não a razão pela qual ela preserva a memória nacional.",
         "E": "O texto não propõe passar a oralidade para a escrita; ele valoriza a oralidade como parte dessa literatura."},
        "Ligue a pergunta (\"memória nacional\") ao texto: o que foi **esquecido** e passa a ser **conhecido** com essa leitura?",
        [rec("memo40", "correta", "Memorize Vestibular"), rec("lit_indigena", "dica"), rec("linguas_br", "A")],
        [cl(LP, LIT, "produção de textos literários, sua recepção e a constituição do patrimônio literário nacional", "Literatura indígena na escola e memória nacional"),
         cl(LP, LIT, "relações entre literatura, outras artes e outros saberes", "Tradição oral e multimodalidade")],
        "**Objetivo:** reconhecer o papel da literatura indígena na formação cultural dos estudantes.\n\n**O que facilita:** o texto fala de \"percepções culturais\" e de grupos excluídos por séculos.\n\n**O que dificulta:** B e D usam termos do próprio texto (competência leitora, multimodal).\n\n**Dados do INEP:** habilidade H20; nível fácil.",
        "Leia com a turma um texto de autor indígena contemporâneo (Daniel Munduruku, Márcia Kambeba, Ailton Krenak) e discuta o que ele ensina sobre a visão de mundo do seu povo.",
        "A Lei nº 11.645/2008 tornou obrigatório o ensino de história e cultura afro-brasileira e indígena nas escolas. Ailton Krenak tornou-se, em 2023, o primeiro indígena eleito para a Academia Brasileira de Letras.",
        recp("lit_indigena", "memo40"),
        (MEMO.format(n=40), HPM_IDX, INEP)),
    "41": mc(
        "Na crônica, de A descoberta do mundo, Clarice Lispector diz que, **quando não está escrevendo, não sabe como se escreve**. Ela faz uma série de perguntas: como se começa? o que se diz? o que fazer com o papel em branco? Escrever é um ofício? Não há aprendizagem? E conclui que só vai se considerar escritora no dia em que disser: sei como se escreve.\n\nA pergunta: o que os questionamentos da autora evidenciam?",
        "Clarice usa a escrita para pensar **sobre a própria escrita**: o mistério de como um texto nasce, a relação com o papel em branco, a dúvida sobre se escrever se aprende. Isso é uma **reflexão sobre o ato de escrever** (um texto metalinguístico). Resposta **A**.",
        {"B": "Ela não compara formas de escrever nem prefere uma forma tradicional.",
         "C": "Há inquietação, mas ela não fala de empobrecimento da escrita.",
         "D": "Ela não comenta o resultado do que escreveu; fala do processo, do momento de escrever.",
         "E": "Ela até se surpreende ao escrever, mas não resiste ao que surge no processo."},
        "Quando o texto fala da linguagem usando a própria linguagem (escrever sobre escrever), pense em **metalinguagem**.",
        [rec("memo41", "correta", "Memorize Vestibular"), rec("hpm41", "B", "Hplusmed"), rec("pfn41", "analise", "Profinho"), rec("clarice", "enunciado")],
        [cl(LP, LIT, ASSOC, "Crônica metalinguística de Clarice Lispector"),
         cl(LP, FUNC, "Funções da linguagem", "Função metalinguística: escrever sobre o ato de escrever")],
        "**Objetivo:** reconhecer a reflexão metalinguística numa crônica.\n\n**O que facilita:** o tema da escrita aparece em todas as frases.\n\n**O que dificulta:** quase nada; os distratores atribuem à autora sentimentos que o texto não traz.\n\n**Dados do INEP:** habilidade H18; nível fácil.",
        "Peça que os alunos escrevam um parágrafo respondendo à pergunta de Clarice: \"como é que se escreve?\", contando como começam uma redação. Compare as respostas.",
        "As crônicas de Clarice Lispector foram publicadas no Jornal do Brasil a partir de 1967 e depois reunidas no livro A descoberta do mundo.",
        recp("clarice", "funcoes"),
        (MEMO.format(n=41), HPM.format(n=41), PFN.format(n=41), INEP)),
    "42": mc(
        "A fotografia **Atrás da estação de Saint-Lazare** (Paris, 1932), de Henri Cartier-Bresson, mostra um homem **saltando sobre uma poça**, no instante exato antes de tocar a água. A cena tem cartazes, uma grade, entulho, uma escada caída, e tudo se reflete na poça. Elementos comuns da rua \"conversam\" entre si: a figura que salta no cartaz ecoa o homem que salta.\n\nA pergunta: com esse tipo de composição, como Cartier-Bresson revolucionou a fotografia?",
        "Cartier-Bresson fotografava **a rua e pessoas anônimas**, em situações banais, e encontrava nelas **composições de grande valor artístico**: equilíbrio de formas, reflexos, ritmo, o instante certo. Ele mostrou que uma cena cotidiana pode virar obra de arte. Resposta **B**.\n\nEssa ideia ficou conhecida como o **momento decisivo**: o instante em que forma e conteúdo se encaixam.",
        {"A": "O reflexo é um dos elementos da cena, mas a foto não busca simetria; o que importa é o diálogo entre os elementos.",
         "C": "Outros fotógrafos já trabalhavam fora do estúdio antes dele. Isso não é o que torna sua obra revolucionária.",
         "D": "A foto não trata de exclusão social; mostra um passante comum.",
         "E": "Registrar movimento já era possível desde o século XIX. A novidade é a composição do instante."},
        "Alternativas que falam de algo que **já existia antes** (sair do estúdio, registrar movimento) não explicam uma revolução.",
        [rec("saint_lazare", "correta"), rec("foto_rua", "C"), rec("hpm42", "analise", "Hplusmed"), rec("memo42", "A", "Memorize Vestibular")],
        [cl(ART, PRA, "Artes Visuais", "Fotografia de rua de Cartier-Bresson e o momento decisivo"),
         cl(ART, PRA, "Conteúdos estruturantes das linguagens artísticas", "Composição: reflexo, ritmo e diálogo entre elementos")],
        "**Objetivo:** reconhecer a contribuição de Cartier-Bresson para a fotografia.\n\n**O que facilita:** a imagem é muito conhecida.\n\n**O que dificulta:** é uma das questões mais difíceis da prova: E (movimento) e A (reflexo) descrevem o que se vê na foto, mas não explicam por que ela foi revolucionária. Exige repertório de história da fotografia.\n\n**Dados do INEP:** habilidade H13; nível \"impossível\", o mais alto da escala.",
        "Proponha um exercício de fotografia de rua com o celular: cada aluno fotografa uma cena comum da escola buscando o \"momento decisivo\". Depois comparem as composições.",
        "Cartier-Bresson foi um dos fundadores da agência Magnum, em 1947. A fotografia de rua segue viva nas redes sociais, onde muita gente registra o cotidiano das cidades.",
        recp("saint_lazare", "foto_rua"),
        (HPM.format(n=42), MEMO.format(n=42), INEP)),
    "43": mc(
        "O texto, da revista Ciência Hoje, começa com **\"Imagine\"**: imagine um personagem que nos provoque arrepio, ódio e medo; imagine um personagem apresentado como puramente mau. Depois informa: muitos vilões são caricatos, mas outros nos fazem pensar se estão tão longe da realidade. Apresenta Lord Voldemort, da série Harry Potter, e termina com uma pergunta: será que essa figura não tem semelhança com alguém do mundo real?\n\nA pergunta: para que a função apelativa (que se dirige ao leitor) atua junto com a função referencial (que informa)?",
        "O texto **informa** (quem é Voldemort, como são os vilões), mas o faz **chamando o leitor** o tempo todo: \"imagine\", \"nos provoque\", \"será que...?\". Esse apelo faz o leitor imaginar, sentir e se perguntar, o que o **envolve com o tema** antes mesmo da explicação. Resposta **B**.",
        {"A": "O texto descreve vilões, mas o objetivo das passagens apelativas não é criar personagens; é envolver o leitor.",
         "C": "O texto pergunta se a ficção tem relação com o mundo real, mas não descreve impactos do mundo real na ficção.",
         "D": "O texto não diz como a literatura explica a criação de vilões; ele levanta perguntas.",
         "E": "Informar sobre Harry Potter é papel da função referencial sozinha; a pergunta é sobre a combinação das duas."},
        "Verbos no imperativo (\"imagine\") e perguntas ao leitor são marcas da **função apelativa (conativa)**: o foco é o destinatário.",
        [rec("funcoes", "correta"), rec("voldemort", "E"), rec("pfn_cat", "analise", "Profinho")],
        [cl(LP, FUNC, "Funções da linguagem", "Função apelativa a serviço da divulgação científica"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Imperativo e perguntas retóricas para envolver o leitor")],
        "**Objetivo:** reconhecer a combinação de funções da linguagem e seu efeito.\n\n**O que facilita:** o \"Imagine\" repetido no início.\n\n**O que dificulta:** E descreve a função referencial isolada; o aluno precisa ler o comando com atenção (\"junto à função referencial\").\n\n**Dados do INEP:** habilidade H19; nível mediano. Não foram encontradas resoluções comentadas desta questão; um índice do Profinho a lista e o gabarito B aparece no índice da aplicação publicado pela Hplusmed. A resolução acima é própria.",
        "Mostre a abertura de três textos de divulgação científica e peça que os alunos marquem verbos no imperativo e perguntas ao leitor. Depois reescrevam um parágrafo informativo de livro didático começando com \"Imagine...\".",
        "Revistas de divulgação científica, como a Ciência Hoje, usam personagens da cultura pop para atrair o leitor jovem e falar de temas como psicologia e comportamento.",
        recp("funcoes", "voldemort"),
        (PFN_CAT, HPM_IDX, INEP)),
    "44": mc(
        "Dois textos:\n- **Texto I:** trecho de um livro infantil sobre o pintor Iberê Camargo. Menino, ele desenhava debaixo da mesa enquanto a mãe costurava. Os **carretéis vazios**, sem utilidade para a mãe, viravam brinquedo e imaginação para ele.\n- **Texto II:** a serigrafia **Carretéis 4** (1959), de Iberê: formas coloridas e simplificadas, como carretéis empilhados, sobre fundo verde.\n\nA pergunta: o que a multiplicidade de formas em Carretéis 4 sugere?",
        "O texto I mostra a origem: um **objeto** (o carretel), ligado à **memória** da infância e ao **brincar**. A obra mostra o resultado: esse objeto vira matéria de criação, em **formas simplificadas** e variadas. Objeto, memória e lúdico aparecem traduzidos como fonte criativa. Resposta **A**.",
        {"B": "Generaliza para \"os artistas modernos\"; a questão fala de Iberê e da relação com a própria infância.",
         "C": "As formas são simplificadas, mas ainda remetem a objetos; e a obra de 1959 não é descrita como arte contemporânea típica.",
         "D": "A obra não imita desenho de criança; ela parte da memória de infância com escolhas de um artista adulto.",
         "E": "A mãe e o tecido aparecem no texto I, mas a obra não reproduz o ofício de costurar; ela transforma o carretel em forma."},
        "Em questões que juntam texto e obra, use o texto como **pista** para ler a imagem: o que ele conta sobre a origem da obra?",
        [rec("hpm44", "correta", "Hplusmed"), rec("margs", "dica")],
        [cl(ART, PRA, "Artes Visuais", "Iberê Camargo: carretéis como memória e forma"),
         cl(ART, PRA, "Conteúdos estruturantes das linguagens artísticas", "Simplificação da forma e repetição na serigrafia")],
        "**Objetivo:** relacionar uma obra visual à memória e ao processo criativo do artista.\n\n**O que facilita:** o texto I explica a origem afetiva dos carretéis.\n\n**O que dificulta:** E usa elementos do texto I (mãe, tecido) de forma literal; C e D trazem rótulos de movimentos artísticos que confundem.\n\n**Dados do INEP:** habilidade H12; nível difícil.",
        "Peça que cada aluno escolha um objeto da infância e o desenhe três vezes, cada vez mais simplificado, até virar só forma e cor. Compare com a série dos carretéis de Iberê.",
        "A Fundação Iberê Camargo, em Porto Alegre, guarda a obra do artista num prédio projetado pelo arquiteto português Álvaro Siza.",
        recp("hpm44", "margs"),
        (HPM.format(n=44), HPM_IDX, INEP)),
    "45": mc(
        "O texto, do Jornal da Unesp, lembra que a **Libras** foi reconhecida por lei como meio legal de comunicação e que o Brasil é um dos 76 países com língua de sinais nacional. Mas existem **outras línguas de sinais** no país, de pequenas comunidades, como a dos **Ka'apor**, no Maranhão. Uma pesquisadora alerta que elas correm risco de desaparecer e que \"quando uma língua morre, morre com ela algum tipo de conhecimento\". Por isso defende pesquisas sobre essas línguas e sobre as variações da Libras.\n\nA pergunta: por que, segundo o texto, as pesquisas são importantes?",
        "A pesquisadora destaca que cada língua de sinais é uma **riqueza da nossa diversidade**, e que as pesquisas ajudam a documentar e compreender as línguas das microcomunidades e as variações da Libras. Elas **valorizam a diversidade linguística das comunidades surdas**. Resposta **B**.",
        {"A": "O texto não quer espalhar a Libras por todo lugar; ele alerta que a troca pelas línguas locais pela Libras pode fazê-las desaparecer.",
         "C": "O texto fala em documentar e compreender, não em ensinar essas línguas nas comunidades indígenas.",
         "D": "Políticas públicas de inclusão não são citadas como resultado das pesquisas.",
         "E": "\"Tecnologia\" aparece no sentido de conhecimento que se perde com a língua, não de ferramentas para aprender Libras."},
        "Atenção a palavras com mais de um sentido: aqui, \"tecnologia\" é **saber**, não aplicativo.",
        [rec("kaapor_sinais", "correta"), rec("lingua_sinais", "A"), rec("hpm_idx", "analise", "Hplusmed")],
        [cl(LP, "Estudo dos aspectos linguísticos da língua portuguesa", USO, "Diversidade linguística: línguas de sinais minoritárias e variação da Libras"),
         cl(LP, "Estudo do texto", "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Reportagem de divulgação universitária")],
        "**Objetivo:** reconhecer o valor da diversidade linguística, inclusive entre línguas de sinais.\n\n**O que facilita:** a fala da pesquisadora sobre a \"riqueza da nossa diversidade\".\n\n**O que dificulta:** A pode atrair quem pensa que valorizar a Libras é o objetivo; E confunde o sentido de \"tecnologia\".\n\n**Dados do INEP:** habilidade H20; nível fácil. Não foram encontradas resoluções comentadas desta questão; o gabarito B aparece no índice da aplicação publicado pela Hplusmed. A resolução acima é própria.",
        "Ensine à turma alguns sinais básicos em Libras (cumprimentos, nome) e apresente a língua de sinais Ka'apor como exemplo de que existem várias línguas de sinais, não uma só universal.",
        "A Libras foi reconhecida pela Lei nº 10.436/2002. Muitos ainda acreditam, por engano, que a língua de sinais é a mesma no mundo inteiro.",
        recp("kaapor_sinais", "lingua_sinais"),
        (HPM_IDX, INEP)),
}

salvar(PROVA, F)
