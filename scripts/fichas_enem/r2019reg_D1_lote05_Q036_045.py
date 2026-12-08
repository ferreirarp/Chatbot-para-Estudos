#!/usr/bin/env python3
"""ENEM 2019, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 36 a 45."""
from base import cl, mc, salvar
from r2019reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar

registrar()
LP, ART = "Língua Portuguesa", "Artes"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
REP = "representação literária: natureza, função, organização e estrutura do texto literário"
OUT = "relações entre literatura, outras artes e outros saberes"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
REG = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
COES = "uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos textos ou à construção da micro estrutura do texto"
FUN = "Funções da linguagem e comunicação (complemento)"
DIG = "Estudo dos gêneros digitais"
ARV = "Produção e recepção de textos artísticos"

F = {
    "36": mc(
        "O Texto I é a fotografia de Hans Namuth (1951) de **Jackson Pollock** pintando no ateliê, inclinado sobre a tela no chão, respingando tinta (técnica do *dripping*). O Texto II é *Action Photo*, de **Vik Muniz**, que reproduz essa mesma foto usando **chocolate derretido** (série *Pictures in Chocolate*).\n\nA pergunta: em que reside a originalidade da releitura de Vik Muniz?",
        "Pollock pintava derramando tinta líquida; Muniz \"pinta\" a foto de Pollock derramando chocolate líquido. Ele **se apropria** da técnica (escorrer, respingar) e troca o material por algo inusitado, num gesto bem-humorado de paródia. A originalidade está na **apropriação parodística das técnicas e materiais**. Resposta **A**.",
        {"B": "A obra não discute como a arte circula (museus, mercado); dialoga com a técnica de Pollock.",
         "C": "Os traços não são simplificados; a imagem reproduz a foto com detalhes.",
         "D": "Fotografia e pintura se combinam, mas não se opõem; não há contraposição.",
         "E": "Muniz homenageia e brinca com Pollock (um abstracionista); não critica o abstracionismo."},
        "Pergunte: o que Muniz **pegou** de Pollock (técnica de escorrer líquido) e o que **mudou** (tinta → chocolate)?",
        recs(36),
        [cl(ART, ARV, "Artes Visuais", "Releitura e paródia: Vik Muniz recria a foto de Pollock em chocolate"),
         cl(ART, ARV, "Conteúdos estruturantes das linguagens artísticas", "Materiais inusitados e apropriação na arte contemporânea")],
        "**Objetivo:** reconhecer a releitura como apropriação parodística.\n\n**O que facilita:** o enunciado já destaca o chocolate como matéria-prima.\n\n**O que dificulta:** o termo \"parodística\" pode soar como zombaria; a paródia aqui é diálogo bem-humorado."
        + inep(36),
        "Peça que a turma escolha uma obra famosa e faça uma releitura com um material do dia a dia (café, açúcar, linha), explicando a escolha.",
        "Vik Muniz também ficou conhecido pelo documentário *Lixo Extraordinário* (2010), em que cria retratos com materiais do aterro de Gramacho.",
        recsp(36),
        fontes(36)),
    "37": mc(
        "Texto de A. Gomes: alunos do colégio do filho do autor se mobilizaram pelo **Twitter** para não comprar na cantina num certo dia, porque acharam abusivo o preço do pão de queijo. Adolescentes \"quase senhores das novas tecnologias\" organizaram um movimento pacífico que \"foi parar na TV e em muitas páginas da internet\".\n\nA pergunta: no debate sobre benefícios e malefícios das redes sociais, o que o texto faz?",
        "O exemplo mostra jovens usando as redes para se **organizar** em torno de uma causa própria (o preço do lanche), com resultado fora da internet (TV, repercussão). O texto trata as redes como **modo de agregar e empoderar grupos**. Resposta **D**.",
        {"A": "O texto diz que o caso foi parar na TV; não há discriminação das redes por outros meios.",
         "B": "É o contrário: a mobilização teve impacto fora da internet (boicote real à cantina, TV).",
         "C": "O movimento é descrito como **pacífico**.",
         "E": "O texto elogia o uso que os adolescentes fizeram da ferramenta."},
        "Repare no tom do autor: \"quase senhores das novas tecnologias\", \"movimento pacífico\". Ele vê a mobilização de forma **positiva**.",
        recs(37),
        [cl(LP, DIG, "a função social das novas tecnologias", "Redes sociais como ferramenta de mobilização coletiva"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Relato de caso para sustentar visão positiva das redes")],
        "**Objetivo:** identificar a visão do autor sobre o uso das redes sociais.\n\n**O que facilita:** o exemplo concreto e o tom elogioso.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova."
        + inep(37),
        "Peça que a turma pesquise uma mobilização que começou nas redes e teve efeito concreto (abaixo-assinados, campanhas de doação) e discuta seus limites.",
        "Movimentos organizados por redes sociais e aplicativos de mensagem influenciam eleições e protestos; o debate sobre regulação das plataformas segue aberto.",
        recsp(37),
        fontes(37)),
    "38": mc(
        "Texto da *Superinteressante*: o conto \"O dia em que um computador escreveu um conto\" foi escrito por uma **inteligência artificial** com ajuda de cientistas, que escolheram palavras, frases e um roteiro geral. Os juízes de um concurso não sabiam quais textos eram de máquinas, o que mostra que estava bem escrito. O conto só não avançou porque **os personagens não foram bem descritos**, embora o texto estivesse \"estruturalmente impecável\". Simular criatividade é difícil.\n\nA pergunta: o êxito e as limitações da tecnologia evidenciam o quê?",
        "**Êxito**: a estrutura do texto era impecável. **Limitação**: faltou criatividade na construção dos personagens. A máquina dá conta da estrutura, mas não da criatividade humana. Isso evidencia a **diferença entre a estrutura e a criatividade da linguagem humana**. Resposta **D**.",
        {"A": "Os juízes não distinguiam o **texto**, mas os personagens foram justamente o ponto fraco; não há indistinção entre personagens.",
         "B": "O texto não pede reformulação da base de dados; diz que é preciso um banco de dados vasto para cada tipo de projeto.",
         "C": "A IA não teve autonomia: os cientistas escolheram palavras, frases e roteiro.",
         "E": "A qualidade foi parcial: o conto não passou de fase por falhas nos personagens."},
        "A pergunta pede **êxito e limitação**. Ache as duas no texto: \"estruturalmente impecável\" e \"personagens não foram bem descritos\".",
        recs(38),
        [cl(LP, DIG, "a função social das novas tecnologias", "Inteligência artificial e escrita criativa"),
         cl(LP, LIT, REP, "Estrutura narrativa x criatividade na construção de personagens")],
        "**Objetivo:** relacionar êxito e limitação de uma tecnologia descritos num texto.\n\n**O que facilita:** o texto aponta claramente acerto e falha.\n\n**O que dificulta:** A e E se apoiam no fato de os juízes não distinguirem os textos. Foi uma questão difícil, segundo os dados do INEP."
        + inep(38),
        "Peça que a turma compare um conto escrito por uma ferramenta de IA com um escrito por um colega: onde cada um se sai melhor?",
        "Desde 2022, ferramentas de IA generativa que escrevem textos se popularizaram, e a discussão sobre autoria, criatividade e uso na escola ficou ainda mais atual.",
        recsp(38),
        fontes(38)),
    "39": mc(
        "Poema de Hilda Hilst (*Júbilo, memória, noviciado da paixão*). O eu lírico lista estados de dor (\"Essa lua enlutada, esse desassossego / A convulsão de dentro [...] corpo morrendo\") e diz: \"**Tudo isso te devo**\". Lembra as coisas planejadas (\"navios, / Muralhas de marfim, palavras largas\"), que \"se desfez no pórtico do tempo / Em lívido silêncio\", e termina com \"a alma esvaziada, um sol que não vejo // **Também isso te devo.**\"\n\nA pergunta: no inventário de estados passados espelhados no presente, o que aflora?",
        "\"Dever\" algo a alguém costuma ser agradecimento. Aqui, o eu lírico \"deve\" ao amado só sofrimento e vazio: a gratidão é **irônica**. Ao listar tudo com calma, sem gritos nem súplicas, mostra que já elaborou a perda e se afastou dela: **amadurecimento revestido de ironia e desapego**. Resposta **B**.",
        {"A": "O eu lírico não apaga a memória; ao contrário, faz um inventário detalhado dela.",
         "C": "O inventário não é de alegrias: lista dor, luto e vazio; os planos felizes aparecem desfeitos.",
         "D": "Não há desejo reprimido nem delírio; o tom é lúcido.",
         "E": "O eu lírico não lamenta erros próprios; atribui ao outro (\"te devo\") o que viveu."},
        "Leia \"Tudo isso te devo\" depois de uma lista de dores: o agradecimento é **irônico**. Ironia + tom calmo = distanciamento.",
        recs(39),
        [cl(LP, LIT, GEN, "Ironia e desapego na lírica amorosa de Hilda Hilst"),
         cl(LP, LIT, REP, "Inventário de memórias e refrão irônico (\"Tudo isso te devo\")")],
        "**Objetivo:** reconhecer a ironia e o distanciamento num poema lírico.\n\n**O que facilita:** o refrão \"te devo\" no começo e no fim.\n\n**O que dificulta:** é preciso perceber a ironia de \"dever\" dores a alguém; quem lê literalmente pode cair em E ou A. Foi uma das questões mais difíceis da prova, segundo os dados do INEP."
        + inep(39),
        "Peça que a turma escreva uma lista \"Tudo isso te devo\" sobre algo que já passou (um time que perdeu, uma mudança de escola), primeiro com gratidão e depois com ironia.",
        "Hilda Hilst foi a autora homenageada da Flip em 2018, o que ampliou a circulação de sua obra.",
        recsp(39),
        fontes(39)),
    "40": mc(
        "Trechos do **Manifesto futurista** de Marinetti (1909): cantar \"o amor ao perigo\", a \"coragem, a audácia, a rebelião\"; exaltar \"o movimento agressivo, a insônia febril, o passo de corrida\"; \"a beleza da velocidade\": \"um automóvel rugidor [...] é mais bonito que a Vitória de Samotrácia\"; hinos \"ao homem que segura o volante\".\n\nA pergunta: que referenciais estéticos o Futurismo valoriza?",
        "O manifesto exalta a velocidade, o automóvel, a máquina e o movimento, e despreza a arte do passado (a escultura grega da Vitória de Samotrácia). Valoriza a **inovação tecnológica**. Resposta **B**.",
        {"A": "O manifesto rejeita a \"imobilidade pensativa\" e exalta o movimento: o oposto da composição estática.",
         "C": "O futurismo celebra a velocidade e a pressa; não suspende o tempo.",
         "D": "A Vitória de Samotrácia (arte helenística) é citada justamente para ser **superada** pelo automóvel.",
         "E": "O futurismo quer romper com as tradições."},
        "Futurismo = **futuro**: máquina, velocidade, automóvel. Tudo o que é parado ou antigo é rejeitado.",
        recs(40),
        [cl(LP, LIT, OUT, "Vanguardas europeias: Manifesto futurista de Marinetti"),
         cl(ART, ARV, "Conteúdos estruturantes das linguagens artísticas", "Estética futurista: velocidade, máquina e movimento")],
        "**Objetivo:** identificar os princípios estéticos do Futurismo.\n\n**O que facilita:** o automóvel e a velocidade dominam o texto.\n\n**O que dificulta:** D pode atrair quem vê a Vitória de Samotrácia sem notar que ela é rebaixada."
        + inep(40),
        "Mostre *Formas únicas da continuidade no espaço*, de Boccioni, e peça que a turma identifique como a escultura representa movimento.",
        "O fascínio de Marinetti pela máquina e pela velocidade ajuda a discutir o entusiasmo atual por novas tecnologias e seus riscos (Marinetti depois apoiou o fascismo).",
        recsp(40),
        fontes(40)),
    "41": mc(
        "Conto \"Sonho de lesma\", de Moacyr Scliar. Uma lesma, insatisfeita por ser desprezada e lenta, sonha ser como o parente distante, o **escargot**, de nome francês e elegante. As outras lembram que os escargots são comidos; ela responde que prefere terminar a vida \"numa mesa de toalha adamascada, entre talheres de prata e cálices de cristal\": \"a travessa de porcelana é a única lápide digna dos meus sonhos\".\n\nA pergunta: o narrador compõe uma alegoria (história com sentido figurado) que representa o anseio de quê?",
        "A lesma quer tanto o prestígio que aceita até morrer para alcançá-lo. É o desejo de **realizar um sonho idealizado**, praticamente impossível (uma lesma não vira escargot), sem medir as consequências: **materializar expectativas de natureza utópica**. Resposta **C**.",
        {"A": "Ela não rejeita desafios; quer subir de condição.",
         "B": "Não houve felicidade anterior a recuperar; ela sempre foi insatisfeita.",
         "D": "Ela não quer competir com o escargot; quer **ser** como ele.",
         "E": "Ela não valoriza o presente; despreza sua condição e sonha com outra."},
        "Alegoria: troque a lesma por uma pessoa. O que ela quer? Um status quase impossível, a qualquer preço = **utopia**.",
        recs(41, "D"),
        [cl(LP, LIT, GEN, "Alegoria e ironia no conto \"Sonho de lesma\", de Moacyr Scliar"),
         cl(LP, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Desejo de ascensão social e prestígio")],
        "**Objetivo:** interpretar o sentido alegórico de um conto.\n\n**O que facilita:** o desejo da lesma é explícito.\n\n**O que dificulta:** o termo \"utópica\" e a alternativa D, que confunde querer ser com querer competir."
        + inep(41),
        "Peça que a turma reescreva o conto trocando a lesma por uma pessoa e o escargot por um símbolo de status atual. O que a história passa a dizer?",
        "A busca por status nas redes sociais (ostentar marcas, viagens, restaurantes) pode ser lida à luz do conto.",
        recsp(41),
        fontes(41)),
    "42": mc(
        "Texto da *Ciência Hoje*, \"A ciência do Homem-Aranha\": muitos poderes do herói se parecem com habilidades reais das aranhas. O \"sentido-aranha\" parece ficção, mas as aranhas têm um sistema sensorial impressionante: pelos espalhados pelo corpo captam informações do ambiente. Então o texto pergunta: \"**E por que os pelos humanos não são tão eficientes como órgãos sensoriais como os das aranhas?**\" E responde: humanos têm cerca de 60 pelos por cm², algumas aranhas até 40 mil; cada pelo de aranha tem até 3 nervos, o humano tem 1.\n\nA pergunta: como estratégia de progressão, o autor simula uma interlocução com o leitor recorrendo a quê?",
        "O autor faz uma pergunta que o próprio leitor poderia fazer e logo a responde. Isso simula um diálogo e faz o texto avançar para as causas da eficiência sensorial das aranhas. É a **pergunta retórica**. Resposta **D**.",
        {"A": "O sentido-aranha é apresentado, mas não como forma de conversar com o leitor.",
         "B": "\"Querido\" mostra afeto pelo herói, mas não simula diálogo nem faz o texto progredir.",
         "C": "A comparação herói/aranha é o tema do texto, mas não é uma interlocução com o leitor.",
         "E": "Os números comprovam as diferenças, mas são a **resposta**; a interlocução está na pergunta que os introduz."},
        "Simular interlocução = fingir uma conversa com o leitor. Qual recurso faz isso? Uma **pergunta** que o leitor faria.",
        recs(42),
        [cl(LP, ASP, COES, "Pergunta retórica como estratégia de progressão textual"),
         cl(LP, ARG, "organização e progressão textual", "Divulgação científica: aproximação com o leitor")],
        "**Objetivo:** identificar a estratégia de interlocução e progressão num texto de divulgação científica.\n\n**O que facilita:** a pergunta é o único trecho que se dirige ao leitor.\n\n**O que dificulta:** C descreve o tema geral do texto e atrai quem não lê o comando com atenção (\"simula uma interlocução\").\n\n**Fontes:** a Descomplica e a Plataforma Assaad indicam a letra D, igual ao gabarito oficial. Uma resolução do Projeto Agatha Edu aponta a comparação (C); seguimos o gabarito oficial, já que a comparação é o tema do texto e não simula diálogo com o leitor."
        + inep(42),
        "Peça que a turma reescreva um parágrafo de um texto didático incluindo uma pergunta retórica e compare o efeito de leitura.",
        "Vídeos e podcasts de divulgação científica usam muito perguntas retóricas (\"Mas por que isso acontece?\") para prender o público.",
        recsp(42),
        fontes(42)),
    "43": mc(
        "O texto tem a forma de uma **carta do jogo Super Trunfo**, \"02\", com foto e dados de **Marcelo Gleiser**: área de atuação (física e astronomia), contribuição mais famosa (os livros *A dança do universo* e *O fim da Terra e do céu*), nascimento (19 de março de 1959) e *alma mater* (PUC-Rio, UFRJ e King's College de Londres). Assinatura: \"Super Trunfo Tecmundo\".\n\nA pergunta: essa apresentação subverte um gênero textual ao fazer o quê?",
        "Cartas de Super Trunfo trazem números para disputar (velocidade, potência). Aqui, a carta traz **informações biográficas** de um cientista. O jogo (universo **lúdico**) é usado para apresentar uma biografia. Resposta **C**.",
        {"A": "Física e astronomia são áreas próximas; a subversão não está em juntar áreas, e sim em juntar jogo e biografia.",
         "B": "A formação aparece, mas é só um dado entre outros.",
         "D": "As contribuições aparecem como um item da carta; não é isso que subverte o gênero.",
         "E": "Nome e foto no alto são típicos das cartas de jogo; não subvertem nada."},
        "Subverter um gênero = usar a forma de um gênero (carta de jogo) para outra função (biografia).",
        recs(43),
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Subversão de gênero: carta de Super Trunfo como minibiografia"),
         cl(LP, DIG, "os recursos linguísticos e os gêneros digitais", "Formato lúdico na divulgação de cientistas")],
        "**Objetivo:** reconhecer a subversão de um gênero textual.\n\n**O que facilita:** o enunciado já diz que o texto tem formato de carta de jogo.\n\n**O que dificulta:** as outras alternativas descrevem itens reais da carta."
        + inep(43),
        "Peça que a turma crie cartas de \"Super Trunfo\" de cientistas brasileiros (com dados pesquisados) e jogue em sala.",
        "Marcelo Gleiser recebeu o Prêmio Templeton em 2019, o que aumentou o interesse por seus livros de divulgação científica.",
        recsp(43),
        fontes(43)),
    "44": mc(
        "Poema de Mauro Mota (*Canto ao meio*): \"Toca a sirene na fábrica, / e o apito como um chicote / bate na manhã nascente / e bate na **tua** cama [...] Às pressas **tomas** o banho, / **tomas teu** café com pão [...] Deixas chorando na esteira / **teu** filho de mãe solteira. [...] De tudo quanto **ele** pede / **dás** só bom-dia ao patrão, / e **recomeças** a luta / na engrenagem da fiação.\"\n\nA pergunta: o que faz a mobilização do uso padrão das formas verbais e pronominais?",
        "O poema usa a 2ª pessoa (tu: \"tomas\", \"teu\", \"dás\", \"recomeças\") para falar com a operária e a 3ª pessoa (\"ele pede\") para o patrão. A concordância padrão deixa claro **quem é quem** em cada verso. Essa escolha está **a serviço do projeto poético, auxiliando na distinção dos referentes**. Resposta **E**.",
        {"A": "O ambiente não é estático: há pressa, deslocamento (do quarto ao bote, do cais à fábrica) e trabalho.",
         "B": "Quase não há descrição física da personagem (só \"corpo adolescente\"); os verbos e pronomes não servem para isso.",
         "C": "Quem acrescenta informações modificadoras às ações são advérbios e locuções (\"às pressas\"), não as formas verbais e pronominais em si.",
         "D": "Os verbos estão quase todos no presente; não há alternância de tempos."},
        "Sublinhe os verbos em 2ª pessoa (tu) e veja de quem falam; depois ache o \"ele\". Os pronomes separam operária e patrão.",
        recs(44),
        [cl(LP, ASP, REG, "Pronomes e concordância verbal de 2ª pessoa na construção dos referentes"),
         cl(LP, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Poesia social: a jornada da operária têxtil no Recife")],
        "**Objetivo:** perceber a função expressiva da norma padrão (formas verbais e pronominais) num poema.\n\n**O que facilita:** a repetição do \"tu\" ao longo do poema.\n\n**O que dificulta:** o comando é abstrato e as alternativas usam termos técnicos; foi uma das questões mais difíceis da prova, segundo os dados do INEP."
        + inep(44),
        "Peça que a turma reescreva o poema em 3ª pessoa (\"ela toma o banho\") e veja se fica fácil distinguir a operária do patrão.",
        "A rotina de trabalhadoras que deixam os filhos para cumprir longas jornadas segue atual, em debates sobre creches e redução da jornada de trabalho.",
        recsp(44),
        fontes(44)),
    "45": mc(
        "Versos da ária das *Bachianas Brasileiras n. 5*, de Villa-Lobos: \"Irerê, meu passarinho do sertão do Cariri [...] Cadê viola? Cadê meu bem? Cadê Maria? / Ai triste sorte a do violeiro **cantadô**! / Ah! Sem a viola em que cantava o seu **amô** [...] A gente sofre sem **querê**! [...] **Prá alembrá** o Cariri!\"\n\nA pergunta: a exaltação ao sertão do Cariri se apoia linguisticamente em quê?",
        "Formas como \"cantadô\", \"amô\", \"querê\" (sem o *r* final), \"prá\", \"alembrá\" e \"cadê\" reproduzem a fala popular do interior. Essa é a **variedade popular da língua portuguesa**. Resposta **B**.",
        {"A": "Há pronomes (meu, tua, teu), mas não são eles que criam a ambientação sertaneja.",
         "C": "Só o irerê (uma ave) é citado; não há conjunto da fauna.",
         "D": "A viola citada é popular, não erudita; e a pergunta é sobre recursos **linguísticos**.",
         "E": "As marcas são de pronúncia popular (queda do *r*, \"alembrá\"), comuns em várias regiões; não há predomínio de palavras exclusivas do Nordeste."},
        "Leia em voz alta \"cantadô\", \"amô\", \"querê\", \"alembrá\": são marcas de **pronúncia popular**, não de vocabulário regional.",
        recs(45),
        [cl(LP, ASP, REG, "Variação linguística: marcas da fala popular em letra de canção"),
         cl(ART, ARV, "Música", "Villa-Lobos e o diálogo entre música erudita e cultura popular")],
        "**Objetivo:** reconhecer a variedade popular como recurso de ambientação.\n\n**O que facilita:** as formas sem *r* final são fáceis de notar.\n\n**O que dificulta:** E é muito atraente, porque o tema é nordestino; é preciso perceber que as marcas são fonéticas e populares, não léxicas e regionais. Foi uma das questões mais difíceis da prova, segundo os dados do INEP."
        + inep(45),
        "Ouça com a turma a ária das Bachianas n. 5 (\"Cantilena\" e \"Dança\") e peça que transcrevam as palavras que fogem da norma padrão.",
        "Músicas sertanejas, forró e rap usam marcas da fala popular; o debate sobre preconceito linguístico continua atual nas escolas.",
        recsp(45),
        fontes(45)),
}

salvar(PROVA, F)
