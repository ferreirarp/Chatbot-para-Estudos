#!/usr/bin/env python3
"""ENEM 2025, aplicação especial de Belém, 1º dia (caderno 1, azul): questões 16 a 25."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_belem_D1_CD1"
LP = "Língua Portuguesa"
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
MEMO_EF = "https://www.memorizevestibular.com/blog/questoes/materia/educacao-fisica"

novo("hpm_idx", "Aplicação de Belém resolvida: gabarito e lista de questões", HPM_IDX, "comentario")
novo("pfn_cat", "Questões do ENEM resolvidas: Linguagens e Humanas (índice)", PFN_CAT, "comentario")
novo("memo_ef", "Questões de Educação Física do ENEM com gabarito e resolução", MEMO_EF, "comentario")
for n in (18, 19, 20):
    novo(f"memo{n}", f"Questão {n}: resolução passo a passo", MEMO.format(n=n), "comentario")
for n in (19, 22, 23, 24):
    novo(f"hpm{n}", f"Questão {n} resolvida e comentada", HPM.format(n=n), "comentario")
for n in (19, 20, 25):
    novo(f"pfn{n}", f"Questão {n}: comentário", PFN.format(n=n), "comentario")
novo("enb19", "Comentário da questão da diretora (Manual de tapeçaria)", "https://enembulando.com.br/questoes/minhas-senhoras-e-meus-senhores", "comentario")
novo("lima", "Lima Barreto", "https://pt.wikipedia.org/wiki/Lima_Barreto_(escritor)", "wikipedia")
novo("cemiterio", "Cemitério dos Vivos (inclui o Diário do hospício)", "https://pt.wikipedia.org/wiki/Cemit%C3%A9rio_dos_Vivos", "wikipedia")
novo("hospicio", "Hospício Pedro II", "https://pt.wikipedia.org/wiki/Hosp%C3%ADcio_Pedro_II", "wikipedia")
novo("domestico", "Empregado doméstico", "https://pt.wikipedia.org/wiki/Empregado_dom%C3%A9stico", "wikipedia")
novo("ec72", "Emenda Constitucional n.º 72 (PEC das Domésticas)", "https://pt.wikipedia.org/wiki/Emenda_Constitucional_n.%C2%BA_72_%C3%A0_Constitui%C3%A7%C3%A3o_brasileira_de_1988", "wikipedia")
novo("doacao", "Doação de órgãos e tecidos", "https://pt.wikipedia.org/wiki/Doa%C3%A7%C3%A3o_de_%C3%B3rg%C3%A3os_e_tecidos", "wikipedia")
novo("snt", "Sistema Nacional de Transplantes", "https://pt.wikipedia.org/wiki/Sistema_Nacional_de_Transplantes", "wikipedia")
novo("casa7", "A Casa das Sete Mulheres (romance)", "https://pt.wikipedia.org/wiki/A_Casa_das_Sete_Mulheres_(romance)", "wikipedia")
novo("farrapos", "Guerra dos Farrapos (Revolução Farroupilha)", "https://pt.wikipedia.org/wiki/Guerra_dos_Farrapos", "wikipedia")
novo("volei", "Voleibol", "https://pt.wikipedia.org/wiki/Voleibol", "wikipedia")
novo("afro", "Afro-brasileiros", "https://pt.wikipedia.org/wiki/Afro-brasileiros", "wikipedia")
novo("pardos", "Pardos", "https://pt.wikipedia.org/wiki/Pardos", "wikipedia")
novo("indireto_livre", "Discurso indireto livre", "https://pt.wikipedia.org/wiki/Discurso_indireto_livre", "wikipedia")
novo("narrador", "Narrador", "https://pt.wikipedia.org/wiki/Narrante", "wikipedia")
novo("ptbr", "Português brasileiro (inclui neologismos)", "https://pt.wikipedia.org/wiki/Portugu%C3%AAs_do_Brasil", "wikipedia")
novo("raps", "Rede de Atenção Psicossocial", "https://pt.wikipedia.org/wiki/Rede_de_Aten%C3%A7%C3%A3o_Psicossocial", "wikipedia")
novo("saude_mental", "Saúde mental", "https://pt.wikipedia.org/wiki/Sa%C3%BAde_mental", "wikipedia")
novo("genero_textual", "Gênero textual", "https://pt.wikipedia.org/wiki/G%C3%AAnero_textual", "wikipedia")

F = {
    "16": mc(
        "O texto é um trecho do **prefácio** de um livro de Lima Barreto publicado pela coleção Biblioteca Carioca. Os autores do prefácio explicam o que o volume traz: o **Diário do hospício** (memórias do escritor internado no Hospício Pedro II entre 1919 e 1920), o romance **O cemitério dos vivos**, um conto e cartas do período da internação.\n\nA pergunta: qual é o propósito desse trecho do prefácio?",
        "O prefácio vem antes dos textos e serve para **apresentar a obra ao leitor**: diz o que há no livro, de que tipo é cada texto (diário, ficção, conto, cartas) e em que contexto foi escrito. É exatamente isso que o trecho faz. Resposta **B**.",
        {"A": "Os autores descrevem os textos, mas não os avaliam nem apontam defeitos ou qualidades. Não há crítica.",
         "C": "O diário tem caráter íntimo, mas o prefácio não destaca isso; ele organiza e apresenta o conteúdo do volume.",
         "D": "Quem registra a experiência pessoal é Lima Barreto, no diário. O prefácio fala **sobre** esse registro.",
         "E": "Não há data de lançamento, preço ou convite para comprar. O texto apresenta o conteúdo, não anuncia o lançamento."},
        "Pense no lugar do texto no livro: o **prefácio** fica na entrada e funciona como uma \"porta\" para a obra.",
        [rec("cemiterio", "correta"), rec("lima", "enunciado"), rec("hospicio", "D"), rec("pfn_cat", "analise", "Profinho")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Prefácio: apresentação de uma obra ao leitor"),
         cl(LP, LIT, "produção de textos literários, sua recepção e a constituição do patrimônio literário nacional", "Diário do hospício e O cemitério dos vivos, de Lima Barreto")],
        "**Objetivo:** reconhecer a função do gênero prefácio.\n\n**O que facilita:** o trecho apenas descreve o conteúdo do volume, sem opinião.\n\n**O que dificulta:** D e C descrevem o **diário** de Lima Barreto, não o prefácio; quem confunde o texto lido com o texto citado erra.\n\n**Dados do INEP:** habilidade H3; nível mediano. Não foram encontradas resoluções comentadas desta questão; um índice do Profinho a descreve como \"função introdutória do prefácio\". A resolução acima é própria.",
        "Traga três livros da biblioteca com prefácio, apresentação e orelha. Peça que os alunos comparem: quem escreve cada um, para quê, e se há opinião ou só informação.",
        "Lima Barreto foi o autor homenageado da Flip em 2017. Seus escritos sobre o hospício são lidos hoje também como denúncia das condições dos manicômios, tema ligado à reforma psiquiátrica no Brasil.",
        recp("lima", "cemiterio"),
        (PFN_CAT, HPM_IDX, INEP)),
    "17": mc(
        "O trecho é do romance **Solitária**, de Eliana Alves Cruz. A narradora, ainda menina, é deixada pela mãe, empregada doméstica, num quartinho escuro da casa dos patrões, com ordem de não sair. Ela descreve o microbanheiro \"tudo no diminutivo\" e comenta que, quando manter empregada dormindo no serviço ficou caro e \"pouco elegante\", os corretores passaram a chamar esse cômodo de \"quarto reversível\", para não dizer o que ele era: o lugar de quem fica disponível \"vinte e quatro horas por dia\".\n\nA pergunta: ao refletir sobre a rotina de trabalho da mãe, o que a narradora sugere?",
        "O quartinho mínimo, escondido e sempre ao alcance da voz dos patrões é a marca física de uma relação de **classe**: uma pessoa vive no trabalho para servir a outra a qualquer hora. A narradora mostra que mudou o **nome** do cômodo (\"reversível\") e mudaram os nomes da função, mas a lógica continua \"até hoje\". Ela sugere a **persistência da divisão de classe no trabalho doméstico**. Resposta **E**.",
        {"A": "A menina fica sozinha no escuro, mas a solidão é ponto de partida; a reflexão vai para a condição da mãe e das trabalhadoras domésticas.",
         "B": "A expressão \"quase da família\" aparece entre aspas, com ironia: a crítica é à relação de trabalho disfarçada de afeto, não às relações familiares.",
         "C": "A troca de nome do cômodo não é uma crítica à arquitetura; mostra como se **disfarça** uma desigualdade que continua.",
         "D": "O tom não é de retrato sensível da classe média; é de denúncia da exploração."},
        "Repare nas palavras **entre aspas** (\"quarto reversível\", \"quase da família\"): muitas vezes elas sinalizam ironia e revelam a crítica do texto.",
        [rec("domestico", "correta"), rec("ec72", "analise"), rec("hpm_idx", "dica", "Hplusmed")],
        [cl(LP, LIT, "produção literária e processo social", "Solitária, de Eliana Alves Cruz: trabalho doméstico e divisão de classe"),
         cl("Sociologia", "Sociologia: conceitos e temas (complemento)", "Desigualdade e estratificação social", "Herança escravista no trabalho doméstico")],
        "**Objetivo:** relacionar uma narrativa contemporânea a uma questão social (o trabalho doméstico no Brasil).\n\n**O que facilita:** a ironia de \"quarto reversível\" e de \"quase da família\" é bem marcada.\n\n**O que dificulta:** o começo do trecho é narrativo e fala da solidão da menina, o que puxa para A; é preciso ler até o fim, onde está a reflexão.\n\n**Dados do INEP:** habilidade H17; nível difícil. Não foram encontradas resoluções comentadas desta questão; o gabarito E aparece no índice da aplicação publicado pela Hplusmed. A resolução acima é própria.",
        "Mostre plantas de apartamentos com \"dependência de empregada\" e peça que os alunos comparem o tamanho dos cômodos. Ligue à discussão da PEC das Domésticas (2013) e aos direitos que a categoria só conquistou recentemente.",
        "A Emenda Constitucional 72, de 2013, estendeu às trabalhadoras domésticas direitos como jornada de 8 horas e horas extras. Casos de trabalho doméstico análogo à escravidão continuam sendo resgatados no Brasil.",
        recp("domestico", "ec72"),
        (HPM_IDX, INEP)),
    "18": mc(
        "O cartaz do Ministério da Saúde diz \"Doe uma segunda chance. Doe órgãos\" e destaca: **\"Converse com sua família\"**. O texto informa que mais de 40 mil pessoas esperam por um transplante no Brasil e termina: \"Seja um doador. Converse com sua família, **somente ela pode autorizar a doação**\". Duas pessoas sorridentes aparecem com desenhos de coração e pulmões.\n\nA pergunta: qual é o objetivo dos recursos verbais e visuais do cartaz?",
        "O cartaz fala com quem **quer ser doador** (\"Seja um doador\") e explica por que só isso não basta: no Brasil, quem autoriza a doação é a **família**. Por isso o apelo principal é \"converse com sua família\": o doador precisa **convencer a família** a respeitar sua vontade. Os verbos no imperativo e as imagens alegres reforçam essa persuasão. Resposta **A**.",
        {"B": "O número de 40 mil pessoas aparece como argumento, não como objetivo do cartaz.",
         "C": "A \"segunda chance\" é para quem **recebe** o órgão, não um benefício para a família de quem doa.",
         "D": "O cartaz não fala com familiares de pessoas doentes; fala com possíveis doadores e suas conversas em família.",
         "E": "Coração e pulmões ilustram a ideia de vida, mas o cartaz não traz uma lista de órgãos que podem ser doados."},
        "Em campanhas, procure o **verbo no imperativo** mais destacado. Ele costuma revelar o que o texto quer que o leitor faça.",
        [rec("memo18", "correta", "Memorize Vestibular"), rec("doacao", "analise"), rec("snt", "B")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Cartaz de campanha: persuasão para conversar com a família sobre doação"),
         cl(LP, FUNC, "Linguagem verbal e não verbal", "Imperativo e imagens no cartaz de campanha")],
        "**Objetivo:** identificar a finalidade de um texto de campanha que combina linguagem verbal e visual.\n\n**O que facilita:** a frase \"Converse com sua família\" aparece em destaque.\n\n**O que dificulta:** D inverte o público (familiares de doentes); quem não percebe que a autorização é da família do **doador** se confunde.\n\n**Dados do INEP:** habilidade H21; nível difícil.",
        "Pergunte quantos alunos já conversaram em casa sobre doação de órgãos. Explique como funciona a autorização familiar no Brasil e proponha que criem um cartaz com outro apelo para o mesmo objetivo.",
        "A recusa familiar é uma das principais barreiras à doação de órgãos no Brasil. Campanhas do Ministério da Saúde insistem na conversa em família justamente por isso.",
        recp("doacao", "snt"),
        (MEMO.format(n=18), HPM_IDX, INEP)),
    "19": mc(
        "O trecho é do livro Manual de tapeçaria, de N. G. Lacerda. Mães foram à escola com **faixas de protesto** porque os filhos se saíram mal nas provas. A diretora faz um discurso cheio de palavras difíceis e formas antigas (\"vós\", \"sede mais severas\", \"píncaros do conhecimento\", \"áurea oportunidade\"), diz que as mães não tiveram estudo e pede que sejam mais rígidas com os filhos. No fim, as mães concordam com a cabeça, uma a uma, e as faixas ficam esquecidas no chão.\n\nA pergunta: para que a diretora usa linguagem rebuscada?",
        "O vocabulário pomposo e o tratamento por \"vós\" criam uma **distância**: a diretora fala de cima, como autoridade do \"templo do saber\", lembrando que as mães não tiveram aquela \"oportunidade\". Elas, que vieram cobrar, ficam caladas e acabam concordando. O desfecho (\"as faixas jazendo esquecidas\") mostra o efeito: a linguagem serviu para **intimidar** e calar a reivindicação. Resposta **B**.",
        {"A": "Nenhuma dúvida é respondida; a diretora não fala das provas nem das questões das faixas.",
         "C": "Os elogios às mães são **irônicos**: servem para jogar a responsabilidade sobre elas e encerrar o protesto.",
         "D": "Linguagem rebuscada costuma **atrapalhar** a precisão. A diretora não dá nenhuma informação concreta.",
         "E": "A diretora não demonstra preocupação com o mau resultado dos alunos; ela transfere o problema para as famílias."},
        "Para descobrir o efeito de uma fala numa narrativa, olhe **a reação de quem ouve**. Aqui, as faixas esquecidas dizem tudo.",
        [rec("hpm19", "correta", "Hplusmed"), rec("memo19", "C", "Memorize Vestibular"), rec("pfn19", "analise", "Profinho"), rec("enb19", "dica", "Enembulando")],
        [cl(LP, "Estudo dos aspectos linguísticos da língua portuguesa", USO, "Registro rebuscado como instrumento de poder"),
         cl(LP, ARG, "papéis sociais e comunicativos dos interlocutores", "Hierarquia entre diretora e mães na reunião escolar")],
        "**Objetivo:** perceber o efeito de sentido de um registro linguístico numa situação de comunicação.\n\n**O que facilita:** o desfecho mostra claramente o resultado do discurso.\n\n**O que dificulta:** os elogios da diretora, lidos ao pé da letra, levam a C.\n\n**Dados do INEP:** habilidade H27; nível difícil.",
        "Peça que dois alunos encenem a reunião: um com a fala da diretora, outro reescrevendo-a em linguagem simples. Discuta como a escolha de palavras muda a relação de poder entre quem fala e quem ouve.",
        "A linguagem simples virou política pública: vários órgãos do governo adotaram normas para que documentos oficiais sejam escritos de forma clara para o cidadão.",
        recp("hpm19", "enb19"),
        (HPM.format(n=19), MEMO.format(n=19), PFN.format(n=19), "https://enembulando.com.br/questoes/minhas-senhoras-e-meus-senhores", INEP)),
    "20": mc(
        "O trecho é do romance **A casa das sete mulheres**, de Letícia Wierzchowski, ambientado na Revolução Farroupilha. Maria Manuela, viúva, borda o enxoval da filha e pensa: ainda tem **três filhas para casar**; ainda bem que uma já tem noivo; quando o filho Antônio voltar da guerra, ajudará a achar **\"bom partido\"** para as outras. Ela reza pelo filho todos os dias.\n\nA pergunta: que valores o narrador enfatiza nas preocupações de Maria Manuela?",
        "A grande preocupação de Maria Manuela é **casar as filhas**: cada casamento é \"um compromisso a menos\", e o noivo ideal é um \"bom partido\", isto é, alguém com boa posição. No contexto do século XIX, o casamento aparece como o caminho para garantir o futuro e a **estabilidade** das moças. Resposta **C**.",
        {"A": "Ela perdeu o marido, mas o trecho não fala de solidão; fala dos planos para as filhas.",
         "B": "O enxoval é o que ela está fazendo, um detalhe da cena; o valor por trás dele é o casamento.",
         "D": "Antônio ajudaria a achar maridos, mas o centro é o casamento das filhas, não a dependência do filho.",
         "E": "As rezas são pelo filho que está na guerra; não é esse o valor ligado às preocupações com o futuro das filhas."},
        "Em trechos com muitos detalhes, pergunte: **o que se repete?** Aqui: casar, noivo, bom partido, enxoval.",
        [rec("memo20", "correta", "Memorize Vestibular"), rec("pfn20", "analise", "Profinho"), rec("casa7", "enunciado"), rec("farrapos", "dica")],
        [cl(LP, LIT, "produção literária e processo social", "A casa das sete mulheres: casamento como garantia de estabilidade no século XIX"),
         cl(LP, LIT, ASSOC, "Narrador que expõe os pensamentos da personagem")],
        "**Objetivo:** identificar valores sociais representados numa personagem de romance histórico.\n\n**O que facilita:** a expressão \"bom partido\" é conhecida.\n\n**O que dificulta:** todas as alternativas citam elementos que **estão** no trecho (viuvez, enxoval, filho, religião); só C nomeia o valor que organiza as preocupações.\n\n**Dados do INEP:** habilidade H17; nível \"dificílima\".",
        "Peça que os alunos comparem os projetos de vida de Maria Manuela para as filhas com os de mulheres de hoje. Discuta o que mudou e o que permanece nas expectativas sociais sobre o casamento.",
        "O romance virou minissérie de TV e ajudou a popularizar a história da Revolução Farroupilha (1835-1845) e de mulheres reais da família de Bento Gonçalves.",
        recp("casa7", "farrapos"),
        (MEMO.format(n=20), PFN.format(n=20), INEP)),
    "21": mc(
        "O texto, de um artigo de Educação Física, descreve a \"lógica interna\" do **voleibol**: a bola não pode ser retida nem tocada várias vezes seguidas pelo mesmo jogador, porque o gesto básico é **rebater**. Por isso, os jogadores precisam o tempo todo **ler o jogo**: observar companheiros e adversários, antecipar jogadas e tomar decisões em conjunto.\n\nA pergunta: como o texto descreve o voleibol?",
        "Como ninguém pode ficar com a bola, cada ponto depende de uma **sequência de ações de jogadores diferentes**. O texto insiste em cooperação, atenção aos companheiros e leitura coletiva das jogadas. O vôlei aparece como um esporte que **fortalece a lógica coletiva**. Resposta **D**.",
        {"A": "O texto não diminui a importância da habilidade técnica; só mostra que ela precisa estar a serviço do coletivo.",
         "B": "É o contrário: o texto diz que é **inviável** reter a bola ou monopolizá-la.",
         "C": "O texto destaca **leitura e antecipação** (perceber antes e decidir), não simples reação rápida a estímulos.",
         "E": "Cada toque é uma ação individual; o texto não diz que ela é dispensável, e sim que deve estar integrada ao grupo."},
        "Cuidado com alternativas que exageram o texto: \"dispensa\" e \"relativiza\" são mais fortes do que o que foi dito.",
        [rec("volei", "correta"), rec("memo_ef", "analise", "Memorize Vestibular"), rec("pfn_cat", "dica", "Profinho")],
        [cl("Educação Física", "Estudo das práticas corporais", "o esporte", "Lógica interna do voleibol: cooperação e leitura do jogo"),
         cl("Educação Física", "Estudo das práticas corporais", "os jogos", "Interações de cooperação e oposição")],
        "**Objetivo:** compreender a lógica interna de uma modalidade esportiva descrita num texto acadêmico.\n\n**O que facilita:** o texto repete a ideia de cooperação e leitura das ações dos companheiros.\n\n**O que dificulta:** C (reflexos) parece natural para quem joga vôlei, mas o texto fala de antecipação, não de reação.\n\n**Dados do INEP:** habilidade H11; nível fácil. Não foram encontradas resoluções comentadas desta questão; um índice do Profinho a descreve como \"lógica coletiva e leitura do jogo no voleibol\".",
        "Na quadra, proponha um jogo de vôlei em que o ponto só vale se a bola passar por três jogadores diferentes. Depois discuta: o que mudou na comunicação do time?",
        "A seleção brasileira de vôlei é uma das mais vitoriosas do mundo; o esporte está entre os mais praticados nas escolas do país.",
        recp("volei"),
        (PFN_CAT, MEMO_EF, HPM_IDX, INEP)),
    "22": mc(
        "No poema \"Coração tição\", de A. Cruz, o eu lírico é uma mulher negra que **nega** certos rótulos e **afirma** outros:\n- nega: \"Não quero ser parda, mulata\"; \"Não serei refém de valores que não me pertencem\"; não vai deixar que o \"mito do fogo entre as pernas\" continue a enganar as pessoas;\n- afirma: \"Sou afro-brasileira-mineira\"; bisneta de uma princesa de Benguela; quer sentir o coração \"como um tição\".\n\nA pergunta: o que esse jogo entre afirmações e negações revela sobre o eu lírico?",
        "Tudo o que ela **nega** são rótulos e estereótipos criados ao longo da história para as mulheres negras: termos como \"mulata\", valores alheios, o mito da sensualidade exagerada. Tudo o que ela **afirma** é escolha própria: origem africana, ancestralidade, força. O eu lírico **recusa imposições historicamente forjadas**. Resposta **A**.",
        {"B": "A bisavó de Benguela é memória, mas a memória é só um dos elementos; o jogo de negações mostra principalmente a recusa.",
         "C": "O \"mito\" do poema é um **estereótipo** que ela rejeita, não uma herança mítica africana a ser resgatada.",
         "D": "Ela não pede reconhecimento da feminilidade; ela rejeita a imagem sexualizada imposta às mulheres negras.",
         "E": "O \"coração tição\" é imagem de força e ligação com a ancestralidade, não uma discussão sobre emoção e gênero."},
        "Liste num quadro o que o eu lírico **nega** e o que **afirma**. A resposta costuma estar na relação entre as duas colunas.",
        [rec("hpm22", "correta", "Hplusmed"), rec("afro", "analise"), rec("pardos", "dica")],
        [cl(LP, LIT, ASSOC, "Jogo de negações e afirmações num poema de identidade negra"),
         cl(LP, LIT, "produção literária e processo social", "Recusa de estereótipos raciais e de gênero")],
        "**Objetivo:** interpretar a construção da identidade do eu lírico por meio de negações e afirmações.\n\n**O que facilita:** as negações são explícitas (\"Não quero\", \"Não serei\").\n\n**O que dificulta:** B e C usam elementos reais do poema (memória, mito, África), mas com sentido diferente do que o texto dá.\n\n**Dados do INEP:** habilidade H16; nível mediano.",
        "Discuta com cuidado a história dos termos \"mulata\" e \"pardo\" e o debate sobre autodeclaração racial. Peça que os alunos escrevam um poema curto no esquema \"não sou... / sou...\".",
        "O debate sobre colorismo e autodeclaração racial ganhou força com as políticas de cotas e as bancas de heteroidentificação nas universidades.",
        recp("afro", "pardos"),
        (HPM.format(n=22), PFN_CAT, INEP)),
    "23": mc(
        "O conto \"A borboleta azul\", de Geovani Martins, acompanha **Breno**, um menino de nove anos, olhando uma borboleta na janela. O narrador está em terceira pessoa, mas o texto vai seguindo os pensamentos do menino: lagarta vira borboleta, mas menino vira homem, \"e homens não voam\"; a avó diz que \"ninguém nasce borboleta\"; ele se pergunta o que borboleta come e se beija-flor só bebe água... e sente fome.\n\nA pergunta: que estratégia faz a narração ser construída **sob a perspectiva do menino**?",
        "O narrador não fala só **sobre** Breno: ele **pensa junto** com ele. Frases como \"homens não voam\" ou \"Breno nunca chegou a pensar [em ser borboleta], tem nove anos, mas sabe que é menino e não lagarta\" têm a lógica e a curiosidade de uma criança, mas estão na voz do narrador. A **voz do personagem se mistura à do narrador**, recurso conhecido como discurso indireto livre. Resposta **D**.",
        {"A": "Há diminutivos (\"buraquinhos\", \"dedinho\"), mas são poucos e não constroem sozinhos o ponto de vista do menino.",
         "B": "Há algumas lembranças (o que a avó diz, o que viu de manhã), mas o recurso central é a mistura de vozes.",
         "C": "O entorno (árvores, frutas, beija-flor) aparece pelos olhos do menino, mas sem descrição detalhada.",
         "E": "Há verbos no presente e no passado, mas isso não é o que coloca o leitor dentro da cabeça de Breno."},
        "Quando você não consegue dizer com certeza se uma frase é do narrador ou do personagem, provavelmente é **discurso indireto livre**.",
        [rec("indireto_livre", "correta"), rec("narrador", "dica"), rec("hpm23", "analise", "Hplusmed")],
        [cl(LP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Discurso indireto livre e foco narrativo infantil"),
         cl(LP, LIT, ASSOC, "Conto de Geovani Martins (O sol na cabeça)")],
        "**Objetivo:** reconhecer o discurso indireto livre como estratégia de foco narrativo.\n\n**O que facilita:** os pensamentos infantis são fáceis de perceber.\n\n**O que dificulta:** o nome técnico não aparece nas alternativas; o aluno precisa reconhecer a descrição do recurso. A e E citam marcas reais do texto e atraem quem não identifica o efeito principal.\n\n**Dados do INEP:** habilidade H16; nível \"dificílima\".",
        "Dê um parágrafo narrado em discurso direto e peça que os alunos o reescrevam em indireto e em indireto livre. Depois leiam em voz alta e comparem qual aproxima mais o leitor do personagem.",
        "Geovani Martins estreou com O sol na cabeça (2018), livro de contos ambientados em favelas do Rio de Janeiro, traduzido para vários idiomas.",
        recp("indireto_livre", "narrador"),
        (HPM.format(n=23), HPM_IDX, INEP)),
    "24": mc(
        "A reportagem explica a origem da gíria **\"tankar\"**: nos games de combate em equipe, o *tank* é o personagem que funciona como escudo do time. A palavra saiu dos jogos e se popularizou com o sentido de \"aguentar, suportar\" (e surgiu \"intankável\", o que não dá para aguentar). Uma professora observa que, até os anos 1980, as gírias vinham da TV; hoje vêm de fontes mais específicas e variadas.\n\nA pergunta: de acordo com o texto, o que o uso de \"tankar\" e seus derivados mostra?",
        "O texto segue o caminho da palavra: nasce num **jogo eletrônico**, ganha um sentido figurado e passa a ser usada por gente que nem joga. Isso mostra o **impacto dos jogos eletrônicos na língua**: eles viraram uma das fontes de palavras novas do português. Resposta **E**.",
        {"A": "Quem joga entende bem o termo; quem estranha são as pessoas de **fora** desses espaços.",
         "B": "O texto não fala de humor; fala da mudança de sentido da palavra.",
         "C": "A cultura televisiva é citada como fonte das gírias **do passado**, em contraste com as de hoje.",
         "D": "O ano difícil de 2022 ajudou a popularizar a palavra, mas o texto não diz que neologismos surgem por causa de crises."},
        "Pergunte sempre **de onde veio** a palavra nova e **para onde foi**. O caminho mostra o que o texto quer destacar.",
        [rec("hpm24", "correta", "Hplusmed"), rec("ptbr", "dica")],
        [cl(LP, "Estudo dos aspectos linguísticos da língua portuguesa", USO, "Neologismo vindo dos games: tankar e intankável"),
         cl(LP, "Estudo dos gêneros digitais", "a função social das novas tecnologias", "Jogos eletrônicos como fonte de gírias")],
        "**Objetivo:** reconhecer a relação entre práticas culturais (games) e a criação de palavras.\n\n**O que facilita:** o texto explica passo a passo a origem da gíria.\n\n**O que dificulta:** D usa a informação sobre 2022 de forma exagerada; C inverte a comparação com a TV.\n\n**Dados do INEP:** habilidade H28; nível fácil.",
        "Peça que a turma faça um \"dicionário de gírias da escola\": cada palavra com origem (game, rede social, música), sentido e exemplo. Discuta quais devem durar e quais vão sumir.",
        "Dicionários costumam incluir anualmente palavras novas vindas da internet e dos games; o português, como toda língua viva, muda com as práticas sociais.",
        recp("ptbr", "hpm24"),
        (HPM.format(n=24), HPM_IDX, INEP)),
    "25": mc(
        "O texto é uma história em quadrinhos de P. Villar publicada numa rede social. Os dois primeiros quadros perguntam \"O que muitos acham que a escola é?\" e respondem: ir para a aula aprender as matérias básicas e voltar para casa. O último quadro mostra \"o que também tem na escola\": no quadro-negro, \"Como você está se sentindo?\" e a lista **acolhimento, escuta, atenção psicossocial, atenção à saúde mental, inclusão, diálogo**.\n\nA pergunta: qual é a função social desse texto?",
        "A HQ contrapõe uma **ideia limitada** da escola (só conteúdo) a uma visão mais ampla do que ela faz (cuidado, escuta, inclusão). O objetivo é fazer o leitor **repensar o trabalho que as escolas desenvolvem**. Resposta **B**.",
        {"A": "Acolhimento é uma das palavras da lista, mas a HQ não pede que a comunidade acolha os estudantes; ela mostra o que a escola faz.",
         "C": "As disciplinas básicas aparecem como a visão **restrita** que a HQ quer ampliar.",
         "D": "A HQ não propõe atividades; ela apresenta um conjunto de práticas para provocar reflexão.",
         "E": "Inclusão aparece na lista, mas a HQ não explica propostas de inclusão."},
        "Quando o texto compara \"o que muitos acham\" com \"o que também existe\", a função costuma ser **provocar reflexão** e mudar uma visão.",
        [rec("pfn25", "correta", "Profinho"), rec("saude_mental", "analise"), rec("raps", "D")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "HQ de rede social: reflexão sobre o papel da escola"),
         cl(LP, FUNC, "Linguagem verbal e não verbal", "Contraste entre quadros e lista no quadro-negro")],
        "**Objetivo:** identificar a função social de uma HQ que contrapõe duas visões.\n\n**O que facilita:** a estrutura \"o que muitos acham × o que também tem\" é clara.\n\n**O que dificulta:** as palavras da lista (acolhimento, inclusão, psicossocial) aparecem em A, D e E; quem escolhe pela palavra, sem pensar na função do texto inteiro, erra.\n\n**Dados do INEP:** habilidade H3; nível mediano.",
        "Pergunte à turma: o que a escola de vocês oferece além das aulas? Façam um mapa de serviços (orientação, grêmio, biblioteca, atendimento psicológico) e discutam o que falta.",
        "A Lei nº 13.935/2019 prevê a presença de psicólogos e assistentes sociais nas redes públicas de educação básica. A saúde mental de estudantes virou tema prioritário nas escolas depois da pandemia.",
        recp("saude_mental", "raps"),
        (PFN.format(n=25), HPM_IDX, INEP)),
}

salvar(PROVA, F)
